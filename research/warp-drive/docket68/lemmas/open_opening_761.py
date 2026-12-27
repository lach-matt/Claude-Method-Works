#!/usr/bin/env python3
"""open_opening_761.py -- item 761, the lot "opening" (O026, O030 to O033, O035, O042, O076, O102): the sums behind OPEN-OPENING-761.md.

COMPUTED here, in own code: what our sphere must hold before a cut-and-join if lines are to run through afterwards (P1);
the bill of the cut (P2); which lines run through and which charges stay in the throat (P3); the least width for given
colours (P4); whether a thin throat with lines stands still (P5); the least weights, for lines right through and for
charges that only rest in the throat, at the start and through a whole passage (P6, P7); the coin on the brink of a
face: steadiness, and how shut its gate may be before the README's own light piles up in it (P8); the lines' own empty-
space energy with open ends and on a ring (P9); by how much Wall's rule is broken, and where (P10); the two ways of a
short throat when there is a way round (P11); the sum of the two weights (P12); the pull of two unlike planes on the
throat, and what the README does to our plane (P13); the hole's far end along the walls (P14); what it takes to push a
charge out over there (P15); what a cut inside two balls does to the sharing of the two outsides (P16); what of an
opposite charge's weight at position n can pay for the README's light (P17).
READ in the record: E = 4.14e27 hbar c/r_h, N = 2.5e28 bits, the two l, a write of 4e25 to 9e28 clocks, 454 TeV a pole,
1.4e17 or 3.6e18 poles for a cold mouth (TENSION-750), our plane's push 3/(4 pi G l^2) (hbar = c = 1), l5, the walls'
reach 1.53 to 6 l5, the far end's energy as at most 1e4 clocks of 6.4e-29 E (GAPS-8D-727 87, FACE-END-726).
RECALLED: the stress of empty space on a line, T_uu = -(1/12 pi) C^(1/2) d2(C^(-1/2)); -pi/(12 L^2) on a ring; a hole
drawn out into a string beads if it is longer than 2 pi r/1.27 (Gregory and Laflamme, a round hole of five dimensions).
ASSUMED: Einstein's law; round; a thin holder that light passes; lines that thread the whole three-sphere (c/r^4), the
same count on both sides; ordinary matter (nothing below nought) inside each sphere before the cut, where it says so.
CLOSED here and not touched: telling shares apart, coupling two entangled sides, states that keep a face quiet.
Units: lengths in r_h, weights in E, time in clocks r_h/c; f = 1 - M/r^2 + c/r^4, Q = c/a^4, gate q = sqrt(f(a)).
Run: python3 open_opening_761.py             the numbers
     python3 open_opening_761.py --selftest  the checks and one mutant for each (a mutant that crashes counts as NOT caught)
"""
import math
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

E0, NB, LP2, HBARC_GEV = 4.14e27, 2.5e28, 2.612e-70, 1.97326980e-16
ELLS = {"small": 0.667e-9, "large": 10.607e-6}
POLES = {"small": 1.4e17, "large": 3.6e18}
WRITES = (4e25, 9e28)
ETAS = (0.0, 1 / 3, 1.0)
MUT = {}


def m(key, default):
    return MUT.get(key, default)


def r_h(k):
    return (8 * E0 * LP2 * ELLS[k] / (3 * math.pi))**(1 / 3)


def vpp(a, f1, f2, Q, eta, Q2=None):
    """second slope of the shell's well (times a^2) at rest; above nought = steady. adot^2 + V = 0, V = f1 - h^2,
    h = (s + (f1 - f2)/s)/2, s = q1 + q2 at rest; dP/dsigma = eta fixes how s goes on"""
    Q2 = Q if Q2 is None else Q2
    M1, M2 = 1 + Q - f1, 1 + Q2 - f2                           # in a^2
    d = [2 * M1 - 4 * Q, 2 * M2 - 4 * Q2]                      # a f'
    dd = [-6 * M1 + 20 * Q, -6 * M2 + 20 * Q2]                 # a^2 f''
    q1, q2 = np.sqrt(f1), np.sqrt(f2)
    s = q1 + q2
    s1 = d[0] / (2 * q1) + d[1] / (2 * q2)
    s2 = -(2 + m("eta_factor", 3) * eta) * (s1 - s)
    D, D1, D2 = f1 - f2, d[0] - d[1], dd[0] - dd[1]
    g1 = D1 / s - D * s1 / s**2
    g2 = D2 / s - 2 * D1 * s1 / s**2 - D * s2 / s**2 + 2 * D * s1**2 / s**3
    h1, h2 = (s1 + g1) / 2, (s2 + g2) / 2
    return dd[0] - 2 * h1**2 - 2 * q1 * h2


