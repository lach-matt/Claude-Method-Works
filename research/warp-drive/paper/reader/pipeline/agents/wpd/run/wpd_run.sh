#!/bin/bash
# WP-D launcher.  usage: wpd_run.sh {init-prov SEED|init-prod CASE CASEDIR CFG LAYOUT|start|status|stop|resume|finish|move} RUN [NW]
#   init-prov SEED RUN          a run of the letters on the provisional background of SEED (level 0: 16^3 cells, K = 3;
#                               chunks and batches of 32: about 1.3 GB per worker, measured 33 MB per cell + 0.2 GB)
#   init-prod CASE CASEDIR CFG LAYOUT RUN   a run on production's g-hat of CASE (e.g. 1A) from `rule assemble`'s out= dir
#   start RUN [NW]              start NW (default 2) workers, each in its own session; refuses if workers are alive
#   status RUN                  workers, chunks done per level, CPU-s, last lines, free memory and disk
#   stop RUN                    stop the workers this launcher started (pid files in RUN/workers); a chunk in progress is
#                               abandoned and nothing of it is written
#   resume RUN [NW]             = start (claims of dead workers are released first)
#   finish RUN                  verify every chunk and level, write RUN/pack/<tag>.tar in 95 MB parts with sha256s
#   move RUN                    push the parts to ccr-af9edcf6-checkpoint and drop the local pack after the GitHub check
#                               (WRITTEN, NOT RUN by WP-D: the coordinator runs it)
# env for the workers: WPD_NICE (10), WPD_MINFREE_MB (4000), WPD_CHUNK_TIMEOUT (14400), WPD_MEMLIM_MB (2400)
# env for move (a dry run against a local bare repository): WPD_ORIGIN, WPD_REPO, WPD_CKBR
set -u
W=$(cd "$(dirname "$0")/.." && pwd)
CMD=${1:-help}; shift || true
# a pid file names a live worker of THIS run only if that process is worker.sh with this run's directory: after a
# container restart a pid can belong to any other process, which must never be signalled
alive() { [ -f "$1" ] || return 1; local p; p=$(cut -d' ' -f1 "$1"); kill -0 $p 2>/dev/null || return 1
  tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q "worker.sh $RUN "; }
