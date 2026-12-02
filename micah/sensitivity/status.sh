#!/usr/bin/env bash
# Progress of the runs: simulated time, speed and estimated finish.
#   bash status.sh                 every case folder here that has been started
#   bash status.sh lsw_L1 lsw_L03  only these
cd "$(dirname "$0")" || exit 1
if [ $# -gt 0 ]; then CASES="$*"; else CASES=$(for d in */; do [ -f "$d/log.pimpleFoam" ] && echo "${d%/}"; done); fi
printf "%-13s %9s %10s %10s  %s\n" case "time [s]" "dt [s]" "s/step" "finish (est.)"
for c in $CASES; do
    log="$c/log.pimpleFoam"
    [ -f "$log" ] || { printf "%-13s not started\n" "$c"; continue; }
    end=$(awk '/^endTime/ {gsub(";",""); print $2}' "$c/system/controlDict")
    t=$(grep "^Time =" "$log" | tail -1 | awk '{print $3}')
    dt=$(grep "^deltaT" "$log" | tail -1 | awk '{print $3}')
    sps=$(grep "ClockTime" "$log" | tail -201 | awk 'NR==1{a=$7} END{if (NR>1) printf "%.2f", ($7-a)/(NR-1)}')
    if grep -q "^End" "$log"; then
        printf "%-13s %9s %10s %10s  done\n" "$c" "$t" "$dt" "$sps"
    elif grep -q "FATAL" "$log"; then
        printf "%-13s %9s  CRASHED - see %s\n" "$c" "$t" "$log"
    elif [ -n "$t" ] && [ -n "$dt" ] && [ -n "$sps" ]; then
        left=$(awk -v e="$end" -v t="$t" -v d="$dt" -v s="$sps" 'BEGIN{printf "%d", (e-t)/d*s}')
        printf "%-13s %9.2f %10.2e %10s  %s\n" "$c" "$t" "$dt" "$sps" "$(date -d "+$left sec" '+%a %H:%M' 2>/dev/null || echo "${left}s left")"
    else
        printf "%-13s starting\n" "$c"
    fi
done
