#!/bin/sh
# usage: runP.sh SEED N USTAR MU X   (spot check of P-GRD19's face integrands; nice 19)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rp19r
cd "$G" || exit 1
S=$1; N=$2; U=$3; MU=$4; X=$5; OM=${6:-0.68}
TH2=0.0003,0.001,0.003,0.01,0.03,0.1; T1F=1e-5; RB=0.001,0.003; CR=1,0.1
SPL=0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.1,0.03,0.01,0.003,0.001
OMG0=0.8,0.7,0.68,0.66,0.645,0.635,0.62,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378
OMG=0.95,0.9,0.85,$OMG0
if [ "$N" = 4 ]; then TH=0.5,0.625,0.6875,0.75,0.8125,0.875,1; SB=0.01,1e-4,1e-6; else TH=1; SB=1e-4,1e-6,1e-8; fi
env P19=1 P19_X=$X P19_OM=$OM G0R_K16=1 G0R_OMG=$OMG G0M_YS=1 G0M_SB=$SB G0H_RULE=1 G0H_TAG=_p19 G0H_HYPS= G0H_THETAS=$TH G0H_TH2=$TH2 G0L_T1F=$T1F G0H_R=$RB G0H_CR=$CR G0H_SPLIT=$SPL \
  nice -n 19 python3 "$G/levelP.py" "$S" "$N" "$U" "$MU" > "$G/p_s${S}_N${N}_${U}_${MU}_${X}.log" 2>&1
