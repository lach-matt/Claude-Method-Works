import pickle, flint, sys, io
_o = sys.stdout; sys.stdout = io.StringIO()
from count import at_h, posroots, L
from biv2 import ctx, uni_h, lo, hi
sys.stdout = _o
flint.ctx.prec = 1500
Sk = pickle.load(open('Sk.pkl','rb'))
Pn = pickle.load(open('Pn.pkl','rb'))
tb = pickle.load(open('tbranch.pkl','rb'))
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
bad = []
tot_eps = 0
for kk in range(3, 52):
    S = ctx.from_dict(Sk[kk]); Q = ctx.from_dict(Pn[kk]) if kk in Pn else None
    if Q is not None:
        r = uni_h(S.resultant(Q, 'k'))
        rr = real_roots_in(r)
        # a root here means P(k)=0 and S_k=0 at same (kappa,h) for some kappa (maybe not positive branch)
        if rr: bad.append((kk, [x.str(6) for x in rr]))
    hb = tb[kk][4]
    if hb:
        hq = flint.fmpq(int(hb*1e24), 10**24)
        a = posroots(at_h(Sk[kk], flint.fmpq(1,10**6)))[0]
        b = posroots(at_h(Sk[kk], hq))[0]
        tot_eps += L(b) - L(a)
print('Res(S_k, P(k)) roots in I:', bad)
print('eps_ind-zero points of R (approx):', tot_eps)
