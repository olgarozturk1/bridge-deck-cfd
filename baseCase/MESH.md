# Original deck geometry and mesh

This is the compact mesh used for the first laptop run. Wind enters along +x, z is vertical and y is the spanwise direction. All dimensions are in metres.

![Domain and boundaries](figures/domain_boundaries.png)

The deck is 30 m wide and 1.4 m thick above two I-girders centred at x = ±9.5 m. The overall depth is 9.4 m. Each girder has 4 m wide, 0.625 m thick flanges and a 0.35 m web. The domain spans x = −44 to 39 and z = −12 to 24.4, with one cell across y = 0 to 1. The upstream and downstream clearances are 29 m and 24 m. Top and bottom clearances are 15 m and 12 m. The resulting blockage ratio is 25.8%. Use this baseline for initial runs. Domain sensitivity and mesh independence of the loads remain to be checked.

## Handoff for field setup

| Patch name | Mesh type | Velocity U | Kinematic pressure p |
|---|---|---|---|
| inlet | patch | fixedValue (25 0 0) | zeroGradient |
| outlet | patch | pressureInletOutletVelocity | fixedValue 0 |
| bridge | wall | noSlip | zeroGradient |
| top, bottom | symmetryPlane | symmetryPlane | symmetryPlane |
| frontAndBack | empty | empty | empty |

A graded band around the steel has 16 layers across 0.36 m. The first full cell thickness normal to the wall is 4 mm. The nominal tangential targets near the deck are 0.21 m horizontally and 0.18 m vertically. Use the patch names above for the turbulence fields as well. The repository currently stores the velocity and pressure files as `0/0:U` and `0/0:p`. The solver setup will need standard field paths `0/U` and `0/p`.

![Near-wall mesh around the upstream lower flange](figures/refined_mesh.png)

## Reproduce the mesh check

Run these commands from baseCase in an OpenFOAM shell. The temporary case keeps the mesh check separate from the team's solver settings. On Macs using the OpenFOAM launcher, prefix blockMesh and checkMesh with `openfoam`.

```sh
python3 make_mesh.py
meshCase=$(mktemp -d)
cp -R verification/mesh-only/system "$meshCase/"
cp system/blockMeshDict "$meshCase/system/"
mkdir -p "$meshCase/0"
blockMesh -case "$meshCase"
checkMesh -case "$meshCase" -allTopology -allGeometry
```

OpenFOAM v2606 generated 37,912 hexahedra. The extended check returned `Mesh OK.` with maximum non-orthogonality 45° and maximum skewness 2.50. See [blockMesh output](verification/blockMesh.txt) and [checkMesh output](verification/checkMesh.txt).
