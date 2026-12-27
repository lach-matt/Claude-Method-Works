#!/usr/bin/env python3
"""check_761.py -- item 761, second reader of nine lots (sharing, cells, copy, light, charges, opening, fields, law, walls).

Own code from the laws; nothing of the lots' scripts is imported.
COMPUTED: K1 an empty bulk with a still throat on its planes (the counterexample to "exact, A1"); K2 a hole under any
depth of the walls; K3 the two clocks of the thin coin; K4 light's kick; K5 lines on both sides or on one; K6 the holder
at Q = 1; K7 gravity turned at n; K8 what ordinary matter allows, and the sum of the two weights; K9 charge on open
lines; K10 how long before the end the charges leave; K11 the glow of a copy (radial waves, own solver); K12 light on
light; K13 small exact numbers; K14 the floor of the breath; K15 what one filling holds; K16 a README that loses light;
K17 how many lines last, and how many are asked for; K18 what 201 hides if sides aren't alike; K19 each ray's bill.
READ in the record: E = 4.14e27 hbar c/r_h; r_h 8.5e-18 and 2.1e-16 m; l 0.667e-9 and 10.607e-6 m; the life with
charges 1.2 to 15 s (MOUTH-720), without them 0.315 clocks a bit (hold_small); the lines that last (OPEN-CHARGES-761);
the lines asked for (750, SKIN-760).  RECALLED: the chance that light meets light; the bend term in a plane's law.
ASSUMED: Einstein's law, round and thin, but where it says so.  Units: r_h = c = E = 1 unless said.
CLOSED here and not touched: finding, sorting or reading a share; coupling two entangled sides.
Run: python3 check_761.py | --selftest (every check, then one mutant for each; all must be caught)
"""
import math
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

MUT = None
RH = {"small": 8.5e-18, "large": 2.1e-16}
ELL = {"small": 0.667e-9, "large": 10.607e-6}
E0, HC, C = 4.14e27, 3.16152677e-26, 2.998e8


def ricci(phi, eps, x, h=2e-3):
    """R_ij of a diagonal metric eps_i exp(2 phi_i(x)), fourth-order differences"""
    n, x = len(eps), np.array(x, float)
    e = np.eye(n) * h
    w1, w2 = {-2: 1 / 12, -1: -2 / 3, 1: 2 / 3, 2: -1 / 12}, {-2: -1 / 12, -1: 4 / 3, 0: -5 / 2, 1: 4 / 3, 2: -1 / 12}
    d = np.array([sum(c * phi(x + k * e[i]) for k, c in w1.items()) / h for i in range(n)])            # d[i][k]
    dd = np.zeros((n, n, n))
    for i in range(n):
        dd[i, i] = sum(c * phi(x + k * e[i]) for k, c in w2.items()) / h**2
        for j in range(i):
            dd[i, j] = dd[j, i] = sum(a * b * phi(x + k * e[i] + m * e[j])
                                      for k, a in w1.items() for m, b in w1.items()) / h**2
    p, R = phi(x), np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                R[i, j] = sum(d[j, i] * d[i, k] + d[i, j] * d[j, k] - d[i, k] * d[j, k] - dd[i, j, k]
                              for k in range(n) if k not in (i, j))
                continue
            for k in range(n):
                if k != i:
                    far = dd[k, k, i] + d[k, i]**2 - d[k, i] * d[k, k] + sum(
                        d[k, i] * d[k, m] for m in range(n) if m not in (i, k))
                    R[i, i] += d[i, i] * d[i, k] - d[i, k]**2 - dd[i, i, k] - eps[i] * eps[k] * math.exp(
                        2 * (p[i] - p[k])) * far
    return R, eps * np.exp(2 * p)


