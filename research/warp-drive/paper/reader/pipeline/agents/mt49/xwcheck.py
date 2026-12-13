import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
for b in ['33-s14-constraint-damping','34-s15-linearised','71-explicit-constants','96-tables']:
    ch=open(R+'chapters/'+b+'.md',encoding='utf-8').read()
    labs=re.findall(r'\{#([a-z0-9:_\-.]+)\}',ch)
    X=open(R+'crosswalk/'+b+'.tsv',encoding='utf-8').read()
    assert X.endswith('\n')
    rows=X.rstrip('\n').split('\n')
    hdr=rows[0]; rows=rows[1:]
    nf=set(len(r.split('\t')) for r in rows)
    xl=[r.split('\t')[0] for r in rows]
    print(b,'header',hdr.split('\t'),'chapter labels',len(labs),'rows',len(rows),'fields',nf,'same order',labs==xl, 'dups', len(xl)-len(set(xl)))
    if labs!=xl:
        for i,(p,q) in enumerate(zip(labs,xl)):
            if p!=q: print('  first diff at',i,p,q); break
