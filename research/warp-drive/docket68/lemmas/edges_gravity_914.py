#!/usr/bin/env python3
"""edges_gravity_914.py: gravity at the edges of regions in the bulk (item 914). Own code. Measured numbers are typed in.
  python3 edges_gravity_914.py             prints the numbers
  python3 edges_gravity_914.py --selftest  checks them (g1 to g22)
  python3 edges_gravity_914.py --mutants   breaks each check once and asks that it fails
Words: A = depth factor, k = bend, room = sum of A^2 over the depth, W(p) = the room that a wave of number p = 1/distance
still reaches, L = 1/W (what light feels), P = what weights feel. One arrangement, held fixed for the sum."""
import sys, math
import numpy as np
from scipy.special import kve as kv0, ive as iv0, hankel1, hankel2
from scipy.optimize import minimize
BUG = None
def bug(n): return BUG == n
hb, G, c = 1.054571817e-34, 6.67430e-11, 299792458.0
pc = 3.0856775815e16; Mpc = 1e6 * pc; AU = 1.495978707e11; rsun = 2953.25; H0 = 68.3e3 / Mpc
ELL = (0.667e-9, 10.607e-6); X = 0.0080            # the hint: sky's G / laboratory's G = 1 - X = 0.9920(25)
kve = lambda n, u: kv0(n, u) if u < 1e7 else math.sqrt(math.pi / 2 / u) * (1 + (4 * n * n - 1) / 8 / u)
ive = lambda n, u: iv0(n, u) if u < 1e7 else math.sqrt(1 / 2 / math.pi / u) * (1 - (4 * n * n - 1) / 8 / u)
near = lambda a, b, e: abs(a - b) <= e * max(abs(b), 1e-300)

# ---- gravity's held wave across any row of edges, one side of our plane: S(p) = room still reached (exact, Bessel)
def beyond(p, segs, last):
    A = [1.0]
    for k, d in segs: A.append(A[-1] * math.exp(-k * d))
    a = A[-1]; u = p / (last * a); S = a**3 / p * kve(1, u) / kve(2, u)
    for i in range(len(segs) - 1, -1, -1):
        k, d = segs[i]; Ao, Ai = A[i + 1], A[i]; x = p * S / Ao**3
        if k == 0: t = math.tanh(min(p * d / Ai, 300)); x = (x + t) / (1 + x * t)
        elif k > 0:
            o, n = p / (k * Ao), p / (k * Ai)
            r = math.exp(-2 * (o - n)) * (kve(1, o) - x * kve(2, o)) / (ive(1, o) + x * ive(2, o)) if o - n < 350 else 0.
            x = (kve(1, n) - r * ive(1, n)) / (kve(2, n) + r * ive(2, n))
        else:
            o, n = -p / (k * Ao), -p / (k * Ai)
            r = math.exp(-2 * (n - o)) * (ive(1, o) - x * ive(2, o)) / (kve(1, o) + x * kve(2, o)) if n - o < 350 else 0.
            x = (ive(1, n) - r * kve(1, n)) / (ive(2, n) + r * kve(2, n))
        S = Ai**3 / p * x
    return S
def room(segs, last):
    a, R = 1.0, 0.0
    for k, d in segs:
        R += a * a * d if k == 0 else a * a * (1 - math.exp(-2 * k * d)) / (2 * k); a *= math.exp(-k * d)
    return R + a * a / (2 * last)
def strip(p, segs, last, n=6000, tail=7.0):
    "second road: the depth cut into thin slices, a row of springs"
    Y = sum(d for _, d in segs) + tail; y = np.linspace(0, Y, n + 1); h = Y / n
    def lnA(y):
        L = np.zeros_like(y); y0 = l0 = 0.0
        for k, d in list(segs) + [(last, 1e9)]: m = y >= y0; L[m] = l0 - k * (y[m] - y0); l0 -= k * d; y0 += d
        return L
    a4 = np.exp(4 * lnA((y[1:] + y[:-1]) / 2)) / h; a2 = np.exp(2 * lnA(y)) * h; a2[0] /= 2; a2[-1] /= 2
    S = p * p * a2[-1]
    for i in range(n - 1, -1, -1): S = p * p * a2[i] + 1 / (1 / a4[i] + 1 / S)
    return S / p / p

