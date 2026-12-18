#!/bin/bash
# R-WP-GF job wrapper (the brief's rules). usage: job.sh TIMEOUT_S OUT cmd...
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
AV=$(free -m | awk '/^Mem:/ {print $7}')
TO=$1; OUT=$2; shift 2
[ "$AV" -gt 4000 ] || { echo "only $AV MB available: not started" > $OUT; exit 9; }
echo "[job] start $(date -u +%FT%TZ) avail $AV MB: $*" > $OUT
python3 -I - "$TO" "$OUT" "$@" <<'PY'
import sys, subprocess, resource, time
to, out = int(sys.argv[1]), sys.argv[2]; cmd = sys.argv[3:]
t0 = time.time()
with open(out, 'a') as f:
    p = subprocess.Popen(['nice', '-n', '19', 'prlimit', '--as=%d' % (int(__import__('os').environ.get('AS_MB', '2500')) * 2**20)] + cmd, stdout=f, stderr=subprocess.STDOUT)
    try: rc = p.wait(timeout=to)
    except subprocess.TimeoutExpired: p.kill(); p.wait(); rc = 'TIMEOUT'
r = resource.getrusage(resource.RUSAGE_CHILDREN)
with open(out, 'a') as f:
    f.write('\n[job] end %s rc %s cpu %.1f s wall %.0f s VmHWM(maxrss) %d MB\n' % (time.strftime('%FT%TZ', time.gmtime()), rc, r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss // 1024))
PY
