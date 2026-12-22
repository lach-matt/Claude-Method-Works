"""W-NS04 c02: the retraction and Hadamard split F = f_- + g*lhat used in the second form (B).

Part A (exact, sympy): a model with an explicit flow, lhat = u*exp(w), V = exp(-w) d_u (V lhat = 1).
  pi(p) = exp(-lhat(p) V) p lies on {lhat = 0}; F - F o pi = lhat * int_0^1 (V F)(exp(-s lhat V) p) ds exactly;
  with theta = psi(lhat/eta): F = theta*(F o pi) + [theta*int + (1 - theta)*F/lhat]*lhat identically.
Part B (mpmath, 25 digits, RK4 and Simpson): the construction of the text, V = grad(lhat)/|grad(lhat)|^2, for
  lhat = x^2 + 2y^2 - 1 + 0.3xy, and F = -(y - 0.1)^2 + 3*lhat: F <= 0 on Char, F > 0 off Char nearby
  (the first form fails on every neighbourhood of Char at y = 0.1); f_- = F o pi <= 0; Hadamard holds.
Controls: (C1) lhat = (x^2 + 2y^2 - 1)^2, dlhat = 0 on Char: with F = x^2 + 2y^2 - 1 (zero on Char) no bounded g
  gives F - g*lhat <= 0 near Char; (C2) a point of Char with F > 0 gives f_- > 0 there.
"""
import sympy as sp
import mpmath as mp

res = []
def chk(name, cond):
    res.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

# ---------------- Part A: exact
u, w, s, eta = sp.symbols('u w s eta', real=True)
lh = u * sp.exp(w)
Vop = lambda e: sp.exp(-w) * sp.diff(e, u)
chk('A1 V lhat = 1', sp.simplify(Vop(lh)) == 1)
F = -(w ** 2 + 1) / 2 + u * sp.cos(w) + u ** 2 * sp.exp(w)
# flow of V: (u, w) -> (u + t exp(-w), w); pi(p) = flow at t = -lhat(p)
flow = lambda t: {u: u + t * sp.exp(-w)}
pi_u = sp.simplify((u + (-lh) * sp.exp(-w)))
chk('A2 pi(p) lies on Char: lhat(pi(p)) = 0', sp.simplify(lh.subs(u, pi_u)) == 0)
Fpi = F.subs(u, pi_u)
VF = Vop(F)
integrand = VF.subs(u, u + (-s * lh) * sp.exp(-w))
gh = sp.simplify(sp.integrate(integrand, (s, 0, 1)))
chk('A3 Hadamard: F - F o pi = lhat * int_0^1 (VF)(exp(-s lhat V)p) ds', sp.simplify(F - Fpi - lh * gh) == 0)
chk('A4 f_- = F o pi <= 0 (it is -(w^2+1)/2)', sp.simplify(Fpi + (w ** 2 + 1) / 2) == 0)
th = sp.Function('theta')(u, w)
gt = th * gh + (1 - th) * F / lh
chk('A5 F = theta*(F o pi) + gtilde*lhat identically (any cut-off theta)', sp.simplify(th * Fpi + gt * lh - F) == 0)
# first form fails: F > 0 at u = 1, w = 0 (off Char)
chk('A6 the first form fails off Char: F(1, 0) > 0', F.subs({u: 1, w: 0}) > 0)

# ---------------- Part B: the gradient construction, numerically
mp.mp.dps = 25
def lhat(x, y): return x ** 2 + 2 * y ** 2 - 1 + mp.mpf('0.3') * x * y
def grad(x, y): return (2 * x + mp.mpf('0.3') * y, 4 * y + mp.mpf('0.3') * x)
def V(x, y):
    gx, gy = grad(x, y); n2 = gx ** 2 + gy ** 2
    return (gx / n2, gy / n2)
def FF(x, y):
    L = lhat(x, y); return -(y - mp.mpf('0.1')) ** 2 + 3 * L
def VF(x, y):
    h = mp.mpf('1e-12')
    vx, vy = V(x, y)
    return (FF(x + h * vx, y + h * vy) - FF(x - h * vx, y - h * vy)) / (2 * h)
def flow(p, t, n=400):
    # classical RK4 for the flow of V over time t (either sign)
    x, y = p; h = mp.mpf(t) / n
    for _ in range(n):
        k1 = V(x, y); k2 = V(x + h * k1[0] / 2, y + h * k1[1] / 2)
        k3 = V(x + h * k2[0] / 2, y + h * k2[1] / 2); k4 = V(x + h * k3[0], y + h * k3[1])
        x += h * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += h * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
    return (x, y)
def simpson(fun, n=40):
    hh = mp.mpf(1) / n
    return hh / 3 * sum((1 if i in (0, n) else (4 if i % 2 else 2)) * fun(i * hh) for i in range(n + 1))
pts = [(mp.mpf('1.05'), mp.mpf('0.1')), (mp.mpf('0.2'), mp.mpf('0.66')), (mp.mpf('-0.93'), mp.mpf('-0.2'))]
ok_char = ok_had = ok_sign = True
for p in pts:
    L = lhat(*p)
    q = flow(p, -L)
    ok_char &= abs(lhat(*q)) < mp.mpf('1e-12')
    integ = simpson(lambda sv: VF(*flow(p, -sv * L, 100)))
    ok_had &= abs(FF(*p) - FF(*q) - L * integ) < mp.mpf('1e-8')
    ok_sign &= FF(*q) <= 0
    print('   p =', [mp.nstr(c, 6) for c in p], ' lhat =', mp.nstr(L, 6), ' F(p) =', mp.nstr(FF(*p), 6),
          ' F(pi p) =', mp.nstr(FF(*q), 8))
chk('B1 pi(p) lies on Char (|lhat| < 1e-12) at three points with |lhat| < 0.2', ok_char)
chk('B2 Hadamard formula along the gradient flow (to 1e-8)', ok_had)
chk('B3 f_- = F o pi <= 0 at those points', ok_sign)
xs = mp.findroot(lambda x: lhat(x, mp.mpf('0.1')) - mp.mpf('1e-6'), 1)
chk('B4 the first form fails on every neighbourhood: F > 0 at lhat = 0.154 and at lhat = 1e-6 (y = 0.1)',
    FF(*pts[0]) > 0 and FF(xs, mp.mpf('0.1')) > 0)

# ---------------- Controls
# C1: degenerate lhat; F vanishes on Char but F/lhat is unbounded; any bounded G leaves F - G*lhat > 0 nearby
ok = True
for G in (10, 10 ** 3, 10 ** 6):
    d = mp.mpf(1) / (2 * G)        # a point with x^2 + 2y^2 - 1 = d > 0
    Fv = d; lh2 = d ** 2
    ok &= (Fv - G * lh2) > 0
chk('C1 control: dlhat = 0 on Char -> no bounded g with F - g*lhat <= 0 near Char (G = 10, 1e3, 1e6)', ok)
# C2: F > 0 at a point of Char -> f_- > 0
def F2(x, y): return mp.mpf('0.25') + lhat(x, y)
q = flow(pts[0], -lhat(*pts[0]))
chk('C2 control: F > 0 on Char gives f_- = F o pi > 0 (second form fails)', F2(*q) > 0)
n_fail = sum(1 for _, okk in res if not okk)
print(f'{len(res) - n_fail} PASS, {n_fail} FAIL')
raise SystemExit(1 if n_fail else 0)
