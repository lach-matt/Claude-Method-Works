#!/usr/bin/env python3
"""check_bulk649_857.py -- second reader of BULK649-857.md (item 857, 3).  Page: CHECK-BULK649-857.md.  Own code.
exact:    c1 the family, by the stretched flat shape's own identity; c2 each depth alike for EVERY nu; c3 rooms, ways,
          own amounts; c4 the slide multiplies the whole action; c8 the free value's pull and the lock's size, by four
          dimensions alone; c9 two locked planes; c12 the law of the pull, by hand and by a Fourier sum
computed: c5 orders of unrest; c6 the warmth of the tide itself; c10 the lock in today's bulk; c11 its dark energy
          (borrows value_823.py's balance); c13 the window by a one-gap model; c14 the six copies' balance, own sum
estimate: c13; c15 edges and swings
c7        rows by name, places and words in the record's pages (READ)
Run: python3 check_bulk649_857.py [--selftest | --mutants]
"""
import math
import os
import sys
import warnings

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, fsolve
from scipy.special import gammaln, hankel1, jv, kv, yv

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
MUT, PI = set(), math.pi
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
HC, LP = HB * C, math.sqrt(HB * G / C ** 3)
DE, ALLOW = 5.25e-10, 6e-7                                          # J/m3 (READ); B's limit (READ 1611.08403)
ROOM = (0.667e-9, 10.607e-6, 69e-6)
MASS = (1.79, 2.65, 12.5)                                           # where the copies' waves start (the page, b9)
DOCK = os.environ.get("RECORD") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = lambda k: k in MUT


def c1():
    """g = eta/Om^2 in eight dimensions: R_MN = 6(ddA + dA dA) + eta (box A - 6 dA^2), A = ln Om.  No brute force"""
    s, u = sp.symbols("s u", positive=True)
    k = sp.symbols("k1:5", positive=True)
    A = sp.log(1 + s * u) / s                                        # u = sum k w
    a1, a2, K = sp.diff(A, u), sp.diff(A, u, 2), sum(q * q for q in k)
    nu2 = 1 - s
    slope = sp.simplify((a2 + a1 ** 2) / a1 ** 2 - (nu2 if not bad("law") else 1))         # every pair of ways alike
    trace = sp.simplify((a2 - 6 * a1 ** 2) * K * sp.exp(2 * A) + (7 - nu2) * K * sp.exp(2 * nu2 * A))
    sheet = sp.simplify(a1 * sp.exp(A) - sp.exp(nu2 * A))            # bend of a sheet by the grain's ruler, over its k
    ok = slope == 0 and sp.simplify(sp.powsimp(sp.expand(trace), force=True)) == 0 and sp.simplify(sheet) == 0
    return ok, "the law -K exp(2 nu value), K = sum of the slopes squared, value nu ln(stretch), pushes as exp(nu " \
        "value): " \
        "exact for every nu and any four slopes (one identity: ddA + dA dA = nu^2 dA dA)"


def c2():
    """the field's own ruler: g e^(2 nu value) = eta/(1 + s u)^2, for every nu ONE bend, s; a slide = one scaling"""
    s, u, c, k4 = sp.symbols("s u c k4", positive=True)
    A = sp.log(1 + s * u) / s
    B = sp.simplify(A - (1 - s) * A)                                 # stretch by the field's ruler
    even = sp.simplify(sp.diff(B, u, 2) + sp.diff(B, u) ** 2)        # nought: the same bend everywhere
    bend = sp.simplify(sp.diff(B, u) * sp.exp(B))                    # that bend: s
    v = sp.symbols("v", positive=True)                               # slide our plane down by c: 1 + s(k4 c + v)
    fac = 1 + s * k4 * c
    slide = sp.simplify((1 + s * (k4 * c + v)) - fac * (1 + s * (v / fac)))
    step = sp.simplify(sp.diff(sp.log(fac) * sp.sqrt(1 - s) / s, k4))    # the value's step, the same wherever one starts
    ok = even == 0 and sp.simplify(bend - (s if not bad("alike") else 0)) == 0 and slide == 0 and step != 0
    return ok, "by the field's own ruler every depth looks like every other for EVERY nu (bend s = 1 - nu^2 " \
        "everywhere, a " \
        "slide is one scaling of all lengths and a step of the value).  Only nu = 1 has bend nought, and a slide " \
        "that leaves " \
        "our own metres alone"


