cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== regress c00000 $(date -u +%T)"; python3 tests/integ.py regress 0 2>&1 | grep -v Warn | tail -4
echo "== end $(date -u +%T)"