def K1():
    """-dt^2 + dr^2/(1 - a/r) + (1 - a/r) dy^2 + r^2 dO: empty, still, a smallest sphere on the plane y = 0"""
    a, x = 1.0, [0.0, 1.7, 0.3, 1.1, 0.4]
    g = (lambda r: 1 - a / r) if MUT != "K1" else (lambda r: 1 - a / r**2)
    five = lambda z: np.array([0, -.5 * math.log(g(z[1])), .5 * math.log(g(z[1])), math.log(z[1]),
                               math.log(z[1] * math.sin(z[3]))])
    four = lambda z: np.array([0, -.5 * math.log(g(z[1])), math.log(z[1]), math.log(z[1] * math.sin(z[2]))])
    R5, _ = ricci(five, np.array([-1., 1, 1, 1, 1]), x)
    R4, g4 = ricci(four, np.array([-1., 1, 1, 1]), [0.0, 1.7, 1.1, 0.4])
    need = R4[0, 0] / -g4[0] + R4[1, 1] / g4[1]
    r = lambda s: brentq(lambda q: math.sqrt(q * (q - 1)) + math.log(math.sqrt(q) + math.sqrt(q - 1)) - s, 1, 99)
    s, h = 1.0, 1e-3                                                      # s: the ray's own length, r' = sqrt(1 - 1/r)
    inn = (r(s + h) - 2 * r(s) + r(s - h)) / h**2
    beam = lambda t: (r(t)**2 * math.sqrt(1 - 1 / r(t)))**(1 / 3)
    out = (beam(s + h) - 2 * beam(s) + beam(s - h)) / h**2
    ok = np.abs(R5).max() < 1e-7 and abs(need + 1 / 1.7**3) < 1e-7 and inn > .05 and out < 0
    return ok, "bulk: |R_ab| < %.0e, so nothing below nought anywhere; the plane reads %.4f (-a/r^3 = %.4f); a ray's " \
        "bundle opens in the plane (%+.3f) and closes as a whole in the bulk (%+.3f)" % (
            np.abs(R5).max(), need, -1 / 1.7**3, inn, out)


def K2():
    """eight dimensions: Omega(w)^-2 (hole + dw^2) has the same G^a_b as Omega^-2 (flat + dw^2), any smooth Omega"""
    om = lambda w: 1.3 + .5 * math.sqrt(.2 + w[0]**2) + .4 * math.sqrt(.3 + w[1]**2) + .2 * math.sin(w[2] + .3 * w[0])
    worst = {}
    for name, M, c in (("hole", .8, 0), ("with lines", .8, .3)):
        got = []
        for m, k in ((M, c), (0, 0)):
            f = lambda r: 1 - m / r**2 + k / r**4 + (.05 / r if MUT == "K2" and m else 0)

            def phi(z):
                L = -math.log(om(z[5:]))
                s1, s2 = math.log(math.sin(z[2])), math.log(math.sin(z[3]))
                F, lr = .5 * math.log(f(z[1])), math.log(z[1])
                return np.array([F, -F, lr, lr + s1, lr + s1 + s2, 0, 0, 0]) + L
            R, g = ricci(phi, np.array([-1.] + [1] * 7), [0, 1.6, 1.0, 1.2, .5, .3, -.4, .7])
            mix = R / g[:, None]
            got.append(mix - np.eye(8) * np.trace(mix) / 2)
        worst[name] = np.abs(got[0] - got[1]).max()
    tot = 8 * quad(lambda s: s * s / 2 / (1 + s)**6, 0, np.inf)[0]
    return worst["hole"] < 1e-6 and worst["with lines"] > 1e-2 and abs(tot - 2 / 15) < 1e-9, \
        "a hole changes no part of the walls' law (miss %.0e), lines do (%.2f); thin walls: (2/15) a^3 = %.4f a^3" % (
            worst["hole"], worst["with lines"], tot)


def K3():
    """the thin coin of 1.41: the gates' sum stays, so theirs isn't 1 - ours on the way; theirs per ours is q1/q2"""
    a2, out = 2.0, {}
    S = 1 + math.sqrt(1 - 1 / a2)
    q = lambda s: math.sqrt(1 - s / a2)
    right = lambda s: q(s) / (S - q(s))
    if MUT == "K3":
        right = lambda s: q(s) / q(1 - s)
    out = [quad(right, 0, t)[0] - t for t in (.5, 1)]
    end = a2 * (1 - (S - q(1))**2)
    return abs(out[0] - .108) < 1e-3 and abs(out[1] - .040) < 1e-3 and abs(end) < 1e-12, \
        "theirs ahead by %.3f of a write half way and %.3f at the end (the page has 0.10 and 0.02); theirs ends at " \
        "%.0e E" % (*out, end)


