#!/usr/bin/env python3
"""check_claim_824b.py: second reader of CLAIM-824.md, form 3: charge, the electron, the test.  Own code, own road;
nothing of claim_824.py is imported.

  Q1  the shape's identity: force = lines x current, in whole numbers (4, 5, 8 dimensions), and what is put in: the
      lines come from a potential
  Q2  where it leaves light's law loose: lines at right angles all over; a field with currents that feel no force
  Q3  a bare end holds no current anywhere: its force is read off a surface round it
  Q4  like push, unlike pull, by the flow through the middle plane; the sign is that of the lines' weight
  Q5  the strut: the exact law for two ends (recalled, tried on 768's) against the page's, which is its far limit
  Q6  the turning h/2: an area in the plane of the two flows, so the same for any law of light and any distance
  Q7  the electron as an end: every figure afresh
  Q8  a point charge's lines on a plane with a thickness: no floor of 676's helps; what the unrest leaves
  Q9  769's neck with one step: narrower than our plane is thick; as wide as that it takes some 40 steps to stand
  Q10 do our model's bare ends push apart?  push over pull
  Q11 the test of section 4: a least weight can't bound l from above
  Q12 the five roads' figures afresh
  Q13 the no-go D3: any number of hidden directions; and what beats it: lines through the hidden room, half spin
  Q14 "turns its sign in a mirror" is no bar: light's own law has the same turn
  Q15 ends that lead to n: the sum is kept, not one for one
  Q16 a magnetic end instead of an electric one: gravity can't tell them; the weight
Labels: exact: Q1 to Q6 (Q5's law recalled), Q13 to Q16's first halves.  Computed: Q7, Q8, Q11, Q12.  Estimate: Q9, Q10.
READ in the record: l 0.667 nm, 10.607 um; push 3c^4/(4 pi G l^2); 676's law; the neck's bill 10.98 (1 + 3 b^2) half
pushes x a^3, steady from b = 1 (CHECK-769); the heavy field at strength one = M/2^(1/4), at most 5,800; 46 TeV (659).
Usage: --selftest | --mutants
"""
import math
import random
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import quad

sys.dont_write_bytecode = True
c, G, hb, e = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
me, mu0 = 9.1093837e-31, 1.25663706e-6
eps0 = 1 / (mu0 * c * c)
al = e * e / (4 * math.pi * eps0 * hb * c)
lP2 = hb * G / c ** 3
E0 = me * c * c
TeV = 1e12 * e
ELLS = (0.667e-9, 10.607e-6)
BI = math.gamma(0.25) ** 2 / (6 * math.sqrt(math.pi))           # the thin plane's floor, 677


def near(a, b, t=1e-6):
    return abs(a - b) <= t * max(abs(b), 1e-300)


def push(l):
    return 3 * c ** 4 / (4 * math.pi * G * l * l)


def heavy(l):                                                   # the heavy field's own mass at strength one, joules
    return (push(l) * (hb * c) ** 3) ** 0.25 / 2 ** 0.25


# ---- 1: what the identity gives -----------------------------------------------------------------------------------
def tensors(D, rng, closed):
    """F and its slopes at a point, whole numbers.  closed: from a potential, so no loose ends of the other kind"""
    if closed:
        A2 = [[[rng.randint(-4, 4) for _ in range(D)] for _ in range(D)] for _ in range(D)]     # A_a = 1/2 A2 x x
        for a in range(D):
            for b in range(D):
                for d in range(b):
                    A2[a][b][d] = A2[a][d][b]
        F1 = [[[A2[b][a][k] - A2[a][b][k] for b in range(D)] for a in range(D)] for k in range(D)]
    else:
        F1 = []
        for _ in range(D):
            m = [[rng.randint(-4, 4) for _ in range(D)] for _ in range(D)]
            F1.append([[m[a][b] - m[b][a] for b in range(D)] for a in range(D)])
    m = [[rng.randint(-5, 5) for _ in range(D)] for _ in range(D)]
    F0 = [[m[a][b] - m[b][a] for b in range(D)] for a in range(D)]
    return F0, F1


