import re, subprocess, hashlib
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
src=subprocess.run(['git','show','5c0c1bfd:research/warp-drive/paper/reader/proofs/P-CLD.md'],cwd=R,capture_output=True).stdout
assert hashlib.md5(src).hexdigest()=='39e7fd6766b1158ef60fd11b657cc9b7'
P=src.decode('utf-8').split('\n')
s=P.index('### Crosswalk rows'); e=P.index('Changed rows:')
rows=[]; cur=None
for ln in P[s:e]:
    m=re.match(r'Row (\d+)\. (.*)',ln)
    if m: cur=[int(m.group(1)),m.group(2)]; rows.append(cur); continue
    if cur and ln and not ln.startswith('Rows for'): cur[1]+=' '+ln
    else: cur=None
out=[]
for n,t in rows:
    f=t.split('; ',3); assert len(f)==4,(n,f)
    assert f[3].endswith('.'); f[3]=f[3][:-1]
    m=re.match(r'paper/reader/proofs/P-CLD\.md@PENDING:(\d+)$',f[1]); N=int(m.group(1))
    lab='{#'+f[0]+'}'
    assert lab in P[N-1] and sum(lab in x for x in P)==1, (n,N)
    f[1]='paper/reader/proofs/P-CLD.md@5c0c1bfd:%d'%N
    out.append(f); print(n, ' | '.join(f))
# lem:class-leaf-differences at 202
assert '{#lem:class-leaf-differences}' in P[201]; print('202 ok; other occurrences at', [i+1 for i,x in enumerate(P) if '{#lem:class-leaf-differences}' in x])
import json; json.dump(out,open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cldmerge/rows.json','w'),ensure_ascii=False)
