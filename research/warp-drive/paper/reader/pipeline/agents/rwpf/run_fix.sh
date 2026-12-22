#!/bin/sh
# WPF: the analysis of one case, one job after another: validate, selftest (T1-T7), bnbw (tau 1e-4, tau 1e-3, uv 1e-3), wpfrun.
# usage: sh out/run_case2.sh SEED DOM PART ; PART a = validate, selftest, bnbw x3; v = validate + selftest only; w = wpfrun
# (WPF_NODES=n in the environment adds its node stage); n = wpfnodes.py (node stage only, 1000 nodes). run_case2 = run_case + part n.
# Every step under nice 19, one thread, its own timeout (sum under 95 min per part); RUSAGE per step.
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpf/code_fix
cd "$W" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=$1; D=$2
R="import resource, runpy, sys, time
sys.argv = sys.argv[1:]
t0 = time.time()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF)
    print('RUSAGE %s cpu %.1f s wall %.1f s maxrss %.0f MB' % (sys.argv[0], r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss / 1024), file=sys.stderr, flush=True)"
step() { while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; sleep 60; done; echo "$(date +%T) start $*" >> out/run_case_s${S}_${D}.log; }
if [ "$3" = "b" ]; then
step validate; timeout 600 nice -n 19 python3 -c "$R" validate.py $S $D --json out/val_s${S}_${D}.json > out/val_s${S}_${D}.out 2>&1
fi
if [ "$3" = "a" ] || [ "$3" = "v" ]; then
step validate; timeout 600 nice -n 19 python3 -c "$R" validate.py $S $D --json out/val_s${S}_${D}.json > out/val_s${S}_${D}.out 2>&1
step selftest; timeout 1500 nice -n 19 python3 -c "$R" selftest.py --dump $S $D --bnb $S $D > out/selftest_s${S}_${D}.out 2>&1
python3 -c "
import json,sys
t=open('out/selftest_s${S}_${D}.out').read(); i=t.index('{'); j=t.rindex('}')
json.dump(json.loads(t[i:j+1]), open('out/selftest_s${S}_${D}.json','w'), indent=1)" >> out/run_case_s${S}_${D}.log 2>&1
fi
if [ "$3" = "a" ] || [ "$3" = "b" ]; then
  step bnbw tau 1e-4; timeout 1000 nice -n 19 python3 -c "$R" bnbw.py $S $D tau 1e-4 18 > out/bnbw_s${S}_${D}_tau_0.0001.log 2>&1
  step bnbw tau 1e-3; timeout 1000 nice -n 19 python3 -c "$R" bnbw.py $S $D tau 1e-3 14 > out/bnbw_s${S}_${D}_tau_0.001.log 2>&1
  step bnbw uv 1e-3; timeout 1000 nice -n 19 python3 -c "$R" bnbw.py $S $D uv 1e-3 14 > out/bnbw_s${S}_${D}_uv_0.001.log 2>&1
fi
if [ "$3" = "w" ]; then
step wpfrun; timeout 5500 nice -n 19 python3 -c "$R" wpfrun.py $S $D > out/wpfrun_s${S}_${D}.out 2>&1
fi
if [ "$3" = "n" ]; then
step wpfnodes; timeout 5500 nice -n 19 python3 -c "$R" wpfnodes.py $S $D 1000 > out/wpfnodes_s${S}_${D}.out 2>&1
fi
echo "$(date +%T) part $3 done" >> out/run_case_s${S}_${D}.log
