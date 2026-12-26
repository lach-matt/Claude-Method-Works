#!/usr/bin/env python3
"""check_755.py -- a skeptic's own sums on item 755 (STROKE, LAW-SUMS, RESONANCE-SUMS, BOUNCE-SUMS).

Units: hbar = c = 1, a mouth's radius r = 1, weights in E (the weight whose edge is at r = 1), a write T in clocks.
READ from the pages: T = 3.7e25, 2.2e28, 9.3e28; 4.14e27 quanta; light needed 11.2, 1.57, 1.10 E after 30 goes;
G8, a, l as in the record.  ASSUMED: round shapes, thin throats, light as waves on a given shape.
  P1  one hill read in space and in time: share over x gain = 1; in time |a|^2 - |b|^2 = 1.
  P2  the shape as a quantum wave with riders on it: what is lost at the turn is lost with all riders at once, once for
      each place and not once for each quantum.  Then what a loss at each of 1e42 places by itself has to stay under.
  P3  one round throat, two weights: the far clocks, and the share of light over, by my own wave code (first tried on
      an empty hole: 0.12, 0.58, 0.97 at 10, 15, 23.2 GeV).  And what "p times bluer" alone would promise.
  P4  a README heavier than E and a throat of radius 1: which weight our mouth has to begin with to stay open.
  P5  the law with alpha, by products of pairs: draw 2E/r at a throat, null energy there, the speeds round and through.
  P6  p_r for still empty shapes, from the short law; its sign; where the no-go has its ways out.
  P7  a corridor that widens (Einstein tensor worked out in full): width law, weight for each length, null energy.
  P8  the bill of way 4: a stretch of a write; a README made s times bluer; what is least.
  P9  the bound on anything passive, tried on hills with a black inside and with none.
  P10 walls: the pull along less the pull across, by pairs, for any profile; lines from plane to plane.
  P11 plain numbers: draws in newtons, 4 and 22, the leftover share, slides, widths.
Usage: python3 -B check_755.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

MUT = None
NQ = 4.14e27
WR = dict(charges=3.7e25, small=2.2e28, large=9.3e28)


def p1():
    out = []
    for h, w in ((1.5, .8), (3., 1.2), (.7, .5)):
        V = lambda x: h / math.cosh(x)**2
        #  space: psi'' = (V - w^2) psi; time: the same line with x a time
        s = solve_ivp(lambda x, y: [y[1], (V(x) - w * w) * y[0]], (18, -18), [1 + 0j, 1j * w], rtol=1e-10, atol=1e-12)
        p, q = s.y[0, -1], s.y[1, -1]
        inn, back = (p + q / (1j * w)) / 2, (p - q / (1j * w)) / 2
        over = 1 / abs(inn)**2
        gain, extra = abs(inn)**2, abs(back)**2
        if MUT == "loss":
            gain *= .9
        out.append((over, gain, gain - extra))
    ok = all(abs(o * g - 1) < 1e-6 and abs(d - 1) < 1e-6 for o, g, d in out)
    return ok, "over in space x gain in time = 1; gain - extra = 1: " + "; ".join(
        "%.3f, %.2f" % o[:2] for o in out)


def p2():
    #  a wave for the size x > 0 that falls to 0 and comes back; a sponge near 0 stands for a turn that loses some
    n, L, dt = 400, 40., .01
    x = (np.arange(n) + 1) * L / (n + 1)
    k = np.arange(1, n + 1) * math.pi / L
    S = math.sqrt(2 / (n + 1)) * np.sin(np.outer(k, x))
    kin = np.exp(-1j * k * k / 2 * dt)
    M = (S.T * kin) @ S
    lost = {}
    for sponge in (0., .6):
        for riders in (0, 1, 3):
            g = .15
            tot = 0.
            for sig in range(2**riders):                                  # riders two-valued, tied to the size
                sz = sum(1 if sig >> b & 1 else -1 for b in range(riders))
                half = np.exp((-1j * g * sz * np.exp(-x) - sponge * np.exp(-x * x)) * dt / 2)
                f = np.exp(-(x - 14)**2 / 6 - 2j * x)
                f = f / np.linalg.norm(f)
                for _ in range(1400):
                    f = half * (M @ (half * f))
                tot += np.linalg.norm(f)**2 / 2**riders
            lost[sponge, riders] = 1 - tot
    one = lost[.6, 1]
    three = lost[.6, 3]
    want = one if MUT != "each" else 1 - (1 - one)**3
    ok = all(abs(lost[0., r]) < 1e-9 for r in (0, 1, 3)) and .02 < one < .9 and abs(three - want) < .02
    return ok, "a turn that loses nothing keeps all, riders or not (%.0e); one that loses %.3f with 1 rider loses " \
        "%.3f with 3, and not %.3f.  For 1e42 places, each by itself: under 1e-42 each" % (
            max(abs(lost[0., r]) for r in (0, 1, 3)), one, three, 1 - (1 - one)**3)


def flux(march, w, far):
    p, q = march
    z = w * far
    a, da = np.exp(1j * z) * (1 + 1j / z), np.exp(1j * z) * (1j - 1 / z - 1j / z**2) * w
    b, db = np.conj(a), np.conj(da)
    return 1 / abs((p * da - q * a) / (b * da - db * a))**2


def hole(w):
    x0 = -14.
    r0 = 1 + 2 * math.exp(2 * (x0 - 1))
    F = lambda x, y: [1 - 1 / y[0].real**2, y[2], ((1 - 1 / y[0].real**2) * 2 / y[0].real**2 - w * w) * y[1]]
    s = solve_ivp(F, (x0, 80), [r0 + 0j, 1 + 0j, -1j * w], rtol=1e-9, atol=1e-11, method="DOP853")
    return flux((s.y[1, -1], s.y[2, -1]), w, s.y[0, -1].real)


def through(w, m1, m2, far=80.):
    """light's lowest wave, colour w by our far clock, from our sky to theirs; one clock at the throat"""
    k1, k2 = 1 / math.sqrt(1 - m1), 1 / math.sqrt(1 - m2)
    if MUT == "clocks":
        k1 = k2 = 1.
    wt = w * k1

    def leg(y, m, k, a, b):
        f = lambda r: 1 - m / r**2
        s = solve_ivp(lambda r, y: [y[1] / (k * f(r)), (k * k * f(r) * 2 / r**2 - wt * wt) * y[0] / (k * f(r))],
                      (a, b), y, rtol=1e-9, atol=1e-11, method="DOP853")
        return s.y[0, -1], s.y[1, -1]
    z = wt / k2 * far
    y = leg([np.exp(1j * z) * (1 + 1j / z), np.exp(1j * z) * (1j - 1 / z - 1j / z**2) * wt], m2, k2, far, 1.)
    p, q = leg([y[0], -y[1]], m1, k1, 1., far)
    return flux((p, q / k1), w, far)                                      # q by our far clock


