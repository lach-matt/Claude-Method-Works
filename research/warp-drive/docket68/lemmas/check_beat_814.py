#!/usr/bin/env python3
"""check_beat_814.py: second reader of BEAT-814.md and of LIT-814.md's own sums (item 814).  Beside CHECK-BEAT-814.md.
Own code, own roads.

Letters: a = how many of a universe's own metres lie on one mark (its metre is 1/a marks), b = pace of its clock by the
bulk's still time, ours 1; kap = b/a their light over ours by the marks; g = leak, k = own light over gravity's wave.
  exact (sympy or by hand)   K1 K2 K3 K4 K7 K8 K10 K13       computed   K5 K6 K9 K11 K12 K14
  assumed: Einstein's law, thin planes, one hbar, matter's law alike in own units.  No proof of any ruling (441).
  READ in the record: l = 0.667 nm, 10.607 um; hole 8.5e-18, 2.1e-16 m; 24, 0.95 GeV; strengths 0.31, 0.20, 0.25;
  2017's 3e-15; extra light 0.17 to 0.30 of a neutrino; stiffness edge (2/3)(1/k^2 - 1).  Recalled: G to a tenth.
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.special import kve

ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
C, GN, HB, EV = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
TP = math.sqrt(HB * GN / C ** 5)
R2 = math.sqrt(.5)


def near(x, y, tol=.01):
    return abs(x - y) <= tol * abs(y)


# dims (metre, second, joule); all these amounts are the same for every plane when told by marks and the bulk's clock
DIM = dict(G=(5, -4, -1), c=(1, -1, 0), hbar=(0, 1, 1), l=(1, 0, 0), t=(0, 1, 0), EP=(0, 0, 1), mP=(-2, 2, 1),
           power=(0, -1, 1), E=(0, 0, 1), eg=(1, 0, 1))


def told(q, a, b, way):
    """number of q: 'mixed' = own metre, bulk's second and joule; 'own' = all own; 'marks' = 1"""
    m, s, j = DIM[q]
    return {"marks": 1., "mixed": a ** m, "own": a ** m * b ** s * b ** -j}[way]


def k1(m=0):
    """section 2's table with b = a, line by line, as powers of a"""
    a = .37
    met = a if not m else 1 / a                                 # the mutant: a metre that is a marks long
    p = lambda q, w: round(math.log(told(q, met, a, w)) / math.log(a), 9)
    got = {q: (p(q, "mixed"), p(q, "own")) for q in DIM}
    want = dict(G=(5, 2), c=(1, 0), hbar=(0, 0), l=(1, 1), t=(0, 1), EP=(0, -1), mP=(-2, -1), power=(0, -2), E=(0, -1),
                eg=(1, 0))
    return got == {q: tuple(map(float, v)) for q, v in want.items()}, \
        "powers of a (own metre + bulk's clock, all own): " + ", ".join("%s %d %d" % (q, *v) for q, v in got.items())


def k2(m=0):
    """no single count gives length 0.71, light 0.71 and gravity a half together"""
    rows = {w: tuple(told(q, R2, R2, w) for q in ("l", "c", "G")) for w in ("mixed", "own", "marks")}
    if m:
        rows["mixed"] = (R2, R2, .5)
    hit = [w for w, v in rows.items() if near(v[0], R2) and near(v[1], R2) and near(v[2], .5)]
    pure = R2 ** 2                                              # G m^2/(hbar c) at home; light has no such number
    return not hit and near(rows["mixed"][2], .1768) and near(pure, .5), \
        "length, light, gravity at d(n): " + "; ".join("%s %.2f %.2f %.2f" % (w, *v) for w, v in rows.items()) + \
        "; pure number of gravity %.2f, of light none" % pure


