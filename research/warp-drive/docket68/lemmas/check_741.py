#!/usr/bin/env python3
"""check_741.py -- item 741, the independent second hand.  Own code and own routes; no script of the record is imported.

Page: CHECK-741.md.  Units: G5 = c = 1, the README's size r_h = 1, a clock is r_h/c, E = 3 pi/8 (five dimensions).
Shapes: ds2 = -F dv2 + 2 dv dx + R2 dOmega_3.  v = const is the README's ray, x falls along it.  "8 pi" units: 8 pi G T.
Routes that differ from ours: Einstein's tensor from the whole metric in two sets of null coordinates (K1, K2, K4, K5);
the sheet doubled along its sides, for the count (K7); corners made round and summed by the constraint (K9); an optical
index in place of the two potentials (K15); a run on a grid of light rays for the tones (K16); small swings of a round
orbit (K17); a line moved off into the complex plane for the light turned back (K18).
computed: all that the checks print.  estimate: K3's third column, K19, K20's glow.  assumed: round, Einstein's law, and
in K23 the mean rule of WAYS-741 (the throat's depth is the mean of the two pulls).  K19: every lane is given the hill of
l = 1, which is too kind.  READ in the record, not checked: E, N, r_h, the write's 4e25 to 9e28 clocks, the 13 cells'
places, 2 ((2w + 1)^2 - 1) lanes on our plane at colour w.  recalled: the plain hole's tone.
Run: python3 check_741.py [--selftest]     (--selftest: every check, and one mutant of each that must fail; some 10 s)
"""

import itertools
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

WRITE = (4e25, 9e28)
NB = 2.5e28
ERH = 4.14e27  # E r_h/(hbar c)
p, q, th, ph, ps = sp.symbols("p q theta phi psi", real=True)
s0, X = sp.symbols("s x", positive=True)
MEMO = {}


def einstein(g2, R, X2):
    """G_ab (the 2 x 2 part) of g2 + R2 dOmega_3, from the whole metric in five dimensions"""
    Y = list(X2) + [th, ph, ps]
    g = sp.zeros(5)
    g[:2, :2] = g2
    g[2, 2] = R**2
    g[3, 3] = R**2 * sp.sin(th) ** 2
    g[4, 4] = g[3, 3] * sp.sin(ph) ** 2
    gi = g.inv()
    C = [
        [
            [
                sum(
                    gi[i, m] * (sp.diff(g[m, j], Y[k]) + sp.diff(g[m, k], Y[j]) - sp.diff(g[j, k], Y[m]))
                    for m in range(5)
                )
                / 2
                for k in range(5)
            ]
            for j in range(5)
        ]
        for i in range(5)
    ]

    def ric(j, k):
        return sp.simplify(
            sum(
                sp.diff(C[i][j][k], Y[i])
                - sp.diff(C[i][j][i], Y[k])
                + sum(C[i][i][m] * C[m][j][k] - C[i][k][m] * C[m][j][i] for m in range(5))
                for i in range(5)
            )
        )

    r = [[ric(j, k) if k >= j else 0 for k in range(5)] for j in range(5)]
    tr = sp.simplify(sum(gi[j, k] * (r[j][k] if k >= j else r[k][j]) for j in range(5) for k in range(5)))
    return [[sp.simplify(r[min(j, k)][max(j, k)] - g[j, k] * tr / 2) for k in range(2)] for j in range(2)]


def general():
    if "vx" not in MEMO:
        F, R = sp.Function("F")(p, q), sp.Function("R")(p, q)  # p = v, q = x
        MEMO["vx"] = (F, R, einstein(sp.Matrix([[-F, 1], [1, 0]]), R, (p, q)))
    return MEMO["vx"]


def put(e, F0, R0):
    F, R, _ = general()
    return sp.simplify(e.subs({F: F0, R: R0}).doit())


def throat(F0, R0):
    """at x = 0: 8 pi times density, pull and flow for one who sits at the throat; and the two null parts"""
    _, _, G = general()
    f = F0.subs(q, 0)
    xx, vx, vv = (put(G[j][k], F0, R0).subs(q, 0).doit() for j, k in ((1, 1), (0, 1), (0, 0)))
    NN = sp.simplify(vv + f * vx + f**2 / 4 * xx)
    trace = sp.simplify(2 * vx + f * xx)
    return sp.simplify(xx), NN, trace


def k1(mut):
    A, R = sp.Function("A")(p, q), sp.Function("R")(p, q)
    G = einstein(sp.Matrix([[0, -A / 2], [-A / 2, 0]]), R, (p, q))
    w, e, d = sp.symbols("w e d")
    a, Rm = sp.symbols("a Rm", positive=True)  # the tube runs along d_p + w d_q

    def at(z):
        z = z.subs({sp.diff(R, p, 2): -w * d + (e if mut else 0), sp.diff(R, q, 2): -d / w, sp.diff(R, p, q): d})
        return z.subs({sp.diff(R, p): 0, sp.diff(R, q): 0}).subs(R, a)

    flow = sp.simplify(at(G[0][0]) - w**2 * at(G[1][1]))  # T(along, across), sizes off
    each = sp.simplify(at(G[0][0]) + w**2 * at(G[1][1]))
    return (
        flow == 0 and each != 0,
        "a tube of steady least spheres has dR = 0 on it, so flow with the ray less flow "
        "against it = %s, any clocks, any holder; each part alone needn't be nought" % flow,
    )


