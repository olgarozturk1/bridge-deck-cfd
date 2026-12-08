"""Recompute the validation tables from the supplied OpenFOAM time histories."""
from pathlib import Path
import csv
import gzip
import io
import numpy as np

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
TRAPEZOID = getattr(np, "trapezoid", None)
if TRAPEZOID is None:
    TRAPEZOID = np.trapz


def window_mean(time, values, start, end):
    if start < time[0] or end > time[-1] or not np.all(np.diff(time) > 0):
        raise ValueError("The history must cover the averaging window in time order.")
    ticks = np.r_[start, time[(time > start) & (time < end)], end]
    return TRAPEZOID(np.interp(ticks, time, values), ticks) / (end - start)


def write_csv(name, header, rows):
    with (RESULTS / name).open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def deck_loads():
    path = ROOT / "bridge-deck/postProcessing/deckCoeffs/0/coefficient.dat"
    if path.exists():
        history = np.loadtxt(path, usecols=(0, 1, 4))
    else:
        with gzip.open(str(path) + ".gz", "rt") as stream:
            history = np.loadtxt(stream, usecols=(0, 1, 4))
    time, drag, lift = history.T
    # Digitised centres of the 8.7% diamond markers at zero incidence, Figure 8(a,b).
    quantities = [("Cd", drag, 1.348170233243082), ("Cl", lift, 1.4357146584261455)]
    rows = []
    for start in [0.5, 0.75]:
        for name, values, reference in quantities:
            mean = window_mean(time, values, start, 1.0)
            error = 100 * (mean / reference - 1)
            rows.append([name, start, 1.0, f"{mean:.8f}", f"{reference:.4f}", f"{error:.2f}"])
    write_csv("force-comparison.csv",
              ["coefficient", "start_s", "end_s", "cfd_time_weighted_mean", "experiment_digitised", "difference_percent"],
              rows)


def inflow_probes():
    probes = ROOT / "empty-tunnel/postProcessing/inflowProbes/0"
    velocity = np.loadtxt(io.StringIO((probes / "U").read_text().replace("(", "").replace(")", "")))
    kinetic = np.loadtxt(probes / "k")
    omega = np.loadtxt(probes / "omega")
    time = velocity[:, 0]
    if not np.array_equal(time, kinetic[:, 0]) or not np.array_equal(time, omega[:, 0]):
        raise ValueError("Probe time stamps differ.")
    rows = []
    for index, x in enumerate([-0.3, 0.0]):
        components = velocity[:, 1 + 3 * index : 4 + 3 * index]
        speed = np.linalg.norm(components, axis=1)
        k = kinetic[:, 1 + index]
        intensity = 100 * np.sqrt(2 * k / 3) / speed
        values = [speed, k, omega[:, 1 + index], intensity]
        means = [f"{window_mean(time, column, 0.5, 1.0):.6f}" for column in values]
        rows.append([index, x, 0.025, 0.005, 0.5, 1, *means])
    write_csv("empty-tunnel-probes.csv",
              ["probe", "x_m", "y_m", "z_m", "start_s", "end_s", "speed_m_s", "k_m2_s2", "omega_s_inverse", "energy_equivalent_intensity_percent"],
              rows)


if __name__ == "__main__":
    RESULTS.mkdir(exist_ok=True)
    deck_loads()
    inflow_probes()
