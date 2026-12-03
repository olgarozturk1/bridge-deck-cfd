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


RESULTS (python3 gci.py 25 80, 3 Dec 2026)
===========================================
level      cells  h [m]   Cd             Cl             rms Cl         St
coarse   110,572  1.105   1.306 +/-0.007 1.731 +/-0.019 0.454 +/-0.002 0.157 +/-0.003
medium   214,223  0.794   1.290 +/-0.007 1.718 +/-0.033 0.465 +/-0.004 0.157 +/-0.003
fine     413,240  0.572   1.272 +/-0.014 1.651 +/-0.063 0.492 +/-0.006 0.157 +/-0.003
(+/- = batch-mean uncertainty of the time average)

quantity  medium->fine  coarse->fine  order p  extrapolated  GCI fine
Cd           -1.4 %        -2.6 %       0.50     1.169        10.1 %
Cl           -3.9 %        -4.6 %       4.91     1.635         1.3 %   (change ~ averaging noise)
rms Cl       +5.8 %        +8.4 %       3.02     0.509         4.2 %
St            0 %           0 %          -         -             -     (mesh-independent)

Interpretation
- St is mesh-independent (0.157 on all three meshes).
- Cd falls by about 1.2-1.4 % per refinement level. The steps do not shrink, so the solution is not yet
  in the asymptotic range; the apparent order p = 0.5 is well below the scheme's formal order 2, which
  inflates the GCI to 10 %. The GCI is therefore a conservative upper bound; the observed change from
  medium to fine is 1.4 %.
- Mean Cl: the medium->fine change is about the size of the fine run's averaging noise (+/-0.063).
- rms Cl is the least converged output (+5.8 % medium->fine): finer meshes resolve stronger fluctuations.
- Decision: the medium mesh (R = 1.4) is used for the concept comparison. Every concept carries the
  same mesh error, which largely cancels in the comparison; concept differences above ~3 % in Cd are
  larger than the mesh effect.
- Time step: maxCo 1 vs 2 changed the coefficients by < 0.3 % (../sensitivity, sens_Co1), so maxCo 2 is kept.
