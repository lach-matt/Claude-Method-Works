#!/bin/sh
# usage: runD.sh SEED N USTAR VARIANT MU   (SCOPE-D: levelD.py in scoped/ at nice 19; G0w's headline H settings and grids, plus the SD switches)
# Variants: H (SD off: must equal g0w's _vH_w5), D (direction-resolved step), K (k_1 -> k_gamma), DK (both), D0 (D with the
# leading directional term removed: upper figure of the leading term), Dkd (D with frak k_1 in k_dir), Du (D, old u_1 rule),
# p_* prices on top of D or DK (see the case list).
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scoped
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4; MU=$5
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
SPL=${G0V_SPL:-$SPL}
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
SB=${G0V_SB:-$SB}
LG=${G0V_LGRID:-0,0.3,1,2,3,5,10,30}; LS=${G0V_LSRCH:-3}; NW=${G0V_NWD:-0}
L0G=${G0W_L0GD:-0,0.1,0.3,1}; L0W=${G0W_L0WD:-0.3}; ZZ="G0V_L0=$L0W G0W_L0G=$L0G"
ONE="G0V_ONE=1"; FF="G0V_LG=$LG G0V_LS=$LS"; KK="P20K0=1"; CC="G0V_NW=$NW"
XLX=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.45
HH="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ"
case "$V" in
  H)      EXTRA="$HH" ;;
  D)      EXTRA="$HH SD_DIR=1" ;;
  K)      EXTRA="$HH SD_K1=1" ;;
  DK)     EXTRA="$HH SD_DIR=1 SD_K1=1" ;;
  D0)     EXTRA="$HH SD_DIR=1 SD_LEAD=0" ;;
  DK0)    EXTRA="$HH SD_DIR=1 SD_K1=1 SD_LEAD=0" ;;
  Dkd)    EXTRA="$HH SD_DIR=1 SD_KD=1" ;;
  Du)     EXTRA="$HH SD_DIR=1 SD_U1=0" ;;
  p_cp0)  EXTRA="$HH SD_DIR=1 SD_K1=1 G0T_CP0S=0.5" ;;
  p_c1k)  EXTRA="$HH SD_DIR=1 SD_K1=1 G0S_C1K=0.5" ;;
  p_k3)   EXTRA="$HH G0S_K3S=0.5 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_k3DK) EXTRA="$HH SD_DIR=1 SD_K1=1 G0S_K3S=0.5 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
TAG=_v$V${G0V_SUF:-}
env $EXTRA ${G0V_ENV:-} G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelD.py" "$S" "$N" "$U" "$MU" > "$G/d_s${S}_N${N}_${U}${TAG}.log" 2>&1
echo "$(date +%T) end $S $N $U $V${G0V_SUF:-} rc $?" >> "$G/runs.done"
