import json,re,os
R="/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
DEF=re.compile(r"\{#((?:thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):[a-z0-9][a-z0-9\-]*)\}")
bl=json.load(open('blocks.json'))
head={}
for b in bl:
    f=b['file']
    if f not in head: head[f]=open(os.path.join(R,'chapters',f)).read().split('\n')
    L=head[f]; n=len(b['old'])
    i=[k for k in range(len(L)-n+1) if L[k:k+n]==b['old']][0]
    cur=None
    for k in range(0,i+1):
        m=DEF.findall(L[k])
        if m: cur=m[-1] if k<i else m[0]
    inside=[x for k in range(i,i+n) for x in DEF.findall(L[k])]
    newdefs=[x for x in DEF.findall('\n'.join(b['new']))]
    hd=b['header'].strip().split('\n')
    hd=[h for h in hd if h.startswith('###') or h.startswith('*Item') or h.startswith('*J')]
    print(b['src'],b['name'],f.split('-')[0],'L%d'%(i+1),'under',cur,'inside',inside,'newdefs',newdefs)