def fq(a, M, c):
    return 1 - M / a**2 + c / a**4


def K4():
    """a lump of light, energy e as the holder meets it: with the holder's own unchanged, its speed goes by -e/(2a^2)"""
    rng, bad = np.random.default_rng(4), 0
    for _ in range(300):
        a, Q, v = rng.uniform(.9, 2), rng.uniform(0, 1.3), rng.uniform(-.3, .3)
        c, e = Q * a**4, 1e-7
        M1, M2 = (rng.uniform(.0, .9) * (1 + Q) * a**2 for _ in "ab")
        b = lambda M, w: math.sqrt(fq(a, M, c) + w * w)
        if MUT == "K4":
            e1, e2 = e * b(M1, v), e * b(M2, v) * 1.5
        else:
            e1, e2 = e * (b(M1, v) - v), e * (b(M2, v) + v)
        new = brentq(lambda w: b(M1 + e1, w) + b(M2 - e2, w) - b(M1, v) - b(M2, v), v - 1e-4, v + 1e-4, xtol=1e-16) \
            if abs(v) > .02 else None
        if new is not None:
            bad = max(bad, abs((new - v) / e * 2 * a * a + 1))
    return bad < 1e-3, "300 throats, moving in or out, any lines: kick over energy = -1/(2a^2), miss %.0e" % bad


def steady(M1, M2, c1, c2, eta, a=1.0):
    """round shake: (2 + 3 eta) s' + (sqrt f1 + sqrt f2)'' above nought, s = (sqrt f1 + sqrt f2)/a"""
    F = []
    for M, c in ((M1, c1), (M2, c2)):
        f, f1, f2 = fq(a, M, c), 2 * M / a**3 - 4 * c / a**5, -6 * M / a**4 + 20 * c / a**6
        q = math.sqrt(f)
        F.append((q, f1 / 2 / q, f2 / 2 / q - f1**2 / 4 / q**3))
    q, d, dd = (sum(x) for x in zip(*F))
    return (2 + 3 * eta) * (d / a - q / a**2) + dd


def bare(M, c):
    """no face at the throat (a = 1) nor outside it: f is least at r^2 = 2c/M, and there it is 1 - M^2/(4c)"""
    return fq(1, M, c) > 1e-6 and (M >= 2 * c or M * M < 4 * c)


def K5():
    """least weight of ours, a = 1, with all lines on our side; and the least Q with lines on both sides"""
    one = {}
    for eta in (0, 1 / 3, 1):
        best = 9
        for Q in np.arange(.05, 6, .05):
            for M1 in np.arange(.9, 1.45, .01):
                if M1 < best and bare(M1, Q):
                    c2 = Q if MUT == "K5" else 0
                    if any(steady(M1, M2, Q, c2, eta) > 0 for M2 in np.arange(0, .999, .05)):
                        best = M1
        one[eta] = round(float(best), 2)
    two = [round(float(min(Q for Q in np.arange(.2, .5, .005) for g in np.arange(.02, 1.4, .01)
                           if steady(1 + Q - g, 1 + Q - g, Q, Q, eta) > 0)), 3) for eta in (0, 1 / 3, 1)]
    ok = .98 < one[0] < 1.05 and 1.26 < one[1 / 3] < 1.33 and 1.28 < one[1] < 1.36
    ok = ok and all(abs(x - y) < .008 for x, y in zip(two, (.314, 1 / 3, .293)))
    return ok, "lines on ours alone: ours at least %s a^2 E for a stiffness of 0, 1/3, 1; lines on both: Q from %s" % (
            list(one.values()), two)