def p3():
    test = [hole(g / 23.2) for g in (10, 15, 23.2)]
    ws = (0., .25, .5, .75, .9)
    row = {w: [through(w, .5, m) for m in ws] for w in (.6, 1.)}
    blue = [math.sqrt((1 - m) / .5) for m in ws]
    ok = abs(test[0] - .12) < .01 and abs(test[1] - .58) < .01 and abs(test[2] - .97) < .01
    ok &= all(all(a > b for a, b in zip(v, v[1:])) for v in row.values()) and blue[0] > 1 > blue[-1]
    ok &= abs(through(.7, .3, .6) - through(.7 * math.sqrt(.4 / .7), .6, .3)) < 2e-3      # the way back is alike
    promise = through(.6 * blue[0], .5, .5)
    return ok and promise > 3 * row[.6][0], "hole %.2f, %.2f, %.2f.  Ours weighs 0.5, theirs 0, .25, .5, .75, .9: " \
        "light arrives bluer by %s; over at w = 0.6: %s; at 1.0: %s.  'So many times bluer' at the same hill would " \
        "give %.2f and not %.2f" % (*test, ", ".join("%.2f" % b for b in blue), ", ".join("%.3f" % v for v in row[.6]),
                          ", ".join("%.2f" % v for v in row[1.]), promise, row[.6][0])


