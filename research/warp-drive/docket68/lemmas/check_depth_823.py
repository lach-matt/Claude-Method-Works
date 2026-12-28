#!/usr/bin/env python3
"""check_depth_823.py -- item 823: the second reader's sums on DEPTH-823.md.  Page: CHECK-DEPTH-823.md.
Own code, own road; nothing of depth_823.py or of the record's scripts is imported.
  exact:    K1 (weights along the walls), K2 (value law), K3 (a free gap in a growing sky), K4 (what the gap does to
            gravity), K12 (how a holder's own unrest runs), K13 (a ladder), K14 (exponents)
  computed: K5 to K11
  read:     l, r_h, a, l8, foot (BULKMAP-815), leaks, swings, M^2 (INSIDE-702, 3), the need (GAP-769)
  recalled: our sky: matter 0.31, light and matter alike at 1/3400 of today's size; dark energy 5.25e-10 J/m^3
  assumed:  638's shape at rest; long waves; pushes thin; a leak acts on the difference from a value (K11, a reading)
Units in the sums: l = 1; x = stretch at depth L, e^(-L); our push = 6/K, K = 8 pi G5; energies hbar c/(16 pi^2 l^4).
Run: python3 check_depth_823.py [--selftest | --mutants]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import ive, kve

PI, G, C, HB = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34
ELL, RH, DARK, XD = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 5.25e-10, 2 ** -.5
PUSH = [3 * C ** 4 / (4 * PI * G * e * e) for e in ELL]
UN = [HB * C / (16 * PI ** 2 * e ** 4) for e in ELL]
KH = 8 * PI * G / C ** 2
LEAK = {.2: (3.51, -2.51), .5: (3.24, -2.74), .8: (2.85, -2.95), 1.0: (2.64, -2.98), 1.2: (2.46, -2.95),
        1.3: (2.38, -2.92)}
two = lambda f, s="%.1e": "; ".join(s % f(i) for i in (0, 1))
GL = np.polynomial.legendre.leggauss(20)


def nodes(lo, hi, n):
    c = np.geomspace(lo, hi, n); h, m = np.diff(c)[:, None] / 2, (c[1:] + c[:-1])[:, None] / 2
    return (h * GL[0] + m).ravel(), (h * GL[1]).ravel()


def bend(f, L, h=1e-3):
    """value, slope, and the stiffness once the push is set so that nothing pulls: f'' + 4 f'"""
    g = [f(L + k * h) for k in (-2, -1, 0, 1, 2)]
    a = (g[0] - 8 * g[1] + 8 * g[3] - g[4]) / 12 / h
    return g[2], a, (-g[0] + 16 * g[1] - 30 * g[2] + 16 * g[3] - g[4]) / 12 / h / h + 4 * a


def k1(mut=False):
    Z, a, y = sp.symbols("Z a y", positive=True); f = Z
    w = sp.Integer(8) / (6 * 5 * 4 if not mut else 5 * 4 * 3) * a ** 3 / Z ** 4      # int (Z + (y1+y2+y3)/a)^-7
    g = 8 * a ** 3 * sp.integrate(y ** 2 / 2 * (Z + y) ** -7, (y, 0, sp.oo))
    ok = sp.simplify(g - w) == 0
    # by a ruler two planes D apart (flat marks) are D/(1 + y/a) apart at y along a wall: they draw together
    c = lambda D: math.gamma(D / 2) * sum(k ** -float(D) for k in range(1, 4000)) / (4 * PI) ** (D / 2)
    five, eight = 3 * c(5) * 15 / 16, 6 * c(8) * 127 / 128                            # unlike planes: + (1 - 2^(1-D))
    y0 = (five / (8 * eight)) ** (1 / 3)
    ok &= abs(five * 16 * PI ** 2 - 1.094) < .002
    r = [(q / y0) ** 3 for q in (.8, 6.1)]
    return ok, ("a plane's push with its edges: a^3/15 x^4, exact. But by a ruler two planes are D/(1 + y/a) apart "
                "at y along a wall. There all eight dimensions' waves count: as much as the held one's by y = %.2f D, "
                "%.2g to %.0f times by the grain, if planes stay that thin" % (y0, r[0], r[1]))


