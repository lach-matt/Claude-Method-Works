cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== d6 $(date -u +%T)"; python3 diag/d6_side.py 2 1 992 2>&1 | grep -v Warn | tail -22; python3 diag/d6_side.py 1 2 128 2>&1 | grep -v Warn | tail -22
echo "== end $(date -u +%T)"
