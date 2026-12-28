#!/usr/bin/env python3
"""Second reader of EDGE-850 (items 849, 850): own sums, own road, nothing imported from the page's script.

usage: python3 check_edge_850.py [--selftest | --mutants]
From the start: the bulk's reach l (0.667 nm; 10.607 um), N = 2.5e28 bits, Newton's G, known rest masses and charges.
exact:    k4's counts, k7's 18, k8's root 72, root 2 and 1 + root 2, k9, k11's rule, k13, k14's 9/2 and 9
computed: k1, k3, k6, k11's 1.63, k12
estimate: k2 (cold), k5 (reach of the lines), k10 (what is left), k15 (e-folds, knocks), k16
READ:     lines on one plane 0.96 to 1.9e9; 3.8 to 7.6e7; ten; six kinds (check_flip_841); 15,800 lines last 1.2 to 15 s
          (OUR-MOUTH-743); 7.9e27/2 clocks without lines (check_core_792, K9); least lines 0.51 c^2, tear at 0.45 E
          (ONEHOLE-834; CHECK-ONEHOLE-834); glow 5.1e-29; 3.6e-29 E a clock, 0.73; 1.0 in 100 of it in the bulk
          (GLOW-743); poles at least 2 m off (ORIGIN-679, 5); the lean's echo 0.647; 0.933, 3; 5 lobes (check_skin_797)
assumed:  a round hole of five dimensions; thin planes; light's plain law on the lines; closed here: shares, coupled
          sides, light that keeps a face quiet.  Pairs: smallest; largest l.  Units: light's speed = hbar = 1, c = 1."""
import math
import sys
import time
from fractions import Fraction as Q
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

PI, HC, GN = math.pi, 1.973269804e-16, 6.70883e-39          # GeV m; GeV^-2
ELL, SEC = (0.667e-9, 1.0607e-5), 299792458.0
S = 2.5e28 * math.log(2)
N1 = ((9.6e8, 1.9e9), (3.8e7, 7.6e7))                       # lines on one plane
KIND, OFF = (10, 6), (8, 5)
MASS = dict(e=5.11e-4, mu=.1057, tau=1.777, u=.0022, d=.0047, s=.093, c=1.27, b=4.18, t=172.6)
COPIES = dict(e=1, mu=1, tau=1, u=2, d=1, s=1, c=2, b=1, t=2)    # lanes a line: charge x colours
BEAR = 9.7


def near(a, b, tol):
    return abs(a / b - 1) < tol


def hole(l):
    """radius (GeV^-1), heat, energy (GeV), clock (s), half a plane's push (GeV^4), from l and N alone"""
    G5 = GN * l / HC
    c = (2 * G5 * S / PI**2)**(1 / 3)
    return c, 1 / (2 * PI * c), 3 * PI * c * c / (8 * G5), c * HC / SEC, 3 / (8 * PI * G5 * l / HC)


H = [hole(l) for l in ELL]


def k1(mut=False):
    """the hole and its lines from l and N alone"""
    e = math.sqrt(4 * PI / 137.036) if not mut else 41.5
    q = [2 * e * h[0]**2 * math.sqrt(h[4]) for h in H]      # lines at P = 1
    P = [[n / v for n in N] for N, v in zip(N1, q)]
    ok = near(H[0][1], 3.7, .02) and near(H[1][1], .147, .02) and near(H[0][3], 2.8e-26, .03) and \
        near(1.5 * S * H[0][1], H[0][2], 1e-9) and all(.6 < v < 1.45 for p in P for v in p)
    return ok, "c %.2g; %.2g m, heat %.2f; %.3f GeV, E %.0f; %.1f kg, clock %.2g; %.2g s; lines at P = 1: %.2g; %.2g, " \
        "so the page's are P %.2f to %.2f; %.2f to %.2f" % (*(h[0] * HC for h in H), *(h[1] for h in H),
        *(h[2] * 1.78266e-27 for h in H), *(h[3] for h in H), *q, *P[0], *P[1])