def K6():
    """push over density w at rest: at Q = 1 it is -1/3 for any weights; a holder with p = w rho: 4q^2(n-1)(n-2) < 8"""
    rng, bad, wrong = np.random.default_rng(6), 0, 0
    for _ in range(500):
        M1, M2 = rng.uniform(.1, 1.85, 2)
        Q = 1 if MUT != "K6" else .9
        q = [math.sqrt(fq(1, M, Q)) for M in (M1, M2)]
        d = sum((2 * M - 4 * Q) / 2 / x for M, x in zip((M1, M2), q))
        w = -1 - (d - sum(q)) / 3 / sum(q)
        bad = max(bad, abs(w + 1 / 3))
        w, g = rng.uniform(-.6, 1), rng.uniform(.05, .95)
        n = 2 + 3 * w
        Q2, M = 1 + (n - 1) * g * g, 2 + (n - 2) * g * g
        lhs = 8 - 4 * g * g * (n - 1) * (n - 2)
        if abs(lhs) > .05:
            wrong += (steady(M, M, Q2, Q2, w) > 0) != (lhs > 0)
    return bad < 1e-9 and wrong == 0, "w = -1/3 at Q = 1 (miss %.0e); the steady rule of FIELDS: %d wrong of 500" % (
        bad, wrong)


def K7():
    """n's gravity turned, g times ours: nothing at the throat, any README, steady round; but what ours at 0 means"""
    bad, rng = 0, np.random.default_rng(7)
    for _ in range(200):
        g, a, M1 = rng.uniform(1.1, 6), rng.uniform(.5, 2), rng.uniform(0, .3)
        Q = 1 - 1 / g if MUT != "K7" else 1 - .8 / g
        c1, c2 = Q * a**4, -g * Q * a**4
        m2 = (2 * a * a * (g * g - 1) - g * g * M1) / g                   # weight at n; it pulls as -g m2
        V = lambda r: (fq(r, -g * m2, c2) - g * g * fq(r, M1, c1)) / (1 - g * g)
        h = 1e-4
        bow = (V(a + h) - 2 * V(a) + V(a - h)) / h**2
        bad = max(bad, abs(V(a)), abs((V(a + h) - V(a - h)) / 2 / h), abs(bow / 8 * a * a - 1))
    g, Q = 2, .5
    before, after = (0, 3), (1, 1)
    ok = all(abs(g * g * M + g * m - 2 * (g * g - 1)) < 1e-12 for M, m in (before, after))
    inside = before[0] - Q
    return bad < 1e-5 and ok and inside == -.5, "at rest, steady with V'' = 8/a^2, weights 0, 3 then 1, 1 at g = 2 " \
        "(miss %.0e); but ours at 0 with lines of Q a^2 = 1/2 E outside is %.1f E inside our sphere before a cut" % (
            bad, inside)


def K8():
    """ordinary matter in each sphere: M at least Q a^2; no gate above 1; and no face outside: the sum's true top"""
    k = 2
    least = 1 / math.sqrt(1 - 1 / k**2)
    rng, top, low = np.random.default_rng(8), {}, 0
    for Q in (.5, 1.0, 1.1, 1.6):
        M = np.linspace(0, 2.7, 27001)
        r = np.linspace(1, 6, 2000)[:, None]
        ok = np.all(1 - M / r**2 + Q / r**4 > 0, axis=0) if MUT != "K8" else 1 - M + Q > 0
        top[Q] = float(M[ok].max())
    gate = max(math.sqrt(fq(1, Q * rng.uniform(1, 1.5), Q)) for Q in rng.uniform(0, 1.6, 500))
    want = {Q: (1 + Q if Q <= 1 else 2 * math.sqrt(Q)) for Q in top}
    ok = abs(least - 1.1547) < 1e-4 and all(abs(top[Q] - want[Q]) < 2e-3 for Q in top) and gate <= 1
    claim = .69 - 1.1 * .99**2
    return ok, "least width for colours within 2: %.3f; claim C has %.2f E inside our sphere; most a side can weigh " \
        "with no face: %s (the page's 1 + Q: %s)" % (least, claim, {q: round(v, 3) for q, v in top.items()},
                                                     {q: 1 + q for q in top})


def K9():
    """a charge with no rest mass on endless lines, two skies, a cold throat with the gate g: int (f'/f)^2/48 pi"""
    out = {}
    for g in (.1, .01, .001):
        f = lambda r: (1 - 1 / r**2)**2 + g * g / r**2
        d = lambda r: 4 * (1 - 1 / r**2) / r**3 - 2 * g * g / r**3
        half = sum(quad(lambda r: (d(r) / f(r))**2, *lim, limit=400)[0]
                   for lim in ((1, 1 + 3 * g), (1 + 3 * g, 2), (2, np.inf)))
        out[g] = 2 * half / (48 if MUT != "K9" else -48) / math.pi * 12 * g
    return abs(out[.001] - 1) < .02 and min(out.values()) > 0, "above nought, times 12 g: %s" % {
        k: round(v, 3) for k, v in out.items()}


