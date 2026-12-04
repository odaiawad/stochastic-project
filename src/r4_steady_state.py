"""Project 1, R4: steady-state behavior of the escape-room Markov chain."""

import csv
from pathlib import Path

import numpy as np

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = BASE_DIR / "outputs"
DATA_CSV = BASE_DIR / "data" / "seq_all.csv"
CONFIRM_STEPS = (100, 500)


def load_transition_matrix() -> tuple[list[str], list[list[float]]]:
    """Load the full-precision R2 transition matrix (shared with R2 and R3)."""
    p_npy = OUTPUTS_DIR / "P.npy"
    p_csv = OUTPUTS_DIR / "P_estimated.csv"
    if p_npy.is_file() and p_csv.is_file():
        with p_csv.open("r", encoding="utf-8", newline="") as f:
            states = [s.strip() for s in next(csv.reader(f))[1:]]
        P = np.load(p_npy).tolist()
        return states, P

    # Fallback: build P directly from seq_all.csv if R2 outputs are absent.
    states = [
        "Puzzle solving 1",
        "Puzzle solving 2",
        "Puzzle solving 3",
        "Puzzle solving 4",
        "Puzzle solving 5",
        "Hint obtained",
        "Hint failed to obtain",
    ]
    idx = {s: i for i, s in enumerate(states)}
    counts = [[0] * len(states) for _ in range(len(states))]
    with DATA_CSV.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            seq = [c.strip() for c in row if c.strip()]
            for a, b in zip(seq[:-1], seq[1:]):
                counts[idx[a]][idx[b]] += 1
    P = [[c / sum(r) for c in r] for r in counts]
    return states, P


def gaussian_elimination(A: list[list[float]], b: list[float]) -> list[float]:
    """Solve A * x = b from scratch via Gaussian elimination with partial pivoting."""
    n = len(b)
    aug = [list(A[i]) + [b[i]] for i in range(n)]

    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]

        for r in range(col + 1, n):
            factor = aug[r][col] / aug[col][col]
            for c in range(col, n + 1):
                aug[r][c] -= factor * aug[col][c]

    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        s = sum(aug[r][c] * x[c] for c in range(r + 1, n))
        x[r] = (aug[r][n] - s) / aug[r][r]
    return x


def solve_steady_state(P: list[list[float]]) -> list[float]:
    """Solve pi = pi * P with sum(pi) = 1 from scratch."""
    n = len(P)
    # System (P^T - I) * pi^T = 0; replace last row with normalization sum(pi) = 1.
    A = [[P[j][i] - (1.0 if i == j else 0.0) for j in range(n)] for i in range(n)]
    b = [0.0] * n
    A[-1] = [1.0] * n
    b[-1] = 1.0
    return gaussian_elimination(A, b)


def mat_mul(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    """Multiply two square matrices from scratch."""
    n = len(A)
    C = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            for j in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C


def mat_power(P: list[list[float]], n_steps: int) -> list[list[float]]:
    """Compute P^n_steps from scratch using binary exponentiation."""
    n = len(P)
    result = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    base = [list(row) for row in P]
    while n_steps > 0:
        if n_steps % 2 == 1:
            result = mat_mul(result, base)
        n_steps //= 2
        if n_steps > 0:
            base = mat_mul(base, base)
    return result


def main() -> None:
    states, P = load_transition_matrix()
    for i, row in enumerate(P):
        assert abs(sum(row) - 1.0) < 1e-12, f"Row {states[i]} does not sum to 1"

    absorbing = [states[i] for i in range(len(states)) if abs(P[i][i] - 1.0) < 1e-12]
    print("Absorbing states:", absorbing if absorbing else "None (chain is ergodic)")

    pi = solve_steady_state(P)
    pi_P = [sum(pi[i] * P[i][j] for i in range(len(states))) for j in range(len(states))]
    residual = max(abs(pi_P[j] - pi[j]) for j in range(len(states)))

    print("\nSteady-state distribution pi (from pi = pi * P, sum(pi) = 1):")
    for state, val in zip(states, pi):
        print(f"  {state:<24s} {val:.6f}  ({100 * val:5.2f}%)")
    print(f"Sum(pi)        : {sum(pi):.12f}")
    print(f"Max |pi*P - pi|: {residual:.2e}")

    for n in CONFIRM_STEPS:
        Pn = mat_power(P, n)
        max_diff = max(
            abs(Pn[i][j] - pi[j]) for i in range(len(states)) for j in range(len(states))
        )
        print(f"\nConfirmation using P^{n}:")
        print("  Row 1 (Puzzle 1):", [round(x, 6) for x in Pn[0]])
        print("  Row 7 (Hint fail):", [round(x, 6) for x in Pn[-1]])
        print(f"  Max |(P^{n})_ij - pi_j|: {max_diff:.2e}")


if __name__ == "__main__":
    main()