def p4():
    say, ok = [], True
    for n, W in zip(WR, (11.2, 1.57, 1.10)):
        start = 1 - W if MUT != "light" else 1 - W / 20
        ok &= start < 0
        say.append("%s: begin at %.2f E or less, or a throat %.2f times as wide (room %.1f N)" % (
            n, start, math.sqrt(W), W**1.5))
    return ok, "our mouth ends with its own weight + W, and has a face from 1 E on.  " + "; ".join(say)


def gauss(K, al):
    """rho, and minus-the-pull along each of 4 space ways, times 8 pi G: pairs, and products of pairs that share none"""
    def part(skip):
        ix = [i for i in range(5) if i != skip]
        one = sum(K[a, b] for i, a in enumerate(ix) for b in ix[i + 1:])
        a, b, c, d = ix
        return one + 4 * al * (K[a, b] * K[c, d] + K[a, c] * K[b, d] + K[a, d] * K[b, c])
    return part(0), [-part(i) for i in range(1, 5)]


def bends(tl, ti, li, ij):
    K = np.zeros((5, 5))
    for a, b, v in [(0, 1, tl)] + [(0, i, ti) for i in (2, 3, 4)] + [(1, i, li) for i in (2, 3, 4)] + [
            (2, 3, ij), (2, 4, ij), (3, 4, ij)]:
        K[a, b] = K[b, a] = v
    return K


def p5():
    rnd = np.random.default_rng(7)
    ok, seen = True, 0
    for _ in range(300):
        al, r, rpp, npp = rnd.uniform(-1, 1), rnd.uniform(.5, 2), rnd.uniform(.05, 2), rnd.uniform(-1, 1)
        K = bends(-npp, 0., -rpp / r, 1 / r**2)
        rho, p = gauss(K, al)
        g = 1 + 4 * al / r**2
        ok &= abs(-p[0] - 3 / r**2) < 1e-12                               # the draw: 3/(8 pi G r^2) for every alpha
        ok &= abs(rho + p[0] + 3 * rpp / r * (g if MUT != "sign" else 1)) < 1e-9
        #  a shaking with legs b, c that runs towards a: time's number and place's number are 1 + 4 al K of what's left
        round_ = (1 + 4 * al * K[0, 4]) / (1 + 4 * al * K[3, 4])          # runs along 2, legs 1 and 3
        ok &= abs(round_ * g - 1) < 1e-9 and ((rho + p[0] >= 0) == (round_ <= 0))
        seen += round_ < 0
    cold = []                                                             # sideways at the edge of an empty hole
    for x in (-.03, .05, .1):
        k = 1 / (1 + 4 * x)
        cold.append(((1 - 4 * x * k) / (1 + 4 * x), k * k))               # legs: outward and sideways
        ok &= abs(cold[-1][0] - cold[-1][1]) < 1e-12
    return ok and seen > 20, "300 throats: draw 2E/r for each alpha; null energy = -(3 r''/r)(1 + 4 al/r^2); two " \
        "waves round it at speed^2 1/(1 + 4 al/r^2), with no real speed in just the %d where null energy isn't below " \
        "nought; at an edge k^2 as the page has it" % seen


def p6():
    v, r, N, Np, al, lam = sp.symbols("v r N Np alpha lam", real=True)
    F = r**2 * v + 4 * al * (v - v**3 / 3)
    L = 3 * (2 * Np * F + 2 * N * r * (1 + v**2) - 4 * lam * N * r**3)
    pv, pN = sp.diff(L, v), sp.diff(L, Np)
    rule = sp.solve(sp.expand(pN * Np + pv * v - L), Np)[0]               # nothing pushes or pulls along the way
    got = sp.simplify(pv.subs(Np, rule))
    want = 6 * N * r / v * (1 + v**2 - (2 if MUT != "lam" else -2) * lam * r**2)
    out = got.subs({r: 1, N: 1, al: sp.Rational(-1, 3), lam: 1, v: sp.Rational(1, 2)})
    return sp.simplify(got - want) == 0 and out < 0, "p_r = 6 N (r/v)(1 + v^2 - 2 lam r^2) for every alpha: it has " \
        "the sign of v while lam is nought or below, and turns over for 2 lam r^2 > 1 + v^2 (constant above nought)"


