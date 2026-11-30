#!/bin/bash
# post-processing of a finished run: coefficients, rates, residuals (raw and printed), jets, record comparison
# usage: post_run.sh CASE DIR PREFIX P (dd|qd) "QUANTA" SAPPRATES [record files...]
set -e
CASE=$1; DIR=$2; PRE=$3; P=$4; QUANTA=$5; SAPP=$6
SOL=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver
B=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv
cd $DIR
[ -f $PRE.coef ] || $B/coef_$P $PRE.elem $PRE.coef
python3 $SOL/rates.py $CASE $PRE.coef $SAPP rates.json > rates.out
EVALRES=$B/evalres_$P python3 $SOL/post.py $CASE $PRE.coef post "$QUANTA" 7 > post.out
echo done