def k2(mut=False):
    """is it as warm as an empty one?  near its least weight or far?"""
    out = []
    for h, l in zip(H, ELL):
        r = h[0] * HC / l                                   # radius over l
        lines = 2 * (2 / PI) * r * 1.35**2                  # both planes' field outside c, in E, at the most lines
        cold = 1 / r if not mut else 1.0                    # 676's law: strong lines pull as root(push) x field
        n = 2 * KIND[0] * N1[0][1] / (48 * PI)
        out.append((lines, cold, n / (lines * h[2] * h[0])))
    ok = out[0][0] < 1e-7 and out[0][1] > 1e7 and out[1][1] > 1e10 and out[0][2] < 1e-9
    return ok, "lines hold at most %.0e; %.0e of E, so the heat is an empty hole's to that; cold asks some %.0e; %.0e " \
        "times the lines (record 1e8; 7e10).  A clock's glow weighs %.0e of the lines: it can't blow them out" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2])


def turned(m, mut=False):
    """a charge of rest mass m on a line, from the edge out: share turned back, by colour (own Riccati run)"""
    w = m + np.geomspace(2e-3, 2.2, 36)
    top = math.acosh(40.0)
    mr = m * math.tanh(top)
    k = np.sqrt(w * w - mr * mr)
    rho = 1j * (k - w) / mr if m else 0j * w

    def f(x, y):                                            # r = cosh y; mass x root f = m tanh y, or m kept whole
        ch, sh = math.cosh(x), math.sinh(x)
        return -2j * w * y * ch * ch / sh + m * ch * (1 if not mut else ch / sh) * (1 - y * y)
    y = solve_ivp(f, (top, .01), rho.astype(complex), rtol=1e-6, atol=1e-9, method="DOP853").y[:, -1]
    return w, np.abs(y)**2


def k3(mut=False):
    """is each lane full?  no rest mass: no hill.  the known kinds, at the hole's heat"""
    T, rows, least = 1 / (2 * PI), [], True
    u = np.linspace(0, 60, 60001)
    thr = lambda x: float(np.trapezoid(np.where(u > x, u / (np.exp(u) + 1), 0), u)) / (PI**2 / 12)
    none = float(np.max(turned(0.0)[1]))
    for h in H:
        full = {}
        for a, m in MASS.items():
            x = m * h[0]
            if x > 2:
                full[a] = 0.0
                continue
            w, back = turned(x, mut)
            g = w / (np.exp(w / T) + 1) * (1 - back)
            lo = x * (x + 2e-3 - x) / (math.exp(x / T) + 1) * (1 - back[0])
            full[a] = (float(np.trapezoid(g, w)) + lo) / PI / (PI * T * T / 12)
        only = sum(COPIES[a] * thr(m * h[0] / T) for a, m in MASS.items())    # if nothing but its own weight held it
        rows.append((full, sum(full[a] * COPIES[a] for a in full), only))
        light = max((m * h[0], a) for a, m in MASS.items() if m * h[0] < .2)[1]
        w, back = turned(MASS[light] * h[0], mut)
        least = least and float(np.interp(.48, w, back)) < .4 * (MASS[light] * h[0])**2
    a, b = rows
    ok = none == 0 and near(a[1], a[2], .02) and near(b[1], b[2], .02) and least and a[0]["e"] > .995
    return ok, "no rest mass: nothing turned back.  tau %.2f, charm %.2f, bottom %.2f full: %.1f of ten; muon %.2f, " \
        "strange %.2f: %.1f of six" % (a[0]["tau"], a[0]["c"], a[0]["b"], a[1], b[0]["mu"], b[0]["s"], b[1])


