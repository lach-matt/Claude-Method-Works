#!/bin/sh
# W-DEC job wrapper: autogroup/oom, nice 19, one thread, free check, timeout, RUSAGE line; usage: runN.sh LOG timeout_s script.py args...
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
LOG=$1; TO=$2; shift 2
AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] || { echo "not started: avail $AV" | tee -a $LOG; exit 2; }
echo "$(date +%T) start avail $AV: $*" >> $LOG
R="import resource, runpy, sys, time
sys.argv = sys.argv[1:]
t0 = time.time()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF)
    print('RUSAGE %s cpu %.1f s wall %.1f s maxrss %.0f MB' % (sys.argv[0], r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss / 1024), file=sys.stderr, flush=True)"
timeout $TO nice -n 19 python3 -c "$R" "$@" >> $LOG 2>&1
echo "$(date +%T) end rc $?" >> $LOG
