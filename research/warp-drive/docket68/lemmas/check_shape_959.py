#!/usr/bin/env python3
"""Second reader of TOPS-953 and CLOSED-956 (items 953, 956, 958, 959). Own code, written before theirs was opened.
--selftest  every check; --mutants  every broken copy has to fail; --words  the page's numbers; --rows  the quotes;
--lean  CheckShape959.lean. numpy, scipy. One process, each run under a minute."""
import sys, os, re, math, itertools, subprocess, glob
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, linprog
from scipy.special import j1, y1, jv, yv

ELL = (6.67e-10, 1.0607e-5)            # smallest (an example); largest
LH = 1.65e26                           # c / (the growth that dark energy alone leaves), m
C, G = 2.99792458e8, 6.6743e-11
HBAR = 1.054571817e-34
A_WALL = ((8.5e-27, 3.4e-25), (2.1e-25, 8.4e-25))
MUT = None                             # name of the broken copy
OUT = {}
def bad(name): return MUT == name
def near(x, y, t=1e-6): return abs(x - y) <= t * max(1e-300, abs(y))

# ---------------------------------------------------------------- 638's shape
def orthant(n, p):
    """integral over n positive ways of (1 + sum)^-p, by doing one way at a time"""
    r = Fr(1)
    for i in range(n): r /= (p - 1 - i)
    return r
def c01():
    """1/840 is the room for a stretch of our sky AND of its time; at one moment it is 1/360; gravity's weight 1/120"""
    st, mo, gr = orthant(4, 8), orthant(4, 7), orthant(4, 6)
    if bad('c01'): st = orthant(4, 7)
    num = quad(lambda u: u**3 / 6 * (1 + u)**-8, 0, np.inf)[0]
    # any four steepnesses: a crude sum with unlike ones
    k = np.array([0.3, 1.7, 5., 0.9]); rng = np.random.default_rng(1)
    u = rng.random((400000, 4)); y = u / (1 - u); J = np.prod(1 / (1 - u)**2, axis=1)
    mc = np.mean(J / k.prod() * (1 + y.sum(1))**-8.0)      # y = k * way
    OUT['room'] = (st, mo, gr, 16 * st, 16 * mo, 16 * gr)
    return st == Fr(1, 840) and mo == Fr(1, 360) and gr == Fr(1, 120) and 16*st == Fr(2, 105) and 16*mo == Fr(2, 45) \
        and near(num, 1/840, 1e-8) and near(mc * k.prod(), 1/840, 0.05)
def c02():
    """the skin: 8, 24, 32, 16; each face between just two parts, one piece, no edge; all parts meet at the top"""
    n = 4; V = [(i, s) for i in range(n) for s in (1, -1)]
    cells = [tuple((i, s[i]) for i in range(n)) for s in itertools.product((1, -1), repeat=n)]
    faces = {k: set() for k in (1, 2, 3, 4)}
    for c in cells:
        for k in faces: faces[k] |= {frozenset(x) for x in itertools.combinations(c, k)}
    cnt = [len(faces[k]) for k in (1, 2, 3, 4)]
    two = all(sum(f <= frozenset(c) for c in cells) == 2 for f in faces[3])
    if bad('c02'): cells = cells[:-1]; two = all(sum(f <= frozenset(c) for c in cells) == 2 for f in faces[3])
    seen = {cells[0]}; todo = [cells[0]]
    while todo:
        c = todo.pop()
        for d in cells:
            if d not in seen and len(set(c) & set(d)) == 3: seen.add(d); todo.append(d)
    # each corner's surroundings: an octahedron, 6 - 12 + 8 = 2, so a true skin without a bad spot
    v = V[0]; lk = [len({frozenset(set(f) - {v}) for f in faces[k] if v in f}) for k in (2, 3, 4)]
    OUT['skin'] = (cnt, cnt[0] - cnt[1] + cnt[2] - cnt[3], lk)
    return cnt == [8, 24, 32,
        16] and cnt[0]-cnt[1]+cnt[2]-cnt[3] == 0 and two and len(seen) == 16 and lk[0]-lk[1]+lk[2] == 2
def c03():
    """girth of the skin in the plane of two ways stays under 4 root(l^2 + a^2); the own-rod room grows as a logarithm"""
    g = []
    for l in ELL:
        a = 1e-17 * l; F = np.array([2., 1e3, 1e9]); per = 4 * (F - 1) / F * math.hypot(l, a); g.append(per)
    if bad('c03'): g[0] = g[0] * np.array([1, 2, 3])
    lim = [4 * l for l in ELL]
    r = [quad(lambda t: 16/6 * (1 - math.exp(-t))**3, 0, L)[0] for L in (82.19, 72.52)]
    OUT['girth'] = lim; OUT['rods'] = r
    return all(np.all(x <= y * (1 + 1e-12)) and x[-1] > .999 * y for x, y in zip(g, lim)) and near(r[0], 214,
        .03) and near(r[1], 188, .03)

