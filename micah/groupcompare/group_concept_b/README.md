# Concept B — full-depth fairings

The design is shown in Figure 1 and section 2.2 of [Concept_v2.pdf](Concept_v2.pdf). Each side has two 0.35 m steel plates. On the right the deck edge, apex and outer bottom flange tip are at (15, 9.4), (19, 5.6) and (11.5, 0) m in the drawing’s x–z coordinates. Mirror these points about x = 0 on the left. The central underside between the flanges stays open.

The initial fields, material properties and solver controls are copied from the agreed baseline. The supplied blockMeshDict generates 208,284 cells. The 0.35 m plates use centreline coordinates, a mitred nose and ends trimmed flush at z = 0 and 9.4 m. The domain is 450 × 300 × 1 m. From this directory run `blockMesh` and `checkMesh -allTopology -allGeometry` before opening the mesh in ParaView. To regenerate the dictionary run `python3 make_mesh.py`. Include all exposed fairing surfaces in the bridge force patch. Use the medium baseline for the comparison and retain its force reference area.
