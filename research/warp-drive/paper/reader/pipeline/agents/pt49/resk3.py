import pickle, flint
from biv2 import ctx, uni_h, lo, hi
Rk = pickle.load(open('Rk.pkl','rb'))
flint.ctx.prec = 1500
def real_roots_in(p):
    pass
    rs = []
    for fac, m in p.factor()[1]:
        if fac.degree()==0: continue
        for r, mm in fac.complex_roots():
            if r.imag.contains(0):
                re = r.real
                if re.upper() >= lo and re.lower() <= hi:
                    rs.append(re)
    return rs
Sk = {}
for kk in sorted(Rk):
    G = ctx.from_dict(Rk[kk])
    S = [ff for ff,m in G.factor()[1] if ff.degrees()[0]==3][0]
    Sk[kk] = S.to_dict()
    d = S.to_dict()
    lc = uni_h(ctx.from_dict({(0,b):c for (a,b),c in d.items() if a==3}))
    c0 = uni_h(ctx.from_dict({(0,b):c for (a,b),c in d.items() if a==0}))
    dk = uni_h(S.discriminant('k'))
    rh = uni_h(S.resultant(S.derivative('h'), 'k'))
    print(kk, 'lc', len(real_roots_in(lc)), 'S(0,h)', len(real_roots_in(c0)), 'disc', [r.str(6) for r in real_roots_in(dk)], 'res_h', [r.str(6) for r in real_roots_in(rh)], flush=True)
pickle.dump(Sk, open('Sk.pkl','wb'))
