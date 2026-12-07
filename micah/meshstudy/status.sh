#!/bin/bash
# progress of the mesh-study runs: bash status.sh [case ...]   (default: every ms*_* folder here)
cd "$(dirname "$0")"
printf "%-15s %9s %10s %8s  %s\n" case "time [s]" "dt [s]" "s/step" "finish (est.)"
for c in ${@:-ms*_*}; do
  log=$c/log.pimpleFoam; [ -f "$log" ] || continue
  end=$(awk '/^endTime/{gsub(";","");print $2}' $c/system/controlDict)
  if grep -q "^End" "$log"; then printf "%-15s %9s %10s %8s  %s\n" $c $end - - finished; continue; fi
  read t dt rate < <(tail -n 40000 "$log" | awk '
    /^deltaT =/ {dt=$3}
    /^Time =/   {t=$3+0}
    /^ExecutionTime =/ {E[++m]=$3}
    END {k=(m>200)?m-200:1; r=(m>k)?(E[m]-E[k])/(m-k):0; print t, dt, r}')
  left=$(awk -v e=$end -v t=$t -v d=$dt -v r=$rate 'BEGIN{print int((e-t)/d*r)}')
  printf "%-15s %9.2f %10.2e %8.2f  %s\n" $c $t $dt $rate "$(date -d "+$left sec" '+%a %H:%M')"
done
