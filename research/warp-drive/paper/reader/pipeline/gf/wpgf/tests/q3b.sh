# (2,1) batch 54 (t6 s0, residue): original 62.33, the largest of (2,1)'s finished batches but junk batch 53; is it inflated?
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== (2,1) batch 54 under the fix $(date -u +%T)"; python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 2 1 54 --ckpt tests/r_21.json 2>&1 | grep -v Warn | tail -3
echo "== end $(date -u +%T)"
