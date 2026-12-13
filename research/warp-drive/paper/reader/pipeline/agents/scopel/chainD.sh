#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopel
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while kill -0 15106 2>/dev/null || kill -0 18498 2>/dev/null || pgrep -f "scopel/levelL.py" >/dev/null; do sleep 20; done
while [ $(free -m | awk 'NR==2{print $7}') -lt 4000 ]; do echo "$(date +%T) chainD waits for memory" >> runs.done; sleep 60; done
echo "$(date +%T) chainD starts" >> runs.done
JT=1800 exec timeout 5900 ./chainL.sh none "_LLA|SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1 SL_SCH=2 SL_K1L2=1|2 6 -1.1 3e-06|" "_LLA|SH_ROT=1 SH_CSTAR=0.375 SL_SCH=2 SL_K1L2=1|2 6 -2.0 3e-05|" "_LNW|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.76|1 4 -2.0 1e-05|" "_LNF|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 G0V_NW=0.76 SL_NWF=1|1 4 -2.0 1e-05|"