def k2(mut):
    s = sp.Function("s")(p)
    m = sp.symbols("m", positive=True)
    xx, NN, tr = throat(1 - m / (q**2 + s**2), sp.sqrt(q**2 + s**2))
    f = 1 - m / s**2
    w = sp.simplify(NN + 3 * sp.diff(s, p, 2) / s + (3 if not mut else 2) * f**2 / (4 * s**2))
    return (
        w == 0 and sp.simplify(tr - (3 * f - 6) / s**2) == 0,
        "at the throat 8 pi T_NN = -3 s''/s - "
        "3 F0^2/(4 s2), and F0 = 2 - (s2/3)(density - pull): F0 is the holder's, light with no trace can't touch it",
    )


def shut(flow, hold, kick=0.0):
    F0 = {"follows": lambda a: 0.0, "weight stays": lambda a: 1 - 1 / a**2}[hold]
    end = lambda t, y: y[0] - 1e-3
    end.terminal = True
    r = solve_ivp(
        lambda t, y: [y[1], -flow / (2 * y[0] ** 2) - F0(y[0]) ** 2 / (4 * y[0])],
        (0, 1e9),
        [1, -kick / 2],
        events=end,
        rtol=1e-10,
        atol=1e-14,
        method="DOP853",
    )
    return r.t[-1]


def k3(mut):
    a, b, one = (
        shut(1e-8, "follows"),
        shut(1e-12, "weight stays"),
        [shut(0, h, 1.0) for h in ("follows", "weight stays")],
    )
    c1, c2 = a / 1e4, b / (1e3 if not mut else 1e6)
    ok = (
        abs(c1 - math.pi / 2) < 1e-3 and abs(c2 - 4.10) < 0.02 and abs(one[0] - 2) < 0.01 and abs(one[1] - 1.03) < 0.01
    )
    return (
        ok,
        "light W = E in T clocks: shut after %.3f sqrt(T) = %.1e to %.1e IF the holder follows the throat "
        "down; if the weight at the throat stays and it doesn't: %.2f T^(1/4) = %.0e to %.0e.  At once: %.2f or %.2f"
        % (c1, *(c1 * math.sqrt(t) for t in WRITE), c2, *(c2 * t**0.25 for t in WRITE), *one),
    )


def k4(mut):
    s = sp.Function("s")(p)
    xx, NN, tr = throat(sp.Integer(1), sp.sqrt(q**2 + s**2))
    b = sp.diff(s, p, 2) / s
    plus = sp.simplify(xx / 4 * 2 + 2 * NN)
    rho = sp.simplify((plus - tr) / 2)
    pull = sp.simplify((plus + tr) / 2)
    ok = sp.simplify(rho + 3 * b) == 0 and sp.simplify(pull + 3 * b + 3 / s**2) == 0
    # both kinds of light spread between x = -2 s s' and the throat; yet light passes both ways
    sp1 = 0.2 if not mut else 0.0
    S = lambda v: 0.1 + sp1 * v
    x = np.linspace(-0.4, 0.4, 8001)
    v = 2.0
    down, up = -x, S(v) * sp1 + x / 2
    layer = x[(down > 1e-9) & (up > 1e-9)]
    ok &= len(layer) > 0 and abs(layer.min() + 2 * S(v) * sp1) < 1e-3
    return (
        ok,
        "while it widens, no weight on: density -3s''/s, pull -3/s2 - 3s''/s, finite for s > 0.  No face, "
        "but a layer from x = %.2f to 0 where all light spreads: 'nothing trapped' isn't so there"
        % (layer.min() if len(layer) else 0),
    )


def k5(mut):
    m = sp.Function("m")(p)
    r = sp.sqrt(q**2 + 1)
    _, _, G = general()
    F0 = 1 - m / r**2
    NN = put(G[0][0] + F0 * G[0][1] + F0**2 / 4 * G[1][1], F0, r)
    part = sp.simplify(NN.coeff(sp.diff(m, p)) if NN.is_Add else sp.expand(NN).coeff(sp.diff(m, p)))
    amount = sp.simplify(part / (8 * sp.pi) * 2 * sp.pi**2 * r**3 / (3 * sp.pi / 8))  # through a sphere, in E
    net = [sp.limit(amount, q, z) for z in (sp.oo, 0, -sp.oo)]
    holder = [z - 1 for z in net]
    ok = net == [1, 0, -1] and holder == ([0, -1, -2] if not mut else [0, -1, 0])
    before, after = (throat(1 - w / r**2, r) for w in (sp.Integer(0), sp.Integer(1)))
    skin = lambda t, f: sp.simplify((t[0] * f / 1 + 0 - t[2]) / 2)  # still: density + pull = F0 T_xx
    ok &= skin(before, 1) == 0 and skin(after, 0) == 3
    return (
        ok,
        "a front that brings pull E on both sides carries %s E (far 1, throat, far n).  With the README's own "
        "+E in it the holder's part is %s E.  And the density at the throat has to leap from 0 to 3" % (net, holder),
    )


