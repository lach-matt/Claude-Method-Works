#!/bin/sh
# R-WPP: one job under the rules; $1 tag, rest = command (run in code/)
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpp
cd $R/code_fix || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
AV=$(free -m | awk '/^Mem:/{print $7}'); [ "$AV" -gt 4000 ] || { echo "mem $AV too low" >&2; exit 3; }
tag=$1; shift
echo "$(date +%T) start $tag avail $AV" >> $R/runs.log
python3 $R/cpurun.py $R/out/time_$tag.txt timeout 5400 nice -n 19 "$@" > $R/out/$tag.json 2> $R/out/$tag.err
rc=$?
echo "$(date +%T) end $tag rc $rc $(cat $R/out/time_$tag.txt)" >> $R/runs.log
echo "rc $rc"; cat $R/out/time_$tag.txt