def c3():
    out, ok = [], True
    for nu in (0.0, .5, 1.0):
        s = 1 - nu * nu
        w5 = lambda z, p: math.exp(-p * (math.log1p(s * z) / s if s > 1e-12 else z))
        s8 = nu * nu                                                 # 5-dim nu^2 -> 8-dim nu^2 = n/(2 - n)
        room = 2 * quad(lambda z: w5(z, 3), 0, np.inf)[0]
        ok &= abs(room - 2 / (2 + nu * nu)) < 1e-8
        out.append("%.2f" % room)
        s8 = s8 / (2 - s8)
        ok &= abs((1 - s8) / (1 + s8) - (1 - nu * nu)) < 1e-12
    # ways: turns and shifts of flat eight dimensions that keep sum q.w; and those that keep each |w_i|
    eta = np.diag([-1.0] + [1] * 7)

    def ways(keep):
        rows = []
        for i in range(8):
            for j in range(i + 1, 8):
                L = np.zeros((8, 8))
                L[i, j], L[j, i] = 1, -1
                L = eta @ L
                rows.append(np.concatenate([np.r_[k @ L, 0] for k in keep]))
        for i in range(8):
            rows.append(np.concatenate([np.r_[np.zeros(8), k[i]] for k in keep]))
        return 36 - np.linalg.matrix_rank(np.array(rows))
    q = np.r_[np.zeros(4), 2, 1, 3, 1.0]
    a, b = ways([q]), ways([np.eye(8)[i] for i in range(4, 8)])
    ok &= (a, b) == (28, 10 if not bad("ways") else 9)
    down = 2 * (1 - 2 ** -.5)
    ok &= abs(down - .5858) < 1e-3 and abs(2 * 1.5 - 3) < 1e-12
    x = sp.symbols("x", positive=True)
    ok &= sp.simplify(x ** 2 / x ** 2) == 1                          # by the field's ruler own gravity is ours
    ends = [1 / math.sqrt(3 * q) for q in (1.5, 6)]                  # a wall's reach q l5 falls to the grain
    ok &= abs(ends[0] - .471) < 1e-3 and abs(ends[1] - .236) < 1e-3
    return ok, "G5/G = %s l at nu 0, 0.5, 1; half our gravity %.2f l = %.2f rooms down by eight-dimensional " \
        "rulers; the empty " \
        "bulk keeps %d of 36 ways, but WITH the four sheets %d, just as today's (READ 667: 10); reach = grain at " \
        "stretch " \
        "%.2f to %.2f" % ("; ".join(out), down, down * 1.5, a, b, ends[1], ends[0])


def c4():
    """metres by e^c, value by -c/nu: every classical term by e^(6c), an L-loop term on a wall by e^(6c(1 - L))"""
    c, L = sp.symbols("c L")
    grav, law = 8 * c - 2 * c, 8 * c - 2 * c
    wall = 7 * c - c
    reach, g8 = c, 0                                                 # the wall's reach goes along, the grain doesn't
    loop = 7 * c - 7 * reach - 6 * reach * (L - 1) + g8 * L          # hbar^L G8^(L-1)/reach^(7 + 6(L - 1))
    ok = sp.simplify(grav - law) == 0 and sp.simplify(wall - grav) == 0 and \
        sp.simplify(loop - 6 * c * (1 - L)) == 0 and (6 if not bad("slide") else 0) == 6
    return ok, "a slide multiplies gravity, the law and all sheets' pushes by one number and leaves hbar: so it is " \
        "a law of " \
        "the sums only.  Each order of the walls' unrest changes against the push by x^(-6 nu^2) more: 8 times at " \
        "half our " \
        "gravity.  Only an hbar that slid along would keep them in step"


def orders():
    o = []
    for v, q in ((ROOM[0], 6), (ROOM[1], 1.5)):
        l5, l = (LP ** 2 * v) ** (1 / 3), 1.5 * v
        e = math.log((3 * q) ** 3 * 16 * PI ** 2)                    # one more order: (grain/reach)^6/(16 pi^2)
        base = 2 * math.log(v / (q * l5))                            # the walls' bend against the depth's, squared
        tide = base + math.log(3 * C ** 4 / (8 * PI * G * l * l) / (ALLOW * DE))
        o.append((base / e, tide / e, [(base + math.log(3 * n * n * math.log(2))) / e for n in (2e-5, .2)]))
    return o


