#!/bin/sh
# SCOPE-R: one ZSC run with a fixed choice and an optional K3 floor. usage: one.sh SEED U MU TH TH2 SB SPL K3F SUF
R=$(dirname "$0"); cd "$R" || exit 1
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "avail $A MB: not starting"; exit 3; }
ZSC_X="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr"
echo "$(date +%T) started $1 4 $2 q_dDK $3 _$9 [TH=$4 TH2=$5 SB=$6 SPL=$7 K3F=$8] avail $A MB" >> runs.done
G0V_ENV="$ZSC_X SCOPE_K3F=$8" G0V_TH=$4 G0V_TH2=$5 G0V_SB=$6 G0V_SPL=$7 G0V_SUF=_$9 PT=1100 sh ./runR.sh $1 4 $2 q_dDK $3