def k6(mut):
    keep = 1.0 if not mut else 0.8  # the weight keeps step with the size: m = s2

    def ray(m, x0=-3.0):  # light from side n, aimed at us
        size = lambda v: min(1.0, 0.1 + 0.02 * max(v, 0))
        r = solve_ivp(
            lambda v, y: [(1 - m(v, size(v)) / (y[0] ** 2 + size(v) ** 2)) / 2],
            (0, 3000),
            [x0],
            rtol=1e-9,
            atol=1e-12,
            max_step=5,
        )
        return r.y[0, -1]

    step = ray(lambda v, s: keep * s * s)
    bit = ray(lambda v, s: min(v / 3000, 1.0) if s >= 1 else 0.0)
    return (
        -0.1 < step < 0 and bit > 1,
        "weight in step with the size, m = s2, from thin to full: one cold face at "
        "every size, nothing comes back (x = %.4f).  Weight brought by the light bit by bit: open till the last bit "
        "(x = %.0f)" % (step, bit),
    )


def k7(mut):
    # double the sheet along its sides: the arrow then crosses every edge, so 2 chi(sheet) = number of sides
    lines, rings = set(), set()
    for g, c, h in itertools.product(range(3), range(3), range(1, 4)):
        if g and c:
            continue
        chi = 2 - 2 * g - c - h + (1 if mut else 0)
        for on in itertools.combinations_with_replacement(range(0, 4), h):  # pairs of lines (in, out) per edge
            if 2 * chi == 2 * sum(on):
                (lines if sum(on) else rings).add((g, c, h, on))
    ok = lines == {(0, 0, 1, (1,))} and rings == {(0, 0, 2, (0, 0)), (0, 1, 1, (0,))}
    return (
        ok,
        "own count: a smooth sheet with lines is a disc, one in and one out.  Left out by the page: closed "
        "rings can meet and vanish, or end alone, if time may close on itself.  No throat comes of it",
    )


def k8(mut):
    ends = lambda b1, bn: (("us", "out"), (b1, b1 + "1"), ("n", "out"), (bn, bn + "n"))
    out = {}
    for b1, bn in itertools.product(("mid", "far"), repeat=2):
        e = ends(b1, bn)
        rest = (e[1][0], e[3][0])
        out[(b1, bn)] = "closed" if rest == ("mid", "mid") else "open"
    # Euler numbers, for places in one bulk: no single middle, so only the count is left
    sph = lambda n: 1 + (-1) ** n
    S4, ring = sph(4), sph(3) * sph(1)
    left = S4 if not mut else 0
    ok = out[("mid", "mid")] == "closed" and list(out.values()).count("open") == 3 and S4 != ring and S4 == ring + left
    return (
        ok,
        "outside to outside leaves a closed piece only if each space has a middle; behind a hole's bridge it "
        "leaves an open one.  Two places in one bulk: the count allows a smooth way only with a closed piece over "
        "(%d = %d + %d) and time closed on itself" % (S4, ring, left),
    )


def k9(mut):
    def skin(sign, w):  # a corner of width w, summed by the constraint
        R = lambda l: 1 + sign * w * (math.log(math.cosh(l / w)))
        d = lambda l: sign * math.tanh(l / w)
        dd = lambda l: sign / (w * math.cosh(l / w) ** 2)
        rho = lambda l: (-6 * dd(l) / R(l) + 6 * (1 - d(l) ** 2) / R(l) ** 2) / 16 / math.pi
        return quad(lambda l: rho(l) * 2 * math.pi**2 * R(l) ** 3, -30 * w, 30 * w, limit=200)[0] / (3 * math.pi / 8)

    t, c = skin(1, 1e-4), skin(-1, 1e-4)
    n = 2 if not mut else 1
    fall = lambda t_, y: [y[1], -n * (1 + y[1] ** 2) / y[0], math.sqrt(1 + y[1] ** 2)]
    hit = lambda t_, y: y[0] - 1e-4
    hit.terminal = True
    r = solve_ivp(fall, (0, 5), [1, 0, 0], events=hit, rtol=1e-9, atol=1e-11)
    own, mid = r.t[-1], r.y[2, -1]
    # cut by light: two inward rays at the skin, each closing at 1, set at rest to each other times a boost lam
    lam = np.array([0.01, 1, 100])
    M = 1 + lam
    cut = np.sqrt(M) - np.sqrt(M - 1)
    ok = abs(t + 4) < 2e-3 and abs(c - 4) < 2e-3 and abs(own - 0.599) < 1e-3 and abs(mid - 1.311) < 2e-3
    ok &= abs(cut[1] - 0.4142) < 1e-4 and all(cut < 1)
    return (
        ok,
        "%.3f E and +%.3f E; dust %.3f clocks by the skin's own time, but %.3f by a clock in the middle of either "
        "ball; cut by light %.3f" % (t, c, own, mid, cut[1]),
    )


