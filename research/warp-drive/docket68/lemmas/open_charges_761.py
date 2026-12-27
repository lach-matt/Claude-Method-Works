#!/usr/bin/env python3
"""open_charges_761.py -- item 761, lot "charges" (O005, O064, O065, O069 to O072), and what magnetism can do for 760's throat.

COMPUTED here: whether a thin round throat stands still with lines whose pull along the way goes as r^-n (K1, K2) and a
whole README's passage at the README's own size (K3); how many lines that is, by the plain law and by the law of 676
(K4); what share of the price our plane's lines can carry (K5, exact); the strongest field that lasts a write (K6); that
the lines thread both mouths with one count (K7, exact); which count comes by itself (K8); the quantum energy of the
known particles on endless lines (K9, exact sign); electric lines through the three-sphere (K10); the hole's own kicks,
added up (K11); when a closing hole sheds its charges (K12); a charge that carries all three forces (K13); a hard knock
(K14); making and aiming (K15); how firmly light itself is held (K16, exact).
READ in the record: E = 4.14e27 hbar c/r_h, the two l, our plane's push 3 c^4/(4 pi G l^2), sigma = 2 F^2 M
(tension_sums_750, FIELD-PROOF); the ring that tears a pair (magnetic_weight.Loop, imported and run, not rewritten); the
well 2.4 pi e^2 sigma r^3, our plane's own part (2/15) r_c l/r^2 (alike_sides, SMALL-734); the like bulks' hold 0.42 r/l
and the push 0.266 d^3 (alike_sides.alone); 54 kinds of track for each line (mmp_corridor); couplings at 10 TeV and the
454 TeV of a pole, as 1/sqrt(l) (magnetic_weight).
ASSUMED: Einstein's law; round and thin; both planes alike; the heavy field at strength one; all the hole's quanta go
into the bulk (K11: it overstates the kicks).  RECALLED: the highest cosmic ray, 3.2e20 eV.
CLOSED here and not touched: coupling entangled sides, finding or reading a share, light that keeps a face quiet.
Units: hbar = c = 1, lengths in metres or r_h, as said.  "small" and "large" are the mouths at the ends of the window.
Run: python3 open_charges_761.py | --selftest (every check, then a mutant for each; a mutant that crashes is NOT caught)
"""
import math
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

LEM = os.path.dirname(os.path.abspath(__file__))
HBARC, GEV, AL, LP2, E0, WB = 3.16152677e-26, 1.97326980e-16, 7.2973525693e-3, 2.612e-70, 4.14e27, 4.135667696e-15
MU0, CC, EC = 4e-7 * math.pi, 299792458.0, 1.602176634e-19
EE = math.sqrt(4 * math.pi * AL)
GG = 2 * math.pi / EE
ELL = {"small": 0.667e-9, "large": 10.607e-6}
WRITE = {"small": (2.2e28,), "large": (3.7e25, 9.3e28)}
MUT = set()
BARRIER = {}


def mut(k):
    return k in MUT


def sc(name):
    ell = ELL[name]
    g5 = LP2 * ell
    sig = 3 / (4 * math.pi * LP2 * ell**2)
    return {"ell": ell, "g5": g5, "rh": (8 * E0 * g5 / (3 * math.pi))**(1 / 3), "sig": sig, "M": (sig / 2)**0.25,
            "l5": g5**(1 / 3), "r0": math.sqrt(GG / (4 * math.pi * math.sqrt(sig)))}


# ------------------------------------------------------------------ does the throat stand still?
def side(u, d, n, eta):
    """one side's part of the test, a = 1: f = 1 - m(r)/r^2, u = f(a), m' = d r^-n, d = 2Q; the holder's stiffness eta"""
    cold = 0 if mut("K1") else (2 * (1 - u) - d)**2 / (4 * u)
    return (-6 * (1 - u) + (4 + n) * d) / 2 - cold - (2 + 3 * eta) * (2 * u - 1 + d / 2)


def shape(r, u, d, n):
    return 1 - ((1 - u) + d * ((1 - r**(1 - n)) / (n - 1)))/r**2