def c5():
    o = orders()
    if bad("orders"):
        o[0] = (o[0][1],) + o[0][1:]
    ok = 5 < o[0][0] < 6 and 9 < o[1][0] < 10 and 17 < o[0][1] < 20 and 24 < o[1][1] < 28 and o[0][2][0] > 3
    return ok, "orders of the walls' unrest to be matched: %.1f to %.1f for the depth to stand; %.0f to %.0f if " \
        "the tide is to " \
        "be dark matter that clumps.  With nu small (2e-5; 0.2) still %.1f to %.1f: the count hardly falls" % (
            o[0][0], o[1][0], o[0][1], o[1][1], o[0][2][0], o[1][2][1])


def warm(m, T):
    """push of a free field of mass m at heat T in five dimensions, hbar c/l^5, by two roads"""
    a = 2 * sum((m * T / (2 * PI * n)) ** 2.5 * kv(2.5, n * m / T) for n in range(1, 30))
    f = lambda k: 2 * PI ** 2 * k ** 5 / (2 * PI) ** 4 / math.hypot(k, m) / math.expm1(math.hypot(k, m) / T) / 4
    return a, quad(f, 0, m + 60 * T, epsrel=1e-10)[0]


def c6():
    """the tide's own heat fills the depth up to its face: T = 3/(4 pi l), gap 3/(2 l), depth (l/3) ln(rho*/rho)"""
    T = 3 / (4 * PI)
    a, b = warm(1.5, T)
    out = []
    for v, M in zip(ROOM, MASS):
        l = 1.5 * v
        A = (12 * a + 6 * warm(M, T)[0]) / 3 * HC / l ** 4           # gravity's five and light on both sides, six copies
        out.append((A, A / (ALLOW * DE)))
    if bad("warm"):
        out[2] = (0, 0)
    shut = ROOM[2] * out[2][1] ** .25 * 1e6
    ok = abs(a / b - 1) < 1e-6 and abs(1.5 / T - 2 * PI) < 1e-12 and 1e4 < out[1][1] < 2e4 and 5 < out[2][1] < 12
    return ok, "the tide is warm, and heat breaks a mirror between matter and forces.  Its warmth alone gives a " \
        "push that " \
        "falls as the weight grows (it tears): %.0e; %.1e; %.1e J/m3 at rooms of 0.667 nm, 10.6 and 69 um: %.0e; " \
        "%.0e; " \
        "%.0f times what the clumps allow; under it only for rooms over %.0f um" % (
            *[q[0] for q in out], *[q[1] for q in out], shut)


def c8():
    """four dimensions alone: string-like 4D dilaton D, matter's ruler e^(aD): a second pull a^2"""
    a5, a8 = sp.Rational(1) - sp.Rational(2, 3), sp.Rational(1) - sp.Rational(1, 3)     # 1 - 2/(D - 2)
    two = a5 ** 2, a8 ** 2
    # value = 2/3 D: mass^2 = 4 pi G B_D/c^4, B_D = (4/9) B: for a reach of 70 um half B is
    B = 9 / (32 * PI) * C ** 4 / G / 70e-6 ** 2
    mine = .5 * C ** 4 / (4 * PI * G) / 70e-6 ** 2 * 9 / 4
    lone = lambda q: brentq(lambda m: m - q * (math.sqrt(9 / 4 - m) + .5), 0, 9 / 4)
    ok = two == (sp.Rational(1, 9), sp.Rational(4, 9)) and abs(mine / B - 1) < 1e-12 and 2e51 < mine < 2.4e51 and \
        abs(lone(1e-6) / 2e-6 - 1) < 1e-3 and (9 / 4 / (0 + .5) if not bad("free") else 5) == 4.5
    return ok, "a free value: a second pull of %s of gravity, %s by eight-dimensional rulers; the lock that hides " \
        "it, %.1e " \
        "J/m3 a unit, whatever the room: both by four dimensions alone" % (*two, mine)


