#!/bin/sh
# WPF (chainW2 = chainW1 + RUSAGE line at the end of jw_*.log): the four record optima of COMB27 XSC with the dump copy levelM_wpf.py, one at a time, nice 19, one thread.
# Before each start: wait until free -m shows > 4000 MB available. Each job: timeout $JOBT s (default 1500); waits for $WAITPID first if set. Same fixed settings as runC.sh.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpf/ev
cd "$G" || exit 1
if [ -n "$WAITPID" ]; then while kill -0 "$WAITPID" 2>/dev/null; do sleep 30; done; fi
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ENVX="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr"
XLF=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95
OMG=0.95,0.9,0.85,0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
EXTRA="G0V_ONE=1 G0V_LG=0,0.3,1,2,3,5,10,30 G0V_LS=3 P20K0=1 G0V_NW=0.5 P22NL=1 P22T3=1 G0V_L0=0.3 G0W_L0G=0,0.1,0.3,1 P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_DIR=1 SD_K1=1"
TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-3,3e-4,1e-4,1e-6; TH2=0.0003,0.001,0.003,0.01,0.03,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
R="import resource, runpy, sys, time
sys.argv = sys.argv[1:]
t0 = time.time()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    r = resource.getrusage(resource.RUSAGE_SELF)
    print('RUSAGE %s cpu %.1f s wall %.1f s maxrss %.0f MB' % (sys.argv[0], r.ru_utime + r.ru_stime, time.time() - t0, r.ru_maxrss / 1024), file=sys.stderr, flush=True)"
for a in "$@"; do
  set -- $(echo "$a" | tr '|' ' ')     # S U MU SEL(t2,sb,th,xl,s)  -- the full grids of runC.sh (no restriction)
  while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; echo "$(date +%T) wait mem $AV" >> runsW.log; sleep 60; done
  echo "$(date +%T) start $a avail $AV" >> runsW.log
  env $EXTRA $ENVX SLABG_DUMP=1 WPF_DUMP=1 G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=_vq_dDK_WPF G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 SLABG_SEL=$4 \
     G0L_T1F=1e-5 G0H_R=0.001,0.003 G0H_CR=1,0.1 G0H_SPLIT=$SPL \
     timeout ${JOBT:-1500} nice -n 19 python3 -c "$R" "$G/levelM_wpf.py" "$1" 4 "$2" "$3" > "$G/jw_s$1_$2.log" 2>&1
  echo "$(date +%T) end $a rc $?" >> runsW.log
done
echo "$(date +%T) chain done" >> runsW.log
