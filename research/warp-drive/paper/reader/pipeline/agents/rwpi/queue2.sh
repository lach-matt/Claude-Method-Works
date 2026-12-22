#!/bin/bash
# R-WP-I queue 2: after queue 1. (a) Lambda of (2,1) on WP-I's own region_4.json (copy); (b) region 4 recomputed at
# 320 bits in rwpi/prod; (c) Lambda of (2,1) on it.  One job at a time, each through job.sh.
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpi
until grep -q 'queue1 done' $R/queue1.log; do sleep 10; done
$R/job.sh $R/test/ovl_w.log 300 python3 -I -B $R/test/ovl_one.py $R/prod_w 2 1 4
$R/job.sh $R/test/region320.log 5000 python3 -I -B $R/code/s5ovl.py region $R/prod 4 --prec 320
$R/job.sh $R/test/ovl320.log 300 python3 -I -B $R/test/ovl_one.py $R/prod 2 1 4
echo queue2 done
