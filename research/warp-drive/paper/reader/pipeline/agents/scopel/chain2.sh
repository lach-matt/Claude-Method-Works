#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopel
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while kill -0 9450 2>/dev/null; do sleep 20; done
while [ $(free -m | awk 'NR==2{print $7}') -lt 4000 ]; do echo "$(date +%T) chain2 waits for memory" >> runs.done; sleep 60; done
JT=1800 exec timeout 5700 ./chainL.sh none "_LKJ|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1|1 4 -1.1 1e-06|" "_LKJ|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1|2 4 -1.1 3e-06|" "_LA0|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 SL_AAS=1e-9|1 4 -1.1 1e-06|" "_LA0|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 SL_AAS=1e-9|2 4 -1.1 3e-06|" "_LK0|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 SL_KRS=1e-30|1 4 -1.1 1e-06|" "_LK0|SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1 SL_KRS=1e-30|2 4 -1.1 3e-06|"