def push(f1, f2, Q, Q2=None):
    """the holder's push over its density at rest"""
    Q2 = Q if Q2 is None else Q2
    q1, q2 = math.sqrt(f1), math.sqrt(f2)
    s, s1 = q1 + q2, (1 - f1 - Q) / q1 + (1 - f2 - Q2) / q2
    return ((s1 - s) / 3 + s) / s


# ------------------------------------------------------------------------------------------------- before and at the cut
def P1():
    """the lines outside radius a weigh Q a^2 E. So our sphere holds M - Q a^2 beforehand, and that is not below nought
    exactly when the gate is at most 1. The board's claim C (a .987, Q 1.107, ours .694) needs -0.38 E in there"""
    r, a, c, M = sp.symbols("r a c M", positive=True)
    lines = sp.integrate(2 * c / r**3, (r, a, sp.oo))          # d(M - c/r^2)/dr, in E
    inside = sp.simplify(M - m("line_weight", 1) * lines)
    gate2 = 1 - M / a**2 + c / a**4
    ok = sp.simplify(inside - a**2 * (1 - gate2)) == 0
    C = float(inside.subs({M: .694, c: 1.107 * .987**4, a: .987}))
    return ok and abs(C + .3844) < 1e-3, {"claim C holds inside, E": C, "its gate at first": math.sqrt(1.3946)}


def P2():
    """the cut: the throat's seam weighs -2 a^2 (q1 + q2) E by its own clock, the seam of what is left over as much
    above nought. On the brink both go to nought with the gates"""
    a, q1, q2, G = sp.symbols("a q1 q2 G", positive=True)
    E = 3 * sp.pi / (8 * G)                                    # weight of a hole of radius 1
    sig = -3 * (q1 + q2) / (8 * sp.pi * G * a)                 # jump of the bend of the sphere, both normals outward
    throat = sp.simplify(2 * sp.pi**2 * a**3 * sig / E)
    left = sp.simplify(2 * sp.pi**2 * a**3 * m("left_sign", 3) * (q1 + q2) / (8 * sp.pi * G * a) / E)
    ok = sp.simplify(throat + 2 * a**2 * (q1 + q2)) == 0 and sp.simplify(throat + left) == 0
    return ok and throat.subs({q1: 0, q2: 0}) == 0, {"throat": str(throat), "left over": str(left)}


def P3():
    """Gauss. Outside each sphere nothing changes at the cut, and the left-over is closed, so its charges add to nought.
    Charge n1 in our sphere, n2 in theirs before: n1 + n2 of them stay in the throat, and lines run through both mouths
    only if the two signs are opposite"""
    def join(n1, n2):
        rest = n1 + m("other", 1) * n2                         # what the closed piece can't take
        through = min(abs(n1), abs(n2)) if n1 * n2 < 0 else 0
        return rest, through, n1 + n2 - rest                   # last: Gauss, read far off on both sides, less the rest
    ok = all(join(i, j)[2] == 0 for i in range(-6, 7) for j in range(-6, 7))
    ok = ok and join(5, -5)[:2] == (0, 5) and join(15800, 0)[:2] == (15800, 0) and join(7, -4)[:2] == (3, 4)
    return ok, {"at rest, through: 5, -5": join(5, -5)[:2], "15800, 0": join(15800, 0)[:2], "7, -4": join(7, -4)[:2]}


