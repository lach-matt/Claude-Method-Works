#!/usr/bin/env python3
"""passage_750.py -- item 750: the books of both universes, how light passes a mouth's edge, why matter doesn't, and what
crosses on balance.  The page is PASSAGE-SUMS-750.md.

Units: r_h = c = hbar = 1, a clock = r_h/c, energies in hbar c/r_h; R^2 = x^2 + w^2, y = R^2 - 1, faces at x = +-b,
b = sqrt(1 - w^2).  Shapes: "pull" f = 1 - 1/R^2, "room" y^2/(1+y+y^2), "bounce" y^3/((1+y)(1+y^2)).
COMPUTED HERE, own code (sympy, numpy, scipy, stdlib):
  V1  light into our mouth and out of position n's: Einstein's tensor outside each, and what each mouth weighs.
  V2  the ledger of both universes, for plain light (a) and for light with its debt (b); what the build is left with.
  V3  the field outside our mouth: the tide's jump when the light has gone by; how many bits a weight can tell.
  V4  the edge of a black mouth: what is barred and what isn't; the stream; the light's colour; the edge's own move.
  V5  the hill outside: the share of light that gets by it.
  V6  a thing with rest mass through each shape: how far behind a ray it comes out, and by its own clock.
  V7  the pull a write allows, under an empty sky; and the plain count of 64 e-folds.
  V8  the lag a cold face can stand: all one way; evened out at random; steady and paid beforehand.
  V9  the largest rest mass over energy, against known things.
  V10 the same with the debt timed to meet the thing at the one face.
  V11 light that sums to nought is no light, and a quantum that arrives weighs its whole energy; what a face with a
      pull lets by at nought.
  V12 what N bits cost at the least, against what a cold face stands; a loan paid back after the write.
  V13 a debt that runs with matter: how long it would have to last by the thing's own clock.
READ (in the record or the task): E, N, the three writes, the mouths' radii, the debt of an empty sky 6.4e-29 E a clock,
the README's quanta (10 to 40 GeV small, 2 to 12 GeV large), its light 0.8 to 1.5 E, with charges 6 to 15 E.
RECALLED: limits on the masses of neutrinos and of light; N bits in T clocks take 2 N ln2/(pi T) at the least (from the
bound on bits by energy on a light front); the most a track of light can owe over a time T, some 1/T.
ASSUMED: Einstein's law in five dimensions; one quantum counts as a round shell of its energy; test light on a still
shape.
Closed here, not read: the state of light that supplies the debt, any coupling of two entangled sides, how anything is
read or told at the far end.
Run: python3 passage_750.py [--selftest]     --selftest runs the checks and then the mutants (a crash isn't a catch).
"""
import math
import sys
import time
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

PI, LN2 = math.pi, math.log(2)
E, N, SKY, L5 = 4.14e27, 2.5e28, 6.4e-29, 1 / 1.5e9
GEV = {"small": 0.19732698 / 8.5e-3, "large": 0.19732698 / 0.21}          # hbar c/r_h in GeV
WR = (("large", 3.7e25), ("small", 2.2e28), ("large", 9.3e28))
QUANTA = {"small": (10., 40.), "large": (2., 12.)}                       # GeV, READ (task)
MUT = None
warnings.filterwarnings("ignore")                                      # the shipclock mutant's endless integral


def on(name):
    return MUT == name


# ------------------------------------------------------------------------------------------------- shapes
def f(kind, x, w):
    R2 = x * x + w * w
    y = R2 - 1
    return {"pull": 1 - 1 / R2, "room": y * y / (1 + y + y * y), "bounce": y ** 3 / ((1 + y) * (1 + y * y))}[kind]