def strip(x, eps, b0, b1, x0):
    """least energy of a field in the strip; each end held by a leak that counts from its own value; ends on the
    bulk's own run (values 1 and x0^eps) need nothing"""
    r, s = -eps, 4 + eps
    inv = np.linalg.inv(np.array([[1, 1], [x ** -r, x ** -s]]))
    q = np.vstack([-np.array([r, s]) @ inv, x ** 4 * np.array([r * x ** -r, s * x ** -s]) @ inv]); q = (q + q.T) / 2
    j = np.array([b0 + eps, x ** 4 * (b1 - eps) * x0 ** eps])
    return -.5 * j @ np.linalg.solve(q + np.diag([b0, b1 * x ** 4]), j)


def k2(mut=False):
    ok, law = True, lambda x, e, v: (2 + e) * x ** 4 * (v - x ** e) ** 2 / (1 - x ** (4 + 2 * e))
    for e in (-1.6, -.99, -.3, .4, 1., 3.):                                          # against a very stiff leak
        for x in (.15, .6, .93):
            b, v = 1e7, .55 ** e
            got = strip(x, e, b, b, .55) + .5 * (b + e) + .5 * x ** 4 * (b - e) * v * v
            ok &= abs(got / law(x, e, v) - (1 if not mut else 1.01)) < 1e-4
        L = -math.log(.55); _, d, k = bend(lambda l: law(math.exp(-l), e, .55 ** e), L); ok &= abs(d) < 1e-8 and k > 0
    best = {}
    for e in (1., -.99):                                                             # the miss it bears, by search
        l = np.linspace(.02, 6, 6000); y = np.array([law(math.exp(-t), e, XD ** e) for t in l])
        best[e] = float((np.gradient(y, l) / 4 * np.exp(4 * l)).max()) / XD ** (2 * e)
        ok &= abs(best[e] / (e * e / 8) - 1) < 2e-3
    return ok, ("the law holds by linear springs, for either sign of eps; it bears a miss up to eps^2 v^2/8 "
                "(%.4f, %.4f), that is eps^2 u/48 of our push" % (best[1.], best[-.99]))


def sky(f, x0, s=2 / 3, mut=False):
    """a = our size, X = a x = theirs, in light's time: a'' as ours; X'' = -(8 pi G/3 s) x (their matter, f of ours)"""
    m, r = .31, .31 / 3400
    h = lambda t, Y: [math.sqrt(r + m * Y[0] + (1 - m) * Y[0] ** 4), Y[2], (-1 if not mut else 1) * f * m / s]
    a, b = (lambda t, Y: Y[1]), (lambda t, Y: Y[0] - 1); a.terminal = b.terminal = True
    q = solve_ivp(h, (0, 9), [1e-7, x0 * 1e-7, x0 * math.sqrt(r)], events=(a, b), rtol=1e-9, atol=1e-13, max_step=.02)
    return q.y[0][-1], q.y[1][-1] / q.y[0][-1]


def k3(mut=False):
    p, q, H, M, K, n, z = sp.symbols("k1 k2 H M K rho a", positive=True); s = 1 - p / q
    join = H / 2 * (1 / q - 1 / p) + M / (2 * p * z ** 4) - K * n / 3                  # slow motion, exact push
    ok = sp.simplify(sp.solve(join, H)[0] - (M / (s * z ** 4) - 2 * K * p * n / (3 * s))) == 0
    two_, ten = (-math.log((1 + 2 * (math.sqrt(j) - 1)) / j) for j in (2, 10))
    ok &= abs(two_ - .09) < .001 and abs(ten - .63) < .001                          # CHECK-EQNS-807, 3
    _, e = sky(0, XD); a1, _ = sky(1, XD, mut=mut); a2, _ = sky(.01, XD, mut=mut)
    return ok and abs(1 / a1 - 2893) < 40, (
        "a free gap in our growing sky: %.2f l while it doubles, %.2f at tenfold. A free plane set at d(n) in the hot "
        "start, empty: %.1f l deeper by now. With matter as ours it has fallen all the way when our sky was %.0f times "
        "smaller; with a hundredth, %.1f" % (two_, ten, math.log(XD / e), 1 / a1, 1 / a2))


