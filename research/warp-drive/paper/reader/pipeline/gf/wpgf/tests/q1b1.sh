cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== gphi regression $(date -u +%T)"; python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 1 0 --ckpt tests/r_11.json 2>&1 | tail -3
python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 2 7 --ckpt tests/r_12.json 2>&1 | tail -3
echo "== end $(date -u +%T)"
