"""Second reader, batch D, unit RR03, finding m1: which coefficients of the Bondi chart depend on what.

Model of 10-bondi.md prop:bondi-chart, built from the text alone, in formal series in s = r^(-1/2):
  g = g0 + u on (v, r, th, phi1, phi2), g0 the Vaidya metric -(1 - mu s^4) dv^2 + 2 dv dr + r^2 gamma, and u with the
  components of eq:bondi-coeffs (u_rr = sum C_k s^k, u_vr = sum B_k s^k, u_vv = sum A_k s^k, u_(r th) = r sum E_k s^k,
  u_(v th) = r sum D_k s^k, u_(th th) = r^2 sum F_k s^k, u_(phi_i phi_i) = r^2 (cos^2, sin^2) sum (G_k, H_k) s^k), k >= 3,
  A_3 = B_3 = C_3 = D_3 = E_3 = 0 (lem:bondi-ell).
  u is "known" to order s^J; its coefficients at s^(J+1), s^(J+2) are kept as free functions: they stand for the
  remainder E_((J+1)/2).  The shift u0 (the text's u-ring) is a generic series sum_{k=2}^{J-2} + free coefficients at
  s^(J-1), s^J (its remainder E_((J-1)/2)).
Then:
  (A) nu from the transport g^{-1}(d v_B, d th_B) = 0, th_B = th + nu, solved order by order (prop:bondi-chart (ii));
  (B) rho from the areal condition r_B^6 cos^2 th_B sin^2 th_B = det q (prop:bondi-chart (iii)), q induced on the
      cross-section in (th_B, phi1, phi2), with X = d/d th_B at fixed (v_B, r);
  (C) W = g^{r_B r_B} / g^{v_B r_B} (prop:bondi-chart (iv)), first with rho generic, then with rho from (B).
Reported: for each coefficient, whether it involves the free "remainder" functions.  The finding says: with rho known
only to s^(J-2) (as eq:bondi-shifts states), W is known only to s^(J-4), because its s^m coefficient contains
2 d_v rho_(m+2); and the repair says nu and rho are in fact known to s^J (remainder s^(J+1)), so W is known to s^(J-2).
Exact symbolic algebra (sympy).  J = 6.
"""
import sys
import sympy as sp

v, th = sp.symbols('v theta', real=True)
mu = sp.Function('mu')(v)
J = 6
PREC = J + 4            # absolute precision of the series below


class L:
    """Laurent series in s: dict k -> coefficient, exact below prec."""
    def __init__(self, d=None, prec=10**6):
        self.prec = prec
        self.d = {k: x for k, x in (d or {}).items() if k < prec and x != 0}

    def low(self):
        return min(self.d) if self.d else self.prec

    def __add__(self, o):
        o = lf(o)
        p = min(self.prec, o.prec)
        d = dict(self.d)
        for k, x in o.d.items():
            d[k] = d.get(k, 0) + x
        return L({k: sp.expand(x) for k, x in d.items()}, p)
    __radd__ = __add__

    def __neg__(self):
        return L({k: -x for k, x in self.d.items()}, self.prec)

    def __sub__(self, o):
        return self + (-lf(o))

    def __rsub__(self, o):
        return lf(o) - self

    def __mul__(self, o):
        o = lf(o)
        p = min(self.low() + o.prec, o.low() + self.prec)
        d = {}
        for a, x in self.d.items():
            for b, y in o.d.items():
                if a + b < p:
                    d[a + b] = d.get(a + b, 0) + x*y
        return L({k: sp.expand(x) for k, x in d.items()}, p)
    __rmul__ = __mul__

    def cut(self, p):
        return L(self.d, min(self.prec, p))

    def dv(self):
        return L({k: sp.diff(x, v) for k, x in self.d.items()}, self.prec)

    def dth(self):
        return L({k: sp.diff(x, th) for k, x in self.d.items()}, self.prec)

    def dr(self):               # d/dr s^k = -(k/2) s^(k+2)
        return L({k + 2: -sp.Rational(k, 2)*x for k, x in self.d.items()}, self.prec + 2)

    def c(self, k):
        assert k < self.prec, (k, self.prec)
        return self.d.get(k, 0)


def lf(o):
    return o if isinstance(o, L) else L({0: sp.sympify(o)})


def inv1(x, p):
    """1/x for x = 1 + O(s), to precision p."""
    e = (x - 1).cut(p)
    assert e.low() >= 1
    out, term = L({0: 1}, p), L({0: 1}, p)
    while True:
        term = (term*(-e)).cut(p)
        if term.low() >= p:
            return out
        out = out + term