def K10():
    """the large hole with its 15,800 charges: life goes as r^4, 1.2 to 15 s in all; from 2.2e-18 m on"""
    x = 2.2e-18 / RH["large"]
    bits, left = x**3, [t * x**(4 if MUT != "K10" else 3) for t in (1.2, 15.)]
    bare_ = .315 * 2.5e28 * RH["large"] / C * x**4
    # after that the charges on it fall as r^2, so the power stays: twice the time at most
    ok = 1.0e-6 < bits < 1.3e-6 and left[1] < 2e-7 and 6e-5 < bare_ < 7e-5
    return ok, "bits left %.1e; with its charges %.0e to %.0e s left (twice that at most as they thin out); the " \
        "page's %.0e s is the hole without charges" % (bits, *left, bare_)


def glow(V, jmax, deg, bose=True):
    W, eps = np.linspace(.02, 2.6, 65), 1e-5
    x0, X, n = 1 + eps + .5 * math.log(eps / (2 + eps)), 40., 3000
    h, r, rs, F = (X - x0) / n, 1 + eps, [1 + eps], lambda r: 1 - 1 / r**2
    for _ in range(2 * n):
        s = h / 2
        k1 = F(r); k2 = F(r + s / 2 * k1); k3 = F(r + s / 2 * k2); k4 = F(r + s * k3)
        r += s / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        rs.append(r)
    rs, tot = np.array(rs), 0
    for j in range(jmax):
        v = V(rs, j)
        y = np.exp(-1j * W * x0)
        d = -1j * W * y
        for i in range(n):
            A, B, D = v[2 * i] - W**2, v[2 * i + 1] - W**2, v[2 * i + 2] - W**2
            a1, b1 = d, A * y
            a2, b2 = d + h / 2 * b1, B * (y + h / 2 * a1)
            a3, b3 = d + h / 2 * b2, B * (y + h / 2 * a2)
            a4, b4 = d + h * b3, D * (y + h * a3)
            y, d = y + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), d + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        k = np.sqrt(np.maximum(W**2 - v[-1], 1e-9))
        G = 1 / np.abs(.5 * (y + 1j * d / k) * np.sqrt(k / W))**2
        tot += deg(j) * np.trapezoid(W * G / (np.exp(2 * math.pi * W) - (1 if bose else -1)), W)
    return tot


def K11():
    """the glow of a five-dimensional hole: a field on our plane, one in the bulk, a copy that ends on our plane"""
    f, g = lambda r: 1 - 1 / r**2, lambda r: 2 / r**3
    p = glow(lambda r, j: f(r) * (j * (j + 1) / r**2 + g(r) / r), 3, lambda j: 2 * j + 1)
    U = lambda r, j: f(r) * (j * (j + 2) / r**2 + .75 * f(r) / r**2 + 1.5 * g(r) / r)
    whole = glow(U, 3, lambda j: (j + 1)**2) / p
    copy = glow(U, 3, lambda j: (j + 1) * (j + 2) / 2 if MUT != "K11" else (j + 1)**2) / p
    vec = glow(lambda r, j: f(r) * (j + 1) * (j + 2) / r**2, 2, lambda j: 2 * j + 3) / p
    S = lambda r, k: np.sqrt(f(r)) * k / r
    dS = lambda r, k: f(r) * (k * g(r) / (2 * np.sqrt(f(r))) / r - np.sqrt(f(r)) * k / r**2)
    hand = glow(lambda r, j: S(r, j + 1)**2 + dS(r, j + 1), 3, lambda j: 2 * (j + 1), False) / p
    known = 4 + 90 * hand + 24 * vec
    cut = 100 * 6 * copy / (known + .61 + 6 * copy)
    return abs(whole - .394) < .01 and abs(copy - .359) < .01 and 2.0 < cut < 2.25, "a whole field %.3f, a copy %.3f " \
        "of a field on our plane; all known kinds %.0f of them; six copies take %.2f in 100 off the life" % (
            whole, copy, known, cut)