def k4(mut=False):
    """near the hole the field is above the electroweak one: which lanes leave there, and which get off?"""
    # (hand, hypercharge, copies): doublets 2, colours 3
    one = [(-1, Q(1, 6), 6), (-1, Q(-1, 2), 2), (1, Q(2, 3), 3), (1, Q(-1, 3), 3), (1, Q(-1), 1)]
    if mut:
        one = [(s, q, k) for s in (-1, 1) for q, k in ((Q(2, 3), 3), (Q(-1, 3), 3), (Q(-1), 1))]
    out = sum(abs(q) * k for s, q, k in one if s * q < 0)
    back = sum(abs(q) * k for s, q, k in one if s * q > 0)
    far = lambda up, down, lep: 2 * up + down + lep         # lanes out far off, for the light ones of a family
    fam = ([(1, 1, 1), (1, 1, 1), (0, 1, 1)], [(1, 1, 1), (0, 1, 1), (0, 0, 0)])
    off = [sum(min(out, far(*v)) for v in F) for F in fam]
    edge = [math.sqrt(n / 2) / h[0] / 125 for N, h in zip(N1, H) for n in N]
    root = [math.sqrt(n / 2) / h[0] / 1e3 for N, h in zip(N1, H) for n in (N[1],)]
    ok = out == back == 3 and off == [8, 5] and min(edge) > 10
    return ok, "field at the hole, as an energy: %.0f; %.1f TeV against 0.13; above that out to %.0f to %.0f; %.0f to " \
        "%.0f c.  There %s lanes a line and family run out (4 far off), and as many in; at most %s; %s get off, not " \
        "ten; six" % (*root, *edge, out, *off)


def k5(mut=False):
    """is there an outside along the lines?  how far do they lead a quantum?"""
    p = PI**2 / (12 * math.log(2)) / (2 * PI)                # mean energy of one, in 1/c
    reach = [n / (2 * p) * h[0] * HC * (1 if not mut else 1e9) for N, h in zip(N1, H) for n in N]
    ok = 1e-8 < min(reach) and max(reach) < 1e-7 < 2
    return ok, "where lines bend as widely as they are far off, a quantum follows them only out to %.0e to %.0e; %.0e " \
        "to %.0e m; the other pole is at least 2 m off (READ): from there it flies on straight, and is lost" % (*reach,)


def empties(lanes, h, stop=0.0):
    """seconds till a hole with so many lanes in all is down to `stop` of its energy: own run in GeV and s"""
    f = lambda t, y: [-lanes * PI / 12 * (h[1] / math.sqrt(max(y[0], 1e-12)))**2 / h[2] / (HC / SEC)]
    t0 = h[2] / (lanes * PI / 12 * h[1]**2) * HC / SEC
    ev = lambda t, y: y[0] - max(stop, 1e-5)
    ev.terminal = True
    return float(solve_ivp(f, (0, 2 * t0), [1.0], events=ev, rtol=1e-9, atol=1e-12).t_events[0][0])


def k6(mut=False):
    """how fast is it empty, both planes?  and does the same sum give the record's own 15,800 lines?"""
    two = 2 if not mut else 2e-6
    old = [empties(15800 * k, H[1]) for k in (12, 1)]
    t = [[empties(two * n * k, h) for n in N[::-1]] for N, k, h in zip(N1, KIND, H)]
    u = [[v * k / o for v in w] for w, k, o in zip(t, KIND, OFF)]
    tear = 1 - .45**2
    ok = 1 < old[0] < 1.3 and 12 < old[1] < 16 and near(t[0][0], 9 * S / 1.9e10 * H[0][3], 1e-3) and t[0][1] < 1e-6
    return ok, "15,800 lines: %.1f to %.0f s (record 1.2 to 15).  The one hole: %.2f to %.2f us; %.2f to %.2f ms, by " \
        "k4's lanes %.2f to %.2f; %.2f to %.2f; %.2f of that till the lines tear" % (
            *old, *(1e6 * v for v in t[0]), *(1e3 * v for v in t[1]), *(1e6 * v for v in u[0]),
            *(1e3 * v for v in u[1]), tear)