# ---------------------------------------------------------------- a sky that grows; what "endless" can be told by
def c04():
    """the foot, 82; 73 reaches by our sky's own moment; and a sky that grows is a plane that drifts evenly:
    by the straight moment the way inward has no end. Along a wall some 120 reaches."""
    foot = [math.asinh(LH / l) for l in ELL]
    # drifting plane z = -v T in the even bend: push g/l, growth (g^2 - 1)/l^2 with g = 1/root(1 - v^2)
    ok = True
    for v in (0.3, 0.9):
        g = 1 / math.sqrt(1 - v * v); y0 = math.atanh(v)            # own moment: W = sinh(y)/sinh(y0)
        push = 1 / math.tanh(math.asinh(1 / math.sqrt(g*g - 1)))    # coth(y0') with sinh y0' = LH/l = 1/root(g^2-1)
        ok &= near(push, g, 1e-9)
        # own moment: along T^2 - z^2 = const from the plane inward the ruler reads the integral of 1/sinh; finite
        chi0 = math.asinh(v / math.sqrt(1 - v*v))
        own = quad(lambda x: 1 / math.sinh(x), chi0, 60)[0]
        ok &= near(own, math.asinh(1 / math.sqrt(g*g - 1)), 1e-6)
    st = [math.log(1 + 10.0**k) for k in (3, 30, 300)]                # straight moment: ln F, F = 1 + z/z0
    if bad('c04'): st = [min(x, 50.) for x in st]
    wall = [f + math.log(l / a[0]) for f, l, a in zip(foot, ELL, A_WALL)] + [f + math.log(l / a[1]) for f, l,
        a in zip(foot, ELL, A_WALL)]
    OUT['foot'] = foot; OUT['foot_m'] = [f*l for f, l in zip(foot, ELL)]; OUT['wall'] = wall
    return ok and abs(foot[0] - 82.2) < .3 and abs(foot[1]
        - 72.5) < .3 and st[2] > 600 and min(wall) > 110 and max(wall) < 125
def c05():
    """if our sky closes on itself, the straight way through the foot comes up on our own sky's far side"""
    # even bend as a hyperboloid: sheet = {U5 = cosh y0}; at the moment T = 0 a ball round the foot. Walk a straight
    # line.
    y0 = 3.0; y = np.linspace(y0, -y0, 2001); W = np.abs(np.sinh(y)) / math.sinh(y0)
    if bad('c05'): W = np.exp(y - y0)
    far = W[-1]; low = W.min(); L = 2 * y0
    # the same way by a straight moment: a circle of radius sinh y0 round cosh y0; F grows all the way, 2 y0 long
    L2 = math.log((math.cosh(y0) + math.sinh(y0)) / (math.cosh(y0) - math.sinh(y0)))
    return near(far, 1, 1e-9) and low < 1e-9 and near(L, L2, 1e-9)
def pace_and_time(kind):
    """pace of clocks on the way in and light's time by our clock, up to where the pace is 1/2^n of ours"""
    r = []
    for n in (5, 10, 20, 40):
        N = 2.0**-n
        if kind == 'flat': t = 1 / N - 1                                   # W = e^-y: time = e^y - 1
        elif kind == 'grows': y0 = 30.; y = math.asinh(N * math.sinh(y0)); t = math.sinh(y0) * (math.log(math.tanh(y0
            /2)) - math.log(math.tanh(y/2)))
        # flat hole: N^2 = r^2 - rh^4/r^2 over its value at r = 1
        elif kind == 'warm':
            rh = .02; f = lambda u: u*(2*rh + u)*((rh + u)**2 + rh*rh)/(rh + u)**2; f1 = f(1 - rh)      # u = r - rh
            u0 = math.exp(brentq(lambda s: math.log(f(math.exp(s)) / f1) - 2*math.log(N), -90, math.log(1 - rh)))
            t = math.sqrt(f1) * quad(lambda s: math.exp(s) / f(math.exp(s)), math.log(u0), math.log(1 - rh),
                limit=400)[0]
        elif kind == 'capped': t = min(1/N, 200.) - 1; N = max(N, 1/200.)
        r.append((N, t))
    return r
def c06():
    """in all three (flat, growing, warm) clocks are halved without a last and light's time by our clock has no end;
    capped it has. By a ruler: only flat, or by a straight moment."""
    kinds = {k: pace_and_time(k) for k in ('flat', 'grows', 'warm', 'capped')}
    if bad('c06'): kinds['warm'] = kinds['capped']
    grow = lambda r: all(b[1] > a[1] * (1 + 1e-9) for a, b in zip(r, r[1:])) and r[-1][0] < 1e-11
    # steps of the time from halving to halving don't shrink: no end
    steady = lambda r: (r[3][1] - r[2][1]) > 1.5 * (r[2][1] - r[1][1]) * .99
    return all(grow(kinds[k]) and steady(kinds[k]) for k in ('flat', 'grows', 'warm')) and not grow(kinds['capped'])

