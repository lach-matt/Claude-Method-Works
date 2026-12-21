#!/bin/bash
# usage: closing_part.sh round_dir/name ...
export PYTHONDONTWRITEBYTECODE=1
R=/tmp/claude-0/s/274122499401/scratchpad/wfinal
O=/tmp/claude-0/s/274122499401/scratchpad/closing
A=/home/user/Claude-Method-Works/research/warp-drive/docket68/collab
cd /tmp/claude-0/s/274122499401/scratchpad
for item in "$@"; do
  n=${item%%/*}; b=${item#*/}; d=$A/$n; mkdir -p $O/$n
  start=$(date +%s)
  AUDIT_ROOT=$R timeout 2400 python3 -B $d/scripts/$b.py $R > $O/$n/$b.json 2> $O/$n/$b.err; rc=$?
  if cmp -s $d/outputs/$b.json $O/$n/$b.json; then st=SAME; else st=DIFF; fi
  echo "$st rc=$rc $(($(date +%s)-start))s $n/$b"
done
echo PART-DONE
