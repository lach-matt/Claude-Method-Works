#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep; cd $P/conv1
OLD=a26fc2a7efe595c9f1a0f0c83de9307d51dff920d2616a35e4261aa88779b993; NEW=e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13
while ! grep -q DONE run.log; do sleep 20; done
echo "$(date -u +%FT%TZ) start verify" >> verify.log
nice -n 5 $P/run_s1A/build/rule run V2.cfg 0 out=$P/conv1/verify threads=2 batch=2 ckpt_minutes=30 > V2.log 2>&1
echo "$(date -u +%FT%TZ) end verify rc=$?" >> verify.log
mkdir -p rl
for c in cell_0000_0000.bin cell_0000_0001.bin; do
  python3 relabel.py cell $P/run_s1A/out/seg_00/$c rl/$c $OLD $NEW >> verify.log 2>&1
  if cmp -s rl/$c verify/seg_00/$c; then echo "$c: production relabelled = recomputed under the new digest, byte for byte" >> verify.log
  else echo "$c: DIFFERS" >> verify.log; cmp rl/$c verify/seg_00/$c >> verify.log 2>&1; fi
done
echo VDONE >> verify.log
