#!/bin/sh
# DZ-FIX chain M: wait for the enclosure job (PID $1), the mapping checks (both seeds), then the first reference runs
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/dzfix
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while kill -0 "$1" 2>/dev/null; do sleep 20; done
shift
for s in 1 2; do
  echo "$(date +%T) mapcheck s$s" >> runs.done
  DZ_EXIT=1 DZ_PATCH=dz2,zfr nice -n 19 python3 levelJ_dz.py $s 4 -2.0 1e-05 > mapcheck_s$s.log 2>&1
  echo "$(date +%T) mapcheck s$s rc $?" >> runs.done
done
JT=2700 ./chainD.sh "$@"