def leak(D, F, dF, trace=True):
    """the slope of the lines' stress, the lines x current, and the rest that the loose ends of the other kind give"""
    g = [-1] + [1] * (D - 1)
    out = []
    for b in range(D):
        div = Fr(0)
        for a in range(D):
            for k in range(D):
                div += g[a] * g[k] * (dF[a][a][k] * F[b][k] + F[a][k] * dF[a][b][k])
        if trace:
            div -= Fr(1, 2) * sum(g[a] * g[k] * F[a][k] * dF[b][a][k] for a in range(D) for k in range(D))
        J = [sum(g[a] * dF[a][a][k] for a in range(D)) for k in range(D)]
        force = sum(g[k] * J[k] * F[b][k] for k in range(D))
        rest = Fr(1, 2) * sum(g[a] * g[k] * F[a][k] * (dF[a][b][k] + dF[b][k][a] + dF[k][a][b])
                              for a in range(D) for k in range(D))
        out.append((div, force, rest))
    return out


def q1(m=0):
    rng, ok, open_ = random.Random(1), True, 0
    for D in (4, 5, 8):
        F, dF = tensors(D, rng, True)
        r = leak(D, F, dF, trace=(m == 0))
        ok = ok and all(x == y and z == 0 for x, y, z in r)
        F, dF = tensors(D, rng, False)
        r = leak(D, F, dF, trace=(m == 0))
        ok = ok and all(x == y + z for x, y, z in r) and any(x != y for x, y, _ in r)
        open_ = max(open_, max(abs(float(z)) for _, _, z in r))
    return ok, "slope of the stress = lines x current, in whole numbers, 4, 5, 8 dimensions, IF the lines come from a "\
        "potential; if not, a rest is left (up to %.0f): in 4D 4 rules for 8 currents, so half of light's law is put "\
        "in" % open_


def q2(m=0):
    rng = np.random.default_rng(2)

    def rank(D, pairs):
        F = np.zeros((D, D))
        for i, j in pairs:
            F[i, j] = rng.normal(); F[j, i] = -F[i, j]
        return D - np.linalg.matrix_rank(F, tol=1e-9)
    beam = np.zeros((4, 4)); beam[0, 1], beam[3, 1] = -1, 1; beam -= beam.T
    loose = (rank(4, [(0, 1), (0, 2), (0, 3)]), rank(4, [(1, 2), (2, 3), (1, 3)]),
             4 - np.linalg.matrix_rank(beam, tol=1e-9), rank(8, [(i, j) for i in range(4) for j in range(i)]),
             rank(4, [(i, j) for i in range(4) for j in range(i)]))
    # B = (sin z, k cos z, 0): no loose ends, stress alike all over, and yet a current along the lines
    k = 1.0 if m == 0 else 2.0
    worst, cur = 0, 0
    for z in np.linspace(0, 6, 13):
        B, dB = np.array([math.sin(z), k * math.cos(z), 0]), np.array([math.cos(z), -k * math.sin(z), 0])
        J = np.array([-dB[1], dB[0], 0])                        # curl
        worst = max(worst, np.max(abs(np.cross(J, B)))); cur = max(cur, np.linalg.norm(J))
    return loose == (2, 2, 2, 4, 0) and worst < 1e-12 and cur > 0.9, "ways left loose: a charge at rest %d, a magnet "\
        "%d, a beam %d, our own light in 8D %d, crossed fields in 4D %d; lines that turn like a screw obey the shape's "\
        "identity all over with a current %.1f where Maxwell's free law asks nought" % (loose + (cur,))


