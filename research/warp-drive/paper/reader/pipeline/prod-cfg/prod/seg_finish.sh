#!/bin/bash
# PROD-PREP: after a segment of (1, D_A) has ended, check it and push its hand-off to the checkpoint branch
# (author's decision of 2026-11-28, notes/DECISIONS.md: hand-offs on ccr-af9edcf6-checkpoint, never merged).
#   usage: seg_finish.sh [S]        env: RUN (default $P/run_s1A), PUSH_ELEM=1 (also push the element file in 95 MB parts),
#          CLEAN_CELLS=1 (after the push, delete the segment's cell files but cells (0,0), (0,1) of segment 0)
# Checks, each written to $RUN/check_SS/: the hand-off by hocheck.py (checksum, header, the canonical digest rebuilt
# independently, the top-eight x-coefficients against 1e-56); the per-cell convergence by segcheck.py (every cell's last
# max|r| <= 1e-57 or at the floor); the element file's checksum.  A failing check stops before the push: the remedy is a
# specification decision (I-RULE's plan), not a rerun.  The push goes through a clone of the checkpoint branch in
# $RUN/ckpt_clone, so the session's working tree is never touched.
set -u
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
REPO=/home/user/Claude-Method-Works
S=${1:-0}; SS=$(printf %02d $S)
RUN=${RUN:-$P/run_s1A}; OUT=$RUN/out; CFG=$RUN/s1A.cfg
WANT_DIGEST=e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13
CKBR=ccr-af9edcf6-checkpoint; CKDIR=handoffs/s1A
COLS=(16 24 28 30 31 32)                      # the column after each segment (sec:appc-parameters: 0-15, 16-23, ...)
CK=$RUN/check_$SS; mkdir -p $CK
log() { echo "$(date -u +%FT%TZ) $*" | tee -a $RUN/finish.log; }

grep -qs "segment $S done" $RUN/seg_$SS.log || { log "segment $S has not ended (no 'segment $S done' in $RUN/seg_$SS.log)"; exit 1; }
[ -s $OUT/handoff_$SS.bin ] || { log "no $OUT/handoff_$SS.bin"; exit 1; }

# 1. checks
python3 $P/prod/hocheck.py $OUT/handoff_$SS.bin --case $WANT_DIGEST --seg $S --col ${COLS[$S]} --nr 30 --pv 39 --M 184 --xtail 1e-56 \
  > $CK/hocheck.out 2>&1; rc_h=$?
python3 $P/prod/segcheck.py $OUT/seg_$SS 1e-57 > $CK/segcheck.out 2>&1; rc_s=$?
(cd $OUT && sha256sum -c elem_$SS.bin.sha256) > $CK/elemsha.out 2>&1; rc_e=$?
grep -h 'hand-off of segment\|segment .* done\|so far' $RUN/seg_$SS.log | tail -3 > $CK/runlog_tail.txt
# segment 0 only, informational (not a gate): against the quad-double reference on the same line, xi^(16) = xi_15 of the
# reference's 30-column grid.  Default: the M = 124 line of s1A_r (n1tol 1e-34, about 1e-42 relative); a line from the
# M = 184 rerun s1C_r (solver/ckptline.py on a copy of its checkpoint after column 15) is better: REFLINE=that.npz
if [ $S -eq 0 ]; then
  REFLINE=${REFLINE:-/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/qdref/line15.npz}
  [ -f $REFLINE ] && nice -n 19 python3 $P/prod/ho_vs_ref.py $OUT/handoff_00.bin $REFLINE > $CK/vs_ref.out 2>&1
fi
log "segment $S checks: hand-off rc=$rc_h, convergence rc=$rc_s, element file rc=$rc_e (details in $CK)"
if [ $rc_h -ne 0 ] || [ $rc_e -ne 0 ]; then log "a file check failed: not pushed"; exit 1; fi
if [ $rc_s -ne 0 ]; then
  if [ "${ACCEPT_CONV:-0}" = 1 ] && [ -s $CK/ACCEPTED.md ]; then
    log "the convergence criterion failed (see $CK/segcheck.out); accepted by the decision recorded in $CK/ACCEPTED.md"
  else log "the convergence criterion failed (see $CK/segcheck.out): not pushed; the next segment must wait for a decision"; exit 1; fi
