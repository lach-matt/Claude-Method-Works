#!/bin/bash
# R-WP-GF: rollback of supersede.py --move (plan step 4), from its own ledger. usage: rollback.sh RUN   (workers stopped)
# For each ledger row it refuses if the chunk is claimed or if the store holds a complete record of it (a worker has
# rewritten it: nothing to undo); checks the superseded copy and its checksum against the row's sha256; copies the chunk
# back (overwriting a bare .npz an interrupted move may have left) and then its checksum. Then it sets the ledger and
# the superseded copies aside together, so a later supersede.py --move starts clean. Nothing is deleted.
set -euo pipefail
RUN=$1; SG=$RUN/superseded_gf; LED=$SG/superseded.tsv; L=L00
[ -f "$LED" ] || { echo "no ledger $LED"; exit 1; }
tail -n +2 "$LED" | while IFS=$'\t' read -r lev ch sha rest; do
  [ "$lev" = 0 ] || { echo "level $lev: this script handles L00 only"; exit 1; }
  f=$(printf 'c%05d.npz' "$ch"); src=$SG/$L/$f; dst=$RUN/store/$L/$f
  [ ! -d "$RUN/claims/$L/${f%.npz}" ] || { echo "$f is claimed: not rolled back"; exit 1; }
  [ ! -e "$dst.sha256" ] || { echo "store already holds a complete $f: not rolled back"; exit 1; }
  [ "$(sha256sum < "$src" | cut -d' ' -f1)" = "$sha" ] || { echo "$f: sha256 differs from the ledger"; exit 1; }
  [ "$(cut -d' ' -f1 "$src.sha256")" = "$sha" ] || { echo "$f.sha256 differs from the ledger"; exit 1; }
  cp -p "$src" "$dst.rb.tmp" && mv -f "$dst.rb.tmp" "$dst"
  cp -p "$src.sha256" "$dst.sha256.rb.tmp" && mv -f "$dst.sha256.rb.tmp" "$dst.sha256"
  echo "restored $f"
done
st=$(date -u +%Y%m%dT%H%M%SZ)
mkdir "$SG/rolledback.$st" && mv "$LED" "$SG/$L" "$SG/rolledback.$st/"
echo "ledger and superseded copies set aside in $SG/rolledback.$st"
