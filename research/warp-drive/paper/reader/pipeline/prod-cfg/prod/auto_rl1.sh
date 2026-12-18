#!/bin/bash
# After the verification of conv1/: relabel segment 0 to the new digest, finish (push) segment 0 with the recorded
# acceptance, remove its cell files but (0,0), (0,1), and launch segment 1 at (9, 50).  Stops at the first failure.
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
L=$P/run_s1A/auto_rl1.log; CK=$P/run_s1A/check_00; OUT=$P/run_s1A/out
OLD=a26fc2a7efe595c9f1a0f0c83de9307d51dff920d2616a35e4261aa88779b993; NEW=e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13
log() { echo "$(date -u +%FT%TZ) $*" >> $L; }
log "waiting for the verification (conv1/verify.log)"
while ! grep -q VDONE $P/conv1/verify.log 2>/dev/null; do sleep 30; done
n=$(grep -c "byte for byte" $P/conv1/verify.log)
if [ "$n" != 2 ] || grep -q DIFFERS $P/conv1/verify.log; then log "verification failed: nothing relabelled, segment 1 not started"; exit 1; fi
log "verification passed: cells (0,0), (0,1) recomputed under $NEW equal the production's relabelled"
cp $OUT/handoff_00.bin.sha256 $CK/handoff_00.bin.sha256.v1; cp $OUT/elem_00.bin.sha256 $CK/elem_00.bin.sha256.v1
{ echo "# segment 0 relabelled from the parameter digest $OLD"
  echo "# to $NEW ($(date -u +%FT%TZ)); only the case digest in each header changes (accepted_00.md)"
  echo "## before"; cat $OUT/handoff_00.bin.sha256 $OUT/elem_00.bin.sha256
  for c in 0000_0000 0000_0001; do echo "$(tail -c 64 $OUT/seg_00/cell_$c.bin)  seg_00/cell_$c.bin (embedded)"; done
  python3 $P/conv1/relabel.py handoff $OUT/handoff_00.bin $OUT/handoff_00.bin $OLD $NEW || exit 1
  python3 $P/conv1/relabel.py elem $OUT/elem_00.bin $OUT/elem_00.bin $OLD $NEW || exit 1
  for c in 0000_0000 0000_0001; do python3 $P/conv1/relabel.py cell $OUT/seg_00/cell_$c.bin $OUT/seg_00/cell_$c.bin $OLD $NEW || exit 1; done
  echo "## after"; cat $OUT/handoff_00.bin.sha256 $OUT/elem_00.bin.sha256
  for c in 0000_0000 0000_0001; do echo "$(tail -c 64 $OUT/seg_00/cell_$c.bin)  seg_00/cell_$c.bin (embedded)"; done
  echo "## the verification"; grep -v "^20" $P/conv1/verify.log
} > $CK/relabel_00.txt 2>&1 || { log "relabelling failed (see $CK/relabel_00.txt)"; exit 1; }
log "relabelled: $(grep -c ' -> ' $CK/relabel_00.txt) files"
for t in T1 T2; do { head -1 $P/conv1/$t.cfg >/dev/null; grep '^segment 16' $P/conv1/$t.cfg; grep 'max|r| per outer step\|^seg 1 diag' $P/conv1/$t.log; } > $CK/conv16_$t.txt; done
sed -i "s/^WANT_DIGEST=$OLD/WANT_DIGEST=$NEW/" $P/prod/seg_finish.sh $P/prod/seg_launch.sh
grep -q "^WANT_DIGEST=$NEW" $P/prod/seg_finish.sh && grep -q "^WANT_DIGEST=$NEW" $P/prod/seg_launch.sh || { log "WANT_DIGEST not updated"; exit 1; }
cd $P/prod
if ACCEPT_CONV=1 PUSH_ELEM=1 ./seg_finish.sh 0 >> $L 2>&1; then log "seg_finish 0 ok"; else log "seg_finish 0 FAILED; segment 1 not started"; exit 1; fi
find $OUT/seg_00 -name 'cell_*.bin' ! -name 'cell_0000_0000.bin' ! -name 'cell_0000_0001.bin' -delete
log "segment 0 cell files removed but (0,0), (0,1); $(df -h --output=avail $OUT | tail -1) free"
FORCE=1 THREADS=2 BATCH=2 ./seg_launch.sh 1 >> $L 2>&1; log "seg_launch 1 rc=$?"
