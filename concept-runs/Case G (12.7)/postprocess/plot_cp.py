"""Surface pressure coefficient on the bridge patch from system/bridgeCp output.

Cp = (p - pInf) / (0.5 * UInf**2), with p the kinematic pressure (outlet
reference 0, so pInf = 0) and UInf = 25 m/s, so density cancels.

Usage (after running postProcess -func bridgeCp, see system/bridgeCp):
    python plot_cp.py PATH_TO_CASE --start 60 --out plots

Reads PATH_TO_CASE/postProcessing/bridgeCp/<time>/*.raw (columns x y z p),
averages every time at or after --start, and writes
    plots/cp_surface.png   mean Cp against x for the upper and lower surfaces
    plots/cp_surface.csv   x, z, mean Cp, std Cp, min Cp, max Cp per wall face
Only the written times (every 5 s) are available, so the average uses few
samples; treat the standard deviation column as a check on how steady Cp is.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def find_snapshots(case, folder):
    base = case / "postProcessing" / folder
    snaps = []
    for d in base.iterdir() if base.is_dir() else []:
        try:
            t = float(d.name)
        except ValueError:
            continue
        files = sorted(d.glob("*.raw"))
        # Keep the pressure file only (name starts with p_ or p.).
        files = [f for f in files if f.name.split("_")[0] in ("p", "p.raw")] or files
        if files:
            snaps.append((t, files[0]))
    if not snaps:
        raise ValueError(f"No .raw files under {base}. Run postProcess -func bridgeCp first.")
    return sorted(snaps)


def read_snapshot(path):
    data = np.loadtxt(path, comments="#", ndmin=2)
    if data.shape[1] < 4:
        raise ValueError(f"{path} needs columns x y z p")
    return data[:, :4]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("case", type=Path)
    ap.add_argument("--start", type=float, default=0, help="first time (s) included in the average")
    ap.add_argument("--folder", default="bridgeCp", help="directory under postProcessing")
    ap.add_argument("--U", type=float, default=25.0, help="reference speed UInf (m/s)")
    ap.add_argument("--zmid", type=float, default=4.7, help="z (m) separating upper and lower surfaces")
    ap.add_argument("--out", type=Path, default=Path("plots"))
    args = ap.parse_args()

    snaps = [(t, f) for t, f in find_snapshots(args.case, args.folder) if t >= args.start]
    if not snaps:
        raise ValueError(f"No snapshot at or after t = {args.start:g} s.")
    first = read_snapshot(snaps[0][1])
    stack = []
    for t, f in snaps:
        d = read_snapshot(f)
        if d.shape != first.shape or not np.allclose(d[:, :3], first[:, :3], atol=1e-6):
            raise ValueError(f"Face order or count at t = {t:g} s differs from the first snapshot.")
        stack.append(d[:, 3] / (0.5 * args.U**2))
    cp = np.array(stack)
    mean, std = cp.mean(axis=0), cp.std(axis=0)
    x, z = first[:, 0], first[:, 2]

    args.out.mkdir(parents=True, exist_ok=True)
    order = np.argsort(x)
    table = np.column_stack((x[order], z[order], mean[order], std[order], cp.min(axis=0)[order], cp.max(axis=0)[order]))
    np.savetxt(args.out / "cp_surface.csv", table, delimiter=",", header="x,z,Cp_mean,Cp_std,Cp_min,Cp_max", comments="")

    upper = z >= args.zmid
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.alpha": .2})
    fig, ax = plt.subplots(figsize=(8, 4.6), layout="constrained")
    for mask, label, color in ((upper, f"upper surface (z >= {args.zmid:g} m)", "#136675"),
                               (~upper, f"lower surface (z < {args.zmid:g} m)", "#9e4329")):
        i = np.flatnonzero(mask)
        i = i[np.argsort(x[i])]
        ax.plot(x[i], mean[i], ".", ms=3, color=color, label=label)
    ax.invert_yaxis()  # suction (negative Cp) plotted upwards
    ax.set_xlabel("x (m)")
    ax.set_ylabel(r"Mean pressure coefficient $C_p$ (axis inverted)")
    ax.set_title(f"Bridge surface $C_p$, {snaps[0][0]:g}-{snaps[-1][0]:g} s, {len(snaps)} snapshots", loc="left")
    ax.legend(frameon=False)
    fig.savefig(args.out / "cp_surface.png", dpi=200)
    plt.close(fig)

    imax, imin = np.argmax(mean), np.argmin(mean)
    print(f"{len(snaps)} snapshots, {len(x)} wall faces")
    print(f"max Cp {mean[imax]:.3f} at x = {x[imax]:.2f}, z = {z[imax]:.2f}")
    print(f"min Cp {mean[imin]:.3f} at x = {x[imin]:.2f}, z = {z[imin]:.2f}")
    print(f"mean std over snapshots {std.mean():.3f}")


if __name__ == "__main__":
    main()