def q3(m=0):
    # a tube r^2 + a^2 joining two skies: flow in = flow out, no current anywhere; the force on its mouth by a surface
    a, q = 1.0, 0.7
    area = lambda r: 4 * math.pi * (r * r + a * a)
    E = (lambda r: q / area(r)) if m == 0 else (lambda r: q * r / abs(r) / area(r) if r else 0)
    cur = max(abs((area(r + 1e-4) * E(r + 1e-4) - area(r - 1e-4) * E(r - 1e-4)) / 2e-4) for r in np.linspace(-3, 3, 61))
    here, there = area(50) * E(50), -area(-50) * E(-50)         # outward on either side

    def force(R, E1=0.3):                                       # flat outside, an outer field E1, any sphere round it
        f = lambda th: ((E1 + q / (4 * math.pi * R * R) * math.cos(th)) * (E1 * math.cos(th) + q / (4 * math.pi * R * R))
                        - math.cos(th) / 2 * (E1 ** 2 + (q / (4 * math.pi * R * R)) ** 2
                                              + 2 * E1 * q / (4 * math.pi * R * R) * math.cos(th)))
        return quad(lambda t: f(t) * 2 * math.pi * R * R * math.sin(t), 0, math.pi)[0]
    fs = [force(R) for R in (2, 5, 40)]
    return cur < 1e-6 and near(here, q) and near(there, -q) and all(near(x, 0.3 * q) for x in fs), "through a tube: "\
        "%+.2f here, %+.2f there, and no current at any place (%.0e): 'lines x current' reads 0 = 0; the push " \
        "comes from "\
        "the flow through any surface round it, %.4f = %.4f" % (here, there, cur, fs[0], 0.3 * q)


def q4(m=0):
    res = []
    for n in (3, 7):                                            # directions of space: 4D and 8D
        om = 2 * math.pi ** (n / 2) / math.gamma(n / 2)
        ring = 2 * math.pi ** ((n - 1) / 2) / math.gamma((n - 1) / 2)

        def pull(q1_, q2_, d, sign=1):                          # + : drawn together
            def f(t):
                p = math.tan(t); s = math.sqrt(p * p + d * d / 4) ** n
                ez, ep = (q1_ - q2_) * d / 2 / s / om, (q1_ + q2_) * p / s / om
                return sign * (ez ** 2 - ep ** 2) / 2 * ring * p ** (n - 2) / math.cos(t) ** 2
            return quad(f, 0, math.pi / 2 - 1e-12, limit=400)[0]
        base = 1 / om
        s = 1 if m == 0 else -1
        res.append((pull(1, 1, 1, s) / base, pull(1, -1, 1, s) / base, pull(1, 1, 2, s) / pull(1, 1, 1, s),
                    pull(0.4, 0.9, 1, s) / base))
    ok = all(near(a, -1, 1e-6) and near(b, 1, 1e-6) and near(x, -0.36, 1e-6) for a, b, _, x in res)
    ok = ok and near(res[0][2], 1 / 4, 1e-6) and near(res[1][2], 1 / 64, 1e-6)
    return ok, "through the middle plane: like %.4f, unlike %+.4f; twice as far 1/%.0f in 4D, 1/%.0f in 8D; " \
        "were the lines "\
        "to weigh below nought it would be the other way about" % (res[0][0], res[0][1], 1 / res[0][2], 1 / res[1][2])


def strut(M1, M2, Q1, Q2, R):                                   # recalled (2007); tried below
    mu = (M2 * Q1 - M1 * Q2) / (R + M1 + M2)
    return (M1 * M2 - (Q1 - mu) * (Q2 + mu)) / (R * R - (M1 + M2) ** 2 + (Q1 + Q2) ** 2)


