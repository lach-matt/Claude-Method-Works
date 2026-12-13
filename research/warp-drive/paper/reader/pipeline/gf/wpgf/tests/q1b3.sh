cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
echo "== integ $(date -u +%T)"; python3 tests/integ.py build 784 776; python3 tests/integ.py install; python3 tests/integ.py work 2>&1 | tail -5; python3 tests/integ.py addq 2>&1 | tail -4; python3 tests/integ.py gphi 2>&1 | tail -6; python3 tests/integ.py cmdgphi 2>&1 | tail -12; python3 tests/integ.py selftests 2>&1 | tail -8
echo "== end $(date -u +%T)"
