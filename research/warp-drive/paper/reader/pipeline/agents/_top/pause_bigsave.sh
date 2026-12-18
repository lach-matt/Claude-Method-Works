#!/bin/bash
# Pause of 2026-12-06: save the reference rerun's checkpoint and segment 1's finished cells to the checkpoint branch,
# as git objects only (no working-tree copy; skip-worktree set), outside handoffs/s1A so the watcher's commits never
# touch them. Three commits, pushed one at a time (each under 1 GB).
set -u
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
WT=$S/prodprep/run_s1A/ckpt_clone; D=scratch/pause-1206; LOG=$S/pause_bigsave.log
ORIGIN=$(git -C /home/user/Claude-Method-Works remote get-url origin)
log() { echo "$(date -u +%FT%TZ) $*" >> $LOG; }
push() { for t in 2 4 8 16 0; do timeout 2400 git -C $WT push -q "$ORIGIN" HEAD:ccr-af9edcf6-checkpoint && { log "pushed $(git -C $WT rev-parse --short HEAD)"; return 0; }; [ $t -eq 0 ] && { log "push FAILED"; return 1; }; sleep $t; done; }
addobj() { # sha path
  git -C $WT update-index --add --cacheinfo 100644,$1,$2 && git -C $WT update-index --skip-worktree $2; }
commit() { git -C $WT commit -q -m "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ"; }
cd $WT || exit 1
log "start; free $(df -m / | awk 'NR==2 {print $4}') MB"
# 1. the reference checkpoint, read through one open descriptor (the solver writes a .tmp and renames, so the inode we
#    read stays consistent), split into 95 MB parts straight into the object store
P=$D/bsolv/s1C_r/ckpt; LIST=$S/pause_ckpt_parts.txt; : > $LIST
exec 3< $S/bsolv/s1C_r/s1C.ckpt
cat <&3 | tee >(md5sum | awk '{print $1}' > $S/pause_ckpt.md5) | \
  split -b 95000000 -d -a 2 --filter='echo "$(git hash-object -w --stdin) $FILE" >> '"$LIST" - s1C.ckpt.part
exec 3<&-
sleep 2; log "ckpt md5 $(cat $S/pause_ckpt.md5), $(wc -l < $LIST) parts"
n=0; half=11
while read sha f; do addobj $sha $P/$f; n=$((n+1))
  if [ $n -eq $half ]; then commit "Pause checkpoint: reference rerun s1C_r checkpoint, parts 00-10 (cat s1C.ckpt.part* > s1C.ckpt)"; push || exit 1; fi
done < $LIST
mkdir -p $WT/$P; printf '%s  s1C.ckpt\n' "$(cat $S/pause_ckpt.md5)" > $S/pause_ckpt.md5sum
cp $S/pause_ckpt.md5sum $WT/$P/s1C.ckpt.md5 && git add $P/s1C.ckpt.md5
cp $S/bsolv/s1C_r/s1C.log $WT/$D/bsolv/s1C_r/s1C.log.at-save && git add $D/bsolv/s1C_r/s1C.log.at-save
commit "Pause checkpoint: reference rerun s1C_r checkpoint, remaining parts, with its md5"; push || exit 1
# 2. segment 1's finished cells (files untouched for 3 minutes; a cell in writing is left out)
C=$D/seg_01_cells; k=0; mkdir -p $WT/$C
CELLS=$(cd $S/prodprep/run_s1A/out/seg_01 && find . -maxdepth 1 -name 'cell_*.bin' -mmin +3 -printf '%f\n' | sort)
for f in $CELLS; do
  sha=$(git hash-object -w $S/prodprep/run_s1A/out/seg_01/$f) && addobj $sha $C/$f && k=$((k+1)); done
(cd $S/prodprep/run_s1A/out/seg_01 && md5sum $CELLS) > $WT/$C/MD5SUMS
git add $C/MD5SUMS
commit "Pause checkpoint: segment 1 of (1, D_A), $k finished cell files (the rule resumes from them)"; push || exit 1
log "done; free $(df -m / | awk 'NR==2 {print $4}') MB; git status: $(git status --short | wc -l) lines"
