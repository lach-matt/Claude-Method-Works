#!/bin/bash
# usage: run.sh LOG timeout_s cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
LOG=$1; shift; TO=$1; shift
ulimit -v 3500000
start=$(date +%s)
timeout $TO nice -n 19 python3 -c "
import resource, runpy, sys, time
sys.argv = sys.argv[1:]
t0 = time.time()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF)
    print('RUSAGE cpu %.1f s wall %.1f s maxrss %.0f MB' % (r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss / 1024), file=sys.stderr, flush=True)
" "$@" > $LOG 2>&1
echo "EXIT $? after $(( $(date +%s) - start )) s" >> $LOG