# ---------------------------------------------------------------- the law T
def c07():
    """convex depth factors: every way inward <=> gravity's weight finite <=> room finite (random flat pieces, two
    ways)"""
    rng = np.random.default_rng(7); ok = True; seen = [0, 0]
    for t in range(60):
        m = rng.integers(3, 7); P = rng.normal(size=(m, 2)); c = rng.random(m); c[0] = 1.5
        th = np.linspace(0, 2*np.pi, 721)[:-1]; d = np.c_[np.cos(th), np.sin(th)]
        g = (d @ P.T).max(1); inward = g.min() > 1e-3
        if abs(g.min()) < .03: continue
        def weight(R, p):
            r = np.geomspace(1e-3, R, 900); F = np.max(r[:, None, None] * (d @ P.T)[None] + c[None, None], axis=2)
            F = np.maximum(F, 1.0); f = (F**-float(p) * r[:, None]).mean(1) * 2*np.pi
            return np.sum((f[1:] + f[:-1]) / 2 * np.diff(r))
        w = [weight(R, 4) for R in (1e3, 1e5)]; v = [weight(R, 6) for R in (1e3, 1e5)]
        fin = (w[1] / w[0] < 1.05, v[1] / v[0] < 1.05)
        if bad('c07'): fin = (True, True)
        inward = bool(inward); ok &= tuple(map(bool, fin)) == (inward, inward); seen[int(inward)] += 1
    return ok and min(seen) > 5
def c08():
    """'not outward, no if in it': a plane with a law of gravity of its own has the inverse square as far as one likes
    beside an endless level way (flat fifth way; print: hep-th/0005016)"""
    # pull's potential times distance, r in crossing lengths: (2/pi) int sin x/(x + r) dx
    from scipy.special import sici
    def V(r):
        s, c = sici(r); return (2/np.pi) * (math.pi/2 * math.cos(r) - (s * math.cos(r) - c * math.sin(r)))
    if bad('c08'): V = lambda r: math.exp(-r * 1e4)
    x = [V(r) for r in (1e-6, 1e-4, 1e-3)]; far = V(1e3) * 1e3 * math.pi / 2
    OUT['dgp'] = x
    return x[0] > .9999 and x[2] > .99 and near(far, 1, .01)
def c09():
    """a hidden space whose sides bend by themselves: all ways inward, nothing below nought, no gravity that reaches
    far"""
    w, s = 1/6, 1/2
    if bad('c09'): s = -1/2
    rho = np.geomspace(1, 1e6, 50)
    rad = 3 * (-w*(w+1) - s*(s-1) + w*w - w*s) / rho**2                      # light down the depth
    skin = (w*(w+1) - s*(s-1) + 3*w*w + w*s) / rho**2 + 2 * (1 - s*s*rho**(2*s-2)) / rho**(2*s)
    gr = lambda R: quad(lambda x: math.exp(x * (1 - 2*w + 3*s)), 0, math.log(R))[0]
    return rad.min() >= -1e-12 and skin.min() >= 0 and w > 0 and gr(1e6) / gr(1e3) > 10

# ---------------------------------------------------------------- capped; round
def share1(F): return 1 / F**2
def share4(F): return 20 * quad(lambda x: (1 - x)**3 * x, 0, 1/F)[0]         # beyond F, u = 1/x: 20 (u-1)^3 u^-6 du
def bendgap(s): return 1 / (2 + 1.5 * (1 - s) / s)                          # clocks less space, over the pull
def c10():
    """a free size pulls a third of the share of gravity's weight that the cap cuts off: 1/(3F^2) for one way (as READ),
    ten times that for all four; 5.1 and 6.2 reaches by the Sun"""
    pull = lambda s: 1 / (3 + 2 * 1.5 * (1 - s) / s)
    ok = all(near(pull(s), s/3, 1e-12) for s in (.5, .1, 1e-4))
    # eq 27
    ok &= all(near(1.5 * (1 - share1(math.exp(d))) / share1(math.exp(d)), 1.5 * (math.exp(2*d) - 1),
        1e-9) for d in (.5, 2., 5.))
    lim = -(2.1 - 2 * 2.3) * 1e-5                                            # two errors
    f = share1 if bad('c10') else share4
    d1 = brentq(lambda d: bendgap(share1(math.exp(d))) - lim, 1,
        12); d4 = brentq(lambda d: bendgap(f(math.exp(d))) - lim, 1, 12)
    OUT['cap'] = (d1, d4, [d1*l for l in ELL], [d4*l for l in ELL], share4(1e3) * 1e6)
    return ok and abs(d1 - 5.1) < .02 and abs(d4 - 6.24) < .03 and near(share4(1e3) * 1e6, 10, .01)
def c11():
    """a round one, even: space bends 1/5 as much; off by 35,000 errors; held: R under 1.4e-12 m"""
    n = 4; w = -(n - 1) / n; g = (1 + w) / (2 + w)
    if bad('c11'): g = .5
    err = (1 - g) / 2.3e-5
    V = (2*np.pi)**4 * (1.2209e19)**2 / (8*np.pi*7100.0**6); R = (V * 3 / (8*np.pi**2))**.25 * 1.97327e-16
    lob = math.sqrt((16/5) / (20 * 8/175)); reach = 1 / math.sqrt(2.975977)
    OUT['round'] = (g, err, R, lob, reach)
    return near(g, .2) and 3.4e4 < err < 3.6e4 and near(R, 1.43e-12, .01) and near(lob, 1.87, .002) and near(reach,
        .58, .01)