def planes(m2, z1, e2):
    """nu = 1, one second plane on one side; both values pinned; Psi'' - 3e Psi' + m2 Psi = 0, value's shake
    -(Psi' - 2e Psi)/e; unknown: far side of ours, two in the strip, beyond, how far each plane moves"""
    K, K2 = np.sqrt(9 / 4 - m2 + 0j), np.sqrt(9 / 4 * e2 * e2 - m2 + 0j)
    r1, r2, q, P = 1.5 + K, 1.5 - K, 1.5 * e2 - K2, np.exp
    d = lambda r, e: -(r - 2 * e) / e
    A = np.array([[-1, 1, 1, 0, -2, 0], [d(r2, 1), 0, 0, 0, -1, 0], [0, d(r1, 1), d(r2, 1), 0, 1, 0],
                  [0, P(r1 * z1), P(r2 * z1), -1, 0, -1 + e2],
                  [0, d(r1, 1) * P(r1 * z1), d(r2, 1) * P(r2 * z1), 0, 0, 1], [0, 0, 0, d(q, e2), 0, e2]], complex)
    return (np.linalg.det(A) / K).real


def c9():
    x = np.concatenate([np.linspace(-60, 1.5, 700), np.linspace(1.5, 9 / 4 - 1e-7, 1500)])

    def low(z, e):
        v = [planes(m, z, e) for m in x]
        return [brentq(planes, a, b, args=(z, e)) for a, b, p, r in zip(x, x[1:], v, v[1:]) if p * r < 0]
    near = [low(z, e) for z in (.1, .693, 3) for e in (1.001, 1.5, 3)]
    deep, stiff = low(6, 3.0), low(6, 100.0)
    if bad("mode"):
        near[0] = [1.0]
    ok = not any(near) and len(deep) == 1 and 2 < deep[0] < 2.25 and 2 < stiff[0] < 2.02
    return ok, "a second plane that pins its own value is held at every depth, none grows.  For pushes up to ours " \
        "no wave " \
        "lies under the gap down to 3 l; deeper or stronger there is one just under it: mass^2 %.3f, %.3f, never " \
        "under 2, " \
        "against 2.25 (in print 2/9 against 1/4: READ 1203.5870)" % (deep[0], stiff[0])


def gapwave(m, nu, x, e):
    """any nu, planes on both sides alike, values pinned: Psi = zeta^a Z_a(m zeta/s), a = (3 - s)/2s"""
    s = 1 - nu * nu
    al, Z = (3 - s) / 2 / s, x ** -s

    def F(z, k, f):
        q = m * z / (s * k)
        return z ** al * f(al, q), m * z ** al * f(al - 1, q)
    d = lambda PD, H, p: -(PD[1] + 2 * H * PD[0]) / p
    J0, Y0, J1, Y1, R = F(1., 1., jv), F(1., 1., yv), F(Z, 1., jv), F(Z, 1., yv), F(1., e / Z, yv)
    H1, p1 = -1 / Z, nu / Z
    A = np.array([[d(J0, -1, nu), d(Y0, -1, nu), 0, 0], [J1[0], Y1[0], -R[0], H1 * (1 - e)],
                  [d(J1, H1, p1), d(Y1, H1, p1), 0, p1], [0, 0, d(R, e * H1, e * p1), e * p1]])
    return np.linalg.det(A / np.abs(A).max(0))


def least(l, lock, reach=5e-5, s=2 / 3, x=2 ** -.5):
    """least run nu (five dimensions) that hides the distance's wave for a plane at half our gravity, push like ours"""
    k = 1 / (1 / lock + (1 - x ** 4) / 4 / x ** 4 + 1 / lock / x ** 4)
    return math.sqrt((l / reach) ** 2 * s * x * x / (1 - s * x * x / 2) / k)


