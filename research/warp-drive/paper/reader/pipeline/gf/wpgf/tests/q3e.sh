cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== d7 (2,1) 992 $(date -u +%T)"; python3 diag/d7_side.py 2 1 992 2>&1 | grep -v Warn | tail -12
echo "== end $(date -u +%T)"
