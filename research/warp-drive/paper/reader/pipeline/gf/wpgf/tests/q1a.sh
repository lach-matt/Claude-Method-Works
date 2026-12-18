# WP-GF tests, one after another (each line one process)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== FLOAT $(date -u +%T)"; python3 diag/d4_float.py 1 2 120 128 135 > diag/d4_12.out 2>&1; tail -3 diag/d4_12.out
python3 diag/d4_float.py 2 1 991 992 999 > diag/d4_21.out 2>&1; tail -3 diag/d4_21.out
python3 diag/d4_float.py 2 2 63 64 71 > diag/d4_22.out 2>&1; tail -3 diag/d4_22.out
echo "== d3 (2,2) 64, (2,1) 992 $(date -u +%T)"; python3 diag/d3_parts.py 2 2 64 > diag/d3_22.out 2>&1; grep -E "^cell|neighbour|R\^2|Q value|F R|CPU" diag/d3_22.out; python3 diag/d3_parts.py 2 1 992 > diag/d3_21.out 2>&1; grep -E "^cell|neighbour|R\^2|Q value|F R|CPU" diag/d3_21.out
echo "== letters orig $(date -u +%T)"; python3 tests/letters_test.py orig 776 784:1:2 784:1:0 784:5:2 0 2>&1 | grep -v Warning
echo "== letters fix $(date -u +%T)"; python3 tests/letters_test.py fix 784 784:1:2 784:5:2 776 0 2>&1 | grep -v Warning
echo "== end $(date -u +%T)"
