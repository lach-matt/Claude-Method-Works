# WP-GF tests: c00034's t4 s4 row (two residue neighbours; all failed under the original) and c00033's t4 s1 row (two residue
# neighbours, did not fail) under the fix, each 8 cells in one letters call as a chunk's batch, against the stored values;
# then supersede.py on a scratch run
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== letters fix batches $(date -u +%T)"; python3 tests/letters_test.py fix b1040-1047 b1016-1023 2>&1 | grep -v Warning
echo "== supersede $(date -u +%T)"; bash tests/supersede_test.sh
echo "== end $(date -u +%T)"
