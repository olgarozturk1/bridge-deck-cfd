# Concept G on the revised medium mesh

This run tests the rounded, closed Concept G section using the resolution selected in the [medium baseline](../../baseCaseMedium-selected/). The [earlier Concept G run](../concept-g-original/) used the same external dimensions and a denser, concept-specific mesh.

## Force results through 160 s

The revised medium-mesh run continued from the saved 80 s fields to 160 s. Use the 40–80 s row for a direct comparison with [C](../concept-c/) and [C+](../concept-cplus/). The last two rows compare consecutive groups of three complete lift cycles to check how much the averages changed as the run progressed.

| Averaging window | Mean drag coefficient | Mean lift coefficient | RMS lift fluctuation | Strouhal number |
| --- | ---: | ---: | ---: | ---: |
| 25–65 s · baseline comparison | 0.11688 | −1.01851 | 0.26505 | — |
| 40–80 s · concept comparison | 0.11660 | −1.00100 | 0.27237 | — |
| 56.51–102.26 s · three cycles | 0.11699 | −1.02998 | 0.28387 | 0.02466 |
| 102.26–152.33 s · final three complete cycles | 0.11685 | −1.04221 | 0.29538 | 0.02253 |

Mean drag changed by 0.12% and mean downforce by 1.19% between the two three-cycle windows. RMS lift grew by 4.06% and the Strouhal number fell by 8.65%. The mean loads were more stable over time than the lift amplitude and frequency. In the common 65–100 s window the revised run gave mean lift −1.071 with RMS 0.287. The [original G run](../concept-g-original/RESULTS.md) gave mean lift −1.406 and RMS about 0.00008 on its denser mesh.

![Drag and lift coefficients through 160 s with the restart at 80 s and the final three complete lift cycles marked](figures/force-history-160s.png)

Means are time-weighted and RMS measures fluctuations about each window’s mean. Negative lift indicates downforce. Consecutive upward crossings of the 25–65 s mean lift define complete cycles. The final partial cycle after 152.33 s is included in the history. The cycle frequency uses the number of complete cycles divided by their elapsed time. The Strouhal number uses the 9.4 m deck depth and 25 m/s inlet speed.

[Window statistics](results/window-statistics.csv) · [Individual lift cycles](results/complete-lift-cycles.csv) · [Full drag and lift history, 55,017 samples (CSV, gzip)](results/drag-lift-history.csv.gz)

## Animation

[Download the revised Concept G animation, 80–160 s (AVI)](animations/revised-g-80to160-animation.avi?raw=true)

## Geometry and mesh

![Concept G section dimensions, fairing coordinates and enclosed steel](figures/geometry.png)

The 30 m deck and its two girders sit inside a closed outer skin. On the right, the upper quarter-ellipse connects (15, 9.4) to (20, 5.6) m and the lower quarter-ellipse connects (20, 5.6) to (11.5, 0) m. The left side mirrors the right. The 23 m flat underside includes the 15 m closure and both lower flanges. The fluid sees a single 40 m wide, 9.4 m deep body. All exposed surfaces belong to the `bridge` force patch.

| Mesh property | Earlier Concept G | Revised Concept G | Selected medium baseline |
| --- | ---: | ---: | ---: |
| Cells | 418,288 | 221,650 | 214,223 |
| First-layer target | 2.500 mm | 2.857 mm | 2.857 mm |
| Layers in the 0.36 m wall band | 26 | 22 | 22 |

The revised grid uses the medium baseline’s streamwise and vertical spacing targets outside the body-fitted region. Around the fairings, the cells follow the local wall normal. The closed shape needs a different arrangement and total cell count from the exposed-girder baseline. Wind flows left to right through the 450 m × 300 m domain, with one 1 m cell across the span.

### Full domain and wake

![Full computational domain with the wake view outlined](figures/mesh-domain.png)

![Wake grading downstream of the 40 m section](figures/mesh-wake.png)

### Deck and first wall cells

![Mesh around the full closed deck and both elliptical fairings](figures/mesh-deck.png)

![Mesh close-ups at the upwind fairing nose and the lower junction](figures/mesh-wall.png)

These figures use the exported OpenFOAM points and faces. Independent checks found 221,650 convex hexahedra, one closed loop of 886 bridge faces, and all six specified fairing junctions and noses. First-layer cross-sectional area divided by wall-edge length is 2.857–2.859 mm. The largest internal face non-orthogonality from the exported coordinates is 47.89°. Across faces touching a first-layer cell, the largest adjacent cell-volume ratio is 1.23 or less. In the near wake (20 ≤ x ≤ 80 m and −2 ≤ z ≤ 12 m) the largest is 1.32 or less. The launcher runs the separate OpenFOAM topology and geometry checks before starting the solver.

## Run and monitor

Use the premeshed archive supplied with this case, or check out this directory from the repository. In SlurmLauncher choose OpenFOAM v2606, select the extracted case directory as the working directory, and run `./Allrun` on one node with 56 MPI tasks. The archive includes the native mesh. In a Git checkout, `Allrun` generates it with Python 3 and NumPy on first use. The solver starts after `log.checkMesh` reports `Mesh OK.`.

The solver is `pimpleFoam` with k–ω SST. The inlet ramps to 25 m/s over 2 s. The supplied case runs to 80 s, uses adaptive time steps with a maximum Courant number of 2, and saves full fields every 5 s. The coefficient reference uses a height of 9.4 m and area of 9.4 m² for the 1 m span.

| Output | Where to look |
| --- | --- |
| Solver progress and residuals | `log.pimpleFoam` |
| Drag and lift history | `postProcessing/forceCoeffs/0/coefficient.dat`, columns `Cd` and `Cl` |
| Flow fields | Open `case.foam` in ParaView, select **Decomposed Case**, then **Apply** |
| Comparison statistics | `results-25-65s/summary.csv` |

After a successful run, `./Postprocess` uses the shared 25–65 s window for the mean forces, mean coefficients, lift fluctuations and a shedding-frequency estimate when the lift signal supports one. It runs automatically if NumPy, pandas and Matplotlib are available. Inspect the force history, stationarity, shedding cycles and operating wall y⁺ before interpreting the design comparison.
