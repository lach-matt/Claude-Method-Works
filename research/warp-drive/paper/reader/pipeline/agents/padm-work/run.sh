SPD=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
rm -rf $SPD/padm && mkdir -p $SPD/padm && cp -r $SPD/padm-src3/research/warp-drive/paper/reader/{chapters,lint.py,assemble.py} $SPD/padm/
cd $SPD/padm-work && python3 apply.py
cd $SPD/padm && python3 lint.py --chapters 2>&1 | tail -6; python3 assemble.py --check 2>&1 | tail -6