def g1():
    "the solver: one plane by print's law 2K1/(pK2); a hollow and a slope by the second road"
    a = max(abs(2 * beyond(p, [], 1) / (2 * kve(1, p) / kve(2, p) / p) - 1) for p in (.01, 1, 30))
    b = [beyond(p, s, l) / strip(p, s, l) - 1 for p, s, l in ((.3, [(1, 1.2), (-.7, 1.1)], 1.5), (1.1, [(-.4, .9)], 1.),
        (.2, [(1, 1.), (0, 1.), (2, .4)], .6))]
    return a, max(map(abs, b)) if not bug('g1') else 0.1
def rows(rng, n, rising=False):
    for _ in range(n):
        k = rng.uniform(-1.5, 2, rng.integers(1, 5)); l = rng.uniform(.3, 2)
        if rising: k = np.sort(k); l = max(l, abs(k[-1]))
        yield [(float(x), float(rng.uniform(.1, 2))) for x in k], float(l)
def g2():
    """the sign: with any row of edges at all, fair or foul, the farther the pull, the more room it reaches: never
    stronger far out"""
    rng = np.random.default_rng(914); bad = 0
    for s, l in rows(rng, 300):
        w = [beyond(p, s, l) for p in np.geomspace(1e-3, 30, 25)]; V = room(s, l)
        bad += any(np.diff(w) > 1e-9 * V) or w[0] > V * (1 + 1e-9) or not near(w[0], V, .3)
    return bad + (5 if bug('g2') else 0)
def lost(x): return x * x * (1 + math.log(1 / (x * x)))
def g3():
    """nothing below nought (the bend never falls outward; sides unlike and leaning too): the share of the room missed at
    r is under x^2 (1 + ln 1/x^2), x = one side's room / r. Then numbers at 5 cm, and the room that the hint would ask"""
    rng = np.random.default_rng(3); worst = 0
    for s, l in rows(rng, 400, True):
        V = room(s, l)
        for x in (.003, .03, .1, .3):
            m = 1 - beyond(x / V, s, l) / V; worst = max(worst, m / (lost(x) * (0.01 if bug('g3') else 1)))
    lo, hi = 1e-6, .3
    for _ in range(60): m = math.sqrt(lo * hi); lo, hi = (m, hi) if lost(m) < .75 * X else (lo, m)
    r = .05
    return worst, [lost(v / r) * 4 / 3 for v in (ELL[1] / 2, 7.3e-6, 65e-6)], lo * r, \
        2 * (1 - 2 * beyond(ELL[1] / r, [], 1)) * 2 / 3
def g4():
    "how deep a pull over r reaches: l ln(r/l); what of the room lies deeper still; the sky's comes to the foot"
    out = []
    for l in ELL:
        d = lambda r: math.log(r / l)
        out.append((d(.05), math.exp(-2 * d(.05)), d(1.1e9), d(Mpc), d(c / H0), math.log(2 * c / H0 / math.sqrt(.7) /
            l)))
    if bug('g4'): out[0] = (0,) * 6
    return out

# ---- edge kind B: a floor and another summit behind it (needs a sheet below nought on the floor)
def valley(s, Rc, l):
    "s: its room over ours; Rc: where the change comes. Floor depth, summit depth in l; factor at the floor"
    A2 = math.sqrt(s); Am2 = l * math.sqrt(s / (2 * (1 + s))) / Rc          # m^2 = (1 + 1/s) 2 Am^4 / l^2
    d1 = -.5 * math.log(Am2); return d1, 2 * d1 - math.log(1 / A2), math.sqrt(Am2)
def halfway(L, a, b, lo, hi):
    for _ in range(90): m = math.sqrt(lo * hi); lo, hi = (m, hi) if L(m) < (a + b) / 2 else (lo, m)
    return lo
