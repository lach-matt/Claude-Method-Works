#!/bin/bash
echo 10 > /proc/self/autogroup 2>/dev/null   # CPU policy (coordinator): autogroup nice 10
# quick tests between measurement jobs (one run at a time): the tiny case tB2 through its hand-offs (hocheck.py), and
# the self-test of ho_vs_ref.py on the reference line
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
R=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/rule
cd $P/tests
while pgrep -f 'prodprep/build/rule' > /dev/null; do sleep 10; done
nice -n 19 $P/build/rule run $R/cfg/tB2.cfg out=$P/tests/tB2 > tB2.log 2>&1
D=$(nice -n 19 $P/build/rule params $R/cfg/tB2.cfg | awk '/parameter digest/ {print $3}')
for s in 0 1 2; do echo "== handoff_0$s"; nice -n 19 python3 $P/prod/hocheck.py tB2/handoff_0$s.bin --case $D --seg $s --nr 3 --pv 4 --xtail; done > hocheck_tB2.out 2>&1
# a damaged copy must fail
cp tB2/handoff_01.bin bad.bin; cp tB2/handoff_01.bin.sha256 bad.bin.sha256; printf '\x01' | dd of=bad.bin bs=1 seek=300 conv=notrunc 2>/dev/null
sha256sum bad.bin | awk '{print $1"  bad.bin"}' > bad.bin.sha256
nice -n 19 python3 $P/prod/hocheck.py bad.bin --seg 1 > hocheck_bad.out 2>&1; echo "damaged copy: exit $?" >> hocheck_bad.out
nice -n 19 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/prod/ho_vs_ref.py --selftest /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/qdref/line15.npz > hovsref_selftest.out 2>&1; echo "exit $?" >> hovsref_selftest.out
echo DONE > qtests.done
cd $P/meas && exec ./job2.sh "$@"
