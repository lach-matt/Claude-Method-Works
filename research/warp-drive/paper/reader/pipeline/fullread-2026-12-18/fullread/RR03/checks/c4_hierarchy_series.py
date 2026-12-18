# RR03 independent check of prop:hierarchy-scri (10-bondi.md 650-734) with the FULL nonlinear Ricci tensor of the
# Bondi form eq:bondi-form, computed in exact truncated-Laurent-series arithmetic in s = r^(-1/2) with tracked
# precision (every coefficient reported below s^prec is exact; nothing is truncated silently).
# Coefficients are sympy functions of (v, th).  Inverse metric: the stated one (verified exact in c1).
#   Part A: beta, U general from s^1, P1, P2 general from s^3, W - 1 general from s^1: R_rr to s^10, R_rth to s^6.
#   Part B: beta = b6 s^6 (+ b7 s^7), U = u5 s^5 + u6 s^6 (+ u7 s^7), W - 1 general from s^1, P general from s^3:
#           R_vr to s^7, R_AB to s^2 (coordinate), R_vv to s^6.
import sympy as sp
import sys

v, th = sp.symbols('v theta', real=True)
c, sn = sp.cos(th), sp.sin(th)
INF = 10**6


class S:
    """Truncated Laurent series in s: sum c_k s^k + O(s^prec)."""
    def __init__(self, d=None, prec=INF):
        self.d = {k: x for k, x in (d or {}).items() if k < prec and x != 0}
        self.prec = prec

    def low(self):
        return min(self.d) if self.d else self.prec

    def __add__(self, o):
        o = lift(o)
        p = min(self.prec, o.prec)
        d = dict(self.d)
        for k, x in o.d.items():
            d[k] = d.get(k, 0) + x
        return S({k: sp.expand(x) for k, x in d.items()}, p)
    __radd__ = __add__

    def __neg__(self):
        return S({k: -x for k, x in self.d.items()}, self.prec)

    def __sub__(self, o):
        return self + (-lift(o))

    def __rsub__(self, o):
        return lift(o) - self

    def __mul__(self, o):
        o = lift(o)
        p = min(self.low() + o.prec, o.low() + self.prec)
        d = {}
        for k1, x1 in self.d.items():
            for k2, x2 in o.d.items():
                k = k1 + k2
                if k < p:
                    d[k] = d.get(k, 0) + x1*x2
        return S({k: sp.expand(x) for k, x in d.items()}, p)
    __rmul__ = __mul__

    def dv(self):
        return S({k: sp.diff(x, v) for k, x in self.d.items()}, self.prec)

    def dth(self):
        return S({k: sp.diff(x, th) for k, x in self.d.items()}, self.prec)

    def dr(self):   # d/dr s^k = -(k/2) s^(k+2)
        return S({k + 2: -sp.Rational(k, 2)*x for k, x in self.d.items()}, self.prec + 2)

    def coef(self, k):
        assert k < self.prec, f'coefficient s^{k} not determined (prec {self.prec})'
        return self.d.get(k, 0)


def lift(o):
    return o if isinstance(o, S) else S({0: sp.sympify(o)})


def sexp(x, prec):
    """exp of a series x with x.low() >= 1, to precision prec."""
    assert x.low() >= 1
    out = S({0: 1}, prec)
    term = S({0: 1}, prec)
    n = 1
    while True:
        term = term*x*sp.Rational(1, n)
        term = S(term.d, min(term.prec, prec))
        if term.low() >= prec:
            break
        out = out + term
        n += 1
    return S(out.d, min(out.prec, prec))


def series(name, k0, k1, prec):
    return S({k: sp.Function(f'{name}{k}')(v, th) for k in range(k0, k1 + 1)}, prec)


