#!/bin/sh
# Rebuild the merged text with the patch set as it stands (xopen-item1.json unchanged), copy it into a
# check tree beside copies of the edition's assembler, lint, style and outline, and run both checks.
# Writes only under the R-XOPEN1 directory.
set -e
S=/tmp/claude-0/s/973586964190/scratchpad
R=$S/fullread/R-XOPEN1
P=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
sh $S/merge/run_trial22.sh $R/base | tail -1
rm -rf $R/checks/tree-base
mkdir -p $R/checks/tree-base
cp -r $R/base $R/checks/tree-base/chapters
cp $P/assemble.py $P/lint.py $P/STYLE.md $P/OUTLINE.md $R/checks/tree-base/
cd $R/checks/tree-base
python3 assemble.py --check
python3 lint.py --chapters
md5sum $S/merge/extra/xopen-item1.json