def behind(kind, w, e, x1, x2):
    """light's clock v lost on the way from x2 down to x1 by a thing of energy e per mass; v is the same all along a
    ray, and it is position n's clock for what comes out"""
    q = lambda x: math.sqrt(e * e - f(kind, x, w))
    if on("shipclock"):                                                  # the far clock t instead: it never crosses
        return quad(lambda x: e / (max(f(kind, x, w), 1e-14) * q(x)) - 1, x1, x2, limit=200)[0]
    return quad(lambda x: 1 / (q(x) * (e + q(x))), x1, x2, limit=400)[0]


def own(kind, w, e, x1, x2):
    return quad(lambda x: 1 / math.sqrt(e * e - f(kind, x, w)), x1, x2, limit=400)[0]


# ------------------------------------------------------------------------------------------------- checks
def einstein(g, xs):
    n = len(xs)
    gi = g.inv()
    G = [[[sp.expand(sum(gi[a, d] * (sp.diff(g[d, b], xs[c]) + sp.diff(g[d, c], xs[b]) - sp.diff(g[b, c], xs[d]))
          for d in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    ric = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            ric[b, c] = ric[c, b] = sum(sp.diff(G[a][b][c], xs[a]) - sp.diff(G[a][b][a], xs[c]) + sum(
                G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n))
    R = sum(gi[a, b] * ric[a, b] for a in range(n) for b in range(n))
    return (ric - g * R / 2).applyfunc(sp.simplify), G


def vaidya(s):
    v, R, a, b, c, G5 = sp.symbols("v R a b c G5", positive=True)
    mu = sp.Function("mu")(v)
    g = sp.zeros(5)
    g[0, 0] = -(1 - mu / R ** 2)
    g[0, 1] = g[1, 0] = s
    g[2, 2], g[3, 3], g[4, 4] = R ** 2, R ** 2 * sp.sin(a) ** 2, R ** 2 * sp.sin(a) ** 2 * sp.sin(b) ** 2
    ein, _ = einstein(g, [v, R, a, b, c])
    flow = ein[0, 0] / (8 * sp.pi * G5) * 2 * sp.pi ** 2 * R ** 3          # energy through a sphere a clock
    weight = 3 * sp.pi * mu / (8 * G5)
    rest = [sp.simplify(ein[i, j]) for i in range(5) for j in range(5) if (i, j) != (0, 0)]
    return sp.simplify(sp.diff(weight, v) / flow), rest


def V1():
    """in: ds2 = -f dv2 + 2 dv dR + ..; out: -f du2 - 2 du dR + ..  Nothing else is there but light."""
    a, ra = vaidya(1)
    b, rb = vaidya(-1 if not on("both_gain") else 1)
    return a == 1 and b == -1 and not any(ra) and not any(rb), \
        "our mouth's weight changes by %s times the light that goes in, position n's by %s times what comes out" % (a, b)


def ledger(case, W, M1, Mn):
    """energies as weighed: (light outside, debt outside, left behind, mouth) for each universe, before and after.
    Before: the maker still has what the light and the debt are made from."""
    if case == "a":
        ours = {"before": (W, 0, 0, M1), "after": (0, 0, 0, M1 + W)}
        theirs = {"before": (0, 0, 0, Mn), "after": (W, 0, 0, Mn - W)}
    else:
        left = W if not on("no_rest") else 0
        ours = {"before": (W, 0, 0, M1), "sent": (W, -W, left, M1), "after": (0, 0, left, M1)}
        theirs = {"before": (0, 0, 0, Mn), "after": (W, -W, 0, Mn)}
    return ours, theirs


def V2():
    W, M1, Mn = sp.symbols("W1 M1 Mn", positive=True)
    ok, say = True, []
    for case in "ab":
        o, t = ledger(case, W, M1, Mn)
        for side in (o, t):
            tot = {k: sp.simplify(sum(q) - sum(side["before"])) for k, q in side.items()}
            ok = ok and all(q == 0 for q in tot.values())
        say.append("(%s) mouths change by %s and %s" % (case, sp.simplify(o["after"][3] - M1),
                                                        sp.simplify(t["after"][3] - Mn)))
    left = [1 - q for q in (.8, 1., 1.5, 6., 15.)]
    return ok, "each universe's whole weight stays; " + "; ".join(say) + \
        "; plain light leaves n's mouth %s E at W = 0.8, 1, 1.5, 6, 15 E (light and mouth together always 1 E)" % (
            ", ".join("%.1f" % q for q in left))


def V3():
    R, mu, W = sp.symbols("R mu W", positive=True)
    tide = lambda m: -sp.diff(1 - m / R ** 2, R, 2) / 2                   # stretch along R, c^2/r_h^2
    jump = sp.simplify(tide(mu + W) - tide(mu)) * R ** 4 / W
    want = 3 if not on("flat4d") else 2
    bits = [math.log2(E * T) for _, T in WR]
    spin = math.log2(E)                                                  # a spin of up to about E r_h/c, in hbar
    few = 188 + 2 * spin + 4 * spin + 14                                 # weight, two spins, four of motion, charge
    ok = jump == want and 170 < min(bits) and max(bits) < 190 and few < 1000 and few < N / 1e25
    return ok, "the tide at sphere R rises by %s W/R^4 once the light is inside R; a weight read over a whole write " \
        "tells %.0f to %.0f bits, all numbers together some %.0f, of %.1e" % (
            jump, min(bits), max(bits), few, N)


def V4():
    v, R, a, b, c, t = sp.symbols("v R a b c t", positive=True)
    F = 1 - 1 / R ** 2
    # light that goes in: dv = 0, and R itself counts evenly along it (Gamma^a_RR = 0 in light's clock)
    g = sp.Matrix([[-F, 1], [1, 0]])
    gi = g.inv()
    xs = [v, R]
    gam = [sum(gi[i, d] * (2 * sp.diff(g[d, 1], R) - sp.diff(g[1, 1], xs[d])) for d in range(2)) / 2 for i in range(2)]
    even = all(sp.simplify(q) == 0 for q in gam) and g.det().subs(R, 1) == -1
    # the stream: -dt^2 + (dR + s dt)^2, s = 1/R; speeds of light in and out
    s = 1 / R if not on("half_stream") else 1 / (2 * R)
    stream = sp.simplify(-1 + s ** 2 + F) == 0
    out, inn = (1 - s).subs(R, 1), (-1 - s).subs(R, 1)
    # colour to one who fell from rest far off: w/(1 + s); to one who hovers: w/sqrt F
    fall = (1 / (1 + s)).subs(R, 1)
    # the bend of space at the edge (Kretschmann, five dimensions)
    K = sp.simplify(sp.diff(F, R, 2) ** 2 + 6 * (sp.diff(F, R) / R) ** 2 + 12 * ((1 - F) / R ** 2) ** 2)
    # the edge comes out to meet the light: the last ray that will just stay, traced back from the shell
    meet = {}
    for W in (1 / E, 1.0):
        r1 = math.sqrt(1 + W)
        back = solve_ivp(lambda u, q: (q * (2 + q)) / (1 + q) ** 2 / 2, (0, -3), [W / (1 + r1)], rtol=1e-10,
                         atol=1e-45).y[0, -1]
        meet[W] = (r1, back * (1 + r1) / W)
    ok = even and stream and out == 0 and inn == -2 and fall == sp.Rational(1, 2) and K.subs(R, 1) == 72
    ok = ok and abs(meet[1 / E][1] - math.exp(-3)) < 1e-6
    return ok, "in: a steady run in R, nothing there at R = 1; light in the stream there: %s out, %s in; colour to " \
        "one who falls %s, bend %s; before the light comes the edge has moved out by %.1e (one unit of light) or to " \
        "%.3f (W = E), a factor e a clock" % (out, -inn, fall, K.subs(R, 1), 1 / (2 * E), meet[1.0][0])


def share(om, l):
    """share of light on our plane (V = f l(l+1)/R^2) that gets by the hill of an empty hole"""
    V = lambda R: (1 - 1 / R ** 2) * l * (l + 1) / R ** 2 * (1 if not on("low_hill") else .5)
    rhs = lambda s, y: [1 - 1 / y[0].real ** 2, y[2], (V(y[0].real) - om * om) * y[1]]
    s = solve_ivp(rhs, (0, 80 + 120 / om), np.array([1 + 1e-7, 1, -1j * om], complex), rtol=1e-9, atol=1e-12,
                  method="DOP853")
    R, a, b = s.y[0, -1].real, s.y[1, -1], s.y[2, -1]
    q = math.sqrt(om * om - V(R))
    return 1 / abs((a + 1j * b / q) / 2 * math.sqrt(q / om)) ** 2


def V5():
    t = [share(q, 1) for q in (.43, .5, .645, 1., 1.72)]
    top = [math.sqrt(l * (l + 1)) / 2 for l in (1, 2, 3)]
    ok = abs(t[1] - .22) < .015 and t[0] < t[2] < t[3]                   # witness: 78 percent turned back at 0.5, READ
    slope = math.log(share(.66, 1) / share(.63, 1)) / math.log(.66 / .63)
    return ok, "light's lowest wave gets by at 10, 11.6, 15, 23, 40 GeV (small mouth): %s; the hill's top is %.1f GeV " \
        "(small), %.2f GeV (large); at 15 GeV a colour off by 1 part puts the share off by %.1f, so a debt that comes " \
        "over the hill must match in colour to %s" % (
            ", ".join("%.2f" % q for q in t), top[0] * GEV["small"], top[0] * GEV["large"], slope,
            ", ".join("%.0e" % ((64 / T) ** 2 / slope) for _, T in WR))


def V6():
    ok, rows = True, []
    for kind, w in (("pull", .6), ("pull", 1.), ("room", .6), ("bounce", .6)):
        b, X = math.sqrt(1 - w * w), math.sqrt(4 - w * w)
        r = [behind(kind, w, e, -X, X) for e in (1, 2, 10)] + [behind(kind, w, 1, -b, b) if b else 0.]
        big = behind(kind, w, 1e4, -X, X) * 1e8 / X
        ok = ok and max(r) < 5 and abs(big - 1) < 1e-3
        rows.append("%s, throat %.1f: %.2f, %.2f, %.4f (%.2f between the faces; own clock %.2f)" % (
            kind, w, *r, own(kind, w, 1, -X, X)))
    return ok, "behind a ray from R = 2 to R = 2, at e = 1, 2, 10: " + "; ".join(rows) + \
        "; for large e it is the half length over e^2"


def strict(T):
    """largest pull under which an empty sky's debt, k^2 SKY a clock, crowded by sinh^2(ku/2)/k^2, stays under E"""
    lo, hi = 1e-3 / T, 700 / T
    lam = SKY if not on("no_crowding") else SKY / T ** 2
    for _ in range(200):
        k = math.sqrt(lo * hi)
        lo, hi = (lo, k) if lam * (math.sinh(k * T) / (2 * k) - T / 2) > 1 else (k, hi)
    return lo


def V7():
    k = [strict(T) for _, T in WR]
    ok = abs(k[0] / 2.6e-25 - 1) < .02 and all(q * T < 11 for q, (_, T) in zip(k, WR))    # 2.6e-25 is READ (748)
    return ok, "writes %s clocks: a pull under %s; plain count %s; so extra weight on average under %s E, or %s" % (
        *[", ".join("%.1e" % q for q in z) for z in ([T for _, T in WR], k, [64 / T for _, T in WR],
          [q * q for q in k], [(64 / T) ** 2 for _, T in WR])],)


# ------------------------------------------------------------------------------------------------- the lag
def crowd(ev, T, D0=0.0):
    """What drifts up to a white face at gap x runs as x' = -(x^2 - D)/2, D = the mouth's extra weight over E (the one
    face).  With x = 2 p'/p this is p'' = (D/4) p, and rays are crowded by p^2.  Jumps of D are taken exactly.
    Returns p(T) over its value at a face that is cold all along."""
    p, q, t, D = 1.0, .5, 0.0, D0
    for te, j in ev + [(T, 0.0)]:
        h = te - t
        if h > 0:
            a = D / 4 * h * h
            r = math.sqrt(abs(a))
            if r < 1e-6:
                c, s = 1 + a / 2, h * (1 + a / 6)
            elif a > 0:
                c, s = math.cosh(r), h * math.sinh(r) / r
            else:
                c, s = math.cos(r), h * math.sin(r) / r
            p, q = c * p + s * q, D / 4 * s * p + c * q
        t = te
        D += j if not on("deaf_face") else 0.0
    return p / (1 + T / 2)


def train(at, lag, T, n, before=0.0):
    ev = sorted([(t, 1 / n) for t in at] + [(t + s, -1 / n) for t, s in zip(at, lag)])
    return crowd([q for q in ev if 0 <= q[0] < T], T, -before)


def V8():
    """a write of T = 1e5 clocks with n = 1e4 quanta of 1/n each (W = E)"""
    T, n = 1e5, 10000
    rng = np.random.default_rng(5)
    even, rand = (np.arange(n) + .5) * T / n, lambda: np.sort(rng.uniform(0, T, n))
    one = {}
    for kap in (1., 10.):                                               # lag kap^2/T: the pull kap/T all along
        want = (math.cosh(kap / 2) + T / kap * math.sinh(kap / 2)) / (1 + T / 2)
        one[kap] = [train(at, [kap ** 2 / T] * n, T, n) / want for at in (even, rand())]
    ok = all(abs(q - 1) < .02 for z in one.values() for q in z)
    sr = 4 * math.sqrt(30 * n) / T                                      # where chance alone does damage of order one
    spread = [np.std([train(at, [m * sr] * n, T, n, n / T * m * sr / n) for at in (rand() for _ in range(12))])
              for m in (.1, 1.)]
    paid = [train(even, [s] * n, T, n, s / T) for s in (.1, 1., 100.)]
    not_paid = train(even, [.1] * n, T, n)
    ok = ok and .02 < spread[0] < .3 and spread[1] > .3 and all(.4 < q < 1.1 for q in paid) and not_paid > 1e9
    return ok, "one way, lag K^2/T: as a steady pull K/T to %.3f; paid beforehand, coming at random: damage %.2f at a " \
        "tenth of 22 sqrt(n)/T, %.1f at it; paid beforehand and evenly spaced: factors %s at lags 0.1, 1, 100 clocks; " \
        "lag 0.1 not paid: %.0e" % (max(abs(q - 1) for z in one.values() for q in z), *spread,
                                    ", ".join("%.2f" % q for q in paid), not_paid)


def limits():
    """m c^2 over energy; the way between the faces is 2b, the thing falls b/e^2 behind on it, half of it at each face"""
    b, out = .8, []
    for m, T in WR:
        q = QUANTA[m] if T != 9.3e28 else (.5, 1.)
        num = [E / (z / GEV[m]) for z in q]                              # how many quanta, W = E
        lags = [strict(T) ** 2 * T, 64 ** 2 / T, 22 * math.sqrt(min(num)) / T]
        out.append((m, T, lags, [math.sqrt((2 if not on("square") else 2e-6) * s / b) for s in lags], q))
    return out


def V9():
    L = limits()
    ok, say = True, []
    for m, T, lags, r, q in L:
        nu = [.05e-9 / z for z in q]
        el = [.511e-3 / z for z in q]
        ok = ok and r[0] < min(nu) and max(nu) < r[2] < min(el) and 1e-27 / q[0] < r[0] / 1e10
        say.append("%s, %.1e: lag %.1e, %.1e, %.1e; rest over energy %.1e, %.1e, %.1e; in eV %.0e, %.0e, %.0e; a 0.05 "
                   "eV neutrino has %.1e to %.1e, an electron %.1e to %.1e" % (
                       m, T, *lags, *r, *[z * q[-1] * 1e9 for z in r], *nu[::-1], *el[::-1]))
    b, e = .8, 1e5
    ok = ok and abs(behind("room", .6, e, -b, b) * e * e / b - 1) < 1e-3
    return ok, "strict, plain count, evened by chance:\n        " + "\n        ".join(say)


def V10():
    """one face, debt on the ray that meets the thing just there: at gap x they are x/(2e^2) apart, so D = c x with
    c = 1/(2 e^2 T): x' = -(x^2 - c x)/2, a pull c/2, and the crowding over the write"""
    T, out = 1e6, []
    for e in (1., 3.):
        c = 1 / (2 * e * e * T) * (1 if not on("two_faces") else 1e3)
        s = solve_ivp(lambda t, q: [-(q[0] ** 2 - c * q[0]) / 2, q[0] - c / 2], (0, T), [1., 0.], rtol=1e-9, atol=1e-13)
        out.append(s.y[1, -1] - 2 * math.log(1 + T / 2))
    return all(abs(q) < .5 for q in out), "extra crowding over a write, e = 1 and 3: %.2f, %.2f e-folds" % tuple(out)


def V11():
    """free light: H = sum of w n.  Whatever the state, it is empty with a chance of at least 1 - <H>/w_least, and its
    weight is at least that of the quanta that are there."""
    rng = np.random.default_rng(3)
    wv = np.array([1., 2., 3.])
    occ = np.array([(i, j, k) for i in range(4) for j in range(4) for k in range(4)])
    H = occ @ wv - (3. if on("debt_waves") else 0.)                      # mutant: waves that carry energy below nought
    ok = True
    for _ in range(300):
        psi = rng.normal(size=(64, 3)) + 1j * rng.normal(size=(64, 3))
        psi *= np.exp(-rng.uniform(0, 6) * occ.sum(1))[:, None]
        p = (abs(psi) ** 2).sum(1)
        p /= p.sum()
        ok = ok and p[0] >= 1 - p @ H - 1e-12 and p @ H >= p @ (occ[:, 1] * 2. + occ[:, 2] * 3.) - 1e-12
    r, s = .3, np.linspace(0, PI, 400)                                    # a squeezed wave of one colour
    T = 2 * math.sinh(r) ** 2 - 2 * math.sinh(r) * math.cosh(r) * np.cos(2 * s)
    dip, mean = T.min(), 2 * math.sinh(r) ** 2
    # straight sum: flow at a face = flow far off + (f f'' - f'^2/2)/(96 pi) there, f' = 2k
    x, k = sp.symbols("x k", positive=True)
    F = sp.tanh(2 * k * x)                                               # any f with slope 2k at the face
    st = (F * sp.diff(F, x, 2) - sp.diff(F, x) ** 2 / 2) / (96 * sp.pi)
    gap = sp.simplify(st.subs(x, 0) + k ** 2 / (48 * sp.pi))
    need = [math.sqrt(48 * PI * E / (n * T)) for n, T in ((15800, 3.7e25), (18, 2.2e28))]
    pas = [strict(T) ** 2 * T / (48 * PI) for _, T in WR]
    ok = ok and dip < 0 < mean and gap == 0 and need[0] > .5 and max(pas) < 1e-20
    return ok, "nought only when empty, and never less than the quanta there weigh (300 states); a squeezed wave dips " \
        "to %.2f with %.2f on balance; at a face with pull k light of k^2/(48 pi) a clock and track gets by at " \
        "nought: for E in a write k = %.1f (15,800 tracks), %.1f (18); at a cold one %.0e of a unit in a whole write" % (
            dip, mean, *need, max(pas))


def V12():
    cost = [2 * N * LN2 / (PI * T) for _, T in WR]
    allow = [[strict(T) ** 2 * E, (64 / T) ** 2 * E] for _, T in WR]
    if on("huge_slack"):
        allow = [[q * 1e30 for q in z] for z in allow]
    short = [[c / a for a in z] for c, z in zip(cost, allow)]
    ok = all(q > 1e20 for z in short for q in z)
    ev = [1e9 * GEV[m] * a[1] for (m, _), a in zip(WR, allow)]
    low = [a[1] / (QUANTA[m][0] / GEV[m] if T != 9.3e28 else .5 / GEV[m]) for (m, T), a in zip(WR, allow)]
    soft = [a[1] * T / (2 * PI) for (_, T), a in zip(WR, allow)]
    loan = [T * E for _, T in WR]
    return ok, "N bits cost at least %s units (%s E; %s GeV), %s eV a bit; a cold face stands %s units, short by %s; " \
        "in eV %s in all; chance that one README quantum is there %s; quanta as long as the write %s; tracks to owe E " \
        "for a write %s" % (*[", ".join("%.1e" % q for q in z) for z in (
            cost, [c / E for c in cost], [c * GEV[m] for c, (m, _) in zip(cost, WR)],
            [1e9 * c * GEV[m] / N for c, (m, _) in zip(cost, WR)], [a[1] for a in allow])],
            " to ".join("%.0e" % q for q in (min(min(z) for z in short), max(max(z) for z in short))),
            *[", ".join("%.0e" % q for q in z) for z in (ev, low, soft, loan)])


def V13():
    """own time between the faces (2b/e clocks) against hbar/(m c^2), how long a debt of the same kind can last"""
    out = []
    for name, m, en, where in (("electron", .511e-3, 15., "small"), ("electron", .511e-3, 5., "large"),
                               ("neutrino", .05e-9, 15., "small"), ("proton", .938, 15., "small")):
        e = en / m
        t = 1.6 / e * (m / GEV[where]) * (1 if not on("lab_clock") else e)
        out.append((name, where, t))
    ok = all(q[2] < 1e-2 for q in out)
    return ok, "between the faces, in units of hbar/mc^2: " + ", ".join("%s (%s) %.0e" % q for q in out)


CHECKS = [V1, V2, V3, V4, V5, V6, V7, V8, V9, V10, V11, V12, V13]
MUTS = [("both_gain", V1), ("no_rest", V2), ("flat4d", V3), ("half_stream", V4), ("low_hill", V5), ("shipclock", V6),
        ("no_crowding", V7), ("deaf_face", V8), ("square", V9), ("two_faces", V10), ("debt_waves", V11),
        ("huge_slack", V12), ("lab_clock", V13)]


def run():
    good = True
    for c in CHECKS:
        ok, say = c()
        good = good and bool(ok)
        print("%-4s %-4s %s" % ("ok" if ok else "FAIL", c.__name__, say))
    return good


def mutants():
    global MUT
    caught = 0
    for name, c in MUTS:
        MUT = name
        try:
            ok, _ = c()
            word = "MISSED" if ok else "caught"
        except Exception as err:                                         # a crash isn't a catch
            word = "CRASH (%s)" % type(err).__name__
        MUT = None
        caught += word == "caught"
        print("mutant %-12s on %-4s %s" % (name, c.__name__, word))
    print("%d of %d mutants caught" % (caught, len(MUTS)))
    return caught == len(MUTS)


if __name__ == "__main__":
    t0 = time.time()
    good = run()
    if "--selftest" in sys.argv[1:]:
        good = mutants() and good
    print("%s  %.0f s" % ("all good" if good else "NOT good", time.time() - t0))
    sys.exit(0 if good else 1)