def ricci(beta, W, U, P1, P2, PREC):
    # coordinates 0 v, 1 r, 2 th, 3 phi1, 4 phi2 ; r = s^-2
    r2 = S({-4: 1})
    e2b, em2b = sexp(2*beta, PREC), sexp(-2*beta, PREC)
    Sf, Si = sexp(-2*(P1 + P2), PREC), sexp(2*(P1 + P2), PREC)
    e2p1, em2p1 = sexp(2*P1, PREC), sexp(-2*P1, PREC)
    e2p2, em2p2 = sexp(2*P2, PREC), sexp(-2*P2, PREC)
    Z = S({}, INF)
    g = [[Z]*5 for _ in range(5)]
    g[0][0] = -e2b*W + r2*Sf*U*U
    g[0][1] = g[1][0] = e2b
    g[0][2] = g[2][0] = -r2*Sf*U
    g[2][2] = r2*Sf
    g[3][3] = r2*e2p1*(c**2)
    g[4][4] = r2*e2p2*(sn**2)
    gi = [[Z]*5 for _ in range(5)]
    s4 = S({4: 1})
    gi[0][1] = gi[1][0] = em2b
    gi[1][1] = em2b*W
    gi[1][2] = gi[2][1] = em2b*U
    gi[2][2] = s4*Si
    gi[3][3] = s4*em2p1*(1/c**2)
    gi[4][4] = s4*em2p2*(1/sn**2)

    def d(x, a):
        return [x.dv, x.dr, x.dth, lambda: S({}, INF), lambda: S({}, INF)][a]()
    dg = [[[d(g[i][j], a) for a in range(5)] for j in range(5)] for i in range(5)]
    Gam = [[[None]*5 for _ in range(5)] for _ in range(5)]
    for a in range(5):
        for b in range(5):
            for cc in range(b, 5):
                t = S({}, INF)
                for dd in range(5):
                    if not gi[a][dd].d and gi[a][dd].prec == INF:
                        continue
                    t = t + gi[a][dd]*(dg[dd][cc][b] + dg[dd][b][cc] - dg[b][cc][dd])
                Gam[a][b][cc] = Gam[a][cc][b] = t*sp.Rational(1, 2)

    def ric(a, b):
        e = S({}, INF)
        for cc in range(5):
            e = e + d(Gam[cc][a][b], cc) - d(Gam[cc][a][cc], b)
            for dd in range(5):
                e = e + Gam[cc][cc][dd]*Gam[dd][a][b] - Gam[cc][b][dd]*Gam[dd][a][cc]
        return e
    return ric


def simp(x):
    return sp.simplify(sp.expand_trig(sp.simplify(x)))


div = lambda f: sp.diff(f*sn*c, th)/(sn*c)
out = []
def say(*a):
    s = ' '.join(str(x) for x in a)
    print(s); out.append(s); sys.stdout.flush()

# ------------------------------- Part A -------------------------------
PREC = 16
beta = series('b', 1, 7, PREC)
U = series('u', 1, 7, PREC)
W = S({0: 1}, PREC) + series('w', 1, 7, PREC)
P1 = series('p', 3, 7, PREC)
P2 = series('q', 3, 7, PREC)
ric = ricci(beta, W, U, P1, P2, PREC)
Rrr = ric(1, 1)
Rrt = ric(1, 2)
say('Part A: R_rr prec', Rrr.prec, ' R_rth prec', Rrt.prec)
b = {k: sp.Function(f'b{k}')(v, th) for k in range(1, 8)}
u = {k: sp.Function(f'u{k}')(v, th) for k in range(1, 8)}
p, q, a1, a2 = [sp.Function(n)(v, th) for n in ('p3', 'q3', 'p4', 'q4')]
for k in range(Rrr.low(), 11):
    say(f'  R_rr s^{k}:', sp.factor(Rrr.coef(k)))
for k in range(Rrt.low(), 7):
    say(f'  R_rth s^{k}:', sp.factor(Rrt.coef(k)))
# stated orders: (0) R_rr s^5, s^6 -> b1 = b2 = 0 ; R_rth s^1, s^2 -> u1 = u2 = 0
sol = {}
sol[b[1]] = sp.solve(Rrr.coef(5), b[1])[0]
sol[b[2]] = sp.solve(Rrr.coef(6).subs(sol), b[2])[0]
sol[u[1]] = sp.solve(Rrt.coef(1).subs(sol).doit(), u[1])[0]
sol[u[2]] = sp.solve(Rrt.coef(2).subs(sol).doit(), u[2])[0]
say('(0): b1, b2, u1, u2 =', [sol[x] for x in (b[1], b[2], u[1], u[2])])
for k in (7, 8, 9, 10):
    e = sp.expand(Rrr.coef(k).subs(sol).doit())
    sol[b[k - 4]] = sp.solve(e, b[k - 4])[0]
say('(i): b3..b6 =', [sp.factor(sol[b[k]]) for k in (3, 4, 5, 6)],
    '; b6 + (p^2+pq+q^2)/4 =', simp(sol[b[6]] + (p**2 + p*q + q**2)/4))
for k in (3, 4, 5, 6):
    e = sp.expand(Rrt.coef(k).subs(sol).doit())
    sol[u[k]] = simp(sp.solve(e, u[k])[0])
