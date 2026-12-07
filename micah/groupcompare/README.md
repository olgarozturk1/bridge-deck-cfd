# Group coarse run vs Micah's i10_L03 (base case, coarse mesh, 110,572 cells)

Both runs: I = 10 %, L = 0.3 m at the inlet (k = 9.375 m²/s², ω = 18.6339 1/s), k-ω SST, pimpleFoam.
Group data: `results/baseline-deck/coarse/coefficients-0-to-62.csv` on main (4 Dec). Averaged over 40–62 s (after the start-up; corrected 7 Dec, first done from 25 s)
(± = batch-mean uncertainty, 5 batches). Plot: `group_vs_micah_coarse.png`.

| | Group coarse | Micah i10_L03 | Difference |
|---|---|---|---|
| Cd | 1.341 ± 0.008 | 1.310 ± 0.005 | +2.4 % |
| Cl | 1.443 ± 0.025 | 1.747 ± 0.023 | −17 % |
| rms Cl | 0.250 ± 0.016 | 0.450 ± 0.006 | −44 % |
| St (zero crossings) | 0.137 | 0.156 | −12 % |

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
The group result therefore lies between Micah's L = 1 m run (rms Cl 0.049, St 0.124) and L = 0.3 m run
(rms Cl 0.384, St 0.160), as expected from the length-scale sweep. The group run is also not yet statistically
steady (lift amplitude and drag still drifting).

Fix for the group case (`constant/turbulenceProperties`, inside `RAS`):
```
decayControl    yes;
kInf            9.375;
omegaInf        18.6339;
```

---

# Update 6 Dec (origin/main at 89916b9)

## Group adopted the i10_L03 settings
`baseCaseCoarse`, `baseCaseMedium-selected` and `concept-runs/concept-b` now use the same dictionaries as
`i10_L03` / `ms_medium` (decayControl on, linearUpwind k/ω, maxCo 2, maxDeltaT 0.005, 2 s ramp, nNonOrth 1,
tolerances 1e-7 / 1e-6, Aref = lRef = 9.4, endTime 100). Only formatting and the core count (4) differ.
`baseCaseMedium-selected/system/blockMeshDict` is the same 214,223-cell medium grid as `ms_medium`.

## Time-step check at the final settings (Olgar's coarse maxCo 1 run, 0–120 s)
Same coarse mesh and settings as `i10_L03`, maxCo 1 instead of 2. Data: `group_coarse_Co1_0-120.csv`.

| Window | Run | Cd | Cl | rms Cl | St |
|---|---|---|---|---|---|
| 40–100 s | maxCo 1 (group) | 1.3114 | 1.7445 | 0.4532 | 0.1561 |
| 40–100 s | maxCo 2 (i10_L03) | 1.3112 | 1.7463 | 0.4536 | 0.1562 |

All differences ≤ 0.13 %, far below the averaging uncertainty: the result is time-step independent at the
final settings (this replaces the batch-1 check, which was done at the old, nearly steady L = 1 m inflow).
(First compared over 25–100 s, inside the start-up; the 40–100 s window gives the same conclusion.)

## Two different "Concept B" geometries
Both are triangular fairings from the deck corner (±15, 9.4) to the girder flange tip (±11.5, 0):

| | Group concept-b | Micah B |
|---|---|---|
| Apex | (±19, 5.6) | (±23.74, 3.28) |
| Apex angle | 80° | 50° (lower plate 15° to horizontal) |
| Apex outboard of deck edge | 4.0 m | 8.7 m |
| Plate length (both sides) | 29.75 m | 45.73 m (apex trimmed to a 0.35 m flat, 7 Dec) |
| Cost (£200/t, 700 m span) | £11.7M | £17.93M |
| Medium mesh | 208,284 cells (group mesher) | via mesh_concepts.py, R = 1.4 |

Agreed 7 Dec: the 50° fairing (Micah B) is used for B, C and C+. These needed to be agreed (or reported as two separate concepts, e.g. a blunt and a sharp fairing).
