import pickle, flint, sys, io
_o = sys.stdout; sys.stdout = io.StringIO()
from count import at_h, posroots, L
from biv2 import ctx, uni_h, lo, hi
sys.stdout = _o
from math import isqrt
flint.ctx.prec = 1200
Pn = pickle.load(open('Pn.pkl','rb'))
H1 = flint.fmpq(1, 10**6); H0 = flint.fmpq(1, 2*10**10)
def real_roots_in(p):
    rs = []
    for fac, m in p.factor()[1]:
        if fac.degree()==0: continue
        for r, mm in fac.complex_roots():
            if r.imag.contains(0):
                re = r.real
                if re.upper() >= lo and re.lower() <= hi:
                    rs.append(re)
    return rs
totB = 0
for n in range(3, 52):
    G = ctx.from_dict(Pn[n])
    d = G.to_dict()
    lc = uni_h(ctx.from_dict({(0,b):c for (a,b),c in d.items() if a==3}))
    c0 = uni_h(ctx.from_dict({(0,b):c for (a,b),c in d.items() if a==0}))
    dk = uni_h(G.discriminant('k'))
    rh = uni_h(G.resultant(G.derivative('h'), 'k'))
    a = posroots(at_h(Pn[n], H1)); b = posroots(at_h(Pn[n], H0))
    cnt = L(b[0]) - L(a[0])
    totB += cnt
    print(n, 'lc', len(real_roots_in(lc)), 'c0', len(real_roots_in(c0)), 'disc', [r.str(5) for r in real_roots_in(dk)], 'resh', [r.str(5) for r in real_roots_in(rh)], 'count', cnt, flush=True)
print('total B crossings', totB)
# vector crossings: h = (n-3)/(kappa - n^2 + 2n), n=4..51
totV = 0
for n in range(4, 52):
    lo_k = (n-3)*10**6 + n*n - 2*n   # kappa at h=1e-6
    hi_k = (n-3)*2*10**10 + n*n - 2*n
    # count l with lo_k <= l(l+2) <= hi_k ; h in [h1,1e-6] closed
    def cnt_le(X): return isqrt(X+1)-1
    c = cnt_le(hi_k) - cnt_le(lo_k - 1)
    totV += c
print('total V crossings', totV)
