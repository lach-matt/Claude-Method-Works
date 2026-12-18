#!/bin/sh
# W-L2 copy of rpflt/run/pf.sh (G = S/wl2/ev7). PREFLIGHT: one guarded ZSC run (full rule unless G0V_TH/G0V_SB/G0V_TH2/G0V_SPL are exported). usage: pf.sh SEED U MU SUF "ENV"
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2/ev7; cd "$R" || exit 1
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
A=$(free -m | awk 'NR==2{print $7}'); [ "$A" -gt 4000 ] || { echo "$(date +%T) avail $A MB: not starting $1 $2 $4" >> runs.done; exit 3; }
ZSC_X="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr"
echo "$(date +%T) started $1 $2 $3 _$4 [TH=$G0V_TH TH2=$G0V_TH2 SB=$G0V_SB SPL=$G0V_SPL] [$5] avail $A MB" >> runs.done
G0V_ENV="$ZSC_X $5" G0V_SUF=_$4 PT=${PT:-2400} sh ./runR.sh $1 4 $2 q_dDK $3