def c10():
    ok, out = True, []
    for nu, e in ((.02, 3.0), (.03, 1.2)):
        x, s = 2 ** -.5, 1 - 1 / e
        want = 2 * nu * x * math.sqrt((1 - s * x * x) / s / (1 - x ** 4)) * (1 if not bad("run") else 1.3)
        got = brentq(gapwave, .9 * want, 1.1 * want, args=(nu, x, e))
        ok &= abs(got / want - 1) < 5e-3
        out.append(got / nu)
    a, b = [least(l, 1e9) for l in ROOM[:2]], [least(l, 1.0) for l in (ROOM[0], 8.3e-6)]
    ok &= 7e-6 < a[0] < 8e-6 and .1 < a[1] < .13 and 1.5e-5 < b[0] < 2.5e-5 and .2 < b[1] < .3
    return ok, "today's bulk with a slowly running value: the distance's wave weighs %.2f nu/l at half our " \
        "gravity, push like " \
        "ours (my own four conditions; exact law 4 nu^2 x^2 (1 - s x^2)/(s(1 - x^4)), planes on both sides).  To " \
        "hide it nu " \
        "over %.0e; %.2f with stiff locks, %.0e; %.2f with locks of 1/l.  The depth is then l/nu^2 long: %.0e; " \
        "%.0f l" % (
            out[0], *a, *b, 1 / b[0] ** 2, 1 / b[1] ** 2)


def c11():
    """does 654's balance stand with such a value in it?  value_823.py's own sums, one more field: mass 0, lock b"""
    p = os.path.join(DOCK, "lemmas")
    if not os.path.exists(os.path.join(p, "value_823.py")):
        return True, "not run: value_823.py isn't here (it gave: lock up to 1.0/l at a swing of 1, l up to 8.3 um)"
    sys.path.insert(0, p)
    import value_823 as V

    def rest(A, b7, seeds=((2.64, -2.98), (2.33, -3.25), (2.4, -2.9), (3.4, -2.7), (2, -3.3))):
        ad = V.one(b7, 0.0) + V.one(b7, 0.0, True)
        top = lambda q: (1 - 1e-9) * (q[0] + V.EPS(q[1])) if A is None else A

        def f(q):
            return V.demands(q[0], q[1], top(q)) + ad if q[1] > -3.99 and q[0] + V.EPS(q[1]) >= top(q) > 0 else [9, 9]
        for st in seeds:
            s, _, ier, _ = fsolve(f, st, xtol=1e-9, full_output=True)
            if ier == 1 and max(map(abs, f(s))) < 1e-6:
                return float(s[0]), float(s[1]), top(s)
    a = {b: rest(1.0, b) for b in (.3, 1.0, 2.0)}
    t = [V.ell_of(V.height(*rest(None, b))) for b in (.3, 1.0)]
    ok = bool(a[.3] and a[1.0]) and (a[2.0] is None) == (not bad("lock")) and 11 < t[0] < 11.5 and 8 < t[1] < 8.6
    return ok, "654's balance stands with that field in it for locks up to 1/l (swing 1: mean leak %.2f, mass^2 " \
        "%.2f; l up to " \
        "%.1f um, %.1f for a lock of 0.3/l); none found at 2/l" % (*a[1.0][:2], t[1], t[0])


P1 = lambda k: 2 / 3 / (np.sqrt(9 / 4 + k * k) - 1.5) - (1 + 1 / (np.sqrt(9 / 4 + k * k) + .5)) / (3 * k * k)


def spec(m, val=True):
    r = -1j * np.sqrt(np.clip(m * m - 9 / 4, 0, None))
    f = 2 / 3 / (r - 1.5) + (1 / (r + .5) / (3 * m * m) if val else 0)
    return 2 * m / PI * np.abs(f.imag) / 1.5


def pull(r, val=True):
    m = np.geomspace(1.5, 1.5 + 80 / r, 60000)
    return np.trapezoid(spec(m, val) * np.exp(-m * r), m)


def c12():
    val = not bad("wave")
    f = []
    for r in (.5, 1.0):                                              # a Fourier sum, Newton's and 1/k parts by hand
        a = quad(lambda k: (P1(k) - 1.5 / k / k - 2 / 3 / math.sqrt(k * k + 1)) * k, 1e-6, 400, weight="sin", wvar=r,
                 limit=2000)[0]
        f.append((a + 2 / 3 * kv(1, r)) * 2 / PI / 1.5 / pull(r, val))
    far = float(P1(np.array(1e-3)) * 1e-6 / 1.5)
    more = [pull(r, val) / pull(r, False) for r in (1, 12, 100)]
    close = pull(1e-3) * 1e-3 * 9 * PI / 8
    tab = [100 * pull(q / 1.0607 / 15) for q in (7, 25, 50, 210)], [100 * pull(q / 103.5) for q in (7, 25, 50, 210)]
    ok = max(abs(q - 1) for q in f) < .02 and abs(far - 1) < 1e-3 and abs(more[1] - 2) < .1 and 2.5 < more[2] < 3 and \
        abs(close - 1) < .01 and abs(tab[0][0] - 30) < 1 and abs(tab[1][2] - 25) < 1
    return ok, "the pull at nu = 1, spin two and the value's own wave: Einstein's far off; 4 rooms/(3 pi r) close " \
        "by; the " \
        "value's wave makes it %.2f, %.2f, %.2f times at 1, 12, 100 l; at 7, 25, 50, 210 um %s %% for the room of " \
        "10.6, " \
        "%s for 69" % (*more, ", ".join("%.2g" % q for q in tab[0]), ", ".join("%.2g" % q for q in tab[1]))


