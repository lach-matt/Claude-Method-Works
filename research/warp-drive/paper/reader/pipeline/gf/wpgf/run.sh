#!/bin/bash
# WP-GF job wrapper: the brief's job rules; prints VmHWM at the end. usage: run.sh TIMEOUT_S OUT cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
AV=$(free -m | awk '/^Mem:/ {print $7}')
[ "$AV" -gt 4000 ] || { echo "only $AV MB available: not started" > $2; exit 9; }
TO=$1; OUT=$2; shift 2
python3 - "$TO" "$OUT" "$@" <<'PY'
import sys, subprocess, resource, time, os
to, out = int(sys.argv[1]), sys.argv[2]; cmd = sys.argv[3:]
t0 = time.time()
with open(out, 'w') as f:
    p = subprocess.Popen(['nice', '-n', '19', 'prlimit', '--as=%d' % (2600 * 2**20)] + cmd, stdout=f, stderr=subprocess.STDOUT)
    try: rc = p.wait(timeout=to)
    except subprocess.TimeoutExpired: p.kill(); rc = 'TIMEOUT'
r = resource.getrusage(resource.RUSAGE_CHILDREN)
with open(out, 'a') as f:
    f.write('\n[run.sh] rc %s cpu %.1f s wall %.0f s maxrss %d MB\n' % (rc, r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss // 1024))
PY
