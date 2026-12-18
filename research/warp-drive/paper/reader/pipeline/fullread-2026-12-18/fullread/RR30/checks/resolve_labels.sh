#!/bin/sh
# Resolve every [[label]] cited in the unit to the chapter file(s) that define {#label}.
# Prints "label -> files"; a label with no defining file is reported as UNRESOLVED and the exit code is 1.
P=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters
U=44-s25-base-points.md
cd "$P" || exit 2
bad=0
for l in $(grep -o '\[\[[^]]*\]\]' "$U" | sort -u | sed 's/\[\[\(.*\)\]\]/\1/'); do
  n=$(grep -l -F "{#$l}" *.md | tr '\n' ' ')
  if [ -z "$n" ]; then echo "UNRESOLVED $l"; bad=1; else echo "$l -> $n"; fi
done
echo "distinct labels: $(grep -o '\[\[[^]]*\]\]' "$U" | sort -u | wc -l), occurrences: $(grep -o '\[\[[^]]*\]\]' "$U" | wc -l)"
exit $bad
