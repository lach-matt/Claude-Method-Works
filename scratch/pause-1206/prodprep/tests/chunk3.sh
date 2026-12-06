#!/bin/bash
echo 10 > /proc/self/autogroup 2>/dev/null   # CPU policy (coordinator): autogroup nice 10
# after mA_r17: hocheck.py's x-tail on real M = 184 data (the N1 data of the production grid wrapped as a hand-off file),
# NRAY's M = 16 rows at odd counts, then column 0 rows 17-25
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
while pgrep -f 'prodprep/build/rule' > /dev/null; do sleep 10; done
cd $P/tests
nice -n 19 $P/build/rule n1handoff $P/nray/n40.cfg out=$P/tests/n1x > n1x.out 2>/dev/null
DIG=$(grep -o 'digest [0-9a-f]*' n1x.out | awk '{print $2}')
{ printf 'RULEHO2\ncase a26fc2a7efe595c9f1a0f0c83de9307d51dff920d2616a35e4261aa88779b993 seg 0 col 0 nr 30 pv 39 M 184 digest %s\n' $DIG; cat n1x/handoff_n1.bin; } > n1x/fake.bin
sha256sum n1x/fake.bin | awk '{print $1"  fake.bin"}' > n1x/fake.bin.sha256
nice -n 19 python3 $P/prod/hocheck.py n1x/fake.bin --seg 0 --nr 30 --pv 39 --M 184 --xtail 1e-56 > hocheck_n1x.out 2>&1; echo "exit $?" >> hocheck_n1x.out
rm -f n1x/handoff_n1.txt
$P/nray/m16/run.sh
cd $P/meas && exec ./job2.sh "$@"