def k7(mut=False):
    """kept at full size: E every how long?  where the record's 1e8; 5e6 comes from"""
    rate = PI * (1 / (2 * PI))**2 / 12 * (2 if not mut else 4)           # both planes, for each lane of one plane
    per = 1.5 * S / (2 * PI) / rate / S                                 # clocks x lanes / S for one E
    t = [[per * S / (n * k) * h[3] for n in N[::-1]] for N, k, h in zip(N1, KIND, H)]
    old = [7.9e27 / 2 / w for w in (4e19, 9e20)]
    ratio = [7.9e27 / 2 / (9 * S / (N[1] * k)) for N, k in zip(N1, KIND)]
    write = [w / (per * S / (n * k)) for w, N, k in zip((4e19, 9e20), N1, KIND) for n in N[::-1]]
    slow = [w / (per * S / (n * k)) for w, N, k in zip((3e21, 9e22), N1, KIND) for n in N[::-1]]
    sec = [[1 / v for v in w] for w in t]
    ok = near(per, 18, 1e-9) and near(old[0], 1e8, .02) and near(old[1], 4.4e6, .02)
    return ok, "E every 18 S/lanes clocks = %.2f to %.2f us; %.2f to %.2f ms, half as fast as the page's.  In " \
        "4e19; 9e20 clocks %.1f to %.1f; %.1f to %.1f E, in 3e21; 9e22 %.0f to %.0f; %.0f to %.0f, in a second " \
        "%.0e to %.0e; %.0e to %.0e, in 9.3e28 clocks %.0e; %.0e.  Record: 7.9e27/2 clocks, a hole without " \
        "lines, %.0e; %.0e writes, %.0e; %.0e times too long" % (
            *(1e6 * v for v in t[0]), *(1e3 * v for v in t[1]), *write, *slow, sec[0][1], sec[0][0], sec[1][1],
            sec[1][0], *(9.3e28 * N[1] * k / (per * S) for N, k in zip(N1, KIND)), *old, *ratio)


def feed(share, T=1 / (2 * PI)):
    """a write on `share` of one plane's lanes whose own stream makes good the glow of both planes"""
    glow = 2 * PI * T * T / 12                              # for each lane of one plane
    Tf = brentq(lambda x: share * PI * x * x / 12 - glow, T, 1e3 * T)
    t = S / (share * PI * Tf / 6)                           # clocks x lanes
    return t / S, glow * t / (1.5 * S * T), 2 * PI * T / 6 * t / S


def k8(mut=False):
    """a write that feeds its own hole: how long, how much passes, how much glow is out"""
    a, b, c = feed(1.0) if not mut else feed(.5)
    one = [feed(1 / k) for k in KIND]
    t = [[a * S / (n * k) * h[3] for n in N[::-1]] for N, k, h in zip(N1, KIND, H)]
    ok = near(a, math.sqrt(72), 1e-9) and near(b, math.sqrt(2) / 3, 1e-9) and near(c, math.sqrt(2), 1e-9)
    return ok, "all lanes: %.2f S/lanes, %.2f shortest writes, %.2f to %.2f us; %.2f to %.2f ms; %.2f E runs in and " \
        "out; %.2f N of glow, so room %.2f N or as much shared (rule of ROOM-734).  By electrons alone %.2f; %.2f of " \
        "their shortest write, %.1f; %.1f E, %.1f; %.1f N" % (
            a, a / 4, *(1e6 * v for v in t[0]), *(1e3 * v for v in t[1]), b, c, 1 + c, *(v[0] / 4 / k for v, k in
            zip(one, KIND)), *(v[1] for v in one), *(v[2] for v in one))


