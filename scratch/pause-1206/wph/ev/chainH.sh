#!/bin/sh
# WPH: the instrumented evaluator (levelM_wph.py = levelM_dz.py 38c26247 + one read-out line) on COMB27's _XSC settings,
# the four cases one at a time, from cwd S/wph so that '../g0*' resolves as in COMB27. Outputs land in S/wph.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
W=$S/wph; cd "$W" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T0=$(date +%s); B=5500
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG=0.95,0.9,0.85,0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-3,3e-4,1e-4,1e-6
XLF=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95
EXTRA="G0V_ONE=1 G0V_LG=0,0.3,1,2,3,5,10,30 G0V_LS=3 P20K0=1 G0V_NW=0.5 P22NL=1 P22T3=1 G0V_L0=0.3 G0W_L0G=0,0.1,0.3,1 P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_DIR=1 SD_K1=1"
XSC="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr"
find $S/g0* -newer $W/ev/levelM_wph.py -type f > $W/ev/g0_newer_before.txt 2>/dev/null
for a in "1 4 -2.0 1e-05" "2 4 -2.0 3e-05" "1 4 -1.1 1e-06" "2 4 -1.1 3e-06"; do
  while :; do AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] && break
    [ $(( B - ($(date +%s) - T0) )) -lt 1500 ] && { echo "$(date +%T) stop (memory $AV)" >> $W/ev/runs.log; exit 0; }
    echo "$(date +%T) waiting for memory ($AV MB)" >> $W/ev/runs.log; sleep 60; done
  LEFT=$(( B - ($(date +%s) - T0) )); [ $LEFT -lt 900 ] && { echo "$(date +%T) stop ($LEFT s left)" >> $W/ev/runs.log; break; }
  set -- $a
  echo "$(date +%T) start $a [avail $AV MB, timeout $LEFT]" >> $W/ev/runs.log
  env $EXTRA $XSC G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=_vq_dDK_WPH G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
    timeout $LEFT nice -n 19 python3 $W/ev/cpu.py $W/ev/cpu.log python3 $W/ev/levelM_wph.py $1 $2 $3 $4 > $W/ev/j_s$1_$3.log 2>&1
  echo "$(date +%T) end $a rc $?" >> $W/ev/runs.log
done
find $S/g0* -newer $W/ev/levelM_wph.py -type f > $W/ev/g0_newer_after.txt 2>/dev/null
echo "$(date +%T) chain done" >> $W/ev/runs.log
