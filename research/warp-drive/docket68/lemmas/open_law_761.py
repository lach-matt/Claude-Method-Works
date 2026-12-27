#!/usr/bin/env python3
"""open_law_761.py -- item 761, lot "law" (O007, O008, O028, O054, O056, O073, O111): the sums behind OPEN-LAW-761.md.

Units: the throat's radius a = 1 where not said otherwise; E = 3 pi r_h^2 c^4/(8 G5): what an empty mouth of the
README's size weighs.  Side i: f_i = 1 - M_i/r^2 + c_i/r^4, q_i = sqrt(f_i(a)) its gate, Q = c/a^4 the lines' strength.
alpha is the Gauss-Bonnet length squared, A = -alpha/a^2.  g: position n's gravity over ours, turned.  Clocks: a/c.

COMPUTED HERE (exact unless said):
  1  the jump rule of still round shapes with alpha and lines: p_r = N (r/v)(1 + v^2 - Q).
  2  null energy along the corridor is 3 h'(y)(N'r'/N - r'')/r for any law with one round function h; lines add nought.
  3  with alpha and lines there is a thin still throat with no matter: Q = 1 + v1 v2, 4A = 1/(1 - (v1^2-v1 v2+v2^2)/3).
  4  where it comes back from round shakes its outside breaks off; where the outside is whole it runs off (computed).
  5  gravity's short waves on it have growth^2 = k^2 (1/w1 + 1/w2): no real speed, ever.
  6  a holder with alpha: its energy falls by 1 - 4A(1 - q^2/3); what may be had with every wave at the throat real.
  7  the bits of an edge under alpha: area x (1 + 12 alpha/r^2), from M and the pull alone.
  8  gravity turned at n, g > 1, with lines: still, steady to round shakes, of one size while any README crosses.
  9  exactly as strong and turned: with lines it can't stand; without, any growth at all is allowed.
 10  turned gravity can't be kept to the throat: what the second turn costs.
 11  even (tensor) shakes of the turned coin: thrown back (g+1)/(g-1) times; with q1 q2 < 1/2 the short ones run wild,
     above it none of them grows (computed).
 12  the uneven shakes' own equations: my matrix obeys all of Einstein's and light's linear laws (random points).
 13  uneven (scalar) shakes of the turned coin grow; two wall rules left out hold by themselves (computed).
 14  short ripples of the turned coin run at speed^2 (1 + 1/(q1 q2))/3 (exact; the numbers of 13 go to it).
 15  empty space would make waves at the join: the shortest wave gravity may be turned for (estimate).
 16  like sides: 201's one number carries alpha or unlikeness, not both.
 17  like sides give the least dark energy; what its smallness then allows.
 18  row B9 for thick walls: any empty 5D shape under a smooth depth solves the 8D law; lines don't.
 19  position n's gravity stronger than ours, not turned: the holder's bill, the colours, a ceiling.
READ (in the record): r_h/l5 = 1.5e9, r_h and ell at the two mouths, the write's clocks; H from the dark energy.
ASSUMED: thin, round, no spin; light passes the throat without touching; in 13 not worked: sliding (l = 1), twisting.
Never used: a Cauchy or inner horizon (484).

python3 open_law_761.py [--selftest | --mutants | --sweep]     (about half a minute; the sweep of 13 takes some ten)
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.special import airy  # noqa: E402

RATIO = 1.5e9                                            # r_h / l5 (READ)
RH, ELL = (8.5e-18, 2.1e-16), (6.67e-10, 1.0607e-5)      # m (READ)
WRITE = (3.7e25, 9.3e28)                                 # clocks (READ)
HUB = 1 / 1.6e26                                         # 1/m, the dark energy's own rate (READ, rounded)


# ------------------------------------------------------------------------------------------- the law with alpha
def c1(mut=False):
    r, al, c, f, v = sp.symbols("r alpha c f v")
    fp = (2 * r * (1 - f) - 2 * c / r ** 3) / (r ** 2 + 4 * al * (1 - f))    # r^2(1-f)+2al(1-f)^2 = m - c/r^2
    pn = v * fp / (2 * f) * (r ** 2 + 4 * al * (1 - f)) + 2 * r * v
    want = r / v * (1 + v ** 2 - c / r ** (4 if not mut else 3))
    return sp.simplify((pn - want).subs(f, v ** 2)) == 0, \
        "with lines the jump rule is p_r = N (r/v)(1 + v^2 - Q), the same for every alpha: it can be nought at Q > 1"


def c2(mut=False):
    # per slice: L = (3/2) n(r) d/dr[r^4 h(y)], y = (1 - f)/r^2, clocks N = n sqrt f
    r, al, mu, x = sp.symbols("r alpha mu x")
    f, n = sp.Function("f")(r), sp.Function("n")(r)
    h = lambda y: y + 2 * al * y ** 2 + mu * y ** 3
    dh = lambda y: 1 + 4 * al * y + 3 * mu * y ** 2
    y = (1 - f) / r ** 2
    # rho + p_r is the slope of L in f: n r^4 -> -n' r^4 h'(y) (-1/r^2)
    L = -n.diff(r) * r ** 4 * h((1 - x) / r ** 2)
    slope = sp.diff(L, x).subs(x, f)
    null = 3 * f / (n * r ** 3) * slope                  # in units 8 pi G = 1, checked against the pairs below
    ln = sp.Symbol("l")
    N, R = sp.Function("N")(ln), sp.Function("R")(ln)
    k1, k0, kj = -R.diff(ln, 2) / R, -N.diff(ln) * R.diff(ln) / (N * R), (1 - R.diff(ln) ** 2) / R ** 2
    pairs = 3 * (k1 - k0) * (1 + (4 if not mut else 2) * al * kj)            # rho + p_r of the full curvature
    want = 3 * dh(kj).subs(mu, 0) * (N.diff(ln) * R.diff(ln) / N - R.diff(ln, 2)) / R
    ok1 = sp.simplify(pairs - want) == 0
    ok2 = sp.simplify(null - 3 * f * n.diff(r) / n * dh(y) / r) == 0
    # n'/n f = N'R'/N - R'' since n = N/R'
    nn = N / R.diff(ln)
    ok3 = sp.simplify(nn.diff(ln) / nn * R.diff(ln) - (N.diff(ln) * R.diff(ln) / N - R.diff(ln, 2))) == 0
    return ok1 and ok2 and ok3, \
        "null energy along the corridor = 3 h'(y)(N'r'/N - r'')/r, y = (1 - r'^2)/r^2, h' = 1 + 4 alpha y + 3 mu y^2; " \
        "radial lines add nought.  At a throat r' = 0 < r'': it is nowhere below nought only if h' <= 0 there"


def still(v1, v2):
    d = 1 - (v1 * v1 - v1 * v2 + v2 * v2) / 3
    return 1 + v1 * v2, 1 / (4 * d)


def fgb(r, m, c, A):
    P = r ** 4 - 8 * A * (m - c / r ** 2)
    return 1 - (r * r - math.sqrt(P)) / (4 * A)


def weight(v, Q, A):
    u = 1 - v * v
    return Q + u - 2 * A * u * u


def c3(mut=False):
    r, v1, v2, Q, al = sp.symbols("r v1 v2 Q alpha", positive=True)
    F = lambda v: v + 4 * al * (v - v ** 3 / 3)          # a = 1
    p = lambda v: (1 + v ** 2 - Q) / v
    s = {Q: 1 + v1 * v2 * (1 if not mut else 2), al: -1 / (4 * (1 - (v1 ** 2 - v1 * v2 + v2 ** 2) / 3))}
    ok = sp.simplify((F(v1) + F(v2)).subs(s)) == 0 and sp.simplify((p(v1) + p(v2)).subs(s)) == 0
    # alpha > 0 would need the other branch on one side
    rng = np.random.default_rng(2)
    a, b = rng.uniform(0, 6, (2, 200000))
    S = (a * a - a * b + b * b) / 3
    pos = S > 1
    w = np.minimum(1 + (1 - a * a) / (S - 1), 1 + (1 - b * b) / (S - 1))[pos]
    # the README moves it along its own family: dM2/dM1 = -v2/v1 at fixed alpha and c
    def fam(t, a0=1.0, A0=0.3, Q0=1.36):
        """solve v1, v2 at radius a0 t with alpha and c fixed"""
        A, Qn = A0 / t ** 2, Q0 / t ** 4
        P, D = Qn - 1, 3 * (1 - 1 / (4 * A))             # v1 v2, v1^2 - v1 v2 + v2^2
        s2 = D + 3 * P
        dd = D - P
        return ((math.sqrt(s2) + math.sqrt(max(dd, 0))) / 2, (math.sqrt(s2) - math.sqrt(max(dd, 0))) / 2, A, Qn, t)
    g = []
    for t in (0.999, 1.001):
        x, y, A, Qn, tt = fam(t)
        g.append((weight(x, Qn, A) * tt ** 2, weight(y, Qn, A) * tt ** 2, x, y))
    slope = (g[1][1] - g[0][1]) / (g[1][0] - g[0][0])
    ratio = -(g[0][3] + g[1][3]) / (g[0][2] + g[1][2])
    return ok and w.max() <= 1e-9 and abs(slope / ratio - 1) < 1e-3, \
        "a still thin throat with lines and no matter: Q = 1 + v1 v2, alpha = -a^2/(4(1 - (v1^2 - v1 v2 + v2^2)/3)), " \
        "so alpha < 0 always, a from 1.7 to 2 sqrt|alpha| for gates below 0.9.  A README moves it along its family"


def vpp(v1, v2, Q, A):
    m = [weight(v, Q, A) for v in (v1, v2)]

    def V(a):
        f1, f2 = fgb(a, m[0], Q, A), fgb(a, m[1], Q, A)
        B = f1 + f2 - 3 + 3 * a * a / (4 * A)
        return -(B * B - f1 * f2) / (2 * B + f1 + f2)
    h = 1e-3 * min(1, *(1 - 4 * A * (1 - v * v) for v in (v1, v2)))
    return (V(1 + h) - 2 * V(1) + V(1 - h)) / h / h


def c4(mut=False):
    # like sides, s = 2AQ - 1/2 = sqrt P at the throat: round-steady for s < 1/4; outside whole if min P >= 0
    Pmin = lambda s: 3 * (1 + 2 * s) ** (2 / 3) - 3 - 4 * s + s * s
    lo, hi = 0.26, 2.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if Pmin(mid) > 0 else (mid, hi)
    below = all(Pmin(s) < 0 for s in np.linspace(1e-3, 0.4, 400))
    v14 = math.sqrt(1 / 3)
    flip = vpp(v14 - .01, v14 - .01, *still(v14 - .01, v14 - .01)) > 0 > vpp(v14 + .01, v14 + .01,
                                                                          *still(v14 + .01, v14 + .01))
    rng = np.random.default_rng(5)
    both = n = 0
    for _ in range(6000):
        a, b = rng.uniform(0.05, 1.7, 2)
        if (a * a - a * b + b * b) >= 2.99:
            continue
        Q, A = still(a, b)
        if min(1 - 4 * A * (1 - a * a), 1 - 4 * A * (1 - b * b)) <= 1e-3:
            continue
        r2 = max(1.0, (4 * A * Q) ** (1 / 3))            # where P is least outside
        whole = all(r2 ** 2 - 8 * A * (weight(v, Q, A) - Q / r2) > 0 for v in (a, b))
        n += 1
        if whole or mut:                                 # the mutant forgets to look outside
            try:
                both += vpp(a, b, Q, A) > 0
            except ValueError:                           # the law ends beside the throat already
                both += mut
    return below and flip and abs(lo - .4089) < 1e-3 and both == 0 and n > 1000, \
        "it comes back from round shakes only for s < 1/4 (gates below 0.577), and its outside is whole only for " \
        "s > %.3f.  Of %d with unlike gates none is both (computed)" % (lo, n)


def c5(mut=False):
    good, seen = True, []
    for v1, v2 in ((.9, .9), (.7, 1.0), (.3, .35), (1.2, .9)):
        Q, A = still(v1, v2)
        w = [1 - 4 * A * (1 - v * v) for v in (v1, v2)]
        if min(w) <= 0:
            return False, "other branch"
        g = [(1 - v * v - Q) / (v * x) for v, x in zip((v1, v2), w)]        # N'/N on each side
        T = 4 * A * (v1 + v2)                                             # weight of the join in time
        S = 4 * A * (g[0] + g[1]) * (1 if not mut else -1)                   # and along the sphere
        grow = -S / T
        good = good and T > 0 > S and abs(grow - (1 / w[0] + 1 / w[1])) < 1e-9
        seen.append(math.sqrt(max(grow, 0)))
    return good, "on that throat gravity's waves shorter than it grow at k sqrt(1/w1 + 1/w2) (k the wave number, w = " \
        "1 + 4 alpha (1 - v^2)/a^2): %s k at four of them.  The shortest first, without limit" % ", ".join(
            "%.1f" % x for x in seen)


def fder(M, c, A):
    w0, w1, w2 = M - c, -4 * M + 6 * c, 20 * M - 42 * c
    s = math.sqrt(1 - 8 * A * w0)
    s1 = -4 * A * w1 / s
    Y, Y1 = 2 * w0 / (1 + s), w1 / s
    Y2 = w2 / s - w1 * s1 / s ** 2
    return -(2 * Y + Y1), -(2 * Y + 4 * Y1 + Y2)


def held(q, Q, A, eta):
    """like gates q: (kappa sigma, kappa P, V'') for a holder with dP/dsigma = eta"""
    w = 1 - 4 * A * (1 - q * q)
    f1, f2 = fder(weight(q, Q, A), Q, A)
    v1, v2 = f1 / 2 / q, f2 / 2 / q - f1 ** 2 / 4 / q ** 3
    ks = -6 * q * (1 - 4 * A * (1 - q * q / 3))
    kP = 2 * ((1 - q * q - Q) / q + 2 * q)
    Gx = (1 - 4 * A * (1 + q * q)) / q
    Gaa = (-6 * kP + 9 * eta * (ks + kP)) / 3 + 2 * (v2 * (1 - 4 * A) + 4 * v1 + 2 * q
                                                     + 4 * A * (q * q * v2 + 2 * q * v1 * v1))
    return ks, kP, Gaa / Gx, w


def c6(mut=False):
    # print (LITERATURE-760.md): V'' = 2 + 6Q + 6 eta (1-Q) - (4 + 12 eta) f - 2 (1-Q)^2/f at alpha = 0
    ok = True
    for q, Q, e in ((.5, .8, .3), (.9, 1.2, .7), (.3, .95, 0.)):
        f = q * q
        ok = ok and abs(held(q, Q, 0., e)[2] - (2 + 6 * Q + 6 * e * (1 - Q) - (4 + 12 * e) * f
                                                - 2 * (1 - Q) ** 2 / f)) < 1e-9
    out, q = [], .3
    r = np.linspace(1, 12, 4000)
    for A in (0., .1, .2, .24):
        best = None
        for Q in np.linspace(0, 1 - q * q, 92) if not mut else [1.2]:        # Q <= 1 - q^2: short waves real
            m = weight(q, Q, A)
            P = 1 - 8 * A * (m / r ** 4 - Q / r ** 6)
            if min(held(q, Q, A, e)[2] for e in (0, .5, 1)) > 0 and P.min() > 0:
                best = Q
        if best is None or 1 - q * q - best < -1e-12:
            return False, "nothing left at A = %s" % A
        out.append((A, held(q, best, A, 0)[0] / -(6 * q), 1 / math.sqrt(1 - 4 * A)))
    nat = 4 / RATIO ** 2
    return ok and abs(out[2][1] - (1 - .8 * (1 - .03))) < 1e-9, \
        "with a holder: its energy is 2a^2(q1+q2)E x (1 - 4A(1 - q^2/3)).  At gates 0.3, lines of Q to 0.91, steady " \
        "for stiffness 0 to 1, short even waves real: " + "; ".join(
            "alpha = -%.2f a^2 leaves %.0f in 100, side waves in the throat %.1f x light" % (
                a, 100 * b, c) for a, b, c in out) + ".  An alpha of l5^2 saves %.0e" % nat


def c7(mut=False):
    r, al = sp.symbols("r alpha")
    m = r ** 2 + 2 * al                                  # weight of an empty hole (755, [9])
    pull = r ** 2 / (r ** 2 + 4 * al) / r                # its pull over r
    S = sp.integrate(sp.simplify(m.diff(r) / pull), r)
    per = sp.simplify(S / S.subs(al, 0))
    ok = sp.simplify(per - (1 + (12 if not mut else 4) * al / r ** 2)) == 0
    return ok and per.subs(al, -r ** 2 / 4) == -2, \
        "an edge of radius r hides area x (1 + 12 alpha/r^2) bits.  At the alpha that would free the throat (-a^2/4) " \
        "that is -2 times the README's N.  One count per area for every edge means alpha = 0"


# ------------------------------------------------------------------------------------------- gravity turned at n
def turned(g, v1):
    Q = 1 - 1 / g
    return Q, 1 + Q - v1 ** 2, 1 - g * Q - (g * v1) ** 2


def c8(mut=False):
    a, a0, g, v1, M1, M2, c = sp.symbols("a a0 g v1 M1 M2 c", positive=True)
    f1 = 1 - M1 / a ** 2 + c / a ** 4
    f2 = 1 - M2 / a ** 2 - g * c / a ** 4                # the lines weigh the other way there
    V = (g ** 2 * f1 - f2) / (g ** 2 - 1)                # from p2 = g p1, p = sqrt(f + a'^2)
    Q = 1 - 1 / g
    s = {c: Q * a0 ** 4, M1: a0 ** 2 * (1 + Q - v1 ** 2), M2: a0 ** 2 * (1 - g * Q - g ** 2 * v1 ** 2)}
    square = sp.simplify(V.subs(s) - (1 - a0 ** (2 if not mut else 1) / a ** 2) ** 2) == 0
    # light of far weight dW in, g dW out: both gates move so that q2 = g q1 stays
    dW = sp.Symbol("dW")
    d1, d2 = -dW, -g * (g * dW)                          # change of a0^2 q1^2, a0^2 q2^2
    ride = sp.simplify(d2 - g ** 2 * d1) == 0
    pr = lambda v, q: (1 + v ** 2 - q) / v
    side = sp.simplify(pr(v1, Q) - pr(g * v1, -g * Q) / g) == 0
    pp = sp.simplify(sp.diff((1 - a0 ** 2 / a ** 2) ** 2, a, 2).subs(a, a0) * a0 ** 2)
    rng = np.random.default_rng(1)
    least = min(1 - turned(x, y)[2] / z ** 2 - x * (1 - 1 / x) / z ** 4 for x, y, z in
                zip(rng.uniform(1.01, 5, 9000), rng.uniform(.05, .45, 9000), rng.uniform(1, 9, 9000)))
    # an example at the README's own size: g = 2, a = 1, q1^2 from 3/2 to 1/2, all weights in E, ours and theirs
    q_, m1, m2 = zip(*(turned(2., math.sqrt(x)) for x in (1.5, .5)))
    show = np.allclose(m1, (0, 1)) and np.allclose([-x / 2 for x in m2], (3, 1))
    return square and ride and side and pp == 8 and least > 0 and show, \
        "n's gravity turned and g > 1 times ours, lines with Q = 1 - 1/g on our side: no matter at the throat, gates " \
        "q2 = g q1, a^4 = c g/(g - 1).  Round motion: a'^2 + (1 - a0^2/a^2)^2 = 0, so it stands, V'' = 8.  Whatever " \
        "the README weighs, a0 stays and every colour shifts g times.  g = 2, a = 1: ours 0 then E, theirs 3E then E, " \
        "2E comes out, and q1 q2 falls from 3 to 1"


def c9(mut=False):
    # g = 1: v1 = v2 always, so f1 = f2: M1 - M2 = -2c/a^2 (lines); the side rule then asks Q1 = Q2 = -Q1
    Q, v = sp.symbols("Q v", positive=True)
    side = (1 + v ** 2 - Q) / v - (1 + v ** 2 + (Q if not mut else -Q)) / v
    need = sp.solve(side * v, Q)
    # an even wave dying out on both sides: fall-offs L1 = L2/g.  With the same f on both sides L1 = L2 at every rate
    return sp.simplify(side) != 0 and need == [], \
        "g = 1: with ordinary lines through it can't stand (their pull adds up: 2Q/q left over).  Without lines the " \
        "two sides are one shape twice, and an even wave may die out on both with any rate of growth at all"


def c10(mut=False):
    # a second join at b where gravity turns back: outside grows outward (vo), inside r falls away from the join (-vi)
    vo, vi, g, b = sp.symbols("vo vi g b", positive=True)
    sigma = -(vo - (-vi) / g) if not mut else -(vo - vi / g)
    bill = sp.simplify(-2 * b ** 2 * sigma)              # in -E, as the holder's 2 a^2 (q1 + q2/g)
    neg = sp.simplify(bill - 2 * b ** 2 * (vo + vi / g)) == 0
    # a turned layer about the throat alone: r starts to grow inward from its first join (check 8), and there
    # (r'/N)' = +g (rho + p_r) r/(3N): ordinary stuff never lets r' come back to nought before the second join
    ln = sp.Symbol("l")
    N, R = sp.Function("N")(ln), sp.Function("R")(ln)
    k1, k0 = -R.diff(ln, 2) / R, -N.diff(ln) * R.diff(ln) / (N * R)
    up = sp.simplify((R.diff(ln) / N).diff(ln) + 3 * (k1 - k0) * R / (3 * N)) == 0
    return neg and up, "if gravity turns back at radius b round n's mouth, the join there needs 2 b^2 (vo + vi/g) E " \
        "below nought: more than the throat's 2 a^2 (q1 + q2).  A turned layer about the throat alone needs null " \
        "energy below nought inside it.  So the saving lasts only if gravity is turned all the way out"


def grid(M, c, wm, R, fine):
    f = lambda r: 1 - M / r ** 2 + c / r ** 4
    r = [1.]
    while r[-1] < R:
        ff = f(r[-1])
        ds = fine * min(.25 / max(wm, 1e-9), .05 * r[-1] / ff, .05 / math.sqrt(ff) if ff < .3 else 9)
        r.append(r[-1] + ds * f(r[-1] + ds / 2 * ff))
    r[-1] = R
    return np.array(r[::-1])


def even(M, c, ell, w, R=14., wm=None):
    """tensor waves that die out: fall-off per true length at the join, w in that side's far time"""
    L, w = ell * (ell + 2), np.asarray(w, complex)
    f = lambda r: 1 - M / r ** 2 + c / r ** 4
    g = grid(M, c, wm or abs(w).max(), R, 1.)
    y = -1.5 * f(R) / R - np.sqrt(L * f(R) / R ** 2 - w * w + 0j)
    G = lambda r, y: -(y * y + w * w) / f(r) - 3 * y / r + L / r ** 2
    for a, b in zip(g[:-1], g[1:]):
        h = b - a
        k1 = G(a, y)
        k2 = G(a + h / 2, y + h / 2 * k1)
        k3 = G(a + h / 2, y + h / 2 * k2)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + G(b, y + h * k3))
    return -y / math.sqrt(f(1.))


