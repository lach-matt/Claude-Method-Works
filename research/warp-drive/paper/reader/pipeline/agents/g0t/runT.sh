#!/bin/sh
# usage: runT.sh SEED N USTAR VARIANT [MU [DG]]  (cds into the g0t scratchpad directory; runs at nice 19). G0s's main grid, y at s = 1 only.
# Every run: round 16 at N = 4 (G0R_K16=1), round 17 at N >= 6 (G0S_N17=1); P-GRD18's switches G0T_FACE, G0T_SPLIT (default on).
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0t
cd "$G" || exit 1
[ -f "$G/skip_$4" ] && { echo "skipped $*"; exit 0; }
[ -f "$G/skip_${4}_$3" ] && { echo "skipped $*"; exit 0; }
S=$1; N=$2; U=$3; V=$4; MUO=$5; DGO=$6
MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
HY=""; TAG=_t; EXTRA=""
case "$V" in
  main)  ;;
  chk)   TAG=_tchk; MU=$MUO; OMG=$OMG0; EXTRA="G0T_FACE=0 G0T_UFIX=1" ;;
  chkf)  TAG=_tchkf; OMG=$OMG0; EXTRA="G0T_FACE=0 G0T_UFIX=1" ;;
  smoke) TAG=_tsmoke; MU=$MUO ;;
  face)  TAG=_tface; OMG=$OMG0; EXTRA="G0T_SPLIT=0" ;;
  split) TAG=_tsplit; EXTRA="G0T_FACE=0" ;;
  cap)   TAG=_tcap; EXTRA="G0T_UMODE=cap" ;;
  c1k)   TAG=_tc1k; EXTRA="G0S_C1K=0.5" ;;
  ks)    TAG=_tks; EXTRA="G0S_KS=0.5" ;;
  c1e)   TAG=_tc1e; EXTRA="G0S_C1E=0.5" ;;
  css)   TAG=_tcss; EXTRA="G0P_CSS=0.5" ;;
  cp0)   TAG=_tcp0; EXTRA="G0T_CP0S=0.5" ;;
  wide)  TAG=_twide; EXTRA="G0T_UWIDE=1" ;;
  c1kc1e) TAG=_tc1kc1e; EXTRA="G0S_C1K=0.5 G0S_C1E=0.5" ;;
  c1kcp0) TAG=_tc1kcp0; EXTRA="G0S_C1K=0.5 G0T_CP0S=0.5" ;;
  allh)  TAG=_tallh; EXTRA="G0S_C1K=0.5 G0S_C1E=0.5 G0T_CP0S=0.5" ;;
  u1r)   TAG=_tu1r; EXTRA="G0T_U1R=1" ;;
  u1rs)  TAG=_tu1rs; MU=$MUO; EXTRA="G0T_U1R=1" ;;
  dg)    TAG=_tdg; MU=$MUO; EXTRA="G0S_DG=$DGO" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
[ -n "$MUO" ] && MU=$MUO
env $EXTRA G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelT.py" "$S" "$N" "$U" "$MU" > "$G/r_s${S}_N${N}_${U}_${V}.log" 2>&1