def shape(kind):
    """f, R, g_vx as numbers, for BB, TF and a third one"""
    R = lambda x: math.sqrt(x * x + 1)
    return {
        "BB": (lambda x: x * x / (x * x + 1), R, lambda x: 1.0),
        "TF": (lambda x: x * x / (x * x + 1), R, lambda x: math.sqrt(1 - 2 / (3 * (x * x + 1)))),
    }[kind]


def k10(mut):
    d = lambda f, x: (f(x + 1e-4 * (1 + x)) - f(x - 1e-4 * (1 + x))) / (2e-4 * (1 + x))
    out = []
    for k in ("BB", "TF"):
        f, R, g = shape(k)
        mass = lambda x: R(x) ** 2 * (1 - f(x) * (d(R, x) / g(x)) ** 2)
        pull = lambda x: R(x) ** 3 * d(f, x) / 2 / g(x)
        rho = lambda x: 1.5 * d(mass, x) / (R(x) ** 3 * d(R, x))  # 8 pi times the density
        out.append(
            (
                mass(0),
                mass(300),
                abs(pull(0)),
                pull(300),
                rho(1e-3) if not mut else rho(1.0),
                d(f, 0.0),
                min(rho(x) for x in (0.1, 0.5, 1, 3, 10)),
            )
        )
    (a, b, c, e, r, sl, lo), t = out[0], out[1]
    ok = (
        max(
            abs(a - 1),
            abs(b - 2),
            c,
            abs(e - 1),
            abs(r - 3),
            abs(sl),
            abs(t[0] - 1),
            abs(t[1] - 4 / 3),
            t[2],
            abs(t[4] - 3),
        )
        < 5e-3
        and lo > 0 < t[6]
    )
    return (
        ok,
        "held E, far off %.3f and %.3f E; pull %.0e at the face and %.3f E far off; density on the face %.3f and "
        "%.3f over 8 pi" % (b, t[1], c, e, r, t[4]),
    )


def k11(mut):
    c = 0.5
    Rs = (
        sp.sqrt(q**2 + 1),
        (q**4 + 1) ** sp.Rational(1, 4),
        sp.sqrt(q**2 + 1) * (1 + c) / 2 + q * (1 - c) / 2,
    )  # the last: far side's rate c
    one, two = [], []
    for R in Rs:
        w = sp.lambdify(q, sp.diff(R, q, 2))
        ww = sp.lambdify(q, R * sp.diff(R, q, 2))
        one.append(quad(w, -60, 60, points=[0], limit=300)[0])
        two.append(quad(ww, -60, 60, points=[0], limit=300)[0])
    same = two if mut else one
    ok = abs(same[0] - same[1]) < 2e-3 and abs(two[0] - two[1]) > 0.1 and abs(one[2] - 1.5) < 2e-3
    return (
        ok,
        "summed along the ray, R'' is %.3f and %.3f for two shapes; R R'' is %.3f and %.3f, so that isn't fixed. "
        "And 2 needs light to keep its colour: at half the colour it is %.3f" % (*one[:2], *two[:2], one[2]),
    )


def k12(mut):
    rng = np.random.default_rng(3)
    k = 1.0 if not mut else 4.0
    n, h = 400, 0.01
    bad = 0
    worst = 9.0
    f = lambda x: x * x / (x * x + 1)
    for _ in range(n):  # any path slower than light, sideways moves too
        x, v = rng.uniform(-6, 6), rng.uniform(-6, 6)
        w = [v - k * x]
        for _ in range(300):
            side, dv = rng.uniform(0, 0.5), h * rng.choice([1e-3, 0.1, 1.0])
            a = rng.exponential(0.02) if rng.random() < 0.3 else 0
            x, v = x + f(x) * dv / 2 - side * dv - a * h, v + dv
            w.append(v - k * x)
        d = np.diff(w)
        bad += np.any(d <= 0)
        worst = min(worst, d.min() / h)
    return (
        bad == 0,
        "v - x grows along every path not faster than light (%d random ones, the least rate %.1e), so v = x "
        "is met once" % (n, worst),
    )


def k13(mut):
    s2 = lambda sh: math.exp(2 / 3 * math.log1p(-sh))
    miss = 1 / NB
    out = []
    f = lambda x, t: 1 - 1 / (x * x + t)
    for sh in (0.1, 0.5, 0.9):  # sh = share missing; the slope at the face, by numbers
        t = s2(sh)
        xh = brentq(lambda x: f(x, t), 1e-9, 2)
        e = 1e-6
        bb = (f(xh + e, t) - f(xh - e, t)) / (4 * e)
        g = math.sqrt((1 - 2 / 3) / (1 - 0)) if not mut else 1.0
        out.append((bb, math.sqrt(1 - t), bb / g, math.sqrt(3 * (1 - t))))
    k1_ = math.sqrt(-math.expm1(2 / 3 * math.log1p(-miss)))
    ok = all(abs(a - b) < 1e-5 and abs(c - d) < 1e-5 for a, b, c, d in out) and abs(2 / k1_ / 3.87e14 - 1) < 0.01
    return (
        ok,
        "throat^3 : mouth^3 = S : N gives glow sqrt(1-(S/N)^(2/3)) for BB; for TF it is sqrt3 times that.  One bit "
        "short: 2/glow = %.1e clocks (BB), %.1e (TF)" % (2 / k1_, 2 / k1_ / 3**0.5),
    )


