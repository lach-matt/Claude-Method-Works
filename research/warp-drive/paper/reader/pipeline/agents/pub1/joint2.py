import re, os, shutil, subprocess
from joint import parse, R
W='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pub1/'
mine = parse(W+'P-UB1.md'); ub2 = [x for x in parse(R+'proofs/P-UB2.md') if not x[0][0].startswith('F')]
T = W+'tree_joint'; shutil.rmtree(T, ignore_errors=True); shutil.copytree(R+'chapters', T+'/chapters')
for f in ('lint.py','assemble.py'): shutil.copy(R+f, T)
by = {}
for (tid, f), old, new in mine + ub2: by.setdefault(f, []).append((old, new))
for f, its in by.items():
    L = open(T+'/chapters/'+f, encoding='utf-8').read().split('\n')
    pos = []
    for old, new in its:
        n=len(old); p=[i for i in range(len(L)-n+1) if L[i:i+n]==old]; assert len(p)==1, f; pos.append((p[0], n, new))
    for p, n, new in sorted(pos, reverse=True): L[p:p+n] = new
    open(T+'/chapters/'+f,'w',encoding='utf-8').write('\n'.join(L))
for cmd in (['python3','lint.py','--chapters'], ['python3','assemble.py'], ['python3','lint.py','--paper']):
    r = subprocess.run(cmd, cwd=T, capture_output=True, text=True); print(' '.join(cmd), '->', (r.stdout+r.stderr).strip().split('\n')[-3:])
