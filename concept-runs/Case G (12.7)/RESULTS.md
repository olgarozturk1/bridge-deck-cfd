# Case G (12.7): aerofoil-type fairing, 2D URANS result

Geometry, mesh and solver setup are described in `README.md` in this folder. This file records the finished 100 s run and how it compares with the estimates in the team design document (`Concept_v2`, §3.4 and §4).

## Run

| Item | Value |
|---|---|
| Solver | `pimpleFoam`, kOmegaSST, 4 cores (Scotch) |
| Mesh | 418,288 hexahedral cells, 1 cell across the span; `checkMesh` Mesh OK, max non-orthogonality 48.6 deg, max skewness 1.05 |
| Inlet | ramps from 0 to 25 m/s over 2 s |
| End time | 100 s, 78,132 time steps, maxCo = 2 |
| Time step | 0.005 s at the start, about 0.0012 to 0.0013 s for most of the run (Courant-limited) |
| Wall time | about 15.1 h (54,443 s) |
| Wall y+ on `bridge` (last write) | min 21.4, max 122.2, average 84.1 (wall-function range) |

## Force coefficients

Normalised with U = 25 m/s and lRef = Aref = 9.4 m (the deck depth), the same normalisation as the design document. Lift is positive in +z (up). Moments are about (0, 0, 0).

Averages are time-weighted over 65 to 100 s. Before about 65 s the lift is still drifting (see `figures/force_history.png`), so an average from 30 s gives Cl = -1.369 instead of -1.406.

| Quantity | 65 to 100 s mean |
|---|---|
| Cd | 0.1238 |
| Cl | -1.406 |
| CmPitch | 0.1331 |
| Cl front half / rear half (t = 100 s) | -0.570 / -0.836 |

After 65 s the signals are steady: standard deviation 3e-6 for Cd and 8e-5 for Cl. There is no vortex shedding in this run, so no Strouhal number can be reported.

Over the 700 m span used in the design document (0.5 rho U^2 D S = 2.53 MN per unit coefficient, rho = 1.23 kg/m3): drag 0.313 MN, lift -3.56 MN (downward). Based on the deck width B = 40 m instead of D, Cl_B = -0.33 and Cd_B = 0.029.

Figures: `figures/force_history.png` (Cd and Cl against time, full history and the 65 to 100 s window), `figures/force_convergence.png` (running means from 65 s). Data: `results/forceCoeffs_every_0.5s.csv` (every 0.5 s; the full per-step file is not stored here).

## Structural addition and cost (from Concept_v2)

The base-case deck (30 m deck, 1.4 m thick, on two 8 m I-girders) is unchanged. Concept G only adds steel plate around it:

- On each side, a nose made of two quarter-ellipse arcs: upper 5 m by 3.8 m, lower 8.5 m by 5.6 m, meeting at the nose (x = +-20 m, z = 5.6 m).
- The 15 m bottom plate of Concept C.
- Result: a closed section 40 m wide and 9.4 m deep.
- Added plate length 51.3 m, thickness 0.35 m, steel 8000 kg/m3, span 700 m: 100,500 t (144 t per metre of span).
- Cost: 51.3 m x about 0.392 M GBP per metre of plate = **20.1 M GBP** (200 GBP per tonne).

The design document states that internal supports and the extra cost of curved-plate fabrication are not included, so 20.1 M GBP is a lower bound.

## Comparison with the design-document estimate

| | Concept_v2 estimate | This run |
|---|---|---|
| Cd | 0.40 (range 0.30 to 0.60) | 0.124 |
| Drag over 700 m | 1.0 MN | 0.31 MN |
| Drag reduction vs base | 69 % | about 91 % |
| Drag removed per cost | 115 kN per M GBP | about 149 kN per M GBP |
| Mean lift | not estimated (asymmetry noted) | Cl = -1.41, downward |

The reduction uses the base-case Cd = 1.306 from the design document (a coarse-mesh run, mean over 25 to 100 s). The base case and Concept G were not run with identical mesh and inlet turbulence settings, so the percentage is indicative only. Check the inlet k and omega before comparing: `0/k` and `0/omega` here correspond to about 10 % turbulence intensity, while `notes.md` for the base case records 5 %.

## Limits of this result

- One 2D URANS run at 0 deg wind angle, one mesh. No mesh-sensitivity or turbulence-model comparison has been done (the original README lists it as pending).
- Wall y+ is 21 to 122, so the near-wall flow is modelled with wall functions, not resolved.
- The steady result gives no information on vortex-induced vibration.
- The sign and size of the mean lift depend on the asymmetric upper and lower fairings; the pressure distribution on the surface has not been plotted yet.
- Velocity and pressure fields were not post-processed at the time of writing (`reconstructPar` and ParaView images are still to be added).
