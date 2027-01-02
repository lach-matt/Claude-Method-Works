# seat a checked group: cfg = dict(X=folder, mended=[...], checks=[...], tsv=name, subs=[(file,a,b)], notes=[(n,text)], record=callable or None)
import csv,textwrap,glob,os,re
def setup():
    g={}
    src=open('/tmp/claude-0/s/274122499401/scratchpad/seat1055.py',encoding='utf8').read()
    exec(open('/tmp/claude-0/s/274122499401/scratchpad/seat1023.py').read().split("page('Q/mended/'")[0],g)
    exec(src[src.index('def carry('):src.index("carry('NUCLEUS-973.md'")],g)
    exec('import textwrap',g); exec(src[src.index('def note('):src.index('note(1055,')],g)
    g['_wrap']=src[src.index('def wrapnew('):src.index("for n in ('CHECK-GSHELL")]; g['_end']=src[src.index("for n in new:\n    if any(z"):]
    return g
def run(c):
    g=setup(); X=c['X']; new,rec,rd,D=g['new'],g['rec'],g['rd'],g['D']
    for m in c['mended']:
        for p in sorted(glob.glob(X+'mended/'+m+'/**/*',recursive=True)):
            n=os.path.relpath(p,X+'mended/'+m)
            if os.path.isfile(p) and '__pycache__' not in n and not any(re.search(x,n) for x in c.get('skip',())): assert n not in new,n; new[n]=rd(p)
    for n in c['checks']: new[n]=rd(X+n)
    for a,b in c.get('ren',{}).items():
        new[b]=new.pop(a); x,y=a.split('/')[-1],b.split('/')[-1]
        for n in new: new[n]=new[n].replace(x,y)
    for f,a,b in c.get('subs',[]): new[f]=g['one'](new[f],a,b,f)
    p=g['p']='M-RULINGS-2026-10-03.md'; rec[p]=rd(D+p)
    for t,ix in c['tsv']:
        R=[l.split('\t') for l in rd(X+ix.get('src',t)).rstrip('\n').split('\n')]; O=[R[0]+['became']]
        for r in R[1:]:
            f,k,old,nw=(r[ix[i]] for i in ('file','kind','old','new'))
            if k.startswith('record'):
                g['carry'](f,old,nw,r[0]); d='carried'
            else: d='worked into the page' if k.startswith('page') else 'for the next step of the maps' if k.startswith(('map','warp map','bulk map')) else 'a proposal, M\'s to decide' if k.startswith(('register','the same')) else 'no change'
            O.append(r+[d])
        new[t]='\n'.join('\t'.join(r) for r in O)+'\n'
    for f,a,b in c.get('recs',[]):
        g['carry'](f,a,b,'recs')
    for n,x in c['notes']: g['note'](n,' '.join(x.split()))
    w=g['_wrap'].replace("for n in list(rec): rec[n]","for n in [k for k in rec if k.endswith('.md')]: rec[n]"); assert w!=g['_wrap']
    exec(w,g)
    for n in list(new):
        if n.endswith('.md') and n not in c.get('asis',()): new[n]=g['wrapnew'](new[n],set())
    exec(g['_end'],g)
