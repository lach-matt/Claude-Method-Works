#!/bin/sh
# R-SLAB-G copy (per-job timeout TO env, default 1500). SLAB-G: the four record optima of COMB27's XSC with the dump copy levelM_sg2.py, one at a time, nice 19, one thread.
# Before each start: wait until free -m shows > 4000 MB available. Each job: timeout 1500 s. Same fixed settings as runC.sh.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/ev
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ENVX="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr"
XLF=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95
OMG=0.95,0.9,0.85,0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
EXTRA="G0V_ONE=1 G0V_LG=0,0.3,1,2,3,5,10,30 G0V_LS=3 P20K0=1 G0V_NW=0.5 P22NL=1 P22T3=1 G0V_L0=0.3 G0W_L0G=0,0.1,0.3,1 P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_DIR=1 SD_K1=1"
TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-3,3e-4,1e-4,1e-6; TH2=0.0003,0.001,0.003,0.01,0.03,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
for a in "$@"; do
  set -- $(echo "$a" | tr '|' ' ')     # S U MU SEL(t2,sb,th,xl,s)  -- the full grids of runC.sh (no restriction)
  while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break; echo "$(date +%T) wait mem $AV" >> runs2.log; sleep 60; done
  echo "$(date +%T) start $a avail $AV" >> runs2.log
  (ulimit -v 2400000; env $EXTRA $ENVX SLABG_DUMP=1 G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=_vq_dDK_SG2 G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 SLABG_SEL=$4 \
     G0L_T1F=1e-5 G0H_R=0.001,0.003 G0H_CR=1,0.1 G0H_SPLIT=$SPL \
     timeout ${TO:-1500} nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/rus.py "$G/levelM_sg2.py" "$1" 4 "$2" "$3" > "$G/j2_s$1_$2.log" 2>&1)
  echo "$(date +%T) end $a rc $?" >> runs2.log
done
echo "$(date +%T) chain done" >> runs2.log