def powr(x, a, p):
    """x^a for x = 1 + O(s), binomial series."""
    e = (x - 1).cut(p)
    out, term, n = L({0: 1}, p), L({0: 1}, p), 0
    while True:
        term = (term*e*((a - n)/sp.Integer(n + 1))).cut(p)
        n += 1
        if term.low() >= p:
            return out
        out = out + term


def F(name, k):
    return sp.Function(f'{name}{k}')(v, th)


# ---- u: known to s^J, free (remainder) coefficients at s^(J+1), s^(J+2)
REM = set()
def useries(name, first):
    d = {}
    for k in range(first, J + 3):
        f = F(name, k)
        d[k] = f
        if k > J:
            REM.add(f)
    return L(d, PREC + 4)

A, B, C, D, E = (useries(n, 4) for n in 'ABCDE')      # A_3 = ... = E_3 = 0
Fs, G, H = (useries(n, 3) for n in 'FGH')
# ---- the shift u0: generic to s^(J-2), free coefficients at s^(J-1), s^J
U0 = {}
for k in range(2, J + 1):
    U0[k] = F('w', k)                                    # w_k: coefficients of the text's u-ring
    if k > J - 2:
        REM.add(U0[k])
u0 = L(U0, PREC + 4)

s2, sm2, sm4 = L({2: 1}), L({-2: 1}), L({-4: 1})
cth, sth = sp.cos(th), sp.sin(th)
# covariant metric, rows/columns (v, r, th); orthonormalised th: G^ = Dg G Dg, Dg = diag(1, 1, s^2)
gvv = -1 + L({4: mu}) + A
gvr = 1 + B
grr = C
gvt_hat = D                     # u_(v th) / r
grt_hat = E
gtt_hat = 1 + Fs                # g_(th th) / r^2
Ghat = [[gvv, gvr, gvt_hat], [gvr, grr, grt_hat], [gvt_hat, grt_hat, gtt_hat]]
G0inv = [[0, 1, 0], [1, 1, 0], [0, 0, 1]]               # inverse of [[-1,1,0],[1,0,0],[0,0,1]]
G0 = [[-1, 1, 0], [1, 0, 0], [0, 0, 1]]
delta = [[(Ghat[i][j] - G0[i][j]).cut(PREC + 2) for j in range(3)] for i in range(3)]


def matmul(X, Y):
    return [[sum((lf(X[i][k])*lf(Y[k][j]) for k in range(3)), L({}, 10**6)).cut(PREC + 2) for j in range(3)]
            for i in range(3)]

# Neumann series: Ghat^-1 = sum_n (-G0inv delta)^n G0inv
Mneg = [[-x for x in row] for row in matmul(G0inv, delta)]
Ginv_hat = [[lf(x).cut(PREC + 2) for x in row] for row in G0inv]
term = [[lf(x) for x in row] for row in G0inv]
for n in range(1, PREC + 2):
    term = matmul(Mneg, term)
    if all(x.low() >= PREC + 2 for row in term for x in row):
        break
    Ginv_hat = [[Ginv_hat[i][j] + term[i][j] for j in range(3)] for i in range(3)]
# back to coordinates: g^{ab} = Dg Ghat^{-1} Dg
Dg = [1, 1, L({2: 1})]
ginv = [[(lf(Dg[i])*Ginv_hat[i][j]*lf(Dg[j])).cut(PREC + 2) for j in range(3)] for i in range(3)]
print('orders of g^{ab}: vv', ginv[0][0].low(), ' vr', ginv[0][1].low(), ' rr', ginv[1][1].low(),
      ' v th', ginv[0][2].low(), ' r th', ginv[1][2].low(), ' th th', ginv[2][2].low())
sys.stdout.flush()


def form(a, b):
    return sum((ginv[i][j]*a[i]*b[j] for i in range(3) for j in range(3)), L({}, 10**6))


def has_rem(x):
    return bool(sp.sympify(x).atoms(sp.Function) & REM)


def grad(f):                    # (d_v, d_r, d_th)
    return [f.dv(), f.dr(), f.dth()]

dvB = [1 + u0.dv(), u0.dr(), u0.dth()]