def wind(fun, Rb, eps=.02, n=60, na=24):
    """how many zeros with growth > eps, by the argument principle (half contour, mirrored)"""
    s = np.concatenate([np.linspace(0, 1, n), 1 + np.linspace(0, 1, na)[1:]])
    z = np.where(s <= 1, 1j * eps + Rb * s + 1e-7, 1j * eps + Rb * np.exp(1j * np.pi / 2 * np.clip(s - 1, 0, 1)))
    d = np.concatenate([fun(z[i:i + 21]) for i in range(0, len(z), 21)])
    p = np.angle(d[1:] / d[:-1])
    return p.sum() / np.pi, abs(p).max()


def side_roots(g, trap):
    """short even waves at the join, both sides sloping like a straight hill (trap) or falling away: the scaled roots
    zeta = (w^2 - k^2)/(k^2 s)^(2/3) with growth, s the hill's slope on ours, g s on theirs; g L1 = L2"""
    G = g ** (2 / 3)

    def C(y):
        a, ap, b, bp = airy(-y)
        return ap / a if trap else -(bp + 1j * ap) / (b + 1j * a)
    F = (lambda z: G * C(z) - C(z / G))
    out = set()
    for z in (x + 1j * y for x in np.arange(-6, 8, .8) for y in (.1, .4, 1., 2.)):
        for _ in range(50):
            d = F(z) / ((F(z + 1e-6) - F(z - 1e-6)) / 2e-6)
            if not np.isfinite(d):
                break
            z -= d * min(1, .4 / abs(d))
            if abs(d) < 1e-10:
                break
        if np.isfinite(d) and abs(d) < 1e-9 and z.imag > 1e-3 and abs(z) < 12 and abs(F(z)) < 1e-6:
            out.add((round(z.real, 3), round(z.imag, 3)))
    return sorted(out)


