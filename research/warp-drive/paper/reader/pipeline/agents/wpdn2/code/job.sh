#!/bin/bash
# WP-DN2 job wrapper (copied from R-WP-DN1 code_fix/job.sh): job.sh <timeout-minutes> <logfile> <command...>
# Rules: autogroup 10, oom 800, ulimit -v 2500000, nice 19, single thread, start only if > 4000 MB available.
# [R-WP-DN1 fix] ulimit -v added (the brief's prefix); rusage.py found next to this script, not by a fixed path;
# the job's own exit status is returned (it was always 0 once started), 3 if not started.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le 4000 ]; then echo "not started: available $avail MB" > "$2"; exit 3; fi
T=$1; L=$2; shift 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
HERE=$(cd "$(dirname "$0")" && pwd)
start=$(date -u +%s)
( echo "start $(date -u) avail ${avail}MB: $*"; timeout ${T}m nice -n 19 python3 "$HERE/rusage.py" "$@"; rc=$?; echo "exit $rc"; exit $rc ) > "$L" 2>&1
rc=$?
echo "end $(date -u) wall $(( $(date -u +%s) - start )) s" >> "$L"
exit $rc