def k9(mut=False):
    """does the glow take the README with it?  a full hole, nothing lost: at least a nat of it for each nat of room"""
    rng, rows = np.random.default_rng(850), []
    ent = lambda p: float(-sum(v * math.log2(v) for v in p if v > 1e-14))
    for g in (1, 2, 3, 4):                                  # README 4 bits in a hole of room 4; it sends 2g, keeps 4 - g
        R, G, B = 2**4, 2**(2 * g), 2**(4 - g)
        v = rng.normal(size=(R, G * B)) + 1j * rng.normal(size=(R, G * B))
        q = np.linalg.qr(v.conj().T)[0].conj().T / math.sqrt(R)          # whole and undamaged beforehand
        q = q.reshape(R, G, B)
        sg = ent(np.linalg.svd(q.transpose(1, 0, 2).reshape(G, -1), compute_uv=False)**2)
        sb = ent(np.linalg.svd(q.transpose(2, 0, 1).reshape(B, -1), compute_uv=False)**2)
        rows.append((g, (4 + sg - sb) / 2))
    least = 1.0 if not mut else 2.0
    ok = all(r[1] >= least * r[0] - 1e-9 for r in rows)
    return ok, "bits of room lost: README out (at least as many, exact) " + ", ".join("%d: %.2f" % r for r in rows) + \
        " of 4.  By plain field law none, and then it has no room left"


def k10(mut=False):
    """what is left when a plane comes off; and shut in for how long if both do"""
    left, bits = .45, .45**(1.5 if not mut else .5)
    out = [(1 - left**2), (1 - bits**(4 / 3))]
    days = [left**2 / (2 * g * w) * h[3] / 3600 for g, w, h in zip((5.1e-29, 3.6e-29), (.0073, .010), H)]
    ok = near(bits, .30, .01) and near(out[0], out[1], 1e-9) and 1 < days[0] < 5 and 30 < days[1] < 90
    return ok, "%.2f of E, %.2f of the bits are in it, after %.2f of the time.  With no plane and no lanes only the " \
        "bulk's own waves empty it: %.0f; %.0f hours" % (left, bits, out[0], *days)


def k11(mut=False):
    """the rule of two that cross, energies read outside; and for stuff that lies on a plane, not all round"""
    rng, worst = np.random.default_rng(1), 0.0
    for _ in range(200):                                    # A: how far the place is outside; d goes out, e comes in
        A, d = rng.random() + .1, .01 * rng.random()
        e = (rng.random() - .5) * .1
        inner = brentq(lambda x: A * (A - d - e) - (A - d) * (A - x), -5, 5)            # e after, read from inside
        got = d + e - inner
        worst = max(worst, abs(got - d * (1 - e / (A - d if not mut else A + d))) / d)
    q = math.sqrt(2)

    def strip(x):                                           # shift on the plane's own circle, over the round one
        return math.sinh(q * x) * math.sinh(q * (PI - x)) / (q * math.sinh(q * PI)) * 1.5 * PI / math.sin(x)**2
    v = [strip(math.radians(a)) for a in (90, 60, 45)]
    ok = worst < 1e-9 and near(v[0], 1.627, .001) and v[2] < 5
    return ok, "keeps 1 - e/(R^2 - m), m its weight before (exact, round).  On a plane through the middle, or edges " \
        "60; 45 degrees from the pole, %.2f, %.2f, %.2f times as hard: %.1f to %.1f clocks sooner" % (
            *v, math.log(v[0]), math.log(v[2]))