def P4():
    """a coin opened out of ordinary matter, all of E staying on our side: gates at most 1 at first, our gate squared
    falls by 1/a^2, the two gates keep one sum. Colours kept within k both ways need a >= 1/sqrt(1 - 1/k^2)"""
    out = {}
    ok = True
    for k in (3.3, 2.0, 5 / 3, math.sqrt(2)):
        best = 9
        for a in np.arange(1.001, 1.6, .001):
            top = m("top_gate2", 1.0)
            f1 = np.linspace(1 / a**2 + 1e-6, top, 200) if top > 1 / a**2 + 1e-6 else np.array([])
            q0, qe = np.sqrt(f1), np.sqrt(f1 - 1 / a**2)
            lo, hi = q0 * (1 + 1 / k), np.minimum(qe * (1 + k), q0 + 1)     # sum of gates: first and last colour
            if f1.size and np.any(lo <= hi + 1e-9):
                best = a
                break
        out[round(k, 3)] = (round(float(best), 3), round(1 / math.sqrt(1 - 1 / k**2), 3))
        ok = ok and abs(best - 1 / math.sqrt(1 - 1 / k**2)) < 2.5e-3
    return ok, out


# ------------------------------------------------------------------------------------------------------------ steadiness
def P5():
    """the well's slope against a run of the shell itself: a small nudge swings with omega^2 = V''/2, or runs off"""
    out, ok = [], True
    for f1, f2, Q, eta in ((.8, .5, 1.0, 1 / 3), (1.0, .4, .7, 0.0), (.7, .7, 0.0, 1.0)):
        want = vpp(1.0, f1, f2, Q, eta)
        M1, M2 = 1 + Q - f1, 1 + Q - f2

        def f(r, M):
            return 1 - M / r**2 + Q / r**4

        s0 = math.sqrt(f1) + math.sqrt(f2)
        s1 = (M1 - 2 * Q) / math.sqrt(f1) + (M2 - 2 * Q) / math.sqrt(f2)
        K = (s1 - s0) / 3                                      # S + P at rest; S = -s0

        def V(r):
            S = -s0 + K / (1 + eta) * (r**(-3 * (1 + eta)) - 1)
            s = -r * S
            return f(r, M1) - ((s + (f(r, M1) - f(r, M2)) / s) / 2)**2

        def acc(_, y):
            h = 1e-5
            return [y[1], -(V(y[0] + h) - V(y[0] - h)) / (4 * h)]
        d, T = 1e-4, .3
        x = solve_ivp(acc, (0, T), [1 + d, 0], rtol=1e-11, atol=1e-13).y[0, -1] - 1
        w2 = want / 2
        see = d * (math.cos(math.sqrt(w2) * T) if w2 > 0 else math.cosh(math.sqrt(-w2) * T))
        ok = ok and abs(x / see - 1) < 2e-3
        out.append((f1, f2, Q, round(eta, 2), round(float(want), 3)))
    return ok, out


def least_start(eta, through, ordinary=True, dq=.02):
    """least weight of ours before (in a^2 E) for a throat that stands still, before any light goes over"""
    Q, f1, f2 = np.meshgrid(np.arange(0, 1.62, dq), np.append(np.arange(.02, 1, .02), 1.0) if ordinary
                            else np.arange(.02, 2.7, .02), np.arange(.02, 1.0001, .035), indexing="ij")
    M1 = 1 + Q - f1
    good = (vpp(1.0, f1, f2, Q, eta, Q if through else 0 * Q) > 0) & (M1 > -1e-9)
    if not good.any():
        return None
    w = np.where(good, M1, 9)
    i = np.unravel_index(np.argmin(w), w.shape)
    return float(w[i]), float(Q[i])


def P6():
    """least weight of ours before: charges at rest in the throat (their lines all ours), against lines right through"""
    rest = [least_start(e, False)[0] for e in ETAS]
    thr = [least_start(e, True)[0] for e in ETAS]
    free = [least_start(e, True, m("ordinary_free", False))[0] for e in ETAS]
    ok = abs(rest[0] - 1) < .03 and 1.2 < rest[1] < 1.4 and 1.2 < rest[2] < 1.45
    ok = ok and .3 < thr[0] < .4 and .4 < thr[1] < .52 and .5 < thr[2] < .64 and max(free) < .03
    return ok, {"at rest": rest, "right through, ordinary before": thr, "right through, below nought allowed": free}


