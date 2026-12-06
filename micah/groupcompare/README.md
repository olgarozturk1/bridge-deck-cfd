# Group coarse run vs Micah's i10_L03 (base case, coarse mesh, 110,572 cells)

Both runs: I = 10 %, L = 0.3 m at the inlet (k = 9.375 m²/s², ω = 18.6339 1/s), k-ω SST, pimpleFoam.
Group data: `results/baseline-deck/coarse/coefficients-0-to-62.csv` on main (4 Dec). Averaged over 25–62 s
(± = batch-mean uncertainty, 5 batches). Plot: `group_vs_micah_coarse.png`.

| | Group coarse | Micah i10_L03 | Difference |
|---|---|---|---|
| Cd | 1.329 ± 0.009 | 1.301 ± 0.007 | +2.2 % |
| Cl | 1.480 ± 0.029 | 1.735 ± 0.019 | −15 % |
| rms Cl | 0.235 ± 0.018 | 0.454 ± 0.003 | −48 % |
| St | 0.132 | 0.152 | −13 % |

## Set-up differences

| | Group | Micah |
|---|---|---|
| decayControl | off | on (kInf 9.375, omegaInf 18.6339) |
| k, ω scheme | upwind | linearUpwind |
| maxCo | 0.5 | 2 |
| nNonOrthogonalCorrectors | 0 | 1 |
| start | impulsive | inlet ramp over 2 s |
| length | 62 s (restarts) | 100 s |

## Interpretation
The sensitivity runs (`../sensitivity`) showed the scheme, maxCo and non-orthogonal-corrector changes each move
the results by less than about 1.5 %. The difference is due to decayControl. Without it the SST inflow turbulence
decays over the 150 m to the deck (6 s travel time): ω → 18.63/(1 + 0.075·18.63·6) ≈ 2.0 1/s,
k → 9.375·(9.4)^(−0.09/0.075) ≈ 0.64 m²/s², i.e. about **I ≈ 2.6 %, L ≈ 0.7 m at the deck** instead of 10 % / 0.3 m.
The group result therefore lies between Micah's L = 1 m run (rms Cl 0.056, St 0.123) and L = 0.3 m run
(rms Cl 0.39, St 0.159), as expected from the length-scale sweep. The group run is also not yet statistically
steady (lift amplitude and drag still drifting).

Fix for the group case (`constant/turbulenceProperties`, inside `RAS`):
```
decayControl    yes;
kInf            9.375;
omegaInf        18.6339;
```