def c11(mut=False):
    g = sp.Symbol("g", positive=True)
    r_ = sp.simplify((1 - (-1 / g)) / (1 + (-1 / g)) - (g + 1) / (g - 1))
    # the hill f/r^2 rises outward from the throat on ours: 2M1 - 4Q - 2 v1^2 > 0; on theirs the same condition
    v = sp.Symbol("v", positive=True)
    Q = 1 - 1 / g
    ours = 2 * (1 + Q - v ** 2) - 4 * Q - 2 * v ** 2
    theirs = 2 * (1 - g * Q - g ** 2 * v ** 2) + 4 * g * Q - 2 * g ** 2 * v ** 2
    same = sp.simplify(ours - (2 / g - 4 * v ** 2)) == 0 and sp.simplify(theirs - g ** 2 * ours) == 0
    out = []
    for gg, x in ((1.5, .3), (1.5, .8), (2., .3), (2., .8)):
        v1 = math.sqrt(x / gg)
        q, M1, M2 = turned(gg, v1)
        n = []
        for ell in (2, 4):
            Rb = 1.4 * (ell + 1) + 1
            sg = -1 if not mut else 1                    # the mutant lets n's gravity draw
            D = lambda w: gg * even(M1, q, ell, w, wm=Rb) + sg * even(M2, -gg * q, ell, w * gg, wm=Rb * gg)
            k, step = wind(D, Rb)
            if step > 2.6:
                return False, "contour too coarse"
            n.append(int(round(k)))
        out.append((gg, x, n))
    want = [min(q[2]) >= 2 for q in out] == [True, False, True, False] and out[1][2] == [0, 0] == out[3][2]
    none = not any(side_roots(x, False) for x in (1.2, 1.5, 2., 4., 10.)) and side_roots(1.5, True)[0] == (3.187, .789)
    gg, v1 = 1.5, math.sqrt(.3 / 1.5)                    # the short trapped ones, solved whole against the scaled root
    (q, M1, M2), s1, near = turned(gg, v1), (2 / gg - 4 * v1 ** 2) / v1, []
    for ell in (300, 900):
        k = math.sqrt(ell * (ell + 2))
        w = w0 = v1 * np.sqrt(k * k + (3.187 + .789j) * k ** (4 / 3) * s1 ** (2 / 3))
        for _ in range(25):
            z = np.array([w, w + 1e-5])
            d = gg * even(M1, q, ell, z, 3., 1.3 * k) - even(M2, -gg * q, ell, z * gg, 3., 1.3 * k * gg)
            w = w - d[0] * 1e-5 / (d[1] - d[0])
        near.append((w.imag, w.imag / w0.imag))
    want = want and none and near[1][0] > 1.5 * near[0][0] > 1 and .75 < near[0][1] < near[1][1] < 1
    return r_ == 0 and same and want, \
        "an even wave that meets the join comes back (g+1)/(g-1) times as high, and one with energy below nought goes " \
        "on into n.  A hill stands outside the throat, on both sides at once, where q1 q2 < 1/2.  Then short waves " \
        "grow without limit, as the cube root of their number round it (%.1f and %.1f a clock at l = 300 and 900).  " \
        "Above 1/2 no short one grows (g to 10).  Broad ones counted, for (g, q1 q2, [l = 2, l = 4]): " % (
            near[0][0], near[1][0]) + ", ".join("%.1f %.1f %s" % (a, b, c) for a, b, c in out)


