#!/bin/sh
# usage: runG.sh SEED N USTAR VARIANT MU   (G0w: runs levelG.py in the g0w scratchpad (prices) at nice 19; G0v's settings and grids, y at s = 1)
# Every run: G0u main (P-GRD19 both routes, the rebalanced weights) plus the P-GRD20 switches of the variant.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0w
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
XLX=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.45
LG=${G0V_LGRID:-0,0.3,1,2,3,5,10,30}; LS=${G0V_LSRCH:-3}; NW=${G0V_NWD:-0}; L0=${G0V_L0D:-0.3}
L0G=${G0W_L0GD:-0,0.1,0.3,1}; L0W=${G0W_L0WD:-0.3}; ZZ="G0V_L0=$L0W G0W_L0G=$L0G"
ONE="G0V_ONE=1"; FF="G0V_LG=$LG G0V_LS=$LS"; KK="P20K0=1"; CC="G0V_NW=$NW"
case "$V" in
  chk)    EXTRA="$ONE $FF $KK $CC" ;;
  cz)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 G0W_XZ=1" ;;
  Z)      EXTRA="$ONE $FF $KK $CC P22NL=1" ;;
  T)      EXTRA="$ONE $FF $KK $CC P22T3=1" ;;
  Z3)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1" ;;
  FL)     EXTRA="$ONE $FF $KK $CC $ZZ" ;;
  ZL)     EXTRA="$ONE $FF $KK $CC P22NL=1 $ZZ" ;;
  TL)     EXTRA="$ONE $FF $KK $CC P22T3=1 $ZZ" ;;
  H)      EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ" ;;
  Hu)     EXTRA="$ONE $FF $KK $CC P22NL=1 P22NLS=0 P22T3=1 $ZZ" ;;
  Z3z)    EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 G0V_L0=$L0W" ;;
  p_k3)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_K3S=0.5 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_k3sb) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_K3S=0.5 G0W_SBF=1 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_xl)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_cp0)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0T_CP0S=0.5" ;;
  p_csh)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0V_CSHS=0.5" ;;
  p_c1k)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5" ;;
  p_c1e)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1E=0.5" ;;
  p_ks)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_KS=0.5" ;;
  p_sf)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0U_SFS=0.5" ;;
  p_cvr)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0V_CVRS=0.5" ;;
  p_c1r)  EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0K_C1RS=0.5" ;;
  p_capf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0N_CAPF=2" ;;
  p_x1)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ ${G0W_PX:-}" ;;
  p_x2)   EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ ${G0W_PX2:-}" ;;
  p_sb) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0W_SBF=1" ;;
  p_c1kcp0) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5 G0T_CP0S=0.5" ;;
  p_c1kc1e) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5 G0S_C1E=0.5" ;;
  p_c1kcp0c1e) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5 G0T_CP0S=0.5 G0S_C1E=0.5" ;;
  p_cp0k3sb) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0T_CP0S=0.5 G0S_K3S=0.5 G0W_SBF=1 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_c1kcp0k3sb) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5 G0T_CP0S=0.5 G0S_K3S=0.5 G0W_SBF=1 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_k3sbcapf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_K3S=0.5 G0W_SBF=1 G0N_CAPF=2 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_capfx) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0N_CAPF=2 G0W_XCAP=0.45 G0L_XL=$XLX" ;;
  p_c1kcp0sf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5 G0T_CP0S=0.5 G0U_SFS=0.5" ;;
  p_cp0sf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0T_CP0S=0.5 G0U_SFS=0.5" ;;
  p_c1ksf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_C1K=0.5 G0U_SFS=0.5" ;;
  p_kssf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_KS=0.5 G0U_SFS=0.5" ;;
  p_kscp0) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0S_KS=0.5 G0T_CP0S=0.5" ;;
  p_sbsf) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ G0W_SBF=1 G0U_SFS=0.5" ;;
  p_t2) EXTRA="$ONE $FF $KK $CC P22NL=1 P22T3=1 $ZZ P22T2=1" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
TAG=_v$V${G0V_SUF:-}
env $EXTRA ${G0V_ENV:-} G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelG.py" "$S" "$N" "$U" "$MU" > "$G/p_s${S}_N${N}_${U}${TAG}.log" 2>&1
echo "$(date +%T) end $S $N $U $V${G0V_SUF:-} rc $?" >> "$G/runs.done"