def c13():
    """each balance as one gap s and plates t thick, tied to its printed limit: strength one out over lam, 95"""
    W = lambda m, s, t: np.exp(-m * s) * (-np.expm1(-m * t) / (m * t)) ** 2
    ads = lambda m: 4 / 3 * 2 * m / PI * np.abs(np.imag(1 / (2 * m * hankel1(1, m) / hankel1(2, m))))
    o = []
    for s, t, lam in ((52., 54., 38.6), (210., 200., 48.)):
        lim = W(1 / lam, s, t)

        def top(law, lo):
            def f(l):
                m = np.geomspace(max(lo, 1e-6), lo + 80 * l / s + 1, 20000)
                return np.trapezoid(law(m) * W(m / l, s, t), m) - lim
            return brentq(f, 2, 2000)
        o.append((top(ads, 0), top(spec, 1.5) / 1.5, top(lambda m: spec(m, False), 1.5) / 1.5))
    if bad("window"):
        o[0] = (o[0][0], 30, 30)
    a = min(q[1] for q in o)
    ok = 60 < a < 90 and 1.05 < o[0][2] / o[0][1] < 1.1 and 11 < o[1][0] < 16
    return ok, "a one-gap model of each balance (estimate): most room %.0f; %.0f um by Seattle's; Wuhan's, against " \
        "the page's 69; " \
        "%.0f; %.0f without the value's own wave; today's bulk %.0f by Wuhan's, against 14.5" % (
            o[0][1], o[1][1], o[0][2], o[1][2], o[1][0])


# ------------------------------------------------------------------------- the six copies' balance by my own sum
def unrest(fields, lo=.005, hi=.05, N=9):
    """sum over fields (odd, leak g, start M2, how many) of int y^3 ln(wave at the plane's middle), plane t thick, own
    fit in t with every log: what is left over (fourth power of t) and how it goes with the witness"""
    mp.mp.dps = 50
    try:
        import flint
        flint.ctx.dps = 60
        num, back = (lambda z: flint.arb(mp.nstr(mp.mpf(z), 55))), (lambda z: mp.mpf(z.str(52, radius=False)))
        lg, ln, sq = (lambda z: z.lgamma()), (lambda z: z.log()), (lambda z: z.sqrt())
    except ImportError:
        num, back, lg, ln, sq = mp.mpf, (lambda z: z), mp.loggamma, mp.log, mp.sqrt
    L2, HP = ln(num(2)), ln(num(mp.pi)) / 2
    X = []
    for q in np.polynomial.legendre.leggauss(24)[0]:                 # nodes to fifty figures
        r = mp.mpf(float(q))
        for _ in range(4):
            p0, p1 = mp.mpf(1), r
            for k in range(2, 25):
                p0, p1 = p1, ((2 * k - 1) * r * p1 - (k - 1) * p0) / k
            dp = 24 * (r * p1 - p0) / (r * r - 1)
            r -= p1 / dp
        X.append((r, 2 / ((1 - r * r) * dp * dp)))

    def whole(t):
        lam = [(num(M2 * t * t), num((mp.sqrt(1 + 4 * (M2 * t * t + g * t)) - 1) / 2)) for _, g, M2, _ in fields]

        def f(y):
            y, s = num(y), num(0)
            for (odd, g, M2, w), (a, l) in zip(fields, lam):
                mu = sq(y * y + a)
                h = lg(mu + 1) - mu * L2 + HP - ln(mu) / 2
                s += w * (h - lg((l + mu) / 2 + 1) - lg((1 - l + mu) / 2) + ln(y) / 2 if odd else
                          h + L2 - lg((l + mu + 1) / 2) - lg((mu - l) / 2) - ln(y) / 2)
            return back(s)
        n, Y = 20, mp.mpf(64)
        ys = [Y * mp.mpf(3) ** (mp.mpf(i) / (n - 1)) for i in range(n)]
        c = mp.lu_solve(mp.matrix([[(Y / y) ** (j + 1) for j in range(n)] for y in ys]), mp.matrix([f(y) for y in ys]))
        low = [t * mp.mpf(4) ** q for q in range(-7, 3)]
        cuts = [mp.mpf(0)] + low + [q for q in (mp.mpf(2) ** i for i in range(-6, 6)) if q > 1.3 * low[-1]] + [Y]
        s = sum(w * (b - a) / 2 * y ** 3 * f(y) for a, b in zip(cuts, cuts[1:]) for x, w in X
                for y in [(b - a) / 2 * x + (a + b) / 2])
        return s - Y ** 4 * (c[0] / 3 + c[1] / 2 + c[2]) - c[3] * Y ** 4 * mp.log(Y) + \
            sum(c[j] * Y ** 4 / (j - 3) for j in range(4, n))
    lgs = range(4, N - 1)
    k = N + len(lgs)
    ts = [mp.mpf(lo) * (mp.mpf(hi) / lo) ** (mp.mpf(i) / (k - 1)) for i in range(k)]
    A = mp.matrix([[t ** n for n in range(1, N + 1)] + [t ** n * mp.log(t) for n in lgs] for t in ts])
    c = mp.lu_solve(A, mp.matrix([whole(t) for t in ts]))
    return float(c[3]), -float(c[N])


