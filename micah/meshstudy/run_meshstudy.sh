#!/usr/bin/env bash
# Run the medium and fine mesh-study cases at the same time on the PC (2 + 6 = 8 cores).
#
#   bash run_meshstudy.sh          (keep this terminal open)
#   bash status.sh                 (progress + finish-time estimate, from another window)
#
# Each case: blockMesh -> checkMesh -> decomposePar -> pimpleFoam -> reconstructPar.
# The number of cores comes from each case's system/decomposeParDict.
cd "$(dirname "$0")" || exit 1
command -v pimpleFoam > /dev/null || { echo "OpenFOAM is not loaded - type  openfoam2606  first"; exit 1; }

CASES="${*:-ms_medium ms_fine}"
for c in $CASES; do
    [ -d "$c" ] || { echo "$c/ is missing - run  python3 make_meshstudy.py  first"; exit 1; }
    [ -f "$c/log.pimpleFoam" ] && { echo "$c has already been run - not starting it again"; exit 1; }
done

for c in $CASES; do
    (
        cd "$c" || exit 1
        np=$(awk '/^numberOfSubdomains/ {gsub(";",""); print $2}' system/decomposeParDict)
        blockMesh     > log.blockMesh 2>&1     || { echo "$c: blockMesh failed (see $c/log.blockMesh)"; exit 1; }
        checkMesh     > log.checkMesh 2>&1
        decomposePar -force > log.decomposePar 2>&1 || { echo "$c: decomposePar failed"; exit 1; }
        echo "$c: $(grep -m1 'cells:' log.checkMesh | tr -s ' ') - running on $np cores"
        mpirun -np "$np" --bind-to none pimpleFoam -parallel > log.pimpleFoam 2>&1
        reconstructPar -newTimes > log.reconstructPar 2>&1
        echo "$c finished $(date '+%a %H:%M')"
    ) &
    sleep 5
done
wait
echo "all done $(date '+%a %H:%M') - bring the postProcessing folders back and run  python3 gci.py"
