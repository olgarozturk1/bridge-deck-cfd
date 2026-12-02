COARSE-MESH SENSITIVITY RUNS
============================

Four copies of sstCase, each with ONE change, run to 80 s:

  sens_decay    SST decayControl on (inlet turbulence kept up to the deck)
  sens_L01      decayControl on + inflow length scale 0.1 m      (compare with sens_decay)
  sens_schemes  2nd-order linearUpwind for k and omega
  sens_Co1      maxCo 1 instead of 2 (time-step check)

Reference = sstCase itself, extended from 60 s to 80 s on the Mac.
Averages are taken over 25-80 s (about 19 shedding cycles).


1. ON THE MAC - make the cases   (conda terminal, any python3)
------------------------------------------------------------
  cd ~/openfoam/CW/sensitivity
  python3 make_sensitivity.py
  cd .. && zip -r sensitivity.zip sensitivity -x "*.DS_Store"

Copy sensitivity.zip to the PC (USB stick, OneDrive, email...).


2. ON THE PC - install OpenFOAM v2606 (once)
--------------------------------------------
a) Windows PowerShell "as administrator":
      wsl --install -d Ubuntu-24.04
   restart the PC if asked, open "Ubuntu" from the Start menu, choose a user name + password.

b) In the Ubuntu window:
      curl -s https://dl.openfoam.com/add-debian-repo.sh | sudo bash
      sudo apt-get install -y openfoam2606-default unzip python3-numpy python3-matplotlib
      echo 'source /usr/lib/openfoam/openfoam2606/etc/bashrc' >> ~/.bashrc
      source ~/.bashrc
      pimpleFoam -help | head -3          (should print usage, not "command not found")

c) Windows settings: Power -> "When plugged in, put my device to sleep after: Never".


3. ON THE PC - run all four (all 8 cores)
-----------------------------------------
sens_decay, sens_L01 and sens_schemes take about 7-9 hours; sens_Co1 takes about twice as long
(half the time step), so start it in the evening and it is done by the next afternoon.

  cp /mnt/c/Users/<your Windows name>/Downloads/sensitivity.zip ~      (wherever you saved it)
  cd ~ && unzip sensitivity.zip && cd sensitivity
  bash run_all.sh

Keep that Ubuntu window open. Progress, from a second Ubuntu window:
  cd ~/sensitivity && bash status.sh
The first estimate is too early (the inlet ramps up over 2 s) - check again after ~10 minutes.


4. ON THE MAC - extend the reference (sstCase) to 80 s   (OpenFOAM terminal)
------------------------------------------------------------------------------
After sstMedium has finished (do not run both at once on the MacBook):
  cd ~/openfoam/CW/sstCase
  foamDictionary -entry endTime -set 80 system/controlDict
  caffeinate -i mpirun -np 2 pimpleFoam -parallel >> log.pimpleFoam 2>&1
  reconstructPar -newTimes
(~2-3 hours. Do NOT use ./Allrun - it would remesh and start again from 0.)


5. COMPARE
----------
Bring the results together in one place, e.g. copy each PC case's postProcessing folder back to
~/openfoam/CW/sensitivity/<case>/postProcessing on the Mac, then:
  cd ~/openfoam/CW/sensitivity
  python3 compare_sensitivity.py            -> table in the terminal + sensitivity_results.png

A change is real only if it is bigger than the +/- (batch) values in the table.


BATCH 2 - INFLOW LENGTH-SCALE SWEEP
===================================
Batch 1 showed the inflow length scale L dominates (L = 1 m -> shedding dies away; L = 0.1 m ->
strongly unsteady, Cd -19 %). Batch 2 runs L = 1, 0.3, 0.1, 0.03 m with decayControl on and
linearUpwind for k and omega (both adopted from batch 1); only L differs. Run to 150 s, average 25-150 s.

  case       L [m]   omega     nut/nu at inlet
  lsw_L1     1       2.7951    57,433
  lsw_L03    0.3     9.3169    17,230
  lsw_L01    0.1     27.9508    5,743
  lsw_L003   0.03    93.1695    1,723

1. Mac (conda terminal):
     cd ~/openfoam/CW/sensitivity
     python3 make_sensitivity.py sweep
     cd .. && zip -r sweep.zip sensitivity/lsw_* sensitivity/*.sh sensitivity/*.py sensitivity/README.txt -x "*.DS_Store"
   Send sweep.zip to the PC (Chrome Remote Desktop side panel -> Upload file -> lands in Downloads).

2. PC (Ubuntu window):
     cd ~ && unzip -o /mnt/c/Users/<your Windows name>/Downloads/sweep.zip
     cd ~/sensitivity && bash run_all.sh lsw_L1 lsw_L03 lsw_L01 lsw_L003
   Progress (PowerShell):
     wsl -d Ubuntu-24.04 -- bash -c "cd ~/sensitivity && bash status.sh lsw_L1 lsw_L03 lsw_L01 lsw_L003"
   About 9 hours.

3. Back on the Mac, after copying the four lsw_*/postProcessing folders back (as for batch 1):
     python3 compare_sensitivity.py sweep     -> table + sweep_results.png (Cd, rms Cl, St against L)


BATCH 3 - 10 % INLET INTENSITY
==============================
The lecturer said 5 % was a bit small; the group's base case now uses 10 %. Three coarse runs at 10 %
(k = 9.375) with decayControl + linearUpwind, to 100 s, average 25-100 s:

  case        L [m]   omega     inlet nut/nu
  i10_L03     0.3     18.6339   34,460
  i10_L015    0.15    37.2678   17,230     <- same nut as lsw_L03 (nut ~ I x L)
  i10_L0075   0.075   74.5356    8,615

1. Mac:  cd ~/openfoam/CW/sensitivity && python3 make_sensitivity.py sweep10
         cd .. && zip -r i10.zip sensitivity/i10_* sensitivity/*.sh -x "*.DS_Store"    -> Upload file to the PC
2. PC:   cd ~ && unzip -o /mnt/c/Users/<your Windows name>/Downloads/i10.zip
         cd ~/sensitivity && bash run_all.sh i10_L03 i10_L015 i10_L0075            (about 6 hours, 6 cores)
3. Mac, after copying the i10_*/postProcessing folders back:
         python3 compare_sensitivity.py sweep10      -> table vs lsw_L03 + sweep10_results.png