# a job in its own session (so the autogroup setting does not touch the caller's session), with the job rules
runjob() { setsid -w bash -c 'echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj 2>/dev/null
  export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; exec nice -n ${WPD_NICE:-10} "$@"' _ "$@"; }

case "$CMD" in
  init-prov)
    SEED=$1; RUN=$2
    runjob python3 $W/wpd.py init $RUN --mode prov --seed $SEED ${WPD_INIT_ARGS:---chunk 32 --batch 32} ;;
  init-prod)
    CASE=$1; CD=$2; CFG=$3; LAY=$4; RUN=$5
    runjob python3 $W/wpd.py init $RUN --mode prod --case $CASE --case-dir $CD --cfg $CFG --layout $LAY ${WPD_INIT_ARGS:---chunk 32 --batch 32} ;;
  start|resume)
    RUN=$(cd "$1" && pwd); NW=${2:-2}
    [ -f $RUN/config.json ] || { echo "no $RUN/config.json: init first"; exit 1; }
    mkdir -p $RUN/workers $RUN/claims
    for f in $RUN/workers/w*.pid; do [ -e "$f" ] || continue; if alive $f; then echo "worker $(basename $f .pid) is alive (pid $(cut -d' ' -f1 $f)): stop first"; exit 1; fi; done
    rm -f $RUN/STOP
    # release claims: no worker of this run is alive, so every claim is a chunk abandoned mid-way (nothing of it was written)
    n=$(find $RUN/claims -mindepth 1 -maxdepth 2 -type d \( -name 'c?????' -o -name 'refine_L??' -o -name 'el_*_*' \) | wc -l)
    find $RUN/claims -mindepth 1 -maxdepth 2 -type d \( -name 'c?????' -o -name 'refine_L??' -o -name 'el_*_*' \) -exec rm -rf {} + 2>/dev/null
    echo "$(date -u +%FT%TZ) start: $NW workers; $n stale claims released" | tee -a $RUN/launcher.log
    for i in $(seq 0 $((NW - 1))); do
      setsid nohup bash $W/run/worker.sh $RUN $i > /dev/null 2>&1 < /dev/null &
      echo "$! $(date -u +%FT%TZ)" > $RUN/workers/w$i.pid
      echo "  worker $i: pid $! (session leader; its chunks run in its process group)"
    done ;;
  status)
    RUN=$(cd "$1" && pwd)
    for f in $RUN/workers/w*.pid; do [ -e "$f" ] || continue; p=$(cut -d' ' -f1 $f)
      if alive $f; then echo "$(basename $f .pid): alive (pid $p)"; else echo "$(basename $f .pid): not running"; fi; done
    [ -f $RUN/DONE.json ] && echo "DONE: $(tr -d '\n' < $RUN/DONE.json | cut -c1-300)"
    for L in $RUN/levels/L??.npz; do [ -e "$L" ] || continue; lv=$(basename $L .npz)
      nch=$(python3 -c "import numpy as np;print(int(np.load('$L')['nchunk']))")
      nd=$(ls $RUN/store/$lv/c?????.npz.sha256 2>/dev/null | wc -l)
      echo "$lv: $nd of $nch chunks written"; done
    [ -f $RUN/chunks.log ] && awk '{n+=$4; c+=$6} END {if (n) printf "chunks.log: %d chunks, %d cells, %.0f CPU-s (%.2f CPU-s per cell)\n", NR, n, c, c/n}' $RUN/chunks.log
    [ -f $RUN/chunks.log ] && tail -3 $RUN/chunks.log
    [ -n "$(ls $RUN/store/L??/c?????.npz.sha256 2>/dev/null | head -1)" ] && nice -n 19 python3 $W/wpd.py progress $RUN
    [ -f $RUN/refine.log ] && tail -2 $RUN/refine.log | cut -c1-300
    for f in $RUN/workers/w*.log; do [ -e "$f" ] && tail -1 $f; done
    free -m | awk '/^Mem:/ {print "memory available: " $7 " MB"}'; df -h --output=avail $RUN | tail -1 | sed 's/^/disk available: /'
    du -sh $RUN | sed 's/^/run directory: /' ;;
  stop)
    RUN=$(cd "$1" && pwd); touch $RUN/STOP
    for f in $RUN/workers/w*.pid; do [ -e "$f" ] || continue; p=$(cut -d' ' -f1 $f)
      if alive $f; then pkill -TERM -P $p 2>/dev/null; kill -TERM -- -$p 2>/dev/null && echo "stopped worker $(basename $f .pid) (process group $p and its chunk)"; fi; done
    echo "$(date -u +%FT%TZ) stop" >> $RUN/launcher.log ;;
  finish)
    RUN=$(cd "$1" && pwd); TAG=wpd_$(basename $RUN)
    runjob python3 $W/wpd.py verify $RUN > $RUN/verify.out 2>&1; rc=$?
    cat $RUN/verify.out
    [ $rc -ne 0 ] && { echo "verify failed: not packed"; exit 1; }
    [ -f $RUN/DONE.json ] || echo "note: the run has not finished (no DONE.json); packing what is written"
    mkdir -p $RUN/pack; rm -f $RUN/pack/$TAG.tar.part*
    tar -C $RUN --exclude='*.tmp.*' -cf $RUN/pack/$TAG.tar config.json levels store chunks.log $(cd $RUN && ls refine.log DONE.json verify.out launcher.log 2>/dev/null)
    (cd $RUN/pack && sha256sum $TAG.tar > $TAG.tar.sha256 && split -b 95M -d -a 2 $TAG.tar $TAG.tar.part && sha256sum $TAG.tar.part* > parts.sha256 && rm -f $TAG.tar)
    echo "packed: $(ls $RUN/pack)"; cat $RUN/pack/parts.sha256 ;;
  move)
    # Written by WP-D, not run by it.  As seg_finish.sh steps 2, 3 and 5: commit the parts on the never-merged branch
    # through a clone (the session's working tree is never touched), push with retries, then remove the local parts only
    # when the branch on GitHub is at the clone's HEAD, the parts check against parts.sha256 and their concatenation gives
    # the recorded checksum (author's instruction of 2026-12-11: move, do not delete).  The store itself (small) is kept.
    RUN=$(cd "$1" && pwd); TAG=wpd_$(basename $RUN)
    REPO=${WPD_REPO:-/home/user/Claude-Method-Works}; CKBR=${WPD_CKBR:-ccr-af9edcf6-checkpoint}; CKDIR=jets/$(basename $RUN)
    [ -s $RUN/pack/parts.sha256 ] || { echo "no pack: run finish first"; exit 1; }
    WT=$RUN/ckpt_clone; ORIGIN=${WPD_ORIGIN:-$(git -C $REPO remote get-url origin)}
    # The branch on GitHub holds production's element files (1.23 GB in its tree on 2026-12-11, growing), so the clone
    # (a) borrows objects from the session's repository (--reference-if-able: nothing of that is copied or fetched
    # again) and (b) checks out only jets/<run> (sparse, no full checkout): a plain clone would write the whole tree
    # into a disk that has about 6 GB free.  It is based on GitHub's head of the branch, not the local branch's.
    if [ ! -d $WT/.git ]; then
      git clone -q --no-checkout --single-branch --branch $CKBR --reference-if-able $REPO "$ORIGIN" $WT || { echo "clone failed"; exit 1; }
      git -C $WT sparse-checkout set --cone $CKDIR || { echo "sparse checkout failed"; exit 1; }
    fi
    git -C $WT fetch -q "$ORIGIN" $CKBR && git -C $WT checkout -q -B $CKBR FETCH_HEAD || { echo "fetch of $CKBR failed"; exit 1; }
    mkdir -p $WT/$CKDIR
    cp $RUN/pack/$TAG.tar.part* $RUN/pack/parts.sha256 $RUN/pack/$TAG.tar.sha256 $RUN/verify.out $RUN/config.json $WT/$CKDIR/
    cat > $WT/$CKDIR/README.md <<EOR
