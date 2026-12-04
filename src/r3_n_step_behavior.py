"""Project 1, R3: n-step behavior of the escape-room Markov chain."""

from pathlib import Path

import numpy as np
import pandas as pd


OUTPUTS_DIR = Path(__file__).resolve().parents[1] / "outputs"
STEP_COUNTS = (2, 3, 100)
SELECTED_TRANSITIONS = (
    ("Puzzle solving 1", "Puzzle solving 2"),
    ("Puzzle solving 1", "Puzzle solving 5"),
    ("Hint obtained", "Puzzle solving 3"),
)


def load_transition_matrix() -> pd.DataFrame:
    """Load full-precision R2 probabilities and their state labels."""
    states = pd.read_csv(OUTPUTS_DIR / "P_estimated.csv", index_col=0, nrows=0).columns
    probabilities = np.load(OUTPUTS_DIR / "P.npy")
    return pd.DataFrame(probabilities, index=states, columns=states)


def n_step_transition(P: pd.DataFrame, n: int) -> pd.DataFrame:
    """Return P raised to n, with rows and columns labeled by state."""
    if n < 0:
        raise ValueError("The number of steps must be non-negative.")

    P_n = np.linalg.matrix_power(P.to_numpy(), n)
    return pd.DataFrame(P_n, index=P.index, columns=P.columns)


def state_distribution(initial: pd.Series, P_n: pd.DataFrame) -> pd.Series:
    """Return the row-vector product of the initial distribution and P^n."""
    if (
        not np.isfinite(initial).all()
        or (initial < 0).any()
        or not np.isclose(initial.sum(), 1.0, rtol=0, atol=1e-8)
    ):
        raise ValueError("Initial probabilities must be finite, non-negative, and sum to 1.")

    return initial @ P_n


def main() -> None:
    P = load_transition_matrix()

    # All 48 teams start at Puzzle 1 in the first minute of seq_all.csv.
    initial = pd.Series(0.0, index=P.index)
    initial.loc["Puzzle solving 1"] = 1.0
    print("Initial distribution:")
    print(initial.to_string())

    for n in STEP_COUNTS:
        P_n = n_step_transition(P, n)
        distribution = state_distribution(initial, P_n)
        print(f"\nTransition matrix P^{n} (row = starting state, column = ending state):")
        print(P_n.to_string(float_format="{:.6f}".format))
        print(f"\nState distribution after {n} minutes:")
        print(distribution.to_string(float_format="{:.6f}".format))
        print("\nSelected transition probabilities:")
        for start, end in SELECTED_TRANSITIONS:
            print(f"  {start} -> {end}: {P_n.loc[start, end]:.6f}")


if __name__ == "__main__":
    main()
