#!/bin/sh
# usage: runR.sh SEED N USTAR VARIANT   (cds into the g0r scratchpad directory; runs at nice 19). G0q's main grid, y at s = 1 only.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0r
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4; MUO=$5; XDGO=$6
MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
HY=""; TAG=_r; EXTRA=""
case "$V" in
  v0)    TAG=_rv0; EXTRA="G0R_ZERO=0 G0R_H=0 G0R_ROUTE=0"; MU=1e-5; TH2=0.0003,0.001,0.003,0.01,0.03 ;;
  s1)    TAG=_rs1; MU=1e-5; TH2=0.0003,0.001,0.003,0.01,0.03 ;;
  main)  ;;
  nof)   TAG=_rnof; EXTRA="G0R_ZERO=0" ;;
  noh)   TAG=_rnoh; EXTRA="G0R_H=0" ;;
  zo)    TAG=_rzo; EXTRA="G0R_ZERO=0 G0R_H=0" ;;
  krc)   TAG=_rkrc; EXTRA="G0Q_KRC1=0.5" ;;
  mpc1)  TAG=_rmpc1; EXTRA="G0R_MPC1=0.5" ;;
  mpcs)  TAG=_rmpcs; EXTRA="G0R_MPCS=0.5" ;;
  d4)    TAG=_rd4; MU=$MUO ;;
  d6)    TAG=_rd6; MU=$MUO; EXTRA="G0R_XDG=$XDGO" ;;
  k16)   TAG=_rk16; EXTRA="G0R_K16=1" ;;
  k16d)  TAG=_rk16d; MU=$MUO; EXTRA="G0R_K16=1" ;;
  k16f)  TAG=_rk16f; EXTRA="G0R_K16=1 G0R_OMG=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
env $EXTRA G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelR.py" "$S" "$N" "$U" "$MU" > "$G/r_s${S}_N${N}_${U}_${V}.log" 2>&1
