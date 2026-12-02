"""Plot the first initial residual for each field at each OpenFOAM time step."""
import argparse
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
TIME = re.compile(rf"^\s*Time\s*=\s*({NUMBER})\s*$")
RESIDUAL = re.compile(
    rf"Solving for\s+(\w+),\s*Initial residual\s*=\s*({NUMBER})"
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="Path to the pimpleFoam log")
    parser.add_argument("--out", type=Path, default=Path("plots/residuals.png"))
    args = parser.parse_args()

    # PIMPLE can solve a field several times within one physical time step.
    # Keep the first initial residual so each point represents the same stage.
    records = {}
    current_time = None
    with args.log.open(errors="replace") as log:
        for line in log:
            time_match = TIME.match(line)
            if time_match:
                current_time = float(time_match.group(1))
                records[current_time] = {}
                continue

            match = RESIDUAL.search(line)
            if current_time is not None and match:
                field = match.group(1)
                residual = float(match.group(2))
                records[current_time].setdefault(field, residual)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    for field in ("Ux", "Uy", "Uz", "p", "k", "omega"):
        points = [
            (time, values[field])
            for time, values in sorted(records.items())
            if values.get(field, 0) > 0
        ]
        if points:
            times, residuals = zip(*points)
            ax.semilogy(times, residuals, label=field, linewidth=1)

    if not ax.lines:
        parser.exit(1, "No positive residuals found. Check the solver log path and contents.\n")

    ax.set(
        xlabel="Simulation time (s)",
        ylabel="First initial residual",
        title="Bridge base case — solver residuals",
    )
    ax.grid(True, which="both", alpha=0.25)
    ax.legend()
    fig.tight_layout()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out, dpi=200)
    plt.close(fig)
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()