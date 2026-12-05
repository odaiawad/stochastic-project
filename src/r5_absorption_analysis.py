import csv
from pathlib import Path

import numpy as np


BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = BASE_DIR / "outputs"
P_NPY = OUTPUTS_DIR / "P.npy"
P_CSV = OUTPUTS_DIR / "P_estimated.csv"
ABSORBING_STATE = "Puzzle solving 5"


def load_transition_matrix() -> tuple[list[str], np.ndarray]:
    """Load the full-precision R2 matrix and its state order."""
    if not P_NPY.is_file():
        raise FileNotFoundError(
            f"Missing {P_NPY}. Run src/r2_transition_matrix.py first."
        )

    if P_CSV.is_file():
        with P_CSV.open("r", encoding="utf-8", newline="") as f:
            states = [name.strip() for name in next(csv.reader(f))[1:]]
    else:
        states = [
            "Puzzle solving 1",
            "Puzzle solving 2",
            "Puzzle solving 3",
            "Puzzle solving 4",
            "Puzzle solving 5",
            "Hint obtained",
            "Hint failed to obtain",
        ]

    P = np.load(P_NPY)
    if P.shape != (len(states), len(states)):
        raise ValueError("The transition-matrix shape does not match its state labels.")
    if not np.allclose(P.sum(axis=1), 1.0):
        raise ValueError("Every row of P must sum to 1.")
    return states, P


def absorption_analysis(
    states: list[str], P: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[str], list[str]]:
    """Make the target absorbing and calculate the canonical-block quantities."""
    if ABSORBING_STATE not in states:
        raise ValueError(f"Target state not found: {ABSORBING_STATE}")

    target = states.index(ABSORBING_STATE)

    # Temporarily modify P only for R5: all rows stay unchanged except S5,
    # which becomes an absorbing row with probability 1 in S5.
    P_absorb = P.copy()
    P_absorb[target, :] = 0.0
    P_absorb[target, target] = 1.0

    transient_indices = [i for i in range(len(states)) if i != target]
    absorbing_indices = [target]
    transient_states = [states[i] for i in transient_indices]
    absorbing_states = [states[i] for i in absorbing_indices]

    # Canonical form has all transient states first and absorbing states last.
    canonical_indices = transient_indices + absorbing_indices
    P_canonical = P_absorb[np.ix_(canonical_indices, canonical_indices)]
    Q = P_canonical[: len(transient_indices), : len(transient_indices)]
    R = P_canonical[: len(transient_indices), len(transient_indices):]

    fundamental_matrix = np.linalg.inv(np.eye(len(Q)) - Q)
    absorption_probabilities = fundamental_matrix @ R
    expected_steps = fundamental_matrix @ np.ones((len(Q), 1))

    return (
        P_canonical,
        fundamental_matrix,
        absorption_probabilities,
        expected_steps,
        transient_states,
        absorbing_states,
    )


def print_matrix(title: str, matrix: np.ndarray, row_labels: list[str], column_labels: list[str]) -> None:
    print(f"\n{title}")
    width = max([len(label) for label in row_labels + column_labels] + [10])
    print(" " * (width + 2) + "  ".join(f"{label:>{width}}" for label in column_labels))
    for label, row in zip(row_labels, matrix):
        print(f"{label:<{width}}  " + "  ".join(f"{value:>{width}.6f}" for value in row))


def main() -> None:
    states, P = load_transition_matrix()
    (
        P_canonical,
        N,
        B,
        t,
        transient_states,
        absorbing_states,
    ) = absorption_analysis(states, P)

    print("R5: Absorption Analysis")
    print(f"Target/absorbing state: {ABSORBING_STATE}")
    print("The original R2 matrix is unchanged; a separate copy is made for R5.")

    print_matrix(
        "Canonical form P = [Q R / 0 I]",
        P_canonical,
        transient_states + absorbing_states,
        transient_states + absorbing_states,
    )

    print_matrix(
        "Fundamental matrix N = (I - Q)^-1",
        N,
        transient_states,
        transient_states,
    )
    print_matrix(
        "Absorption probabilities B = N R",
        B,
        transient_states,
        absorbing_states,
    )

    print("\nExpected number of steps to absorption t = N 1")
    for state, value in zip(transient_states, t[:, 0]):
        print(f"  {state:<24s}: {value:.6f}")


if __name__ == "__main__":
    main()