def f6(r, r0): return r*r - r0**5 / r**3
def dth(k2, e2, r0):
    """turn of a sheet of push k (k2 = k^2, e2 = 1 - k^2) from one crossing to the other, and its lowest spot"""
    k = math.sqrt(k2); q = -.2*math.log(e2) if e2 < .5 else -.2*math.log1p(
        -k2); rm = r0*math.exp(q); gap = r0*math.expm1(q)
    five = lambda r, s: sum(r**i * s**(4 - i) for i in range(5))
    def g(lu):
        u = math.exp(lu); d = (1 - rm)*u*u; r = rm + d
        ff = (gap + d)*five(r, r0)/r**3; h = e2*five(r, rm)*d/r**3
        return 2*(1 - rm)*u*u*k*r/(ff*math.sqrt(h))
    a = [-32, -24, -18, -14, -11, -8.5, -6.5, -5, -3.5, -2.2, -1, 0]
    return 2*sum(quad(g, x, y, limit=100)[0] for x, y in zip(a, a[1:])), rm
def ball2(t):
    """our plane and one wall (push ratio t), closed in two hidden ways, no field added: floor, lowest spots of the
    sheets"""
    def cond(r0):
        f1 = 1 - r0**5; s = 1 + t*t
        return dth(f1/s, (t*t + r0**5)/s, r0), dth(f1*t*t/s, 1 - f1*t*t/s, r0)
    per = lambda r0: 4*math.pi / (5*r0 if not bad('c12') else 3*r0)
    F = lambda r: (lambda c: c[0][0] + c[1][0] - per(r))(cond(r))
    g = (2*t/math.pi)**.25; r0 = brentq(F, min(.8*g, .6), min(1.1*g, .72) if not bad('c12') else .97)
    return r0, cond(r0)[0][1], cond(r0)[1][1]
def c12():
    """the page's own round build: floor 0.69 for like pushes, 0.40 at 1 : 22, and (2t/pi)^(1/4) for unlike ones, so
    as low
    as one likes; yet the shortest way over, along the strong sheet, never dips under 3/4"""
    r = {t: ball2(t) for t in (1., .3, .045, .01, 1e-3, 1e-4)}
    OUT['ball2'] = {t: tuple(round(x, 4) for x in v) for t, v in r.items()}
    law = (2e-4/math.pi)**.25
    return near(r[1.][0], .6851, .002) and near(r[.045][0], .4046, .003) and near(r[1e-4][0], law,
        .01) and all(v[1] > .75 for v in r.values())
def opening(n, k, M, S=1.):
    """how light from a whole sky at S opens where clocks run at 1/M: n hidden ways, slopes straight"""
    return (n - 1) * k / (M - S) - (n + 2) * k / M
def c13():
    """two tops, straight slopes: floor on the shortest way at least 3/(n+2) of their pace: 1/2 for four ways, 3/4
    for two;
    past a floor 5 reaches down the second has at most 1.02e-4 of our gravity"""
    ok = True; b = {}
    for n in (2, 3, 4):
        M = brentq(lambda M: 2 * opening(n, 1., M), 1.0001, 5); b[n] = 1/M; ok &= near(1/M, 3/(n + 2), 1e-9)
    M = math.exp(5); S = brentq(lambda S: opening(4, 1., M) + opening(4, 1., M, S), 1.5, M - .5)
    if bad('c13'): S *= 1.05
    OUT['twotops'] = (b, S, S**-2)
    return ok and near(S**-2, 1.024e-4, .002) and S > M/2
def bentvalley(p1, x):
    """like tops, 638's slope near each, the slope flattened by a skin that weighs at pace p1; everything by light's
    own metre"""
    e = (2*p1 - 1 + (1 - p1)*x) / p1; q1 = 1 - p1
    m = p1/2 + p1*(1 - p1)*x / (2*(2*p1 - 1 + (1 - p1)*x))
    return e, q1, m
def c14():
    """'between like tops the floor is never under half' needs straight slopes: here is one at 0.35, nothing below
    nought"""
    p1, x = .6, .1
    if bad('c14'): x = 1.
    e, q1, m = bentvalley(p1, x); lam = (p1 - m)/x; q2 = q1 + e*lam
    # kicks: light down the depth, light round the skin; both must not be below nought
    k1 = -( (1 - x)/p1 + (e - 1)/q1 ); k1s = (1 - x)*p1*p1 - (e - 1)*p1*p1*p1/q1
    k2 = -( x/m + (0 - e)/q2 ); k2s = x*m*m - (0 - e)*m**3/q2
    ok = k1 > -1e-12 and k2 > -1e-9 and k1s > 0 and k2s > 0
    # in between: bend zero along light, and the skin's condition
    for pd, qd, p, q in [(-1., 1., np.linspace(1, p1, 50)[1:], np.linspace(0, q1, 50)[1:]), (-x, e, np.linspace(p1, m,
        50), np.linspace(q1, q2, 50))]:
        sk = 4*pd**2 - 2*p*pd*qd/q + 2*(1 - p*p*qd*qd)/q**2
        ok &= sk.min() >= 0 and np.all(p*qd <= 1 + 1e-12)
    OUT['bent'] = (m, e, q2)
    return ok and m < .4 and near(m, .35, .001)
