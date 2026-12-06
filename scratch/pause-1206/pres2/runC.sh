#!/bin/sh
# P-RES2: levelS.py (a copy of RIG-S1's) up to the residual conversion of one case, with a given conversion lattice.
# usage: runC.sh SEED USTAR MU GRES OUTJSON [MULTI]  (MULTI: further "glob|grid" specs, ";"-separated, converted in the same run)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2
cd "$G" || exit 1
echo 10 > /proc/self/autogroup
S=$1; N=4; U=$2; MU=$3
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6
LG=0,0.3,1,2,3,5,10,30; LS=3; NW=0.5
L0G=0,0.1,0.3,1; L0W=0.3; ZZ="G0V_L0=$L0W G0W_L0G=$L0G"
EXTRA="G0V_ONE=1 G0V_LG=$LG G0V_LS=$LS P20K0=1 G0V_NW=$NW P22NL=1 P22T3=1 $ZZ"
TAG=_vH_res2
env $EXTRA RIG_GRES="$4" RES2_STOP="$5" RES2_MULTI="$6" G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=$TAG G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 -B "$G/levelS.py" "$S" "$N" "$U" "$MU" > "$5.log" 2>&1
echo "$(date +%T) end $S $U $MU $4 rc $?" >> "$G/runs.done"