def K1():
    """the side sum against V'' read off the junction itself"""
    rng, worst = np.random.default_rng(3), 0
    for _ in range(12):
        n, eta = float(rng.choice([3, 2, 0])), rng.uniform(0, 1)
        u1, u2, d = rng.uniform(.1, 1.2), rng.uniform(.1, 1.2), rng.uniform(.2, 3)
        q1, q2, h = math.sqrt(u1), math.sqrt(u2), 2e-3

        def dq(u):
            return (2 * (1 - u) - d) / (2 * math.sqrt(u))
        s0, k = q1 + q2, (dq(u1) + dq(u2) - q1 - q2) / 3               # k = S + P

        def s(r):
            return r * s0 - r * k / (1 + eta) * (r**(-3 * (1 + eta)) - 1)

        def v(r):                                                      # speed squared that the junction asks for at r
            a, b = shape(r, u1, d, n), shape(r, u2, d, n)
            return ((s(r) + (a - b) / s(r)) / 2)**2 - a
        curve = -(v(1 + h) - 2 * v(1) + v(1 - h)) / h**2               # V'' > 0 is steady
        mine = (side(u1, d, n, eta) / q1 + side(u2, d, n, eta) / q2) / (1 / (2 * q1) + 1 / (2 * q2))
        worst = max(worst, abs(curve - mine) / (1 + abs(curve)))
    return worst < 2e-3, "side sum against the junction, 12 throats: worst miss %.0e" % worst


def K2():
    """least pull of the lines (Q, of the price 2Ea/r_h) with which any throat stands; and lines on our side only"""
    u, d, out, one = np.linspace(1e-3, 1.6, 700)[:, None], np.linspace(0, 4, 1601)[None, :], {}, {}
    for n in (3, 2, 0):
        qs = [d[0][(side(u, d, n, e) > 0).any(0)] / (1 if mut("K2") else 2) for e in np.linspace(0, 1, 11)]
        out[n] = min(q.min() for q in qs)
        gate = [u[:, 0][(side(u, d, n, e) > 0).any(1)].max() for e in (0, 1 / 3, 1)]
        out[n, "gate"] = [round(float(g), 2) for g in gate]
    for e in (0, 1 / 3, 1):                                            # n = 3, theirs without lines, weight >= 0
        w = []
        for x in np.linspace(.4, 2, 81):
            ours, theirs = side(u, 2 * x, 3, e) / np.sqrt(u), side(u, 0., 3, e) / np.sqrt(u)
            ok = (ours + theirs[:, 0][None, :] > 0) & (u[:, 0][None, :] <= 1)
            w += [1 - q + x for q in u[:, 0][ok.any(1)]]
        one[round(e, 2)] = min(w)
    ok = .28 < out[3] < .30 and .34 < out[2] < .36 and .61 < out[0] < .63
    ok = ok and .98 < one[0] < 1.05 and 1.25 < one[1] < 1.35
    return ok, "least Q %.2f, %.2f, %.2f for a pull as r^-3, r^-2, r^0; highest gate^2 %s; lines on our side only: ours \
weighs %.2f to %.2f a^2 E at least" % (out[3], out[2], out[0], [out[n, "gate"] for n in (3, 2, 0)],
                                       one[0], one[1])


def path(n, eta, a0, Q, u1, u2, steps=16):
    """a whole README (weight E) goes over quasi-still, the count of lines kept.  Colours, cost, sizes, or None"""
    d0, mm = 2 * Q, [(1 - u1) * a0**2, (1 - u2) * a0**2]

    def inner(r):
        return d0 * a0 * a0 * (1 - (r / a0)**(1 - n)) / (n - 1)

    def f(r, i):
        return 1 - (mm[i] + inner(r)) / r**2

    def fp(r, i):
        return 2 * (mm[i] + inner(r)) / r**3 - d0 * a0 * (a0 / r)**n / r**2
    q = [math.sqrt(u1), math.sqrt(u2)]
    s0 = -(q[0] + q[1]) / a0
    k = (fp(a0, 0) / (2 * q[0]) + fp(a0, 1) / (2 * q[1]) + s0) / 3

    def sp(r):
        return -s0 - k / (1 + eta) * ((a0 / r)**(3 * (1 + eta)) - 1) + 3 * k * (a0 / r)**(3 * (1 + eta))
    a, col, cost = a0, [], []
    for i in range(steps + 1):
        u = [f(a, 0), f(a, 1)]
        if min(u) <= 0:
            return None
        q = [math.sqrt(x) for x in u]
        dd = d0 * a0 * (a0 / a)**n / a
        if side(u[0], dd, n, eta) / q[0] + side(u[1], dd, n, eta) / q[1] <= 0:
            return None
        col.append(q[1] / q[0])
        cost.append(2 * a * a * (q[0] + q[1]))
        if i == steps:
            break
        mm[0] += 1 / steps
        mm[1] -= q[1] / q[0] / steps

        def off(r):
            x, y = f(r, 0), f(r, 1)
            return None if min(x, y) <= 0 else fp(r, 0) / (2 * math.sqrt(x)) + fp(r, 1) / (2 * math.sqrt(y)) - sp(r)
        x = a
        for _ in range(30):
            g, g2 = off(x), off(x * (1 + 1e-6))
            if g is None or g2 is None:
                return None
            dx = max(-.05 * x, min(.05 * x, -g / ((g2 - g) / (1e-6 * x))))
            x += dx
            if abs(dx) < 1e-10 * x:
                break
        else:
            return None
        a = x
    return min(col), max(col), max(cost)