def q5(m=0):
    worst = 0
    for w, a in ((1.0, 3.0), (1.0, 1.0), (0.5, 2.0)):           # two cold opposite poles: 768's exact law, own numbers
        R = 2 * math.sqrt(w * w + a * a)
        Q = w * math.sqrt((R + 2 * w) / (R - 2 * w))
        f768 = ((1 + w * w / (a * a)) ** 2 - 1) / 4
        got = strut(w, w, Q, -Q, R) if m == 0 else (w * w + Q * Q) / R ** 2
        worst = max(worst, abs(got / f768 - 1))
    cold = max(abs(strut(x, y, x, y, R)) for x, y, R in ((1, 1, 4.0), (0.3, 2, 9.0)))
    page = lambda M1, M2, Q1, Q2, R: (M1 * M2 - Q1 * Q2) / R ** 2
    off = [page(1, 1, .5, .5, R) / strut(1, 1, .5, .5, R) - 1 for R in (4.0, 10.0, 1000.0)]
    unlike = [strut(1.0, 0.2, 0.9, 0.25, R) for R in (0.6, 1e4)]
    si = (G * me * me, e * e / (4 * math.pi * eps0))
    return worst < 1e-9 and cold < 1e-12 and abs(off[2]) < 1e-5 and off[0] < -0.1 and unlike[0] * unlike[1] < 0, \
        "the exact strut agrees with 768's to %.0e, and is nought for charge = weight at any distance (%.0e); " \
        "the page's "\
        "law is its far limit: off by %.0f, %.0f in 100 at 4, 10 weights; with unlike ratios even the sign can " \
        "turn close "\
        "by (%.3f; %.1e far off); two electrons push %.2e times harder than they pull" % (
            worst, cold, -100 * off[0], -100 * off[1], unlike[0], unlike[1], si[1] / si[0])


def q6(m=0):
    # flows Psi_B, Psi_D through circles round the axis; turning = (1/2 pi) x signed area they sweep.  Straight fields:
    # the triangle theta1 < theta2.  Bend both at will (another law of light, a bent shape): nothing changes
    tri = quad(lambda x: x + 1, -1, 1)[0] / 4                    # of the square e x g
    base = tri / (2 * math.pi) * 2 * math.pi                     # e g = 2 pi (h-bar = c = 1)
    n = 400
    r = np.tan(np.linspace(0, 1.5707, n + 1)); z = np.tan(np.linspace(-1.5707, 1.5707, 2 * n + 1))
    P, Z = np.meshgrid(r, z, indexing="ij")
    d = 1.3
    ang = lambda z0: (1 - (Z - z0) / np.sqrt(P ** 2 + (Z - z0) ** 2 + 1e-300)) / 2
    B0, D0 = ang(0.0137), ang(0.0137 + d)
    p2 = P ** 2 if m == 0 else 1.0                              # a bend that leaves the axis alone
    dB = 0.8 * p2 * np.exp(-(P ** 2 + (Z - 0.4) ** 2))
    dD = -0.6 * p2 * np.exp(-0.8 * (P ** 2 + (Z + 0.7) ** 2)) * (1 + Z)

    def area(u, v):                                             # exact for a net of flat pieces
        a, b, c_, d_ = [(w[:-1, :-1], w[1:, :-1], w[1:, 1:], w[:-1, 1:]) for w in (u, v)], 0, 0, 0
        (u0, u1, u2, u3), (v0, v1, v2, v3) = a
        return float(np.sum((u2 - u0) * (v3 - v1) - (u3 - u1) * (v2 - v0)) / 2)
    moved = max(abs(area(dB, D0)), abs(area(B0, dD)), abs(area(dB, dD)))
    whole = abs(area(B0, D0) if m == 0 else area(B0, D0) + area(dB, D0))
    lp = 2 * G * math.sqrt(al * hb * c) * math.sqrt(hb * c / al) / 2 / c ** 4
    return near(base, 0.5) and moved < 2e-3 and near(whole, 0.5, 0.01) and near(lp,
            lP2), "the turning is half of e x g, "\
        "a triangle's area: %.4f h-bar; other laws of light and bent shapes round the axis change it by %.0e; on a net "\
        "%.3f; 2 G e g/c^4 = l_P^2" % (base, moved, whole)


