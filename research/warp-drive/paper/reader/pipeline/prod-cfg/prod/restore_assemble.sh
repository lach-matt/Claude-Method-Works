#!/bin/bash
# Restore the element files of (1, D_A) from the checkpoint clone's objects (no checkout, no network), check each
# against its recorded sha256, then run `rule assemble` to write case.txt and digests.txt into out/.
# usage: restore_assemble.sh [restore|assemble|all]
set -euo pipefail
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/prodprep
OUT=$P/run_s1A/out
CK=$P/run_s1A/ckpt_clone
LOG=$P/run_s1A/assemble.log
what=${1:-all}
log() { echo "$(date -u +%FT%TZ) $*" | tee -a "$LOG"; }

restore() {
  for s in 00 01 02 03 04 05; do
    f=$OUT/elem_$s.bin
    if [ -f "$f" ] && (cd "$OUT" && sha256sum -c --status elem_$s.bin.sha256); then
      log "elem_$s.bin present and checks"; continue
    fi
    parts=$(git -C "$CK" ls-tree --name-only HEAD "handoffs/s1A/elem_$s/" | grep '\.part[0-9]*$' | sort)
    [ -n "$parts" ] || { log "elem_$s: no parts at the clone's HEAD"; exit 1; }
    avail=$(df -m --output=avail / | tail -1)
    [ "$avail" -gt 3000 ] || { log "elem_$s: only $avail MB free; stopping"; exit 1; }
    : > "$f.tmp"
    for p in $parts; do git -C "$CK" cat-file blob "HEAD:$p" >> "$f.tmp"; done
    mv "$f.tmp" "$f"
    (cd "$OUT" && sha256sum -c elem_$s.bin.sha256) | tee -a "$LOG"
    log "elem_$s.bin restored ($(stat -c %s "$f") bytes; $(df -m --output=avail / | tail -1) MB free)"
  done
}

assemble() {
  for s in 00 01 02 03 04 05; do
    (cd "$OUT" && sha256sum -c --status elem_$s.bin.sha256) || { log "elem_$s.bin missing or bad"; exit 1; }
  done
  log "rule assemble started"
  t0=$(date +%s)
  ( echo 0 > /proc/self/autogroup 2>/dev/null || true
    nice -n 5 "$P/build/rule" assemble "$P/run_s1A/s1A.cfg" out="$OUT" ) >> "$LOG" 2>&1
  log "rule assemble done in $(( $(date +%s) - t0 )) s; case.txt $(stat -c %s "$OUT/case.txt") bytes"
  "$P/build/rule" verify "$OUT/case.txt" "$OUT/digests.txt" >> "$LOG" 2>&1 && log "rule verify passes"
  sha256sum "$OUT/case.txt" "$OUT/digests.txt" | tee -a "$LOG"
}

case "$what" in
  restore) restore ;;
  assemble) assemble ;;
  all) restore; assemble ;;
  *) echo "usage: $0 [restore|assemble|all]"; exit 2 ;;
esac
