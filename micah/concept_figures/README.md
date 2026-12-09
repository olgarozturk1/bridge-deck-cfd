# Concept comparison figures (state 8 Dec 2026)

All runs: 2D URANS k-ω SST (pimpleFoam), I = 10 %, L = 0.3 m, decayControl, medium mesh level, maxCo 2,
U = 25 m/s, coefficients on the deck depth D = 9.4 m (A = 9.4 m² per metre). Averaged over 40–80 s
(G: 60–100 s, it settles later). Base = `meshstudy/ms_medium`. Done so far: Base, A++, B (50°), B 80° (group, own mesh, to 67 s), C, C+, G.
A is running; A+ and B still to run. Regenerate with `compare_concepts.py` and `concept_extra_plots.py`
in `concept-runs/`, then copy here.

| File | Shows |
|---|---|
| `01_coefficients_bar.png` | mean Cd, mean Cl, rms Cl and St for every finished case |
| `02_force_time_histories.png` | Cd and Cl against time (settling and shedding; grey = averaging window) |
| `03_cost_vs_drag.png` | Cd against added-steel cost, and drag reduction per £M |
| `04_lift_spectra.png` | lift spectra: sharp peak = regular vortex shedding (St); flat = no shedding |
| `05_cost_table.png` | added steel length, weight and cost of each concept (£200/t, 700 m span) |
| `concept_results_table.md` | the numbers behind the plots, with the settling check |
| `geometry/` | cross-sections: A, A+ (`A_plus`), A++ (`A_plus_plus`), B, C, C+ (`C_plus`), G |
| `group_runs/` | the group's own figures: A++ flow fields at 80 s (speed, vorticity, pressure) and loads; G force history |

Notes
- A, A+, A++: nose tip trimmed to a 0.1 m flat; A+, A++: skirt built from straight plates (≤ 0.25 m from the
  smooth curve). B, C, C+: fairing apex trimmed to a 0.35 m flat. (Knife-edge tips gave degenerate cells.)
- G (group's aerofoil fairing) uses its own finer mesh (418,288 cells) and 0.5 s force sampling; its cost is
  the group's figure (a lower bound: curved plates). Compare it with care.
- Mean lift and moment are the least reliable outputs of 2D URANS; drag and the trends between shapes are
  the most reliable.