def k4(mut=False):
    x, s = sp.symbols("x s", positive=True); F = 1 - s * x ** 2 / 2                   # our law: F R - 3 s (dx)^2
    w = 3 * F / (s * x ** 2); a0 = 1 / (2 * w + 3)
    ok = sp.simplify(a0 - s * x ** 2 / 6) == 0                                        # the gap's own pull on us
    theirs = sp.simplify(x ** 2 + 2 / (3 * s)); low = min(float((theirs / (1 + a0)).subs({x: i, s: j}))
                                                          for i in (.01, .3, .7, 1) for j in (.05, .5, 1))
    a, y, da, dy = sp.symbols("a y da dy")  # sizes a and X = a y: room is flat
    lag = -6 * F.subs(x, y) * da ** 2 + 6 * s * y * dy * a * da + 3 * s * a ** 2 * dy ** 2
    ok &= sp.expand(lag - (-6 * da ** 2 + 3 * s * (a * dy + y * da) ** 2)) == 0
    f = float(F.subs({x: XD, s: sp.Rational(2, 3)})) if not mut else 1.0
    E = 3 * C ** 4 / (8 * PI * G) * (2 / 3) * XD ** 2 / 25e-10 / f
    return ok and low > .66 and abs(f - 5 / 6) < 1e-9, (
        "their own weight in our gravity slows the gap's wave: rate^2 times 1 - s x^2/2 = %.3f at d(n), so its "
        "reach is %.2f times the page's, and %.1e J/m^3 are asked, no 1.9e51. Shares even in x are "
        "the flat room's own (exact)"
        % (f, f ** -.5, E))


def run(m2, f0, fn):
    """the bulk's own run with its weight, plain law V = -6 + m2 f^2/2, K = 1: stretch between two values"""
    def rhs(f, Y):
        H = math.sqrt(Y[0] ** 2 / 12 + 1 - m2 * f * f / 12)
        return [(m2 * f + 4 * H * Y[0]) / Y[0], -H / Y[0], 1 / Y[0]]
    up = m2 > 0; e = -2 + math.sqrt(4 + m2)
    t = (1e-6, 1.01 * max(f0, fn)) if up else (12., .9 * min(f0, fn))  # start where only one run is whole
    y0 = [-e * t[0], 0, 0] if up else [math.sqrt(-12 * m2) / 4, 0, 0]
    q = solve_ivp(rhs, t, y0, rtol=1e-9, atol=1e-13, dense_output=True, method="LSODA")
    return math.exp(q.sol(fn)[1] - q.sol(f0)[1]), q, lambda f: math.sqrt(q.sol(f)[0] ** 2 / 12 + 1 - m2 * f * f / 12)


def k5(mut=False):
    v = math.sqrt(.1) * (1 if not mut else 2); a = run(5., v / XD, v)[0] / XD - 1
    e = -2 + math.sqrt(4 - 2.98); o = {}
    for u in (.1, .39):                                                               # .39: three copies at 0.13
        x, q, H = run(-2.98, u ** .5, u ** .5 * XD ** e); ff = brentq(lambda f: H(f) - 2, 1., 11.8)
        o[u] = x / XD - 1, math.log(6 / abs(e) / u) / 2 / abs(e), q.sol(ff)[2] - q.sol(u ** .5)[2]
    return abs(a - .0125) < 5e-4 and abs(o[.1][0] + .040) < .004, (
        "with weight, plain law: d(n)'s stretch off by %+.4f at u = 0.1, eps = 1 (the page's law: +0.0084). M's field, "
        "u in all 0.1, 0.39: off by %+.3f, %+.3f; the bulk's bend has doubled %.1f, %.1f l down by the page's law, "
        "%.1f, %.1f by the plain one" % (a, o[.1][0], o[.39][0], o[.1][1], o[.39][1], o[.1][2], o[.39][2]))


def light(L, ends, r=None):
    """three swings between two planes; N free, D pinned; or a term of the light's own on each, r = (r0, r1)"""
    X = math.exp(L); p, w = nodes(1e-9 / (X - 1), 45 / (X - 1), 90); q = p * X
    if r is None:
        i, j = ("ND".index(c) for c in ends); s = 1 if i == j else -1
        z = s * ive(i, p) * kve(j, q) / (kve(i, p) * ive(j, q))
    else:
        t0, t1 = r[0] * p * p, r[1] * p * p * X
        z = (t0 * ive(1, p) - p * ive(0, p)) * (t1 * kve(1, q) - p * kve(0, q)) / (
            (t0 * kve(1, p) + p * kve(0, p)) * (t1 * ive(1, q) + p * ive(0, q)))
    return 3 * float((w * p ** 3 * np.log1p(-z * np.exp(2 * (p - q)))).sum())


