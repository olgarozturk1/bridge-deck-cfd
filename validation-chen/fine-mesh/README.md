# Chen deck · fine-mesh sensitivity run

Does a finer mesh change the predicted mean drag or upward lift on Chen’s open deck? The original 269,382-cell run at zero incidence gave mean Cd = 1.525 and Cl = 1.027 over 0.50–1.00 s. The experimental estimates at the closest inflow condition are Cd ≈ 1.35 and Cl ≈ 1.44. This case tests how sensitive that discrepancy is to spatial resolution. **Status: prepared for execution. Fine-grid force results are pending.**

## What changes

| Setting | Original Chen deck | Fine Chen deck |
| --- | ---: | ---: |
| Cells in the section plane | 269,382 | 1,077,528 expected after refinement |
| Through-span cells / span | 1 / 10 mm | 1 / 10 mm |
| Numerical refinement | Original mesh | Split each original cell in both in-plane directions |
| Simulated time | 1.0 s | 1.5 s |
| Field write interval | 0.1 s | 0.1 s, including 1.0 s and 1.5 s |

Refinement covers the entire tunnel, including the top flanges, inclined walls, open cavity and wake. Nominal in-plane spacing and first-cell thickness decrease by about half. The wall-function settings carry over, so the resulting wall y⁺ may change. Retain the final fields for a spatial y⁺ check along the deck.

The deck geometry (120 × 60 mm), 2.82 × 1.20 m domain, 0° incidence, 15 m/s inlet, viscosity, inlet k and ω, deck boundary conditions, k–ω SST model, force references and discretisation schemes come from the original Chen deck case. Adaptive stepping uses the original limits of maxCo = 0.8 and maxDeltaT = 2 × 10⁻⁵ s. Actual time steps can differ on the smaller cells. Reuse the original empty-tunnel inflow comparison to select the GridX94 experimental series. [Chen geometry, domain and experimental reference points](../README.md)

## Run on the cluster

1. For the supplied standalone archive, extract it in your HPC home directory with the command below. It includes the original mesh needed for refinement. From a repository checkout, use the folder containing this README directly. The five files under `original-mesh/` are the archived original mesh. To recreate the standalone archive from the repository root, run `git archive --format=tar.gz --prefix=chen-fine-mesh/ -o chen-fine-mesh.tar.gz HEAD:validation-chen/fine-mesh`.
2. In SlurmLauncher, choose **OpenFOAM** and the OpenCFD version used for your bridge runs (prefer v2606 when available). Select the extracted `chen-fine-mesh` directory, or this directory in the checkout, as the working directory. Select **Allrun** as the script. Use **one node and 56 tasks** for the usual project allocation. The script takes the actual parallel count from Slurm.
3. Submit once. The launcher calls `Allrun` once. It copies the original mesh, refines it with OpenFOAM, checks the fine mesh, decomposes it with Scotch and runs `pimpleFoam -parallel`. The script requires `Mesh OK.`, the expected cell count and two geometric directions before solving. Python 3 reads the completed coefficient history and writes the comparison.

```bash
cd ~ && test ! -e chen-fine-mesh && tar -xzf chen-fine-mesh.tar.gz
```

| What to inspect | File |
| --- | --- |
| Refinement messages and fine mesh checks | `log.refineMesh`, `log.checkMesh` |
| Solver progress and residuals | `log.pimpleFoam` |
| Time, Cd and Cl for live monitoring | `postProcessing/deckCoeffs/0/coefficient.dat` |
| Fields saved every 0.1 simulated seconds | `processor*/<time>/` with the default uncollated file handler |
| Means and percentage differences after 1.5 s | `window-means.csv`, `log.window-means` |

After loading OpenFOAM, `./Allrun mesh` runs preparation and mesh checks alone. Use an allocated compute node for mesh preparation. A later full submission rechecks the prepared mesh and skips refinement. A fresh full submission stops if a previous solve is present, preserving its checkpoints and logs.

## How to interpret the results

- **Mesh comparison.** Compare original and fine Cd and Cl over the same 0.50–1.00 s interval. The script time-weights each force record and interpolates the window boundaries. If the load moves appreciably, a third systematically refined mesh would help establish convergence. Two meshes alone cannot establish an observed convergence order.
- **Duration check.** Compare the fine-grid means in two independent windows, 0.50–1.00 s and 1.00–1.50 s. Inspect the force trace for drift or changing oscillation amplitude. A proposed coursework stopping criterion is less than 1% change in each mean and stable oscillations. If either mean is drifting, extend from a complete saved time and repeat the window check.
- **Experimental comparison.** The CSV gives the fine-grid difference from Chen’s approximate 0° values. A small change between meshes together with a persistent lift discrepancy would motivate checking inflow, geometry and the 2D modelling assumption. A closer point on one finer mesh alone cannot establish experimental accuracy.