# ------------------------------------------------------------------------------------------- uneven shakes
def fs(r, M, c):
    return 1 - M / r ** 2 + c / r ** 4, 2 * M / r ** 3 - 4 * c / r ** 5, -6 * M / r ** 4 + 20 * c / r ** 6


def mat(r, w, k2, M, c, bad=1.):
    """slopes of (h, b, u, A, B): dr^2/f part u, dt dr part b, sphere part h, light's A_t, A_r; h_tt = f(u + 2h)"""
    F, F1, F2 = fs(r, M, c)
    w = np.atleast_1d(np.asarray(w, complex))
    m = np.zeros((len(w), 5, 5), complex)
    m[:, 0, 0] = -1 / r + F1 / (2 * F)
    m[:, 0, 1] = 1j * (-3 * F1 * r ** 5 - F2 * r ** 6 + 8 * c + k2 * r ** 4) / (6 * r ** 6 * w)
    m[:, 0, 2] = 1 / (2 * r)
    m[:, 1, 0], m[:, 1, 1], m[:, 1, 2] = -4j * w / F, -1 / r - F1 / F, -1j * w / F
    m[:, 1, 4] = 12 * c / r ** 3 * bad
    m[:, 2, 1] = -1j * F1 / (r * w) - 1j * F2 / (3 * w) + 8j * c / (3 * r ** 6 * w) + 1j * k2 / (3 * r ** 2 * w) \
        - 1j * w / F
    m[:, 2, 2], m[:, 2, 3] = -F1 / F, 12 * c / (F * r ** 3)
    m[:, 3, 0], m[:, 3, 4] = 4 / r ** 3, 1j * F * k2 / (r ** 2 * w) - 1j * w
    m[:, 4, 3], m[:, 4, 4] = -1j * w / F ** 2, -1 / r - F1 / F
    return m


