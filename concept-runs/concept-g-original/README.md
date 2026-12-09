# Concept G — aerofoil-type fairing

The external wall follows Figure 3 and §3.4 of the [team design drawing](https://github.com/olgarozturk1/bridge-deck-cfd/blob/89916b9/concept-runs/concept-b/Concept_v2.pdf). On the right, two quarter ellipses connect (15, 9.4) and (11.5, 0) to the nose at (20, 5.6) m. The left side mirrors the right. The deck top, exposed lower flanges and bottom closure form flat surfaces. The dimensions describe the external skin, giving a 40 m wide, 9.4 m deep closed section. All exposed surfaces belong to the bridge force patch.

## Results

The original 418,288-cell run reached 100 s. The table uses the settled **65–100 s** window at a wind speed of 25 m/s. The coefficients use the 9.4 m deck depth as the reference length and 9.4 m² as the reference area for a 1 m span.

| Quantity | Original Concept G |
| --- | ---: |
| Mean drag coefficient, Cd | 0.1238 |
| Mean lift coefficient, Cl (negative is downforce) | −1.406 |
| RMS lift fluctuation about the window mean | ≈ 0.00008 |
| RMS drag fluctuation about the window mean | ≈ 0.000003 |
| Mean pitching moment coefficient, CmPitch | 0.1331 |
| Strouhal number, St | Undetermined |

![Original Concept G drag and lift coefficients through 100 s, including the 65–100 s averaging window](figures/force_history.png)

The lift settled to nearly constant downforce. The force history showed no identifiable periodic shedding frequency from which to calculate St. The revised medium-mesh run produced oscillating lift for the same geometry. [Revised G results](../concept-g-revised/#force-results-through-160-s)

[Detailed results](RESULTS.md) · [Coefficient history sampled every 0.5 s (CSV)](results/forceCoeffs_every_0.5s.csv)

## Geometry

![Concept G cross-section showing the wind direction, deck slab, girders, curved fairings and bottom closure plate](figures/concept_g_cross_section.png)

The curved fairings and the bottom closure plate (green) enclose the original deck and girders (grey).

![Dimensioned Concept G cross-section showing a 40 m overall width, 9.4 m depth and the coordinates defining the right fairing](figures/concept_g_dimensions.png)

The 23 m flat underside includes the 15 m closure plate and two 4 m lower flanges. Points A, B and C locate the upper junction, nose and lower junction of the right fairing. The left fairing mirrors these points across x = 0.

## Mesh and solver

The 450 × 300 × 1 m domain has one cell in the spanwise direction. A body-fitted mesh follows the rounded shoulders with 26 layers along the surface normals across a 0.36 m band. The target first-cell thickness is 2.50 mm and adjacent layers grow by a factor of 1.1173. The selected baseline medium mesh used 22 layers with a 2.86 mm first cell. The extra resolution around G's fairings and wake is specific to this concept. From x = 28 to 75 m, 255 streamwise cells cover the near wake (about 0.15 to 0.22 m per cell). Evaluate the operating yPlus distribution on the bridge patch once the flow develops.

The initial fields, turbulence model, reference quantities, time integration and four-way Scotch decomposition follow the [selected medium baseline](https://github.com/olgarozturk1/bridge-deck-cfd/tree/89916b9/baseCaseMedium-selected). The transient solver uses adjustable time steps with maxCo = 2, initial time step 0.0001 s, maximum time step 0.005 s and end time 100 s. The inlet ramps to 25 m/s. Forces, force coefficients, vorticity and yPlus are configured in system/controlDict.

## Mesh views

![Full computational domain for Concept G](figures/mesh-domain.png)

![Deck, girder gap and near-wake mesh for Concept G](figures/mesh-deck.png)

![Mesh grading downstream of the Concept G fairing](figures/mesh-wake.png)

![Near-wall cells at the upwind fairing nose and lower flange junction for Concept G](figures/mesh-wall-detail.png)

The views use the 418,288-cell [mesh definition](system/blockMeshDict) from this run.

## Run

From the concept-g folder in an OpenFOAM v2606 shell, use a case path without spaces. The supplied dictionary is ready for blockMesh. Run python3 make_mesh.py after editing the geometry or mesh spacing.

```sh
blockMesh > log.blockMesh 2>&1 &&
checkMesh -allTopology -allGeometry > log.checkMesh 2>&1 &&
decomposePar > log.decomposePar 2>&1 &&
mpirun -np 4 pimpleFoam -parallel > log.pimpleFoam 2>&1
```

## Verification

OpenFOAM v2606 generated 418,288 hexahedral cells in one fluid region. The full topology and geometry check returned Mesh OK, with maximum non-orthogonality 48.60° and maximum skewness 1.052. A serial startup run in a separate copy reached 0.000437 s and wrote forces and force coefficients. The production run reached 100 s.


## Flow animations

ParaView animations of the 0–100 s run, frames every 5 s, viewed along the span with the wake region in frame.

Velocity magnitude: [concept-g-velocity.mp4](animations/concept-g-velocity.mp4)

Pressure: [concept-g-pressure.mp4](animations/concept-g-pressure.mp4)

The wake stays attached and steady; no vortex shedding develops.