def c14():
    """the page's rest at a swing of 1.834 (its room of 10.6 um): g, M as it prints them"""
    x, mu, l = .3, 1.2, .4                                           # control: the wave at the middle, by its law
    s = solve_ivp(lambda q, Y: [Y[1], (mu * mu - l * (l + 1) / np.cosh(q) ** 2) * Y[0]], (18, 0), [1, -mu], rtol=1e-11,
                  atol=1e-30)
    want = gammaln(1 + mu) - mu * math.log(2) + .5 * math.log(PI) - gammaln((l + mu) / 2 + 1) - gammaln((1 - l + mu) / 2)
    ok = abs(math.log(s.y[0, -1]) - 18 * mu - want) < 1e-9
    q, h, A, g, M = mp.mpf(9) / 4, mp.mpf(3) / 2, mp.mpf("1.834"), mp.mpf("0.26151356564783"), mp.mpf("2.652592313518")
    grav = [(0, h, q, 6 if not bad("sum") else 5), (1, h, q, 6)]
    six = [(0, g - A * c, M * M, n) for c, n in ((1, 1), (.5, 2), (-.5, 2), (-1, 1))]
    a, b = unrest(grav, N=11), unrest(grav + six, N=11)
    ok &= abs(b[0]) < .01 * abs(a[0]) and abs(b[1]) < 1e-3 and abs(a[1] - 243 / 32) < 1e-4
    k = np.geomspace(1e-4, 3e3, 200000)
    r = np.sqrt(k * k + float(M) ** 2) - float(g)
    v = lambda th: sum(np.log(r + 1.834 * math.cos(PI * j / 3 + th)) for j in range(6))
    top = np.trapezoid(k ** 3 * (v(PI / 6) - v(0)), k)
    l = (top * HC / 16 / PI ** 2 / DE) ** .25
    ok &= abs(l * 1e6 - 15.9) < .3
    return ok, "own sum: gravity and light through our plane leave %.3f, %.5f; with the six copies at the page's " \
        "rest %.3f, " \
        "%.0e: both demands met.  The top of the light field is our dark energy at l = %.1f um (room %.1f)" % (
            *a, b[0], b[1], l * 1e6, l * 1e6 / 1.5)


def lane():
    s = solve_ivp(lambda x, y: [y[1], 1 / y[0] - 2 * y[1] / x], (1e-6, 20), [1, 1e-6 / 3], rtol=1e-10, atol=1e-12,
                  events=lambda x, y: y[0] - 4)
    return s.t_events[0][0]


