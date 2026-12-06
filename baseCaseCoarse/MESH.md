# Original deck geometry and mesh

The baseline domain is 450 m long and 300 m high. Wind enters along +x, z is vertical and y is the spanwise direction. All dimensions are in metres.

![Bridge deck and mesh extending two deck widths downstream](figures/coarse_mesh_wake.png)

The target streamwise cell spacing increases from 0.21 m just behind the deck to 0.65 m at 24 m downstream of the trailing edge.

![Full computational mesh with the near-wake region outlined in red](figures/coarse_mesh_domain.png)

The red box locates the wake detail above within the full 450 m × 300 m domain.

The deck is 30 m wide and 1.4 m thick above two I-girders centred at x = ±9.5 m. The overall depth is 9.4 m. Each girder has 4 m wide, 0.625 m thick flanges and a 0.35 m web. The domain spans x = −150 to 300 and z = −145.3 to 154.7, with one cell across y = 0 to 1. The inlet and outlet lie 5 and 10 deck widths from x = 0. Measured from the deck edges, the upstream and downstream clearances are 135 m and 285 m. Top and bottom clearances are both 145.3 m. The projected blockage ratio at zero incidence is 9.4/300 = 3.13%. The added far-field blocks grade towards a target spacing of 4 m at the outer limits. Domain sensitivity and mesh independence of the loads remain to be checked.

## Handoff for field setup

| Patch name | Mesh type | Velocity U | Kinematic pressure p |
|---|---|---|---|
| inlet | patch | uniformFixedValue, ramp from rest to (25 0 0) m/s over 2 s | zeroGradient |
| outlet | patch | pressureInletOutletVelocity | fixedValue 0 |
| bridge | wall | noSlip | zeroGradient |
| top, bottom | symmetryPlane | symmetryPlane | symmetryPlane |
| frontAndBack | empty | empty | empty |

A graded band around the steel has 16 layers across 0.36 m. The first full cell thickness normal to the wall is 4 mm. The nominal tangential targets near the deck are 0.21 m horizontally and 0.18 m vertically. Use the patch names above for the turbulence fields as well. The velocity and pressure fields are in `0/U` and `0/p`.

![Near-wall mesh around the upstream lower flange](figures/refined_mesh.png)

## Baseline mesh decision for #13

Use Zach’s existing fixed grading for the first run. The mesh already concentrates cells around the deck edges, flanges and girder gap (A). Downstream of the deck (B), the cells gradually widen. The first run will use this spacing. The mesh-convergence study in [#8](https://github.com/olgarozturk1/bridge-deck-cfd/issues/8) will test how sensitive the load coefficients are to refinement.

![Side view of the baseline mesh showing the girder gap (A) and the near wake (B)](figures/Bridge-deck-mesh.png)

## Reproduce the mesh check

Run these commands from baseCaseCoarse in an OpenFOAM shell. The temporary case keeps the mesh check separate from the team's solver settings. On Macs using the OpenFOAM launcher, prefix blockMesh and checkMesh with `openfoam`.

```sh
python3 make_mesh.py
meshCase=$(mktemp -d)
cp -R verification/mesh-only/system "$meshCase/"
cp system/blockMeshDict "$meshCase/system/"
mkdir -p "$meshCase/0"
blockMesh -case "$meshCase"
checkMesh -case "$meshCase" -allTopology -allGeometry
```

OpenFOAM v2606 generated 110,572 hexahedra. The extended check returned `Mesh OK.` with maximum non-orthogonality 45° and maximum skewness 2.50. See [blockMesh output](verification/blockMesh.txt) and [checkMesh output](verification/checkMesh.txt).
