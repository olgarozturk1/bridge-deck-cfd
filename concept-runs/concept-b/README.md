# Concept B

| Run | Case files and results | Coefficient history available |
| --- | --- | ---: |
| Original geometry · Windows/WSL | [Original run](original/) | Through 67.49 s |
| Revised geometry · HPC, 56 ranks | [Revised run](concept-b-revisedgeom/) | Through 80.00 s |

## Post-processing results

Both columns use the same **25–65 s** window. The means use trapezoidal time integration of the total force coefficients with interpolated window boundaries. Lift fluctuation is the RMS about each run’s own window mean. Positive lift points upward.

| Quantity | Original · Windows | Revised · HPC |
| --- | ---: | ---: |
| Mean drag coefficient, Cd | 0.53829 | 0.33831 |
| Mean lift coefficient, Cl | −0.50367 | −1.98912 |
| RMS lift fluctuation | 0.24122 | 0.10019 |

The revised run shows lower mean drag and a larger downward mean force. The two cases also use different meshes.

![Drag and lift coefficient histories for the original and revised Concept B runs from 25 to 65 seconds](figures/comparison.png)

## HPC run and results

The [revised case](concept-b-revisedgeom/#post-processing-results) includes the 25–80 s results, the full coefficient history and the Slurm launch settings.

### Watch the revised run in ParaView

On the HPC desktop, open ParaView from SlurmLauncher. From the job’s working directory, open a `.foam` marker file. If needed, create one by running `touch concept-b.foam` in that directory. Select **Decomposed Case** to read the 56 processor directories, select **internalMesh** and the **U** field, and click **Apply**. Look along the **y-axis** for the deck side view, colour by **U → Magnitude**, and press **Play**. The case was configured to save flow fields every 5 s. Playback uses those field snapshots on the HPC.