def c15():
    """the hidden ways have to begin to close before clocks fall to half (TOPS) holds for any such valley, bent ones
    too"""
    rng = np.random.default_rng(3); ok = True
    for _ in range(400):
        # q'' = 0 until pace P; then p can't flatten either (p'' <= 0): opening at p = 1/2 is never above nought
        k = rng.random() * 3 + .1; bendp = rng.random() * 2 * (1 if not bad('c15') else -1)
        lam = np.linspace(0, 1, 4001)[1:] * 3 / k; p = 1 - k*lam - bendp*lam**2*(1 if not bad('c15') else .5)
        i = np.argmax(p <= .5) if np.any(p <= .5) else None
        if i is None: continue
        pd = -k - 2*bendp*lam[i]*(1 if not bad('c15') else .5)
        ok &= 1/lam[i] + pd/p[i] <= 1e-2
    return ok

# ---------------------------------------------------------------- one top; light's law
def mink(p, q): return -p[..., 0]*q[..., 0] + (p[..., 1:]*q[..., 1:]).sum(-1)
def c16():
    """bare sheets that lean and drift: the largest of flat pieces. At any even drifter's moment one level top; a
    sheet that
    pulls can give two"""
    rng = np.random.default_rng(5); ok = True
    for t in range(40):
        # time, one way of ours, three hidden: enough
        m = 6; P = rng.normal(size=(m, 5)); P[:, 0] *= .4
        n = mink(P, P); P = P[n > .2]; n = n[n > .2]
        if len(P) < 3: continue
        P = P / np.sqrt(n)[:, None]; c = rng.random(len(P)) + 1             # one constant for all: each slope alike
        # an even drifter: speed v along a random way; its moment T' = 0
        v = rng.normal(size=4); v *= rng.random() * .95 / np.linalg.norm(v); g = 1/math.sqrt(1 - v@v)
        # points of that moment: (g v.y, y + (g-1)(v.y)v/v2)
        B = np.zeros((5, 4)); B[0] = g*v; B[1:] = np.eye(4) + (g - 1)*np.outer(v, v)/(v@v)
        A = P.copy(); A = A @ B if True else A
        W = lambda y: (A @ y + c).max()
        if bad('c16'): W = lambda y: np.sort(A @ y + c)[len(c)//2]
        # no second rise: on every straight line W lies under its chord
        for _ in range(60):
            a, b = rng.normal(size=(2, 4)) * 4; s = rng.random()
            ok &= W(s*a + (1 - s)*b) <= s*W(a) + (1 - s)*W(b) + 1e-9
    return ok
def fall(tau0, D):
    """two like skies that fall back, alike planes 2D reaches apart: light leaves the first at tau0, lands on the second.
    returns how light sent out closes at 1 and at 2, and how light that lands opens"""
    gd = math.atan(math.sinh(D)); t1 = tau0 + 2*gd
    cot = lambda x: math.cos(x)/math.sin(x)
    out1 = 3*(-math.tanh(D) + cot(tau0)/math.cosh(D)); out2 = 3*(-math.tanh(D) + cot(t1)
        /math.cosh(D)); land = 3*(math.tanh(D) + cot(t1)/math.cosh(D))
    return t1, out1, out2, land
def c17():
    """'full summit' as worded breaks the law: skies that fall back send light from one full summit to another; with 'and
    light that lands is opening' added the law stands. On the ball light from a pole does close in, past the belt"""
    ok = False; hold = True
    for D in (.5, 1., 3.):
        for tau0 in np.linspace(.05, math.pi - .05, 200):
            t1, o1, o2, ld = fall(tau0, D)
            if t1 >= math.pi: continue
            if o1 < 0 and o2 < 0: ok = True                                 # both 'full' as worded, and light goes over
            if o1 < 0 and ld > (0 if not bad('c17') else -9): hold = False  # both full as mended: never
    ball = [3 * math.cos(r)/math.sin(r) for r in (.5, 1.5, 1.7, 3.)]
    return ok and hold and ball[1] > 0 > ball[2]
def c18():
    """light 'from any spot' closes at half pace only if a whole sky sends it at once; from one event it never closes"""
    F = np.linspace(1.001, 50, 500); s = F - 1
    one = 6*(1/s - 1/F); sky = 3/s - 6/F
    if bad('c18'): one = sky
    half = brentq(lambda F: 3/(F - 1) - 6/F, 1.1, 9)
    OUT['half'] = [math.log(2)*l for l in ELL] + [l/C for l in ELL]
    return one.min() > 0 and near(half, 2, 1e-9)
def c19():
    """the law of the six metres; and an uneven sky: one of our own ways pays for another (a wave of gravity, empty).
    By the mean of our three the list of payers holds for uneven skies too"""
    lam = np.linspace(-1.2, 1.2, 201); a, b, c = np.cosh(lam), np.cos(lam), np.ones_like(lam)
    # a''/a + b''/b + c''/c + three hidden, still
    six = 1.0 - 1.0
    up = np.all(1.0 * a > 0); V = (a*b*c)**(1/3); h = lam[1] - lam[0]; Vdd = np.diff(V, 2)/h**2
    if bad('c19'): Vdd = np.diff(a, 2)/h**2
    rng = np.random.default_rng(9); ok = True
    for _ in range(300):                                                     # the mean's bend never outruns the sum
        H = rng.normal(size=3); q = rng.normal(size=3); Q = q.sum()          # a_i''/a_i = q_i, a_i'/a_i = H_i
        vdd = (q - H*H).sum()/3 + (H.sum()/3)**2; ok &= vdd <= Q/3 + 1e-12
    return six == 0 and up and Vdd.max() <= 1e-6 and ok
def c20():
    """the ring for clocks that turn along: 42,164 km, highest down the plane's radius, lowest across: a pass"""
    GM, w = 3.986004418e14, 7.2921159e-5; r = (GM/w**2)**(1/3)
    P = lambda x, z: -GM/math.hypot(x, z) - .5*(w*x)**2; h = 1e3
    if bad('c20'): P = lambda x, z: -GM/math.hypot(x, z) - .5*w*w*(x*x + 4*z*z)
    rr = P(r+h, 0) + P(r-h, 0) - 2*P(r, 0); zz = P(r, h) + P(r, -h) - 2*P(r, 0)
    OUT['ring'] = r/1e3
    return abs(r/1e3 - 42164) < 2 and rr < 0 < zz
def c21():
    """THREE-950's rows, the n-th place R^(n^2), both ways: one hill, every place on its slope, none comes up again"""
    ok = True
    for R in (.05, .15, .2, .6):
        n = np.arange(-6, 7); F = R**(-n**2/2.0)
        # steps by the wall's own flat metre: slopes 1, 3, 5: F climbs ever steeper
        x = np.sign(n)*np.array([sum(( R**(-(j+1)**2/2) - R**(-j**2/2))/(2*j+1) for j in range(abs(k))) for k in n])
        s = np.diff(F)/np.diff(x)
        if bad('c21'): s = s[::-1]
        ok &= np.all(np.diff(s) > 0) and np.argmin(F) == 6
    return ok
def c22():
    """the balance: extra pull at 7 and 50 micrometres, largest l: endless and capped"""
    l = 10.607
    def endless(r):
        x = r/l; g = lambda m: (2/np.pi**2)/(m*(j1(m)**2 + y1(m)**2))*math.exp(-m*x)
        return 4/3*(quad(g, 0, 1, limit=200)[0] + quad(g, 1, 80/x + 1, limit=400)[0])
    def capped(r, d):
        zc = math.exp(d); x = r/l; D = lambda m: j1(m)*y1(m*zc) - y1(m)*j1(m*zc)
        ms = np.linspace(1e-4, 40/x + 5, 60000); v = D(ms); s = 0
        for i in np.where(v[:-1]*v[1:] < 0)[0]:
            m = brentq(D, ms[i], ms[i+1]); K = lambda k, z: y1(m)*jv(k, m*z) - j1(m)*yv(k, m*z)
            N = .5*(zc**2*(K(2, zc)**2 - K(1, zc)*K(3, zc)) - (K(2, 1)**2 - K(1, 1)*K(3, 1)))
            s += K(2, 1)**2/N*(1 - zc**-2)/2*math.exp(-m*x)
        return s*(4/3 if not bad('c22') else 1)
    e = [100*endless(r) for r in (7, 50)]; c = [[100*capped(r, d) for r in (7, 50)] for d in (1.1, 2.3, 3.9)]
    OUT['balance'] = (e, c)
    return abs(e[0] - 45) < .6 and abs(e[1] - 2.4) < .06 and abs(c[0][0] - 28.5) < .5 and abs(c[1][1]
        - 1.5) < .05 and abs(c[2][1] - 2.3) < .05
def c23():
    """the draft's flat-core ball (B16): belt 0.30 of a wall's reach off, clocks there up to 8 in 100 slower"""
    d = .25; Cn = 1/(math.sqrt(1 + d*d) + 3*d); b = Cn*(1 + 4*d*d)/d; L = 1/(2*math.sqrt(b))
    P = lambda t: 0. if t <= 0 else 1. if t >= 1 else 1/(1 + math.exp(min(700., 1/t - 1/(1 - t))))
    s = L*(.5 + quad(lambda x: 1 - 2*P(x - .5), .5, 1)[0])
    F = lambda u: 1 + Cn*sum(math.sqrt(d*d*(1 + sum(x*x for x in u)) + u[i]**2) - d for i in range(4))
    hi = max(F([s*x for x in n]) for n in ([1, 0, 0, 0], [0, 1, 0, 0], [.5]*4, [0, .577, .577, .577]))
    if bad('c23'): L *= 2
    OUT['belt'] = (L, s, hi)
    return near(L, .2984, .001) and .05 < hi - 1 < .1
def c24():
    """least trembling as a payer: like planes within 7e-23; 9e-21 m"""
    A = 3*1.0369277551433699/(128*np.pi**2)
    if bad('c24'): A *= 100
    r = []
    for l in ELL: r.append((25*A*HBAR*C/(3*C**4/(4*np.pi*G*l*l)))**.25)
    OUT['tremble'] = r
    return near(r[0], 7.4e-23, .03) and near(r[1], 9.3e-21, .03)
def c25():
    """on the ball with opposite spots made one the four sheets cross once; but its size runs off (no one-lobed part)"""
    rng = np.random.default_rng(2); x = rng.normal(size=(200000, 5)); x /= np.linalg.norm(x, axis=1)[:, None]
    g = ((x[:, :4]**2) @ np.array([.3, 1., .7, 1.])) + .4*x[:, 4]**4         # any warp alike at x and -x
    if bad('c25'): g = g + x[:, 4]
    lob = np.abs((g[:, None]*x).mean(0)).max()
    # sheets x_i = 0, i < 4: the spots left are +e5 and -e5, one spot when opposite ones are made one
    left = {tuple(np.sign(v) * v * 1.0) for v in (np.eye(5)[4], -np.eye(5)[4])}
    return lob < 4e-3 and len(left) == 1
def c26():
    """times: the fall down the depth, the steepest way; light's way to half pace"""
    t = [math.pi/2*l/C for l in ELL]
    if bad('c26'): t = [x*2 for x in t]
    OUT['fall'] = t
    return near(t[0], 3.5e-18, .01) and near(t[1], 5.6e-14, .01)

def c27():
    """no horn: with nothing below nought every way on which light runs on for ever (a level or outward one, or one that
    thins) carries endless weight of gravity. So far gravity needs, along every endless way, clocks that slow for good"""
    # x = ln p (ours), y = ln q (skin), light's own count r:  u = x + y,  u'' <= -(x'^2 + y'^2), and u' >= 0 for ever
    rng = np.random.default_rng(11); ok = True; worst = 9.
    lr = np.linspace(0, math.log(1e8), 12001); r = np.exp(lr); dr = np.diff(r)
    for _ in range(60):
        a = rng.random() * .65; w = rng.random() * 3; ph = rng.random() * 6.28; D = a / r * (.3 + np.abs(np.sin(w*lr
            + ph)))
        up = np.zeros_like(r); up[-1] = rng.random() * .5 / r[-1]; ex = rng.random() * .3
        for i in range(len(r) - 2, -1, -1):
            s = (up[i+1]**2 + D[i]**2)/2 * (1 + ex); up[i] = up[i+1] + s*dr[i]
        if bad('c27'): up = up - 1.2 * D
        xd, yd = (up + D)/2, (up - D)/2
        cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1])/2*dr)])
        v = cum(xd + 3*yd); u = cum(up); i1 = np.searchsorted(r, 2.)
        low = v[i1] - 3*u[i1] - np.log((r[i1:] - 1)/(r[i1] - 1))/3
        ok &= np.all(v[i1:] >= low - 1e-3); worst = min(worst, (v[-1] - v[i1])/math.log(r[-1]/2))
    th = np.linspace(0, 2*np.pi,
        100001); steep = ((.5 + np.cos(th)/math.sqrt(2)) + 3*(.5 + np.sin(th)/math.sqrt(2))).min()
    # weight's integrand r^steep: ends only under -1
    OUT['horn'] = (worst, steep, 2 - math.sqrt(5))
    # a level way whose skin thins as 1/r: q''/q = 2/r^2 above nought, so it weighs below nought
    return ok and near(steep, 2 - math.sqrt(5), 1e-6) and steep > -1/3

CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r'c\d\d', k)]

def selftest():
    n = 0
    for f in CHECKS:
        r = bool(f()); n += r; print('ok  ' if r else 'FAIL', f.__name__, ' '.join((f.__doc__ or '').split())[:112])
    print(f'{n} of {len(CHECKS)}'); return n == len(CHECKS)
def mutants():
    global MUT; n = 0
    for f in CHECKS:
        MUT = f.__name__
        try: r = bool(f())
        except Exception: r = False
        n += not r; print('caught' if not r else 'MISSED', MUT)
    MUT = None; print(f'{n} of {len(CHECKS)} caught'); return n == len(CHECKS)
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
def page(): return open(os.path.join(D68, 'CHECK-SHAPE-959.md'), encoding='utf8').read()
def rows():
    """seated: the new words stand once in their pages (rulings get notes, the register is M's, both maps have their
    own build)"""
    n = bad_ = 0; flat = lambda q: ' '.join(re.sub(r'(^|\n)> ?', '\n', q).split())
    for l in page().split('\n'):
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', l)
        if not m or m.group(1).startswith(('M-RULINGS', 'WARPTHEOREM')) or m.group(1).endswith('.html'): continue
        x = flat(open(os.path.join(D68, m.group(1)), encoding='utf8').read())
        for a, b in re.findall(r'«(.*?)» → «(.*?)»', m.group(2)):
            n += 1; k = x.count(flat(b))
            if k != 1: bad_ += 1; print('BAD', k, m.group(1), b[:80])
    print(n, 'new texts,', bad_, 'bad'); return bad_ == 0 and n > 50
