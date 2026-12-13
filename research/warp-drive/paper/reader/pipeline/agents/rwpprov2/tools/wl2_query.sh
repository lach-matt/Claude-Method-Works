#!/bin/bash
# R-WP-PROV2 check 6: W-L2 ad_wpf through the provider on the p1A copy (hybrid, s1_dump.json, fresh build, no cache),
# stopped by this script once the query's last level is printed (the 'points:' line follows it).  One job, one waiter.
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov2
P=$R/w; O=$R/runs/WL2q; I=$P/out/pass_0/WL2_p1A
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
avail=$(free -m | awk '/^Mem:/ {print $7}')
if [ "$avail" -le 4000 ]; then echo "free $avail MB: not started"; exit 99; fi
[ -e $O ] && { echo "$O exists"; exit 8; }
mkdir -p $O; cp $I/var1_ad_wpf.json $I/sel_ad_wpf.npz $I/o2cov_s1_A_base.npz $I/zeta0_t1e-06.npz $I/zeta1_ev_lJ.npz $O/
md5sum $O/* > $O/inputs.md5
cd $P/cons/wl2
echo "start $(date -u +%FT%TZ) free $avail" > $O/job.log
WPF_OUT=$O WPPROV_STORE=$P/p1Acopy WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_S1=$P/out/pass_0/s1_dump.json \
  timeout 5900 nice -n 19 python3 $P/cpurun.py python3 wdrun2.py $O/var1_ad_wpf.json > $O/run.log 2>&1 &
pid=$!
while kill -0 $pid 2>/dev/null; do
  if grep -q '^points:' $O/run.log; then
    pkill -TERM -f "wdrun2.py $O/var1_ad_wpf.json"; sleep 5; echo "stopped after the query $(date -u +%FT%TZ)" >> $O/job.log; break
  fi
  sleep 15
done
wait $pid; echo "end $(date -u +%FT%TZ) rc $?" >> $O/job.log
grep '^query level 14\|status\|s1 used\|built' $O/run.log | cut -c1-200
cat $O/job.log
