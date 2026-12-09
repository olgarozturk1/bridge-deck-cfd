BASE-CASE MESH STUDY (final settings)
=====================================

Settings: k-omega SST, pimpleFoam, decayControl on, linearUpwind for U / k / omega, maxCo 2, inlet ramp
over 2 s (chosen from ../sensitivity, see NOTES.md there). Inlet turbulence: INTENSITY and LENGTH at the
top of make_meshstudy.py - final choice I = 10 % (lecturer), L = 0.3 m (k 9.375, omega 18.6339).
The COARSE level is the sensitivity run with the same inflow: ../sensitivity/i10_L03 (gci.py default).

  level   case                       cells     h = sqrt(A/N)   run
  coarse  ../sensitivity/<matching>  110,572   1.105 m         done (batch 2 or 3)
  medium  ms_medium                  214,223   0.794 m         to 80 s, 2 cores
  fine    ms_fine                    413,240   0.572 m         to 80 s, 6 cores

All three are averaged over 25-80 s (medium and fine were stopped at 80 s to save time; the coarse run
went to 100 s but only 25-80 s is used). Refinement ratios 1.39 / 1.39 (> 1.3 as recommended).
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
   python3 gci.py 25 80            -> table + gci_results.png   (coarse level = i10_L03)

The GCI follows Celik et al. (2008), J. Fluids Eng. 130(7):078001.


RESULTS (python3 gci.py 40 80, corrected 7 Dec 2026)
====================================================
Correction: the first analysis averaged over 25-80 s. The 10 s block means show that the fine mesh is
still in its start-up transient until ~40 s (Cd still rising, mean Cl 0.81 over 20-30 s), so the window
now starts at 40 s (16 shedding cycles). St is now taken from the mean period between upward zero
crossings of C_L; the earlier FFT value could only resolve St in steps of ~0.009 and so showed 0.157
on all three meshes, hiding a real ~1 % change.

10 s block means (Cd / Cl)
  coarse  30-40: 1.300/1.76  40-50: 1.310/1.74  50-60: 1.317/1.72  60-70: 1.319/1.72  70-80: 1.313/1.74
  medium  30-40: 1.283/1.73  40-50: 1.303/1.71  50-60: 1.307/1.71  60-70: 1.299/1.74  70-80: 1.296/1.76
  fine    20-30: 1.214/0.81  30-40: 1.245/1.66  40-50: 1.288/1.68  50-60: 1.299/1.68  60-70: 1.289/1.71

level      cells  h [m]   Cd               Cl               rms Cl           St
coarse   110,572  1.105   1.313 +/-0.003   1.736 +/-0.016   0.452 +/-0.002   0.1562
medium   214,223  0.794   1.300 +/-0.005   1.737 +/-0.020   0.461 +/-0.003   0.1570
fine     413,240  0.572   1.288 +/-0.005   1.708 +/-0.023   0.472 +/-0.002   0.1584
(+/- = batch-mean uncertainty of the time average, 5 batches; St to +/-0.0001)

quantity  medium->fine  coarse->fine  order p  extrapolated  GCI fine
Cd           -0.9 %        -1.9 %       0.40     1.204         8.2 %
Cl           -1.7 %        -1.6 %        -         -            -     (spread < 2x averaging noise)
rms Cl       +2.6 %        +4.5 %        -         -            -     NOT converging (R = 1.40)
St           +0.9 %        +1.4 %        -         -            -     NOT converging (R = 1.57)
Convergence ratio R = e21/e32 (medium->fine change / coarse->medium change; Stern et al. 2001):
0 < R < 1 converging, R > 1 the change grows with refinement. Cd: R = 0.87 (converging, slowly);
rms Cl and St: R > 1, so no valid GCI (the earlier 7.6 % / 1.9 % used |ln| and hid the divergence).
(25-80 s gave -1.4 % / -3.9 % / +5.8 % / 0 % from medium to fine: the start-up overstated the mesh effect.)

