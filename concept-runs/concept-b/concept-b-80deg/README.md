# Concept B · 80° fairing

![Concept B design drawing showing the full-depth side fairings in red and the open gap between the lower flanges](figures/fairing-design.png)

This was the first Concept B design. Its upper and lower fairing faces form an included angle of 80.28°, rounded to 80° in the figures. The study used the [revised 50° fairing](../concept-b-50deg-revised/).

The available coefficient history contains 110,897 samples through 67.494777 s, in two OpenFOAM output directories (`0` and `67.44526636`). The solver reached 82.55 s, beyond the available coefficient record.

[Download the 80° coefficient files](results/forceCoeffs.tar.gz) · [Compare both geometries over 25–65 s](../#post-processing-results)

## Wake animation

[Watch the 80° fairing velocity animation (MP4)](figures/concept-b-80-degree-velocity.mp4). The clip shows 18 snapshots of velocity magnitude around the deck, from startup to approximately 82 s of simulated time.

## Mesh views

![Full computational domain for the 80° fairing](figures/mesh-domain.png)

![Deck, girder gap and near-wake mesh for the 80° fairing](figures/mesh-deck.png)

![Mesh grading downstream of the 80° fairing](figures/mesh-wake.png)

![Near-wall cells at the upwind fairing tip and lower flange for the 80° fairing](figures/mesh-wall-detail.png)

The mesh shown has 338,516 cells. Its [blockMeshDict](system/blockMeshDict) was regenerated from the trial mesh generator using the inlet and outlet spacing change recorded for the final run. The resulting cell count matches the mesh-check log.