# ---- 4: the electron ----------------------------------------------------------------------------------------------
def figures(l):
    s, B = push(l), math.sqrt(mu0 * push(l))
    r0 = math.sqrt(e / (4 * math.pi * eps0 * c * B))
    own = 4 * math.pi * s * r0 ** 3 * BI
    t = hb * c / heavy(l)
    # a throat with one step in five dimensions: no pull between two when Q^2 = (16 pi G5/3) M^2; Q^2 = e^2 x 2t
    hole = math.sqrt(3 * (4 * math.pi * al) * 2 * t / (16 * math.pi * lP2 * l)) * hb * c
    a1 = r0 * 2 ** 0.25                                         # one step at b = 1 on half a push
    neck = 4 * 10.98 * s / 2 * a1 ** 3
    pole = own * (1 / (2 * al)) ** 1.5
    return dict(own=own, r0=r0, t=t, hole=hole, a1=a1, neck=neck, pole=pole, s=s)


def q7(m=0):
    plain = math.sqrt(al) * math.sqrt(hb * c / G) / me
    f = [figures(l) for l in ELLS]
    if m:
        f = [dict(x, own=x["own"] * 2) for x in f]
    own = [x["own"] / E0 for x in f]
    ok = near(plain, 2.04e21, 5e-3) and near(own[0], 1.5e8, 0.03) and near(own[1], 1.2e6, 0.03) \
        and near(f[1]["own"] / TeV, 0.61, 0.01) and near(f[0]["hole"] / E0, 1.2e15, 0.15) \
        and near(f[1]["hole"] / E0, 1.1e14, 0.15) and near(f[0]["neck"] / E0, 3.6e8, 0.05) and near(
            f[1]["neck"] / E0, 2.8e6, 0.05)
    powers = [math.log10(plain / x) for x in (f[0]["hole"] / E0, f[1]["hole"] / E0)]
    return ok, "in electrons: plain 4D %.3e; a throat in the bulk's gravity %.1e; %.1e; the neck %.1e; %.1e; " \
        "lines alone on "\
        "a thin plane %.2e; %.2e (%.0f; %.2f TeV); like with like, throat with throat, our bulk takes %.1f; " \
        "%.1f powers of "\
        "ten off" % (plain, f[0]["hole"] / E0, f[1]["hole"] / E0, f[0]["neck"] / E0, f[1]["neck"] / E0, own[0], own[1],
                     f[0]["own"] / TeV, f[1]["own"] / TeV, powers[0], powers[1])


def q8(m=0):
    # a charge spread over the plane's depth as sech^2 (width t = 1); light's strength never over its middle value.
    # Then the lines weigh at least this, up to waves k < K:
    lam = lambda q: (math.pi * q / 2) / math.sinh(math.pi * q / 2) if q > 1e-9 else 1.0

    def upto(K):                                                # beside plain light in 4D, e^2 K/(4 pi^2)
        inner = lambda k: quad(lambda q: lam(q) ** 2 / (k * k + q * q), 0, 40, limit=400, points=[min(k, 39)])[0]
        return quad(lambda k: k * k * inner(k) * 2 / math.pi, 1e-6, K, limit=400)[0] / K
    big = [upto(K) for K in (30.0, 120.0)]
    f = [figures(l) for l in ELLS]
    out = [al * hb * c / (2 * x["t"]) / E0 for x in f]          # lines outside the plane's thickness
    seen = al * hb * c / (2 * 1e-19) / E0                       # outside 1e-19 m, by plain light only
    run = lambda cut: 3 * al / (2 * math.pi) * math.log(cut / E0)
    left = (run(math.sqrt(hb * c / G) * c * c), run(heavy(ELLS[0])), run(heavy(ELLS[1])))
    lim = 2 / 3 if m == 0 else 0.0
    ok = near(big[1], lim, 0.03) and all(x["r0"] < x["t"] / 6 for x in f) and near(left[0], 0.18, 0.02)
    return ok, "676's law stops a charge's lines at %.1e; %.1e m, but our plane is %.1f times thicker than that: there "\
        "they weigh at least %.2f of plain light's, without end; outside the thickness %.1e; %.1e electrons, outside "\
        "1e-19 m %.1e by plain light alone; with the unrest's cross term %.2f of an electron down to l_P, %.3f; " \
        "%.3f down "\
        "to our plane's thickness" % (f[0]["r0"], f[1]["r0"], f[0]["t"] / f[0]["r0"], big[1], out[0], out[1], seen,
                                      left[0], left[1], left[2])


