#!/bin/sh
# assemble the WPE report from the section drafts (WPE's own script; writes only S/reader/reports/WPE.md)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; R=$S/wpe/rep
python3 - <<'PY'
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'; R=S+'/wpe/rep/'
head=open(R+'sec0.md').read().replace('[SUMMARY]', open(R+'summary.md').read().rstrip())
parts=[head]+[open(R+f).read().rstrip() for f in ['sec1.md','sec2.md','sec3.md','sec4.md','sec5a.md','sec5b.md','sec5c.md','sec5d.md','sec6.md','sec7.md','sec8.md','sec9.md']]
out='\n\n'.join(p.rstrip() for p in parts)+'\n'
open(S+'/reader/reports/WPE.md','w').write(out)
import re; left=re.findall(r'\[[A-Z][A-Z0-9_]*\]', out); print('placeholders left:', left)
PY
md5sum $S/reader/reports/WPE.md; wc -l $S/reader/reports/WPE.md
