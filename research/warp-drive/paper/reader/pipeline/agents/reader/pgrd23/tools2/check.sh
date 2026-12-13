#!/bin/bash
# fresh scratch tree from orig, merge, run the three checks
set -e
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/pgrd23
R=research/warp-drive/paper/reader
cd $D && rm -rf tree && mkdir tree && cp -a orig/research tree/
python3 tools2/merge.py "$1" tree/$R
cd tree/$R
python3 lint.py --chapters 2>&1 | tail -15
python3 assemble.py --check 2>&1 | tail -5
python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"
