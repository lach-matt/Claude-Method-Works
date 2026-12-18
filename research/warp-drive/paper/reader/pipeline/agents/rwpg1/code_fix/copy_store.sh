#!/bin/bash
# R-WP-G1: copy a store's complete files for G, reading the source only.
#
#   copy_store.sh SRC DEST
#
# Copies config.json, levels/L*.npz and every store/**.npz whose sha256 equals its .sha256 sidecar (with the sidecar), as
# WP-G1's p1Acopy was made by hand.  DEST must not exist.  Nothing is written under SRC, no claim is taken, no file there
# is opened for writing.  Ends by printing the copy's digest (vendor/prov/rundigest.py), which is path-independent: a
# faithful copy of the store at digest D_k has digest D_k, and run_g1.sh's EXPECT_DIGEST binds it.
set -euo pipefail
C=$(cd "$(dirname "$0")" && pwd)
SRC=$(cd "$1" && pwd); DEST=$2
[ -e "$DEST" ] && { echo "DEST $DEST exists"; exit 2; }
mkdir -p "$DEST/levels" "$DEST/store"
cp -p "$SRC/config.json" "$DEST/"
n=0; skip=0
while IFS= read -r -d '' f; do
  rel=${f#"$SRC"/}
  if [ -f "$f.sha256" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$f.sha256")" ]; then
    mkdir -p "$DEST/$(dirname "$rel")"; cp -p "$f" "$f.sha256" "$DEST/$(dirname "$rel")/"; n=$((n+1))
  else
    skip=$((skip+1))
  fi
done < <(find "$SRC/levels" "$SRC/store" -name '*.npz' -print0)
echo "copied $n files with matching sidecars, skipped $skip incomplete"
python3 "$C/vendor/prov/rundigest.py" "$DEST"