def k6(mut=False):
    L = -math.log(XD); out = {e: bend(lambda l: light(l, e), L) for e in ("NN", "DD", "ND", "DN")}
    ok = all((out[e][2] > 0) == (e in ("ND", "DN")) for e in out)
    U, d, k = out["ND"]; miss = d / 4  # x^4 delta = U'/4, so left = U + U'/4
    left = U + miss if not mut else U - miss
    ok &= left < 0 and abs(U - 46.03) < .05
    ok &= all((bend(lambda l: light(l, e), l0)[2] > 0) == (e in ("ND", "DN")) for e in out for l0 in (.05, 1, 2.5, 5))
    return ok, ("at d(n) " + "; ".join("%s %.1f, stiff %.0f" % (e, out[e][0], out[e][2]) for e in out) + ". What is "
                "left at rest is %.0f, that is %s J/m^3: below nought, a pull (the page's +196 has a sign turned round)"
                % (left, two(lambda i: left * UN[i])))


def k7(mut=False):
    c = light(1e-3, "ND") * 1e-12; ok = abs(c / 1.0937 - (1 if not mut else 2)) < .005; lam, sh = [], []
    for f in (1.2, 4.2, 8.4):
        lam.append([C / math.sqrt(KH * 20 * c * UN[i] / (f * RH[i] / ELL[i]) ** 6 / 2) for i in (0, 1)])
    for i in (0, 1):
        sh.append(4 * c * UN[i] / (4.2 * RH[i] / ELL[i]) ** 5 / ELL[i] / (PUSH[i] / ELL[i]))
    return ok and lam[2][1] < 5e-5, (
        "beside us +%.3f/d^4; the gap's wave %s m at 1.2, 4.2, 8.4 r_h, as on the page, for a push that fits. In 769's "
        "strip of two half pushes this light gives %s of what straightens it: another thing has to" % (
            c, ", ".join("%.0e; %.0e" % tuple(t) for t in lam), "; ".join("%.0e" % t for t in sh)))


def grav(L, s):
    """gravity's five swings by slopes: ours alike on both sides, theirs with bend 1 above and 1/(1 - s) below"""
    X = math.exp(L); p, w = nodes(1e-8 / (X - 1), 45 / (X - 1), 90); q = p * X; r = q * (1 - s)
    sK, sI = (lambda t: t * kve(1, t) / kve(2, t)), (lambda t: t * ive(1, t) / ive(2, t))
    lo = sK(r) / (1 - s)
    z = ive(2, p) * kve(2, q) / (kve(2, p) * ive(2, q)) * (sI(p) - sK(p)) * (lo - sK(q)) / (2 * sK(p) * (sI(q) + lo))
    return 5 * float((w * p ** 3 * np.log1p(z * np.exp(2 * (p - q)))).sum())


def k8(mut=False):
    near = grav(1e-3, .5) * 1e-6; g = [-5 * 3 * 1.5 * (1 / (1 - .5) - 1) / 16 * (1 if not mut else 2)]
    ok = abs(near / g[0] - 1) < .01                                                   # two weak steps, by hand
    L = -math.log(XD); k = [bend(lambda l: grav(l, s), t)[2] for s in (.01, .5, .9) for t in (.05, L, 2)]
    yr = [1 / math.sqrt(KH * -k[1] * UN[i] / (3 * .01 * .5)) / 3.156e7 for i in (0, 1)]
    return ok and max(k) < 0, (
        "gravity's own unrest: %.3f/d^2 near by for s = 0.5, as two weak steps give; %.2f and %.1f at d(n) for "
        "s = 0.01, 0.9; a hill everywhere; a light plane goes e-fold in %s years" % (
            near, grav(L, .01), grav(L, .9), two(lambda i: yr[i], "%.2g")))


def k9(mut=False):
    s = lambda L, r: bend(lambda l: light(l, "", r), L)[2]
    L = -math.log(XD); one = s(L, (0, 1)) > 0 and s(L, (1, 0)) > 0
    root = {r: brentq(lambda l: s(l, (r, r)), *b) for r, b in ((1., (1., 1.6)), (3., (2., 2.6)))}
    t = 1 if not mut else 1e-3                                                        # wrong version: no term worth it
    alike = [s(l, (t, t)) for l in (.1, L, .9)] + [-s(l, (t, t)) for l in (2, 4, 7)]; bad = max(alike) < 0
    return one and bad and s(L, (0, .1)) < 0, (
        "a light with a term of its own on the planes: on one plane only, one l strong, a hollow at d(n); a tenth of "
        "that, a hill. The same term on both, 1 or 3 l strong: a hill near by and a hollow from %.1f or %.1f l down. "
        "So like planes can be held too, but only deep" % (root[1.], root[3.]))


