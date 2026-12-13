cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== letters fix, 784's level-5 descendant $(date -u +%T)"; python3 tests/letters_test.py fix 784:5:2 2>&1 | grep -v Warning
echo "== d6 $(date -u +%T)"; python3 diag/d6_side.py 2 1 992 2>&1 | grep -v Warn | tail -22
echo "== end $(date -u +%T)"
