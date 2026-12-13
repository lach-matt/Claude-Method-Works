cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
date -u
./run.sh 600 tests/q3d.out bash tests/q3d.sh; cut -c1-300 tests/q3d.out
./run.sh 900 tests/q3b.out bash tests/q3b.sh; cut -c1-300 tests/q3b.out
./run.sh 2700 tests/q3.out bash tests/q3.sh; cut -c1-500 tests/q3.out
date -u