def passage(eta, through=True, ordinary=True, k=2.0, n=7):
    """all E goes over at one width; gates keep one sum; steady and colours within k at every step"""
    a, Q, f1, f2 = [x.ravel() for x in np.meshgrid(np.arange(.9, 2.01, .02), np.arange(0, 1.7, .05),
                    np.append(np.arange(.25, 1, .03), 1.0) if ordinary else np.arange(.25, 2.4, .05),
                    np.arange(.04, 1.0001, .03), indexing="ij")]
    keep = (f1 > 1 / a**2 + 2e-3) & (1 + Q - f1 >= 0)
    a, Q, f1, f2 = a[keep], Q[keep], f1[keep], f2[keep]
    for t in (1, 0, *np.linspace(0, 1, n)[1:-1]):              # the two ends first: they throw most of them out
        s = np.sqrt(f1) + np.sqrt(f2)
        q1 = np.sqrt(f1 - t / a**2)
        q2 = s - q1
        ok = (q2 > .02) & (q2 / q1 <= k) & (q1 / q2 <= k)
        a, Q, f1, f2, q1, q2 = [x[ok] for x in (a, Q, f1, f2, q1, q2)]
        ok = vpp(a, q1**2, q2**2, Q, eta, Q if through else 0 * Q) > 0
        a, Q, f1, f2 = [x[ok] for x in (a, Q, f1, f2)]
    if not a.size:
        return None
    s = np.sqrt(f1) + np.sqrt(f2)
    M1, M2, H = (1 + Q - f1) * a * a, (1 + (Q if through else 0) - f2) * a * a, 2 * a * a * s
    cols = {"a": a, "Q": Q, "ours": M1, "theirs": M2, "holder": -H}
    return {name: {c: round(float(v[i]), 2) for c, v in cols.items()}
            for name, i in (("narrowest", np.argmin(a)), ("ours lightest", np.argmin(M1)), ("cheapest", np.argmin(H)))}


def P7():
    """a whole README over, all of its weight staying with us, colours within 2: with lines through, opened from
    ordinary matter; the same with charges only at rest; and with no such bar on the start"""
    out = {}
    for e in ETAS:
        out[round(e, 2)] = {"through": passage(e), "at rest": passage(e, False),
                            "through, no bar": passage(e, True, m("bar", False))}
    a0 = [out[round(e, 2)]["through"]["narrowest"]["a"] for e in ETAS]
    ok = 1.15 < min(a0) < 1.25 and max(a0) < 1.4 and out[1.0]["at rest"] is None
    ok = ok and out[.33]["at rest"]["narrowest"]["a"] > 1.6 and out[0.0]["through, no bar"]["narrowest"]["a"] < 1
    return ok, out


def pile(p0):
    """steady streams both ways near a gate q: x = q xi, f = q^2 F. F' = 8 xi - p, phi' = p/F, p = p0 e^(-2 phi)/F"""
    def rhs(x, y):
        p = p0 * math.exp(-2 * y[1]) / y[0]
        return [8 * x - p, p / y[0]]
    s = solve_ivp(rhs, (0, 2e3), [1.0, 0.0], rtol=1e-8, atol=1e-11, method="LSODA")
    return p0 * math.exp(-2 * s.y[1, -1]) / 2                  # power each way, far off, over q^3


def P8():
    """the coin on the brink: Q = 1, both sides 2 E, as much plain light back as goes over. (i) V'' -> 8 for any holder;
    (ii) light dwells there 1/q clocks, so power P each way needs q^3 > P/0.279; (iii) a wave of one r_h has to stay
    longer than l5 at the gate; (iv) one quantum. The holder is 4 q E, the slack in weight q^2 E"""
    v = [float(vpp(1.0, 1e-8, 1e-8, m("Qb", 1.0), e)) for e in (0, 1 / 3, 1, 5)]
    ok = all(abs(x - 8) < 1e-2 for x in v) and abs(push(1e-8, 1e-8, 1.0) - 1 / 3) < 1e-6
    top = max(pile(p) for p in (1.2, 1.5, 1.7, 1.8, 1.9, 2.1, 2.5))
    ok = ok and .27 < top < .285
    l5 = {k: (LP2 * ELLS[k])**(1 / 3) / r_h(k) for k in ELLS}
    out = {"V''": v, "most power each way / q^3": top}
    for T in WRITES:
        q = max((1 / T / top)**(1 / 3), l5["small"])
        out["write %.0e" % T] = {"by dwell": (1 / T / top)**(1 / 3), "by l5": l5["small"], "gate": q,
                                 "holder / E": -4 * q, "slack / E": q * q, "slack in quanta": q * q * E0}
    out["one quantum's gate"] = math.sqrt(1 / E0)
    return ok and out["write 4e+25"]["gate"] > 1e4 * out["one quantum's gate"], out