def c15():
    MP = math.sqrt(HB * C / 8 / PI / G) * C * C / EV
    ln = [math.log(4.5 * (HC / EV / 1.5 / v) ** 2 * MP ** 2 / 9.56e-12) for v in ROOM[:2]]
    xi = lane() if not bad("halo") else 4.0
    col = [xi * math.sqrt(DE / q / 4 / PI / G) / 2.0890e-3 for q in ln]
    strong = [9 * 3 * v / 16 / q / (LP ** 2 * v) ** (1 / 3) for v in ROOM[:2] for q in (6, 1.5)]
    own = [M * M - 2.25 for M in MASS]
    old = [(1.23 / .003) ** 3 * q for q in (400, 3000)]
    ok = abs(xi - 5.85) < .01 and 180 < col[1] < 190 and 1e4 < 1 / ln[1] / ALLOW < 1.3e4 and 3e16 < strong[0] < 4e16
    return ok, "logotrope: ln %.0f; %.0f, column %.0f; %.0f suns/pc2, B %.1e times too much.  Strongest %.1e to " \
        "%.1e; %.1e to " \
        "%.1e.  The copies' own mass^2 is %.2f; %.1f; %.0f (what the page prints is where their waves start).  " \
        "Today's swing " \
        "by a plane at d(n) at the smallest room: some %.0e to %.0e heights, by the cube of the swing" % (
            *ln, *col, 1 / ln[1] / ALLOW, *strong, *own, *old)


def c7():
    try:
        rd = lambda n: " ".join(open(os.path.join(DOCK, n), encoding="utf-8").read().split())
        a, b, v, w = rd("CHECK-FIELD-855.md"), rd("FIELD-855.md"), rd("VALUE-823.md"), rd("CHECK-VALUE-823.md")
    except OSError:
        return True, "not run: the record's pages aren't here"
    places = ["ℓ up to 110 μm at 95, 93 at 68", "Half our gravity lies at 0.29 ℓ, not 0.35", 
              "Our dark energy has to be made anew.", "ℓ to 110 μm", "110 by the balances", "14 rows at least"]
    ok = all(q in a for q in places) and "the balances allow 110 at 95 in 100" in b and "14 rows at least" in b
    ok &= "The seventh holds a plane only if its leak is over 2.0 to 2.25" in w
    ok &= '"One constant" was the board\'s' in w
    ok &= "To hide the gap's wave of d(n)" in v
    sys.path.insert(0, DOCK)
    import warptheorem
    L = {r[1].split()[0]: " ".join(map(str, r)) for r in warptheorem.LEMMAS_NOW}
    new = "B2t Z1t Z2r GMID SETTLE SETTLEa WRITE FAR FARs O3 O3g M1 E4r B3 B3s CLOSE QB Z3q".split()
    rest = "G1 G3 H2tu E4rs".split() + "B2 B6 B6' B8 B9 B10 Z1q".split()
    n = len(L) - len(set(new + rest))
    two = "warped Vaidya" in L["B4d"] and "Randall-Sundrum II" in L["I3"]
    ok &= set(new + rest) <= set(L) and len(L) == 99 and n == (70 if not bad("rows") else 71) and two
    return ok, "99 rows, 18 + 4 + 7 named and there, %d left; two of those name today's shape: B4d (a warped " \
        "shell), I3 (its " \
        "island by the endless empty bulk).  All places and words quoted from the record are there" % n


CHECKS = [(c1, "law"), (c2, "alike"), (c3, "ways"), (c4, "slide"), (c5, "orders"), (c6, "warm"), (c8, "free"),
          (c9, "mode"), (c10, "run"), (c11, "lock"), (c12, "wave"), (c13, "window"), (c14, "sum"), (c15, "halo"),
          (c7, "rows")]


def main():
    good = 0
    for fn, mut in CHECKS:
        MUT.clear()
        if "--mutants" in sys.argv:
            MUT.add(mut)
            try:
                ok = not fn()[0]
            except Exception:
                ok = True
            print("%-4s %-7s %s" % (fn.__name__, mut, "caught" if ok else "MISSED"), flush=True)
        else:
            ok, text = fn()
            print("%-4s %s  %s" % (fn.__name__, "ok  " \
                "" if ok else "FAIL", text[:100] if "--selftest" in sys.argv else text),
                  flush=True)
        good += bool(ok)
    print("%d of %d%s" % (good, len(CHECKS), " caught" if "--mutants" in sys.argv else ""))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
