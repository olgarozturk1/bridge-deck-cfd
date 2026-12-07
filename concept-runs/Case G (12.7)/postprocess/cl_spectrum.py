#!/usr/bin/env python3
"""Shedding frequency and Strouhal number from an OpenFOAM forceCoeffs file.
Usage: python3 cl_spectrum.py coefficient.dat --t0 40 [--t1 120] [--D 9.4] [--U 25] [--fn 0.15 0.2 0.3]
t0 = start of the statistically steady window (after the start-up transient)."""
import argparse, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

def load(path):
    names = None
    for line in open(path):
        if line.startswith('#') and 'Time' in line: names = line[1:].split()
    d = np.loadtxt(path, comments='#')
    return {n: d[:, i] for i, n in enumerate(names)}

def peak(t, y, pad=8):
    dt = np.median(np.diff(t)); n = int((t[-1]-t[0])/dt)
    tu = t[0] + dt*np.arange(n); yu = np.interp(tu, t, y); yu = (yu-yu.mean())*np.hanning(n)
    N = pad*n; f = np.fft.rfftfreq(N, dt); P = np.abs(np.fft.rfft(yu, N))**2
    k = np.argmax(P[1:])+1
    if 1 <= k < len(P)-1:                       # parabolic refinement of the peak
        a, b, c = np.log(P[k-1:k+2]+1e-300); k = k + 0.5*(a-c)/(a-2*b+c)
    return f, P, k*(f[1]-f[0]), dt

ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('--t0', type=float, required=True)
ap.add_argument('--t1', type=float, default=None); ap.add_argument('--D', type=float, default=9.4)
ap.add_argument('--U', type=float, default=25.0); ap.add_argument('--fn', type=float, nargs='*', default=[0.1, 0.15, 0.2, 0.3, 0.4])
ap.add_argument('--out', default='cl_spectrum.png'); a = ap.parse_args()
c = load(a.file); t = c['Time']; m = (t >= a.t0) & (t <= (a.t1 or t[-1]))
t, cl, cd = t[m], c['Cl'][m], c['Cd'][m]
f, P, fs, dt = peak(t, cl); fd = peak(t, cd)[2]
T = t[-1]-t[0]; cycles = fs*T
print(f'window {t[0]:.1f}-{t[-1]:.1f} s ({T:.1f} s)')
print(f'Cd mean {cd.mean():.3f}   Cl mean {cl.mean():.3f}   Cl rms {cl.std():.3f}   Cd rms {cd.std():.3f}')
print(f'Cl peak frequency f_s = {fs:.4f} Hz  ->  St = f_s D / U = {fs*a.D/a.U:.4f}')
print(f'Cd peak frequency = {fd:.4f} Hz  (ratio to f_s = {fd/fs:.2f}; about 2 means drag oscillates at twice the shedding frequency)')
print(f'cycles in window = {cycles:.1f}' + ('   WARNING: fewer than 10 cycles' if cycles < 10 else ''))
print(f'frequency resolution of the window 1/T = {1/T:.4f} Hz ({100/cycles:.0f} % of f_s)')
print('U_res = f_n D / St [m/s]:', {fn: round(float(fn*a.D/(fs*a.D/a.U)), 1) for fn in a.fn})
fig, (x, y) = plt.subplots(1, 2, figsize=(10, 3.4))
x.plot(t, cl, lw=.8); x.set_xlabel('t [s]'); x.set_ylabel('$C_L$')
y.semilogy(f*a.D/a.U, P/P.max()); y.set_xlim(0, .5); y.set_xlabel('St = fD/U'); y.set_ylabel('PSD of $C_L$ (normalised)')
y.axvline(fs*a.D/a.U, c='r', ls='--'); fig.tight_layout(); fig.savefig(a.out, dpi=130)
