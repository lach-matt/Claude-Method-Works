#!/usr/bin/env python3
"""fluid_892.py -- item 892: the foundational laws of fluid mechanics in the 8D bulk.  Page: FLUID-892.md.
Own code; numpy and sympy only; nothing of the record's scripts is imported, nothing is written.
  exact:    f1 (a filling without inertia), f2 (the bend drops out of a light gas's law), f3 (a gas at rest), f6 (rub of
            a gas), f8 (whirls keep), f9 (how many directions a whirl has), f10 (4/21), f11 (sound, shocks), f12 (law of
            state of a still plane), f13 (weight in the depth), f14 (jets), f15 (tube and foot), f16 (river), f18 (parts)
  computed: f4 (heat and place of the warm foot), f7 (the foot as a fluid), f17 (the tide's stream)
  estimate: f5 (knocks), f19 (the oldest light), f20 (open questions 8 and 11)
  READ in the record: l, 0.107 kinds (WEIGHT-853, LIT-823), 0.490, 0.488, 90e9 years (SHARED-671), k_c of black tubes
            0.876, 1.269, 1.580 (SHAPE-8D-727), clocks and times (EDGE-850), heavy field and throat (GAP-769)
  recalled: 2.7255 K, reach of our sky 4.4e26 m, sky's lumps 1e-5, least rub hbar/(4 pi k) a bit, law of f19's shift
Signs - + + ...; w: push over weight; d: directions of space; O: ruler factor at a depth, 1 at our place.
Run: python3 fluid_892.py [--selftest | --mutants]   (nothing: both)
"""
import math
import random
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

PI, C, HB, KB, LP2 = math.pi, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 2.6121e-70
HC, YEAR = HB * C, 3.15576e7
ELL = (0.667e-9, 10.607e-6)
TG, REACH, KINDS = 2.7255, 4.4e26, 0.107
two = lambda xs, f="%.2g": "; ".join(f % x for x in xs)


# ---- f1: what has push = -weight has no inertia: nothing in it streams, for nobody
def boost(d, v):
    """a random boost in d directions of space"""
    v = np.array(v); g = 1 / math.sqrt(1 - v @ v); m = np.eye(d + 1)
    m[0, 0] = g; m[0, 1:] = m[1:, 0] = g * v
    m[1:, 1:] += (g - 1) * np.outer(v, v) / (v @ v)
    return m


def f1(bad=False):
    rng = np.random.default_rng(1); worst, seen = 0.0, []
    for w in ((-0.9 if bad else -1.0), 1 / 7):
        v = rng.normal(size=7); v *= 0.8 / np.linalg.norm(v)
        t = np.diag([1.0] + [w] * 7); m = boost(7, v); s = m @ t @ m.T
        flow = np.linalg.norm(s[0, 1:]); want = (1 + w) * 0.8 / (1 - 0.64)
        seen.append(flow); worst = max(worst, abs(flow - want))
    return seen[0] < 1e-12 and worst < 1e-12 and seen[1] > 1, (
        "flow of energy seen at 0.8 c: constant %.0e, gas (w = 1/7) %.2f of its weight; inertia = weight + push"
        % (seen[0], seen[1]))


