"""Plot OpenFOAM drag/lift histories and time-weighted running means.

Usage: python plot_bridge_forces.py PATH_TO_CASE --start 17 --out plots
Alternatively, pass one forceCoeffs coefficient.dat file.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def read_coefficients(path):
    if path.is_file():
        files = [path]
    else:
        files = sorted(path.glob("postProcessing/forceCoeffs/*/coefficient.dat"),
                       key=lambda f: float(f.parent.name))
    if not files:
        raise ValueError(f"No forceCoeffs coefficient.dat files found at {path}")
    history = np.empty((0, 3))
    for f in files:
        with f.open() as stream:
            for line in stream:
                header = line.lstrip("# ").split()
                if line.startswith("#") and header[:1] == ["Time"] and "Cd" in header and "Cl" in header:
                    break
            else:
                raise ValueError(f"Missing Time, Cd or Cl column in {f}")
        cols = [header.index(key) for key in ("Time", "Cd", "Cl")]
        part = np.loadtxt(f, usecols=cols, ndmin=2)
        if not len(part):
            continue
        if not np.isfinite(part).all() or np.any(np.diff(part[:, 0]) <= 0):
            raise ValueError(f"Non-finite data or unordered times in {f}")
        if len(history):
            # Discard superseded output from the older run after a restart.
            history = history[history[:, 0] <= float(f.parent.name)]
            history = history[history[:, 0] < part[0, 0]]
        history = np.vstack((history, part))
    if len(history) < 2:
        raise ValueError("At least two samples are needed.")
    return history


def window(data, start):
    t = data[:, 0]
    left = max(start, t[0])
    if left >= t[-1]:
        raise ValueError(f"Averaging start must be earlier than {t[-1]:g} s.")
    first = [left, np.interp(left, t, data[:, 1]), np.interp(left, t, data[:, 2])]
    return np.vstack((first, data[t > left]))


def running_mean(data):
    t, values = data[:, 0], data[:, 1:]
    areas = np.diff(t)[:, None] * (values[:-1] + values[1:]) / 2
    return np.cumsum(areas, axis=0) / (t[1:] - t[0])[:, None]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--start", type=float, default=0, help="Start of averaging window in seconds")
    parser.add_argument("--out", type=Path, default=Path("plots"))
    args = parser.parse_args()
    data = read_coefficients(args.case)
    selected = window(data, args.start)
    t0, end = selected[[0, -1], 0]
    means = running_mean(selected)
    args.out.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titlelocation": "left", "axes.grid": True, "grid.alpha": .2})
    labels = [r"Drag coefficient $C_D$", r"Lift coefficient $C_L$"]
    colors = ["#136675", "#9e4329"]
    zoom = t0 > data[0, 0]
    fig, axes = plt.subplots(2, 2 if zoom else 1, squeeze=False, sharex="col",
                             figsize=(10 if zoom else 7.5, 5.8), layout="constrained")
    fig.suptitle("Bridge deck force coefficients", fontsize=16, weight="semibold")
    panels = [(data, "Full history")]
    if zoom:
        panels.append((selected, f"Averaging window  |  {t0:g}–{end:g} s"))
    for col, (series, title) in enumerate(panels):
        axes[0, col].set_title(title, fontsize=11)
        axes[-1, col].set_xlabel("Time (s)")
        for i, label in enumerate(labels):
            ax = axes[i, col]
            ax.plot(series[:, 0], series[:, i+1], color=colors[i], lw=1.3)
            if col == 0 and zoom:
                ax.axvline(t0, color="#60676c", lw=.9, ls="--")
            if col == 0:
                ax.set_ylabel(label)
    fig.savefig(args.out / "force_history.png", dpi=200)
    plt.close(fig)
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8, 5.8), layout="constrained")
    fig.suptitle("Convergence of time-averaged force coefficients", fontsize=15, weight="semibold")
    axes[0].set_title(f"Time-weighted running means from {t0:g} s", fontsize=11)
    for i, ax in enumerate(axes):
        ax.plot(selected[1:, 0], means[:, i], color=colors[i], lw=1.6)
        ax.set_ylabel("Mean " + [r"$C_D$", r"$C_L$"][i])
        ax.plot(end, means[-1, i], "o", color=colors[i], ms=4)
        ax.text(.97, .91, f"At {end:g} s: {means[-1,i]:.4f}", transform=ax.transAxes,
                ha="right", va="top", bbox=dict(facecolor="white", edgecolor="none", alpha=.85))
    axes[-1].set_xlabel("Time (s)")
    fig.savefig(args.out / "force_convergence.png", dpi=200)
    plt.close(fig)
    print(f"{len(data)} samples; {t0:g}–{end:g} s mean Cd={means[-1,0]:.6f}, Cl={means[-1,1]:.6f}")


if __name__ == "__main__":
    main()
