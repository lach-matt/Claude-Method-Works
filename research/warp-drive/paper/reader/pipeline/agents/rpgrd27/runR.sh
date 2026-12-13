#!/bin/sh
# reader's rerun of one P-GRD27 case: copy of runM.sh (q_dDK) with G = the reader's run directory; no write outside it
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd27/run
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
S=$1; N=$2; U=$3; MU=$4
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-3,3e-4,1e-4,1e-6; else TH=1; SB=1e-3,3e-4,1e-4,1e-6; fi
XLF=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95
LG=0,0.3,1,2,3,5,10,30; LS=3; NW=0.5
L0G=0,0.1,0.3,1; L0W=0.3; ZZ="G0V_L0=$L0W G0W_L0G=$L0G"
ONE="G0V_ONE=1"; FF="G0V_LG=$LG G0V_LS=$LS"; KK="P20K0=1"; CC="G0V_NW=$NW"
EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P23FREE=1 P23SB=1 P23TH=1 P23REC=1 G0L_XL=$XLF SD_DIR=1 SD_K1=1"
TAG=_vq_dDK${G0V_SUF:-}
env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 $EXTRA ${G0V_ENV:-} G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  timeout 2300 nice -n 19 python3 -B "$G/levelM.py" "$S" "$N" "$U" "$MU" > "$G/j_s${S}_N${N}_${U}${TAG}.log" 2>&1
echo "rc $? $(date +%T)" >> "$G/rerun.done"