# ---- (A) nu from g^{-1}(dv_B, dth_B) = 0
NU = {k: sp.Function(f'nu{k}')(v, th) for k in range(1, J + 2)}
nu = L(dict(NU), J + 2)
dthB = [nu.dv(), nu.dr(), 1 + nu.dth()]
eqA = form(dvB, dthB)
solnu = {}
for m in range(3, J + 4):       # nu_k enters at s^(k+2) through g^{vr} d_r nu
    k = m - 2
    e = sp.expand(sp.sympify(eqA.c(m)).subs(solnu).doit())
    sol = sp.solve(e, NU[k])
    assert len(sol) == 1, (m, e)
    solnu[NU[k]] = sp.expand(sol[0])
for k in range(1, J + 2):
    print(f'(A) nu_{k}: involves remainder coefficients: {has_rem(solnu[NU[k]])}',
          '(= 0)' if solnu[NU[k]] == 0 else '')
nu4_text = -E.c(4)/2 - sp.diff(-C.c(4)/2, th)/2          # with u0_2 = -C_4/2 the text has nu_4 = -E_4/2 - d_th C_4/4
print('(A) nu_4 + E_4/2 - d_th(u0_2)/2 =', sp.simplify(solnu[NU[4]] + E.c(4)/2 - sp.diff(U0[2], th)/2),
      ' (text: -4 nu_4 = 2 E_4 - 2 d_th u0_2)')
sys.stdout.flush()

# ---- (B) rho from the areal condition
nus = L({k: solnu[NU[k]] for k in range(1, J + 2)}, J + 2)
Dl = ((1 + u0.dv())*(1 + nus.dth()) - u0.dth()*nus.dv()).cut(J + 2)
iDl = inv1(Dl, J + 2)
a = ((1 + u0.dv())*iDl).cut(J + 2)
b = (-u0.dth()*iDl).cut(J + 2)
# q_(thB thB)/r^2 = a^2 (1 + F) + 2 a b (u_(v th)/r) s^2 + b^2 g_vv s^4
qtt = (a*a*gtt_hat + 2*a*b*gvt_hat*s2 + b*b*gvv*L({4: 1})).cut(J + 2)
q11 = 1 + G
q22 = 1 + H
# cos^2 th_B sin^2 th_B / (cos^2 th sin^2 th), th_B = th + nu, nu = O(s^4)
cn = 1 - nus*nus*sp.Rational(1, 2)
sn_ = nus
cB = (cn*cth - sn_*sth).cut(J + 2)
sB = (sn_*cth + cn*sth).cut(J + 2)
ratio = (cB*cB*sB*sB*(1/(cth**2*sth**2))).cut(J + 2)
Q = (qtt*q11*q22*inv1(ratio, J + 2)).cut(J + 2)
rho_s = (powr(Q, sp.Rational(1, 6), J + 2) - 1).cut(J + 2)
for k in range(1, J + 2):
    print(f'(B) rho_{k}: involves remainder coefficients: {has_rem(rho_s.c(k))}', '(= 0)' if rho_s.c(k) == 0 else '')
rho4_text = (Fs.c(4) + G.c(4) + H.c(4))/6 - sp.diff(solnu[NU[4]]*sth*cth, th)/(sth*cth)/3
print('(B) rho_4 - [(F_4 + G_4 + H_4)/6 - div(nu_4)/3] =', sp.simplify(rho_s.c(4) - rho4_text))
sys.stdout.flush()

# ---- (C) W = g^{rB rB}/g^{vB rB}, r_B = r (1 + rho)
def W_of(rho, p):
    rB = (sm2*(1 + rho))
    drB = [rB.dv(), rB.dr(), rB.dth()]
    grr_B = form(drB, drB).cut(p)
    gvr_B = form(dvB, drB).cut(p)
    return (grr_B*inv1(gvr_B, p)).cut(p)

RHO = {k: sp.Function(f'rho{k}')(v, th) for k in range(4, J + 3)}
Wg = W_of(L(dict(RHO), J + 3), J)
for m in range(1, J):
    cm = sp.expand(Wg.c(m))
    deps = sorted(k for k in RHO if cm.has(sp.diff(RHO[k], v)))
    d2 = sp.diff(cm, sp.diff(RHO[m + 2], v)) if (m + 2) in RHO else None
    print(f'(C) W, generic rho: s^{m} coefficient contains d_v rho_k for k = {deps};'
          f' coefficient of d_v rho_{m + 2}: {sp.simplify(d2) if d2 is not None else "-"}')
Wr = W_of(rho_s, J)
for m in range(1, J):
    print(f'(C) W with rho from (B): s^{m} coefficient involves remainder coefficients: {has_rem(Wr.c(m))}')
print('done')
