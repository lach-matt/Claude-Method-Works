#!/bin/sh
# usage: runV.sh SEED N USTAR VARIANT MU   (runs levelZ.py in the g0v scratchpad at nice 19; G0u's settings and grids, y at s = 1)
# Every run: G0u main (P-GRD19 both routes, the rebalanced weights) plus the P-GRD20 switches of the variant.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p22n
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4; MU=$5
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
SPL=${G0V_SPL:-$SPL}
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
SB=${G0V_SB:-$SB}
case "$S$U" in
  1-2.0) KM1=0.70767; KM0=0.79412 ;;
  2-2.0) KM1=0.71214; KM0=0.79746 ;;
  1-1.1) KM1=0.62257; KM0=0.72911 ;;
  2-1.1) KM1=0.62728; KM0=0.73278 ;;
esac
LG=${G0V_LGRID:-0,0.3,1,2,3,5,10,30}; LS=${G0V_LSRCH:-3}; NW=${G0V_NWD:-0}; L0=${G0V_L0D:-0.3}
ONE="G0V_ONE=1"; FF="G0V_LG=$LG G0V_LS=$LS"; KK="P20K0=1"; CC="G0V_NW=$NW"
case "$V" in
  chk)    EXTRA="" ;;
  chkz)   EXTRA="G0V_NPZ=1" ;;
  w30)    EXTRA="P20K0=1 P20CONV=0 P20L=30" ;;
  wL30)   EXTRA="P20L=30" ;;
  cont)   EXTRA="P20K0=1 G0V_NW=0 G0V_WOLD=1 G0V_NPZ=1" ;;
  cont5)  EXTRA="P20K0=1 G0V_NW=0.5 G0V_WOLD=1 G0V_NPZ=1" ;;
  O)      EXTRA="$ONE" ;;
  F)      EXTRA="$ONE $FF" ;;
  K)      EXTRA="$ONE $KK" ;;
  C)      EXTRA="$ONE $CC" ;;
  FK)     EXTRA="$ONE $FF $KK" ;;
  FC)     EXTRA="$ONE $FF $CC" ;;
  KC)     EXTRA="$ONE $KK $CC" ;;
  FKC)    EXTRA="$ONE $FF $KK $CC" ;;
  S)      EXTRA="$ONE $FF $KK $CC P21S=1" ;;
  X)      EXTRA="$ONE $FF $KK $CC P21X=1" ;;
  X2)     EXTRA="$ONE $FF $KK $CC P21X=2" ;;
  X2D)    EXTRA="$ONE $FF $KK $CC P21X=2 P21DIAG=1" ;;
  NL5)    EXTRA="$ONE $FF $KK $CC P21NL=0.5" ;;
  NL0)    EXTRA="$ONE $FF $KK $CC P21NL=0" ;;
  Z)      EXTRA="$ONE $FF $KK $CC P22NL=1" ;;
  Zc)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22F=0" ;;
  Z3)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1" ;;
  Z23)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T2=1 P22T3=1" ;;
  Zz3)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 G0V_L0=$L0" ;;
  ZD)     EXTRA="$ONE $FF $KK $CC P22NL=1 P21DIAG=1" ;;
  Zz)     EXTRA="$ONE $FF $KK $CC P22NL=1 G0V_L0=$L0" ;;
  FKC0)   EXTRA="$ONE $FF $KK $CC" ;;
  XD)     EXTRA="$ONE $FF $KK $CC P21X=1 P21DIAG=1" ;;
  SD)     EXTRA="$ONE $FF $KK $CC P21S=1 P21DIAG=1" ;;
  PT)     EXTRA="$ONE $FF $KK $CC P21PT=1" ;;
  PTD)    EXTRA="$ONE $FF $KK $CC P21PT=1 P21DIAG=1" ;;
  FKCz)   EXTRA="$ONE $FF $KK $CC G0V_L0=$L0" ;;
  pc3)    EXTRA="P20K0=1 P20CONV=0 P20L=3" ;;
  one3)   EXTRA="$ONE G0V_LG=3 G0V_LS=3 $KK G0V_NW=0" ;;
  oneS)   EXTRA="$ONE $FF $KK $CC G0V_SELW=0.66" ;;
  p_cp0)  EXTRA="$ONE $FF $KK $CC G0T_CP0S=0.5" ;;
  p_csh)  EXTRA="$ONE $FF $KK $CC G0V_CSHS=0.5" ;;
  p_c1k)  EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5" ;;
  p_c1e)  EXTRA="$ONE $FF $KK $CC G0S_C1E=0.5" ;;
  p_c1kc1e) EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0S_C1E=0.5" ;;
  p_sf)   EXTRA="$ONE $FF $KK $CC G0U_SFS=0.5" ;;
  p_kb)   EXTRA="$ONE $FF $KK $CC G0V_KBS=0.5" ;;
  p_c1r)  EXTRA="$ONE $FF $KK $CC G0K_C1RS=0.5" ;;
  p_cvr)  EXTRA="$ONE $FF $KK $CC G0V_CVRS=0.5" ;;
  p_kbs)  EXTRA="$ONE $FF $KK $CC G0V_KBSPLIT=1" ;;
  p_c1ksf) EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0U_SFS=0.5" ;;
  p_c1kcp0) EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0T_CP0S=0.5" ;;
  p_all)  EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0S_C1E=0.5 G0T_CP0S=0.5" ;;
  FZ)     EXTRA="$ONE $FF G0V_L0=$L0" ;;
  p_c1kcp0sf) EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0T_CP0S=0.5 G0U_SFS=0.5" ;;
  p_c1kz) EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0V_L0=$L0" ;;
  p_allz) EXTRA="$ONE $FF $KK $CC G0S_C1K=0.5 G0S_C1E=0.5 G0V_L0=$L0" ;;
  p_kap)  EXTRA="$ONE $FF $KK $CC G0U_KAP1=$KM1 G0U_KAP0=$KM0" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
TAG=_v$V${G0V_SUF:-}
env $EXTRA ${G0V_ENV:-} G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelZ.py" "$S" "$N" "$U" "$MU" > "$G/y_s${S}_N${N}_${U}${TAG}.log" 2>&1
echo "$(date +%T) end $S $N $U $V${G0V_SUF:-} rc $?" >> "$G/runs.done"
