import json
P='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd26/'
cases=[('s1','4','-2.0'),('s2','4','-2.0'),('s1','4','-1.1'),('s2','4','-1.1'),('s1','6','-2.0'),('s2','6','-2.0'),('s1','6','-1.1'),('s2','6','-1.1')]
def ld(f):
    d=json.load(open(f)); return d[list(d.keys())[0]]
for s,N,u in cases:
    base = P+'p25/levelV_%s_%s_%s_vq_dDK_%s.json'%(s,N,u,'ZSY' if N=='4' else 'ZC')
    tags = ['LA'] if N=='4' else (['LU','LJ'] if u=='-2.0' else ['LU'])
    rb=ld(base)
    for t in tags:
        r=ld(P+'levelV_%s_%s_%s_vq_dDK_%s.json'%(s,N,u,t))
        out=[]
        for k in r['rule']:
            v=r['rule'][k]; vb=rb['rule'].get(k)
            if v and vb: out.append('%s %.4f/%.4f(%+.4f) rho %.3f/%.3f cl %.3f/%.3f x %s/%s th %s/%s sb %s/%s s1 %.3g/%.3g split %s/%s'%(k,v[0],vb[0],v[0]-vb[0],v[2],vb[2],v[12],vb[12],v[22],vb[22],v[5],vb[5],v[9],vb[9],v[13],vb[13],v[11],vb[11]))
        print(s,N,u,t); print('   '+'\n   '.join(out))
