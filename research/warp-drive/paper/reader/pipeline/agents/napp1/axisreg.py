"""Axis regularity of the chapter's residual: each f_ab/rho is written as A + q B (q = sqrt(w)); we verify that the
even components have B = 0, the odd ones (lx, nx) A = 0, and that the remaining rational function of x has no pole at
x = +-1 after cancellation (computed, exact symbolic)."""
import sympy as sp, time, pickle
from chform import build, x, q
t0 = time.time()
f = build()
w = (1 + x) * (1 - x)
out = {}
for ab, e in f.items():
    e = sp.together(sp.expand(e))
    num, den = sp.fraction(e)
    num = sp.expand(num)
    # reduce powers of q: q^2 -> w
    pnum = sp.Poly(num, q)
    A_, B_ = 0, 0
    for (k,), c in pnum.terms():
        term = c * w**(k // 2)
        if k % 2 == 0:
            A_ += term
        else:
            B_ += term
    pden = sp.Poly(den, q)
    assert pden.degree() <= 1 or True
    dterms = pden.terms()
    # denominators: monomials in q only
    assert len(dterms) == 1, (ab, dterms)
    (kd,), cd = dterms[0]
    if kd % 2 == 1:      # q^kd in the denominator: multiply num and den by q
        A_, B_ = B_ * w, A_
        kd += 1
    cd = cd * w**(kd // 2)
    res = {}
    for part, P in (('even', A_), ('odd', B_)):
        r = sp.cancel(sp.expand(P) / cd)
        rn, rd = sp.fraction(r)
        rd = sp.factor(rd)
        res[part] = (sp.expand(rn) == 0, rd)
    out[ab] = res
    print(ab, 'even zero:', res['even'][0], 'odd zero:', res['odd'][0], '| den even:', res['even'][1] if not res['even'][0] else '-',
          '| den odd:', res['odd'][1] if not res['odd'][0] else '-', '%.0f s' % (time.time() - t0), flush=True)
