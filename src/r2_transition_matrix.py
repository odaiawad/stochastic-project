# r2_transition_matrix.py  -- Project 1, R2
# Builds the transition matrix P from the real player sequences in seq_all.csv,
# verifies that every row sums to 1, and draws the state-transition diagram.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

BASE_DIR = Path(__file__).resolve().parent.parent
CSV = BASE_DIR / "data" / "seq_all.csv"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(exist_ok=True)
MIN_EDGE = 0.015      # diagram only draws arrows with probability >= this value

states = ["Puzzle solving 1", "Puzzle solving 2", "Puzzle solving 3",
          "Puzzle solving 4", "Puzzle solving 5",
          "Hint obtained", "Hint failed to obtain"]
short = ["Puzzle 1", "Puzzle 2", "Puzzle 3", "Puzzle 4", "Puzzle 5",
         "Hint\nobtained", "Hint\nfailed"]

# ---------- 1. Load data: one row per player, one column per time step ----------
# Rows are padded with empty cells after a player's sequence ends; drop them.
raw = pd.read_csv(CSV)
sequences = [row.dropna().tolist() for _, row in raw.iterrows()]
print(f"Players: {len(sequences)} | time steps per player: "
      f"{min(map(len, sequences))} to {max(map(len, sequences))}")

# ---------- 2. Count transitions between consecutive time steps ----------
counts = pd.DataFrame(0, index=states, columns=states)
for seq in sequences:
    for a, b in zip(seq[:-1], seq[1:]):
        counts.loc[a, b] += 1
print("Total transitions counted:", int(counts.values.sum()), "\n")

# ---------- 3. Estimate P (row-normalized counts) ----------
P_df = counts.div(counts.sum(axis=1), axis=0)
P = P_df.values

# ---------- 4. Verification ----------
assert (counts.sum(axis=1) > 0).all(), "A state has no outgoing transitions"
assert (P >= 0).all(), "Negative probability"
row_sums = P.sum(axis=1)
assert np.allclose(row_sums, 1.0), f"Rows do not sum to 1: {row_sums}"

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)
print("Transition counts:\n", counts, "\n")
print("Transition matrix P:\n", P_df.round(4), "\n")
print("Row sums:")
for s, r in zip(states, row_sums):
    print(f"  {s:<24s} {r:.10f}")
print("All rows sum to 1:", np.allclose(row_sums, 1.0))

np.save(OUT_DIR / "P.npy", P)                      # shared with R3, R4, R5 (state order = `states`)
counts.to_csv(OUT_DIR / "transition_counts.csv")
P_df.round(6).to_csv(OUT_DIR / "P_estimated.csv")

# ---------- 5. State-transition diagram ----------
# Layout: the five puzzles in a row (the progression), the two hint states below.
n = len(states)
pos = {0: (-8, 2.5), 1: (-4, 2.5), 2: (0, 2.5), 3: (4, 2.5), 4: (8, 2.5),
       5: (-2.6, -3.2), 6: (2.6, -3.2)}
R = 0.9
colors = ["#cfe2f3"] * 4 + ["#c6e0b4", "#fff2cc", "#f4cccc"]

def label_point(p1, p2, rad, t):
    """Point at fraction t along the arc3 curve from p1 to p2 (quadratic Bezier)."""
    (x1, y1), (x2, y2) = p1, p2
    cx = (x1 + x2) / 2 + rad * (y2 - y1)
    cy = (y1 + y2) / 2 - rad * (x2 - x1)
    return ((1-t)**2 * x1 + 2*t*(1-t) * cx + t**2 * x2,
            (1-t)**2 * y1 + 2*t*(1-t) * cy + t**2 * y2)

fig, ax = plt.subplots(figsize=(15, 8.5))
ax.set_aspect("equal"); ax.axis("off")
nodes = {}
for i, (x, y) in pos.items():
    nodes[i] = Circle((x, y), R, fc=colors[i], ec="black", lw=1.5, zorder=3)
    ax.add_patch(nodes[i])
    ax.text(x, y, short[i], ha="center", va="center", fontsize=11, zorder=4)

for i in range(n):
    for j in range(n):
        p = P[i, j]
        if p < MIN_EDGE:
            continue
        x1, y1 = pos[i]; x2, y2 = pos[j]
        if i == j:                                         # self-loop, pointing outward
            ux, uy = (0, 1) if i < 5 else (0, -1)
            ax.add_patch(Circle((x1 + ux * (R + 0.3), y1 + uy * (R + 0.3)), 0.4,
                                fill=False, ec="dimgray", lw=1.3))
            ax.text(x1 + ux * (R + 1.05), y1 + uy * (R + 1.05), f"{p:.3f}",
                    ha="center", va="center", fontsize=10, fontweight="bold")
        else:
            rad = 0.12
            ax.add_patch(FancyArrowPatch(
                (x1, y1), (x2, y2), connectionstyle=f"arc3,rad={rad}",
                arrowstyle="-|>", mutation_scale=15, lw=1.0 + 7 * p, alpha=0.75,
                color="dimgray", patchA=nodes[i], patchB=nodes[j],
                shrinkA=2, shrinkB=2, zorder=2))
            lx, ly = label_point((x1, y1), (x2, y2), rad, 0.3)   # near the source node
            ax.text(lx, ly, f"{p:.2f}", ha="center", va="center", fontsize=8.5,
                    bbox=dict(fc="white", ec="none", pad=0.5), zorder=5)

ax.set_xlim(-10.2, 10.2); ax.set_ylim(-5.6, 5.0)
ax.set_title(f"State-transition diagram (arrows with probability >= {MIN_EDGE}; "
             "label sits next to the source state; full matrix in P_estimated.csv)",
             fontsize=11)
plt.tight_layout()
plt.savefig(OUT_DIR / "transition_diagram.png", dpi=200)

# ---------- 6. Heatmap of the full matrix ----------
fig, ax = plt.subplots(figsize=(9, 7))
im = ax.imshow(P, cmap="Blues", vmin=0, vmax=1)
ax.set_xticks(range(n)); ax.set_yticks(range(n))
ax.set_xticklabels([s.replace("\n", " ") for s in short], rotation=40, ha="right")
ax.set_yticklabels([s.replace("\n", " ") for s in short])
for i in range(n):
    for j in range(n):
        ax.text(j, i, f"{P[i, j]:.3f}", ha="center", va="center", fontsize=8,
                color="white" if P[i, j] > 0.55 else "black")
ax.set_xlabel("To state"); ax.set_ylabel("From state")
ax.set_title("Estimated transition matrix P")
fig.colorbar(im, ax=ax, fraction=0.046)
plt.tight_layout()
plt.savefig(OUT_DIR / "transition_matrix_heatmap.png", dpi=200)
