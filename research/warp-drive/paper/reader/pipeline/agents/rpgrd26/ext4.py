import json
P='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd26/'
def ld(f):
    d=json.load(open(f)); return d[list(d.keys())[0]]
for s,u in [('s1','-2.0'),('s2','-2.0'),('s1','-1.1'),('s2','-1.1')]:
    fs=[('ZC',P+'p25/levelV_%s_6_%s_vq_dDK_ZC.json'%(s,u)),('LU',P+'levelV_%s_6_%s_vq_dDK_LU.json'%(s,u))]
    if u=='-2.0': fs.append(('LJ',P+'levelV_%s_6_%s_vq_dDK_LJ.json'%(s,u)))
    for t,f in fs:
        r=ld(f); v=r['rule']['1|-']; mu='%g'%v[10]; x='%g'%v[22]
        n=r['patt']['6'][mu]['n18']
        e=n.get(x) or n.get(str(v[22]))
        ks=list(n.keys())
        print(s,u,t,'mu',mu,'x',x,'val %.5f'%v[0], {k:e[k] for k in e if k.startswith('ups')} if e else ('missing', ks[:5]))
        # entries
        pa=r['patt']['6'][mu]