def k12(mut=False):
    """when the sky's shortage has doubled the colours; when it has given a bit's worth; when shrinking counts"""
    C0, E = 4 / math.e**2, 1.5 * S / (2 * PI)
    debt = lambda n: n / (48 * PI) / E
    rows = [[math.log(C0 / debt(n * o)) - math.log(1.627) for n in N[::-1]] for N, o in zip(N1, OFF)]
    theirs = [[math.log(C0 / debt(n * k)) for n in N[::-1]] for N, k in zip(N1, KIND)]
    bit = [math.log(math.log(2) / (2 * PI) / E * C0 / (4 * debt(N[1] * k)**2)) for N, k in zip(N1, KIND)]
    T = 4.5 * S / (N1[0][1] * KIND[0])                       # one quantum waits while the edge shrinks over T
    one = lambda span: brentq(lambda t: -4 / 3 * span * math.expm1(.75 * math.log1p(-t / span)) - 63.4, 1e-3,
                              min(100.0, span * (1 - 1e-12)))
    real = one(T if not mut else 48.0)
    ok = near(theirs[0][0], 44.3, .005) and near(theirs[1][1], 48.7, .005) and near(bit[0], 22, .02) and \
        abs(real - 63.4) < .1
    return ok, "theirs %.1f, %.1f; %.1f, %.1f; with k4 and k11 %.1f, %.1f; %.1f, %.1f.  A bit's worth %.0f; %.0f.  " \
        "One quantum waiting, in the real leaving: %.1f clocks, not 48 (that is for a leaving of 48)" % (
            *theirs[0], *theirs[1], *rows[0], *rows[1], *bit, real)


def k13(mut=False):
    """'an edge that shrinks while only plain stuff crosses is white': outer edges, and inner ones"""
    # f(x, r) = (r^2 - m)(r^2 - a)/(r^4 + b): plain stuff out: f grows at each r; plain stuff in: f falls (Einstein)
    f = lambda r: (r * r - 1) * (r * r - .25) / (r**4 + .25)
    shr = []
    for name, change in (("white", 1), ("black", -1)):      # how plain stuff changes f, by Einstein's law
        for where, lo, hi in (("outer", .8, 1.3), ("inner", .3, .7)):
            r = brentq(f, lo, hi)
            moves = -change / ((f(r + 1e-6) - f(r - 1e-6)) / 2e-6)
            if moves < 0:
                shr.append(name + " " + where)
    ok = shr == (["white outer", "black inner"] if not mut else ["white outer"])
    return ok, "edges that shrink while only plain stuff crosses: %s.  So it is exact for an *outer* edge, which " \
        "ours is" % ", ".join(shr)


def k14(mut=False):
    """the leaving: 9/2, proved another way; and if the lines are to hold to the end"""
    y = (np.arange(200000) + .5) / 200000
    F1 = 2 / 3 * (1 - y)**(-1 / 3)                          # what the floor lets it spend on the next bit
    pace = 3 / PI * 2 * PI / 1.5                            # clocks x lanes / S = pace x sum of 1/(spent on each bit)
    best = pace * float(np.mean(1 / F1))
    # convex: any other schedule g with G <= F: sum 1/g >= sum 1/F1 + sum (G - F) x (falling weight) >= sum 1/F1
    rng, low = np.random.default_rng(3), 9e9
    for _ in range(300):
        mix = np.sort(rng.random(6))
        g = 1 + 0 * y
        w = rng.random()
        g = w * F1 + (1 - w) * np.interp(y, np.linspace(0, 1, 6), mix / np.mean(mix) + .05)
        G, F = np.cumsum(g) / 2e5, 1 - (1 - y)**(2 / 3)
        if np.all(G <= F + 1e-5):
            low = min(low, pace * float(np.mean(1 / g)))
    x0 = .45**1.5                                           # from here on the lines tear in step with the face
    lanes = np.minimum(1, (y / x0)**(2 / 3 if not mut else 0))
    falls = 6 * float(np.mean(y**(1 / 3) / lanes))
    t = [[best * S / (n * o) * h[3] for n in N[::-1]] for N, o, h in zip(N1, OFF, H)]
    ok = near(best, 4.5, 1e-3) and low > 4.499 and near(falls, 4.5 * (1 + x0**(4 / 3)), 2e-3)
    return ok, "%.3f S/lanes; by k4's lanes %.2f to %.2f us; %.2f to %.2f ms.  If the lines tear in step from " \
        "0.45 E on (READ): %.2f" % (
            best, *(1e6 * v for v in t[0]), *(1e3 * v for v in t[1]), falls)