# ---- f2: a gas of massless things in the bent bulk obeys the flat law, letter for letter
def f2(bad=False):
    random.seed(2); n = 8; eta = [-1] + [1] * 7; rnd = lambda: Fr(random.randint(-9, 9), random.randint(1, 5))
    s0 = [0, 0, 0, 0, Fr(1, 7), Fr(1), Fr(1), Fr(-1)]                 # slopes of O: depth and three walls
    ok = True
    for _ in range(3):
        x = [rnd() for _ in range(n)]; om = 40 + sum(a * b for a, b in zip(s0, x))
        val = [[rnd() for _ in range(n)] for _ in range(n)]
        der = [[[rnd() for _ in range(n)] for _ in range(n)] for _ in range(n)]            # d_C T^AB
        sym = lambda m: [[m[min(a, b)][max(a, b)] for b in range(n)] for a in range(n)]
        val = sym(val); der = [sym(m) for m in der]
        if not bad:                                                    # no trace: eta_AB T^AB = 0
            for m in [val] + der:
                m[7][7] = -sum(eta[a] * m[a][a] for a in range(7))
        p = n + 2                                                      # T^AB = O^10 x flat T^AB
        t = [[om ** p * val[a][b] for b in range(n)] for a in range(n)]
        dt = [[[om ** p * der[c][a][b] + p * om ** (p - 1) * s0[c] * val[a][b] for b in range(n)] for a in range(n)]
              for c in range(n)]
        dl = lambda a, b: 1 if a == b else 0
        gam = lambda a, b, c: -(dl(a, b) * s0[c] + dl(a, c) * s0[b] - dl(b, c) * eta[b] * eta[a] * s0[a]) / om
        for b in range(n):
            div = sum(dt[a][a][b] for a in range(n))
            div += sum(gam(a, a, c) * t[c][b] for a in range(n) for c in range(n))
            div += sum(gam(b, a, c) * t[a][c] for a in range(n) for c in range(n))
            ok &= div == om ** p * sum(der[a][a][b] for a in range(n))
    return ok, "div T in the bulk of 638 = O^10 x div T in flat eight, all 8 laws, any traceless T (rational numbers)"


# ---- f3: a gas at rest in the bend; what the constant lifts
def f3(bad=False):
    w = Fr(1, 7) if not bad else Fr(1, 6)
    grow = (1 + w) / w                                                 # d ln p / d ln O = (weight + push)/push
    ok = grow == 8
    col = [math.log(o) for o in (10.0, 1e3)]                           # one depth, five dimensions: weight by our clock
    num = []
    for o in (10.0, 1e3):                                              # sum of O^-5 (room and clock) x O^5 (density)
        g = np.linspace(1, o, 4001); f = g ** -5.0 * g ** float((1 + Fr(1, 4)) / Fr(1, 4))
        num.append(float(((f[1:] + f[:-1]) / 2 * np.diff(g)).sum()))
    ok &= abs(num[0] / 9 - 1) < 1e-9 and abs(num[1] / 999 - 1) < 1e-9
    lift = 1 + (-1)                                                    # a parcel's weight: weight + push
    return ok and lift == 0 and col[1] > col[0], (
        "at rest its push grows as O^%s (own ruler); by our clock every stretch of depth marks weighs alike, so the "
        "column has no end; what is shoved aside weighs (weight + push): gas 8/7, constant 0" % grow)


# ---- f4: the warm foot that 0.107 kinds allow
def foot():
    rho = KINDS * 7 / 8 * (4 / 11) ** (4 / 3) * PI ** 2 * (KB * TG) ** 4 / (15 * HC ** 3)
    z = [(3 * e * e * HC / (8 * PI * LP2 * rho)) ** 0.25 for e in ELL]
    return rho, z, [HC / (PI * KB * a) for a in z], [a / e for a, e in zip(z, ELL)]


def f4(bad=False):
    rho, z, t, om = foot()
    if bad:
        z = [a * 2 for a in z]
    s = [4 / 3 * rho / (KB * a * math.log(2)) for a in t]              # bits a cubic metre of ours: heat x bits = 4/3 u
    area = [2 / (4 * LP2 * e * math.log(2)) * (e / a) ** 3 for e, a in zip(ELL, z)]          # both sides, 1 nat/4 areas
    ok = all(abs(a / b - 1) < 1e-9 for a, b in zip(s, area)) and 0.9e-15 < rho < 1.1e-15
    return ok, ("0.107 kinds = %.2g J/m^3 of ours, all depths together; foot's heat %s K, %s m down by our marks (light "
                "takes %s s), %s l by ruler; bits %s a m^3"
                % (rho, two(t), two(z), two([a / C for a in z]), two([math.log(o) for o in om]), two(s)))