HELD = "0000 0001 0100 0101 0102 1110 1111 1112 2010 2110 3020 3021 3022".split()
OURS = (2, 0, 1, 2)


def asked(cells):
    """a cell is asked for if, for each ordered pair of marks, some held cell has no more of one and no less of other"""
    H = set(cells)
    al = [sorted({c[i] for c in H}) for i in range(len(next(iter(H))))]
    k = range(len(al))
    ok = {
        (i, j): {(a, b) for a in al[i] for b in al[j] if any(y[i] >= a and y[j] <= b for y in H)}
        for i in k
        for j in k
        if i != j
    }
    return {x for x in itertools.product(*al) if x not in H and all((x[i], x[j]) in z for (i, j), z in ok.items())}


def k14(mut):
    H = [tuple(map(int, c)) for c in HELD]
    A = asked(H if not mut else H[:-1])
    ren = lambda ps, c: tuple(z[v] for z, v in zip(ps, c))
    yes = N = 0
    for ps in itertools.product(*(itertools.permutations(range(n)) for n in (4, 2, 3, 3))):
        got = ren(ps, OURS) in asked([ren(ps, c) for c in H])
        yes += got
        N += 1
    gap = ((3, 1, 0, 2), (0, 1), (0, 1, 2), (0, 1, 2))
    g = asked([ren(gap, c) for c in H])
    solo = [c for c in H if OURS not in asked([d for d in H if d != c])]
    ok = len(H) == 13 and len(A) == 11 and OURS in A and (yes, N) == (1296, 1728) and ren(gap, OURS) not in g
    text = (
        "13 held, %d asked for, ours among them.  Of %d ways to order the marks %d ask for ours.  With W ordered by "
        "how far throat and mouth differ (as wide 0, narrower 1, wider 2, none 3): %d asked for, ours not.  And it "
        "hangs on one hand-placed cell: %s" % (len(A), N, yes, len(g), solo)
    )
    return ok and solo == [(3, 0, 2, 2)], text


def k15(mut):
    b, z, nu = sp.symbols("b z nu", positive=True)  # g_RR = 1 + nu/R2; even radius r, R = r(1 + nu/4r2)
    ln = (nu / 4 + sp.Rational(1, 2)) / (b**2 + z**2)
    d5 = -sp.integrate(sp.diff(ln, b), (z, -sp.oo, sp.oo))
    five = [sp.simplify(d5 * b**2 / sp.pi).subs(nu, w) for w in (1, 2 if not mut else 1, sp.Rational(4, 3))]

    # the ring's fading: the second bend of f/R2 there, by light's own length, for five shapes
    def fade(f, dr, R0, h=1e-4):
        V = lambda R: f(R) / R**2
        g = lambda R: 1 / dr(R)
        r2 = g(R0) ** 2 * (V(R0 + h) - 2 * V(R0) + V(R0 - h)) / h**2
        return math.sqrt(-r2 / 2 / V(R0))

    f5, f4 = (lambda R: 1 - 1 / R**2), (lambda R: 1 - 2 / R)
    r5, r4 = 2**0.5, 3.0
    T5, S4 = fade(f5, lambda R: 1 / f5(R), r5), fade(f4, lambda R: 1 / f4(R), r4)
    # dr*/dR = sqrt(g_RR/f)
    got = [
        fade(f5, lambda R: f5(R) ** -1.5, r5) / T5,
        fade(f5, lambda R: f5(R) ** -1.5 * math.sqrt(1 - 2 / 3 / R**2), r5) / T5,
        fade(f4, lambda R: f4(R) ** -1.5 * math.sqrt(1 - 1.5 / R), r4) / S4,
    ]
    ok = five == [sp.Rational(3, 4), 1, sp.Rational(5, 6)] and all(
        abs(a - w) < 1e-5 for a, w in zip(got, (0.5**0.5, 0.75**0.5, (2 / 3) ** 0.5))
    )
    return ok, "bending b2/pi r_h2 = %s: 4/3 and 10/9 of the hole's; the ring fades %.3f, %.3f, %.3f as fast" % (
        five,
        *got,
    )


