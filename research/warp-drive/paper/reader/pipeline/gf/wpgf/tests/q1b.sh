# WP-GF tests, one after another (each line one process)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== gphi regression $(date -u +%T)"; python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 1 0 --ckpt tests/r_11.json 2>&1 | tail -3
python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 2 7 --ckpt tests/r_12.json 2>&1 | tail -3
echo "== selftest $(date -u +%T)"; python3 fix/gf/selftest_gf.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 2>&1 | tail -40
echo "== integ $(date -u +%T)"; python3 tests/integ.py build 784 776; python3 tests/integ.py install; python3 tests/integ.py work 2>&1 | tail -5; python3 tests/integ.py gphi 2>&1 | tail -6; python3 tests/integ.py selftests 2>&1 | tail -8
echo "== d6 $(date -u +%T)"; python3 diag/d6_side.py 2 1 992 2>&1 | grep -v Warn | tail -22; python3 diag/d6_side.py 1 2 128 2>&1 | grep -v Warn | tail -22
echo "== end $(date -u +%T)"
