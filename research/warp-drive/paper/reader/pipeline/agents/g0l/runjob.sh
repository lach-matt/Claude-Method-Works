#!/bin/sh
# usage: runjob.sh SEED N USTAR VARIANT   (cds into the g0l scratchpad directory; nothing is written elsewhere)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0l
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4
MU=3e-4,1e-4,3e-5,1e-5,3e-6,1e-6,3e-7
if [ "$N" = 4 ]; then TH=0.25,0.375,0.5,0.625,0.75,0.875,1; HY=",nw,c9"; else TH=0,1; HY=""; fi
TH2=0.001,0.003,0.01,0.03,0.1,0.2; T1F=1e-4; RB=0.003,0.01,0.03,0.1; CR=1,0.1
SPL=0.999,0.99,0.9,0.7,0.5,0.3,0.1,0.03,0.01,0.001,0.0001
TAG=_z; EXTRA=""
case "$V" in
  main) ;;
  val)  TAG=_zval; EXTRA="G0L_Z=0 G0L_XL=0,0.001,0.003,0.01,0.03,0.1,0.25"; MU=1e-4,3e-5,1e-5,3e-6,1e-6; TH2=0.003,0.01,0.03,0.1,0.2; T1F=1e-3; RB=0.01,0.03
        SPL=0.99,0.9,0.7,0.5,0.3,0.1,0.03,0.01,0.001 ;;
  valg) TAG=_zvalg; EXTRA="G0L_Z=0 G0L_REOPT_OLD=1"; HY="" ;;
  fine) TAG=_zfine; HY=""; TH2=0.0003,0.0005,0.001,0.002,0.003,0.005,0.01,0.02,0.03,0.05,0.1; RB=0.001,0.003,0.01; T1F=1e-5
        SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1,0.03,0.01,0.003,0.001,0.0001
        if [ "$N" = 4 ]; then TH=0.5,0.5625,0.625,0.6875,0.75,0.8125,0.875,0.9375,1; fi ;;
  w301) TAG=_zw301; EXTRA="G0L_W301=1"; HY="" ;;
  nl2)  TAG=_znl2; EXTRA="G0L_NL2=1"; HY="" ;;
  aa1)  TAG=_zaa1; EXTRA="G0L_AA=1"; HY="" ;;
  c1h)  TAG=_zc1h; EXTRA="G0I_C1S=0.5"; HY="" ;;
  c1t)  TAG=_zc1t; EXTRA="G0I_C1S=0.1"; HY="" ;;
  noreo) TAG=_znoreo; EXTRA="G0L_REOPT=0"; HY="" ;;
  *) echo "unknown variant $V"; exit 2 ;;
esac
env $EXTRA G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  python3 "$G/levelZ.py" "$S" "$N" "$U" "$MU" > "$G/z_s${S}_N${N}_${U}_${V}.log" 2>&1
