# Selected medium baseline

This is the 214,223-cell baseline used for deck-design comparisons. The figures show the geometry and graded cell spacing from this case’s [blockMeshDict](system/blockMeshDict).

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