def tone(f, R, g, U, n, l, x0, h=0.05, L=110.0):
    """the lowest tone, from a pulse run on a grid of light rays, and read off by a two-term rule of the samples"""
    N = int(L / h)
    x = np.empty(2 * N + 1)
    x[N] = x0
    for sg in (1, -1):  # the place x at each step of light's own length
        y = x0
        for k in range(1, N + 1):
            for _ in range(5):
                a = sg * h / 5
                k1_ = g(y)
                k2_ = g(y + a * k1_ / 2)
                k3_ = g(y + a * k2_ / 2)
                k4_ = g(y + a * k3_)
                y += a * (k1_ + 2 * k2_ + 2 * k3_ + k4_) / 6
            x[N + sg * k] = y
    V = l * (l + n - 1) * f(x) / R(x) ** 2 + U(x)
    r = np.arange(-N, N + 1) * h
    at = N + int(8 / h)
    rec = []
    old = np.exp(-((r - 8.0) ** 2))
    now = np.exp(-((r + h - 8.0) ** 2))  # moving in
    for _ in range(int(70 / h)):
        two = np.zeros_like(now)
        side = now[2:] + now[:-2]
        two[1:-1] = side - old[1:-1] - h * h / 2 * V[1:-1] * side
        old, now = now, two
        rec.append(now[at])
    return np.array(rec), h


def read(rec, h, lo=30, hi=65, K=6):
    z = rec[int(lo / h) : int(hi / h) : int(round(0.5 / h))]
    M = len(z) - K
    c = np.linalg.lstsq(np.column_stack([z[i : i + M] for i in range(K)]), -z[K:], rcond=1e-10)[0]
    r = np.roots(np.r_[1, c[::-1]]) + 0j
    w = 1j * np.log(r) / 0.5
    amp = np.linalg.lstsq(np.vander(r, M + K, increasing=True).T, z + 0j, rcond=None)[0]
    k = max((i for i in range(K) if w[i].real > 0.2), key=lambda i: abs(amp[i]))
    return w[k].real, -w[k].imag


def k16(mut):
    y = sp.symbols("y")
    out = []
    R5, R4 = sp.sqrt(y**2 + 1), 2 + y**2
    f5 = y**2 / R5**2
    for R, f, g, n in (
        (R5, f5, f5, 3),
        (R5, f5, f5 / sp.sqrt(1 - sp.Rational(2, 3) / R5**2), 3),
        (R4, y**2 / R4, y**2 / (2 * R4 * sp.sqrt(y**2 + sp.Rational(1, 2))), 2),
    ):
        H = R ** sp.Rational(n, 2)
        U = g * sp.diff(g * sp.diff(H, y), y) / H * (0 if mut else 1)
        fn = [sp.lambdify(y, z, "numpy") for z in (f, R, g, U)]
        out.append(read(*tone(*fn[:3], lambda x: fn[3](x) + 0 * x, n, 2, 1.0, h=0.025)))
    want = ((1.4838, 0.2541), (1.4980, 0.3107), (0.4813, 0.0790))
    ok = max(abs(a - b) for o, w in zip(out, want) for a, b in zip(o, w)) < 1e-3
    return (
        ok,
        "run in time, l = 2: BB %.4f - %.4fi, TF %.4f - %.4fi, eq. 17 %.4f - %.4fi, which lasts %.2f of the plain "
        "hole's (.0968, recalled)" % (*out[0], *out[1], *out[2], 0.09676 / out[2][1]),
    )


def k17(mut):
    R, r = sp.symbols("R r", positive=True)
    f = 1 - 2 / R
    e = sp.symbols("e", positive=True)
    ans = []
    for gRR in ((1 - sp.Rational(3, 2) / R) / f**2 if not mut else 1 / f, 1 / f):  # small swings of a round orbit
        L2 = R**3 * sp.diff(f, R) / (2 * f - R * sp.diff(f, R))
        E2 = f * (1 + L2 / R**2)
        W = E2.subs(R, r) / f - L2.subs(R, r) / R**2 - 1
        ww = -sp.diff(W, R, 2).subs(R, r) / (2 * gRR.subs(R, r))
        ratio = sp.simplify(ww * r**4 / L2.subs(R, r))
        ans.append(sp.limit((ratio.subs(r, 1 / e) - 1) / e, e, 0))
    share = sp.Rational(ans[0]) / ans[1]
    # a lamp let fall from rest far off; colour = its own time over the time its light comes in, later and later
    fade = []
    for f_, g_ in (
        (lambda x: x * x / (x * x + 1), lambda x: x * x / (x * x + 1)),
        (lambda x: x * x / (x * x + 1), lambda x: x * x / (x * x + 1) / math.sqrt(1 - 2 / 3 / (x * x + 1))),
        (lambda x: x * x / (x * x + 2), lambda x: x * x / (2 * (x * x + 2) * math.sqrt(x * x + 0.5))),
    ):
        # y = (own time, coming-in time), run down in ln x
        def rhs(z, y, f_=f_, g_=g_):
            x = math.exp(z)
            f0 = f_(x)
            fall = math.sqrt(1 - f0) / f0 * g_(x)
            return [x / fall, x / fall * (1 + math.sqrt(1 - f0)) / f0]

        s = solve_ivp(
            rhs, (math.log(3.0), math.log(1e-4)), [0, 0], rtol=1e-10, atol=1e-12, dense_output=True, method="LSODA"
        )
        a, b = s.sol(math.log(2e-4)), s.sol(math.log(1e-4))
        fade.append((b[0] - a[0]) / (b[1] - a[1]) * a[1] * b[1])
    ok = share == sp.Rational(13, 12) and all(abs(abs(a) / w - 1) < 0.01 for a, w in zip(fade, (2, 2 / 3, 8)))
    return (
        ok,
        "orbits turn %s of Einstein's; a dropped lamp's colour times t2: %.3f (BB), %.3f (TF), %.3f (eq. 17)"
        % (share, *map(abs, fade)),
    )


