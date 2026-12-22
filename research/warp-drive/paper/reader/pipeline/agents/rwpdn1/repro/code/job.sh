#!/bin/bash
# R-WP-DN1 copy of WP-DN1's job.sh: same, plus ulimit -v 2500000, paths to this copy, and the real exit status.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le 4000 ]; then echo "not started: available $avail MB" > "$2"; exit 3; fi
T=$1; L=$2; shift 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
start=$(date -u +%s)
( echo "start $(date -u) avail ${avail}MB: $*"; timeout ${T}m nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro/code/rusage.py "$@" ; rc=$?; echo "exit $rc"; exit $rc ) > "$L" 2>&1
rc=$?
echo "end $(date -u) wall $(( $(date -u +%s) - start )) s" >> "$L"
exit $rc
