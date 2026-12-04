# r2_transition_matrix_numpy.py -- Project 1, R2 (numpy only, built from scratch)
# Reads the player sequences, counts transitions, builds P, checks that every
# row sums to 1, and writes a state-transition diagram description (Graphviz).
import numpy as np

CSV = "seq_all.csv"
MIN_EDGE = 0.02          # the diagram only includes arrows with probability >= this

states = ["Puzzle solving 1", "Puzzle solving 2", "Puzzle solving 3",
          "Puzzle solving 4", "Puzzle solving 5",
          "Hint obtained", "Hint failed to obtain"]
index = {name: k for k, name in enumerate(states)}
n = len(states)

# ---------- 1. Load data (plain Python file reading) ----------
# Line 1 is the header (T1, T2, ...). Each other line is one player; cells after
# the end of a player's sequence are empty padding and are skipped.
sequences = []
with open(CSV, encoding="utf-8-sig") as f:
    lines = f.read().splitlines()
for line in lines[1:]:
    cells = [c.strip() for c in line.split(",")]
    seq = [index[c] for c in cells if c != ""]       # state names -> integers 0..6
    if seq:
        sequences.append(np.array(seq))

lengths = [len(s) for s in sequences]
print(f"Players: {len(sequences)} | time steps per player: {min(lengths)} to {max(lengths)}")

# ---------- 2. Count transitions between consecutive time steps ----------
counts = np.zeros((n, n), dtype=int)
for seq in sequences:
    np.add.at(counts, (seq[:-1], seq[1:]), 1)        # counts[from, to] += 1
print("Total transitions counted:", counts.sum(), "\n")

# ---------- 3. Estimate P: divide each row by its total ----------
row_totals = counts.sum(axis=1, keepdims=True)
assert (row_totals > 0).all(), "A state has no outgoing transitions"
P = counts / row_totals

# ---------- 4. Verification ----------
assert (P >= 0).all(), "Negative probability"
row_sums = P.sum(axis=1)
assert np.allclose(row_sums, 1.0), f"Rows do not sum to 1: {row_sums}"

np.set_printoptions(linewidth=200, suppress=True)
print("States (row/column order):")
for k, name in enumerate(states):
    print(f"  {k}: {name}")
print("\nTransition counts:\n", counts)
print("\nTransition matrix P:\n", np.round(P, 4))
print("\nRow sums:", np.round(row_sums, 10))
print("All rows sum to 1:", np.allclose(row_sums, 1.0))

# ---------- 5. Save results ----------
np.save("P.npy", P)                                   # for R3, R4, R5
np.savetxt("P_estimated.csv", P, delimiter=",", fmt="%.6f",
           header=",".join(states), comments="")
np.savetxt("transition_counts.csv", counts, delimiter=",", fmt="%d",
           header=",".join(states), comments="")

# ---------- 6. State-transition diagram (Graphviz text file) ----------
# Paste the contents of transition_diagram.dot into https://dreampuf.github.io/GraphvizOnline
# (or run: dot -Tpng transition_diagram.dot -o transition_diagram.png) to see it.
with open("transition_diagram.dot", "w", encoding="utf-8") as f:
    f.write("digraph G {\n  rankdir=LR;\n  node [shape=circle, style=filled, fillcolor=lightblue];\n")
    f.write('  "Hint obtained" [fillcolor=lightyellow];\n')
    f.write('  "Hint failed to obtain" [fillcolor=mistyrose];\n')
    f.write('  "Puzzle solving 5" [fillcolor=darkseagreen1];\n')
    for i in range(n):
        for j in range(n):
            if P[i, j] >= MIN_EDGE:
                f.write(f'  "{states[i]}" -> "{states[j]}" [label="{P[i, j]:.3f}"];\n')
    f.write("}\n")
print(f"\nSaved P.npy, P_estimated.csv, transition_counts.csv, transition_diagram.dot")