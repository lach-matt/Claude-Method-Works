#!/bin/bash
# Coordinator's watcher (2026-12-06): segments 1-5 of (1, D_A) at (N_o, N_i) = (9, 50), in turn. When segment S ends,
# check and push it (hand-off, records, element file in 95 MB parts), free its cell files, and start segment S+1 beside
# s1C_r (threads 2, batch 2, autogroup nice 10). A segment that dies before "segment S done" is resumed once (the rule
# resumes from its cells and checkpoints); a failing check stops the chain, since the remedy is a decision.
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
RUN=$P/run_s1A; L=$RUN/auto_chain.log
log() { echo "$(date -u +%FT%TZ) $*" >> $L; }
running() { local p=$(cat $RUN/seg_$1.pid 2>/dev/null); [ -n "$p" ] && kill -0 $p 2>/dev/null && tr '\0' ' ' < /proc/$p/cmdline | grep -q 'rule run'; }
cd $P/prod
for S in 1 2 3 4 5; do
  SS=$(printf %02d $S); tries=0
  while true; do
    log "watching segment $S (PID $(cat $RUN/seg_$SS.pid 2>/dev/null))"
    while running $SS; do sleep 60; done; sleep 10
    grep -qs "segment $S done" $RUN/seg_$SS.log && break
    tries=$((tries + 1)); log "segment $S ended without 'segment $S done'; tail: $(tail -2 $RUN/seg_$SS.log | tr '\n' ' ')"
    [ $tries -gt 1 ] && { log "segment $S failed twice: chain stopped"; exit 1; }
    FORCE=1 THREADS=2 BATCH=2 ./seg_launch.sh $S >> $L 2>&1; log "resume of segment $S: rc=$?"
  done
  log "segment $S done: $(grep 'segment .* done' $RUN/seg_$SS.log | tail -1)"
  if PUSH_ELEM=1 CLEAN_CELLS=1 ./seg_finish.sh $S >> $L 2>&1; then log "seg_finish $S ok"
  else log "seg_finish $S FAILED (see $RUN/check_$SS): chain stopped, a decision is needed"; exit 1; fi
  [ $S -eq 5 ] && { log "production of (1, D_A) complete: segments 0-5 pushed"; exit 0; }
  FORCE=1 THREADS=2 BATCH=2 ./seg_launch.sh $((S + 1)) >> $L 2>&1; rc=$?; log "seg_launch $((S + 1)) rc=$rc"
  sleep 20; running $(printf %02d $((S + 1))) || { log "segment $((S + 1)) is not running after its launch: chain stopped"; exit 1; }
done