def K12():
    """light on light, a stream that runs in to the mouth: int n sigma dr, both ways of it, to a factor of a few"""
    out = {}
    for k, T in (("small", 1700.), ("large", 5.4e4)):
        gev = HC / 1.602e-10 / RH[k]
        s = 2 * (1.035 * gev)**2
        pair = lambda m: 4 * math.pi / 137.036**2 * max(0, math.log(s / m**2) - 1) / s * 3.894e-32
        sig = (sum(pair(m) for m in (.511e-3, .1057, 1.777)) + 4e-35) * (1 if MUT != "K12" else 100)
        out[k] = 2 * E0 / T * sig / (4 * math.pi * RH[k] * C)
    return .002 < out["small"] < .02 and 5e-6 < out["large"] < 5e-4, "lost for just E: %.0e small, %.0e large (the " \
        "page: 8e-3 and 1e-4)" % (out["small"], out["large"])


def K13():
    """two throats for one README; the push of gravity on an angle; the walls' reach; 336, 300; a strong n's colours"""
    two, one = 2 * .5**(2 / 3), 2**1.5 / 2
    push = {D: math.pi / 2 * math.sqrt((D - 1) / (D - 2))**(1 if MUT != "K13" else -1) for D in (4, 5, 8)}
    D = 8
    bend = (D * D * (D * D - 1) // 12, D * D * (D * D - 1) // 12 - D * (D + 1) // 2)
    reach = math.sqrt((D - 1) * (D - 2) / 2 * 3)
    g = [(X - math.sqrt(2) / X) / (math.sqrt(2) - 1) for X in (2, 10)]
    last = fq(1, 1 + 1, 1)                                  # ordinary matter: ours from 1 E to 2 E at a = Q = 1
    ok = abs(two - 1.26) < .001 and abs(one - 1.414) < .001 and push[5] < push[4] and bend == (336, 300) and abs(
        reach**2 - 63) < 1e-9 and 3 < g[0] < 3.2 and 23 < g[1] < 24 and last == 0
    return ok, "%.2f E; %.2f times the room; S x reach %s, so e^-S is LARGER in five dimensions; %s; " \
        "a = sqrt(%.0f/|L|); g below %.1f or %.0f, ours at 0 before; out of ordinary matter our gate ends at %.0f" % (
            two, one, {k: round(v, 2) for k, v in push.items()}, bend, reach**2, *g, last)


def K14():
    """q = g + pi P/(4 g^2): the least own gate, and the holder's 4q, for the three writes"""
    out = []
    for T in (3.7e25, 2.2e28, 9.3e28):
        g = np.geomspace(1e-11, 1e-7, 400001)
        out.append(4 * float((g + math.pi / T / 4 / g**2).min()))
    rule = [6 * (math.pi / 2 / T)**(1 / 3) for T in (3.7e25, 2.2e28, 9.3e28)]
    if MUT == "K14":
        rule[0] = 1e-13
    own = [6 * (math.pi / 2 * p)**(1 / 3) for p in (1 / 4e28, 13 / 1.8e25)]  # LIGHT's own two ends
    ok = all(abs(a / b - 1) < 1e-3 for a, b in zip(out, rule))
    return ok, "the floor: %s E; for LIGHT's writes %.0e to %.0e E" % (["%.1e" % v for v in out], *own)


def K15():
    """a filling that carries colour and the weak charge: how many of the 12 force fields does it grip?"""
    rng, held = np.random.default_rng(15), []
    herm = lambda n: (lambda m: m + m.conj().T)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    for k in (1, 2):
        P = [rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)) for _ in range(k)]
        rows = []
        for _ in range(40):
            a, b, c = herm(3), herm(2), rng.normal() * (1 if MUT != "K15" else 0)
            a, b = a - np.eye(3) * np.trace(a) / 3, b - np.eye(2) * np.trace(b) / 2
            v = np.concatenate([1j * (a @ p + p @ b.T + c * p) for p in P]).ravel()
            rows.append(np.concatenate([v.real, v.imag]))
        held.append(int(np.linalg.matrix_rank(np.array(rows), tol=1e-8)))
    return held == [10, 12], "one such filling holds %d of 12, two hold %d" % tuple(held)


