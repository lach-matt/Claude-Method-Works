import json, math
P='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd26/'
def ld(f):
    d=json.load(open(f)); return d[list(d.keys())[0]]
L=math.log10(8*math.sqrt(2))
for s,u in [('s1','-2.0'),('s2','-2.0'),('s1','-1.1'),('s2','-1.1')]:
    r=ld(P+'levelV_%s_4_%s_vq_dDK_LA.json'%(s,u)); b=ld(P+'p25/levelV_%s_4_%s_vq_dDK_ZSY.json'%(s,u))
    v=r['rule']['1|-']; vb=b['rule']['1|-']
    sm=lambda w: 10**w[24] if w[24] is not None else 0
    sf=lambda w: 10**(w[23]-L)
    print(s,u,'SF %.3f -> %.3f  SM %.3f -> %.3f  SMab %s -> %s sum %.3f -> %.3f diff %.3f'%(vb[23]-L, v[23]-L, vb[24], v[24], [round(a,3) for a in vb[29].get('SMab',[])], [round(a,3) for a in v[29].get('SMab',[])], math.log10(sf(vb)+sm(vb)), math.log10(sf(v)+sm(v)), (v[23]-L)-v[24]))
    mu=v[10]; x=v[22]
    pt=r['patt']['4']; k='%g'%mu
    print('   patt keys', list(pt.keys())[:5], list(pt[list(pt.keys())[0]].keys())[:40] if isinstance(pt[list(pt.keys())[0]],dict) else '')
    pp=pt.get(k) or pt.get(str(mu))
    if pp:
        print('   shycon', pp.get('shycon')); print('   shsm', json.dumps(pp.get('shsm'))[:300])
    p=r['sh']['4']['stat']['sk']['p10x']; print('   p10x at', '%g|%g'%(mu,x), p.get('%g|%g'%(mu,x)))
    print('   cap capv', v[29].get('capv'), 's1', v[13])