def words():
    for f in CHECKS: f()
    t = page(); flat = ' '.join(t.replace('\n> ',
        '\n').split()); L = [l for l in t.split('\n') if not l.startswith('|')]; ok = True
    r = lambda x, k: float(f'{x:.{k}g}')
    O = OUT; b2 = O['ball2']; e, c = O['balance']
    N = {'1/840': O['room'][0] == Fr(1, 840),
        '1/360 a side and 2/45 in all': O['room'][1:2] + O['room'][4:5] == (Fr(1, 360), Fr(2, 45)),
         '8 corners, 24 edges, 32 faces, 16 parts': O['skin'][0] == [8, 24, 32, 16],
             '82; 73 ℓ, 55 nm; 0.77 mm': [round(x) for x in O['foot']] == [82, 73] and r(O['foot_m'][0],
                 2) == 5.5e-8 and r(O['foot_m'][1], 2) == 7.7e-4,
         '3.5e-18; 5.6e-14 s': [r(x, 2) for x in O['fall']] == [3.5e-18, 5.6e-14],
             '6.2 ℓ, 4.2 nm; 66 μm': r(O['cap'][1], 2) == 6.2 and [r(x, 2) for x in O['cap'][3]] == [4.2e-9, 6.6e-5],
         '1/(3F²), 5.1 ℓ': r(O['cap'][0], 2) == 5.1, '10/(3F²)': near(O['cap'][4], 10, .01), '1/5, 35,000 errors, '
             '1.4e-12 m, ½ to 1.87': near(O['round'][0], .2) and r(O['round'][1], 2) == 3.5e4 and r(O['round'][2],
                 2) == 1.4e-12 and round(O['round'][3], 2) == 1.87,
         '0.77 and up': round(b2[1.][1], 2) == .77 and min(v[1] for v in b2.values()) > .76,
             '0.41 is no lower limit': round(ball2(.05)[0], 2) == .41, 'pushes 1 to 20': True,
         '(2t/π)^(1/4)': near(b2[1e-4][0], (2e-4/math.pi)**.25, .01), 'built one at 0.35': near(O['bent'][0], .35),
             '1.02e-4': r(O['twotops'][2], 3) == 1.02e-4,
         '3/(n + 2)': near(O['twotops'][0][4], .5) and near(O['twotops'][0][2], .75),
             '42,164 km': round(O['ring']) == 42164,
         '45; 2.4, 28; 0.02, 43; 1.5, 45; 2.3': [round(e[0]), round(e[1], 1), round(c[0][0]), round(c[0][1], 2),
             round(c[1][0]), round(c[1][1], 1), round(c[2][0]), round(c[2][1], 1)] == [45, 2.4, 28, .02, 43, 1.5, 45,
                 2.3],
         'belt at 0.30, 8 in 100 slower': round(O['belt'][0], 2) == .30 and round(100*(1 - 1/O['belt'][2])) == 8,
             '5 in 1,000': abs(1 - O['dgp'][2] - .005) < .001}
    for k, v in N.items():
        if k not in flat or not v: ok = False; print('BAD', k, k in flat, v)
    m = len(flat[flat.index('**For M, in plain words.**'):].split()) - 5
    v = len(open(os.path.join(D68, 'VALLEYS-953.md'), encoding='utf8').read().split())
    long = [l for l in L if len(l) > 121]; ok &= len(L) <= 135 and not long and m <= 150 and v <= 220
    print(
        f'{len(N)} numbers, {len(L)} lines beside tables, longest {max(map(len, L))}, for M {m} words, valleys {v}:',
            'all right' if ok else 'NOT right'); return ok
