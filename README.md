# Stochastic Processes — Project 1

Discrete-Time Markov Chain (DTMC) analysis of team activities in an educational escape room (Fall 2026).

## Repo Structure

```
.
├── main.py      # runs all requirements in order
├── data/        # raw dataset (seq_all.csv)
├── src/         # python scripts for R2, R3, R4, R5
├── outputs/     # generated transition matrices (P.npy, csvs) and plots
└── docs/        # written notes and results for each requirement
```

## Documentation

- [R1 — Problem and Model](docs/r1_problem_and_model.md)
- [R3 — n-Step Behavior](docs/r3_n_step_behavior.md)
- [R4 — Steady State](docs/r4_steady_state.md)
- [R5 — Absorption Analysis](docs/r5_absorption_analysis.md)

## Running the Project

Run everything from the repo root:

```bash
python main.py
```

Or run individual scripts:

```bash
python src/r2_transition_matrix.py
python src/r3_n_step_behavior.py
python src/r4_steady_state.py
python src/r5_absorption_analysis.py
```

All Markov chain math is implemented from scratch using NumPy (pandas is used for loading data and matplotlib for plotting).