T3 = lambda z: 4 * z ** 3 - 3 * z


def copies(th, A, x, sg):
    """all that turns with the light field: our two faces, the strip, their lower face; sg = 1: the leaks turned"""
    b, m2 = LEAK[A]; nu = math.sqrt(4 + m2); c = math.cos(3 * th); p, w = nodes(1e-6, 2e3, 70)
    S, R = (lambda t: t * kve(nu - 1, t) / kve(nu, t) + nu - 2), (lambda t: t * ive(nu - 1, t) / ive(nu, t) + 2 - nu)
    X = T3((S(p) + b) / A); e = float((w * p ** 3 * np.log1p(-(c / X) ** 2)).sum())
    if x is None:
        return e
    Y = T3((R(p) + b - 3) / A)
    e += x ** 4 * float((w * p ** 3 * (np.log1p(sg * c / Y) + np.log1p(-sg * c / X))).sum())
    p, w = nodes(1e-7 / (1 / x - 1), 40 / (1 / x - 1), 70); q = p / x
    f = ive(nu, p) * kve(nu, q) / (kve(nu, p) * ive(nu, q)) * np.exp(2 * (p - q))
    for k in range(3):
        l0, l1 = b - A * math.cos(th + 2 * PI * k / 3), b - 3 + sg * A * math.cos(th + 2 * PI * k / 3)
        z = f * (l0 - R(p)) * (l1 - S(q)) / ((S(p) + l0) * (R(q) + l1))
        e += float((w * p ** 3 * np.log1p(-z)).sum()) if z.max() < 1 else float("nan")
    return e


def swing(A, x=None, sg=1):
    v = [copies(t, A, x, sg) for t in np.linspace(0, PI / 3, 9)]
    return max(v) - min(v)


def k10(mut=False):
    lone = {A: swing(A) for A in LEAK}; hi = {A: swing(A, XD) for A in LEAK}
    raw = {A: swing(A, XD, -1) for A in (.2, .5, .8, 1.0)}; r = {A: hi[A] / lone[A] for A in LEAK}
    want = {.5: 102, .8: 20.3, 1.0: 9.4, 1.2: 4.7} if not mut else {.5: 130, .8: 23, 1.0: 10, 1.2: 5.5}
    ok = all(abs(r[A] / want[A] - 1) < .03 for A in want) and abs(lone[1.0] / .00214 - 1) < .02
    asks = lambda l, h: math.exp(np.interp(math.log(16 * PI ** 2 * (l / 88.1) ** 4), np.log(list(h.values())),
                                           np.log(list(h))))
    old = ", ".join("%.3g" % (raw[A] / lone[A]) for A in (.5, .8, 1.0)); new = ", ".join("%.3g" % r[A] for A in want)
    return ok, ("a plane at d(n), leaks turned: swing %s times the lone one's (the page's 130, 23, 10, 5.5 take "
                "one sign wrong); as the law is written, not turned: %s. Then 8.24 um asks a swing of %.2f or %.2f, "
                "not %.2f, and 10.6 um %.2f" % (
                    new, old, asks(8.24, hi), asks(8.24, raw), asks(8.24, lone), asks(10.6, hi)))


def k11(mut=False):
    ks, um = {}, {}
    for A in LEAK:
        b, m2 = LEAK[A]; e = -2 + math.sqrt(4 + m2); L = -math.log(XD)
        cs = [[math.cos(t + 2 * PI * k / 3) for k in range(3)] for t in np.linspace(0, 2 * PI / 3, 7)]
        ks[A] = min(sum(bend(lambda l: strip(math.exp(-l), e, b - A * c, b - 3 + A * c, XD), L)[2] for c in r)
                    for r in cs)
        v = [sum(1 / (b + e - A * math.cos(t + PI * k / 3)) for k in range(6)) for t in np.linspace(0, PI / 3, 31)]
        um[A] = (max(v) - min(v)) / 2 * (b + e) ** 2                                  # leaks on the value itself, v^2
    A = 1.0; f = 5 / 6 if not mut else 1e-3
    need = [(ELL[i] / 5e-5) ** 2 / (ks[A] * f) for i in (0, 1)]  # 3 s x^2 = 1 for a push like ours
    most = [6 * DARK / PUSH[i] / um[A] for i in (0, 1)]; match = [math.sqrt(m / n) for m, n in zip(most, need)]
    power = 2 / (-2 + math.sqrt(4 - 2.98))
    return ks[.5] > ks[.8] > ks[1.0] > .3 and ks[1.3] < 0 and need[1] < .2, (
        "M's own field, three copies in the strip, each leak counted from its universe's own value: a hollow at d(n), "
        "%s v^2, gone by a swing of 1.2 to 1.3. Own gravity = value^%.2f. Hides the gap's wave for u over %s a copy. "
        "If the leaks acted on the value itself u could be %s at most; so the match has to be right to %s" % (
            ", ".join("%.2f (%.1f)" % (ks[j], j) for j in ks), power, two(lambda i: need[i]), two(lambda i: most[i]),
            two(lambda i: match[i])))