def q9(m=0):
    bill = lambda b: (1 + 3 * b * b) * b ** -1.5                # at a given count of lines
    bs = np.linspace(0.3, 3, 2701)
    best = bs[np.argmin([bill(b) for b in bs])]
    f, out = [figures(l) for l in ELLS], []
    for x, top in zip(f, (5800, 46)):
        steps = (x["t"] / x["a1"]) ** (2 if m == 0 else 1)
        wide = 10.98 * x["s"] / 2 * x["t"] ** 3 / E0
        thin = hb * c / (top * TeV)
        out.append((x["a1"] / x["t"], steps, wide, thin / x["a1"]))
    ok = near(best, 1, 2e-3) and all(near(o[0], 0.156, 0.02) and 38 < o[1] < 45 and o[3] > 1 for o in out)
    return ok, "cheapest at b = %.2f, its edge of steadiness; with one step the neck is %.2f of our plane's " \
        "thickness wide, "\
        "and even at the heavy field's highest strength the plane is %.1f; %.1f times thicker than the neck is " \
        "wide; as "\
        "wide as the plane is thick a neck takes %.0f steps to stand and weighs, bare, %.0e; %.0e electrons" % (
            best, out[0][0], out[0][3], out[1][3], out[0][1], out[0][2], out[1][2])


def q10(m=0):
    f = [figures(l) for l in ELLS]
    ratio = lambda E: (math.sqrt(al * hb * c / G) * c * c / E) ** 2
    kinds = dict(hole=[ratio(x["hole"]) for x in f], neck=[ratio(x["neck"]) for x in f],
                 wide=[ratio(10.98 * x["s"] / 2 * x["t"] ** 3) for x in f])
    if m:
        kinds["hole"] = [1.0, 1.0]
    lit = ratio(5.67e16 * 1e9 * e)
    ok = all(v > 1e10 for k in kinds.values() for v in k) and near(lit, 338, 0.02)
    return ok, "seen from afar, one step on a small end pushes harder than its weight pulls: a throat in the " \
        "bulk's gravity "\
        "%.0e; %.0e times, a neck %.0e; %.0e, one as wide as our plane is thick %.0e; %.0e: like ends do push " \
        "apart (the "\
        "odd-field throat in print %.0f)" % (kinds["hole"][0], kinds["hole"][1], kinds["neck"][0], kinds["neck"][1],
                                             kinds["wide"][0], kinds["wide"][1], lit)


def q11(m=0):
    least = lambda l: figures(l)["own"] / TeV
    seen_none_under = 1.0
    # a world is any (l, true weight >= least); which l are barred by "no end under 1 TeV"?
    barred = []
    for l in np.geomspace(ELLS[0], ELLS[1], 60):
        weights = [least(l) * k for k in (1, 1.5, 3, 10, 300)] if m == 0 else [least(l)]
        if all(w < seen_none_under for w in weights):
            barred.append(l)
    wrong = ELLS[1] * least(ELLS[1]) ** 2                       # the page's 4 um
    lhs = ELLS[1] * (figures(ELLS[1])["own"] / E0) ** 2         # l asked for if the electron were such an end
    third = least(ELLS[1]) * 3 ** -1.5
    return not barred and near(wrong, 3.95e-6,
            0.03) and lhs > 1e7, "no l in the window is barred: the sum gives a least "\
        "weight, and an end may weigh more; the page's %.1f um takes the least for the real one (and would shut " \
        "8.24 um); "\
        "the electron as such an end would ask l = %.1e m; a third of a step, as a quark's, %.2f TeV" % (
            wrong * 1e6, lhs, third)


