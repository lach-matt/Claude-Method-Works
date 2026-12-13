#!/bin/sh
# WPP: one short job of mine (selftest / validate / costs), under the rules; $1 = output tag, rest = wpp.py arguments.
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpp || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] || { echo "mem $AV too low" >&2; exit 3; }
tag=$1; shift
python3 ev/cpurun.py out/time_$tag.txt timeout 3000 nice -n 19 python3 wpp.py "$@" > out/$tag.json 2> out/$tag.err
echo "rc $?"; cat out/time_$tag.txt
