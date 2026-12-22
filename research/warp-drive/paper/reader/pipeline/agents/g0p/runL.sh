#!/bin/sh
# usage: runL.sh SEED N USTAR VARIANT   (cds into the g0p scratchpad directory; runs at nice 19)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0p
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4
# G0m's main grid, with ϑ₂ = 0.1 added
MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
HY=""; TAG=_l; EXTRA=""
case "$V" in
  v0)    TAG=_lv0; EXTRA="G0P_L=0"; MU=1e-5; TH2=0.0003,0.001,0.003,0.01,0.03 ;;
  main)  ;;
  c1h)   TAG=_lc1h; EXTRA="G0I_C1S=0.5" ;;
  nou1)  TAG=_lnou1; EXTRA="G0P_U1=0" ;;
  nou0)  TAG=_lnou0; EXTRA="G0P_U0=0" ;;
  noum)  TAG=_lnoum; EXTRA="G0P_UM=0" ;;
  norho) TAG=_lnorho; EXTRA="G0P_RHO=0" ;;
  u1x2)  TAG=_lu1x2; EXTRA="G0P_U1S=2" ;;
  u1h)   TAG=_lu1h; EXTRA="G0P_U1S=0.5" ;;
  u1n1)  TAG=_lu1n1; EXTRA="G0P_U1N=1" ;;
  csh)   TAG=_lcsh; EXTRA="G0P_CSS=0.5" ;;
  thx)   TAG=_lthx; TH2=0.003,0.01,0.03,0.05,0.1,0.15,0.2,0.3 ;;
  sb6)   TAG=_lsb6; SB=1e-2,1e-3,1e-4,1e-5,1e-6,1e-8 ;;
  c1o)   TAG=_lc1o; EXTRA="G0P_REOM=0" ;;
  cso)   TAG=_lcso; EXTRA="G0P_CSNEW=0" ;;
  reo)   TAG=_lreo; EXTRA="G0P_REOM=0 G0P_CSNEW=0" ;;
  sbr)   TAG=_lsbr; SB=1e-4,2e-4,5e-4,1e-3,3e-3; TH2=0.001,0.003,0.01,0.02,0.03,0.05,0.1 ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
env $EXTRA G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelL.py" "$S" "$N" "$U" "$MU" > "$G/p_s${S}_N${N}_${U}_${V}.log" 2>&1