def back(w, c=-1.5, S=250.0, h=0.025):
    """light on our plane, l = 1, at the hill 2/(s2 + 4): the share turned back (path moved off by c)"""
    s = np.arange(-S, S + h / 2, h) + 1j * c
    w = np.asarray(w, float)
    wv = lambda z, g: np.exp(g * 1j * w * z) * (1 + g * 1j / (w * z))
    C = 1 + h * h / 12 * (w[None, :] ** 2 - (2 / (s * s + 4))[:, None])
    a, b = wv(s[0], -1), wv(s[1], -1)
    for i in range(1, len(s) - 1):
        a, b = b, ((12 - 10 * C[i]) * b - C[i - 1] * a) / C[i + 1]
    A, B, D, F = wv(s[-2], -1), wv(s[-2], 1), wv(s[-1], -1), wv(s[-1], 1)
    det = A * F - B * D
    I, O = (a * F - B * b) / det, (A * b - D * a) / det
    return 1 / abs(I) ** 2, abs(O / I) ** 2


def k18(mut):
    w = np.array([1.0, 2.0, 3.0, 4.0, 7.0, 7.4])
    T, R = back(w)
    slope = math.log(R[5] / R[4]) / 0.4
    n = ERH / w * R
    want = 8 if not mut else 4
    ok = max(abs(T[:2] + R[:2] - 1)) < 1e-5 and abs(-slope - want) < 0.5 and n[4] > 1 > n[5]
    return (
        ok,
        "turned back %.1e, %.1e, %.1e at 1, 2, 3 c/r_h: e^(-8w); of E's worth %.0f quanta at 7.0, %.2f at 7.4"
        % (*R[:3], n[4], n[5]),
    )


def k19(mut):
    # past the white face, slope d taken off by light that hugs it: R'' = R/(1 + x2)^2, R(0) = 1, R'(0) = -d
    end = lambda d: solve_ivp(lambda x, y: [y[1], y[0] / (1 + x * x) ** 2], (0, 4000), [1, -d], rtol=1e-9).y[1, -1]
    d0 = brentq(end, 0.3, 1.2)
    one = lambda eps: math.sqrt(4 * d0 / eps)  # d = eps v2/4E
    t1 = one(7.4 / ERH)
    w = np.linspace(0.05, 14, 700)
    T, R = back(w, h=0.05)
    need = NB * math.log(2) / ERH

    def least(time):  # colours above wc, all lanes on our plane, N bits in E
        def lt(wc):
            b = brentq(lambda b: b + 1 / (wc + 1 / b) - need, 1e-3, 60)
            return 2 * math.pi * ERH / (wc + 1 / b) * b * math.exp(b * wc), b

        wc = 7.4 if mut else brentq(lambda z: math.log(lt(z)[0] / time / (2 * ((2 * z + 1) ** 2 - 1))), 0.3, 12)
        g = w * np.exp(-lt(wc)[1] * (w - wc)) * (w > wc)
        return wc, (g * T * R).sum() / (g * T).sum()

    wc, sh = least(WRITE[1])
    t2 = (12 * d0 * WRITE[1] / sh) ** (1 / 3)
    ok = abs(d0 - 2 / math.pi) < 1e-3 and 3e13 < t1 < 5e13 and 1e10 < t2 < 1e11 and t2 < t1 / 300
    return (
        ok,
        "one quantum of 7.4 c/r_h turned back ends the white face after %.1e clocks.  But at W = E, in the longest "
        "write, colours start at %.2f, %.1f%% is turned back, and it ends after %.0e" % (t1, wc, 100 * sh, t2),
    )


