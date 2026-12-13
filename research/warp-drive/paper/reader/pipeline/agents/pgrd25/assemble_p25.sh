#!/bin/sh
# builds P-GRD25.md from the parts
cd "$(dirname "$0")"
{ cat sec_wrapped.txt; echo; cat notes_place.txt; echo; cat notes_cmp_head.txt; echo; cat notes_cmp_12.txt; cat notes_cmp_3.txt; cat notes_cmp_4.txt; echo; cat notes_cross.txt; } > P-GRD25.md
wc -l P-GRD25.md; grep -n '^### ' P-GRD25.md