# WP-D jets pass: $(basename $RUN)

Per-cell outward enclosures of the letters of chapter 87's k3 (Lambda_1..3, Lambda^R_0..3, H'_0..2), one record per chunk
(wpd.py, record version 1), packed as $TAG.tar in 95 MB parts: \`cat $TAG.tar.part* > $TAG.tar\`, check against
$TAG.tar.sha256, then \`tar xf $TAG.tar\` and \`python3 wpd.py verify .\`.  config.json names the background
(provisional table or production case digest), the engine md5s, K, N and the refinement rule; verify.out is the check
at packing.  Never merged (notes/DECISIONS.md, 2026-11-28).
EOR
    git -C $WT add $CKDIR
    git -C $WT commit -q -m "WP-D jets pass $(basename $RUN): per-cell letter enclosures in 95 MB parts

Background $(python3 -c "import json;print(json.load(open('$RUN/config.json'))['background'])"); checked by wpd.py verify
before packing. Never merged (notes/DECISIONS.md, 2026-11-28).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ" || echo "nothing to commit?"
    # production pushes to the same branch: before each try the commit (which touches only jets/<run>) is put on top of
    # GitHub's current head, so a push refused as non-fast-forward is retried on the new head
    for t in 2 4 8 16 0; do
      git -C $WT fetch -q "$ORIGIN" $CKBR && git -C $WT rebase -q FETCH_HEAD \
        && git -C $WT push -q "$ORIGIN" HEAD:$CKBR && { echo "pushed to $CKBR ($(git -C $WT rev-parse --short HEAD))"; break; }
      git -C $WT rebase --abort 2>/dev/null
      [ $t -eq 0 ] && { echo "push failed five times: the commit is in $WT; push it by hand"; exit 1; }
      sleep $t
    done
    ED=$WT/$CKDIR
    rh=$(git ls-remote "$ORIGIN" refs/heads/$CKBR 2>/dev/null | cut -f1); lh=$(git -C $WT rev-parse HEAD 2>/dev/null)
    ps=$(cat $ED/$TAG.tar.part* 2>/dev/null | sha256sum | cut -c1-64); rs=$(cut -c1-64 $RUN/pack/$TAG.tar.sha256 2>/dev/null)
    if [ -n "$rh" ] && [ "$rh" = "$lh" ] && [ -n "$rs" ] && [ "$ps" = "$rs" ] && (cd $ED && sha256sum -c --quiet parts.sha256); then
      (cd $WT && git update-index --skip-worktree $CKDIR/$TAG.tar.part*) && rm -f $ED/$TAG.tar.part* $RUN/pack/$TAG.tar.part* \
        && printf -- '- %s.tar  %s  moved %s (branch %s at %s)\n' $TAG $rs "$(date -u +%FT%TZ)" $CKBR ${lh:0:7} >> $RUN/MOVED.md \
        && echo "moved: local parts removed after the check"
    else
      echo "NOT moved (remote ${rh:0:7}, local ${lh:0:7}, parts ${ps:0:12}, recorded ${rs:0:12}); local copies kept"
    fi ;;
  *) sed -n 2,17p "$0" ;;
esac