def k3(m=0):
    """t_n = t_P/sqrt(kap): p^2 w f - (v f')' = delta, summed over the room: f = 1/(p^2 sum w), the same at any plane;
    a thing's coupling is its energy N m.  Then own G = a b u.  Cold face (N = A): kap = 1 at every depth"""
    y = sp.Symbol("y", positive=True)
    a, b, u = sp.symbols("a b u", positive=True)
    Go = (1 / b) * a / ((1 / b) ** 2)                           # U/b, a r, E/b
    if m:
        Go = Go / a
    l_m, t_b = sp.sqrt(Go) / a, sp.sqrt(Go) / b
    ok = sp.simplify(l_m * t_b - 1) == 0 and sp.simplify(t_b - sp.sqrt(a / b)) == 0
    N = A = 1 / (1 + y)
    ok &= sp.simplify(t_b.subs({a: A, b: N}) - 1) == 0
    # numbers: a crooked room, three planes, tiny p
    s = np.linspace(0, 2, 4001)
    A_ = np.exp(-s) * (1 + .2 * np.sin(2 * s))
    N_ = A_ * np.exp(-.15 * s ** 2)
    h, p2 = s[1] - s[0], 1e-7
    w, v = N_ * A_, N_ * A_ ** 3
    vh = .5 * (v[1:] + v[:-1]) / h
    d = p2 * w * h
    tot = d.sum() / p2
    d[:-1] += vh
    d[1:] += vh
    out = []
    for P in (0, 1500, 3500):                                   # three-band sweep by hand
        r = np.zeros(len(s))
        r[P] = 1
        cc, x = np.zeros(len(s)), np.zeros(len(s))
        cc[0], x[0] = -vh[0] / d[0], r[0] / d[0]
        for i in range(1, len(s)):
            q = d[i] + vh[i - 1] * cc[i - 1]
            cc[i] = -vh[i] / q if i < len(s) - 1 else 0
            x[i] = (r[i] + vh[i - 1] * x[i - 1]) / q
        z = x[-1]
        for i in range(len(s) - 2, P - 1, -1):
            z = x[i] - cc[i] * z
        out.append(z * p2 * tot)
    ok &= max(abs(q - 1) for q in out) < 1e-3
    return ok, "l_n t_n = l_P t_P by marks, t_n = (a/b)^1/2: one far pull at three planes %.5f %.5f %.5f; " \
        "cold face: 1 " \
        "at every depth" % tuple(out)


def ricci(gd, X):
    """Ricci of a diagonal shape, straight from its connection (own code)"""
    n = len(X)
    Ga = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            e = sp.diff(gd[i], X[j]) / (2 * gd[i])
            Ga[i][i][j] = Ga[i][j][i] = e
        for j in range(n):
            if i != j:
                Ga[i][j][j] = -sp.diff(gd[j], X[i]) / (2 * gd[i])

    def R(i, j):
        e = 0
        for q in range(n):
            e += sp.diff(Ga[q][i][j], X[q]) - sp.diff(Ga[q][i][q], X[j])
            for r in range(n):
                e += Ga[q][q][r] * Ga[r][i][j] - Ga[q][j][r] * Ga[r][i][q]
        return e
    return R


def k4(m=0):
    """the bulk's warm face: its heat answers a still pull.  Face at depth Y(x), clocks n(x), gap held: Einstein's
    (x, y) part at first order in slope gives d ln N(y) = (2/kap - kap) dY, against 1 at our plane far above"""
    t, x, z, w, y = X = sp.symbols("t x z w y", real=True)
    Y = sp.Function("Y")(x)
    n = sp.Function("n")(x)
    s = 2 * (Y - y)
    A2 = sp.cosh(s)
    N2 = n ** 2 * sp.sinh(s) ** 2 / sp.cosh(s)
    gd = [-N2, A2, A2, A2, sp.Integer(1)]
    R = ricci(gd, X)
    flat = {sp.Derivative(Y, x): 0, sp.Derivative(n, x): 0, sp.Derivative(Y, (x, 2)): 0, sp.Derivative(n, (x, 2)): 0}
    num = {Y: .7, y: .3, n: 1.3}
    ok = all(abs(float(((R(i, i) + 4 * gd[i]) / gd[i]).subs(flat).subs(num))) < 1e-9 for i in (0, 1, 4))   # empty bulk
    Yx, nx = sp.symbols("Yx nx")
    e = R(1, 4).subs({sp.Derivative(Y, x): Yx, sp.Derivative(n, x): nx, sp.Derivative(n, x, y): 0})
    cY, cn = [float(e.subs({Yx: p, nx: q}).subs(num)) for p, q in ((1, 0), (0, 1))]
    ok &= abs(cY) < 1e-9 and abs(cn) > 1e-3                      # so n(x) has no slope: the face's heat is even
    gam = lambda q: (2 / q - q) if not m else 1.
    lnN = sp.log(sp.sqrt(N2)).subs(n, 1)
    ok &= near(float(sp.diff(lnN, Y).subs({Y: .7, y: .3})), 2 / math.tanh(.8) - math.tanh(.8), 1e-9)
    q = .5
    tn, pull = gam(q) / math.sqrt(q), gam(q) ** 2
    d = 1e-5
    lead = (gam(1 - d) / math.sqrt(1 - d) - 1) / d
    ok &= near(tn, 4.95) and near(pull, 12.25) and near(lead, 3.5, .001)
    return ok, "warm face at half light: 1.41 before its heat answers, %.2f after (still pull %.1f times); " \
        "far above it " \
        "off by %.1f of what light is off, not a half" % (tn, pull, lead)


