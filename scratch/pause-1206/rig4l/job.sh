#!/bin/sh
# one compute job: job.sh LOG cmd args...   (autogroup 10, nice 19, single-threaded BLAS; wall time and max RSS appended)
LOG=$1; shift
echo 10 > /proc/self/autogroup
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 19 python3 -c "
import resource, subprocess, sys, time
t = time.time(); r = subprocess.call(sys.argv[1:])
print('JOBEND rc=%d wall=%.0fs maxrss=%dMB' % (r, time.time() - t, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss // 1024), flush=True)
" "$@" > "$LOG" 2>&1
