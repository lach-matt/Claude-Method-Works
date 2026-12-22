import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/merge-grd2/'
P=open(S+'P-GRD2.fe8b4e03.md',encoding='utf-8').read().split('\n')
end=P.index('### Placement')
defs=[(i+1,m) for i,l in enumerate(P[:end]) for m in re.findall(r'\{#([a-z]+:[a-z0-9-]+)\}',l)]
cw=P.index('### Crosswalk rows')
rows=[l[4:] for l in P[cw:] if l.startswith('    ') and '\t' in l]
assert len(rows)==len(defs)==23
new=[]
for (n,lab),r in zip(defs,rows):
    f=r.split('\t'); assert len(f)==4 and f[0]==lab and f[1]=='paper/reader/proofs/P-GRD2.md@PENDING:%d'%n
    f[1]='paper/reader/proofs/P-GRD2.md@fe8b4e03:%d'%n
    new.append('\t'.join(f))
p=R+'crosswalk/87-ten-l5.tsv'
raw=open(p,encoding='utf-8').read(); assert raw.endswith('\n') and not raw.endswith('\n\n')
T=raw[:-1].split('\n')
k=[i for i,l in enumerate(T) if l.split('\t')[0]=='rem:tl5-hfg-powers']; assert len(k)==1; k=k[0]
f=T[k].split('\t'); assert len(f)==4
f[3]+='; points to sec:tl5-hfs (P-GRD2 item 2)'; T[k]='\t'.join(f)
T=T[:k+1]+new+T[k+1:]
open(p,'w',encoding='utf-8').write('\n'.join(T)+'\n')
print('rows now', len(T), 'inserted after line', k+1)
