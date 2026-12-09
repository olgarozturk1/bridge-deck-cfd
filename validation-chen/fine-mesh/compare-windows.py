"""Compare the two settled-time windows and the matched baseline window."""
import bisect
import csv
import math
from pathlib import Path

CASE = Path(__file__).resolve().parent
BASELINE = (1.52501676, 1.02728127)  # Original 0.50–1.00 s time-weighted means.
EXPERIMENT = (1.348170233243082, 1.4357146584261455)  # Figure 8 diamonds at 0°.


def read_history():
    root = CASE / "postProcessing/deckCoeffs"
    records = {}
    files = sorted(root.glob("*/coefficient.dat"), key=lambda p: float(p.parent.name))
    for path in files:
        # After a restart the later segment supersedes samples past its start.
        start = float(path.parent.name)
        records = {t: values for t, values in records.items() if t <= start}
        cols = None
        with path.open() as stream:
            for line in stream:
                tokens = line.split()
                if tokens[:2] == ["#", "Time"]:
                    cols = [tokens[1:].index(name) for name in ("Time", "Cd", "Cl")]
                elif tokens and not tokens[0].startswith("#"):
                    if cols is None:
                        raise ValueError(f"Missing coefficient header in {path}")
                    t, drag, lift = (float(tokens[i]) for i in cols)
                    if not all(math.isfinite(x) for x in (t, drag, lift)):
                        raise ValueError(f"Non-finite coefficient row in {path}")
                    records[t] = (drag, lift)
    if not records:
        raise ValueError("No deckCoeffs history found")
    return sorted(records), records


def window(times, values, start, end):
    if times[0] > start or times[-1] < end:
        raise ValueError(f"Incomplete history for {start}–{end} s")
    first = bisect.bisect_right(times, start) - 1
    last = bisect.bisect_left(times, end)
    total = [0.0, 0.0]
    for i in range(first, last):
        t0, t1 = times[i:i + 2]
        if t1 - t0 > 2.01e-5:  # maxDeltaT = 2e-5, one coefficient row per step
            raise ValueError(f"Missing coefficient samples near {t0} s")
        a, b = max(start, t0), min(end, t1)
        midpoint_fraction = (0.5 * (a + b) - t0) / (t1 - t0)
        for j in range(2):
            v0, v1 = values[t0][j], values[t1][j]
            total[j] += (b - a) * (v0 + midpoint_fraction * (v1 - v0))
    return [v / (end - start) for v in total]


def main():
    times, values = read_history()
    early = window(times, values, 0.50, 1.00)
    late = window(times, values, 1.00, 1.50)
    target = CASE / "window-means.csv"
    with target.with_suffix(".tmp").open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["quantity", "original_0.5_to_1", "fine_0.5_to_1", "fine_1_to_1.5",
                         "chen_experiment", "mesh_change_pct_same_window",
                         "fine_window_change_pct", "fine_vs_experiment_pct_0.5_to_1"])
        for j, name in enumerate(("Cd", "Cl")):
            mesh = 100 * (early[j] / BASELINE[j] - 1)
            drift = 100 * (late[j] / early[j] - 1)
            err = 100 * (early[j] / EXPERIMENT[j] - 1)
            writer.writerow([name, BASELINE[j], early[j], late[j], EXPERIMENT[j], mesh, drift, err])
            print(f"{name}: original {BASELINE[j]:.4f}, fine {early[j]:.4f}, "
                  f"late fine {late[j]:.4f}; mesh change {mesh:+.2f}%, window change {drift:+.2f}%")
    target.with_suffix(".tmp").replace(target)


if __name__ == "__main__":
    main()
