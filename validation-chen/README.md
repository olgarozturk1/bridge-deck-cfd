# Chen bridge-deck validation

This case compares OpenFOAM with the stationary open-section bridge deck tested by Chen, Mannini, Bartoli and Thiele (2019). At zero incidence and a deck-depth Reynolds number of 60,000, the simulation overpredicts mean drag by approximately **13%** and underpredicts mean lift by approximately **28%**. The empty-tunnel check reproduces the experimental turbulence energy at the deck location to within **0.08 percentage points**.

![Empty-tunnel turbulence intensity and mean bridge loads compared with the GridX94 experiment](figures/chen-validation-comparison.png)

## Mean deck loads

| Coefficient | CFD, 0.50–1.00 s | CFD, 0.75–1.00 s | GridX94 experiment | Difference, 0.50–1.00 s |
| --- | ---: | ---: | ---: | ---: |
| Mean drag, Cd | 1.525 | 1.525 | ≈1.35 | +13% |
| Mean lift, Cl | 1.027 | 1.028 | ≈1.44 | −28% |

The experimental values are digitised from the 8.7% diamond markers at 0° in Figure 8(a,b). The CFD means use trapezoidal integration of the total coefficients over physical time, with interpolation at the window boundaries. Percentage differences use the digitised experimental values before rounding. The second averaging window gives a sensitivity check. The load-history figure separately highlights 13 complete lift cycles. The table uses the fixed windows shown in its headings. The principal discrepancy is the magnitude of the upward mean lift.

The 2D deck mesh contains 269,382 cells with one cell across the span. The case uses the k–ω SST model and a reference speed of 15 m/s, deck depth of 0.06 m, modelled span of 0.01 m, reference area of 0.0006 m² and kinematic viscosity of 1.5 × 10⁻⁵ m²/s. Drag acts along +x and positive lift along +y in this case. The experimental Strouhal values in Figure 8(c) were obtained at a different Reynolds number of 20,000.

[Force comparison CSV](results/force-comparison.csv) · [Full coefficient history, 50,500 samples](bridge-deck/postProcessing/deckCoeffs/0/coefficient.dat.gz) · [Load history figure](figures/chen-load-history.png) · [Deck geometry and mesh](figures/chen-mesh-geometry.png)

## Empty-tunnel inflow check

The empty-tunnel run uses the same inlet velocity and turbulence fields as the deck case. Two probes sampled velocity U, turbulent kinetic energy k and specific dissipation rate ω every 0.005 s. Values below are time-weighted over 0.50–1.00 s. Both probes were at y = 0.025 m and z = 0.005 m.

| Location | x (m) | Speed (m/s) | k (m²/s²) | ω (s⁻¹) | Energy-equivalent intensity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Upstream probe | −0.30 | 15.00 | 2.23054 | 65.3928 | 8.13% |
| Deck-position probe | 0.00 | 15.00 | 1.99532 | 59.0542 | 7.69% |

The inlet value of k corresponds to 9.41% using I = √(2k/3)/U. Chen’s Table 1 reports a longitudinal intensity of 8.7% for GridX94, with lateral and vertical intensity ratios of 0.82 and 0.85. Combining the three components gives 8.7% × √[(1 + 0.82² + 0.85²)/3] = **7.77%**. The corresponding modelled value is **7.69%**. This agreement concerns the total turbulence energy at the deck position. The probes do not establish a match in the individual fluctuation components or the turbulence spectrum.

[Probe summary CSV](results/empty-tunnel-probes.csv) · [Raw time histories](empty-tunnel/postProcessing/inflowProbes/0/) · [Upstream turbulence figure from the deck case](figures/chen-upstream-turbulence.png)

To regenerate both CSVs, run `python3 compare.py` from this folder with NumPy installed. [Post-processing script](compare.py).

## OpenFOAM case files

- [Bridge deck](bridge-deck/) contains the initial and boundary conditions, transport and turbulence settings, solver controls, supplied mesh in `constant/polyMesh/`, final fields at 1 s and the coefficient history. The supplied field export contains the 1 s snapshot. The coefficient history covers the full run.
- [Empty tunnel](empty-tunnel/) contains the initial fields, mesh generator dictionary, solver settings, launch script and probe histories. The mesh is generated with `blockMesh` in this case.
- Large mesh files, final fields and the coefficient record are losslessly gzip-compressed. After cloning, to expand them in place from this folder, run `find bridge-deck -type f -name '*.gz' -exec gunzip -- {} +`.

## Experimental reference

Chen, C., Mannini, C., Bartoli, G. and Thiele, K. (2019). *Wind tunnel test on the galloping instability of a bridge deck with open cross section*. 16th D-A-CH conference of the Windtechnologische Gesellschaft. Table 1 gives the turbulence characteristics. Figure 8(a,b) gives the mean loads at Re = 60,000. [Full paper, University of Florence](https://flore.unifi.it/bitstream/2158/1175463/1/WtG2019_Full-text_CongChen_TU-Braunschweig.pdf).