def k15(mut=False):
    """the skin made of the README's bits: e-folds of its lean, what it bears, and with lines that don't tear"""
    q = (PI**2 / (2 * S))**(1 / 3)                          # one least length over c, the same at both ends
    lean = {3: .647, 5: .933}
    fold = lambda n, l: 18 * S / n * lean[l] * q * q
    rows = [[fold(n * k, l) for n in N[::-1]] for N, k in zip(N1, KIND) for l in (3, 5)]
    seed = lambda l, x: math.sqrt(2 * PI**2 / (l * (l + 2) * (l * l + 2 * l + 3) * math.sqrt(l * (l + 2) / 3)) /
                                  (1.5 * S / (2 * PI) * x))
    top = lambda l: 1 / (abs(l * (l + 2) - 3j * math.sqrt(l * (l + 2) / 3)) * .9)
    bears = lambda l, x: math.log(top(l) * q * x**(-1 / 3) / seed(l, x))
    kicks = math.sqrt(S / (PI * PI / 6 / math.log(2)) / (1.5 * S / (2 * PI)))
    b = [bears(3, 1), bears(5, 1), bears(5, .05)]
    z = .45**.5                                             # width when the lines begin to tear; from there in step
    left = []
    for N, k in zip(N1, KIND):
        for n in N[::-1]:
            v = BEAR / fold(n * k, 5)
            left.append((1 - v)**3 if v < 1 - z else (1 / z + (v - (1 - z)) / z**2)**-3)
    if mut:
        b[0] = 1.5 * b[0]
    ok = near(b[0], BEAR, .02) and near(b[1], 9.9, .02) and b[1] - b[2] < .6 and rows[0][0] < BEAR < rows[1][1]
    return ok, "three lobes %.1f to %.1f; %.0f to %.0f, five %.1f to %.1f; %.0f to %.0f (page 8 to 16; 340 to 680); a " \
        "quarter; a fifth more by k4.  Borne %.1f, %.1f, and %.1f less when 0.05 is left; the README's own knocks " \
        "add %.1f of its first ripple.  With lines that tear in step it is spoilt with %.3f to %.2f; " \
        "%.2f to %.2f still in" % (
            *rows[0], *rows[2], *rows[1], *rows[3], b[0], b[1], b[1] - b[2], kicks, *left)


def k16(mut=False):
    """does the glow push the hole off sideways?"""
    kick = 1.803 / PI / (2 * PI)**3 * 2 / 3                 # squared push a clock for each lane of one plane, one way
    run = lambda n, t: math.sqrt(kick * n * t**3 / 3) / (1.5 * S / (2 * PI)) if not mut else math.sqrt(kick * n * t)
    a = [run(N[1] * k, t) for N, k, t in zip(N1, KIND, (4e19, 9e20))]
    b = [run(N[1] * k, 8.485 * S / (N[1] * k)) for N, k in zip(N1, KIND)]
    ok = 1e5 < a[0] < 1e6 and 1e6 < a[1] < 1e7 and b[0] < a[0]
    return ok, "free sideways it strays %.0e; %.0e c in a shortest write by one kind (17; 1,800 without its lines), " \
        "%.0e; %.0e c in the write that feeds itself = %.0e; %.0e m" % (*a, *b, *(v * h[0] * HC for v, h in zip(b, H)))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16]


def main():
    t0, bad = time.time(), 0
    mut = "--mutants" in sys.argv
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg = f(mut)
        except (ValueError, ZeroDivisionError, IndexError, OverflowError) as x:
            ok, msg = False, repr(x)
        bad += bool(ok) if mut else not ok
        if mut:
            print("%-4s %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
        else:
            print("%-4s %s %4.1fs %s: %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t, f.__doc__, msg))
    print("%s, %.1f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
