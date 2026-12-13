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
#                               (dry-run by R-WP-D against local repositories; never run against GitHub by either)
# env for the workers: WPD_NICE (10), WPD_AUTOGROUP (10), WPD_MINFREE_MB (4000), WPD_CHUNK_TIMEOUT (14400), WPD_MEMLIM_MB (2400)
# env for move (a dry run against a local bare repository): WPD_ORIGIN, WPD_REPO, WPD_CKBR; WPD_MOVE_MINDISK_MB (2000)
set -u
W=$(cd "$(dirname "$0")/.." && pwd)
CMD=${1:-help}; shift || true
# a pid file names a live worker of THIS run only if that process is worker.sh with this run's directory: after a
# container restart a pid can belong to any other process, which must never be signalled
alive() { [ -f "$1" ] || return 1; local p; p=$(cut -d' ' -f1 "$1"); kill -0 $p 2>/dev/null || return 1
  tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q "worker.sh $RUN "; }
# a job in its own session (so the autogroup setting does not touch the caller's session), with the job rules
runjob() { setsid -w bash -c 'echo ${WPD_AUTOGROUP:-10} > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj 2>/dev/null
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
    # As seg_finish.sh steps 2, 3 and 5: commit the parts on the never-merged branch through a clone (the session's working
    # tree is never touched), push with retries, then remove the local parts only when GitHub's head of the branch contains
    # a commit whose tree holds exactly these parts (blob ids against the local files) and the parts check against
    # parts.sha256 and their concatenation gives the recorded checksum (author's instruction of 2026-12-11: move, do not
    # delete).  The store itself (small) is kept.
    # R-WP-D fixes: (1) a blobless partial clone (--filter=blob:none) with a sparse checkout, so only jets/<run>'s blobs are
    # fetched: --reference-if-able borrows only objects the session's repository already has, and production's element
    # files pushed since then are not among them; (2) fetches through the clone's remote 'origin', so the clone's filter
    # applies (a fetch by URL does not apply it); (3) a failed commit stops the move; (4) refuses while production's
    # seg_finish.sh runs, whose push loop does not rebase; (5) a disk floor before cloning; (6) a part that `git add`
    # skipped (ignored on the branch) stops the move before the commit.
    RUN=$(cd "$1" && pwd); TAG=wpd_$(basename $RUN)
    REPO=${WPD_REPO:-/home/user/Claude-Method-Works}; CKBR=${WPD_CKBR:-ccr-af9edcf6-checkpoint}; CKDIR=jets/$(basename $RUN)
    [ -s $RUN/pack/parts.sha256 ] || { echo "no pack: run finish first"; exit 1; }
    [ -n "$(ls $RUN/pack/$TAG.tar.part* 2>/dev/null)" ] || { echo "no parts in $RUN/pack: already moved? (see $RUN/MOVED.md)"; exit 1; }
    if pgrep -f 'seg_finish\.sh' > /dev/null; then echo "production's seg_finish.sh is running: move refused (run it between segments)"; exit 1; fi
    AVK=$(df -k --output=avail $RUN | tail -1); MIND=${WPD_MOVE_MINDISK_MB:-2000}
    [ "$AVK" -gt $((MIND * 1024)) ] || { echo "only $((AVK / 1024)) MB of disk free (floor $MIND MB): move refused"; exit 1; }
    WT=$RUN/ckpt_clone; ORIGIN=${WPD_ORIGIN:-$(git -C $REPO remote get-url origin)}
    if [ ! -d $WT/.git ]; then
      git clone -q --no-checkout --single-branch --branch $CKBR --filter=blob:none --reference-if-able $REPO "$ORIGIN" $WT || { echo "clone failed"; exit 1; }
      git -C $WT sparse-checkout set --cone $CKDIR || { echo "sparse checkout failed"; exit 1; }
    fi
    [ "$(git -C $WT config remote.origin.promisor)" = true ] || { echo "$WT is not a partial clone: remove it and run move again"; exit 1; }
    git -C $WT fetch -q origin $CKBR && git -C $WT checkout -q -B $CKBR FETCH_HEAD || { echo "fetch of $CKBR failed"; exit 1; }
    mkdir -p $WT/$CKDIR
    cp $RUN/pack/$TAG.tar.part* $RUN/pack/parts.sha256 $RUN/pack/$TAG.tar.sha256 $RUN/verify.out $RUN/config.json $WT/$CKDIR/ || { echo "copy into the clone failed"; exit 1; }
    cat > $WT/$CKDIR/README.md <<EOR
# WP-D jets pass: $(basename $RUN)

Per-cell outward enclosures of the letters of chapter 87's k3 (Lambda_1..3, Lambda^R_0..3, H'_0..2), one record per chunk
(wpd.py, record version 1), packed as $TAG.tar in 95 MB parts: \`cat $TAG.tar.part* > $TAG.tar\`, check against
$TAG.tar.sha256, then \`tar xf $TAG.tar\` and \`python3 wpd.py verify .\`.  config.json names the background
(provisional table or production case digest), the engine md5s, K, N and the refinement rule; verify.out is the check
at packing.  Never merged (notes/DECISIONS.md, 2026-11-28).
EOR
    git -C $WT add $CKDIR || { echo "git add failed"; exit 1; }
    for f in $RUN/pack/$TAG.tar.part* $RUN/pack/parts.sha256 $RUN/pack/$TAG.tar.sha256; do   # R-WP-D: an ignored part is skipped by add
      git -C $WT ls-files --error-unmatch -- $CKDIR/$(basename $f) > /dev/null 2>&1 \
        || { git -C $WT reset -q -- $CKDIR; echo "$CKDIR/$(basename $f) is not in the index (ignored on the branch?): nothing committed, local parts kept"; exit 1; }
    done
    if ! git -C $WT diff --cached --quiet; then
      git -C $WT commit -q -m "WP-D jets pass $(basename $RUN): per-cell letter enclosures in 95 MB parts

Background $(python3 -c "import json;print(json.load(open('$RUN/config.json'))['background'])"); checked by wpd.py verify
before packing. Never merged (notes/DECISIONS.md, 2026-11-28).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ" || { echo "commit failed: nothing pushed, local parts kept"; exit 1; }
    fi
    # production pushes to the same branch: before each try the commit (which touches only jets/<run>) is put on top of
    # GitHub's current head, so a push refused as non-fast-forward is retried on the new head
    # seg_finish.sh pulls, then splits, commits and pushes without fetching again: a push of ours inside that window makes
    # all five of its pushes fail and auto_chain.sh stops production.  So the check is repeated just before each push
    # (seg_finish.sh spends its first tens of seconds on its checks, before its pull).
    for t in 2 4 8 16 0; do
      if pgrep -f 'seg_finish\.sh' > /dev/null; then echo "production's seg_finish.sh started: not pushed, local parts kept; run move again later"; exit 1; fi
      git -C $WT fetch -q origin $CKBR && git -C $WT rebase -q FETCH_HEAD \
        && git -C $WT push -q origin HEAD:$CKBR && { echo "pushed to $CKBR ($(git -C $WT rev-parse --short HEAD))"; break; }
      git -C $WT rebase --abort 2>/dev/null
      [ $t -eq 0 ] && { echo "push failed five times: local parts kept; see $WT"; exit 1; }
      sleep $t
    done
    # the check: GitHub's head (fetched again) contains HEAD, and HEAD's tree holds every part with the local file's blob id
    ok=1; git -C $WT fetch -q origin $CKBR || ok=0
    rh=$(git -C $WT rev-parse FETCH_HEAD 2>/dev/null); lh=$(git -C $WT rev-parse HEAD 2>/dev/null)
    [ $ok -eq 1 ] && git -C $WT merge-base --is-ancestor $lh $rh || ok=0
    np=0
    for f in $RUN/pack/$TAG.tar.part* $RUN/pack/parts.sha256 $RUN/pack/$TAG.tar.sha256; do
      [ -f "$f" ] || { ok=0; break; }
      [ "$(git -C $WT rev-parse $rh:$CKDIR/$(basename $f) 2>/dev/null)" = "$(git -C $WT hash-object "$f")" ] || { ok=0; break; }
      np=$((np + 1))
    done
    ps=$(cat $RUN/pack/$TAG.tar.part* 2>/dev/null | sha256sum | cut -c1-64); rs=$(cut -c1-64 $RUN/pack/$TAG.tar.sha256 2>/dev/null)
    if [ $ok -eq 1 ] && [ -n "$rs" ] && [ "$ps" = "$rs" ] && (cd $RUN/pack && sha256sum -c --quiet parts.sha256); then
      (cd $WT && git update-index --skip-worktree $CKDIR/$TAG.tar.part*) && rm -f $WT/$CKDIR/$TAG.tar.part* $RUN/pack/$TAG.tar.part* \
        && printf -- '- %s.tar  %s  moved %s (branch %s at %s holds %s, %d files checked by blob id)\n' $TAG $rs "$(date -u +%FT%TZ)" $CKBR ${rh:0:7} ${lh:0:7} $np >> $RUN/MOVED.md \
        && echo "moved: local parts removed after the check"
    else
      echo "NOT moved (remote ${rh:0:7}, local ${lh:0:7}, parts ${ps:0:12}, recorded ${rs:0:12}); local copies kept"
    fi ;;
  *) sed -n 2,17p "$0" ;;
esac