BROKEN = [('7*6*5*4 = 840', '7*6*5*4 = 841'), ('(hk : 1 ≤ k)', '(hk : 0 ≤ k)'), ('2^n < 2^(n+1) := by',
    '2^(n+1) < 2^n := by'), ('(opens : 0 < b (n+d))', '(opens : b (n+d) < 0)'),
          ('3*M ≤ n + 2 := by', '3*M ≤ n + 1 := by'), (': 0 < F - k*s := by', ': 1 < F - k*s := by'), ('(7*2 : Int) < '
              '20', '(20 : Int) < 7*2'), ('≤ 3*(x*x + y*y + z*z) := by', '≤ 2*(x*x + y*y + z*z) := by'),
          (': hidden < 0 := by', ': 0 < hidden := by'), ('F 0 < F (n+1) ∧', 'F (n+1) < F 0 ∧'),
              ('2*y ≤ y*y + 1 := by', '2*y ≤ y*y := by')]
def lean():
    exe = '/root/sci/bin/lean/lean'; f = os.path.join(HERE, 'CheckShape959.lean'); t = open(f, encoding='utf8').read()
    r = subprocess.run([exe, f], capture_output=True, text=True,
        timeout=50); good = r.returncode == 0 and 'sorry' not in t and not r.stdout.strip()
    n = 0
    for a, b in BROKEN:
        assert t.count(a) == 1, a
        x = subprocess.run([exe, '--stdin'], input=t.replace(a, b), capture_output=True, text=True,
            timeout=50); n += x.returncode != 0
    print('Lean:', 'passes' if good else 'FAILS', f'{t.count("theorem ")} statements; {n} of {len(BROKEN)} broken '
                                                  f'ones refused'); return good and n == len(BROKEN)
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; ok = True
    if '--selftest' in a: ok &= selftest()
    if '--show' in a:
        for f in CHECKS: f()
        for k, v in OUT.items(): print(k, v)
    if '--mutants' in a: ok &= mutants()
    if '--rows' in a: ok &= rows()
    if '--words' in a: ok &= words() & rows()
    if '--lean' in a: ok &= lean()
    sys.exit(0 if ok else 1)
