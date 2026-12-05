# R2: Transition Matrix

## Data
`seq_all.csv` holds one row per player (**48 players**, 61 to 106 time steps each). Cells after the end of a player's sequence are empty padding and are ignored. There are **7 observed states**: Puzzle solving 1 to 5, Hint obtained, and Hint failed to obtain.

## How P was built
1. For every player, each pair of consecutive time steps `(state at t, state at t+1)` is one transition (**4897 transitions** in total).
2. The transitions are counted into a 7x7 count matrix `counts[from, to]`.
3. Each row is divided by its total: `P[i, j] = counts[i, j] / sum_j counts[i, j]`.

Code: [`src/r2_transition_matrix.py`](../src/r2_transition_matrix.py). The matrix is saved as `P.npy` (row/column order as in the tables below), with a readable copy in `P_estimated.csv` and the raw counts in `transition_counts.csv`.

## Transition counts
| From \ To | Puzzle 1 | Puzzle 2 | Puzzle 3 | Puzzle 4 | Puzzle 5 | Hint obtained | Hint failed |
|---|---|---|---|---|---|---|---|
| **Puzzle 1** | 1010 | 40 | 2 | 0 | 0 | 27 | 21 |
| **Puzzle 2** | 0 | 288 | 38 | 0 | 0 | 13 | 16 |
| **Puzzle 3** | 0 | 0 | 1725 | 36 | 1 | 48 | 60 |
| **Puzzle 4** | 0 | 0 | 0 | 544 | 21 | 29 | 15 |
| **Puzzle 5** | 0 | 0 | 0 | 0 | 204 | 8 | 1 |
| **Hint obtained** | 31 | 12 | 82 | 38 | 11 | 193 | 16 |
| **Hint failed** | 11 | 16 | 31 | 5 | 1 | 65 | 238 |

## Transition matrix P
| From \ To | Puzzle 1 | Puzzle 2 | Puzzle 3 | Puzzle 4 | Puzzle 5 | Hint obtained | Hint failed |
|---|---|---|---|---|---|---|---|
| **Puzzle 1** | 0.9182 | 0.0364 | 0.0018 | 0.0000 | 0.0000 | 0.0245 | 0.0191 |
| **Puzzle 2** | 0.0000 | 0.8113 | 0.1070 | 0.0000 | 0.0000 | 0.0366 | 0.0451 |
| **Puzzle 3** | 0.0000 | 0.0000 | 0.9225 | 0.0193 | 0.0005 | 0.0257 | 0.0321 |
| **Puzzle 4** | 0.0000 | 0.0000 | 0.0000 | 0.8933 | 0.0345 | 0.0476 | 0.0246 |
| **Puzzle 5** | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.9577 | 0.0376 | 0.0047 |
| **Hint obtained** | 0.0809 | 0.0313 | 0.2141 | 0.0992 | 0.0287 | 0.5039 | 0.0418 |
| **Hint failed** | 0.0300 | 0.0436 | 0.0845 | 0.0136 | 0.0027 | 0.1771 | 0.6485 |

## Row-sum verification
Every row of P sums to 1 (checked in code with `np.allclose(P.sum(axis=1), 1.0)`). Printed row sums: `1.0 1.0 1.0 1.0 1.0 1.0 1.0`. The script also asserts that no probability is negative and that every state has outgoing transitions.

## Observations
- Puzzles are only ever advanced (1 -> 2 -> 3 -> 4 -> 5). No backward moves occur, so those entries are exactly 0.
- Every state mostly stays where it is (self-transitions 0.81 to 0.96 for the puzzles), because each time step is short.
- The two hint states are the way back into the puzzles, so they have the largest off-diagonal entries (for example Hint obtained -> Puzzle 3 = 0.21).
- No state is truly absorbing in the data. Puzzle 5 is the closest (0.958), but players do leave it for the hint states.

## Figures
- State-transition diagram (arrows with probability >= 0.015): [`outputs/transition_diagram.png`](../outputs/transition_diagram.png)
- Heatmap of the full matrix: [`outputs/transition_matrix_heatmap.png`](../outputs/transition_matrix_heatmap.png)

![State-transition diagram](../outputs/transition_diagram.png)

![Transition matrix heatmap](../outputs/transition_matrix_heatmap.png)