def einstein(g, X):
    n = len(X)
    gi = g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n))
           / 2 for c in range(n)] for b in range(n)] for a in range(n)]

    def ric(b, c):
        return sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c]) + sum(
            G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n))
    R = [sp.simplify(ric(i, i) * gi[i, i]) for i in range(n)]
    return [sp.simplify(q - sum(R) / 2) for q in R]


def p7():
    t, x, a, b, c = sp.symbols("t x a b c")
    r = sp.Function("r")(t)
    s = r**2
    G = einstein(sp.diag(-1, 1, s, s * sp.sin(a)**2, s * sp.sin(a)**2 * sp.sin(b)**2), [t, x, a, b, c])
    rho, px = -G[0], G[1]                                                 # times 8 pi G5; 3/r^2 is the draw 2E/r
    v, q = r.diff(t), r.diff(t, 2)
    ok = sp.simplify(rho - 3 * (1 + v**2) / r**2) == 0
    ok &= sp.simplify(-px * r**2 / 3 - (r * q + 1 + v**2 * (1 if MUT != "drop" else 0))) == 0
    null = sp.simplify(rho + px + 3 * q / r)
    return ok and null == 0, "weight for each length (2E/r)(1 + r'^2), draw (2E/r)(1 + r'^2 + r r''): so weight less " \
        "draw is -(2E/r) r r''.  Any quickening, and a start from rest, needs null energy below nought; coasting doesn't"


def p8():
    say, ok = [], True
    for n, T in WR.items():
        stretch = 2 * T
        page = 2 * T / 64
        s = np.geomspace(1, math.sqrt(T), 4000)
        bill = 2 * T / s + s
        s0 = min(1.5e9, math.sqrt(T) / 7)                                 # not bluer than the bulk's smallest length
        cap = 2 * T / s0 + s0
        share = s0 * s0 / T / 2                                           # the README's part of the weight there
        ok &= abs(stretch / page - (64 if MUT != "same" else 1)) < 1e-9 and bill.min() < cap < page / 1e3 and share < .02
        say.append("%s: %.0e E for a stretch of a write, %.0e if the README is made 64 times bluer, %.0e at 1.5e9 " \
            "times" % (n, stretch, page, cap))
    return ok, "; ".join(say)


def p9():
    w = np.concatenate([np.geomspace(2e-3, .05, 60)[:-1], np.arange(.05, 40, .004), np.geomspace(40, 400, 3000)])
    rnd = np.random.default_rng(11)
    top, some = 0., 0.
    for trial in range(24):
        a, n = rnd.uniform(1, 5), int(rnd.integers(1, 7))
        V, d = rnd.uniform(0, 4, n) if trial else np.zeros(1), rnd.uniform(.5, 5)
        d = d / len(V)
        p, q = np.ones_like(w) + 0j, 1j * w                               # inside all black: only inward
        for u in V:
            k = np.sqrt(w * w - u + 0j)
            C, S = np.cos(k * d), d * np.sinc(k * d / math.pi + 0j)
            p, q = C * p - S * q, k * k * S * p + C * q                   # x falls towards the inside
        z = w * a
        o, do = np.exp(1j * z) * (1 + 1j / z), np.exp(1j * z) * (1j - 1 / z - 1j / z**2) * w
        #  psi ~ e^{-iwx} inside; seen from outside, r = a: in = conj(o), out = o
        q = -q
        ref = np.abs((p * np.conj(do) - q * np.conj(o)) / (q * o - p * do))
        ref = np.minimum(ref, 1)
        sum_ = np.trapezoid(-np.log(np.maximum(ref, 1e-300)) / w**2, w) / (math.pi * a)
        if MUT == "half":
            sum_ *= 2
        top = max(top, sum_)
        some = max(some, sum_ if trial else 0.)
    need = math.log(NQ) / 2 / math.pi
    return .5 < top < 1.01 and abs(need - 10.1) < .05, "24 hills with a black inside: at most %.2f of pi x reach " \
        "(%.2f with something in the way); reach for one in 4e27: %.1f/w" % (top, some, need)


