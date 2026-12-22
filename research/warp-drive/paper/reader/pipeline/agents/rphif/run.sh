#!/bin/bash
# R-PHI-F: usage run.sh LOG timeout_s [KEY=VAL ...] -- script args...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
LOG=$1; shift; TO=$1; shift
while [ "$1" != "--" ]; do export "$1"; shift; done; shift
avail=$(free -m | awk '/^Mem:/{print $7}')
if [ "$avail" -le 4000 ]; then echo "NOT STARTED: available $avail MB" > $LOG; exit 3; fi
ulimit -v 3500000
start=$(date +%s)
{ echo "env: $(env | grep '^PHIC_' | sort | tr '\n' ' ')"; echo "avail at start $avail MB"; } > $LOG
timeout $TO nice -n 19 python3 -c "
import resource, runpy, sys, time
sys.argv = sys.argv[1:]
t0 = time.time()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF)
    print('RUSAGE cpu %.1f s wall %.1f s maxrss %.0f MB' % (r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss / 1024), file=sys.stderr, flush=True)
" "$@" >> $LOG 2>&1
echo "EXIT $? after $(( $(date +%s) - start )) s" >> $LOG