u5s = sp.Rational(12, 5)*(p + q)*sp.tan(th) - (8*p + 16*q)/(5*sp.sin(2*th)) - sp.Rational(4, 5)*sp.diff(p + q, th)
u6s = 4*(a1 + a2)*sp.tan(th) - (8*a1 + 16*a2)/(3*sp.sin(2*th)) - sp.Rational(4, 3)*sp.diff(a1 + a2, th)
say('(ii): u3, u4 =', sol[u[3]], sol[u[4]])
say('      u5 - stated =', simp(sol[u[5]] - u5s), ' ; u6 - stated =', simp(sol[u[6]] - u6s))
# the displayed s^5, s^6 coefficients of R_rth (lines 695-696)
c5s = sp.Rational(15, 8)*u[5] + sp.Rational(3, 2)*(sp.diff(p + q, th) - sp.tan(th)*(2*p + q) + sp.cot(th)*(p + 2*q))
c6s = sp.Rational(3, 2)*u[6] + 2*(sp.diff(a1 + a2, th) - sp.tan(th)*(2*a1 + a2) + sp.cot(th)*(a1 + 2*a2))
s0 = {k: x for k, x in sol.items() if k not in (u[5], u[6])}
say('      R_rth s^5 - displayed =', simp(Rrt.coef(5).subs(s0).doit() - c5s),
    ' ; s^6 - displayed =', simp(Rrt.coef(6).subs(s0).doit() - c6s))

# ------------------------------- Part B -------------------------------
PREC = 14
b6, b7 = sp.Function('b6')(v, th), sp.Function('b7')(v, th)
u5, u6, u7 = [sp.Function(n)(v, th) for n in ('u5', 'u6', 'u7')]
beta = S({6: b6, 7: b7}, PREC)
U = S({5: u5, 6: u6, 7: u7}, PREC)
W = S({0: 1}, PREC) + series('w', 1, 7, PREC)
P1 = series('p', 3, 7, PREC)
P2 = series('q', 3, 7, PREC)
ric = ricci(beta, W, U, P1, P2, PREC)
w = {k: sp.Function(f'w{k}')(v, th) for k in range(1, 8)}
Rvr = ric(0, 1)
say('Part B: R_vr prec', Rvr.prec)
for k in range(Rvr.low(), 8):
    say(f'  R_vr s^{k}:', sp.factor(Rvr.coef(k)))
solW = {}
solW[w[1]] = sp.solve(Rvr.coef(5), w[1])[0]
solW[w[2]] = sp.solve(sp.expand(Rvr.coef(6).subs(solW).doit()), w[2])[0]
solW[w[3]] = simp(sp.solve(sp.expand(Rvr.coef(7).subs(solW).doit()), w[3])[0])
say('(iii): w1, w2 =', solW[w[1]], solW[w[2]], '; w3 + (2/3) div u5 =', simp(solW[w[3]] + sp.Rational(2, 3)*div(u5)))
for (A, B, fac) in [(2, 2, 1), (3, 3, c**2), (4, 4, sn**2), (2, 3, 1), (2, 4, 1), (3, 4, 1)]:
    RA = ric(A, B)
    say(f'(iv): R_{A}{B} prec {RA.prec}:', {k: simp(RA.coef(k).subs(solW).doit()) for k in range(RA.low(), 3)})
Rvv = ric(0, 0)
say('(v): R_vv prec', Rvv.prec)
for k in range(Rvv.low(), 7):
    say(f'  R_vv s^{k}:', sp.factor(sp.expand(Rvv.coef(k).subs(solW).doit())))
law = (sp.Rational(4, 3)*(sp.diff(p, v)**2 + sp.diff(p, v)*sp.diff(q, v) + sp.diff(q, v)**2)
       + sp.Rational(2, 3)*div(sp.diff(u6, v)))
e6 = sp.expand(Rvv.coef(6).subs(solW).doit())
dvw4 = sp.solve(e6, sp.diff(w[4], v))[0]
say('(v): d_v M - right side of eq:bondi-law-div (M = -w4) =', simp(-dvw4 - law))
e5 = sp.expand(Rvv.coef(5).subs(solW).doit())
say('(v): R_vv s^5 after (iii) =', simp(e5))
# displayed form of R_vv s^5 and s^6 (lines 729-730) before (iii)
d5 = -(sp.Rational(3, 2)*sp.diff(w[3], v) + div(sp.diff(u5, v)))
d6 = -(sp.Rational(3, 2)*sp.diff(w[4], v) + 2*(sp.diff(p, v)**2 + sp.diff(p, v)*sp.diff(q, v) + sp.diff(q, v)**2)
       + div(sp.diff(u6, v)))
s12 = {w[1]: 0, w[2]: 0}
say('     R_vv s^5 - displayed =', simp(sp.expand(Rvv.coef(5).subs(s12).doit()) - d5),
    '; s^6 - displayed =', simp(sp.expand(Rvv.coef(6).subs(s12).doit()) - d6))
