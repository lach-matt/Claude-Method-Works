#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopel
echo $$ > chainE1.pid
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s)
while [ ! -s chainA.pid ] || kill -0 $(cat chainA.pid) 2>/dev/null || pgrep -f "scopel/levelL.py" >/dev/null; do
  sleep 20; if [ $(( $(date +%s) - T0 )) -gt 36000 ]; then echo "$(date +%T) chainE1 gave up waiting" >> runs.done; exit 3; fi
done
T0=$(date +%s)
while [ $(free -m | awk 'NR==2{print $7}') -lt 4000 ]; do echo "$(date +%T) chainE1 waits for memory" >> runs.done; sleep 60;
  if [ $(( $(date +%s) - T0 )) -gt 5400 ]; then echo "$(date +%T) chainE1 gave up on memory" >> runs.done; exit 4; fi; done
echo "$(date +%T) chainE1 starts" >> runs.done
JT=1800 exec timeout 5900 ./chainL.sh none "_LF0|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0U_SFS=1e-6|1 4 -2.0 1e-05|" "_LF0|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0U_SFS=1e-6|2 4 -2.0 3e-05|" "_LNW|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.76|1 4 -2.0 1e-05|" "_LNF|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.76 SL_NWF=1|1 4 -2.0 1e-05|"
