#!/bin/bash
# PROD-PREP: launch, or resume, one Zeno segment of the production of (1, D_A) by the rule (rule/, P-APPC2).
#   usage: seg_launch.sh [S]            S = segment index (default 0)
#   env:   THREADS (4), BATCH (4), NICE (5), AGNICE (0; the autogroup nice), FORCE=1 (start although the reference run
#          s1C_r is running; sets AGNICE=0 since 2026-12-06 14:00 UTC: production shares the cores with the reference equally, by the author's decision of 2026-12-05; AGNICE_FORCE overrides),
#          RUN (the run directory, default $P/run_s1A)
# Resume = the same command: finished cells are read back from $RUN/out/seg_SS/cell_*.bin (checksummed), a batch in
# progress from its checkpoint (written after an outer step at most every 30 minutes); an outer step depends on G alone,
# so a resumed run gives the same integers as an uninterrupted one (README "Resume").  Segment S > 0 starts from
# $RUN/out/handoff_{S-1}.bin, fetched from the checkpoint branch if it is not on disk.  When the segment ends
# (its log says "segment S done"), run seg_finish.sh S: it verifies the hand-off and pushes it to the checkpoint branch.
set -u
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
REPO=/home/user/Claude-Method-Works
RULESRC=$REPO/research/warp-drive/paper/reader/rule
S=${1:-0}; SS=$(printf %02d $S)
RUN=${RUN:-$P/run_s1A}; OUT=$RUN/out; CFG=$RUN/s1A.cfg; BUILD=$RUN/build
THREADS=${THREADS:-4}; BATCH=${BATCH:-4}; NICE=${NICE:-5}; AGNICE=${AGNICE:-0}; [ "${FORCE:-0}" = 1 ] && AGNICE=${AGNICE_FORCE:-0}
WANT_DIGEST=e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13     # rule params of prodprep/cfg/s1A.cfg
WANT_BIN_MD5=d35075ff25af6a612112bd408fb6eb75                                     # rule built from 28489450's rule/
CKBR=ccr-af9edcf6-checkpoint; CKDIR=handoffs/s1A
mkdir -p $RUN $OUT
log() { echo "$(date -u +%FT%TZ) $*" | tee -a $RUN/launch.log; }

# 1. the frozen configuration and binary of this production (made once, then only checked)
[ -f $CFG ] || cp $P/cfg/s1A.cfg $CFG
if [ ! -x $BUILD/rule ]; then
  mkdir -p $BUILD
  if [ "$(md5sum < $P/build/rule 2>/dev/null | cut -c1-32)" = "$WANT_BIN_MD5" ]; then cp $P/build/rule $BUILD/rule
  else (cd $RULESRC && make BUILD=$BUILD $BUILD/rule) > $RUN/build.log 2>&1 || { log "build failed (see $RUN/build.log)"; exit 1; }; fi
fi
md5=$(md5sum < $BUILD/rule | cut -c1-32)
[ "$md5" = "$WANT_BIN_MD5" ] || { log "rule binary md5 $md5, expected $WANT_BIN_MD5 (rule/ or the compiler changed): not started"; exit 1; }
dig=$($BUILD/rule params $CFG | awk '/parameter digest/ {print $3}')
[ "$dig" = "$WANT_DIGEST" ] || { log "parameter digest $dig, expected $WANT_DIGEST: $CFG is not the production configuration; not started"; exit 1; }

# 2. already finished, or already running?
if [ -s $OUT/handoff_$SS.bin ] && [ -s $OUT/handoff_$SS.bin.sha256 ] && grep -qs "segment $S done" $RUN/seg_$SS.log; then
  log "segment $S is finished (handoff_$SS.bin); run seg_finish.sh $S if it is not yet pushed"; exit 0; fi
if [ -f $RUN/seg_$SS.pid ] && kill -0 $(cat $RUN/seg_$SS.pid) 2>/dev/null && \
   tr '\0' ' ' < /proc/$(cat $RUN/seg_$SS.pid)/cmdline | grep -q "rule run $CFG $S"; then
  log "segment $S is running (PID $(cat $RUN/seg_$SS.pid))"; exit 0; fi

# 3. the cores: the reference run s1C_r must not be slowed (nice 5, four threads)
if pgrep -f 'solver_qd_fix s1C.cfg' > /dev/null && [ "${FORCE:-0}" != 1 ]; then
  log "the reference run s1C_r holds the cores; not started (FORCE=1 runs beside it at autogroup nice 10, the policy for jobs beside the reference)"; exit 1; fi

# 4. the hand-off this segment starts from (segment S > 0)
if [ $S -gt 0 ]; then
  PS=$(printf %02d $((S - 1)))
  if [ ! -s $OUT/handoff_$PS.bin ]; then
    log "handoff_$PS.bin not on disk: fetching it from $CKBR"
    WT=$RUN/ckpt_clone; [ -d $WT/.git ] || git clone -q --branch $CKBR --single-branch $REPO $WT
    git -C $WT pull -q --ff-only "$(git -C $REPO remote get-url origin)" $CKBR || { log "fetch of $CKBR failed"; exit 1; }
    cp $WT/$CKDIR/handoff_$PS.bin $WT/$CKDIR/handoff_$PS.bin.sha256 $OUT/ || { log "handoff_$PS.bin is not on $CKBR"; exit 1; }
  fi
  python3 $P/prod/hocheck.py $OUT/handoff_$PS.bin --case $WANT_DIGEST --seg $((S - 1)) > $RUN/hocheck_in_$PS.out 2>&1 || \
    { log "handoff_$PS.bin failed its check ($RUN/hocheck_in_$PS.out)"; exit 1; }
fi

# 5. disk (costs.py): segment 0 writes 2.72 GB of cell files (2.86 MB each without element records, 44 kB per element
#    node owned) and a 1.14 GB element file; segments 1-5 1.83, 0.68, 0.39, 0.24, 0.44 GB.  A full disk stops the run
#    (write failed), so refuse unless the segment fits with 0.6 GB to spare (seg_finish.sh CLEAN_CELLS=1 frees a
#    finished segment's cell files).
NEED_KB=(4500000 2500000 1300000 1000000 850000 1050000)
free_kb=$(df -k --output=avail $RUN | tail -1)
[ $free_kb -gt ${NEED_KB[$S]} ] || { log "only $((free_kb / 1000)) MB free, segment $S needs about $((NEED_KB[$S] / 1000)) MB; not started"; exit 1; }

# 6. start (or resume) in the background, detached; the PID is recorded for exact-PID control
cd $RUN
# sched_autogroup is enabled here: a setsid'd job is its own scheduling group and its nice value does not yield to
# other groups; AGNICE sets the group's own nice (10 beside the reference run, by the coordinator's policy; 0 when the machine is free)
setsid nohup bash -c "echo $AGNICE > /proc/self/autogroup; exec nice -n $NICE $BUILD/rule run $CFG $S out=$OUT threads=$THREADS batch=$BATCH ckpt_minutes=30" >> $RUN/seg_$SS.log 2>&1 < /dev/null &
echo $! > $RUN/seg_$SS.pid
log "segment $S started (PID $!, nice $NICE, autogroup nice $AGNICE, threads $THREADS, batch $BATCH); log $RUN/seg_$SS.log"