def P9():
    """what empty space puts on a line that runs through: with open ends the sum along light's way is never below
    nought, whatever the shape (exact: integral of e^(-2w) w'^2/(48 pi)). On a closed ring of length L there is a term
    -pi/(12 L^2) besides, and the sum can be below nought"""
    def terms(q, x):                                           # w = ln of the clock's rate: q at the throat, 1 far off
        u, v = q * q + 4 * x * x, 1 + 4 * x * x
        return v / u, 4 * x / u - 4 * x / v, 4 / u - 32 * x * x / u**2 - 4 / v + 32 * x * x / v**2

    def total(q, L=None):
        def g(x):
            e, w1, w2 = terms(q, x)                            # e = exp(-2w)
            return e * (-m("sgn", 1) * (w1 * w1 - w2) / (48 * math.pi) - (math.pi / (12 * L * L) if L else 0))
        b = L / 2 if L else 1000
        return 2 * sum(quad(g, i, k, limit=300)[0] for i, k in ((0, min(b, 1)), (min(b, 1), b)))

    def exact(q):
        def g(x):
            e, w1, _ = terms(q, x)
            return e * w1 * w1 / (48 * math.pi)
        return 2 * sum(quad(g, i, k, limit=300)[0] for i, k in ((0, 1), (1, 1000)))
    o = [total(q) for q in (.7, .3, .1)]
    ok = all(x > 0 for x in o) and all(abs(x / exact(q) - 1) < 2e-2 for x, q in zip(o, (.7, .3, .1)))
    ring = total(.7, 6.0)
    return ok and ring < 0, {"open ends": o, "ring of 6 mouths, gate .7": ring}


# ---------------------------------------------------------------------------------------------------------- Wall's rule
def P10():
    """the edge of all that can still reach a runner at n is, on our side, a sphere of light closing on the mouth. Its
    room falls: N (r^3 - a^3) near the mouth (r under l), pi r^2/(LP2 ln2) far out. It does so in empty space, and at
    distance r already r/c before the last light is in. At the coin, light is bent outward by 4 a^2 E: 0.66 N quanta"""
    near = {r: NB * (r**m("power", 3) - 1.25**3) for r in (1.5, 2, 10)}
    far = math.pi * 1.0**2 / (LP2 * math.log(2))
    k = "large"
    both = NB * (ELLS[k] / 3 / r_h(k))**m("power", 3), math.pi * (ELLS[k] / 3)**2 / (LP2 * math.log(2))
    ok = .1 < both[0] / both[1] < 10 and far / NB > 1e41 and abs(4 * E0 / NB - .66) < .01   # the two laws meet near l
    return ok, {"bits missing from r": near, "from one metre": far, "over N": far / NB, "bent outward, quanta over N":
                4 * E0 / NB, "seconds before, at 1 m": 1 / 2.998e8}


def P11():
    """if there is a way round of length d: a throat that takes t to cross, exit clock shifted by D against the entry:
    over takes t + D, back t - D. Neither way is quicker than the way round only if both are >= d, so only if t >= d"""
    rng = np.random.default_rng(5)
    t, d, D = rng.uniform(0, 3, 200000), rng.uniform(0, 3, 200000), rng.uniform(-5, 5, 200000)
    fair = (t + D >= d) & (t - m("back", 1) * D >= d)
    one = t + D >= d                                           # one way only: a late enough exit does it
    return bool(np.all(t[fair] >= d[fair]) and fair.any() and np.any(one & (t < d))), {
        "short throat, both ways fair": int(np.sum(fair & (t < d))),
        "short throat, one way fair": int(np.sum(one & (t < d)))}