def K3():
    """at the README's own size, a = 1: how many of 2000 thrown starts let a whole README over, colours within 5 times"""
    got = {}
    for n in (3, 2, 0):
        for eta in (0., 1 / 3, 1.):
            rng, hits, best = np.random.default_rng(5), 0, 99
            for _ in range(2000):
                p = path(3 if mut("K3") else n, eta, 1., rng.uniform(.6, 1.4), rng.uniform(.95, 1.8),
                         rng.uniform(.002, .6))
                if p and p[0] > .2 and p[1] < 5:
                    hits, best = hits + 1, min(best, p[2])
            got[n, round(eta, 2)] = (hits, best)
    ok = got[3, .33][0] > 100 and got[2, .33][0] > 30 and got[0, 0.][0] > 0 and got[0, .33][0] == got[0, 1.][0] == 0
    return ok, "; ".join("r^-%d, eta %.2f: %d%s" % (*k, v[0], ", from %.1f E" % v[1] if v[0] else "")
                         for k, v in got.items())


# ------------------------------------------------------------------ how many lines
def lines(name, Q=1.1, a=.99):
    s = sc(name)
    R, D = a * s["rh"], 2 * Q * a * E0 / s["rh"]**2                    # D: the pull along the way, 1/m^2
    ball = 4 * math.pi * R * R
    plain = math.sqrt(2 * ball * D) / GG
    root = 1 + D / (ball * s["sig"])
    b = math.sqrt(root**2 - 1) if not mut("K4") else math.sqrt(2 * (root - 1))
    own = ball * math.sqrt(s["sig"]) * b / GG
    return {"pull N": D * HBARC, "plain": plain, "plain T": plain * WB / ball, "plain Wb": plain * WB, "own": own,
            "own T": own * WB / ball, "own Wb": own * WB, "b": b, "law ends b": 1 / (s["l5"] * s["M"]),
            "b1 T": math.sqrt(MU0 * s["sig"] * HBARC),
            "snap": math.sqrt(70 / math.pi * 2 * D / plain) * GEV / 1e3, "b1 lines": ball * math.sqrt(s["sig"]) / GG}


def K4():
    a, b = lines("small"), lines("large")
    ok = abs(a["plain"] / 2.27e13 - 1) < .01 and abs(b["plain"] / a["plain"] - 1) < 1e-9
    ok = ok and abs(a["own"] / 1.33e17 - 1) < .02 and abs(b["own"] / 3.34e18 - 1) < .02
    ok = ok and abs(lines("small", 1, 1)["plain"] / math.sqrt(16 * AL * E0) - 1) < 1e-9
    ok = ok and all(x["b"] / x["law ends b"] > 1e3 for x in (a, b))
    keys = ("pull N", "plain", "plain T", "plain Wb", "own", "own Wb", "b", "law ends b", "b1 T", "b1 lines", "snap")
    return ok, "a = 0.99, Q = 1.1: " + "; ".join("%s: %.2g N, plain %.3g lines (%.1e T, %.2g Wb), 676 %.3g (%.0f Wb), \
b %.1e, that law ends at b %.1e; b = 1 is %.2g T, %.2g lines; by the plain law they \
snap unless a pole weighs over %.2g TeV" % (k, *[v[q] for q in keys])
                                                 for k, v in (("small", a), ("large", b)))