fi

# 2. push the hand-off (and the records that identify it) to the checkpoint branch
WT=$RUN/ckpt_clone; ORIGIN=$(git -C $REPO remote get-url origin)
[ -d $WT/.git ] || git clone -q --branch $CKBR --single-branch $REPO $WT || { log "clone failed"; exit 1; }
git -C $WT pull -q --ff-only "$ORIGIN" $CKBR || { log "pull of $CKBR from origin failed"; exit 1; }
mkdir -p $WT/$CKDIR
cp $OUT/handoff_$SS.bin $OUT/handoff_$SS.bin.sha256 $WT/$CKDIR/
cp $CFG $WT/$CKDIR/s1A.cfg; $RUN/build/rule params $CFG > $WT/$CKDIR/params.txt
cp $OUT/elem_$SS.bin.sha256 $WT/$CKDIR/
cp $CK/hocheck.out $WT/$CKDIR/hocheck_$SS.out; cp $CK/segcheck.out $WT/$CKDIR/segcheck_$SS.out
[ -f $CK/vs_ref.out ] && cp $CK/vs_ref.out $WT/$CKDIR/vs_ref_$SS.out
[ -f $CK/ACCEPTED.md ] && cp $CK/ACCEPTED.md $WT/$CKDIR/accepted_$SS.md
for f in rmax_$SS.tsv relabel_$SS.txt conv16_T1.txt conv16_T2.txt; do [ -f $CK/$f ] && cp $CK/$f $WT/$CKDIR/$f; done
grep -v '^  cell' $RUN/seg_$SS.log > $WT/$CKDIR/seg_$SS.log; grep '^  cell' $RUN/seg_$SS.log > $WT/$CKDIR/seg_${SS}_cells.log
if [ ! -f $WT/$CKDIR/README.md ]; then cat > $WT/$CKDIR/README.md <<'EOR'
# Hand-offs of the production of (1, D_A) by the rule (P-APPC2, rule/)

One set per Zeno segment S (columns 0-15, 16-23, 24-27, 28-29, 30, 31; M = 184; (N_o, N_i) = (9, 25) in segment 0 and
(9, 50) in segments 1-5, see accepted_00.md; p = 52; layout B):
- `handoff_SS.bin`, `.sha256`: the hand-off state of def:appc-handoff (the right edge of the segment's last column,
  every row, field R, m, n, W, v-node and x-node) in the rule's compact binary, with the digest of its canonical string in
  the header. `rule run s1A.cfg S+1 out=DIR` starts the next segment from it (copy both files into DIR).
- `s1A.cfg`, `params.txt`: the configuration and its canonical parameters (parameter digest e725aa99...; segment 0 relabelled from a26fc2a7..., accepted_00.md).
- `elem_SS.bin.sha256`: the checksum of the segment's element file, which stays on local disk (about 1 GB for segment 0).
- `hocheck_SS.out`: the independent check (checksum, header, canonical digest rebuilt, x-tails); `segcheck_SS.out`: every
  cell's max|r| per outer step against the criterion; `seg_SS.log`, `seg_SS_cells.log`: the run's log.
EOR
fi
git -C $WT add $CKDIR
git -C $WT commit -q -m "Hand-off of segment $S of (1, D_A) by the rule: $(awk '/^header/ {print $NF}' $CK/hocheck.out | cut -c1-16)

handoff_$SS.bin (canonical digest in the header), its checks, the configuration (parameter digest
${WANT_DIGEST:0:16}) and the run log. Never merged (notes/DECISIONS.md, 2026-11-28).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ" || { log "nothing to commit?"; }
for t in 2 4 8 16 0; do
  git -C $WT push -q "$ORIGIN" HEAD:$CKBR && { log "segment $S hand-off pushed to $CKBR ($(git -C $WT rev-parse --short HEAD))"; break; }
  [ $t -eq 0 ] && { log "push failed four times: the commit is in $WT; push it by hand"; exit 1; }
  sleep $t
