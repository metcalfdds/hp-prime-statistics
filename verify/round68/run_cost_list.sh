#!/bin/bash
# run_cost_list.sh LIST OUTDIR: action_cost_v1.py on each "path<TAB>call" line of LIST, 20 runs each, one summary line a program.
cd "$(dirname "$0")/../.."
while IFS=$'\t' read -r path call; do
  [ -z "$path" ] && continue
  stem=$(basename "$path" .txt)
  timeout 2400 python3 verify/round68/action_cost_v1.py "$2/$stem.json" "$path" "$call" --runs 20 --events 120 --seconds 60 --lists 2>/dev/null | tail -1 \
    || echo "$stem  (no answer)"
done < "$1"
echo DONE
