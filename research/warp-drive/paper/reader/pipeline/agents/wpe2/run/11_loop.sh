#!/bin/bash
# jobs of one tier, one after another, until no chunk is left:  11_loop.sh TIER [LEVEL] [PART]
#   without PART: every part 0..NPARTS-1 in turn (one core);  with PART: that part only (start one loop per part, each
#   in its own shell, to use N cores; the parts never touch the same chunk).
# A part is run again while its jobs write chunks; a job refused for memory (job.sh exit 3) is retried after 5 minutes;
# a job that writes nothing ends that part (complete, or failing: see its log).  Job output: $RUN/logs/<L>_<TIER>_p<i>.log
. "$(dirname "$0")/env.sh"
TIER=$1; LEVEL=${2:-0}; ONE=${3:-}; L=$(printf 'L%02d' "$LEVEL")
mkdir -p "$RUN/logs"
left() { PYTHONDONTWRITEBYTECODE=1 nice -n 19 python3 "$CODE/e2.py" status "$RUN" | awk -v L="$L" -v T="$TIER" \
           '$1==L && index($2,T)==1 {split($4,a,"/"); n+=a[2]-a[1]} END{print n+0}'; }
nchunks() { local n=0; [ -f "$1" ] && n=$(grep -c " L[0-9][0-9] chunk [0-9]*: " "$1"); echo "${n:-0}"; }
if [ -n "$ONE" ]; then PARTS=$ONE; else PARTS=$(seq 0 $((NPARTS - 1))); fi
for p in $PARTS; do
  log="$RUN/logs/${L}_${TIER}_p$p.log"
  while :; do
    n0=$(nchunks "$log")
    echo "== $(date -u +%FT%TZ) $L $TIER part $p/$NPARTS" >> "$log"
    bash "$(dirname "$0")/10_work.sh" "$TIER" "$LEVEL" "$p" >> "$log" 2>&1; rc=$?
    n1=$(nchunks "$log")
    if [ "$rc" -eq 3 ]; then sleep 300; continue; fi
    [ "$n1" -gt "$n0" ] && continue
    [ "$rc" -eq 0 ] || echo "$L $TIER part $p: a job wrote no chunk and exited $rc (124 = timeout); see $log"
    break
  done
done
n=$(left)
if [ "$n" -eq 0 ]; then echo "$L $TIER complete"; else echo "$L $TIER: $n chunks left (other parts running, or failing: see $RUN/logs)"; fi
