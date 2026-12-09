# Concept B

We tested an 80° fairing, then selected the revised **50° fairing** for the study. The angle is measured between the upper and lower sloping faces of the fairing.

| Geometry | Role | Available coefficient history |
| --- | --- | ---: |
| [80° fairing](concept-b-80deg/) | Initial design used for comparison | Through 67.49 s |
| [50° fairing (revised)](concept-b-50deg-revised/) | Selected design used for the study | Through 80.00 s |

## Mesh comparison

| [80° fairing · 338,516 cells](concept-b-80deg/#mesh-views) | [50° fairing · 267,422 cells · selected](concept-b-50deg-revised/#mesh-views) |
| --- | --- |
| ![Mesh surrounding the 80° fairing](concept-b-80deg/figures/mesh-deck.png) | ![Mesh surrounding the 50° fairing](concept-b-50deg-revised/figures/mesh-deck.png) |

Each case includes the full domain, deck, downstream wake and near-wall details at matching scales.

## Post-processing results

Both columns use the same **25–65 s** window. The means use trapezoidal time integration of the total force coefficients with interpolated window boundaries. Lift fluctuation is the RMS about each run’s own window mean. Positive lift points upward.

| Quantity | 80° fairing | 50° fairing (revised) |
| --- | ---: | ---: |
| Mean drag coefficient, Cd | 0.53829 | 0.33831 |
| Mean lift coefficient, Cl | −0.50367 | −1.98912 |
| RMS lift fluctuation | 0.24122 | 0.10019 |

The revised run shows lower mean drag and a larger downward mean force. The two cases also use different meshes.

![Drag and lift coefficient histories for the original and revised Concept B runs from 25 to 65 seconds](figures/comparison.png)

The [selected revised run](concept-b-50deg-revised/#post-processing-results) also includes statistics over 25–80 s and the full coefficient history.

### Watch the revised run in ParaView

Open a `.foam` marker file in the saved case directory containing `system`, `constant` and the `processor*` folders. If needed, create the marker with `touch concept-b.foam` in that directory. Select **Decomposed Case**, select **internalMesh** and the **U** field, and click **Apply**. Look along the **y-axis** for the deck side view, colour by **U → Magnitude**, and press **Play**. The case was configured to save flow fields every 5 s.
