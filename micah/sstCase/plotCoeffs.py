import numpy as np, matplotlib.pyplot as plt, glob, os

# join forceCoeffs output from the first run and any restarts
files = sorted(glob.glob("postProcessing/forceCoeffs/*/coefficient.dat"),
               key=lambda f: float(os.path.basename(os.path.dirname(f))))
names = [l for l in open(files[0]) if l.startswith("#")][-1][1:].split()
d = np.vstack([np.loadtxt(f, ndmin=2) for f in files])
d = d[np.argsort(d[:, 0])]; d = d[np.r_[True, np.diff(d[:, 0]) > 0]]
t, Cd, Cl = d[:, 0], d[:, names.index("Cd")], d[:, names.index("Cl")]

t0 = 17.0                               # 2 s inlet ramp + ~15 s start-up
m = t >= t0
q = 0.5 * 1.23 * 25**2 * 9.4            # 3613.6 N per metre of span

def stats(c, nb=5):
    """mean, rms, and uncertainty of the mean from nb equal-length batches"""
    b = np.array_split(c, nb); bm = np.array([x.mean() for x in b])
    return c.mean(), c.std(), bm.std(ddof=1) / np.sqrt(nb)

for name, c in (("Cd", Cd[m]), ("Cl", Cl[m])):
    mu, rms, err = stats(c)
    print(f"mean {name} = {mu:.3f} +/- {err:.3f}   rms {rms:.3f}   -> {mu*q/1e3:.2f} kN/m, {mu*q*700/1e6:.2f} MN over 700 m")
print(f"averaging window {t0:g}-{t[-1]:g} s")

# the time step varies (adjustTimeStep), so resample to a uniform grid for the FFT
tu = np.arange(t[m][0], t[m][-1], 0.01); c = np.interp(tu, t[m], Cl[m]); c -= c.mean()
fr = np.fft.rfftfreq(c.size, 0.01); P = np.abs(np.fft.rfft(c)); k = fr > 0.1
fs = fr[k][P[k].argmax()]       # ignore drift below 0.1 Hz
print(f"dominant lift frequency {fs:.3f} Hz, St = f H / U = {fs*9.4/25:.3f}")

fig, ax = plt.subplots(3, 1, sharex=True, figsize=(9, 8))
for a, y, n in zip(ax[:2], (Cd, Cl), ("$C_D$", "$C_L$")):
    a.plot(t, y, lw=0.6); a.axvspan(t0, t[-1], color="0.9"); a.set_ylabel(n); a.grid(alpha=.3)
for y, n in ((Cd, "$C_D$"), (Cl, "$C_L$")):
    ax[2].plot(t[m], np.cumsum(y[m]) / np.arange(1, m.sum() + 1), label="running mean " + n)
ax[2].legend(); ax[2].grid(alpha=.3); ax[2].set_xlabel("time [s]")
ax[0].set_title("Group mesh, pimpleFoam k-omega SST, U = 25 m/s")
fig.tight_layout(); fig.savefig("forceCoeffs.png", dpi=150)
