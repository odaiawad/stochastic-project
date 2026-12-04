# Project 1 R3 — n-step behavior

One step in the escape-room model is one minute. All 48 teams begin in
Puzzle solving 1 in the first recorded minute (`T1` in
[`seq_all.csv`](../data/seq_all.csv)), so the example starts with
π = (1, 0, 0, 0, 0, 0, 0) in state order S1 through S7.

The script uses the full-precision [R2 transition matrix](../R2/P.npy).
Following Section 3, it computes Pⁿ with NumPy's `matrix_power`, displays
the matrix with state labels, and looks up selected entries by starting and
ending state. The row-vector product πPⁿ gives the probability distribution
after n minutes. The entry (Pⁿ)ᵢⱼ gives the probability of being in state j
at minute n given state i at minute 0.

## State distributions

| State | n = 2 | n = 3 | n = 100 |
| --- | ---: | ---: | ---: |
| S1 — Puzzle solving 1 | 0.845617 | 0.780619 | 0.104501 |
| S2 — Puzzle solving 2 | 0.064490 | 0.085734 | 0.049201 |
| S3 — Puzzle solving 3 | 0.014107 | 0.032702 | 0.366914 |
| S4 — Puzzle solving 4 | 0.002730 | 0.007091 | 0.149667 |
| S5 — Puzzle solving 5 | 0.000758 | 0.002056 | 0.181595 |
| S6 — Hint obtained | 0.039666 | 0.049406 | 0.080167 |
| S7 — Hint failed to obtain | 0.032632 | 0.042393 | 0.067955 |

## Selected transition probabilities

| Starting state → Ending state | n = 2 | n = 3 | n = 100 |
| --- | ---: | ---: | ---: |
| Puzzle solving 1 → Puzzle solving 2 | 0.064490 | 0.085734 | 0.049201 |
| Puzzle solving 1 → Puzzle solving 5 | 0.000758 | 0.002056 | 0.181595 |
| Hint obtained → Puzzle solving 3 | 0.312416 | 0.357479 | 0.365544 |

A team starting in Puzzle 1 has an 84.56% probability of being in Puzzle 1
at minute 2 and a 78.06% probability at minute 3. At the larger horizon of
100 minutes, Puzzle 3 is the most probable activity for that team at
36.69%. Each probability describes the team's activity at the specified
minute.

## Run

From the repository root, with NumPy and pandas installed:

```sh
python Project1/R3/r3_n_step_behavior.py
```

For another starting distribution, pass a pandas Series indexed by the
seven state names to `state_distribution(initial, n_step_transition(P, n))`,
where `P` comes from `load_transition_matrix()`.
