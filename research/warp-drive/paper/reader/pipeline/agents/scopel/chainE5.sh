#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopel
echo $$ > chainE5.pid
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s)
while [ ! -s chainE4.pid ] || kill -0 $(cat chainE4.pid) 2>/dev/null || pgrep -f "scopel/levelL.py" >/dev/null; do
  sleep 20; if [ $(( $(date +%s) - T0 )) -gt 36000 ]; then echo "$(date +%T) chainE5 gave up waiting" >> runs.done; exit 3; fi
done
T0=$(date +%s)
while [ $(free -m | awk 'NR==2{print $7}') -lt 4000 ]; do echo "$(date +%T) chainE5 waits for memory" >> runs.done; sleep 60;
  if [ $(( $(date +%s) - T0 )) -gt 5400 ]; then echo "$(date +%T) chainE5 gave up on memory" >> runs.done; exit 4; fi; done
echo "$(date +%T) chainE5 starts" >> runs.done
JT=1800 exec timeout 5900 ./chainL.sh none "_LLA|SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1 SL_SCH=2 SL_K1L2=1|1 6 -2.0 1e-05|" "_LK0|SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1 SL_KRS=1e-30|1 6 -2.0 1e-05|" "_LLA|SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1 SL_SCH=2 SL_K1L2=1|1 6 -1.1 1e-06|"