def K5():
    """share of the price 2Ea/r_h that our plane's lines carry: (4/pi)(a/l)(sqrt(1+b^2) - 1), exact"""
    worst, wide = 0, {}
    for k in ELL:
        s = sc(k)
        for a in (.5, 1, 30):
            for b in (.3, 1.5, 40):
                R = a * s["rh"]
                direct = 4 * math.pi * R * R * s["sig"] * (math.sqrt(1 + b * b) - 1) / (2 * E0 * a / s["rh"]**2)
                rule = (2 if mut("K5") else 4) / math.pi * R / s["ell"] * (math.sqrt(1 + b * b) - 1)
                worst = max(worst, abs(direct / rule - 1))
        wide[k] = .29 * math.pi / 4 / (math.sqrt(1 + 1.5**2) - 1)
    return worst < 1e-9, "miss %.0e; at the field that lasts (b 1.5) Q = 0.29 asks for a throat %.2f l wide" % (
        worst, wide["small"])


def barrier():
    if not BARRIER:
        sys.path.insert(0, LEM)
        import magnetic_weight as mw
        loop, a = mw.Loop(24), mw.ratio(1.0)
        for b in (.4, .5, .6, .7, .85, 1., 1.2, 1.41, 1.6, 2., 2.5, 3., 4., 5., 7., 10.):
            BARRIER[b] = loop.barrier(b, a)[0]
    x, y = np.log(list(BARRIER)), np.log(list(BARRIER.values()))
    return lambda b: math.exp(np.interp(math.log(b), x, y))


def tries(b, s, r, clocks, count, room=None, span=None):
    pull = GG * math.sqrt(s["sig"]) * b / math.sqrt(1 + b * b)
    vol = room or .02 * 4 * math.pi * r**3
    return math.log(pull**2 / (8 * math.pi**3) * vol * (span or r * clocks) / max(1, .1 * count))


def lasting(name, clocks):
    s, S = sc(name), barrier()
    n = lambda b: 4 * math.pi * s["rh"]**2 * math.sqrt(s["sig"]) * b / GG
    b = brentq(lambda b: S(b) - (.5 if mut("K6") else 1) * tries(b, s, s["rh"], clocks, n(b)), .41, 9.9)
    return b, n(b), n(b) * WB / (4 * math.pi * s["rh"]**2), 4 / math.pi * s["rh"] / s["ell"] * (math.sqrt(1 + b * b) - 1)


def K6():
    out = {(k, w): lasting(k, w) for k in ELL for w in WRITE[k] + (1.,)}
    S = barrier()
    ok = all(1.3 < out[k, w][0] < 1.7 for k in ELL for w in WRITE[k]) and S(10) < 10 < S(5) < S(2)
    ok = ok and 5e-9 < out["small", 2.2e28][3] < 3e-8 and 1e-11 < out["large", 9.3e28][3] < 5e-11
    return ok, "; ".join("%s, %.1e clocks: b %.2f, %.2g lines, %.2g T, %.1e of the price" % (*k, *v)
                         for k, v in out.items()) + "; what stands in the way: " + ", ".join(
                             "%.0f at b %g" % (S(b), b) for b in (1, 2, 5, 10))


# ------------------------------------------------------------------ the filling by itself
def K7():
    """bulk lines through the round throat (a closed three-sphere, here any closed web of cells): they add up to nought,
    and what goes in through one half comes back through the other, the same count as our plane's own flux at the edge"""
    rng, worst = np.random.default_rng(1), 0
    for _ in range(50):
        flow = rng.integers(-5, 6, (40, 40))
        flow = flow - flow.T if not mut("K7") else flow                # what leaves one cell enters the next
        source = flow.sum(1)                                           # bulk lines that come out in each cell
        up = np.arange(40) < 17
        edge = flow[np.ix_(up, ~up)].sum()               # our plane's flux, through the edge between the halves
        worst = max(worst, abs(source.sum()), abs(source[up].sum() - edge), abs(source[~up].sum() + edge))
    return worst == 0, "all through: 0; one half n, the other -n, n our plane's count; worst miss %d in 50 webs" % worst


