# Project 1 R5 — Absorption analysis

The original R2 chain has no natural absorbing state, so Puzzle solving 5
(S5) is temporarily made absorbing for this analysis. The original transition
matrix remains unchanged.

After moving S5 to the absorbing block, the canonical state order is
S1, S2, S3, S4, S6, S7, S5:

\[
P = \begin{bmatrix} Q & R \\ 0 & I \end{bmatrix},
\qquad
N=(I-Q)^{-1}, \qquad B=NR, \qquad t=N\mathbf{1}.
\]

The matrix \(N\) gives expected visits to each transient state before
absorption. The matrix \(B\) gives eventual absorption probabilities, and
\(t\) gives expected steps until absorption.

## Canonical matrix and computed quantities

Using transient order S1, S2, S3, S4, S6, S7 and absorbing order S5:

```text
P_canonical =
[[0.918182 0.036364 0.001818 0.000000 0.024545 0.019091 0.000000]
 [0.000000 0.811268 0.107042 0.000000 0.036620 0.045070 0.000000]
 [0.000000 0.000000 0.922460 0.019251 0.025668 0.032086 0.000535]
 [0.000000 0.000000 0.000000 0.893268 0.047619 0.024631 0.034483]
 [0.080940 0.031332 0.214099 0.099217 0.503916 0.041775 0.028721]
 [0.029973 0.043597 0.084469 0.013624 0.177112 0.648501 0.002725]
 [0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 1.000000]]
```

The expected time until absorption is approximately:

| Starting state | Absorption probability | Expected steps |
| --- | ---: | ---: |
| S1 — Puzzle solving 1 | 1.000000 | 122.858651 |
| S2 — Puzzle solving 2 | 1.000000 | 115.642349 |
| S3 — Puzzle solving 3 | 1.000000 | 112.801340 |
| S4 — Puzzle solving 4 | 1.000000 | 80.947896 |
| S6 — Hint obtained | 1.000000 | 103.505629 |
| S7 — Hint failed to obtain | 1.000000 | 110.063331 |

## Interpretation

Every transient state can reach S5 in this modified chain, so \(B\) contains
only probability 1. Starting from Puzzle 1 has the largest expected absorption
time at about 122.86 minutes. Starting from Puzzle 4 is fastest at about 80.95
minutes because S4 is only one puzzle position away from S5.

## Run

From the repository root:

```sh
python src/r5_absorption_analysis.py
```