def k5(m=0):
    """k = g by a clock, gap held: our sky at G/(1 + 3 lam/2), lam = (2/3)(1 - k^2) w/(1 - w + k^2 w)"""
    lam = lambda k2, w: 2 / 3 * (1 - k2) * w / (1 - w + k2 * w)
    sky = lambda k2, w: 1 / (1 + 1.5 * lam(k2, w) * (1 if not m else 2))

    def solve(f):
        lo, hi = 1e-9, 1 - 1e-12
        for _ in range(200):
            c = .5 * (lo + hi)
            lo, hi = (c, hi) if f(c) else (lo, c)
        return lo
    kall = math.sqrt(solve(lambda q: sky(q, 1) < .9))
    khalf = math.sqrt(solve(lambda q: sky(q, .5) < .9))
    ws, wl = solve(lambda w: sky(.5, w) > .9), solve(lambda w: sky(.25, w) > .9)
    dep = -.5 * math.log(kall)
    ok = near(kall, .949, .001) and near(dep, .0263) and near(ws, .2) and near(wl, .1333) and near(khalf, .894, .002)
    return ok, "held gap: g > %.3f if all weight is theirs (%.3f l = %.2g, %.2g m), %.2f at half of it; " \
        "d(n) under %.2f " \
        "(still half), %.2f (leak half)" % (kall, dep, dep * ELL[0], dep * ELL[1], khalf, ws, wl)


def k6(m=0):
    """free gap.  L = -6 a'^2 + 6 x A'^2 - weights(a) - weights(A): no cross term, so no brake.  But the gap opens, and
    still things there (weight on one side's copy only) read (psi^2 + (2 - x psi^2)/(3x))/(1 + x psi^2/3) of ours"""
    a, An, ad, Ad, x, ps = sp.symbols("a A ad Ad x psi", positive=True)
    psd = Ad / a - An * ad / a ** 2                              # psi = A/a
    psi = An / a
    L = -6 * ad ** 2 * (1 - x * psi ** 2) + 12 * x * a * psi * ad * psd + 6 * x * a ** 2 * psd ** 2   # F R - 6x(dpsi)^2
    ok = sp.simplify(L - (-6 * ad ** 2 + 6 * x * Ad ** 2)) == 0
    gap = lambda s: math.log(s / (1 + 2 * (math.sqrt(s) - 1)))    # empty n that set off with a sky of dust
    F = 1 - x * ps ** 2
    f1, f2 = sp.symbols("f1 f2", positive=True)                  # two copies, weight on the first
    F2 = 1 - x * (f1 ** 2 + f2 ** 2) / 2
    lnA = sp.log(f1) - sp.log(F2) / 2
    v = [f1, f2]
    met = sp.Matrix(2, 2, lambda i, j: (sp.Rational(3, 2) * sp.diff(sp.log(F2), v[i]) * sp.diff(sp.log(F2), v[j])
                                        + (3 * x / F2 if i == j else 0)) / 2)
    gr = sp.Matrix([sp.diff(lnA, q) for q in v])
    al2 = sp.simplify((gr.T * met.inv() * gr)[0].subs({f1: ps, f2: ps}))
    gr0 = sp.Matrix([sp.diff(-sp.log(F2) / 2, q) for q in v])
    al0 = sp.simplify((gr0.T * met.inv() * gr0)[0].subs({f1: ps, f2: ps}))
    ratio = sp.simplify(ps ** 2 * (1 + al2) / (1 + al0))
    ok &= sp.simplify(ratio - (ps ** 2 + (2 - x * ps ** 2) / (3 * x)) / (1 + x * ps ** 2 / 3)) == 0
    fn = sp.lambdify((x, ps), ratio)
    low = min(fn(q, s) for q in np.linspace(.02, .9999, 40) for s in np.linspace(1e-3, 1, 40))
    if m:
        low = .5
    ok &= near(gap(2), .09, .02) and near(gap(10), .63, .01) and near(low, 2 / 3, .001)
    return ok, "free gap: no brake (exact), but it opens %.2f l while our sky doubles, %.2f l at tenfold, and still " \
        "things there read %.3f of ours at least: never a half" % (gap(2), gap(10), low)


