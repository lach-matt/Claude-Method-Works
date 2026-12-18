#!/bin/sh
# Check a merged chapters/ copy with the paper's own tools, in a scratch tree (never the repository).
W=${1:-/tmp/claude-0/s/973586964190/scratchpad/merge/work}; T=/tmp/claude-0/s/973586964190/scratchpad/merge/tree
rm -rf $T && mkdir -p $T && cp /home/user/Claude-Method-Works/research/warp-drive/paper/reader/assemble.py /home/user/Claude-Method-Works/research/warp-drive/paper/reader/lint.py /home/user/Claude-Method-Works/research/warp-drive/paper/reader/STYLE.md /home/user/Claude-Method-Works/research/warp-drive/paper/reader/OUTLINE.md $T/ 2>/dev/null
cp -r $W $T/chapters
cd $T && python3 assemble.py --check; echo "assemble rc=$?"; python3 lint.py --chapters | tail -3; echo "lint rc=$?"