def g5():
    "two light waves: the second one's weight by the closed law against the solver; then depth, height, price"
    e = []
    for s, D in ((.0081, 10.), (.5, 9.), (.0081, 15.)):
        seg = [(1, D), (-1, D - .5 * math.log(1 / s))]; V = room(seg, 1) + .5
        L = lambda p: 1 / (beyond(p, seg, 1) + beyond(p, [], 1)); m = math.sqrt((1 + 1 / s) * 2) * math.exp(-2 * D)
        e.append(halfway(L, 1 / V, 1, m / 1e3, m * 1e3) / m - 1)
    t = [[(R / Mpc,) + valley(s, R, l) + (l * valley(s, R, l)[1], l / valley(s, R, l)[2]) for R in (.33 * pc, Mpc, 3e3 *
        Mpc)] for l in ELL for s in (.0061, .0081)]
    push = [3 * c**4 / (4 * math.pi * G * l * l) for l in ELL]
    return max(map(abs, e)) if not bug('g5') else 1, t, push
def g6():
    """edge kind A: past a depth the bulk bends less (k2) and never rises again: share s behind, change-over at Rc =
    1/(2 A k2); solver against the closed law; numbers for 1 Mpc; flat past it: loss grows with r and has no end"""
    A = 1e-3; s = .0061; k2 = A * A / (2 * s); d = -math.log(A)
    L = lambda p: 1 / (beyond(p, [(1, d)], k2) + beyond(p, [], 1)); V = room([(1, d)], k2) + .5
    pm = halfway(L, 1 / V, 1, 1e-14, 1e-2); q = pm / (2 * A * k2)
    out = []
    for l in ELL: a = (s * l / Mpc)**(1 / 3); out.append((-math.log(a), -l * math.log(a), a * a / (2 * s * l)))
    flat = [(.0061 * l / (c / H0))**(1 / 3) for l in ELL]
    return V - 1, q if not bug('g6') else 9, out, [-math.log(a) for a in flat]
def g7():
    """weights and light at first order, all planes loose: P = 2L/3 - k/6 (sides alike). Against print: two planes, bulk
    ends at the second: omega = 3/2 (e^(2d) - 1). Then the rule: near by P = k/2, so the waves of size must sum to
    -(k - g0)/6"""
    e = []
    for d in (.5, 1., 2.):
        V = 1 - math.exp(-2 * d); P = 2 / 3 / V - 1 / 6; om = 1.5 * (math.exp(2 * d) - 1)
        if bug('g7'): om *= 2
        e.append(P / (1 / V) - (1 - (1 + om) / (3 + 2 * om)))
    s = .00604; g0 = 1 / (1 + s); far = (2 / 3 * g0 - 1 / 6) / .5
    return max(map(abs, e)), far, g0, -(1 - g0) / 6
def g8():
    """no wave below nought: x more pull near by than far, by waves with weight (light feels 3/4) or of size (light feels
    none): the least |gamma - 1| is x/2; errors of the Sun's test (2.1 +- 2.3 in 100,000)"""
    x = X / (1 - X); f = lambda w: 2 * (1 + .75 * w * x) / (1 + x) - 2     # w: share of the extra carried by spin 2
    v = [f(w) for w in np.linspace(0, 1, 101)]; g = max(v) if not bug('g8') else 0
    return g, (g - 2.1e-5) / 2.3e-5, min(v), (min(v) - 2.1e-5) / 2.3e-5
def g9():
    "a softly held neighbour plane, nothing below nought: how far down (past it the bend is twice as steep), and the Sun"
    a2 = X / (1 - X) * 6 / (1 - .5) ; d = -.5 * math.log(a2)
    V = room([(1, d)], 2) + .5; P = (2 / 3 / V - 1 / 6) * 2; L = 1 / V      # near and far: size's own share
    sh = (1 / V - 1) / 6 * 2; g = 2 / (1 + sh) - 2
    return d if not bug('g9') else 0, sh, (g - 2.1e-5) / 2.3e-5

