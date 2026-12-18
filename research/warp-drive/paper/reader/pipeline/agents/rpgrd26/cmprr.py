import json, math
A='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd26/levelV_s2_6_-2.0_vq_dDK_LU.json'
B='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd26/rr/levelV_s2_6_-2.0_vq_dDK_LU.json'
def ld(f):
    d=json.load(open(f)); return d[list(d)[0]]
a,b=ld(A),ld(B)
va,vb=a['rule']['1|-'],b['rule']['1|-']
print('figure', va[0], vb[0]); print('rho theta sb mu split close s1 x', [ (va[i],vb[i]) for i in (2,5,9,10,11,12,13,22)])
mu='%g'%va[10]; x='%g'%va[22]
na=a['patt']['6'][mu]['n18']; nb=b['patt']['6'][mu]['n18']
ea=na.get(x); eb=nb.get(x)
print('ups', {k:(ea[k],eb[k]) for k in ea if k.startswith('ups')})
# leaf-by-leaf numeric comparison
diffs=[]; n=[0]
def walk(p,q,path):
    if isinstance(p,dict) and isinstance(q,dict):
        for k in p:
            if k in q: walk(p[k],q[k],path+'/'+k)
    elif isinstance(p,list) and isinstance(q,list) and len(p)==len(q):
        for i,(u,v) in enumerate(zip(p,q)): walk(u,v,path+'[%d]'%i)
    elif isinstance(p,(int,float)) and isinstance(q,(int,float)) and not isinstance(p,bool):
        n[0]+=1
        if p!=q and not (isinstance(p,float) and math.isnan(p) and math.isnan(q)):
            diffs.append((path, p, q))
walk(a,b,'')
print('numeric leaves compared', n[0], 'differing', len(diffs))
for d in diffs[:15]: print(d)