# ---- f5: is it many knocks deep?
def f5(bad=False):
    rho, z, t, om = foot(); out, near = [], []
    k = 3 * KB * TG / HC                                               # as hard as the sky's old light or softer
    for e, a, o in zip(ELL, z, om):
        l5 = (LP2 * e) ** (1 / 3); n = rho / (HC * k) / a              # quanta a metre of depth marks
        size = (8 * PI) ** 2 * l5 ** 6                                 # cross-section (8 pi G5)^2 k^3, five dimensions
        if bad:
            size = (8 * PI) ** 2 * e ** 6
        out.append(size * k ** 3 * n * e * o ** 7 / 7)                 # summed over the fall, plane to foot
        near.append(k * o * l5)
    warm = [(1 / (e * (LP2 * e) ** 2)) ** (1 / 7) * HC / 1.602e-10 for e in ELL]             # GeV: one knock in one l
    face = [HC / (PI * e) / 1.602e-19 for e in ELL]                    # eV: a warm foot's heat by its own ruler
    ok = max(out) < 1e-18 and max(near) < 1e-2 and all(a * 1e9 > 1e6 * b for a, b in zip(warm, face))
    return ok, ("knocks on the whole fall: %s; quanta there are under %s of the bulk's least length's; to knock once "
                "in l a gas needs %s GeV, a warm foot has %s eV at any warmth"
                % (two(out), two(near), two(warm), two(face)))


# ---- f6: the rub of a gas in d directions, and the shortest time between knocks if print's least holds
def f6(bad=False):
    out = {}
    for d in (3, 7):
        x = sp.symbols("x", positive=True)
        r4 = sum(3 if i == j and not bad else 1 for i in range(d) for j in range(d))         # E r^4 for a round crowd
        ang = sp.Rational(1, r4)                                       # mean of (n_x n_y)^2 = E x^2 y^2 / E r^4
        e = sp.integrate(x ** d * sp.exp(-x), (x, 0, sp.oo))           # weight; next: what a slope of speed shifts
        slope = sp.integrate(x ** (d + 1) * sp.exp(-x), (x, 0, sp.oo))
        eta = ang * slope / e                                          # in weight x time between knocks
        out[d] = (eta * d, eta * d / (d + 1))                          # in push x time; in bits x heat x time
    ok = out[3][0] == sp.Rational(4, 5) and out[7] == (sp.Rational(8, 9), sp.Rational(1, 9))
    least = {d: float(1 / (4 * PI * out[d][1])) for d in out}
    return ok, ("rub = (d+1)/(d+2) x push x time between knocks: 4/5 in three, 8/9 in seven; least rub then asks at "
                "least %.2f; %.2f hbar/kT between knocks (three; seven)" % (least[3], least[7]))


# ---- f7: the foot is a fluid, and a roomy one
def f7(bad=False):
    rho, z, t, om = foot()
    nu = [HB * C ** 2 / (4 * PI * KB * a) for a in t]                  # rub over inertia, least rub
    ok = all(abs(n / (C * a / 4) - 1) < 1e-9 for n, a in zip(nu, z))
    v = 1e-5 * (1 if not bad else 1e-14)
    whirl = v * REACH                                                  # the largest that can have turned once
    re = [4 * v * whirl / a for a in z]
    rub = [2 * PI * math.sqrt(n * REACH / C) for n in nu]              # turned round less than e-fold by now
    ok &= min(re) > 1e3 and max(rub) < 1e-3 * 3e24
    return ok, ("nu = c z/4 = %s m^2/s; Reynolds number of a whirl that has gone round once at 1e-5 c, %.1g m wide: %s; "
                "smoothed out by now: under %s m = %s light years"
                % (two(nu), whirl, two(re), two(rub), two([a / (C * YEAR) for a in rub])))


