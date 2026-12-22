#!/bin/sh
# usage: runjob.sh SEED N USTAR VARIANT   (run from the g0k scratchpad directory)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0k
cd "$G" || exit 1
S=$1; N=$2; U=$3; V=$4
if [ "$N" = 4 ]; then TH=0.25,0.375,0.5,0.625,0.75,0.875,1; HY=",nw,c9"; else TH=0,1; HY=""; fi
TAG=_y; C1S=1; C1RS=1; L2=0
if [ "$V" = l2 ]; then L2=1; TAG=_yl2; HY=""; TH=0.375,0.5,0.625,0.75,0.875; fi
if [ "$V" = dsp ]; then C1S=0.7071; C1RS=7.1; TAG=_ydsp; HY=""; TH=0.375,0.5,0.625,0.75,0.875; fi
G0K_L2=$L2 G0I_C1S=$C1S G0K_C1RS=$C1RS G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS=$HY G0H_THETAS=$TH G0H_TH2=0.003,0.01,0.03,0.1,0.2 G0H_R=0.01,0.03 G0H_CR=1,0.1 G0H_SPLIT=0.99,0.9,0.7,0.5,0.3,0.1,0.03,0.01,0.001 python3 "$G/levelY.py" "$S" "$N" "$U" 1e-4,3e-5,1e-5,3e-6,1e-6 > "$G/y_s${S}_N${N}_${U}_${V}.log" 2>&1