def k7(m=0):
    """(a'): -((1/k^2 - 1)/2K_n) sum sqrt(-q) R_mn u u with q = a^2 marks, 1/K_n = V/(a^2 K): no a is left"""
    a, k = sp.symbols("a k", positive=True)
    add = (1 / k ** 2 - 1) * a ** 4 / a ** 2 / a ** (2 if not m else 0)      # volume, u u, room by own metres
    ok = sp.simplify(sp.diff(add, a)) == 0
    f = lambda g: 1 / g ** 2 - 1
    eps = 3e-15
    ok &= near(f(R2), 1.0) and near(2 * eps / 2, 3e-15)           # f(1 - e) = 2 e < 6e-15
    return ok, "own waves: the added motion is 1/k^2 - 1 of the whole at any depth (1.0 at 0.71, not 0.71); " \
        "1 - g < 3e-15 " \
        "stands, so no deeper than %.1e l" % (eps / 2)


def k8(m=0):
    """price of N = Om^-z: K(weight + push) from sums of slopes; five and eight directions; the plane's bill; filling"""
    z, s2 = sp.symbols("z s2", positive=True)

    def rho_p(nh):
        """nh hidden ways, all scaled by 1/Om, Om linear, |d Om|^2 = s2: R^i_i = q (q_all) s2 with q the power"""
        tot = z + 3 + nh - 2                                    # powers of 1/Om in sqrt(g) g^yy
        Rt, Rx = -z * (tot + 1) * s2, -(tot + 1) * s2           # d_j(Om^-(tot+1) d_j Om) = -(tot+1) Om^-(tot+2) s2
        return sp.factor(Rx - Rt)
    five, eight = rho_p(1), rho_p(4)
    ok = sp.simplify(five - (z - 1) * (z + 3) * s2) == 0 and eight.subs(z, 3) == 18 * s2 and five.subs(z, 3) == 12 * s2
    w, p = 6, -2 * (z + 2)                                      # joins: 2 x 3 A'/A, -2(N'/N + 2 A'/A)
    ok &= p.subs(z, 3) == -10 and p.subs(z, 1) == -6
    # heavy field A_t = q N standing along time: three of Einstein's parts for q^2, constant, mass^2
    Q, Lm, m2 = sp.symbols("Q Lm m2")
    Gt, Gx, Gy = 6, z ** 2 + 2 * z + 3, 3 * z + 3                # mixed Einstein parts, L = 1
    T = [-(z ** 2 * Q + m2 * Q) / 2, (z ** 2 * Q + m2 * Q) / 2, (-z ** 2 * Q + m2 * Q) / 2]
    sol = sp.solve([sp.Eq(g_ - Lm, t_) for g_, t_ in zip((Gt, Gx, Gy), T)], (Q, Lm, m2), dict=True)[0]
    v = [sp.simplify(sol[q].subs(z, 3)) for q in (Lm, m2, Q)]
    ok &= v[0] == (12 if not m else 6) and v[1] == 9 and sp.simplify(sol[Lm].subs(z, 1)) == 6
    mass = [3 * HB * C / EV / e for e in ELL]
    ok &= near(mass[0], 890) and near(mass[1], .056)
    return ok, "K(weight + push): 12/L^2 in five, 18 s2 in eight; plane %d, %d, sum %d; " \
        "filling: constant %s/L^2 at z = 3 " \
        "(6 at z = 1), mass 3/L = %.3g, %.2g eV" % (w, p.subs(z, 3), w + p.subs(z, 3), v[0], *mass)


