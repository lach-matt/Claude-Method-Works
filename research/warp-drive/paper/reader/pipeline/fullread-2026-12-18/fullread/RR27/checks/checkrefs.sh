#!/bin/sh
# Every [[label]] used in the unit must be defined exactly once ({#label}) across the chapters.
C=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters
U=$C/40-s21-parameters.md
bad=0; n=0
for r in $(grep -o '\[\[[^]]*\]\]' "$U" | tr -d '[]' | sort -u); do
  n=$((n+1))
  k=$(grep -o "{#$r}" "$C"/*.md | wc -l)
  [ "$k" -eq 1 ] || { echo "BAD $r defined $k times"; bad=$((bad+1)); }
done
echo "distinct references: $n, unresolved or multiply defined: $bad"
echo "labels defined in the unit: $(grep -o '{#[^}]*}' "$U" | wc -l)"
