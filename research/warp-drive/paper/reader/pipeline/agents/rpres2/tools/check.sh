#!/bin/bash
# Reader's check for P-RES2: fresh tree from HEAD a2be3b01, merge the given proof file(s), run the three checks.
# Usage: check.sh TAG PROOF [PROOF2 (merged after, chained)]
set -e
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpres2
R=research/warp-drive/paper/reader
T=$D/tree-$1
rm -rf $T && mkdir -p $T
(cd /home/user/Claude-Method-Works && git archive a2be3b01 $R | tar -x -C $T)
if [ ! -d $D/base ]; then mkdir -p $D/base && (cd /home/user/Claude-Method-Works && git archive a2be3b01 $R | tar -x -C $D/base); fi
python3 -B $D/tools/merge.py "$2" $T/$R
if [ -n "$3" ]; then python3 -B $D/tools/merge.py "$3" $T/$R chain; fi
cd $T/$R
md5sum chapters/87-ten-l5.md; wc -l chapters/87-ten-l5.md
echo "--- lint --chapters"; python3 -B lint.py --chapters 2>&1 | tail -4
echo "--- assemble --check"; python3 -B assemble.py --check 2>&1 | tail -3
echo "--- in-memory assembled lint"
python3 -B -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"
