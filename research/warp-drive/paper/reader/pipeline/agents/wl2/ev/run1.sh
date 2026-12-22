#!/bin/sh
# W-L2 copy of WPE's run1.sh (levelM_wl2.py, foreground). WPE: one fixed-choice ZSC run of levelM_wpe.py (COMB27's levelM_dz.py 38c26247 + the WPE patches), dump on.
# usage: run1.sh SEED U MU TH TH2 SB SPL SUF "EXTRA_ENV"
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2/ev; cd "$R" || exit 1
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "avail $A MB: not starting" >> runs.done; exit 3; }
ZSC_X="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr"
echo "$(date +%T) started $1 4 $2 q_dDK $3 _$8 [TH=$4 TH2=$5 SB=$6 SPL=$7 EXTRA=$9] avail $A MB" >> runs.done
G0V_ENV="$ZSC_X $9" G0V_TH=$4 G0V_TH2=$5 G0V_SB=$6 G0V_SPL=$7 G0V_SUF=_$8 C27_PY=levelM_wl2.py PT=3300 sh ./runR.sh $1 4 $2 q_dDK $3
