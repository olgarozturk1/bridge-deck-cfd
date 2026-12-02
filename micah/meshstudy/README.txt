BASE-CASE MESH STUDY (final settings)
=====================================

Settings: k-omega SST, pimpleFoam, decayControl on, linearUpwind for U / k / omega, maxCo 2, inlet ramp
over 2 s (chosen from ../sensitivity, see NOTES.md there). Inlet turbulence: INTENSITY and LENGTH at the
top of make_meshstudy.py - default I = 10 % (lecturer), L = 0.15 m; set them from the batch-3 result, or
give them on the command line:  python3 make_meshstudy.py 0.10 0.3
The COARSE level must be the sensitivity run with the same inflow (e.g. i10_L015 for 10 % / 0.15 m):
  python3 gci.py 25 100 i10_L015

  level   case                       cells     h = sqrt(A/N)   run
  coarse  ../sensitivity/<matching>  110,572   1.105 m         done (batch 2 or 3)
  medium  ms_medium                  214,223   0.794 m         to 100 s, 2 cores
  fine    ms_fine                    413,240   0.572 m         to 100 s, 6 cores

All three are averaged over 25-100 s. Refinement ratios 1.39 / 1.39 (> 1.3 as recommended).
Meshes: the group's method (make_mesh_refine.py, R = 1 / 1.4 / 1.96), the same as sstCase / sstMedium /
sstFine.


1. MAC - make the cases (conda terminal)
   cd ~/openfoam/CW/meshstudy
   python3 make_meshstudy.py
   cd .. && zip -r meshstudy.zip meshstudy -x "*.DS_Store" -x "*.py"
   (Chrome Remote Desktop side panel -> Upload file -> lands in the PC's Downloads)

2. PC - run both (Ubuntu window), roughly 20-24 hours
   cd ~ && unzip -o /mnt/c/Users/<your Windows name>/Downloads/meshstudy.zip
   cd ~/meshstudy && bash run_meshstudy.sh
   Progress (PowerShell):
   wsl -d Ubuntu-24.04 -- bash -c "cd ~/meshstudy && bash status.sh"

3. PC - zip the force results when both say "finished"
   cd ~/meshstudy && zip -r ms_results.zip ms_*/postProcessing/forceCoeffs && explorer.exe .
   (drag ms_results.zip to Downloads, then side panel -> Download file)

4. MAC - GCI
   cd ~/openfoam/CW/meshstudy
   unzip -o ~/Downloads/ms_results.zip
   python3 gci.py 25 100 i10_L015  -> table + gci_results.png   (coarse run with the same inflow)

The GCI follows Celik et al. (2008), J. Fluids Eng. 130(7):078001.
