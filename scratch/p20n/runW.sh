#!/bin/sh
# usage: runU.sh SEED N USTAR VARIANT [MU [DG]]  (cds into the g0u scratchpad directory; runs at nice 19). G0t's grids and settings, y at s = 1.
# Every run: round 16 at N = 4, round 17 at N >= 6, P-GRD18's switches on (G0t main); P-GRD19's routes G0U_A, G0U_B (default on), weights 'reb'.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p20n
cd "$G" || exit 1
[ -f "$G/skip_$4" ] && { echo "skipped $*"; exit 0; }
S=$1; N=$2; U=$3; V=$4; MUO=$5; DGO=$6
MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
# the per-leaf condition factors (open route (a)), per case: (kappa_point/kappa_face)^3 on C_1, ^2 on C_S; medians (m) and largest (x)
case "$S$U" in
  1-2.0) KM1=0.70767; KM0=0.79412; KX1=0.35001; KX0=0.49665 ;;
  2-2.0) KM1=0.71214; KM0=0.79746; KX1=0.30301; KX0=0.45113 ;;
  1-1.1) KM1=0.62257; KM0=0.72911; KX1=0.39651; KX0=0.53972 ;;
  2-1.1) KM1=0.62728; KM0=0.73278; KX1=0.26967; KX0=0.41740 ;;
esac
OFF="G0U_A=0 G0U_B=0"
TAG=_w; EXTRA=""
case "$V" in
  main)   ;;
  tip)    TAG=_wtip;  EXTRA="P20TIP=1" ;;
  conv)   TAG=_wconv; EXTRA="P20CONV=0" ;;
  tipconv) TAG=_wtc;  EXTRA="P20TIP=1 P20CONV=0" ;;
  k0)     TAG=_wk0;   EXTRA="P20K0=1" ;;
  L30)    TAG=_wL30;  EXTRA="P20L=30" ;;
  L100)   TAG=_wL100; EXTRA="P20L=100" ;;
  L300)   TAG=_wL300; EXTRA="P20L=300" ;;
  Lconv)  TAG=_wLc;   EXTRA="P20CONV=0 P20L=30" ;;
  all30)  TAG=_wall30; EXTRA="P20K0=1 P20CONV=0 P20L=30" ;;
  all100) TAG=_wall100; EXTRA="P20K0=1 P20CONV=0 P20L=100" ;;
  k0conv) TAG=_wkc;   EXTRA="P20K0=1 P20CONV=0" ;;
  chk)    TAG=_uchk;  EXTRA="$OFF G0U_W1=1 G0U_W0=1" ;;
  chkg)   TAG=_uchkg; EXTRA="$OFF G0U_W1=1 G0U_W0=1 G0U_GEN=1" ;;
  half)   TAG=_uhalf; EXTRA="G0U_W1=0.5 G0U_W0=0.5" ;;
  rt2)    TAG=_urt2;  EXTRA="G0U_W1=0.70710678 G0U_W0=0.70710678" ;;
  off)    TAG=_uoff;  EXTRA="$OFF" ;;
  offn)   TAG=_uoffn; EXTRA="$OFF G0U_U1RF=0" ;;
  A)      TAG=_uA;    EXTRA="G0U_B=0" ;;
  B)      TAG=_uB;    EXTRA="G0U_A=0" ;;
  A1)     TAG=_uA1;   EXTRA="G0U_B=0 G0U_A0=0" ;;
  A0)     TAG=_uA0;   EXTRA="G0U_B=0 G0U_A1=0" ;;
  B1)     TAG=_uB1;   EXTRA="G0U_A=0 G0U_B0=0" ;;
  B0)     TAG=_uB0;   EXTRA="G0U_A=0 G0U_B1=0" ;;
  c1k)    TAG=_uc1k;  EXTRA="G0S_C1K=0.5" ;;
  c1e)    TAG=_uc1e;  EXTRA="G0S_C1E=0.5" ;;
  c1kc1e) TAG=_uc1kc1e; EXTRA="G0S_C1K=0.5 G0S_C1E=0.5" ;;
  cp0)    TAG=_ucp0;  EXTRA="G0T_CP0S=0.5" ;;
  allh)   TAG=_uallh; EXTRA="G0S_C1K=0.5 G0S_C1E=0.5 G0T_CP0S=0.5" ;;
  sf)     TAG=_usf;   EXTRA="G0U_SFS=0.5" ;;
  c1ksf)  TAG=_uc1ksf; EXTRA="G0S_C1K=0.5 G0U_SFS=0.5" ;;
  kapm)   TAG=_ukapm; EXTRA="G0U_KAP1=$KM1 G0U_KAP0=$KM0" ;;
  kapx)   TAG=_ukapx; EXTRA="G0U_KAP1=$KX1 G0U_KAP0=$KX0" ;;
  dg)     TAG=_udg;   MU=$MUO; EXTRA="G0S_DG=$DGO" ;;
  chkdg)  TAG=_uchkdg; MU=$MUO; EXTRA="$OFF G0U_W1=1 G0U_W0=1 G0S_DG=$DGO" ;;
  halfdg) TAG=_uhalfdg; MU=$MUO; EXTRA="G0U_W1=0.5 G0U_W0=0.5 G0S_DG=$DGO" ;;
  rt2dg)  TAG=_urt2dg; MU=$MUO; EXTRA="G0U_W1=0.70710678 G0U_W0=0.70710678 G0S_DG=$DGO" ;;
  dgo)    TAG=_udgo;  MU=$MUO; EXTRA="G0S_DG=$DGO" ;;
  Art2dg) TAG=_uArt2dg; MU=$MUO; EXTRA="G0U_B=0 G0U_W1=0.70710678 G0U_W0=0.70710678 G0S_DG=$DGO" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
[ -n "$MUO" ] && MU=$MUO
env $EXTRA G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelW.py" "$S" "$N" "$U" "$MU" > "$G/r_s${S}_N${N}_${U}_${V}.log" 2>&1
echo "$(date +%T) end $S $N $U $V rc $?" >> "$G/runs.done"