# ---- edge kind C: our own plane is the edge (its own gravity lam beside the bulk's l)
def sky(H, k, s):
    "sky's G over the near G at pace H (1/m): H^2 (lam + ...) from the plane's own law, lam = 1/(s k)"
    return 1 / (1 + 2 * s * k * (math.sqrt(H * H + k * k) - k) / (H * H))
def g10():
    "that law from its balance on the plane solved by brute force; its two ends"
    k, s = 1., .0081; lam = 1 / (s * k); e = []
    for H in (.05, .7, 6.):
        rho = (2 * math.sqrt(H * H + k * k) + lam * H * H - 2 * k)          # 8 pi G5 rho/3
        e.append(H * H / (rho / lam) / sky(H, k, s) - 1)
    return max(map(abs, e)), sky(1e-3, k, s), sky(1e4, k, s) if not bug('g10') else 0
def hide(lb, s, M=1.0):
    "its bending hides itself near a weight: reach in m, and what is left at the Sun's rim, as a part of the pull"
    lam = lb / s; rc = lam / 2; be = 1 + 1 / s; rs = rsun * M; R = (8 * rc**2 * rs / (9 * be * be))**(1 / 3)
    f = lambda r: 2 / (3 * be) * ((r / R)**3 * (math.sqrt(1 + (R / r)**3) - 1))
    return R, f(1.1e9), f(1e3 * R)
def g11():
    """orbits turn by 3c/(4 lam), alike for all planets (brute force against the closed law); recalled limits for Mars
    (-0.020 +- 0.037, or -0.04 +- 0.15 mas a century) give the least lam and l_b"""
    GM = 1.0; b = 1e-4; g = lambda r: GM / r**2 + b / math.sqrt(r); dg = lambda r: -2 * GM / r**3 - .5 * b * r**-1.5
    def turn(r): w2 = g(r) / r; return (1 - math.sqrt((3 * w2 + dg(r)) / w2)) * math.sqrt(w2)     # b = sqrt(GM)/(lam)
    t = [turn(r) / (-.75 * b / math.sqrt(GM)) for r in (.5, 1., 3.)]
    mas = 1e-3 / 206264.806; cy = 3.15576e9; rate = lambda lam: .75 * c / lam * cy / mas
    lams = [.75 * c * cy / mas / q for q in (.020 + 2 * .037, .04 + 2 * .15)]
    return max(abs(x - 1) for x in t) if not bug('g11') else 1, [x / Mpc / 1e3 for x in lams], \
        [.0081 * x / Mpc for x in lams], rate(400 * Mpc / .0081)
def g12():
    "what edge C asks of the bulk: its gravity over ours, its least length; q of M's 650, own part over twice the bulk's"
    lb = 400 * Mpc; lam = lb / .0081; lp2 = hb * G / c**3
    return lam / ELL[1], (lp2 * lam)**(1 / 3) if not bug('g12') else 0, 1 / (2 * .0081), 1 / (1 + 1 / (2 * 7.4))