# ---- f8: whirls are carried along, in any number of directions (Kelvin, Helmholtz)
def f8(bad=False):
    random.seed(8); ok = True
    for d in (3, 7):
        r = lambda: random.randint(-5, 5)
        u = [r() for _ in range(d)]; du = [[r() for _ in range(d)] for _ in range(d)]        # du[a][b] = d_a u_b
        dd = [[[r() for _ in range(d)] for _ in range(d)] for _ in range(d)]
        dd = [[[dd[min(a, b)][max(a, b)][c] for c in range(d)] for b in range(d)] for a in range(d)]
        w = [[du[a][b] - du[b][a] for b in range(d)] for a in range(d)]
        dw = [[[dd[c][a][b] - dd[c][b][a] for b in range(d)] for a in range(d)] for c in range(d)]
        acc = lambda a, b: -sum(du[a][c] * du[c][b] + u[c] * dd[a][c][b] for c in range(d))  # d_a of -(u.d)u_b
        for a in range(d):
            for b in range(d):
                rate = acc(a, b) - acc(b, a)
                lie = sum(u[c] * dw[c][a][b] + du[a][c] * w[c][b] + (0 if bad else du[b][c] * w[a][c]) for c in range(d))
                ok &= rate == -lie
    return ok, ("rate of the whirl = carried along, exactly, 3 parts in three directions, 21 in seven (integers); a "
                "whirl's sheets have no end; in seven the knottedness takes the whirl three times over (u w w w)")


# ---- f9: how many directions things have in seven
def f9(bad=False):
    d = 7
    whirl = d - 2; pole = d + 1 - 4; lines = 1                         # turn round; J is a 3-form: extent d + 1 - 4
    flux = d - 2                                                       # magnetic field has two legs, both across
    edge = 2 + (3 if not bad else 1)                                   # throat's sphere, spread along the three walls
    cut = 3 + whirl - d                                                # met with our three directions
    ok = whirl == flux == edge == 5 and pole == whirl - 1 == 4 and cut == 1 and (3 - 2, 3 + 1 - 4) == (1, 0)
    return ok, ("a whirl %d; a pole of 676 %d (a whirl's rim); an electric line %d; a bundle of magnetic lines in a "
                "superconductor %d; the throat's edge 2 + 3 = %d; a whirl meets our three in %d: a line"
                % (whirl, pole, lines, flux, edge, cut))


# ---- f10: rough flow: how much goes down, exactly, in d directions
def f10(bad=False):
    d, eps = sp.symbols("d eps", positive=True); c, e, f = sp.symbols("c e f", real=True)
    # b_ij,l = c D_ij r_l + e (D_il r_j + D_jl r_i) + f r_i r_j r_l/r^2; no squeeze: its slope along l is nought
    got = {e: -d * c / 2, f: c} if bad else sp.solve([d * c + 2 * e, d * f], [e, f], dict=True)[0]
    each, more = 2 * (c + 2 * got[e]), 6 * got[f]                      # triple mean of differences
    c_ = sp.solve(sp.Eq(each * (d + 2) + more, -4 * eps / d), c)[0]    # its trace is -(4/d) eps r
    s3 = sp.simplify((3 * each + more).subs(c, c_) / eps)
    ok = sp.simplify(s3 + 12 / (d * (d + 2))) == 0 and s3.subs(d, 3) == -sp.Rational(4, 5)
    ok &= s3.subs(d, 7) == -sp.Rational(4, 21)
    return bool(ok), ("mean cube of the difference along the line = -12/(d(d+2)) x loss x distance: 4/5 in three, "
                      "4/21 in seven")


# ---- f11: sound and shocks
def f11(bad=False):
    out = []
    for d in (3, 7):
        w = 1 / d; v1 = 0.95                                           # energy and push kept across a front at rest
        g = lambda v: 1 / (1 - v * v)
        side = lambda v: ((1 + w) * g(v) * v ** 2 + (0 if bad else w)) / ((1 + w) * g(v) * v)  # push/energy
        f = lambda v2: side(v1) - side(v2)
        lo, hi = 1e-6, math.sqrt(w) * 0.999999
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
        c = math.sqrt(w); steep = (1 - w) * c / (1 + w)
        out.append((c, lo * v1 * d, steep))
    ok = all(abs(x[1] - 1) < 1e-6 for x in out) and abs(out[1][0] - 0.37796) < 1e-4
    return ok, ("sound %.3f c in three, %.3f c in seven; speeds before and after a shock: product c^2/d; behind the "
                "strongest c/3, c/7; a crest gains %.3f; %.3f of its excess"
                % (out[0][0], out[1][0], out[0][2], out[1][2]))


