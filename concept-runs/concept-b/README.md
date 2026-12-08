# Concept B

We ran Concept B with the original geometry, revised the geometry, and used the **revised geometry** for the study. The original run provides the comparison below.

| Geometry | Role | Available coefficient history |
| --- | --- | ---: |
| [Original](original/) | Initial design used for comparison | Through 67.49 s |
| [Revised](concept-b-revisedgeom/) | Selected design used for the study | Through 80.00 s |

## Post-processing results

Both columns use the same **25–65 s** window. The means use trapezoidal time integration of the total force coefficients with interpolated window boundaries. Lift fluctuation is the RMS about each run’s own window mean. Positive lift points upward.

| Quantity | Original geometry | Revised geometry |
| --- | ---: | ---: |
| Mean drag coefficient, Cd | 0.53829 | 0.33831 |
| Mean lift coefficient, Cl | −0.50367 | −1.98912 |
| RMS lift fluctuation | 0.24122 | 0.10019 |

The revised run shows lower mean drag and a larger downward mean force. The two cases also use different meshes.

![Drag and lift coefficient histories for the original and revised Concept B runs from 25 to 65 seconds](figures/comparison.png)

The [selected revised run](concept-b-revisedgeom/#post-processing-results) also includes statistics over 25–80 s and the full coefficient history.

### Watch the revised run in ParaView

Open a `.foam` marker file in the saved case directory containing `system`, `constant` and the `processor*` folders. If needed, create the marker with `touch concept-b.foam` in that directory. Select **Decomposed Case**, select **internalMesh** and the **U** field, and click **Apply**. Look along the **y-axis** for the deck side view, colour by **U → Magnitude**, and press **Play**. The case was configured to save flow fields every 5 s.
