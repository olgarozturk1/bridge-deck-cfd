#!/bin/bash
# Progress of OpenFOAM runs (Linux, WSL or macOS).
#   bash status.sh                 every case below the current folder that has a log.pimpleFoam
#   bash status.sh path/to/case    just that case
# Live view, refreshed every minute (Ctrl+C stops only the display, not the run):
#   while true; do clear; bash status.sh; sleep 60; done
if [ $# -gt 0 ]; then cases="$@"; else cd "$(dirname "$0")"; cases=$(find . -maxdepth 3 -name log.pimpleFoam -exec dirname {} \; | sort); fi
printf "%-28s %9s %10s %8s  %s\n" case "time [s]" "dt [s]" "s/step" "finish (est.)"
for c in $cases; do
  log=$c/log.pimpleFoam; [ -f "$log" ] || { echo "$c: no log.pimpleFoam"; continue; }
  end=$(awk '/^endTime/{gsub(";","");print $2}' $c/system/controlDict)
  if grep -q "^End" "$log"; then printf "%-28s %9s %10s %8s  %s\n" "$c" "$end" - - finished; continue; fi
  read t dt rate < <(tail -n 40000 "$log" | awk '
    /^deltaT =/ {dt=$3}
    /^Time =/   {t=$3+0}
    /^ExecutionTime =/ {E[++m]=$3}
    END {k=(m>200)?m-200:1; r=(m>k)?(E[m]-E[k])/(m-k):0; print t+0, dt+0, r}')
  left=$(awk -v e=$end -v t=$t -v d=$dt -v r=$rate 'BEGIN{ if (d>0) print int((e-t)/d*r); else print 0 }')
  fin=$(( $(date +%s) + left ))
  when=$(date -d @$fin '+%a %H:%M' 2>/dev/null || date -r $fin '+%a %H:%M')
  printf "%-28s %9.2f %10.2e %8.2f  %s\n" "$c" "$t" "$dt" "$rate" "$when"
done
