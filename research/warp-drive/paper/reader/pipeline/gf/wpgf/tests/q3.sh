# c00032's own failed cells (1000-1007, t3 s8 side A of (1,2)): children under the original (level 1, both sigma halves; level 5
# at the sigma edge), and the row of 8 as one batch, the level-1 and level-5 children under the fix
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== c00032 original $(date -u +%T)"; python3 tests/letters_test.py orig 1000:1:0 1000:1:2 1000:5:2 2>&1 | grep -v Warning
echo "== c00032 fix $(date -u +%T)"; python3 tests/letters_test.py fix b1000-1007 1000:1:2 1000:5:2 2>&1 | grep -v Warning
echo "== end $(date -u +%T)"
