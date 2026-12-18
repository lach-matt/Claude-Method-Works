#!/bin/sh
# SCOPE-H: concatenate the drafts into the report, then list any placeholder left.
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh || exit 1
O=../reader/reports/SCOPE-H.md
for f in draft_head2.md draft_sum.md draft_s1.md draft_s12.md draft_s2.md draft_s22.md draft_s23.md draft_s2t.md draft_s2c.md draft_s25.md draft_s34.md draft_s5.md draft_s6.md; do
  cat "$f"; echo
done | cat -s > "$O"
wc -l "$O"; grep -n -o -E "\b[A-Z]{3,}_[A-Z_]{2,}\b" "$O" | grep -v -E "SH_|SD_|G0V_|P21|P23|HMAX|R22|DZ1|FA\b" | head
