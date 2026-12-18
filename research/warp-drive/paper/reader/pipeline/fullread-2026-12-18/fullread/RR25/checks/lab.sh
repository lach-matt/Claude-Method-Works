#!/bin/bash
# usage: lab.sh label [lines_after] [lines_before]
cd /home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters
A=${2:-15}; B=${3:-0}
grep -n "{#$1}" *.md | while IFS=: read f n rest; do echo "=== $f:$n"; s=$((n-B)); [ $s -lt 1 ] && s=1; sed -n "${s},$((n+A))p" "$f"; done
