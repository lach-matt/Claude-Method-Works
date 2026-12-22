S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
R=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
rm -rf $S/pcivp3; mkdir -p $S/pcivp3; cp -r $R/chapters $R/crosswalk $R/assemble.py $R/lint.py $R/OUTLINE.md $S/pcivp3/
cd $S/pcivp3 && python3 -I $S/tools/apply.py && python3 lint.py --chapters > $S/lint.out 2>&1; python3 assemble.py --check > $S/assemble.out 2>&1; tail -1 $S/lint.out; tail -1 $S/assemble.out