def P12():
    """the sum of the two weights at a cut is what the two places weighed. With lines and no face it lies between 2 Q a^2
    and 2 (1+Q) a^2. A thin holder then keeps the sum of the gates, not of the weights"""
    rng = np.random.default_rng(2)
    a, Q = rng.uniform(1, 2, 20000), rng.uniform(0, 1.6, 20000)
    f1, f2 = rng.uniform(1e-6, 1, 20000), rng.uniform(1e-6, 1, 20000)
    total = (2 * (1 + Q) - f1 - f2) * a * a
    ok = bool(np.all(total >= 2 * Q * a * a - 1e-9) and np.all(total <= 2 * (1 + Q) * a * a + 1e-9))
    y = solve_ivp(lambda t, y: [1, -math.sqrt((2 - y[1] / 2) / (2 - y[0] / 2)) * m("pay", 1)], (0, 1), [2.0, 3.0],
                  rtol=1e-10, atol=1e-12).y                    # a^2 = 2, Q = 1
    g = [math.sqrt(2 - y[0, i] / 2) + math.sqrt(2 - y[1, i] / 2) for i in (0, -1)]
    return ok and abs(g[0] - g[1]) < 1e-8, {"weights before": y[:, 0].tolist(), "after": y[:, -1].tolist(),
                                            "gates' sum": g}


# ----------------------------------------------------------------------------------------- planes, walls, charges, bits
def P13():
    """two planes end on the throat along one sphere of area 4 pi a^2. Their pulls differ by at most one plane's push:
    a share of the whole pull 2 E/r_h. The README's light, against our plane's own push where it goes through"""
    out, ok = {}, True
    for k in ELLS:
        rh = r_h(k)
        sig = 3 / (4 * math.pi * LP2 * ELLS[k]**2)
        share = sig * m("ring", 4) * math.pi * rh**2 / (2 * E0 / rh**2)
        light = [(E0 / rh / (T * rh)) / (4 * math.pi * rh**2) / sig for T in WRITES]
        thick = {"small": 3.2e4, "large": 1.6e5}[k] * (LP2 * ELLS[k])**(1 / 3) / rh
        out[k] = {"plane's pull / whole pull": share, "README's light / plane's push": light, "tilt allowed, rad": thick}
    pull = [out[k]["plane's pull / whole pull"] for k in ELLS]
    ok = abs(pull[0] / 2e-8 - 1) < .3 and pull[1] < 4e-11
    return ok and out["large"]["README's light / plane's push"][0] < 1e-13, out


def P14():
    """the far end along the walls: the hole is r_h e^(-z/a) wide at depth z. By plain gravity a string beads if it is
    longer than 4.9 of its own radius; the walls let it be even over about a. So plain gravity ends it at a width of
    about a/4.9, which is at or under l5 for every a of the record. Its energy is far below the coin's slack"""
    bead = 2 * math.pi / m("GL", 1.27)
    rows = {a: {"depth where l5 wide, in a": math.log(1 / (LP2 * ELLS["small"])**(1 / 3) * r_h("small")),
                "beads at width, l5": a / bead} for a in (1.53, 6.0)}
    ok = rows[1.53]["beads at width, l5"] < 1 and .8 < rows[6.0]["beads at width, l5"] < 1.5
    edge = 1e4 * 6.4e-29
    return ok and 20 < rows[1.53]["depth where l5 wide, in a"] < 22 and edge < 1e-5 * 4.3e-19, {
        "rows": rows, "its energy / E, at most": edge, "slack on the brink": (2e-17, 4.3e-19), "slack, wide gate": .1}


def P15():
    """if charges come out over there: each new line on their side weighs its share of Q a^2 E. Against 454 TeV"""
    out = {}
    for k in ELLS:
        gev = E0 * HBARC_GEV / r_h(k)                          # E in GeV
        pole = 454e3 * math.sqrt(ELLS["large"] / ELLS[k])
        out[k] = {"push for each charge, over its rest energy": m("Q15", 1.0) * gev / POLES[k] / pole,
                  "rest energy of all, over E": POLES[k] * pole / gev}
    return out["small"]["push for each charge, over its rest energy"] > 1e3 and .9e3 < out["large"][
        "push for each charge, over its rest energy"] < 5e3, out


def entropy(psi, dims, keep):
    t = np.moveaxis(psi.reshape(dims), keep, range(len(keep))).reshape(int(np.prod([dims[i] for i in keep])), -1)
    p = np.linalg.svd(t, compute_uv=False)**2
    p = p[p > 1e-14]
    return float(-(p * np.log2(p)).sum())