# ---- 6: the roads -------------------------------------------------------------------------------------------------
def q12(m=0):
    l5 = [(lP2 * l) ** (1 / 3) for l in ELLS]
    k = 4 if m == 0 else 1
    ring = [k * lP2 / x ** 2 / al for x in l5]
    deep = [k * lP2 / l ** 2 / al for l in ELLS]
    mass = [hb * c / l / e for l in ELLS]
    field = math.sqrt(1361 / (eps0 * c))
    lean2 = e * field / (hb * c) * (500e-9 / 2 / math.pi) ** 2
    cost = [push(l) * lean2 / 2 / (1361 / c) for l in ELLS]
    whole = math.pi / 2 * c * c / math.sqrt(4 * math.pi * G / mu0)
    wp2, w = 1e5 * e * e / (eps0 * me), 2 * math.pi * c / 500e-9
    most = (math.pi / 2 / whole * 3e-10 / (wp2 / (2 * w * c) / 2)) ** 2
    ok = near(ring[0], 4.6e-15, 0.02) and near(ring[1], 7.3e-18, 0.02) and near(deep[0], 3.2e-49, 0.02) and near(
        deep[1], 1.27e-57, 0.02) and near(cost[0], 1.6e62, 0.05) and near(cost[1], 6.5e53, 0.05) and near(
            whole, 5.47e18, 0.01) and near(most, 1.5e-24, 0.05)
    return ok, "hidden turn %.1e; %.1e of ours; twist in the depth %.1e; %.1e, %.0f; %.3f eV; our plane's bend " \
        "%.1e; %.1e "\
        "times too dear; light in lines whole after %.2e T m = %.3f B* l, between the stars %.1e" % (
            tuple(ring) + tuple(deep) + tuple(mass) + tuple(cost) + (whole, whole / 6.026e18, most))


def q13(m=0):
    rng = np.random.default_rng(13)
    top = 0
    for _ in range(300):                                        # rings side by side: any way of turning among them
        n = rng.integers(2, 6)
        arm, run, way = rng.uniform(0.2, 3, n), rng.integers(-4, 5, n), rng.normal(size=n)
        if not run.any():
            continue
        weight2 = np.sum((run / arm) ** 2)                      # the hidden motion's
        turn = way @ run                                        # charge for the light of the turn "way"
        size2 = np.sum((way * arm) ** 2)                        # its arm squared, the same all over
        top = max(top, turn ** 2 / (weight2 * size2))
    # a round hidden room with n lines through it.  Half spin: lowest states of nought, turning M; no spin:
    # weight^2 q/R^2
    half, free = [], []
    for n in range(1, 8):
        q, ms = n / 2, []
        for j in range(-4 * n, 4 * n + 1):
            M = j + (n - 1) / 2
            # the wave goes as theta^x/2 at each pole, half spin in it
            near0, nearpi = 2 * q - 2 * M, 2 * q + 2 * M
            if near0 > -1 + 1e-9 and nearpi > -1 + 1e-9:
                ms.append(M)
        half.append(ms)
        free.append(q * q / q)                                  # charge^2/(weight^2 x arm^2) at M = q
    if m:
        half = [ms + [0] for ms in half]
    ok = top <= 1 + 1e-12 and [len(ms) for ms in half] == list(range(1, 8)) and max(half[1]) == 0.5 and free[-1] > 1
    arm = math.sqrt(al * hb * c / G) / me / 2
    return ok, "the bar holds for any number of hidden rings and any mixture (at most %.2f of it; the electron asks "\
        "%.2e); with n lines through a round hidden room half-spin things have n states of NO weight, that turn " \
        "by up to "\
        "(n - 1)/2: at n = 2 +-%.1f; things without spin beat the bar by n/2 (n = 7: %.1f)" % (
            top, arm, max(half[1]), free[-1])


