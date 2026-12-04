# Project 1 R4 — Steady state

The steady-state analysis uses the full-precision
[R2 transition matrix](../outputs/P.npy) and state order S1 through S7.

None of the seven states have $P_{ii} = 1$, and every puzzle state communicates
with every other state through the hint states with positive self-loops. Because
the chain has no absorbing states and is irreducible and aperiodic (ergodic), it
has a unique stationary distribution $\pi$ satisfying $\pi = \pi P$ with
$\sum \pi_i = 1$, and $P^n$ converges to a matrix whose rows all equal $\pi$.

## Steady-state distribution and $P^n$ confirmation

Solving $(P^T - I)\pi^T = 0$ with $\sum \pi_i = 1$ from scratch via Gaussian
elimination gives $\sum \pi_i = 1.000000000000$ and
$\max_j \lvert (\pi P)_j - \pi_j \rvert = 1.39 \times 10^{-17}$:

| State | $\pi_i$ | Long-run % | $(P^{100})_{1,i}$ (R3 horizon) | $(P^{500})_{1,i}$ |
| --- | ---: | ---: | ---: | ---: |
| S1 — Puzzle solving 1 | 0.104074 | 10.41% | 0.104501 | 0.104074 |
| S2 — Puzzle solving 2 | 0.048993 | 4.90% | 0.049201 | 0.048993 |
| S3 — Puzzle solving 3 | 0.365081 | 36.51% | 0.366914 | 0.365081 |
| S4 — Puzzle solving 4 | 0.148983 | 14.90% | 0.149667 | 0.148983 |
| S5 — Puzzle solving 5 | 0.185039 | 18.50% | 0.181595 | 0.185039 |
| S6 — Hint obtained | 0.080135 | 8.01% | 0.080167 | 0.080135 |
| S7 — Hint failed to obtain | 0.067695 | 6.77% | 0.067955 | 0.067695 |

At $n = 100$ (the large horizon in [R3](r3_n_step_behavior.md)), the distribution is
already within $3.44 \times 10^{-3}$ of $\pi$ from Puzzle 1 (and
$\max_{i,j} \lvert (P^{100})_{ij} - \pi_j \rvert = 4.59 \times 10^{-3}$). At
$n = 500$, all rows of $P^{500}$ match $\pi$ to $4.19 \times 10^{-12}$.

## Interpretation

In the long run, teams spend the largest share of time on **Puzzle 3 (36.51%)**,
followed by **Puzzle 5 (18.50%)** and **Puzzle 4 (14.90%)**, reflecting high
persistence in later puzzles and frequent returns from hint states into Puzzle 3.
**Puzzle 2 (4.90%)** has the smallest share because teams transition out of it
faster, while hint attempts (**14.78%** combined: 8.01% obtained, 6.77% failed)
keep the chain communicating across puzzles.

## Run

From the repository root:

```sh
python src/r4_steady_state.py
```
