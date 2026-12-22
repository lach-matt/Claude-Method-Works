import json, glob, sys, os
P='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd26/'
def best(f):
    d=json.load(open(f)); k0=list(d.keys())[0]; r=d[k0]
    rl=r['rule']; bk=max(rl, key=lambda k: rl[k][0] if rl[k] and rl[k][0] is not None else -1e9)
    return r, bk, rl[bk]
cases=[('s1','4','-2.0'),('s2','4','-2.0'),('s1','4','-1.1'),('s2','4','-1.1'),('s1','6','-2.0'),('s2','6','-2.0'),('s1','6','-1.1'),('s2','6','-1.1')]
for s,N,u in cases:
    base = P+'p25/levelV_%s_%s_%s_vq_dDK_%s.json'%(s,N,u,'ZSY' if N=='4' else 'ZC')
    tags = ['LA'] if N=='4' else (['LU','LJ'] if u=='-2.0' else ['LU'])
    rb,kb,vb=best(base)
    for t in tags:
        f=P+'levelV_%s_%s_%s_vq_dDK_%s.json'%(s,N,u,t)
        r,k,v=best(f)
        sk=r['sh'][N]['stat'].get('sk',{})
        x=v[22]
        print('%s N%s %s %s: %.4f (key %s) base %.4f (%s) gain %+.4f | rho %.3f base rho %.3f | th %s x %s split %s mu %s sb %s s1 %.3g | closing %.3f base %.3f'%(s,N,u,t,v[0],k,vb[0],kb,v[0]-vb[0],v[2],vb[2],v[5],x,v[11],v[10],v[9],v[13],v[12],vb[12]))
        jt=sk.get('joint_over_text'); print('   joint_over_text', [round(a,4) for a in jt] if jt else None, 'gt1', sk.get('frac_gt1'), 'Rblock', sk.get('Rblock_leads'))
        p=sk.get('p10x')
        if p:
            key='%g|%g'%(v[10],x)
            vals=[a for a in p.values() if a[0] is not None]
            print('   p10x at x*', key, p.get(key), 'min over x', round(min(a[0] for a in vals),3), round(min(a[1] for a in vals),3), 'share min', min(a[2] for a in p.values()), 'n x', len(p))
        if 'yt' in sk: print('   yt', json.dumps(sk['yt'])[:400])
        if 'x1' in sk: print('   x1', json.dumps(sk['x1'])[:300])
        if 'p9' in sk: print('   p9', json.dumps(sk['p9'])[:500])