def P16():
    """two outsides O1, O2, two balls B1, B2, each outside sharing 2 bits with its own ball. Whatever is done within the
    two balls, O1 and O2 share nothing afterwards; if they shared 2 bits before, they still do"""
    rng = np.random.default_rng(1)
    d = 4
    pair = np.eye(d).ravel() / 2
    dims = (d, d, d, d)                                        # O1 B1 O2 B2
    apart = np.kron(pair, pair)
    joined = np.moveaxis(apart.reshape(dims), (0, 1, 2, 3), (0, 2, 1, 3)).ravel()    # O1 with O2, B1 with B2

    def shared(psi):
        return entropy(psi, dims, [0]) + entropy(psi, dims, [2]) - entropy(psi, dims, [0, 2])

    def act(psi, axes):
        u = np.linalg.qr(rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16)))[0].reshape(d, d, d, d)
        return np.moveaxis(np.tensordot(u, psi.reshape(dims), ((2, 3), axes)), (0, 1), axes).ravel()
    where = m("where", (1, 3))
    a = [shared(apart), shared(act(apart, where)), shared(joined), shared(act(joined, where))]
    return abs(a[0]) < 1e-9 and abs(a[1]) < 1e-9 and abs(a[2] - 4) < 1e-9 and abs(a[3] - 4) < 1e-9, {
        "mutual bits of the outsides, before and after": a}


def P17():
    """theirs weighs M2, of which the lines outside the sphere are Q a^2. Light coming out lowers M2 and leaves the count
    of lines alone, so only the part inside, (1 - f2) a^2, pays. That part can be the charges' own field if they are
    squeezed to a shell of radius b: M2 = Q a^4/b^2, and no face stands before the cut"""
    out, ok = {}, True
    for name, a, Q, M2 in (("dust", 1.16, .4, 1.55), ("light gas", 1.16, .5, 1.68), ("stiff", 1.26, .75, 2.43)):
        inside = M2 - m("spend", 1) * Q * a * a
        b = a * math.sqrt(Q * a * a / M2)
        r = np.linspace(b, 5, 4000)
        f = 1 - (M2 - Q * a**4 / r**2) / r**2
        f2 = 1 - M2 / a**2 + Q
        q2 = math.sqrt(f2)
        ok = ok and f.min() > 0 and abs(inside - (1 - f2) * a * a) < 1e-9
        out[name] = {"theirs": M2, "lines outside": round(Q * a * a, 2), "inside, can pay": round(inside, 2),
                     "charges squeezed to b/a": round(b / a, 2), "gate": round(q2, 2),
                     "least f before": round(float(f.min()), 2)}
    return ok, out


CHECKS = [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P14, P15, P16, P17]
MUTANTS = [("P1", {"line_weight": 0}), ("P2", {"left_sign": -3}), ("P3", {"other": -1}), ("P4", {"top_gate2": 1.4}),
           ("P5", {"eta_factor": -3}), ("P6", {"ordinary_free": True}), ("P7", {"bar": True}), ("P8", {"Qb": .5}),
           ("P9", {"sgn": -1}), ("P10", {"power": 2}), ("P11", {"back": -1}), ("P12", {"pay": 0}), ("P13", {"ring": 40}),
           ("P14", {"GL": .3}), ("P15", {"Q15": 1e-4}), ("P16", {"where": (0, 3)}), ("P17", {"spend": 0})]


def main():
    t0 = time.time()
    if "--selftest" not in sys.argv:
        for c in CHECKS:
            ok, out = c()
            print(c.__name__, "ok" if ok else "FAILS", out)
        return 0
    bad = 0
    for c in CHECKS:
        ok = bool(c()[0])
        bad += not ok
        print("%-4s %s" % (c.__name__, "ok" if ok else "FAILS"))
    names = {c.__name__: c for c in CHECKS}
    for name, change in MUTANTS:
        MUT.update(change)
        try:
            caught = not names[name]()[0]
        except Exception as e:                                 # a crash is not a catch
            caught = False
            print("     crash:", e)
        MUT.clear()
        bad += not caught
        print("mutant of %-4s %s" % (name, "caught" if caught else "NOT caught"))
    print("%d checks, %d mutants, %s, %.0f s" % (len(CHECKS), len(MUTANTS), "all good" if not bad else "%d bad" % bad,
                                                 time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