# ---- f12: the first of gravity's rules is a law of state for a still flat plane
def f12(bad=False):
    r, s, k, q = sp.symbols("rho sigma k q", positive=True); p = sp.symbols("p", real=True); ok, sl = True, []
    for n in (3, 6):                                                   # our plane with a depth; a wall in all eight
        S = -r + n * p; b = n + (1 if bad else 0)
        kij = -k / 2 * (p - S / b); kuu = -k / 2 * (r + S / b)
        K = -kuu + n * kij; rule = sp.expand(K ** 2 - (kuu ** 2 + n * kij ** 2))
        fit = rule.subs({r: s, p: -s})
        law = sp.simplify((rule - fit) * 4 / k ** 2 + r * ((n - 1) * r / n + 2 * p) + (n + 1) * s ** 2 / n)
        ok &= law == 0
        ps = sp.solve(sp.Eq(rule, fit), p)[0]; sl.append(sp.simplify(sp.diff(ps, r).subs(r, s)))
        ok &= sp.simplify(ps.subs(r, s) + s) == 0
    ro = s * sp.sqrt(1 - q); pe = -2 * ro / 3 - s / 3 * (1 + q) / sp.sqrt(1 - q)  # a plane still over a warm foot
    ok &= sp.simplify(ro * (ro + 3 * pe) + 2 * s ** 2) == 0 and sl == [sp.Rational(1, 3), sp.Rational(1, 6)]
    return bool(ok), ("still and flat: rho (rho + 3p) = -2 sigma^2 (a lone sheet in all eight: rho (5 rho + 12 p) = "
                      "-7 sigma^2); near the fit dp/drho = 1/3; 1/6: only light may be added, and then the bulk has as "
                      "much heat with the other sign")


# ---- f13: what a thing on a plane weighs in the depth, and what floats
def f13(bad=False):
    x, w, m, a = sp.symbols("x w m a", positive=True)
    e = a * (1 if bad else x) * x ** 3 * x ** (-3 * (1 + w))  # clock x room x how it thins
    ok = sp.simplify(x * sp.diff(e, x) / e - (1 - 3 * w)) == 0         # pull down the depth = energy - 3 push
    rng = np.random.default_rng(3); hollow = []
    for _ in range(4000):
        mm, aa, ww = rng.choice([-1, 1]) * rng.uniform(.01, 1), rng.uniform(.01, 1), rng.uniform(-1, 1)
        n = 1 - 3 * ww                                                 # E = m x^4 + a x^n: rest where 4 m x^4 = -n a x^n
        if n * mm >= 0 or n > 3.9:
            continue
        y = (-n * aa / (4 * mm)) ** (1 / (4 - n)); bend = 16 * mm * y ** 4 + n * n * aa * y ** n
        if bend > 0:
            hollow.append((mm, ww))
    ok &= len(hollow) > 100 and all(h[0] > 0 and h[1] > 1 / 3 for h in hollow)
    return bool(ok), ("down the depth a plane's load weighs (energy - 3 x push): dust 1, light and lines 0, a field "
                      "that circles -2; of %d hollows found all need a plane too heavy for its place and a load with "
                      "push over a third of its weight" % len(hollow))


# ---- f14: when a jet beads
def f14(bad=False):
    ok, wid = True, []
    for m in (1, 2, 5):                                                # skin S^m, in m + 2 directions
        z = np.linspace(0, 2 * PI, 4001)[:-1]; eps = 1e-3
        def gain(k):
            c = 0 if bad else -m / 4                                   # the filling is kept
            r = 1 + eps * np.cos(z) + c * eps ** 2; dr = -k * eps * np.sin(z)
            return (np.mean(r ** m * np.sqrt(1 + dr ** 2)) - 1) / eps ** 2
        lo, hi = 0.1, 5.0
        for _ in range(60):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if gain(mid) < 0 else (lo, mid)
        ok &= abs(lo - math.sqrt(m)) < 1e-3; wid.append(PI / lo)
    hole = [PI / 0.876, PI / 1.269, PI / 1.580]
    return ok, ("a jet beads when longer than %s widths in 3, 4, 7 directions (pi over the root of the skin's own); "
                "black tubes in 5, 6, 7 dimensions %s" % (two(wid, "%.2f"), two(hole, "%.2f")))


