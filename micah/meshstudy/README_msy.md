# Constant-y+ mesh study: two runs to do (msy_coarse, msy_fine)

## Why
The first mesh study (coarse / medium / fine = R 1 / 1.4 / 1.96) refined the **first wall cell** with the mesh
(4.0 / 2.9 / 2.0 mm). That made y+ on the deck fall from about 73 to 49 to 33 (fine minimum 18), so on the fine
mesh much of the deck sits below the wall-function range (30 < y+ < 300). Each refinement then changed the
wall model as well as the resolution, and the results did not converge in the required way:
the medium→fine change was **larger** than the coarse→medium change for rms Cl and St
(convergence ratio R = e21/e32 = 1.40 and 1.57; it must be below 1). Cd only just passed (R = 0.87).

These two runs repeat the coarse and fine levels with the **first cell fixed at the medium mesh's 2.857 mm**,
so y+ stays about 50 on all three levels and **only the resolution changes**. Together with the existing
medium run (`ms_medium`) they give a clean three-level study.

## What is in the zip
```
meshstudy/msy_coarse/   R = 1,    first cell 2.857 mm, 16 wall layers, 110,572 cells
meshstudy/msy_fine/     R = 1.96, first cell 2.857 mm, 31 wall layers, 413,240 cells
meshstudy/status.sh     progress table for every ms*_* run in the folder
```
Both cases are identical to `ms_medium` / `baseCaseMedium-selected` in every setting (k-ω SST, I = 10 %,
L = 0.3 m, decayControl, linearUpwind, maxCo 2, 2 s inlet ramp), except:
- the mesh (`system/blockMeshDict`, made with `make_mesh_refine.py R case 2.857142857`);
- `endTime 80` (the mesh study is averaged over 40–80 s);
- `numberOfSubdomains 4`.
Both meshes pass `checkMesh -allTopology -allGeometry` ("Mesh OK").

Please use **OpenFOAM v2606** if you can (the medium run used it), so the comparison is not affected by a
version difference.

## How to run (Ubuntu / WSL, one line at a time)
```bash
cd ~ && unzip -o /mnt/c/Users/*/Downloads/msy_meshstudy.zip
cd ~/meshstudy/msy_coarse && blockMesh > log.blockMesh && checkMesh > log.checkMesh && decomposePar > log.decomposePar && grep -E "cells:|Mesh OK|Failed" log.checkMesh
nohup mpirun -np 4 --bind-to none pimpleFoam -parallel > log.pimpleFoam 2>&1 &
cd ~/meshstudy/msy_fine && blockMesh > log.blockMesh && checkMesh > log.checkMesh && decomposePar > log.decomposePar && grep -E "cells:|Mesh OK|Failed" log.checkMesh
nohup mpirun -np 4 --bind-to none pimpleFoam -parallel > log.pimpleFoam 2>&1 &
```
- Each `grep` must show `cells: 110572` (coarse) / `cells: 413240` (fine) and `Mesh OK` before you start that run.
- Both at once need **8 physical cores**. On a 4-core machine run one, then the other (or use two machines).
- Do not move or rename the folders while a run is going (OpenFOAM loses its files and stops).
- Keep the Ubuntu window open and the computer awake (sleep off, plugged in).

Progress (refreshes every minute; Ctrl+C only stops the display):
```bash
watch -n 60 bash ~/meshstudy/status.sh
```
The finish estimate is only reliable once the time column is past ~5 s.

## How long (4 cores of a Ryzen 7 9800X3D; slower CPUs take longer)
| case | run time to 80 s |
|---|---|
| msy_coarse | ~4–6 h |
| msy_fine | ~26–36 h |

## What to send back when both say "finished"
```bash
cd ~ && zip -r msy_results.zip meshstudy/msy_*/postProcessing && cp msy_results.zip /mnt/c/Users/*/Downloads/
```
Send `msy_results.zip` (force coefficients and y+) to Micah. He runs `python3 gci.py 40 80 yplus`.
