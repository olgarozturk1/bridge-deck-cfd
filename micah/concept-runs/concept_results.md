# Concepts vs base case (medium mesh, average 40-80 s)

| Case | Window [s] | Cost [£M] | Cd | ΔCd | Cl | rms Cl | Cm (pitch) | St | drag [kN/m] | ΔCd per £M |
|---|---|---|---|---|---|---|---|---|---|---|
| Base | 40-80 | 0.00 | 1.300 ± 0.005 | +0.0 % | +1.737 | 0.460 | +1.897 | 0.157 | 4.70 | - |
| A | 40-80 | 3.16 | 1.167 ± 0.005 | -10.2 % | +1.579 | 0.390 | +2.923 | 0.161 | 4.21 | 3.24 % |
| A++ | 40-80 | 7.47 | 0.598 ± 0.001 | -54.0 % | -0.396 | 0.133 | +0.498 | 0.204 | 2.16 | 7.23 % |
| E | 40-80 | 6.85 | 1.039 ± 0.004 | -20.0 % | +0.390 | 0.514 | +1.497 | 0.167 | 3.75 | 2.92 % |
| B | 40-80 | 17.93 | 0.338 ± 0.000 | -74.0 % | -1.989 | 0.100 | -0.784 | 0.297 | 1.22 | 4.13 % |
| B 80° | 40-67 | 11.66 | 0.536 ± 0.003 | -58.8 % | -0.511 | 0.241 | +0.928 | 0.212 | 1.94 | 5.04 % |
| C | 40-80 | 23.81 | 0.306 ± 0.000 | -76.5 % | -2.035 | 0.101 | -0.906 | 0.346 | 1.10 | 3.21 % |
| C+ | 40-80 | 26.16 | 0.476 ± 0.002 | -63.4 % | -1.050 | 0.025 | -0.227 | - | 1.72 | 2.42 % |
| G fine | 60-100 | 20.10 | 0.124 ± 0.000 | -90.5 % | -1.406 | 0.000 | +0.133 | - | 0.45 | 4.50 % |

Settling check (10 s block means of Cd):
- Base: 40-50 s 1.302, 50-60 s 1.305, 60-70 s 1.297, 70-80 s 1.294
- A: 40-50 s 1.160, 50-60 s 1.163, 60-70 s 1.175, 70-80 s 1.167
- A++: 40-50 s 0.598, 50-60 s 0.597, 60-70 s 0.596, 70-80 s 0.599
- E: 40-50 s 1.032, 50-60 s 1.048, 60-70 s 1.037, 70-80 s 1.040
- B: 40-50 s 0.338, 50-60 s 0.338, 60-70 s 0.338, 70-80 s 0.338
- B 80°: 40-50 s 0.537, 50-60 s 0.541
- C: 40-50 s 0.306, 50-60 s 0.306, 60-70 s 0.306, 70-80 s 0.306
- C+: 40-50 s 0.472, 50-60 s 0.474, 60-70 s 0.475, 70-80 s 0.483
- G fine: 60-70 s 0.124, 70-80 s 0.124, 80-90 s 0.124, 90-100 s 0.124

G is the aerofoil fairing rebuilt on the concept mesh (238,356 cells, 2.86 mm first cell, as A++, B, C, E), costed with the same formula as the other concepts (51.10 m of plate, £20.03M) and averaged 60-100 s like G fine.
G fine (Yuqi's run of the aerofoil fairing) uses its own finer mesh (418,288 cells, 2.5 mm first cell) and only 0.5 s force sampling, and settles later (lift drifts until ~60 s), so it is averaged over 60-100 s; its cost (£20.1M) is the group's figure. A++ was run by the group on the concept mesh with only the far-field bottom-row grading changed (0.3 -> 0.7). B was run by the group (56 cores, HPC) on the concept mesh, settings identical. B 80° is the group's first Concept B (80° fairing, own 338,516-cell mesh, data only to 67.5 s, averaged 40-67 s, cost £11.66M for 29.75 m of plate).


Cl > 0 is upward lift, Cl < 0 downforce. Cm is the pitching moment about the +y axis through (0, 0, 0) (OpenFOAM sign convention). Reference: U = 25 m/s, D = 9.4 m, A = 9.4 m² per metre span, ρ = 1.23 kg/m³. St = fD/U; '-' = no clear shedding (rms Cl < 0.05).
