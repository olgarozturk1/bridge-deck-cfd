#!/usr/bin/env bash
# Run four cases at the same time: 4 cases x 2 cores = all 8 cores of the PC.
#
#   bash run_all.sh                                   batch 1 (sens_decay sens_L01 sens_schemes sens_Co1)
#   bash run_all.sh lsw_L1 lsw_L03 lsw_L01 lsw_L003   batch 2 (length-scale sweep)
#   bash status.sh                                    progress + finish-time estimate (another window)
#
# Each case: blockMesh -> checkMesh -> decomposePar (2 parts) -> pimpleFoam on 2 cores -> reconstructPar.
cd "$(dirname "$0")" || exit 1
command -v pimpleFoam > /dev/null || { echo "OpenFOAM is not loaded - type  openfoam2606  first"; exit 1; }

CASES="${*:-sens_decay sens_L01 sens_schemes sens_Co1}"
for c in $CASES; do
    [ -d "$c" ] || { echo "$c/ is missing - run  python3 make_sensitivity.py  first"; exit 1; }
    [ -f "$c/log.pimpleFoam" ] && { echo "$c has already been run (log.pimpleFoam exists) - not starting it again"; exit 1; }
done

for c in $CASES; do
    (
        cd "$c" || exit 1
        blockMesh     > log.blockMesh 2>&1     || { echo "$c: blockMesh failed (see $c/log.blockMesh)"; exit 1; }
        checkMesh     > log.checkMesh 2>&1
        decomposePar -force > log.decomposePar 2>&1 || { echo "$c: decomposePar failed"; exit 1; }
        # --bind-to none: let Linux spread the 8 processes over the 8 cores (otherwise every
        # mpirun binds to cores 0-1 and the four cases fight over the same two cores)
        mpirun -np 2 --bind-to none pimpleFoam -parallel > log.pimpleFoam 2>&1
        reconstructPar -newTimes > log.reconstructPar 2>&1
        echo "$c finished $(date '+%a %H:%M')"
    ) &
    echo "started $c"
    sleep 2
done
echo "all four running - check with:  bash status.sh"
wait
echo "all done $(date '+%a %H:%M') - compare with:  python3 compare_sensitivity.py (batch 1)  or  python3 compare_sensitivity.py sweep"
