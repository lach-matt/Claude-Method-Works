#!/bin/sh
# WPP: one end-to-end run (SLAB-G's S_F and r_w with WPPProvider in the loop) under the rules; $1 tag, $2 WPP dump, $3 SG dump, rest K's
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpp || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] || { echo "mem $AV too low" >&2; exit 3; }
tag=$1; w=$2; s=$3; shift 3
(cd ev && sh ./memguard_e2e.sh $$ $tag) &
echo "$(date +%T) start e2e $tag avail $AV" >> ev/runs.log
WPP_RW=${WPP_RW:-1} python3 ev/cpurun.py out/time_$tag.txt timeout 5400 nice -n 19 python3 wpp_e2e.py $w $s "$@" > out/$tag.json 2> out/$tag.err
rc=$?
echo "$(date +%T) end e2e $tag rc $rc" >> ev/runs.log
echo "rc $rc"; cat out/time_$tag.txt; cat ev/memguard_$tag.max