Interpretation
- All changes from medium to fine are below ~3 %; the medium mesh (R = 1.4) is used for the concepts.
- The criterion for grid convergence is that the medium->fine change is smaller than the coarse->medium
  change. Cd just meets it (R = 0.87, apparent order p = 0.4, far below the formal order 2); rms Cl and St do
  NOT (their change grows, R = 1.4-1.6), although all medium->fine changes are small (< 3 %). The meshes are
  not in the asymptotic range, so the Cd GCI is only a rough upper bound and there is no GCI for rms Cl / St.
  The GCI of Cd is also sensitive to the window (3.6 % for 45-80 s), for the same reason.
- y+ on the deck (yPlus function object, 40-80 s; min / max / area-average over the bridge patch):
      coarse  first cell 4.0 mm   y+ min 43-46   max 260-271   average 73
      medium  first cell 2.9 mm   y+ min 28-29   max 185-191   average 49
      fine    first cell 2.0 mm   y+ min 18-18   max 132-137   average 33
  The first cell is refined with the mesh, so y+ drops ~1.5x per level. Coarse and medium are (almost)
  entirely inside the log-law range of the wall function (30 < y+ < 300); on the fine mesh the average is
  only 33 and the minimum 18, so a large part of the deck sits in the buffer layer where nutkWallFunction
  is least accurate. The fine level therefore changes the wall model as well as the discretisation: the
  coarse->medium step is the cleaner measure of discretisation error, and this explains why the steps do
  not shrink (low apparent order p). A refinement at fixed first-cell height (constant y+) would isolate
  the discretisation error; not done here.
- Mean Cl: mesh effect is within the averaging noise.
- The averaging window for every later case (concepts, medium baseline) must start after its own
  transient: use 40-100 s, and check the block means of each run.
- Time step: maxCo 1 vs 2 at these settings (Olgar's 120 s coarse run vs i10_L03, same window) changed
  Cd, Cl, rms Cl by <= 0.13 %, so the temporal error is negligible next to the mesh effect.


CONSTANT-y+ STUDY (python3 gci.py 40 80 yplus; runs by the group, 8 Dec 2026)
===========================================================================
msy_coarse / ms_medium / msy_fine: all three with the medium mesh's 2.857 mm first cell, so only the
resolution changes (data from origin/main "GCI study"; coarse and fine run on 56 cores).

level      cells   first cell   Cd               Cl               rms Cl           St
coarse   110,572   2.857 mm     1.313 +/-0.003   1.735 +/-0.016   0.451 +/-0.003   0.1561
medium   214,223   2.857 mm     1.300 +/-0.005   1.737 +/-0.020   0.461 +/-0.003   0.1570
fine     413,240   2.857 mm     1.289 +/-0.005   1.747 +/-0.021   0.466 +/-0.002   0.1579

quantity  coarse->medium  medium->fine   R = e21/e32   order p   GCI fine
Cd           -1.0 %          -0.8 %          0.80          0.65      4.4 %
Cl           +0.1 %          +0.6 %           -              -         -      (within averaging noise)
rms Cl       +2.0 %          +1.2 %          0.61          1.47      2.4 %
St           +0.6 %          +0.6 %          0.98          0.25      7.8 %
(55-80 s, 9 cycles: Cd 3.3 %, St 7.9 %; the group's own cycle-based analysis gives GCI 2.9 % / 4.0 % / 7.3 %
 for Cd / rms Cl / St and -0.75 % / +1.1 % / +0.5 % from medium to fine - consistent.)

Interpretation
- Every quantity now meets the criterion that the medium->fine change is smaller than the coarse->medium
  change (R < 1); rms Cl, which did not converge with the refined first cell (R = 1.40), now does (R = 0.61).
- Fixing the first cell changed the coarse level by < 0.1 % (4.0 -> 2.857 mm) and the fine level by 0.1 % in
  Cd, 1.3 % in rms Cl and 2.3 % in Cl (2.0 -> 2.857 mm): the varying y+ mainly affected the lift quantities
  on the fine mesh. Cd and St still converge slowly (p = 0.65 and 0.25, below the formal order 2), so their
  GCIs remain conservative estimates, but all medium->fine changes are below 1.3 %.
- Conclusion unchanged and now firmer: the medium mesh is converged to about 1 % in Cd, rms Cl and St.
