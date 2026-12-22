#!/bin/sh
# usage: runO.sh SEED N USTAR VARIANT   (cds into the g0o scratchpad directory; runs at nice 19)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0o
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4
# G0m's main grid, with ϑ₂ = 0.1 added
MU=1e-4,3e-5,1e-5,3e-6,1e-6,3e-7; TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
HY=""; TAG=_o; EXTRA=""
case "$V" in
  v0)    TAG=_ov0; EXTRA="G0O_D=0 G0O_W=0"; MU=1e-5; TH2=0.0003,0.001,0.003,0.01,0.03 ;;
  main)  ;;
  c1h)   TAG=_oc1h; EXTRA="G0I_C1S=0.5" ;;
  hy)    TAG=_ohy; HY=",nw,c9" ;;
  hyf)   TAG=_ohyf; HY=",cfl" ;;
  cap2)  TAG=_ocap2; EXTRA="G0N_CAPF=2" ;;
  noy)   TAG=_onoy; EXTRA="G0M_YS=0" ;;
  nod)   TAG=_onod; EXTRA="G0O_D=0" ;;
  now)   TAG=_onow; EXTRA="G0O_W=0" ;;
  hyw)   TAG=_ohyw; HY=",nw" ;;
  sbr)   TAG=_osbr; SB=1e-4,2e-4,5e-4,1e-3,3e-3; TH2=0.001,0.003,0.01,0.02,0.03,0.05,0.1 ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
env $EXTRA G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelO.py" "$S" "$N" "$U" "$MU" > "$G/o_s${S}_N${N}_${U}_${V}.log" 2>&1