# ---- f15: why a black tube beads and the foot doesn't
def f15(bad=False):
    r, n, q = sp.symbols("r n q", positive=True)
    s, t = r ** (n + 1), 1 / r
    rho = sp.integrate(sp.powsimp(t * sp.diff(s, r)), r); push = t * s - rho                 # first law; free energy
    c2 = sp.simplify(sp.diff(push, r) / sp.diff(rho, r)); ok = sp.simplify(c2 + 1 / (n + 1)) == 0
    s, t = r ** 3, (r if not bad else 1 / r)
    rho = sp.integrate(t * sp.diff(s, r), r); push = t * s - rho
    ok &= sp.simplify(sp.diff(push, r) / sp.diff(rho, r)) == sp.Rational(1, 3)
    return bool(ok), ("speed of sound squared: a black tube -1/2 in five dimensions, -1/5 in eight, our hole drawn "
                      "along the walls -1/3 (below nought: it beads); the warm foot +1/3: it rings, and never beads")


# ---- f16: the river keeps two of the laws and breaks one
def f16(bad=False):
    ok, more = True, []
    for D in (5, 8):
        R = sp.symbols("R", positive=True); v = R ** (-sp.Rational(D - (2 if bad else 3), 2))
        head = sp.simplify(v ** 2 / 2 - R ** (-(D - 3)) / 2); more.append(float(2 ** sp.Rational(D - 1, 2)))
        ok &= head == 0 and sp.simplify(v * R ** (D - 2) / R ** sp.Rational(D - 1, 2) - 1) == 0
    ok &= more[0] == 4
    return bool(ok), ("v^2/2 less the pull's work = 0 at every distance (Bernoulli, nothing pushes); it has no whirl; "
                      "but %s times more passes a sphere twice as wide (five; eight dimensions)" % two(more, "%.3g"))


# ---- f17: the tide of 671
def f17(bad=False):
    up, down, half = 0.490, 0.488, 45e9 * YEAR
    unit = [HC / (16 * PI ** 2 * e ** 4) for e in ELL]
    rate = [up * u / half for u in unit]; left = up - down
    # books of a field that turns: motion + height falls only by 3 H x (motion's weight + push); by numbers, one swing
    th, om, h, dt, lost = 1.0, 0.0, 0.05, 1e-4, 0.0
    e0 = om * om / 2 + 1 - math.cos(th)
    for _ in range(60000):
        a1 = -3 * h * om - math.sin(th); mid = om + a1 * dt / 2; th2 = th + om * dt / 2
        a2 = -3 * h * mid - math.sin(th2); lost += 3 * h * mid * mid * dt; th += mid * dt; om += a2 * dt
    gap = abs(e0 - (0 if bad else lost) - (om * om / 2 + 1 - math.cos(th)))
    ok = abs(left) < 0.004 and gap < 1e-6
    return ok, ("in on three copies 0.490, out on three 0.488: only the sum is kept; at most %s W for each m^3 of ours, "
                "over the field's reach in Planck units; the sum's book closes to %.0e once the sky's growth is counted"
                % (two(rate), gap))