def q14(m=0):
    # a wave that runs n times round, on the shape (dy + A)^2 + flat: weight rule (p - n A)^2 + n^2.  Mirror y -> -y
    rng = np.random.default_rng(14)
    g = np.diag([-1.0, 1, 1, 1])
    worst = 0
    for _ in range(20):
        A, p, n = rng.normal(size=4), rng.normal(size=4), rng.integers(1, 5)

        def rule(A, p, n):
            big = np.zeros((5, 5)); big[:4, :4] = g + np.outer(A, A); big[:4, 4] = big[4, :4] = A; big[4, 4] = 1
            P = np.append(p, n)
            return P @ np.linalg.inv(big) @ P
        worst = max(worst, abs(rule(A, p, n) - ((p - n * A) @ g @ (p - n * A) + n * n)),
                    abs(rule(-A, p, -n if m == 0 else n) - rule(A, p, n)))
    return worst < 1e-9, "a hidden mirror turns the twist's sign and the charge's together, and nothing changes " \
        "(%.0e): that "\
        "is what turning plus and minus over does to our own light, so it is no bar" % worst


def q15(m=0):
    rng, one, kept = random.Random(15), 1.0, True
    for _ in range(40):
        ties = [("here", "there")] * 30                         # 30 of our minus ends, each with a plus over there
        minus = [("there", i) for i in range(30)]               # where the line that enters here comes out
        plus = []
        for step in range(200):
            if rng.random() < 0.5 or not plus:                  # light makes a pair here: one line from end to end
                tag = ("pair", step); minus.append(tag); plus.append(tag)
            else:                                               # a plus of ours meets any minus of ours: lines join up
                a = plus.pop(rng.randrange(len(plus))); b = minus.pop(rng.randrange(len(minus)))
                if a != b:                                      # a's other end is a minus here: it takes b's line
                    k = minus.index(a) if a in minus else None
                    if k is not None:
                        minus[k] = b
                    if b in plus:
                        pass
        lead = sum(t[0] == "there" for t in minus)
        kept = kept and len(minus) - len(plus) == 30 and lead == (30 if m == 0 else 29)
        one = min(one, lead / len(minus))
        assert len(ties) == 30
    return kept and one < 0.95, "after 200 makings and meetings of pairs: charge here less charge there is kept " \
        "(30), and 30 "\
        "lines still lead over, but as few as %.0f in 100 of our minus ends lead there; the others end on a plus of "\
        "ours" % (100 * one)


def q16(m=0):
    rng, worst = np.random.default_rng(16), 0
    for _ in range(10):
        E, B, a = rng.normal(size=3), rng.normal(size=3), rng.uniform(0, 6)
        E2, B2 = math.cos(a) * E - math.sin(a) * B, math.cos(a) * B + (math.sin(a) if m == 0 else 0) * E
        st = lambda E, B: np.concatenate([[(E @ E + B @ B) / 2], np.cross(E, B), (np.outer(E, E) + np.outer(B,
                B)).ravel()])
        worst = max(worst, np.max(abs(st(E, B) - st(E2, B2))))
    f = [figures(l) for l in ELLS]
    p = [x["pole"] / TeV * 410 / 347 for x in f]                # with the plane's thickness, 677 and 778
    return worst < 1e-9 and near(f[1]["pole"] / TeV, 347, 0.01), "gravity feels an electric and a magnetic end alike "\
        "(%.0e); one magnetic step on our plane weighs %.0f TeV thin, %.0f and %.0f with thickness: %.0e; %.0e " \
        "electrons, "\
        "%.0f times the electric floor" % (worst, f[1]["pole"] / TeV, p[1], p[0], p[0] * TeV / E0, p[1] * TeV / E0,
                                           (1 / (2 * al)) ** 1.5)


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16]


def main():
    mut, bad = "--mutants" in sys.argv, 0
    for f in CHECKS:
        ok, txt = f(1 if mut else 0)
        if mut:
            bad += bool(ok); print("%-3s %s" % (f.__name__.upper(), "NOT CAUGHT" if ok else "caught"))
        else:
            bad += not ok; print("%-3s %-4s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", txt))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "hold"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