# ---- does the hint's own mark come out? distances and clumps
BAO = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459), (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
       (0.934, 21.576, 0.152, 17.641, 0.193, -0.416), (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
       (1.484, 30.512, 0.760, 12.817, 0.516, -0.500), (2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
MU = np.array([0.01041, 0.02223, 0.14208]); K = c / 1e5
CI = np.linalg.inv(1e-9 * np.array([[.006621, .12444, -1.1929], [.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))
gx, gw = np.polynomial.legendre.leggauss(48); OR = 2.4728e-5 * (1 + .22710732 * 3.044); WN = .06 / 93.14
def quad(f, a, b): return .5 * (b - a) * np.sum(gw * f(.5 * (b - a) * gx + .5 * (a + b)))
def pace(wm, h, s, lb, wn=WN):
    "H(z) in 100 km/s/Mpc; young and fast: the near G; slow: weaker by s; change-over at lb (Mpc)"
    k = K / lb; C = h * h + 2 * s * k * (math.sqrt(h * h + k * k) - k) - wm - wn - OR
    def H(z):
        R = (wm + wn) * (1 + z)**3 + OR * (1 + z)**4 + C; Y = -s * k + np.sqrt(s * s * k * k + k * k + 2 * s * k * k + R)
        return np.sqrt((Y - k) * (Y + k))
    return H
def theta(wb, wm, H):
    g1 = .0783 * wb**-.238 / (1 + 39.5 * wb**.763); g2 = .560 / (1 + 21.1 * wb**1.81)
    zs = 1048 * (1 + .00124 * wb**-.738) * (1 + g1 * (wm + WN)**g2)
    f = lambda L: np.exp(L) / np.sqrt((wm * np.exp(3 * L) + OR * np.exp(4 * L)) * 3 * (1 + 30330 * wb / np.exp(L)))
    r = quad(f, math.log(1 + zs), math.log(1e5)) + quad(f, math.log(1e5), math.log(1e9))
    D = quad(lambda z: 1 / H(z), 0, 2) + quad(lambda L: np.exp(L) / H(np.exp(L) - 1), math.log(3), math.log(1 + zs))
    return r / D
CAL = 0.0104110 / theta(.02237, .1430 - WN, pace(.1430 - WN, .6736, 0., 100.))
def chi2(x, s, lb, wn=WN):
    wb, wm, h = x[0] / 100, x[1], x[2]; H = pace(wm, h, s, lb, wn)
    rd = 147.05 * (wb / .02236)**-.13 * (wm / .1432)**-.23 / K
    DM = lambda z: quad(lambda y: 1 / H(y), 0, z) / rd
    t = ((.295 * DM(.295)**2 / H(.295) / rd)**(1 / 3) - 7.942)**2 / .075**2
    for z, m, sm, q, sq, r in BAO:
        a, b = (DM(z) - m) / sm, (1 / H(z) / rd - q) / sq; t += (a * a - 2 * r * a * b + b * b) / (1 - r * r)
    d = np.array([CAL * theta(wb, wm, H), wb, wm]) - MU; return t + d @ CI @ d
def low(s, lb, wn=WN):
    x = np.array([2.24, .142, .68]); st = np.diag([.02, .001, .005])
    for _ in range(2):
        r = minimize(chi2, x, (s, lb, wn), 'Nelder-Mead', options=dict(initial_simplex=np.vstack([x, x + st]),
            xatol=1e-7, fatol=1e-4, maxiter=900)); x = r.x
    return r.fun
def g13():
    "distances: a sky that pulls as the laboratory while young and weaker by s once it is wider than lb"
    b = low(0., 100.); out = []
    for lb in (10., 100., 400., 1000.):
        ss = np.array([-.004, .004, .012, .02]); p = np.polyfit(ss, [low(s, lb) for s in ss], 2); s0 = -p[1] / 2 / p[0]
        out.append((lb, s0, p[0]**-.5, np.polyval(p, s0) - b, low(.0081, lb) - b))
    ms = np.array([-.15, -.05, .06, .15]); p = np.polyfit(ms, [low(0., 100., m / 93.14) for m in ms], 2)
    if bug('g13'): out = [(o[0], -o[1], o[2], -o[3], -o[4]) for o in out]
    return b, out, -p[1] / 2 / p[0], p[0]**-.5           # last two: neutrinos' weight in eV, left free below nought
def grow(s, lb, kc, const=False, wm=.13986, h=.68333, n=1200):
    "clumps from a = 1/1100 on; const: the hint's own reading, sky weaker by s at all times, clumps as the laboratory"
    if const: C = h * h - (wm + WN + OR) / (1 + s); H = lambda z: math.sqrt(((wm + WN) * (1 + z)**3 + OR * (1 + z)**4) /
        (1 + s) + C)
    else: H = pace(wm, h, s, lb)
    def mu(a):
        if const or s == 0: return 1.
        lam = lb / s; q = kc / a * lb; W = lam + 2 * kve(1, q) / kve(2, q) * a / kc
        return 4 / 3 * lam / W - lam / (lam + lb) / 3
    def f(N, y):
        a = math.exp(N); e = 1e-4; dl = (math.log(H(math.exp(-N - e) - 1)) - math.log(H(math.exp(-N + e) - 1))) / (2 * e)
        return np.array([y[1], -(2 + dl) * y[1] + 1.5 * (wm + WN) / a**3 / H(1 / a - 1)**2 * mu(a) * y[0]])
    N = -math.log(1100.); d = -N / n; y = np.array([1., .9])
    for _ in range(n):
        a = f(N, y); b = f(N + d / 2, y + d / 2 * a); e = f(N + d / 2, y + d / 2 * b); g = f(N + d, y + d * e)
        y = y + d / 6 * (a + 2 * b + 2 * e + g); N += d
    return y[0]
def g14():
    "clumping today over the plain law's, and lensing's word on it (0.789(12), 0.815(18); plain 0.807; own error 0.010)"
    z = grow(0., 100., .1)
    r = [grow(.0081, 1., .1, True) / z] + [grow(.0081, l, .1) / z for l in (10., 100., 400., 1000.)]
    if bug('g14'): r = [1 / x for x in r]
    S = .807 * r[3]; return r, S, (S - .789) / math.hypot(.012, .010), (S - .815) / math.hypot(.018, .010)

# ---- the other edges, and the rule for all
def g15():
    """a wave across a jump of bend D: share thrown back g^2/(4q^2 + g^2), g = 3D/2 (q: its own number), against the
    exact waves on both sides; our own plane (D = 2/l): half at q = 1.5/l; a README's wave"""
    def back(k1, k2, q):                                                  # z = 1/k on each side, A = 1 at the edge
        f = lambda H, k, z: math.sqrt(z) * H(2, q * z); e = 1e-6
        def lg(H, k): z = 1 / abs(k); return (f(H, k, z * (1 + e)) / f(H, k, z * (1 - e)) - 1) / (2 * e * z)
        go, bk, on = lg(hankel1, k1), lg(hankel2, k1), lg(hankel1, k2)     # ahead, back, onward; slope of A jumps by D
        g = 1.5 * (k2 - k1); return abs((go - on - (0 if bug('g15') else g)) / (bk - on - g))**2
    e = [back(1., 1.5, q) / (.75**2 / (4 * q * q + .75**2)) - 1 for q in (20., 60.)]
    lam = 1e-17; return e, 1.5, (3 / ELL[0])**2 / (4 * (2 * math.pi / lam)**2)
def g16():
    "many summits: as many light waves; weights by a net of rooms (V) and necks (1/sum of A^-4), against the solver"
    seg = [(1, 6.), (-1, 5.2), (1, 7.), (-1, 6.5)]; last = 1.
    V = [1., math.exp(-1.6), math.exp(-2.6)]; am = [math.exp(-6.), math.exp(-7.8)]
    q = [2 * a**4 for a in am]; M = np.array([[q[0], -q[0], 0], [-q[0], q[0] + q[1], -q[1]], [0, -q[1], q[1]]])
    D = np.diag(np.array(V)**-.5); w, U = np.linalg.eigh(D @ M @ D); share = (U[0]**2) / V[0]
    if bug('g16'): share = share[::-1]
    L = lambda p: 1 / (beyond(p, seg, last) + beyond(p, [], 1))
    N = lambda p: sum(s * p * p / (p * p + max(m, 0)) for s, m in zip(share, w))
    ps = np.geomspace(1e-8, 1e-3, 30); e = max(abs(N(p) / L(p) - 1) for p in ps)
    return e, np.sqrt(np.maximum(w, 0)), share[0] * sum(V)
def g17():
    "the ends: what the foot and the bulk's own heat take from our gravity"
    foot = [(H0 * l / c)**2 / 4 for l in ELL]
    face = [math.exp(-2 * d / l) for d, l in ((29e-9, ELL[0]), (.41e-3, ELL[1]))]
    return foot if not bug('g17') else [1, 1], face
def g18():
    "gravity's waves with two of them, weight 1/Rc: how far till they part (beat), at 100 Hz; and the weight's limit"
    q = 2 * math.pi * 100 / c; b = lambda R: 2 * R * R * q
    w = hb * c / 1.602176634e-19 / 1.92e-23 / pc * (9 if bug('g18') else 1)
    return b(.33 * pc) * H0 / c, b(Mpc) * H0 / c, w
def g19():
    """what a wave with weight does in a growing or a falling sky: T T' - f T T', f = (m^2 - 3y)/(3m^2 - 6y), y = the
    sky's bend (over nought: grows); a growing sky wants m^2 > 2y"""
    f = lambda m2, y: (m2 - 3 * y) / (3 * m2 - 6 * y)
    return f(1, 0), f(1e-6, -1) if not bug('g19') else .3, f(2.001, 1), 1 / math.sqrt(2 * .7) * c / H0 / Mpc
def g20():
    "planets and a second wave of weight 1/Rc (no hiding needed): turn per round pi a (r/Rc)^2; Mars, recalled limit"
    al = 4 / 3 * .0061; mas = 1e-3 / 206264.806; n = 100 / 1.8808
    Rc = 1.524 * AU * math.sqrt(math.pi * al * n / (.094 * mas)); s = .0061
    return Rc / pc if not bug('g20') else 0, (X / 2)**2, 1 / 2 / 1.5

def g21():
    """the pull at p = 1/r in % weaker than at 5 cm, largest l: one plane; A, B (change at 100 Mpc, all loose); flat past
    the edge; a like neighbour 0.35 l down that only thins the depth faster"""
    l = ELL[1]; R = 100 * Mpc; far = [52e-6, .05, 1.1e9, pc, Mpc, R, c / H0]; s = .0061
    d1, d2, _ = valley(s, R, l); a = (s * l / R)**(1 / 3); f = (s * l * H0 / c)**(1 / 3)
    kinds = {'one plane': ([], 1.), 'neighbour': ([(1., .35)], 2.), 'A gentler': ([(1., -math.log(a))], a * a / (2 * s)),
             'B summit': ([(1., d1), (-1., d2 - d1)], 1.), 'flat': ([(1., -math.log(f))], 1e-40)}; out = {}
    for n, (seg, last) in kinds.items():
        P = lambda r: (4 / 3 / (beyond(l / r, seg, last) + beyond(l / r, [], 1.)) - 1 / 3)
        out[n] = [100 * (1 - P(r) / P(.05)) * (-1 if bug('g21') else 1) for r in far]
    return out

def g22():
    """other summits joined to ours, room s of ours: sky's G / laboratory's, held and loose; a like twin's distance from
    the hint in errors; the most room they may hold in all (hint + 2 errors); the flat case: years till our gravity
    is gone"""
    f = lambda s: (1 / (1 + s), 1 - 4 / 3 * s / (1 + s)); top = 1 - (.9920 - 2 * .0025) if not bug('g22') else .5
    return f(1.), f(.5), (.9920 - .5) / .0025, top / (1 - top), 1 / .0061 / H0 / 3.15576e7, 370e3 / c * .008 / 4.6e10

CHECKS = {
    'g1': lambda r: r[0] < 1e-12 and r[1] < 1e-4, 'g2': lambda r: r == 0,
    'g3': lambda r: .3 < r[0] <= 1 and r[1][0] < 4e-7 and r[1][2] < 4e-5 and 1e-3 < r[2] < 2.5e-3 and 1e-8 < r[3] < 1e-6,
    'g4': lambda r: near(r[1][0], 8.46, .01) and near(r[0][0], 18.1, .01) and near(r[1][1], 4.5e-8, .05) and
        near(r[1][5], 73, .01) and near(r[0][5], 82, .01),
    'g5': lambda r: r[0] < 1e-3 and all(20 < q[1] < 50 for t in r[1] for q in t) and near(r[2][0], 6.5e61, .01) and
        near(r[2][1], 2.6e53, .02),
    'g6': lambda r: near(r[0], .0061, .01) and .3 < r[1] < 3 and all(20 < q[0] < 28 for q in r[2]),
    'g7': lambda r: r[0] < 1e-12 and near(1 - r[1], .008, .01) and r[3] < 0,
    'g8': lambda r: near(r[0], -.0040, .02) and -180 < r[1] < -170 and near(r[3], -696, .01),
    'g9': lambda r: 1. < r[0] < 1.4 and near(r[1], .0081, .05) and r[2] < -600,
    'g10': lambda r: r[0] < 1e-9 and near(r[1], .992, 1e-4) and near(r[2], 1, 1e-5),
    'g11': lambda r: r[0] < 1e-3 and 40 < r[1][0] < 60 and 12 < r[1][1] < 16 and .05 < r[3] < .15,
    'g12': lambda r: 1e32 < r[0] < 2e32 and 5e-15 < r[1] < 9e-15 and near(r[2], 62, .01) and near(r[3], .937, 1e-3),
    'g13': lambda r: all(1.8 < o[1] / o[2] < 2.4 and o[3] < -3.8 and o[4] < -2 for o in r[1]),
    'g14': lambda r: near(r[0][0], 1.0286, 1e-3) and near(r[0][3], 1.020, 1e-3) and 1.9 < r[2] < 2.5 and r[3] < 1,
    'g15': lambda r: all(abs(x) < .02 for x in r[0]) and r[2] < 1e-15,
    'g16': lambda r: r[0] < 1e-3 and near(r[2], 1, 1e-9) and r[1][0] < 1e-9 < r[1][1],
    'g17': lambda r: max(r[0]) < 1e-60 and max(r[1]) < 1e-33,
    'g18': lambda r: r[0] > 1 and r[1] > 1e10 and near(r[2], .33, .02),
    'g19': lambda r: near(r[0], 1 / 3, 1e-9) and near(r[1], .5, 1e-5) and r[2] < -100 and 3500 < r[3] < 4000,
    'g20': lambda r: .3 < r[0] < .5 and near(r[1], 1.6e-5, .01),
    'g21': lambda r: abs(r['one plane'][-1]) < 1e-4 and abs(r['B summit'][3]) < 1e-3 and .7 < r['B summit'][-1] < .9 and
        .2 < r['B summit'][-2] < .6 and .3 < r['flat'][-1] < .9 and abs(r['A gentler'][2]) < 1e-3,
    'g22': lambda r: near(r[1][0], .667, .01) and near(r[2], 197, .01) and near(r[3], .0132, .02) and 1e12 < r[4] < 4e12}
def passes(n): return bool(CHECKS[n](globals()[n]()))
def show(o):
    if isinstance(o, dict): return '; '.join(f'{k}: {show(v)}' for k, v in o.items())
    if isinstance(o, (tuple, list, np.ndarray)): return '(' + ', '.join(show(x) for x in o) + ')'
    return f'{o:.4g}' if isinstance(o, (float, np.floating)) else str(o)
if __name__ == '__main__':
    if len(sys.argv) == 1:
        for n in CHECKS: print(n, show(globals()[n]()))
        print('hide', show(hide(100 * Mpc, .0081)), show(hide(400 * Mpc, .0081)), show(hide(400 * Mpc, .0081, 1e15)))
    elif sys.argv[1] == '--selftest':
        b = [n for n in CHECKS if not passes(n)]; print(len(CHECKS) - len(b), 'of', len(CHECKS), 'pass', b)
        sys.exit(bool(b))
    elif sys.argv[1] == '--mutants':
        miss = []
        for n in CHECKS:
            BUG = n
            if passes(n): miss.append(n)
        BUG = None; print(len(CHECKS) - len(miss), 'of', len(CHECKS), 'broken copies caught', miss); sys.exit(bool(miss))
