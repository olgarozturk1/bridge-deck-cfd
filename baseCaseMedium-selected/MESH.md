# Medium baseline mesh

The baseline deck has 214,223 hexahedral cells with one cell through the span. The mesh dictionary matches [Micah’s medium grid](https://github.com/olgarozturk1/bridge-deck-cfd/blob/90730c47f68282609f7ce0d2e4f41d9200a433b5/micah/sstMedium/system/blockMeshDict). The mesh generator uses a refinement factor of 1.4 and 22 near-wall layers. See the [three-grid comparison](https://github.com/olgarozturk1/bridge-deck-cfd/blob/90730c47f68282609f7ce0d2e4f41d9200a433b5/micah/meshstudy/README.txt).

From this directory in an OpenFOAM shell, run `blockMesh` followed by `checkMesh -allTopology -allGeometry`.