# ---- f18: a fluid's parts in eight directions
def f18(bad=False):
    n = 8; ours = {0, 1, 2, 3}; cls = lambda a, b: (a in ours) + (b in ours)
    pairs = [(a, b) for a in range(n) for b in range(a, n)]
    kind = lambda a, b: "energy" if a == b == 0 else ("flow" if a == 0 else "push")
    tab = {}
    for a, b in pairs:
        tab[(kind(a, b), cls(a, b))] = tab.get((kind(a, b), cls(a, b)), 0) + 1
    books = [sum(v for (k, _), v in tab.items() if k == q) for q in ("energy", "flow", "push")]
    ok = books == [1, 7, 28] and [sum(v for (_, c), v in tab.items() if c == q) for q in (2, 1, 0)] == [10, 16, 10]
    ok &= tab[("flow", 1)] == 4 and tab[("push", 1)] == 12
    # slopes of a flow d_A u_B at rest: u has length -1, so d_A u_0 = 0: 56 of 64
    base = []
    for a in range(n):
        for b in range(n if bad else n - 1):
            m = np.zeros((n, n)); m[a, b if bad else b + 1] = 1; base.append(m)
    rk = lambda f: np.linalg.matrix_rank(np.array([f(m).ravel() for m in base]))
    st = rk(lambda m: m + m.T); tu = rk(lambda m: m - m.T); al = rk(lambda m: m)
    space = [(a, b) for a in range(1, n) for b in range(a, n)]
    sp_, tu_ = [sum(cls(*q) == c for q in space) for c in (2, 1, 0)], [
        sum(cls(*q) == c for q in space if q[0] < q[1]) for c in (2, 1, 0)]
    ok &= (al, st, tu) == (56, 35, 28) and sp_ == [6, 12, 10] and tu_ == [3, 12, 6]
    return ok, ("books 1 + 7 + 28 = 36: ours 1 + 3 + 6, between 4 + 12, outside 10; a flow's slopes: 56 of 64 = 7 "
                "speed-up + 28 stretch (27 shape, 1 size; %s) + 21 turn (%s); so its stretch in eight has 35, not 36"
                % (sp_, tu_))


# ---- f19: does extra heat stream or flow? what the oldest light would show
def f19(bad=False):
    one = 7 / 8 * (4 / 11) ** (4 / 3); share = lambda run, all_: run * one / (1 + all_ * one)
    base = share(3.044, 3.044); run = share(3.044 + KINDS, 3.044 + KINDS) - base
    flow = share(3.044 + (KINDS if bad else 0), 3.044 + KINDS) - base
    step = lambda x: 0.19 * x * 300                                    # recalled: turn 0.19 pi x share; 300 a peak
    ok = run > 0 > flow and abs(step(run)) < 1 and abs(step(flow)) < 1
    return ok, ("0.107 kinds that stream move the peaks by %.2f of a step, as much that flows by %.2f, the other way"
                % (step(run), step(flow)))


# ---- f20: two open questions
def f20(bad=False):
    clock = (2.8e-26, 7e-25) if not bad else (2.8e-7, 7e-4); out = ((0.15e-6, 0.35e-6), (0.15e-3, 0.35e-3))
    tau = [[t / c for t in ts] for ts, c in zip(out, clock)]           # a stream's push over the edge's own: 1/clocks
    ball = lambda m, rho: (3 * m / (4 * PI * rho)) ** (1 / 3)
    ground, air, coal = ball(70, 2.7e3), ball(70, 1.2), ball(0.18 * 70, 1.2 * 430e-6 * 12 / 29)
    t = (ground / 3e3, air / 340, coal / 340)                          # sound in rock 3 km/s, in air 340 m/s
    ok = min(map(min, tau)) > 1e18 and t[0] < t[1] < t[2]
    return ok, ("q8: the stream runs %s clocks, so its push is that much too small; q11: 70 kg lie within %.2f m of "
                "ground, %.1f m of air, its carbon within %.0f m of air; gathered without a shock in %.1g, %.1g, %.1g s"
                % (" and ".join("%.1g to %.1g" % tuple(x) for x in tau), ground, air, coal, *t))


CHECKS = [(k, v) for k, v in sorted(globals().items(), key=lambda q: (len(q[0]), q[0]))
          if k[0] == "f" and k[1:].isdigit()]


def main():
    args = sys.argv[1:]; bad = 0
    if "--mutants" not in args:
        for k, f in CHECKS:
            ok, msg = f(); bad += not ok; print(("ok   " if ok else "FAIL ") + k + "  " + msg)
        print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    if "--selftest" not in args:
        caught = 0
        for k, f in CHECKS:
            try:
                ok = f(True)[0]
            except Exception:
                ok = False
            caught += not ok; print(("caught " if not ok else "MISSED ") + k)
        print("mutants: %d of %d caught" % (caught, len(CHECKS))); bad += len(CHECKS) - caught
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
