# GCI study

We set the nominal wall-normal first-cell thickness to 2.857 mm on the coarse and fine grids, matching the existing medium grid. The three meshes have 110,572, 214,223 and 413,240 cells respectively.

## Figures

![Coarse, medium and fine meshes around the bridge deck, with a close-up of the lower girder flange on each mesh](figures/bridge-deck-mesh-comparison.png)

The orange boxes mark the lower-flange corner enlarged in the bottom row. All three views use the same scale, so the change in cell spacing can be compared directly.

- [Drag and lift histories](figures/coarse-fine-load-history.png) show the instantaneous coefficients and cycle means for both meshes. The shaded intervals mark the nine cycles used for GCI.
- [Grid convergence](figures/three-mesh-grid-convergence.png) compares mean drag, mean lift, RMS lift fluctuation and Strouhal number across all three meshes.
- [Coarse-mesh residuals](figures/coarse-solver-residuals.png) and [fine-mesh residuals](figures/fine-solver-residuals.png) show the initial residual from the first solve and the final residual from the last solve of each time step.

The side-by-side comparison uses the same vertical scale for each equation on both meshes.

![Coarse and fine solver residuals through 80 seconds](figures/coarse-fine-solver-residuals.png)

## Run data

The coarse folder contains the original coefficient, force and moment histories through 80 s, the mesh and solver logs, and the coarse settings template distributed in Micah’s mesh-study ZIP. The fine folder contains both original histories from the fine-run export through 80 s and the settings packaged for the 56-rank Slurm run. In the fine settings, CHANGE.txt describes the original four-rank template. Allrun and decomposeParDict give the 56-rank configuration. The raw files retain all columns. Large CSV and DAT files use lossless gzip compression. The CSVs expose the full drag and lift histories for plotting.

The archive covers the supplied time histories and settings. The fine export contained force.dat and coefficient.dat. The uploaded coarse ZIP ends partway through an entry and lacks its central directory. The three archived coarse histories and the saved coarse logs passed their ZIP entry CRC checks. Force, moment and coefficient times agree across all 48,683 samples. The solver log ends with End and Finalising parallel run. The coarse settings are the four-rank template. The coarse run log and launch script record 56 ranks. Processor fields are outside the scope of this results package.

The coarse solver log is stored in nine pieces. From the `coarse/logs` folder, run `cat log.pimpleFoam.gz.part* > log.pimpleFoam.gz` to restore it. The SHA-256 of the restored gzip file is `6ff1f54bb0c762045b10ee3e58a517ee5459cad8a583a818e980b6e9f89a35d5`.

The [medium mesh](../baseCaseMedium-selected/) is the existing reference case. The existing medium run was reused. Its raw coefficients are available in [Micah’s archived run](https://github.com/olgarozturk1/bridge-deck-cfd/blob/a772406c65e1638e147395754c23b6e6046bb0ce/micah/meshstudy/ms_medium/postProcessing/forceCoeffs/0/coefficient.dat). Its window statistics were taken from the prior calculation for that exact file (Git blob 4896942290ece87042c02677a7a0e63bbff8cae6).

## Working GCI notes

window_statistics.csv gives time-weighted mean drag, mean lift, lift fluctuation RMS and Strouhal number over nine complete lift cycles per grid. Within the common 55–80 s interval, use the first and last fully bracketed lift peaks. Exact window limits are in the CSV. The previous analysis interpolated lift onto a 0.002 s grid beginning at 10 s, detected peaks with prominence 0.4 and minimum separation 1.5 s, and refined each peak time by quadratic interpolation. Means use trapezoidal integration with interpolated endpoints. RMS is about each window’s mean and St uses deck height 9.4 m and reference speed 25 m/s.

gci.csv records signed percentage changes from medium to fine. Effective refinement ratios use two-dimensional cell counts, r21 = sqrt(Nfine/Nmedium) and r32 = sqrt(Nmedium/Ncoarse). The apparent order p uses the signed three-grid fit (coarse − medium)/(medium − fine) = r21^p (r32^p − 1)/(r21^p − 1). For positive p, fine-grid GCI (%) = 125 |(medium − fine)/fine|/(r21^p − 1).

| Quantity | Medium to fine | Fine-grid GCI |
|---|---:|---:|
| Mean drag | −0.75% | 2.87% |
| Mean lift | +0.15% | Undetermined |
| RMS lift fluctuation | +1.13% | 3.95% |
| Strouhal number | +0.54% | 7.28% |

Mean lift fell from coarse to medium and rose from medium to fine. This reversal prevents a positive-order monotonic three-grid fit. Treat the other GCIs as estimates for this mesh sequence with fixed first-cell height. The Strouhal fit in particular has a low apparent order (0.27). These figures are working notes for the group’s presentation decision.