def k20(mut):
    s2, m = 0.81, 1.0 if not mut else 0.81
    f = lambda x: 1 - m / (x * x + s2)
    x = np.linspace(-1.5, 1.5, 60001)
    F = f(x)
    sg = np.flatnonzero(np.diff(np.sign(F)))
    faces = x[sg]
    down, up = -x, F * x / 2
    inner = F < -1e-9
    shrink = x[inner & (down < 0) & (up < 0)]
    grow = x[inner & (down > 0) & (up > 0)]
    ok = len(faces) == 2 and len(shrink) > 0 and len(grow) > 0 and shrink.min() >= 0 >= grow.max()
    left = []
    for power in (2, 4):  # our face glows as slope^power times its size
        r = solve_ivp(
            lambda t, y: [-((max(y[0] - s2, 0) / y[0] ** 2) ** (power / 2)) * y[0]],
            (0, 1e6),
            [1.0],
            method="LSODA",
            rtol=1e-9,
            atol=1e-14,
        )
        left.append(r.y[0, -1])
    ok &= all(z >= s2 - 1e-6 for z in left) and left[0] < s2 + 1e-3
    return (
        ok,
        "throat at 0.9 with the weight kept: two faces at x = +-%.3f, both of the README's size, glow %.3f; black-"
        "going inside ours, white-going inside theirs.  As our face glows its weight stops at %.3f, %.3f E: "
        "the throat's "
        "own %.2f, and the glow stops too.  It is gone only if the throat goes to nought"
        % (abs(faces).max() if len(faces) else 0, math.sqrt(max(m - s2, 0)), *left, s2),
    )


def k21(mut):
    # sheets in a flat space with one way more (z).  Before: z2 = u(r)^2 + g2 t2, two sheets; after: z2 = u^2 - b2 t2.
    # u = r: they meet at a point.  u = r2 - 1: they meet on a whole sphere of full size, and the inner parts close off.
    b, g = (0.8 if not mut else 2.2), 0.3
    worst = {"point": 9.0, "sphere": 9.0}
    for kind, u, du in (("point", lambda r: r, lambda r: 1.0), ("sphere", lambda r: r * r - 1, lambda r: 2 * r)):
        for t in (-0.5, -0.01, 0.01, 0.2):
            for r in np.linspace(0.0, 3, 6001):
                z2 = u(r) ** 2 + (g * g if t < 0 else -b * b) * t * t
                if z2 >= 0:  # above 0: the sheet moves slower than light there
                    lean = z2 + (u(r) * du(r)) ** 2 - (g if t < 0 else b) ** 4 * t * t
                    worst[kind] = min(worst[kind], lean / t**2)
    return min(worst.values()) > 0, (
        "two sheets in one flat bulk can meet at a point, or on a whole sphere at once, and be one joined sheet after "
        "it, slower than light all along (least %.2f, %.2f).  The bulk has no bad place at all; only the sheet's own "
        "space has" % (worst["point"], worst["sphere"])
    )


def k22(mut):
    F = lambda v, x: 1 - (1.0 if v > (0 if not mut else 1e9) else 0.0) / (x * x + 1)
    go = lambda x0: solve_ivp(lambda v, y: [F(v, y[0]) / 2], (-10, 400), [x0], rtol=1e-9, atol=1e-11, max_step=0.5).y[
        0, -1
    ]
    lost, thru = go(-5.05), go(-4.9)
    return (
        lost < 0 < thru,
        "the last light of side n that gets through is on a sphere of %.1f r_h ten clocks before the "
        "weight comes on: by last rays the one-way surface is older and wider than the face the page dates"
        % math.hypot(5, 1),
    )


def k23(mut):
    x = np.linspace(-20, 20, 4000001)
    g = x**3 / (x * x + 0.49) ** 1.5
    deep = lambda us, n: 1 - ((us + n) / 2 if not mut else max(us, n))  # F at the throat, size 1
    a = [deep(0, 1), deep(1, 0)]
    b = [deep(0, 2), deep(1, 1)]
    c = [deep(1, 1), deep(2, 0)]
    F = 1 - (1 + g) / (x * x + 0.81)
    i = np.flatnonzero(np.diff(np.sign(F)))
    R = np.sqrt(x[i] ** 2 + 0.81)
    k = abs(F[i + 1] - F[i]) / (x[1] - x[0]) / 2
    far = 2 * math.asinh(math.sqrt(24 * math.pi * ERH))
    ok = a == [0.5, 0.5] and b == [0, 0] and c == [0, 0] and len(R) == 2 and R[0] < R[1] and k[0] > k[1]
    return (
        ok,
        "pulls (ours, n's) before and after W = E: (0, E) to (E, 0), F = %.1f at the throat, no face ever; (0, 2E) "
        "to (E, E), a face already before; (E, E) to (2E, 0), a face if ours pulls E before the light goes in.  Then at "
        "throat 0.9: our face %.2f r_h, glow %.2f; n's %.2f r_h, glow %.2f, which lasts %.0f clocks"
        % (a[0], R[1], k[1], R[0], k[0], far / k[0]),
    )


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22, k23]


def main():
    test = "--selftest" in sys.argv
    good = caught = 0
    for f in CHECKS:
        ok, text = f(False)
        good += bool(ok)
        print("%-4s %s  %s" % (f.__name__.upper(), "PASS" if ok else "FAIL", text))
        if test:
            c = not f(True)[0]
            caught += c
            print("       mutant %s" % ("fails, as it must" if c else "PASSES (bad)"))
    print("checks: %d/%d%s" % (good, len(CHECKS), "; mutants caught: %d/%d" % (caught, len(CHECKS)) if test else ""))
    return 0 if good == len(CHECKS) and (not test or caught == len(CHECKS)) else 1


if __name__ == "__main__":
    sys.exit(main())
