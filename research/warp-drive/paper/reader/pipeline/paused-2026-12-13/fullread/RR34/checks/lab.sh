#!/bin/bash
# usage: lab.sh label [before] [after]  -- print where {#label} is defined, with context
cd /home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters
for L in "$1"; do
  grep -n "{#$L}" *.md | while IFS=: read f n rest; do
    b=${2:-2}; a=${3:-25}
    s=$((n-b)); [ $s -lt 1 ] && s=1
    echo "=== $f:$n"
    sed -n "${s},$((n+a))p" "$f"
  done
done
