#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopel
echo $$ > chainE2.pid
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s)
while [ ! -s chainE1.pid ] || kill -0 $(cat chainE1.pid) 2>/dev/null || pgrep -f "scopel/levelL.py" >/dev/null; do
  sleep 20; if [ $(( $(date +%s) - T0 )) -gt 36000 ]; then echo "$(date +%T) chainE2 gave up waiting" >> runs.done; exit 3; fi
done
T0=$(date +%s)
while [ $(free -m | awk 'NR==2{print $7}') -lt 4000 ]; do echo "$(date +%T) chainE2 waits for memory" >> runs.done; sleep 60;
  if [ $(( $(date +%s) - T0 )) -gt 5400 ]; then echo "$(date +%T) chainE2 gave up on memory" >> runs.done; exit 4; fi; done
echo "$(date +%T) chainE2 starts" >> runs.done
JT=1800 exec timeout 5900 ./chainL.sh none "_LNF5|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.5 SL_NWF=1|1 4 -2.0 1e-05|" "_LLA|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 SL_SCH=2 SL_K1L2=1 SL_DG=1e-05,0.001870858654694431,0.01,3e-4,0.14|1 4 -2.0 1e-05|" "_LLA|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 SL_SCH=2 SL_K1L2=1 SL_DG=3e-05,0.0005612575964083293,0.003,1e-4,0.12|2 4 -2.0 3e-05|" "_LNF5|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.5 SL_NWF=1|2 4 -2.0 3e-05|" "_LNW6|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.6|1 4 -2.0 1e-05|"