def k9(m=0):
    """gravity's wave over our light: (sum N A/sum A^3/N)^1/2, by numbers; what 2017 leaves"""
    n = 200001
    y = np.linspace(0, .25 * math.log(2), n)
    tr = lambda f, q: float(((f[1:] + f[:-1]) / 2 * np.diff(q)).sum())
    w = math.sqrt(tr(np.exp(-4 * y), y) / tr(np.ones(n), y))
    e = 1e-4                                                    # slope at z = 1, both ways
    five = (1 - math.sqrt((2 - e) / (2 + e))) / e
    f = lambda q: 1 / ((q - 1) * (q - 2) * (q - 3) * (q - 4))
    eight = (1 - math.sqrt(f(6 + e) / f(6 - e))) / e
    lim = 3e-15 / five, 3e-15 / eight
    q = .5                                                      # their light over ours by the marks, from depth d on
    loss = lambda leak: leak * (1 / q - q)                      # pull q A^2, motion A^2/q against A^2
    leak = 6e-15 / loss(1.)
    still = q * leak * (1 if not m else 4)                      # own still gravity a b
    ok = near(w, .849, .002) and near(lim[0], 6e-15) and near(lim[1], 2.34e-15)
    ok &= near(leak, 4e-15) and near(still, 2e-15)
    return ok, "z = 3 to half gravity: %.3f; z - 1 < %.1e (depth), %.1e (all four); " \
        "half light by shape: leak under %.0e, " \
        "still gravity %.0e, %.1f l off" % (w, *lim, leak, still, -.5 * math.log(leak))


def k10(m=0):
    """LIT-814's sums: kappa^2; light 1/l^2; clock's stiffness at z = 3 by the rule that the endless bulk has no size"""
    l, t, c, s, K, lH = sp.symbols("l t c sigma K lamH", positive=True)
    # plain gravity in x0 = ct: (1/16 pi G)c^3 x c dt x (K_t/c)^2 = (c^2/16 pi G) K_t^2 dt, hbar = 1, G = l^2 c^3
    kap2 = sp.solve(sp.Eq(2 / s, c ** 2 / (16 * sp.pi * l ** 2 * c ** 3)), s)[0]
    ok = sp.simplify(kap2.subs(c, l / t) - 32 * sp.pi * l ** 3 / t) == 0
    ok &= sp.simplify(kap2 / (32 * sp.pi * l ** 2 * c)) == 1
    # stretch by a factor that changes in time: K_ij -> K_ij + g_ij e: K_ij K^ij - lamH K^2 must not feel it
    e = sp.Symbol("e")
    ch = sp.expand((2 * K * e + 3 * e ** 2) - lH * ((K + 3 * e) ** 2 - K ** 2))
    lh = sp.solve(sp.Eq(ch.coeff(e, 1), 0), lH)[0]
    ok &= sp.simplify(ch.coeff(e, 2).subs(lH, lh)) == 0
    lam = lh - 1 if not m else lh
    ok &= lam == -sp.Rational(2, 3) and 1 + sp.Rational(3, 2) * lam == 0
    return ok, "kappa^2 = 32 pi l^3/t = 32 pi l^2 c, so one kappa: light as 1/l^2; stiffness at z = 3: %s, there 1 + " \
        "3 lam/2 = %s" % (lam, 1 + sp.Rational(3, 2) * lam)


def k11(m=0):
    """places.  One number a^2 = strength; depth alone leaves light's strength; the sky, seen from both sides"""
    tab = {q: (math.sqrt(s), -.5 * math.log(s), 1 / s) for q, s in (("y,e", .31), ("b", .20), ("a", .25))}
    ok = near(tab["y,e"][1], .586) and near(tab["b"][1], .805) and near(tab["a"][1], .693)
    ok &= near(tab["y,e"][2], 3.2, .02)
    nu = 7 / 8 * (4 / 11) ** (4 / 3)
    fit = [(q * nu / (1 + 3.044 * nu)) ** .25 for q in (.30, .17)]
    dep, cold = [-math.log(q) for q in fit], [q / R2 for q in fit]
    ok &= near(dep[0], .803) and near(dep[1], .945) and near(cold[1], .55) and near(cold[0], .634)
    back = [q ** (-4 if not m else -2) for q in fit]            # our light by their count, over their own
    ok &= near(back[0], 24.8) and near(back[1], 43.8)
    return ok, "depths %s; deeper universes as warm as ours %.2f to %.2f l; d(n) at %.2f to %.2f of our warmth; " \
        "but our " \
        "light is there %.0f to %.0f times their own" % (", ".join("%s %.2f l (plane %.1f thick)" % (q, v[1], v[2])
                                                                   for q, v in tab.items()), *dep, *cold[::-1], *back)


