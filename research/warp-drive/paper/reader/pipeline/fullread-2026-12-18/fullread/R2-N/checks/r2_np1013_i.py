#!/usr/bin/env python3
"""R2-N, unit RR18: prop:np-10-13 (i), its two edge cases, exactly (sympy).

Fibre: 4+1 Minkowski, g^-1 = diag(-1, 1, 1, 1, 1), c = dt (past timelike: c# = -d_t).
ell(zeta)w = 2(<c,zeta>w + <zeta,w>c - e<w,c>zeta), B = g^-1 - (1 + e)G(c)^-1 c# (x) c#  (eq:s14-ell).

1. RR18-M1 (trace weight 1): e' = (3e - 1)/2 and B with e' in place of e is
   indefinite for e < 1/3, degenerate at e = 1/3 and positive definite for 1/3 < e < 1; the patched text says
   exactly this.  At e_C = 1/102400 it is indefinite (the one use, sec:iv4-0).
2. R2 n1 (the range e = 0): at e = 0, B(ell(zeta)c, c) = 0 for every zeta, so ell(zeta) is never negative definite
   for B, while the stated criterion (<c,zeta> < 0 and 2(1-e)<c,zeta>^2 + eG(c)G(zeta) > 0) holds at zeta = dt.
   For e > 0 the criterion and form-negativity agree (checked at e = e_C on a few zeta, both signs).
"""
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

gi = sp.diag(-1, 1, 1, 1, 1)
def pair(a, b):
    return (a.T*gi*b)[0]
c = sp.Matrix([1, 0, 0, 0, 0])
def Bmat(e):
    cs = gi*c
    return gi - (1 + e)/pair(c, c)*cs*cs.T
def ellmat(e, z):
    M = sp.zeros(5, 5)
    for j in range(5):
        w = sp.zeros(5, 1); w[j] = 1
        M[:, j] = 2*(pair(c, z)*w + pair(z, w)*c - e*pair(w, c)*z)
    return M
def form_neg_def(e, z):
    # B(ell w, w') as a symmetric matrix: Q = ell^T B  (B acts on covectors as a bilinear form via gi-type matrix)
    Q = (ellmat(e, z).T*Bmat(e))
    Q = (Q + Q.T)/2
    ev = Q.eigenvals(multiple=True)
    return all(sp.N(x) < 0 for x in ev), ev
def criterion(e, z):
    a = pair(c, z)
    return bool(a < 0 and 2*(1 - e)*a**2 + e*pair(c, c)*pair(z, z) > 0)

# 1. weight 1
e = sp.Symbol('e')
ep = sp.solve(sp.Eq(1 - e, sp.Rational(2, 3)*(1 - sp.Symbol('x'))), sp.Symbol('x'))[0]
check("trace weight 1: (2/3)(1 - e') = 1 - e gives e' = (3e - 1)/2", sp.simplify(ep - (3*e - 1)/2) == 0)
for ev, want in [(sp.Rational(1, 102400), 'indefinite'), (sp.Rational(1, 4), 'indefinite'),
                 (sp.Rational(1, 3), 'degenerate'), (sp.Rational(1, 2), 'positive'), (sp.Rational(9, 10), 'positive')]:
    epv = (3*ev - 1)/2
    eig = Bmat(epv).eigenvals(multiple=True)
    kind = 'positive' if min(eig) > 0 else ('degenerate' if min(eig) == 0 else 'indefinite')
    check(f"e = {ev}: e' = {epv}, B with e' is {kind} (patched text: {want})", kind == want)

# 2. the range e = 0
z = sp.Matrix([1, 0, 0, 0, 0])            # zeta = dt: <c, zeta> = -1 < 0
check('e = 0, zeta = dt: the stated criterion holds', criterion(0, z))
Q0 = ellmat(0, z).T*Bmat(0)
check('e = 0: B(ell(dt)c, c) = 0, so ell(dt) is not negative definite for B', (c.T*Bmat(0)*ellmat(0, z)*c)[0] == 0)
zs = [sp.Matrix([1, sp.Rational(1, 2), 0, 0, 0]), sp.Matrix([2, 1, 1, 0, 0]), sp.Matrix([1, 3, 0, 0, 0])]
check('e = 0: B(ell(zeta)c, c) = 0 for several zeta', all((c.T*Bmat(0)*ellmat(0, q)*c)[0] == 0 for q in zs))
eC = sp.Rational(1, 102400)
agree = True
for q in [z] + zs + [-q for q in zs] + [sp.Matrix([1, 1, 0, 0, 0]), sp.Matrix([sp.Rational(101, 100), 1, 0, 0, 0])]:
    fn, ev = form_neg_def(eC, q)
    if fn != criterion(eC, q):
        agree = False
        print('     disagreement at', list(q), fn, criterion(eC, q))
check('e = e_C: criterion <=> B-form negative definite on all samples', agree)
print('ALL OK' if ok else 'SOME CHECK FAILED')
