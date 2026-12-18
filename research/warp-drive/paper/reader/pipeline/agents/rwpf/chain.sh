#!/bin/sh
# R-WPF: after the (1, D_A) wpfrun rerun (PID 24429) ends, one job after another: code_fix selftest (1, A); code_fix wpfrun
# (1, D*) at six levels with 1,000 nodes; the qm_ check.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
while kill -0 24429 2>/dev/null; do sleep 10; done
echo "$(date +%T) chain: start selftest (code_fix, 1 A)" >> $S/rwpf/chain.log
sh $S/rwpf/run_fix.sh 1 A v
echo "$(date +%T) chain: start wpfrun (code_fix, 1 S, QMIN 6, 1000 nodes)" >> $S/rwpf/chain.log
WPF_QMIN=6 WPF_NODES=1000 sh $S/rwpf/run_fix.sh 1 S w
echo "$(date +%T) chain: start qmchk" >> $S/rwpf/chain.log
while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; sleep 60; done
cd $S/rwpf/chk && timeout 900 nice -n 19 python3 -c "import resource, runpy, sys
sys.argv = ['qmchk.py']
try:
    runpy.run_path('qmchk.py', run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF); print('RUSAGE qmchk cpu %.1f s maxrss %.0f MB' % (r.ru_utime + r.ru_stime, r.ru_maxrss / 1024))" > $S/rwpf/chk/qmchk.out 2>&1
echo "$(date +%T) chain: done" >> $S/rwpf/chain.log
