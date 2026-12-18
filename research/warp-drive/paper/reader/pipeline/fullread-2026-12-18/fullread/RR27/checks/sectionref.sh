#!/bin/sh
# Evidence for RR27-m1: where the cited results live, and which of the unit's own labels each section cites.
C=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters
U=$C/40-s21-parameters.md
T=$(mktemp)
grep -o '{#[^}]*}' "$U" | sed 's/{#\(.*\)}/\1/' > "$T"
echo "== the unit's sentence (lines 84-86)"; sed -n 84,86p "$U"
echo "== headings and labels of the cited results"
grep -n '{#sec:iii-i15-1}\|{#sec:s25-rows}\|{#lem:iii-i15-1-1}\|{#lem:s25-p6}\|{#eq:iii-i15-1-1}\|{#lem:iii-i15-1-2}\|{#sec:s25a-s19-at-b}\|{#sec:iii-i15-2}' "$C"/38a-s25a-base-points.md "$C"/44-s25-base-points.md
echo "== labels of the unit cited inside sec:iii-i15-1 (38a lines 45-164):"
sed -n 45,164p "$C"/38a-s25a-base-points.md | grep -o '\[\[[^]]*\]\]' | tr -d '[]' | sort -u | grep -xFf "$T" || echo "(none)"
echo "== labels of the unit cited inside sec:s25-rows (44 lines 71-137):"
sed -n 71,137p "$C"/44-s25-base-points.md | grep -o '\[\[[^]]*\]\]' | tr -d '[]' | sort -u | grep -xFf "$T"
echo "== printed section numbers in PAPER.md"
grep -n '^### 30\.1 \|^### 36\.1 ' /home/user/Claude-Method-Works/research/warp-drive/paper/reader/PAPER.md | head
rm -f "$T"