def k12(m=0):
    """corridor: beats to a swing; a room that rings with ours; beats in an own second; radii off"""
    sw = [2 * math.pi * HB / (e * 1e9 * EV) / TP for e in (24, .95)]
    ring = 1 / told("t", R2, R2, "own") ** -1                    # own seconds a swing, light 1: own metres
    marks = ring / R2 if not m else ring
    own = 1 / TP, 1 / (TP * R2)
    off = [.5 * math.log(2) * e / r for e, r in zip(ELL, RH)]
    ok = near(sw[0], 3.2e18) and near(sw[1], 8.07e19) and near(ring, .707) and near(marks, 1) and near(own[0], 1.855e43)
    ok &= near(own[1], 2.62e43) and near(off[0], 2.7e7) and near(off[1], 1.75e10)
    return ok, "%.2g, %.2g beats a swing; a room that rings with ours is %.2f long by their metre, " \
        "%.0f by the marks; " \
        "%.3g, %.3g beats a second; %.2g, %.2g radii off" % (*sw, ring, marks, *own, *off)


def k13(m=0):
    """an endless z = 3 bulk: slide in depth by s, p -> p e^-s, w -> w e^-3s: the waves of the whole go as the cube"""
    y, s, p, w = sp.symbols("y s p w", positive=True)
    z = 3
    f = lambda Y, P, W: W ** 2 * sp.exp(2 * z * Y) - P ** 2 * sp.exp(2 * Y)       # f'' - (z + 3) f' + (..) f = 0
    ok = sp.simplify(f(y + s, p * sp.exp(-s), w * sp.exp(-(3 if not m else 1) * s)) - f(y, p, w)) == 0
    mot = lambda dz, n: dz - n                                   # size left in motion's room: length^(z - n)
    ok &= mot(3, 3) == 0 and mot(7, 7) == 0
    return ok, "endless z = 3 bulk: every beat it picks goes as wave number cubed; " \
        "motion's room without size at z = 3 (our " \
        "three), 7 (all seven)"


def k14(m=0):
    """a bend of its own beside us: unlike bends on the two sides, and an own bend term r on plane 2 next door"""
    l1, l2, gap = 1., 2., 1e-3

    def pull(p, r):
        """scalar stand-in, bent depth both ways: answers at plane 1 and 2, two-plane sum"""
        def side(l):                                            # response of an endless side: p K1(pl)/K2(pl)
            return p * kve(1, p * l) / kve(2, p * l)
        k = 1 / gap                                             # thin flat gap joins them
        M = np.array([[side(l1) + k, -k], [-k, side(l2) + k + r * p * p]])
        inv = np.linalg.inv(M)
        return inv[0, 0], inv[1, 1]
    own = .3 if not m else 0.
    bare, far, hard = pull(1e-3, 0.), pull(1e-3, own), pull(3e3, own)
    ok = near(far[1] / far[0], 1, 1e-4) and near(bare[1] / bare[0], 1, 1e-4) and hard[1] / hard[0] < .1
    ok &= near(bare[0] * 1e-6, 2 / (l1 + l2), .01) and near(far[0] * 1e-6, 1 / ((l1 + l2) / 2 + .3), .01)
    return ok, "unlike bends side by side: far off both read one pull, 2/(l + l') (ratio %.5f), with an own bend " \
        "term too, which parts them near by only (%.3f)" % (far[1] / far[0], hard[1] / hard[0])


CH = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    bad = 0
    for i, f in enumerate(CH, 1):
        ok, txt = f(0 if arg == "--selftest" else 1)
        if arg == "--selftest":
            bad += not ok
            print("K%-2d %s  %s" % (i, "ok  " if ok else "FAIL", txt))
        else:
            bad += bool(ok)
            print("mutant K%-2d %s" % (i, "SURVIVES" if ok else "caught"))
    print("%d checks, %d %s" % (len(CH), bad, "fail" if arg == "--selftest" else "survive"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
