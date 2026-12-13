# WP-GF tests, one after another (each line one process)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== FLOAT $(date -u +%T)"; python3 diag/d4_float.py 1 2 120 128 135 > diag/d4_12.out 2>&1; tail -3 diag/d4_12.out
python3 diag/d4_float.py 2 1 991 992 999 > diag/d4_21.out 2>&1; tail -3 diag/d4_21.out
python3 diag/d4_float.py 2 2 63 64 71 > diag/d4_22.out 2>&1; tail -3 diag/d4_22.out
echo "== d3 (2,2) 64, (2,1) 992 $(date -u +%T)"; python3 diag/d3_parts.py 2 2 64 > diag/d3_22.out 2>&1; grep -E "^cell|neighbour|R\^2|Q value|F R|CPU" diag/d3_22.out; python3 diag/d3_parts.py 2 1 992 > diag/d3_21.out 2>&1; grep -E "^cell|neighbour|R\^2|Q value|F R|CPU" diag/d3_21.out
echo "== letters orig $(date -u +%T)"; python3 tests/letters_test.py orig 776 784:1:2 784:1:0 784:5:2 0 2>&1 | grep -v Warning
echo "== letters fix $(date -u +%T)"; python3 tests/letters_test.py fix 784 784:1:2 784:5:2 776 0 2>&1 | grep -v Warning
echo "== gphi regression $(date -u +%T)"; python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 1 0 --ckpt tests/r_11.json 2>&1 | tail -3
python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 2 7 --ckpt tests/r_12.json 2>&1 | tail -3
echo "== selftest $(date -u +%T)"; python3 fix/gf/selftest_gf.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 2>&1 | tail -40
echo "== integ $(date -u +%T)"; python3 tests/integ.py build 784 776; python3 tests/integ.py install; python3 tests/integ.py work 2>&1 | tail -5; python3 tests/integ.py gphi 2>&1 | tail -6; python3 tests/integ.py selftests 2>&1 | tail -8
echo "== end $(date -u +%T)"
