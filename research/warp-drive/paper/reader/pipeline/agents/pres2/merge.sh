#!/bin/sh
# P-RES2: merge the section into the scratch tree's chapter 87 (from the repository's copy at HEAD) and run the checks
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2
cp /home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/87-ten-l5.md $P/tree/chapters/87-ten-l5.md
python3 - <<'PY'
P='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2'
c=open(P+'/tree/chapters/87-ten-l5.md').read()
last="bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.\n"
assert c.endswith(last), repr(c[-200:])
ptr=open(P+'/pointer.txt').read()
sec=open(P+'/sec.md').read()
c=c+ptr+"\n"+sec
open(P+'/tree/chapters/87-ten-l5.md','w').write(c)
PY
cd $P/tree && python3 lint.py --chapters | tail -3 && python3 assemble.py --check | tail -3 && python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"
