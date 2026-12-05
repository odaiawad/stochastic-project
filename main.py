import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SCRIPTS = [
    ("R2 - Transition Matrix", ROOT / "src" / "r2_transition_matrix.py"),
    ("R3 - n-Step Behavior", ROOT / "src" / "r3_n_step_behavior.py"),
    ("R4 - Steady State", ROOT / "src" / "r4_steady_state.py"),
    ("R5 - Absorption Analysis", ROOT / "src" / "r5_absorption_analysis.py"),
]


def main():
    for title, script in SCRIPTS:
        print(f"\n{'=' * 60}\n{title}\n{'=' * 60}\n", flush=True)
        subprocess.run([sys.executable, str(script)], check=True)


if __name__ == "__main__":
    main()