def K8():
    """the cost of n lines through the throat, both sides, on our plane's law; the known particles' energy on them"""
    s = sc("large")

    def cost(n, a):                                                    # in hbar c/a
        def r(x):
            b2 = (GG * n / (4 * math.pi * x * x))**2 / s["sig"]
            return 4 * math.pi * x * x * s["sig"] * b2 / (math.sqrt(1 + b2) + 1)
        return 2 * a * quad(lambda t: r(a / t) * a / t**2, 1e-9, 1, limit=400)[0]
    one = 2 * GG**2 / (8 * math.pi)
    a = s["rh"]
    soft = [cost(n, a) for n in (1, 2, 1e4, 1e8, 1e9)]
    ok = abs(soft[0] / one - 1) < 1e-3 and abs(one - 1 / (4 * AL)) < 1e-9 and all(np.diff(soft) > 0)
    tracks = 54 * math.pi / 6 / (2 * math.pi) * (10 if mut("K8") else 1)       # closed as short as can be, 2 pi a
    ok = ok and one > tracks
    heat = one * 2 * math.pi
    chance = {k: math.sqrt(sc(k)["rh"] / sc(k)["l5"] / (2 * one)) for k in ELL}
    e = {k: one * GEV / sc(k)["rh"] for k in ELL}
    field = {k: WB / (4 * math.pi * sc(k)["rh"]**2) for k in ELL}
    slip = {k: 454e3 * math.sqrt(ELL["large"] / ELL[k]) * sc(k)["rh"] / GEV for k in ELL}
    return ok, "one line: %.1f hbar c/a (%.0f, %.0f GeV; %.1e, %.1e T), %.0f times the mouth's heat; n lines cost n^2 \
of that, then n^1.5, never less; known particles give back %.1f n; by chance, if it opens in l5/c: %.0f, %.0f; \
a pole that slips through by itself: exp(-%.0e), exp(-%.0e)" % (
        one, e["small"], e["large"], field["small"], field["large"], heat, tracks, chance["small"], chance["large"],
        slip["small"], slip["large"])


def K9():
    """still quantum energy of one track, along a ray (T_kk over the ray's own length), way open, f > 0:
    endless lines (1/48 pi) int f'^2/f^2 >= 0; HOLD-736's -1/8 is for a way just shut"""
    sums = []
    for eps in (.5, .2, .05, .01):
        f = lambda x: (x * x + eps**2) / (x * x + 1)
        f1 = lambda x: 2 * x * (1 - eps**2) / (x * x + 1)**2
        f2 = lambda x: 2 * (1 - eps**2) * (1 - 3 * x * x) / (x * x + 1)**3
        g = lambda x: 4 * ((1 if mut("K9") else 2) * f(x) * f2(x) - f1(x)**2) / (192 * math.pi) / f(x)**2
        cut = [eps, 5 * eps, 1, 10]
        val = 2 * sum(quad(g, p, q, limit=400)[0] for p, q in zip([0] + cut, cut + [np.inf]))
        want = 2 * sum(quad(lambda x: f1(x)**2 / f(x)**2 / (48 * math.pi), p, q, limit=400)[0]
                       for p, q in zip([0] + cut, cut + [np.inf]))
        sums.append((eps, val, abs(val - want)))
    last = {k: lasting(k, WRITE[k][-1])[1] * 54 * math.pi / 6 / (2 * math.pi) / E0 for k in ELL}
    ok = all(v > 0 and d < 1e-6 * (1 + v) for _, v, d in sums)
    return ok, "endless: %s hbar c/r_h (above nought); even closed once \
round, on all lines that last: %.0e, %.0e E" % (", ".join("%.2f at gate %g" % (v, e) for e, v, _ in sums),
                                               last["small"], last["large"])


def K10():
    """electric lines through the round three-sphere, in the bulk squeezed to light's full strength: pull as r^-3"""
    out = {}
    for k in ELL:
        s = sc(k)
        D, A, e52 = 2.2 * .99 * E0 / s["rh"]**2, 2 * math.pi**2 * (.99 * s["rh"])**3, 2 * EE**2 / s["M"]
        n = math.sqrt(2 * A * D / e52)
        each = 2 * D / n
        tev = math.sqrt((7 if mut("K10") else 70) * each / math.pi) * GEV / 1e3
        out[k] = (n, n * EC, each * HBARC, tev, s["M"] * GEV / 1e3)
    a, b = out["small"], out["large"]
    ok = 2.5e17 < a[0] < 3.5e17 and 1.1e17 < b[0] < 1.6e17 and a[3] > 20 * a[4] and b[3] > 100 * b[4]
    return ok, "; ".join("%s: %.2g steps, %.3f C, %.2g N each; snaps unless charged matter there weighs over %.0f TeV \
(heavy field %.0f)" % (k, *v) for k, v in out.items())


