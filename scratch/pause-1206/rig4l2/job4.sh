#!/bin/sh
# one compute job: job3.sh LOG cmd args...   (autogroup 10, nice 19, single-threaded BLAS, address space <= 3 GB; wall time and max RSS appended)
LOG=$1; shift
echo 10 > /proc/self/autogroup
echo 800 > /proc/self/oom_score_adj
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3000000
nice -n 19 python3 -c "
import resource, subprocess, sys, time
t = time.time(); r = subprocess.call(sys.argv[1:])
ru = resource.getrusage(resource.RUSAGE_CHILDREN); print('JOBEND rc=%d wall=%.0fs cpu=%.0fs maxrss=%dMB' % (r, time.time() - t, ru.ru_utime + ru.ru_stime, ru.ru_maxrss // 1024), flush=True)
" "$@" > "$LOG" 2>&1
