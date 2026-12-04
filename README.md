# Stochastic Processes Project

Course project for Fall 2026 (Markov Models & Hidden Markov Models).

## Repo Structure

```
Project1/
├── README.md        # R1: problem statement, states, and assumptions
├── data/            # dataset files (seq_all.csv)
├── src/             # python scripts for R2, R3, R4, R5
└── outputs/         # saved matrices (P.npy, csvs) and plots
```

## Running Project 1

From the repo root:

```bash
python Project1/src/r2_transition_matrix.py
```

All Markov chain / HMM math is implemented from scratch using NumPy (pandas is used for loading data and matplotlib for plots).