# ------------------------------------------------------------------ the other items
def well(P, r):
    s = sc("large")
    e = P**2 * GG**2 / (32 * math.pi**2 * r**4 * s["sig"])
    own = 2 / 15 * 15 * math.sqrt(LP2) * 1.18 * s["ell"] / r**2 / .79
    return 2.4 * math.pi * max(0, e - own)**2 * s["sig"] * r**3 * 2 * math.pi * r          # over the heat


def K11():
    """kicks: a quantum w off our plane adds w^2/(8M) on the mean.  A write puts 1 to 2.4 E through, then the life"""
    zeta = lambda n: sum(1 / k**n for k in range(1, 3000))
    hard = 5 * zeta(6) / zeta(5)                                       # <w^2>/<w> of heat in the bulk, in T
    rh, swing, low = sc("large")["rh"], [x * hard / 8 for x in (1, 2.4)], 1e9
    r, es = np.geomspace(rh, 2.2e-18, 3000), swing[1] / (2 * math.pi * rh)
    for p, q in zip(r[:-1], r[1:]):
        es = es * (p / q)**2.5 + 2 * math.log(p / q) * hard / 8 / (2 * math.pi * q) * (60 if mut("K11") else 1)
        low = min(low, well(15800, q) / (es * 2 * math.pi * q))
    deep = well(15800, rh)
    need = brentq(lambda P: well(P, rh) - swing[1] * math.log(1e9), 12000, 60000)
    return 55 < deep < 75 and low > 40 and swing[1] < 1.6, "all kicks of a write: %.1f to %.1f times the heat; the well \
of 15,800 charges: %.0f; least over the life %.0f to 1, at the start; one chance in 1e9 would take %.0f charges" % (
        *swing, deep, low, need)


def K12():
    """a closing hole keeps P charges until its field tears pairs within the life it has left (0.315 clocks a bit)"""
    s, S, out = sc("large"), barrier(), {}
    for P in (15800., 1000., 100., 10.):
        def gap(b):
            r = s["r0"] * math.sqrt(P / b)
            return S(b) - tries(b, s, r, .315 * 2.5e28 * (r / s["rh"])**3 / (1e12 if mut("K12") else 1), P)
        b = brentq(gap, .41, 9.9)
        r = s["r0"] * math.sqrt(P / b)
        out[P] = (r, b, (r / s["rh"])**3, .315 * 2.5e28 * (r / s["rh"])**3 * r / CC)
    first = out[15800.]
    return 2.0e-18 < first[0] < 2.4e-18 and out[10.][0] < 6e-20, "15,800 begin to leave at %.2g m (b %.2f), %.1e of the \
README's bits left, %.0e s before the end; 1,000 left at %.1e m, 100 at %.1e, 10 at %.1e" % (
        *first, out[1000.][0], out[100.][0], out[10.][0])


def K13():
    """all three forces in one root (one filling), or each with a push of its own.  Weight goes as (sum of g^2)^(3/4)"""
    t = math.log(1e4 / 91.19) / (2 * math.pi)
    part = [(127.93 * (1 - .2313) - 41 / 6 * t) / 4, (127.93 * .2313 + 19 / 6 * t) / 4, (1 / .118 + 7 * t) / 3]
    base = 1 / AL / 4
    one = (sum(part) / base)**.75
    three = sum((x / base)**.75 for x in part)
    # the root itself: sqrt(V) with all three fields under one cos^2 u
    x = [.3, .1, .05]
    u = np.linspace(-math.pi / 2, math.pi / 2, 20001)
    push = np.trapezoid(np.sqrt(np.cos(u)**2 * (1 + 2 * sum(x))), u) / 2
    root = math.sqrt(1 + 2 * sum(x)) if not mut("K13") else sum(math.sqrt(1 + 2 * q) for q in x) - 2
    ok = abs(push - root) < 1e-6 and 1.03 < one < 1.04 and 1.29 < three < 1.32
    return ok, "one filling for all three: %.3f times; each its own: %.2f" % (one, three)