def p10():
    rnd = np.random.default_rng(2)
    ok = True
    for _ in range(200):
        O, O1, O2 = rnd.uniform(1, 3), rnd.uniform(-1, 1), rnd.uniform(0, 2)
        #  scale b = 1/O, true length dy = dw/O: b'/b = -O1, (b'/b)' by true length = -O O2
        h, dh = -O1, -O * O2
        side, face = -(dh + h * h), -h * h
        across, along = -21 * face, -(6 * side + 15 * face)
        ok &= abs(across - along - 6 * O * O2) < 1e-9
    #  lines of weight u from plane to plane: across they pull (-u), along they push (+u); strings: -u and 0
    lines, strings = -1 - 1, -1 - 0
    if MUT == "lines":
        lines = 1
    return ok and lines < 0 and strings < 0, "200 profiles: push across less push along = 6 O O''/(8 pi G), above " \
        "nought at every wall; lines from plane to plane give -2 of their weight, strings -1"


def p11():
    hc, J = 1.973269804e-16, 3.16152677e-26
    draw, ratio = [], []
    for ell, r in ((.667e-9, 8.5e-18), (10.607e-6, 2.1e-16)):
        draw.append(2 * NQ * J / r**2)
        l5 = (1.616255e-35**2 * ell)**(1 / 3)
        rr = 1.52e9 * l5
        up = (3 / (8 * math.pi * l5**3 * rr**2))**.2 * hc
        pl = (3 / (8 * math.pi * l5**3 * ell))**.25 * hc
        ratio.append(up / pl)
    left = [12 * (1.52e9 / a)**2 for a in (1.53, 6.)]
    slide = (math.log(NQ), math.log(NQ) / math.log(100), (math.log(NQ) - math.log(-math.log(.99))) / math.log(100))
    room = [(b, b * b / z, b**3 / (b * b / z)) for b, z in ((8, 1.1), (10, 1.06))]
    edge = 1 / (1 + (1. if MUT != "side" else math.sqrt(2)))
    ok = 3.3e36 < draw[0] < 3.8e36 and 5.5e33 < draw[1] < 6.5e33 and 4 < ratio[0] < 5 and 20 < ratio[1] < 24
    ok &= abs(slide[0] - 63.6) < .1 and 13.5 < slide[1] < 14 and 14.5 < slide[2] < 15 and edge == .5
    return ok, "draw %.1e, %.1e N; field %.1f, %.1f times our plane's; walls over need %.0e, %.0e; slide %.1f, " \
        "%.1f to %.1f times slower; 8 and 10 wide: G l %.0f, %.0f times ours, room %.0f, %.0f N; an edge that sweeps " \
        "straight in at light's speed saves down to %.2f of a write" % (*draw, *ratio, *left, *slide, room[0][1],
                                                                              room[1][1],
                                                          room[0][2], room[1][2], edge)


CHECKS = [("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("P6", p6), ("P7", p7), ("P8", p8), ("P9", p9),
          ("P10", p10), ("P11", p11)]
MUTS = [("loss", "P1"), ("each", "P2"), ("clocks", "P3"), ("light", "P4"), ("sign", "P5"), ("lam", "P6"), ("drop", "P7"),
        ("same", "P8"), ("half", "P9"), ("lines", "P10"), ("side", "P11")]


def run():
    good = True
    for n, fn in CHECKS:
        ok, say = fn()
        good &= bool(ok)
        print("%-4s %-3s  %s" % ("ok" if ok else "FAIL", n, say))
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    good = run()
    if a.selftest or a.mutants:
        for MUT, n in MUTS:
            r = dict(CHECKS)[n]()
            print("%s  mutant %s at %s" % ("caught" if not r[0] else "MISSED", MUT, n))
            good &= not r[0]
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