def con(r, w, k2, M, c):
    """the one rule without slopes"""
    F = fs(r, M, c)[0]
    w = np.atleast_1d(np.asarray(w, complex))
    q = np.zeros((len(w), 5), complex)
    q[:, 0] = 2 * (12 * M * c * r ** 2 + M * k2 * r ** 6 - 9 * c ** 2 - c * k2 * r ** 4 - 18 * c * r ** 4 - k2 * r ** 8
                   + 3 * r ** 10 * w ** 2 + 3 * r ** 8) / (3 * r ** 2 * (F * r ** 4) ** 2)
    q[:, 1] = -1j * (-M * k2 * r ** 2 + 2 * c * k2 + 3 * r ** 6 * w ** 2) / (3 * r ** 7 * w * F)
    q[:, 2] = (6 * M * r ** 2 - 9 * c + k2 * r ** 4 - 3 * r ** 4) / (3 * r ** 6 * F)
    q[:, 3], q[:, 4] = -12 * c / (F * r ** 4), -4j * c * k2 / (r ** 5 * w)
    return q


def linear_laws():
    """all linear laws of a small uneven shake, from the curvature: a list in the jets of a, b, u, h, A, B"""
    r, w, k2, ka = sp.symbols("r w k2 kappa")
    E, S, Sp, ct, sn, ct2, sn2 = sp.symbols("E S Sp ct sn ct2 sn2")
    FF = sp.symbols("F0:5")
    J = {n: sp.symbols(" ".join(n + str(i) for i in range(4))) for n in ("a", "b", "u", "h", "A", "B")}
    f, N = FF[0], range(5)

    def d(x, i):
        if x == 0 or i == 4:
            return sp.S(0)
        if i == 0:
            return sp.diff(x, E) * (-sp.I * w * E)
        if i == 1:
            s = sp.diff(x, r) + sum(sp.diff(x, FF[q]) * FF[q + 1] for q in range(4))
            return s + sum(sp.diff(x, j[q]) * j[q + 1] for j in J.values() for q in range(3))
        if i == 2:
            return sp.diff(x, S) * Sp + sp.diff(x, Sp) * (-k2 * S - 2 * ct * Sp) + sp.diff(x, ct) * (-1 - ct ** 2) \
                + sp.diff(x, sn) * sn * ct
        return sp.diff(x, ct2) * (-1 - ct2 ** 2) + sp.diff(x, sn2) * sn2 * ct2
    a, b, u, h, A, B = [J[n][0] for n in ("a", "b", "u", "h", "A", "B")]
    H = S * E
    g0 = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sn ** 2, r ** 2 * sn ** 2 * sn2 ** 2)
    g1 = sp.zeros(5)
    g1[0, 0], g1[0, 1], g1[1, 0], g1[1, 1] = f * a * H, b * H, b * H, u / f * H
    for i in (2, 3, 4):
        g1[i, i] = 2 * h * H * g0[i, i]
    i0 = sp.diag(*[1 / g0[i, i] for i in N])
    i1 = -i0 * g1 * i0
    low = lambda g: [[[(d(g[l, j], k) + d(g[l, k], j) - d(g[j, k], l)) / 2 for k in N] for j in N] for l in N]
    L0, L1 = low(g0), low(g1)
    G0 = [[[sp.cancel(i0[i, i] * L0[i][j][k]) for k in N] for j in N] for i in N]
    G1 = [[[sp.expand(sum(i0[i, l] * L1[l][j][k] + i1[i, l] * L0[l][j][k] for l in N)) for k in N] for j in N]
          for i in N]

    def ric(i, j):
        s = 0
        for l in N:
            s += d(G1[l][i][j], l) - d(G1[l][i][l], j)
            for m in N:
                s += G1[l][i][j] * G0[m][l][m] + G0[l][i][j] * G1[m][l][m] - G1[l][i][m] * G0[m][j][l] \
                    - G0[l][i][m] * G1[m][j][l]
        return s
    F0, F1 = sp.zeros(5), sp.zeros(5)
    F0[0, 1], F0[1, 0] = 1 / r ** 3, -1 / r ** 3
    At, Ar = A * H, B * H
    for (i, j, x) in ((0, 1, d(Ar, 0) - d(At, 1)), (0, 2, -d(At, 2)), (1, 2, -d(Ar, 2))):
        F1[i, j], F1[j, i] = x, -x
    T0 = F0 * i0 * F0.T
    T1 = F1 * i0 * F0.T + F0 * i1 * F0.T + F0 * i0 * F1.T
    s0 = sum(i0[i, i] * T0[i, i] for i in N)
    s1 = sum(i0[i, j] * T1[i, j] + i1[i, j] * T0[i, j] for i in N for j in N)
    out = [ric(i, j) - ka * (T1[i, j] - (g0[i, j] * s1 + g1[i, j] * s0) / 6)
           for i, j in ((0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (3, 3))]
    vol = r ** 3 * sn ** 2 * sn2
    tr = sum(i0[i, i] * g1[i, i] for i in N)
    U0 = i0 * F0 * i0
    U1 = i1 * F0 * i0 + i0 * F1 * i0 + i0 * F0 * i1
    out += [sum(d(vol * (U1[i, q] + tr / 2 * U0[i, q]), i) for i in N) / vol for q in (0, 1, 2)]
    names = [r, w, k2, ka, E, S, Sp, ct, sn, ct2, sn2] + list(FF)
    names += [x for n in ("a", "b", "u", "h", "A", "B") for x in J[n]]
    return sp.lambdify(names, out, "numpy")


def c12(mut=False):
    law = linear_laws()
    rng, worst = np.random.default_rng(4), 0.
    for _ in range(4):
        r, M, c, k2 = rng.uniform(1.2, 3), rng.uniform(-.5, .9), rng.uniform(-.4, .6), float(rng.integers(2, 6) * 5)
        w = complex(rng.uniform(.5, 2), rng.uniform(.1, 1))
        bad = 1.1 if mut else 1.
        m = lambda x: mat(x, w, k2, M, c, bad)[0]
        q = con(r, w, k2, M, c)[0]
        y = rng.normal(size=5) + 1j * rng.normal(size=5)
        y[0] -= (q @ y) / q[0]
        e = 1e-5
        y1 = m(r) @ y
        y2 = (m(r + e) - m(r - e)) / (2 * e) @ y + m(r) @ y1
        jets = []
        for lst in ([z[2] + 2 * z[0] for z in (y, y1, y2)], [z[1] for z in (y, y1, y2)], [z[2] for z in (y, y1, y2)],
                    [z[0] for z in (y, y1, y2)], [z[3] for z in (y, y1, y2)], [z[4] for z in (y, y1, y2)]):
            jets += list(lst) + [0.]
        F = [float(x) for x in (lambda s: [sp.diff(1 - M / s ** 2 + c / s ** 4, s, i).subs(s, r) for i in range(5)])(
            sp.Symbol("s"))]
        th, ph = 1.1, .7
        v = law(r, w, k2, 6 * c, 1., .37, -.52, 1 / math.tan(th), math.sin(th), 1 / math.tan(ph), math.sin(ph), *F,
                *jets)
        size = max(abs(z) for z in jets)
        worst = max(worst, max(abs(z) for z in v) / size)
    return worst < 1e-4, "uneven shakes: my five slopes and one rule obey all ten linear laws, written out from the " \
        "curvature, at random places (worst miss %.0e)" % worst


def dying(M, c, ell, w, wm, R=12.):
    """the two uneven shakes that die out, at the join"""
    k2 = ell * (ell + 2)
    g = grid(M, c, wm, R, 1.)
    m, q = mat(R, w, k2, M, c), con(R, w, k2, M, c)
    F = fs(R, M, c)[0]
    aim = -1.5 / R - np.sqrt(k2 / R ** 2 / F - (w / F) ** 2 + 0j)
    U = np.zeros((len(w), 5, 2), complex)
    for n in range(len(w)):
        B = np.linalg.svd(q[n][None, :])[2][1:].conj().T
        e, v = np.linalg.eig(B.conj().T @ m[n] @ B)
        u = B @ v[:, np.argsort(abs(e - aim[n]))[:2]]
        U[n] = u @ np.linalg.inv(u[[0, 3]])
    f = lambda r, U: mat(r, w, k2, M, c) @ U - (1j * w / fs(r, M, c)[0])[:, None, None] * U
    for a, b in zip(g[:-1], g[1:]):
        h = b - a
        k1 = f(a, U)
        k_ = f(a + h / 2, U + h / 2 * k1)
        k3 = f(a + h / 2, U + h / 2 * k_)
        U = U + h / 6 * (k1 + 2 * k_ + 2 * k3 + f(b, U + h * k3))
    return U


def rules(M, c, ell, w, U):
    """at the join, for the two shakes and the join's own shift: clock, size, four bends, light's two"""
    k2, (f, F1, F2), n = ell * (ell + 2), fs(1., M, c), len(w)
    X, Y = np.zeros((n, 5, 3), complex), np.zeros((n, 5, 3), complex)
    X[:, :, :2], Y[:, :, :2] = U, mat(1., w, k2, M, c) @ U
    h, b, u, A, B = [X[:, j] for j in range(5)]
    h1, _, u1, A1, _ = [Y[:, j] for j in range(5)]
    z, W, s, a = np.zeros((n, 3), complex), w[:, None], math.sqrt(f), u + 2 * h
    z[:, 2] = 1
    return (a - F1 * z / f, h + z,
            (f * (2 * f * (u1 + 2 * h1) + F1 * u + 2 * F1 * a - 2 * F2 * z + 4j * b * W) - F1 ** 2 * z + 4 * z * W ** 2)
            / (4 * s * f),
            (-f * b + 2j * z * W) / (2 * f),
            (f * (-u + 4 * h + 2 * h1 + 2 * z) + F1 * z + 2 * k2 / 3 * z) / (2 * s), z / s,
            (z - A) / s, (u - a - 6 * h + 2 * (A1 + 1j * B * W)) / 2)


def table(g, v1, ell, w, wm, sign=-1):
    Q, M1, M2 = turned(g, v1)
    w = np.atleast_1d(np.asarray(w, complex))
    r1 = rules(M1, Q, ell, w, dying(M1, Q, ell, w, wm))
    r2 = rules(M2, -g * Q, ell, w * g, dying(M2, -g * Q, ell, w * g, wm * g))
    t = np.zeros((len(w), 8, 6), complex)
    for j, s in enumerate((1, 1, g, g, g, g, sign, 1)):
        t[:, j, :3], t[:, j, 3:] = -s * r1[j], r2[j]
    return t


def root(g, v1, ell, w, wm=None, sign=-1):
    """a growing shake near w: six of the eight rules are solved; returns it and how well all eight then hold"""
    wm = wm or 1.3 * math.sqrt(ell * (ell + 2)) + 1
    for _ in range(40):
        D = np.linalg.det(table(g, v1, ell, [w, w + 1e-5], wm, sign)[:, [0, 1, 4, 5, 6, 7]])
        dw = D[0] * 1e-5 / (D[1] - D[0])
        w = w - dw * min(1, .2 / abs(dw))
        if not w.imag > 1e-3:
            raise ValueError("no growing shake here")
        if abs(dw) < 1e-9:
            break
    s = np.linalg.svd(table(g, v1, ell, [w], wm, sign)[0], compute_uv=False)
    return w, s[-1] / s[-2]


FOUND = ((1.2, .9, 2, 1.312 + .069j), (1.2, 1.0, 4, 1.993 + .042j), (1.5, .5, 2, 1.095 + .191j),
         (2., 1.1, 3, .959 + .131j), (3., .3, 2, .688 + .236j), (1.2, .3, 2, 1.16 + .206j))
SWEEP = ((1.05, (1.,)), (1.1, (.9, 1.1)), (1.2, (.3, .5, .7, .9, 1., 1.1)), (1.3, (.9, 1.)),
         (1.5, (.3, .5, .7, .9, 1.1)), (2., (.3, .5, .7, .9, 1.1)), (3., (.3, .5, .7)))


def sweep():
    """the growing uneven shakes at 24 settings: least singular value on a net, then roots"""
    net = (.012, .03, .07, .14, .25, .45, .8, 1.4)
    for g, vs in SWEEP:
        for v1 in vs:
            best = {}
            for ell in (2, 3, 4, 5, 6, 8):
                k = math.sqrt(ell * (ell + 2))
                re = np.arange(1e-4, 1.25 * k + .5, .09)
                wm = 1.25 * k + 2
                Z = []
                for b in net:
                    t = table(g, v1, ell, re + 1j * b, wm)
                    for j in (slice(0, 3), slice(3, 6)):
                        t[:, :, j] = t[:, :, j] / np.linalg.norm(t[:, :, j], axis=1, keepdims=True)
                    t = t / np.linalg.norm(t, axis=2, keepdims=True)
                    s = np.linalg.svd(t, compute_uv=False)
                    Z.append(s[:, -1] / s[:, -3])
                Z = np.array(Z)
                for a in range(len(net)):
                    for b in range(len(re)):
                        if Z[a, b] < .1 and Z[a, b] == Z[max(a - 1, 0):a + 2, max(b - 1, 0):b + 2].min():
                            try:
                                z, miss = root(g, v1, ell, re[b] + 1j * net[a], wm)
                            except (ValueError, np.linalg.LinAlgError):          # the walk left the upper half
                                continue
                            if z.imag > .004 and miss < 1e-4:
                                best[round(z.imag, 3)] = "at l = %d, w = %.3f" % (ell, abs(z.real))
            top = max(best) if best else 0
            print("g %.2f q1 %.1f: fastest %.3f a clock %s" % (g, v1, top, best.get(top)), flush=True)


def c13(mut=False):
    ok, seen = True, []
    for g, v1, ell, w in FOUND:
        z, miss = root(g, v1, ell, w, sign=1 if mut else -1)
        ok = ok and abs(z - w) < 2e-3 and miss < 1e-7
        seen.append(1 / z.imag)
    return ok, "uneven shakes of the turned coin grow at each of 24 settings (--sweep: g 1.05 to 3, q1 0.3 to 1.1): " \
        "e-fold in %.0f to %.0f of our clocks here.  At each the two rules I left out hold by themselves" % (
            min(seen), max(seen))


def c14(mut=False):
    # K2_ab = g K1_ab at the join, so its own bend obeys R = 2 eps g/(g-1); short ripples: C^ab d_a d_b = 0,
    # C = K g_ab - K_ab: 3v w^2 = (N'/N + 2v) k^2, with a N'/N = (1/g - v^2)/v
    g, v = sp.symbols("g v", positive=True)
    Q = 1 - 1 / g
    rate = sp.simplify((1 + v ** 2 - Q) / v - 2 * v)     # a N'/N at the throat with lines
    speed2 = sp.simplify((rate + 2 * v) / (3 * v))
    ok = sp.simplify(speed2 - (1 + 1 / (g * v ** 2)) / 3) == 0
    gg, vv, got = 1.5, .9, []
    for ell, w in ((8, 4.274 + .041j), (16, 9.542 + .0147j), (30, 19.07 + .0024j)):
        k = math.sqrt(ell * (ell + 2))
        z = root(gg, vv, ell, w, wm=.8 * k)[0]
        got.append((ell, z.real / k / vv, 1 / z.imag))
    top = math.sqrt((1 + 1 / (gg * vv ** 2)) / 3) * (1 if not mut else .8)
    gap = [(top - x[1]) * math.sqrt(x[0] * (x[0] + 2)) for x in got]
    near = got[0][1] < got[1][1] < got[2][1] < top and all(0 < x < 4 for x in gap)
    return ok and near, "short ripples run at speed^2 (1 + 1/(q1 q2))/3: real always, no faster than light for " \
        "q1 q2 >= 1/2.  g = 1.5, q1 = 0.9: %s of light's against %.3f for the shortest; the short ones hardly " \
        "grow: e-fold in %s clocks" % (", ".join("%.2f (l = %d)" % (b, a) for a, b, _ in got), top,
                                 ", ".join("%.0f" % x[2] for x in got))


def c15(mut=False):
    # pairs made at the join, one wave below nought in n and one above in ours: n = |r|^2 - 1 for every wave
    out = []
    E = 3 * math.pi / 8 * RATIO ** 3                     # in hbar c/a
    for T in WRITE:
        g = 2.
        n = 4 * g / (g - 1) ** 2 * (1 if not mut else 1e-60)
        # power = 5 kinds x area 2 pi^2 x n x int d3k w dw/(2 pi)^4 = n x^5/(6 pi), x = shortest wave number allowed
        x = (E * 6 * math.pi / (n * T)) ** .2
        out.append(x)
    return .3 < out[1] < out[0] < 6, \
        "a join to turned gravity makes waves out of nothing in pairs.  They carry off E in a write unless gravity " \
        "is turned only for wave numbers under %.1f to %.1f over the throat's radius (g = 2): waves as long as it" % (
            tuple(out))


# ------------------------------------------------------------------------------------------- the rest of the lot
def c16(mut=False):
    k1, k2, al = sp.symbols("k1 k2 alpha", positive=True)
    # pull of our plane over 3/(8 pi G5), and 1/G over 1/(2 G5): each side by itself (755, [13])
    pull = sum(k * (1 - sp.Rational(4, 3) * al * k ** 2) for k in (k1, k2))
    loose = sum((1 + 4 * al * k ** 2) / k for k in (k1, k2))
    num = sp.simplify(pull / loose)                      # = (4 pi G/3) sigma; 201's number says k1^2
    plain = sp.simplify(num.subs(al, 0) - k1 * k2) == 0
    e = sp.Symbol("e")
    ser = sp.series(num.subs(k2, k1 * (1 + e)).subs(al, sp.Symbol("x") * e / k1 ** 2) / k1 ** 2, e, 0, 2).removeO()
    x = sp.solve(ser.coeff(e, 1), sp.Symbol("x"))[0]
    hide = [16 / 3 / 4 * (RH[i] / ELL[i]) ** 2 for i in (0, 1)]
    return plain and x == (sp.Rational(3, 16) if not mut else 1), \
        "sigma = 3 c^4/(4 pi G l1 l2) for unlike sides.  If 201's l is our own cell's, the other's is the same: like " \
        "sides.  But the number can hide alpha behind unlikeness: (l1/l2 - 1) = (16/3) alpha/l^2, %.0e and %.0e for " \
        "alpha = r_h^2/4" % tuple(hide)


def c17(mut=False):
    # the bulk's constant is a flux y on each side: k^2 = kb^2 - b y^2; our plane, with a charge q, steps it: x +- q/2
    x, q, b, kb, H = sp.symbols("x q b kb H", positive=True)
    S = sum(sp.sqrt(kb ** 2 - (b if not mut else -b) * (x + s * q / 2) ** 2) for s in (1, -1))
    flat, bow = sp.simplify(S.diff(x).subs(x, 0)), sp.simplify(S.diff(x, 2).subs(x, 0))
    v = float(bow.subs({q: .7, b: 1, kb: 1}))
    k0 = sp.sqrt(kb ** 2 - b * q ** 2 / 4)
    # H^2/k0 = -(bow/2) x^2 at the most; unlikeness = b q x/k0^2
    xx = sp.sqrt(-2 * H ** 2 / (k0 * bow))
    un = sp.simplify(b * q * xx / k0 ** 2)
    val = [float(un.subs({q: t, b: 1, kb: 1, H: 1e-6})) for t in (.1, 1., 1.9)] if v < 0 else [1]
    kk = [math.sqrt(1 - t * t / 4) for t in (.1, 1., 1.9)]
    ok = flat == 0 and v < 0 and all(0 < a <= 2e-6 / k * 1.0001 for a, k in zip(val, kk))
    lim = [2 * HUB * y for y in ELL]
    return ok, "if the bulk's constant is a flux that our plane steps, a still plane pulls hardest with like sides, " \
        "so at a given pull like sides have the least dark energy.  If ours pulls no less than that, its smallness " \
        "keeps the sides alike to 2 H l: %.0e and %.0e.  684 asks for 1e-44 to 1e-51" % tuple(lim)


def c18(mut=False):
    X = sp.symbols("t r th ph ps w1 w2 w3", positive=True)
    t, r, th, ph, ps, w1, w2, w3 = X
    c = sp.Rational(1, 3) if mut else 0
    f = 1 - sp.Rational(1, 2) / r ** 2 + c / r ** 4
    Om = 1 + w1 ** 2 / 3 + w2 ** 2 / 2 + w3 ** 2 / 5 + w1 * w2 / 7 + w3 ** 4 / 9    # any valley
    hat = [-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2, r ** 2 * sp.sin(th) ** 2 * sp.sin(ph) ** 2, 1, 1, 1]
    g = [x / Om ** 2 for x in hat]
    at = {r: sp.Rational(7, 5), th: sp.Rational(9, 8), ph: sp.Rational(4, 5), w1: sp.Rational(1, 3),
          w2: sp.Rational(2, 5), w3: sp.Rational(1, 4)}
    N = range(8)
    d1 = [[sp.diff(g[i], X[k]) for k in N] for i in N]

    def G(i, j, k):                                      # Christoffel of a diagonal shape
        s = 0
        if i == j:
            s += d1[i][k]
        if i == k:
            s += d1[i][j]
        if j == k:
            s -= d1[j][i]
        return s / (2 * g[i])
    T = [[[G(i, j, k) for k in N] for j in N] for i in N]
    num = lambda x: float(sp.N(sp.sympify(x).subs(at)))
    Tn = np.array([[[num(T[i][j][k]) for k in N] for j in N] for i in N])
    Ri = np.zeros((8, 8))
    for i in N:
        for j in range(i, 8):
            s = sum(num(sp.diff(T[l][i][j], X[l])) - num(sp.diff(T[l][i][l], X[j])) for l in N
                    if T[l][i][j] != 0 or T[l][i][l] != 0)
            s += sum(Tn[l, i, j] * Tn[m, l, m] - Tn[l, i, m] * Tn[m, j, l] for l in N for m in N)
            Ri[i, j] = Ri[j, i] = s
    gn = np.array([num(x) for x in g])
    R = sum(Ri[i, i] / gn[i] for i in N)
    ein = Ri - np.diag(gn) * R / 2
    W = (w1, w2, w3)
    H = np.array([[num(6 * sp.diff(Om, a, b) / Om) for b in W] for a in W])
    U = num(3 * Om * sum(sp.diff(Om, a, 2) for a in W) - 21 * sum(sp.diff(Om, a) ** 2 for a in W))
    O2 = num(Om) ** 2
    mat8 = np.zeros((8, 8))
    mat8[5:, 5:] = H
    mat8 -= np.diag(gn) * (O2 * np.trace(H) / 2 + U)
    miss = abs(ein - mat8).max() / abs(ein).max()
    # lines: the 5D bend R = -(2/3) u, u = 3c/r^6 their weight; the hidden parts then have to push -R/2 = u/3 each
    C, M, y = sp.symbols("C M y", positive=True)
    ff = 1 - M / y ** 2 + C / y ** 4
    R5 = -ff.diff(y, 2) - 6 * ff.diff(y) / y + 6 * (1 - ff) / y ** 2
    third = sp.simplify(-R5 / 2 / (3 * C / y ** 6)) == sp.Rational(1, 3)
    return third and miss < 1e-9, "an empty 5D hole under any smooth depth of three thick walls solves all 36 " \
        "parts of the 8D law (miss %.0e).  With lines through the hole it doesn't, unless they also push u/3 across " \
        "each wall; lines of a two-index field push u, of a three-index one -u" % miss


def c19(mut=False):
    q1, q2, g, W, a = sp.symbols("q1 q2 g W a", positive=True)
    # n's gravity g times ours, not turned: d(q1^2) = -W/a^2, d(q2^2) = +g (q2/q1) W/a^2
    d1 = -W / (2 * q1 * a ** 2)
    d2 = (g if not mut else 1) * (q2 / q1) * W / (2 * q2 * a ** 2)
    keep = sp.simplify(d2 + g * d1) == 0                 # q2 + g q1 stays, and with it the bill 2a^2 (q1 + q2/g)
    # whole README at a = 1, Q = 1: q1 from sqrt 2 to 1; colours within X both ways
    most = [(X * 1 - math.sqrt(2) / X) / (math.sqrt(2) - 1) for X in (2, 10)]
    hole = 1.054571817e-34 * 2.99792458e8 / (6.6743e-11 * 9.1093837e-31 ** 2)
    return keep and 5e44 < hole < 6e44 and most[0] < 4, \
        "n's gravity g times ours and drawing: the holder weighs 2a^2 (q1 + q2/g) E, so a strong n spares half " \
        "at most.  The colours spread g times wider: within 2 or 10 times either way only for g below %.1f or %.0f, " \
        "unless as much light comes back as goes.  Without any guess: an electron there isn't a hole itself for g " \
        "below %.0e" % (
            most[0], most[1], hole)


CHECKS = [("1 jump rule", c1), ("2 null energy", c2), ("3 no matter", c3), ("4 steady or whole", c4),
          ("5 its waves", c5),
          ("6 holder, alpha", c6), ("7 bits", c7), ("8 turned", c8), ("9 as strong", c9), ("10 turned back", c10),
          ("11 even shakes", c11), ("12 laws", c12), ("13 uneven", c13), ("14 ripples", c14), ("15 pairs", c15),
          ("16 one number", c16), ("17 least dark", c17), ("18 thick walls", c18), ("19 strong n", c19)]


def run(mut=False):
    good = 0
    for n, f in CHECKS:
        try:
            with np.errstate(all="ignore"):
                ok, text = f(mut)
        except Exception as ex:
            ok, text = False, "raised %s: %s" % (type(ex).__name__, ex)
        good += (not ok) if mut else ok
        if mut:
            print("  mutant %-18s %s" % (n, "NOT CAUGHT" if ok else "caught (%s)" % (
                text[:60] if "raised" in text else "the check fails")))
        else:
            print("  [%s] %s: %s" % ("ok" if ok else "FAIL", n, text))
    print("%s: %d/%d" % ("mutants caught" if mut else "checks", good, len(CHECKS)))
    return good == len(CHECKS)


if __name__ == "__main__":
    if "--time" in sys.argv:
        import time
        for n, f in CHECKS:
            t0 = time.time()
            f()
            print(n, round(time.time() - t0, 2))
    elif "--mutants" in sys.argv:
        sys.exit(0 if run(True) else 1)
    elif "--sweep" in sys.argv:
        sweep()
    else:
        sys.exit(0 if run(False) else 1)