def K14():
    """a knock: below l the well pi 0.42^2/0.27 (r/l)^2 sigma r^3; far above l the area law, a hole of the same room
    whose edge just clears our plane"""
    low = {x: math.pi * .42**2 / .27 * x**2 * (2 / math.pi**2) * x for x in (.01, .1, .3)}
    s = sc("large")
    r = .1 * s["ell"]
    direct = math.pi * .42**2 / .27 * .01 * s["sig"] * r**3 / (3 * math.pi * r * r / (8 * s["g5"]))
    high = {}
    for R in (2., 10., 100.):
        x = (2 / math.pi * R * R)**(1 / 3)                             # 2 pi^2 r^3/4G5 = pi R^2/G4, G5 = G4 l
        high[R] = 3 * math.pi / 4 / R * (x * x + x**4) / (1 if mut("K14") else x + math.sqrt(1 + x * x)) - 1
    ok = abs(direct / low[.1] - 1) < 1e-9 and .9 < high[2.] < 1.2 and 60 < high[100.] < 90
    return ok, "of its own energy: %s at %s l; \
above l at least %s at %s l" % (["%.1e" % v for v in low.values()], list(low), ["%.1f" % v for v in high.values()],
                                list(high))


def K15():
    """making: the field that tears 15,800 pairs, by room and time (largest l).  Aiming: the least spread of angle"""
    s, S, out = sc("large"), barrier(), {}
    top = math.sqrt(MU0 * s["sig"] * HBARC)
    for name, room, span in (("the hole, 3 clocks", 4 * math.pi * s["rh"]**3, 3 * s["rh"]),
                             ("a cubic metre, a year", 1., 9.5e15), ("the Earth, 5e9 years", 1.08e21, 4.7e25)):
        span *= 1e-40 if mut("K15") and room >= 1 else 1
        b = brentq(lambda b: S(b) - tries(b, s, 1, 1, 1.58e5, room, span), .41, 9.9)
        out[name] = (b * top, s["sig"] * HBARC * (math.sqrt(1 + b * b) - 1) * room)
    p = math.sqrt((454. + 214)**2 - 454**2) * 1e3 / GEV                # 1/m
    angle = 1 / (2 * p * s["rh"] / 2)
    ray = math.sqrt(2 * .938272 * 3.2e11) / 1e3
    v = list(out.values())
    text = "; ".join("%s: %.1e T, %.0e J" % (k, *q) for k, q in out.items())
    return 3 < v[0][0] / v[1][0] < 5 and 1e-6 < angle < 3e-6 and ray < 908, "%s; highest cosmic ray on a proton %.0f of \
908 TeV; target %.1e m, least spread %.1e rad" % (text, ray, 4 * s["rh"], angle)


def K16():
    """light's own held wave is sech(My); matter whose mass follows the heavy field's own wave, m = nu M tanh(My), has
    sech^nu.  The two are one shape at nu = 1 only"""
    y = np.linspace(-6, 6, 4001)
    miss = {}
    for nu in (.5, 1., 1.2):
        w = np.exp(-nu * np.log(np.cosh(y)))                           # w' = -m w
        slope = np.gradient(w, y)
        ok = np.abs(slope + nu * np.tanh(y) * w)[5:-5].max() < 1e-4
        light = np.sqrt((1 / np.cosh(y))**(4 if mut("K16") else 2))    # sqrt(D), D = cos^2 u
        miss[nu] = np.abs(w - light).max() if ok else 9
    text = ", ".join("%.3f at nu %g" % (v, k) for k, v in miss.items())
    return miss[1.] < 1e-12 and miss[.5] > .1 and miss[1.2] > .02, "miss " + text


CHECKS = [K1, K2, K3, K4, K5, K6, K7, K8, K9, K10, K11, K12, K13, K14, K15, K16]


def main():
    test, t, good = "--selftest" in sys.argv, time.time(), 0
    for c in CHECKS:
        ok, text = c()
        good += ok
        print("[%s] %s: %s" % ("ok" if ok else "FAIL", c.__name__, text))
    print("%d/%d" % (good, len(CHECKS)))
    if not test:
        return good != len(CHECKS)
    caught = 0
    for c in CHECKS:
        MUT.add(c.__name__)
        try:
            bad = not c()[0]
        except Exception as e:                                         # a crash is no catch
            bad = False
            print("mutant %s crashed: %s" % (c.__name__, e))
        MUT.clear()
        caught += bad
        if not bad:
            print("mutant %s MISSED" % c.__name__)
    print("mutants caught %d/%d; %.0f s" % (caught, len(CHECKS), time.time() - t))
    return good != len(CHECKS) or caught != len(CHECKS)


if __name__ == "__main__":
    sys.exit(main())
