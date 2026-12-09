# Selected medium baseline

This is the 214,223-cell baseline used for deck-design comparisons. The figures show the geometry and graded cell spacing from this case’s [blockMeshDict](system/blockMeshDict).

## Drag and lift history

Micah’s [medium mesh-study run](https://github.com/olgarozturk1/bridge-deck-cfd/tree/605a3f7ddc7e5337c9b23b796641d130218c14dd/micah/meshstudy/ms_medium) used the same 214,223-cell mesh and inlet turbulence settings as this baseline. Its [full OpenFOAM coefficient history](results/coefficient.dat) contains 86,710 samples through 80 s, including total drag, lift and pitching moment. Positive drag acts downstream (+x) and positive lift acts upward (+z).

![Drag and lift coefficients from startup to 80 s on the selected medium mesh](figures/medium-load-history.png)

The shaded interval covers nine complete lift cycles. Dashed lines show the time-weighted means over those cycles. The 25–65 s row uses the same interval as the [Concept B comparison](../concept-runs/concept-b/#post-processing-results). RMS lift fluctuation is measured about each window’s own mean.

| Averaging window | Mean Cd | Mean Cl | RMS lift fluctuation |
| --- | ---: | ---: | ---: |
| 25–65 s · concept comparison | 1.28871 | 1.70145 | 0.46521 |
| 56.0043–77.5526 s · nine-cycle GCI window | 1.29807 | 1.74296 | 0.45968 |

The Strouhal number over the nine-cycle window is 0.15704. [Three-mesh window statistics](../GCI%20study/window_statistics.csv)

### Solver residuals

The archived 80 s medium run contains the coefficient history only. The residuals below belong to Micah’s [earlier 30 s run](https://github.com/olgarozturk1/bridge-deck-cfd/tree/605a3f7ddc7e5337c9b23b796641d130218c14dd/micah/sstMedium) on the same mesh. That run used different inlet turbulence values and upwind transport for the turbulence equations. Use this plot only to assess the earlier run.

![Initial and final residual ranges for Ux, Uz, k, omega and pressure in the earlier 30 s medium-mesh run](figures/earlier-medium-residuals.png)

[Download all 35,159 residual records for the earlier run](results/earlier-sstMedium-30s/solverInfo.dat).

## Deck and near-wake mesh

The side view marks the gap between the two girders (A) and the wake downstream of the deck (B).

![Selected medium mesh around the deck, with the girder gap and near wake labelled](figures/medium-annotated-deck-and-wake.png)

## Deck geometry

The 30 m wide deck sits on two I-girders spaced 19 m centre to centre. The slab is 1.4 m thick and the overall depth is 9.4 m.

![Dimensioned cross-section of the deck and its two I-girders](figures/medium-deck-geometry.png)

## Domain and near wake

The domain is 450 m long and 300 m high, with one cell across the 1 m span. Wind enters from the left along +x. The detail shows the first 60 m of wake downstream of the deck.

![Full medium-mesh domain with the wind direction and wake detail outlined](figures/medium-full-domain.png)

![Medium mesh extending two deck widths downstream, with the generator’s target cell spacings at three streamwise positions](figures/medium-downstream-wake-spacing.png)

[View the domain and wake side by side](figures/medium-domain-and-wake.png).

## Mesh at the steel surface

The 0.36 m band around the steel has 22 layers. At the underside of the upstream lower flange, the first cell measures 2.857 mm normal to the wall.

![Full deck section and enlarged leading corner of the upstream lower flange](figures/medium-bridge-section-and-flange.png)

[View the first-cell thickness measurement](figures/medium-lower-flange.png).

See the [mesh generation and check instructions](MESH.md) and the [three-mesh GCI study](../GCI%20study/).
