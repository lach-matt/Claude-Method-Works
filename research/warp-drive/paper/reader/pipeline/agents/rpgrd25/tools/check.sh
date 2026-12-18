#!/bin/bash
# Reader's check for P-GRD25: fresh tree from 59f4c703, merge the given proof file, run the three checks.
# Usage: check.sh PROOF TAG
set -e
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd25
R=research/warp-drive/paper/reader
T=$D/tree-$2
rm -rf $T && mkdir -p $T
(cd /home/user/Claude-Method-Works && git archive 59f4c703 $R | tar -x -C $T)
if [ ! -d $D/base ]; then mkdir -p $D/base && (cd /home/user/Claude-Method-Works && git archive 59f4c703 $R | tar -x -C $D/base); fi
python3 $D/tools/merge.py "$1" $T/$R
cd $T/$R
md5sum chapters/87-ten-l5.md; wc -l chapters/87-ten-l5.md
echo "--- lint --chapters"; python3 -B lint.py --chapters 2>&1 | tail -6
echo "--- assemble --check"; python3 -B assemble.py --check 2>&1 | tail -4
echo "--- in-memory assembled lint"
python3 -B -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"
