import pickle, flint, sys, io
_o = sys.stdout; sys.stdout = io.StringIO()
from count import at_h, posroots, L
sys.stdout = _o
import sympy as sp
flint.ctx.prec = 600
Sk = pickle.load(open('Sk.pkl','rb'))
coeffs = pickle.load(open('coeffs.pkl','rb'))
kk_, hh_ = sp.symbols('kappa h')
cfs = [sp.Poly(c, kk_, hh_) for c in coeffs]
def Proots(kap, hv):
    # kap arb, hv fmpq -> acb roots of P
    co = []
    for c in cfs:
        v = flint.arb(0)
        for (a,b), q in c.terms():
            q = sp.Rational(q)
            v += flint.arb(flint.fmpq(int(q.p), int(q.q))) * kap**a * flint.arb(hv)**b
        co.append(flint.acb(v))
    p = flint.acb_poly(list(reversed(co)))
    return p.roots()
def t_at(kk, hv):
    kap = posroots(at_h(Sk[kk], hv))[0]
    rs = Proots(kap, hv)
    # find root with real part near kk and positive imag
    best = None
    for r in rs:
        if abs(float(r.real.mid()) - kk) < 0.5 and float(r.imag.mid()) > 0:
            best = r
    return kap, best
H1 = flint.fmpq(1, 10**6); H0 = flint.fmpq(1, 2*10**10)
res = {}
for kk in range(3, 52):
    T = 2500 - (kk-1)**2
    kap, r = t_at(kk, H1)
    t1 = float(r.imag.mid())**2
    kap0, r0 = t_at(kk, H0)
    t0 = float(r0.imag.mid())**2
    # bisection in log h for t = T if t1 <= T
    hb = None
    if t1 <= T:
        lo, hi = 2*10**10, 10**6   # h = 1/den ; lo den -> h1 small
        import math
        a, b = H0, H1
        for it in range(60):
            m = flint.fmpq(int(round(float(a)*1e30*0.5 + float(b)*1e30*0.5)), 10**30) if False else None
            # geometric mean
            mm = math.sqrt(float(a)*float(b))
            mq = flint.fmpq(int(mm*1e24), 10**24)
            _, rm = t_at(kk, mq)
            tm = float(rm.imag.mid())**2
            if tm <= T: b = mq
            else: a = mq
        hb = float(b)
    res[kk] = (str(r.real.mid())[:12], t1, t0, T, hb)
    print(kk, 'Re', r.real.str(8), 't(1e-6)=%.6g'%t1, 't(h1)=%.6g'%t0, 'T=%d'%T, 'h_flat=%s'%(('%.6g'%hb) if hb else None), flush=True)
pickle.dump(res, open('tbranch.pkl','wb'))