done

# 3. optional: the element file in 95 MB parts (local disk is otherwise its only copy; GitHub refuses files over 100 MB)
if [ "${PUSH_ELEM:-0}" = 1 ]; then
  mkdir -p $WT/$CKDIR/elem_$SS; (cd $WT/$CKDIR/elem_$SS && split -b 95M -d -a 2 $OUT/elem_$SS.bin elem_$SS.bin.part && sha256sum elem_$SS.bin.part* > parts.sha256)
  git -C $WT add $CKDIR/elem_$SS && git -C $WT commit -q -m "Element file of segment $S of (1, D_A), in 95 MB parts (cat elem_$SS.bin.part* > elem_$SS.bin)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ"
  for t in 2 4 8 16 0; do git -C $WT push -q "$ORIGIN" HEAD:$CKBR && { log "element file of segment $S pushed"; break; }; [ $t -eq 0 ] && { log "element push failed"; exit 1; }; sleep $t; done
fi

# 4. optional (CLEAN_CELLS=1): free the disk the segment's cell files take (a cache only: the next segment reads the
#    hand-off, the assembly reads the element files).  Cells (0,0) and (0,1) of segment 0 are kept: `rule assemble` takes
#    the spot values of sec:appc-spot (max|r| per outer step, G^m) from them.
if [ "${CLEAN_CELLS:-0}" = 1 ]; then
  find $OUT/seg_$SS -name 'cell_*.bin' ! -name 'cell_0000_0000.bin' ! -name 'cell_0000_0001.bin' -delete
  log "segment $S: cell files removed (kept cells (0,0), (0,1) of segment 0 for the spot values); $(df -h --output=avail $OUT | tail -1) free"
fi

# 5. (author's instruction of 2026-12-11: move, do not delete) once the element file is on the checkpoint branch, drop
#    its local copies: the clone's working-tree parts (marked skip-worktree, so later commits keep them in the branch)
#    and $OUT/elem_SS.bin.  Nothing is removed unless every condition holds: the branch on GitHub is at the clone's
#    HEAD, the parts check against parts.sha256, and the concatenated parts give the recorded checksum.  `rule
#    assemble` reads the element files: restore them first (cat the parts; see $OUT/MOVED.md).  Never fatal.
if [ "${PUSH_ELEM:-0}" = 1 ] && [ "${MOVE_ELEM:-1}" = 1 ]; then
  ED=$WT/$CKDIR/elem_$SS
  rh=$(git ls-remote "$ORIGIN" refs/heads/$CKBR 2>/dev/null | cut -f1); lh=$(git -C $WT rev-parse HEAD 2>/dev/null)
  ps=$(cat $ED/elem_$SS.bin.part* 2>/dev/null | sha256sum | cut -c1-64); rs=$(cut -c1-64 $OUT/elem_$SS.bin.sha256 2>/dev/null)
  if [ -n "$rh" ] && [ "$rh" = "$lh" ] && [ -n "$rs" ] && [ "$ps" = "$rs" ] && (cd $ED && sha256sum -c --quiet parts.sha256); then
    if (cd $WT && git update-index --skip-worktree $CKDIR/elem_$SS/elem_$SS.bin.part*) && rm -f $ED/elem_$SS.bin.part* \
       && rm -f $OUT/elem_$SS.bin; then
      printf -- '- elem_%s.bin  %s  moved %s (branch %s at %s)\n' $SS $rs "$(date -u +%FT%TZ)" $CKBR ${lh:0:7} >> $OUT/MOVED.md
      log "segment $S: element file moved to $CKBR (local copies removed; $(df -h --output=avail $OUT | tail -1) free)"
    else
      log "segment $S: element move incomplete (see $ED and $OUT)"
    fi
  else
    log "segment $S: element file NOT moved (remote ${rh:0:7}, local ${lh:0:7}, parts ${ps:0:12}, recorded ${rs:0:12}); local copies kept"
  fi
fi
exit 0
