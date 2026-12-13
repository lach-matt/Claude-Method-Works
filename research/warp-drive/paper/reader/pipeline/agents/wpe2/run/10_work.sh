#!/bin/bash
# one job of one tier: 10_work.sh TIER [LEVEL] [PART]   (TIER fine | cM | cF; PART i of NPARTS, default 0)
# resume = run the same command again: complete chunks (npz + matching sha256) are skipped.
# e2dl.py runs e2.py work unchanged but stops between chunks once the time left before JOB_TIMEOUT - 300 s is less than
# 1.5 x the longest chunk so far, so a job normally ends between chunks and the timeout only catches an overrun.
. "$(dirname "$0")/env.sh"
TIER=$1; LEVEL=${2:-0}; PART=${3:-0}
"$CODE/job.sh" python3 "$CODE/e2dl.py" $((JOB_TIMEOUT - 300)) work "$RUN" "$TIER" --level "$LEVEL" --part "$PART/$NPARTS" --batch 16