def K16():
    """a README in superposition that loses a share p of its 4e27 grains: bare, or sent with spares"""
    n, out = 4e27, {}
    for p in (1e-5, 1e-2):
        differ = 1e-9                                                     # two courses unlike in one grain in 1e9
        out[p] = (n * differ * math.log10(1 - p), 1 / (1 - 2 * p) - 1)
    bare_ = max(v[0] for v in out.values()) if MUT != "K16" else 0
    return bare_ < -1e10 and out[1e-2][1] < .021, "bare, even two courses unlike in 1 grain of 1e9 keep 10^%.0e of " \
        "their link; with %.0e to %.2f of spare light, sent as a code, all of it" % (bare_, out[1e-5][1], out[1e-2][1])


def K17():
    """lines on our plane: what lasts a write (b = 1.5) against what the pages ask for"""
    share = {k: 4 / math.pi * RH[k] / ELL[k] * (math.sqrt(1 + 1.5**2) - 1) for k in RH}
    last, cold, loop = {"small": 2.9e9, "large": 1.2e8}, {"small": 1.6e9, "large": 6.2e7}, {
        "small": 1.4e17, "large": 3.6e18}
    if MUT == "K17":
        last = {k: 1e20 for k in last}
    ok = 1e-8 < share["small"] < 2e-8 and 1e-11 < share["large"] < 3e-11 and all(
        last[k] > cold[k] > 32000 and loop[k] > 1e7 * last[k] for k in last)
    return ok, "they carry %.1e and %.1e of the price; a cold throat's plane asks 1.6e9 and 6.2e7, not 3e4; the lanes " \
        "of CELLS ask %.0e and %.0e times what lasts" % (*share.values(), *[loop[k] / last[k] for k in RH])


def K18():
    """201's number, sigma G, for sides unlike by e and a bend term x = alpha/l^2: nought at first order if e = 16x/3"""
    x = 1e-6
    num = lambda e: sum(k * (1 - 4 / 3 * x * k * k) for k in (1, 1 + e)) / sum(
        (1 + 4 * x * k * k) / k for k in (1, 1 + e)) - 1
    e = brentq(num, 0, 1e-4, xtol=1e-18)
    want = 16 / 3 if MUT != "K18" else 1
    ok = abs(e / x - want) < 1e-3
    return ok, "e/x = %.4f: so 201 gives alpha = 0 only if the sides are alike, and like sides only " \
        "if alpha = 0" % (e / x)


def K19():
    """what each ray needs bent outward, in our colours and in theirs: 2a^2 (1 + q2/q1) and 2a^2 (1 + q1/q2)"""
    c, out = 1.1 * .99**4, {}
    for name, a, M1, M2, k in (("plain", 2**.5, 0, 1, 0), ("claim C", .99, .69, 1.71, c)):
        q1, q2 = math.sqrt(fq(a, M1, k)), math.sqrt(fq(a, M2, k))
        jump = 3 * (1 + q2 / q1) / a * (1 if MUT != "K19" else 2)  # the turn of a bundle at the throat
        out[name] = [round(2 * a * a * x, 2) for x in (jump * a / 3, 1 + q1 / q2, 2)]
    ok = out["plain"][:2] == [6.83, 9.66] and out["claim C"][:2] == [2.95, 5.85]
    return ok, "at the start, ours, theirs; half way: %s (CELLS has 8 and 4 for all of it)" % out


CHECKS = [K1, K2, K3, K4, K5, K6, K7, K8, K9, K10, K11, K12, K13, K14, K15, K16, K17, K18, K19]


def main():
    global MUT
    t0, good = time.time(), True
    for k in CHECKS:
        ok, say = k()
        good &= bool(ok)
        print("%-4s %s  %s" % (k.__name__, "PASS" if ok else "FAIL", say))
    if "--selftest" in sys.argv:
        caught = 0
        for k in CHECKS:
            MUT = k.__name__
            ok = k()[0]
            caught += not ok
            if ok:
                print("NOT CAUGHT", MUT)
        MUT = None
        good &= caught == len(CHECKS)
        print("mutants caught: %d of %d" % (caught, len(CHECKS)))
    print("%s, %.0f s" % ("all good" if good else "NOT good", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
