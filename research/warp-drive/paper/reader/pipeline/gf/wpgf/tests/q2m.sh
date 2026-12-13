cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== mixed batch c00033 $(date -u +%T)"; python3 tests/mixed_test.py 33 2>&1 | grep -v Warn
echo "== end $(date -u +%T)"