def k12(mut=False):
    p, m = sp.symbols("p mu"); t = 1 / p
    F = 1 + sum(sp.prod([(m - (2 * j - 1) ** 2) for j in range(1, k + 1)]) / (sp.factorial(k) * (8 * p) ** k)
                for k in range(1, 5))
    s = sp.symbols("s"); a4 = sp.factor(sp.series(sp.log(F.subs(p, 1 / s)), s, 0, 5).removeO().coeff(s, 4))
    ok = sp.expand(a4 - (m - 1) * (m - 13) / 128) == 0
    run_ = lambda nu: float(a4.subs(m, 4 * nu * nu)) * 128
    rest = 6 * (run_(2) - 27)  # gravity's five and the light field
    mine = 2 * run_(3 if not mut else 2)
    return ok and abs(mine / rest - 14.9) < .1, (
        "a pinned field's unrest runs as (4nu^2 - 1)(4nu^2 - 13)/128 a face: for eps = 1 %.0f against %.0f of all "
        "that the copies answer now, %.0f times; for M's mass %.0f. Nought at nu = 1.803, eps = -0.197" % (
            mine, rest, mine / rest, 2 * run_(1.01)))


def k13(mut=False):
    a, b = sp.symbols("a b", positive=True); H = sp.hessian(a * b / (a - b), (a, b)); ok = sp.simplify(H.det()) == 0
    # each strip g times as stiff as the one above it (a push like ours: g = 3), each miss grown in the same measure:
    # (1 + t)^2 - g t'^2 = D with t = r/(1 - r), t' of the next step; the last plane has t' = 0; go up from there
    def top(g, D, n=60):
        t = 0.
        for _ in range(n):
            t = math.sqrt(D + (g if not mut else 2 * g) * t * t) - 1
        return t / (1 + t)
    r1, r3 = top(1, 5 / 3), top(3, 13 / 9)
    ok &= abs(r1 - .25) < 1e-9 and abs(r3 - .25) < 1e-6
    n = [f / (-math.log(r1) / 4) for f in (72, 83)]
    return ok, ("a ladder: with one bend for all, x^4 falls to %.2f each step, even by ruler (miss 5/3 of the turn's "
                "strength). If each push is like ours each next bend is 3 times as sharp: still a like fraction (%.2f, "
                "miss 13/9, never over 3/2), but by ruler each step is a third of the last. Half gravity a step: %.0f "
                "to %.0f steps to the foot" % (r1, r3, n[0], n[1]))


def k14(mut=False):
    e = [-2 + math.sqrt(4 + 5 / 9 ** j) for j in range(3)]; t = np.linspace(.01, 8, 8000)
    m = t / 8 * 2 ** (-t if not mut else t)
    return abs(e[1] - .134) < .002 and abs(m.max() - .0663) < 1e-3, (
        "below a push like ours the bend is 3 times as sharp and one mass gives another power: eps = %.2f, %.3f, %.3f. "
        "If the field bends the bulk no more than the bulk itself, it bears %.3f of our push at d(n) at the most" % (
            *e, m.max()))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def main(arg):
    bad = 0
    for f in CHECKS:
        ok, msg = f(mut=arg == "--mutants")
        if arg == "--mutants":
            print("%-4s wrong version %s" % (f.__name__.upper(), "NOT caught" if ok else "caught")); bad += bool(ok)
        else:
            print("%-4s %s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", msg)); bad += not ok
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if arg == "--mutants" else "hold"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "--selftest"))
