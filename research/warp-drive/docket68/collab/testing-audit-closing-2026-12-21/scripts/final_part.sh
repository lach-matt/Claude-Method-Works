#!/bin/bash
# usage: final_part.sh round_dir/name ... ; re-run against the final tree into $O
export PYTHONDONTWRITEBYTECODE=1
R=/tmp/claude-0/s/274122499401/scratchpad/waud11
O=/tmp/claude-0/s/274122499401/scratchpad/final
A=/home/user/Claude-Method-Works/research/warp-drive/docket68/collab
for item in "$@"; do
  n=${item%%/*}; b=${item#*/}; d=$A/$n; mkdir -p $O/$n
  start=$(date +%s)
  if [ "$b" = x_recall ]; then cd $d/scripts; else cd /tmp/claude-0/s/274122499401/scratchpad; fi
  if [ "$b" = x2_robust ]; then
    # The last case of x2_robust is refused as input since round 5; this copy records that refusal.
    s=/tmp/claude-0/s/274122499401/scratchpad/x2var/x2_robust.py
    cp $d/scripts/common2.py /tmp/claude-0/s/274122499401/scratchpad/x2var/
    cd /tmp/claude-0/s/274122499401/scratchpad/x2var
  else s=$d/scripts/$b.py; fi
  AUDIT_ROOT=$R timeout 2400 python3 -B $s $R > $O/$n/$b.json 2> $O/$n/$b.err; rc=$?
  echo "rc=$rc $(($(date +%s)-start))s $n/$b"
done
echo PART-DONE
