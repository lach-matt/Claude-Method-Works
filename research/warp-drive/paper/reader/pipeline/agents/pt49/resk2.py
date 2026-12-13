import pickle, flint
from biv2 import ctx, uni_h, roots_in, lo, hi
Rk = pickle.load(open('Rk.pkl','rb'))
flint.ctx.prec = 1000
def at_h(G, hv):
    # univariate in k at rational h = hv (fmpq)
    d = G.to_dict()
    deg = max(a for (a,b) in d)
    co = [flint.fmpq(0)]*(deg+1)
    for (a,b),c in d.items():
        co[a] += flint.fmpq(int(c))*hv**b
    return flint.fmpq_poly(co)
H1 = flint.fmpq(1, 10**6); H0 = flint.fmpq(1, 2*10**10)
for kk in sorted(Rk):
    G = ctx.from_dict(Rk[kk])
    S = [ff for ff,m in G.factor()[1] if ff.degrees()[0]==3][0]
    out = []
    for hv in (H1, H0):
        p = at_h(S, hv)
        rr = []
        for r, m in p.complex_roots():
            rr.append(r.real.str(12) + ('' if r.imag.contains(0) else ' %+0.3gi' % float(r.imag.mid())))
        out.append(rr)
    print(kk, 'h=1e-6:', out[0], ' h=5e-11:', out[1])
