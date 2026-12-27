#!/usr/bin/env python3
"""check_near_793.py: second reader's sums for NEAR-793.md (items 793, 794).  Own derivation and code, nothing imported
from the record or from near_793.py.  stdlib, numpy, scipy.

Units: the hole's radius c = 1, light speed 1, hbar = 1; K = 8 pi G5; E = 3 pi/(8 G5).  Outside of the hole by a ruler x
from the face: size r = sqrt(1 + x^2), clocks N = x/r.  A seam sits at the height h; its pace is N(h).
  exact:    C1 time; C2 the seam's bill; C3 when a seam runs off; C4 the kick of light on a seam; C5 the shove;
            C8 (sum of sources); C11 (light straight in and out); C12 heat x bits; C13 clocks and films
  computed: C6, C7 (one kind), C8, C9, C10, C14, C15
  READ:     c = 1.52e9 l5; writes 3.7e25, 2.2e28, 9.3e28 clocks; E = 4.1e27 (0.6 a quantum); sizes 8.5e-18, 2.1e-16 m;
            ell 0.667e-9, 10.607e-6 m; the planes' draw 2.4 s c^2; the skin's L = 1.2 to 16 l5
  assumed:  Einstein's law in the bulk, round shapes, a thin sheet; the ground motion of free fields next to a face
Closed here and not touched: states kept quiet by hand, coupled sides, how anything is read.
Run: --selftest, --mutants, or nothing (both).
"""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp

PI = math.pi
L5 = 1 / 1.52e9
G = L5**3
K = 8 * PI * G
E = 3 * PI / (8 * G)
OM = 0.6
NQ = E / OM
WR = (3.7e25, 2.2e28, 9.3e28)
SIZES = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
Z3, Z5 = 1.2020569031595942, 1.0369277551433699


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b))


def N(x):
    return x / math.sqrt(1 + x * x)


# ------------------------------------------------------------------------------------------------------------- 1
def c1(mut=False):
    """the time, in closed form by the ruler"""
    F = lambda x: math.sqrt(1 + x * x) - math.asinh(1 / x)              # its slope is 1/N(x): clocks for each length
    slope = max(abs((F(x * 1.0001) - F(x * 0.9999)) / (2e-4 * x) * N(x) - 1) for x in (1e-3, 0.3, 4.0))
    h, X = L5, 1e6
    law = 2 * math.log(2 / N(h)) - (2 if not mut else 0)
    both = 2 * (F(X) - F(h)) - 2 * math.sqrt(1 + X * X)
    x2 = math.sqrt(3)                                                    # r = 2
    return slope < 1e-6 and abs(both - law) < 1e-5, \
        "beyond the bare way %.2f clocks at one l5 (law %.2f), from 2c to 2c %.1f; at 762 and 1908 l5: %.1f, %.1f" \
        % (both, law, 2 * (F(x2) - F(h)), 2 * (F(x2) - F(762 * L5)), 2 * (F(x2) - F(1908 * L5)))


# ------------------------------------------------------------------------------------------------------------- 2
def bend(r, r1, r2, n, n1, n2):
    """Einstein's tensor for -n^2 dt^2 + dx^2 + r^2 (three-sphere): along time (as a density), along x, sideways"""
    d = 3 * ((1 - r1 * r1) / r**2 - r2 / r)
    x = 3 * ((r1 * r1 - 1) / r**2 + n1 * r1 / (n * r))
    s = n2 / n + 2 * n1 * r1 / (n * r) + 2 * r2 / r + (r1 * r1 - 1) / r**2
    return d, x, s


def c2(mut=False):
    """the seam's bill, by rounding the kink off and adding up the bend across it"""
    y = 0.7                                                              # tests: empty outside; the smooth bulk
    r = math.sqrt(1 + y * y)
    emp = bend(r, y / r, 1 / r**3, y / r, 1 / r**3, -3 * y / r**5)
    c, s = math.cosh(y), math.sinh(y)
    ads = bend(s, c, s, c, s, c)
    ok0 = max(map(abs, emp)) < 1e-12 and near(ads[0], -6, 1e-9) and near(ads[1], 6, 1e-9) and near(ads[2], 6, 1e-9)
    out = []
    for h in (3e-2, 1e-2, 3e-3):
        w = h * 1e-3

        def parts(z):
            q = math.sqrt(z * z + w * w)
            u, u1, u2 = h - w + q, z / q, w * w / q**3
            rr = math.sqrt(1 + u * u)
            ra, rb = u / rr, 1 / rr**3
            na, nb = 1 / rr**3, -3 * u / rr**5
            return bend(rr, ra * u1, rb * u1**2 + ra * u2, u / rr, na * u1, nb * u1**2 + na * u2)

        cut = [-300 * w, -20 * w, 0, 20 * w, 300 * w]
        I = [sum(quad(lambda z: parts(z)[i], a, b, limit=300)[0] for a, b in zip(cut, cut[1:])) for i in (0, 2)]
        a = math.sqrt(1 + h * h)
        area = 2 * PI**2 * a**3 / (8 * PI) / (3 * PI / 8)                # G5 drops out: in units of E
        out.append((I[0] * area / N(h), I[1] * area * N(h), I[1] * h / 2))
    own, push, half = out[-1]
    want = -4 if not mut else 4
    ok = ok0 and near(own, want, 5e-3) and near(push, 4 / 3, 5e-3) and near(half, 1, 5e-3)
    p = 1 / (4 * PI * G * L5) * L5**4
    return ok, "own %.3f E x pace, so %.3f E for light at any height; push sideways +%.3f E/pace = 1/(4 pi G5 h) to " \
        "%.0e; at one l5 %.1e E and +%.1e E, %.3f/l5^4" % (own, own, push, abs(half - 1), -4 * L5, 4 / 3 / L5, p)


# ------------------------------------------------------------------------------------------------------------- 3
def runoff(h0, law, d0=1e-5, T=3.0):
    """let a seam go a little off its place, by the exact law of a thin seam: growth^2 (minus: swing^2), far clocks"""
    f = lambda a: 1 - 1 / a**2
    a0 = math.sqrt(1 + h0 * h0)
    p0 = 4 * math.sqrt(f(a0)) / a0 + 2 / a0**3 / math.sqrt(f(a0))        # K p at rest, from C2's law
    s0 = 6 * math.sqrt(f(a0)) / a0                                       # K |density| at rest

    def rhs(t, y):
        h, v = y                                                         # height by the ruler, speed by own clock
        a = math.sqrt(1 + h * h)
        ad = h * v / a
        s = math.sqrt(f(a) + ad * ad)
        acc = s * law(p0, h / h0, 6 * s / a / s0) / 2 - 2 * s * s / a - 1 / a**3
        # a a'' + a'^2 = h h'' + h'^2
        return [v * N(h0), (a * acc + ad * ad - v * v) / h * N(h0)]

    sol = solve_ivp(rhs, [0, T], [h0 * (1 + d0), 0], rtol=1e-11, atol=1e-18, t_eval=[T])
    g = (sol.y[0, -1] / h0 - 1) / d0
    return (math.acosh(g) / T) ** 2 if g > 1 else -(math.acos(max(g, -1)) / T) ** 2


def c3(mut=False):
    """when a seam runs off: rate^2 = 1 - n, if its push goes as height^-n"""
    rows = {}
    for n in (0, 1, 1.5):
        rows["n=%g" % n] = (runoff(1e-3, lambda p, u, s, n=n: p * u ** (-n)), 1 - n)
    rows["push in step with density"] = (runoff(1e-3, lambda p, u, s: p * s), 2)
    rows["push as 1/density"] = (runoff(1e-3, lambda p, u, s: p / s), 0)
    rows["n=0, higher"] = (runoff(1e-2, lambda p, u, s: p), 1)
    ok = all(abs(v - (w if not mut else w + 0.5)) < 2e-3 for v, w in rows.values())
    e = N(L5)
    return ok, "rate^2 " + ", ".join("%s: %.3f" % (q, v[0]) for q, v in rows.items()) + \
        "; so it stands if the push falls off faster than 1/height; slope asked of p(density): 1/(3 pace^2) = %.1e; " \
        "a dead push: %.2f clocks e-fold, one in step: %.2f; in 43.7 clocks %.0e times" \
        % (1 / (3 * e * e), 1, 1 / math.sqrt(2), math.exp(2 * math.log(2 / e)))


# ------------------------------------------------------------------------------------------------------------- 4
def kick(h, mu):
    """one round shell of light (share mu) comes in and goes out through a sewn seam at rest: the seam's speed after,
    from matching frames all round the crossing; and the weight left near the seam"""
    a2 = 1 + h * h
    fi, fo = 1 - 1 / a2, 1 - (1 + mu) / a2
    e1 = 0.5 * math.log(fi / fo)                                         # inner stander against outer, along the light
    # after: inner weight m' with f'; own frame of the seam kept, its density kept: sqrt(f') cosh(e1 + e2) = sqrt(fi)
    fn = fo * (2 * fi - fo) / fi
    e2 = 0.5 * math.log(fn / fo)
    left = math.sqrt(fn) * math.cosh(e1 + e2) - math.sqrt(fi)
    return math.tanh(e1 + e2), (1 - fn) * a2 - 1, left


def stream(h, lum):
    """steady light both ways, share lum a clock each way: extra push the still seam wants, as a share of its push"""
    r = math.sqrt(1 + h * h)
    f = 1 - 1 / r**2
    eps = 2 * lum * E / (2 * PI**2 * r**3 * f)                           # density for those who stand there, both ways
    m1, psi1 = 2 * K / 3 * r**3 * eps, 2 * K / 3 * r * eps / f
    base = 4 * math.sqrt(f) / r + 2 / r**3 / math.sqrt(f)
    return 2 * math.sqrt(f) * (-m1 / r**2 / (2 * f) + psi1) / base


def c4(mut=False):
    """sewn: the weight doesn't add up, the kicks do"""
    h, mu = 1e-3, 1e-9
    v, extra, left = kick(h, mu)
    one = v / (mu / h**2)
    second = extra / (mu / h) ** 2
    s = stream(1e-3, 1e-12) / (1e-12 / 1e-6)
    # steady: n kicks a clock, each v; the still seam's extra need is the same number
    ok = near(one, 1 if not mut else -1, 1e-3) and abs(left) < 1e-15 and near(s, 1, 1e-3) and 0 < second < 1.01
    e2 = N(L5) ** 2
    fall = [math.log(2 * e2 * w) for w in WR]
    through = [NQ / w * t for w, t in zip(WR, fall)]
    return ok, "each quantum shoves a sewn seam toward the face with share/pace^2 = %.1e of light's speed at one l5 " \
        "(two roads: %.4f, %.4f); %.0e of them make it light's speed; near weight after a crossing %+.2f " \
        "(share/pace)^2; " \
        "a write leans on it with %.0e, %.0e, %.0e of its push; let go in perfect balance the README's light " \
        "itself drops it " \
        "after %.0f, %.0f, %.0f clocks, %.0f, %.0f and %.0f quanta through; held loosely, a write leaves %.0e E near " \
        "it, %.0e times what shuts it" \
        % (1 / NQ / e2, one, s, NQ * e2, second, *(1 / w / e2 for w in WR), *fall, *through,
                                     1 / NQ / e2, 1 / NQ / e2 / e2)


# ------------------------------------------------------------------------------------------------------------- 5
def c5(mut=False):
    """the shove by weight, and two outsides"""
    star = lambda r, m: r + math.sqrt(m) / 2 * math.log((r - math.sqrt(m)) / (r + math.sqrt(m)))
    rows = []
    for h, mu in ((1e-2, 2e-5), (1e-2, 8e-5), (1e-2, -5e-5)):
        r = math.sqrt(1 + h * h)
        late = (star(30, 1 + mu) - star(r, 1 + mu)) - (star(30, 1) - star(r, 1))
        rows.append((late, (-0.5 if not mut else 0.5) * math.log(1 - mu / N(h) ** 2)))
    ok = all(near(a, b, 5e-3) for a, b in rows)
    e2 = N(L5) ** 2
    # two outsides, a seam of one size a: our clocks there stop when 1 + x = a^2.  If it may widen instead: a^2 > 1 + x
    x = (1 + L5 * L5) - 1 if L5 * L5 > 1e-15 else L5 * L5
    return ok and near(x, e2, 1e-6), "late by %.4f, %.4f, early by %.4f; one quantum %.1e clocks; shut after a share " \
        "%.1e, %.1e quanta, %.0e to %.0e clocks, if the seam keeps its size; else it has to widen to 1.41 c" \
        % (rows[0][0], rows[1][0], -rows[2][0], 0.5 / NQ / e2, e2, e2 * NQ, e2 * WR[0], e2 * WR[2])


# ------------------------------------------------------------------------------------------------------------- 6, 7
def ground(D):
    """still ground motion by a flat face, one kind.  conformal density -k/x^D; mean square -c2/x^(D-2)"""
    if D == 5:                                                          # w (w^2 + 1/4) tanh(pi w)/(8 pi^2) states
        k = (15 / 16 * 24 * Z5 / (2 * PI) ** 5 + 0.75 * 2 * Z3 / (2 * PI) ** 3 / 4) / (8 * PI**2)
        c2_ = (0.75 * 2 * Z3 / (2 * PI) ** 3 + math.log(2) / (2 * PI) / 4) / (8 * PI**2)
    else:                                                               # D = 4: w^2/(2 pi^2)
        k = PI**4 / 15 / (2 * PI) ** 4 / (2 * PI**2)
        c2_ = PI**2 / 6 / (2 * PI) ** 2 / (2 * PI**2)
    return k, c2_


def stress(D, plain):
    """(density, along x, sideways) x^D for a field that reads alike at every size, or a plain one"""
    k, c = ground(D)
    d, x, s = -k, -k / (D - 1), -k / (D - 1)
    if plain:
        xi, q = (D - 2) / (4 * (D - 1)), D - 2                          # <f^2> = -c x^-q; f' = q c x^(-q-1)
        uu, xx = -q * c, -q * (q + 1) * c                               # its bend along time and along x
        box = xx - uu
        d, x, s = d - xi * (-box - uu), x - xi * (box - xx), s - xi * box
    return d, x, s


def c6(mut=False):
    """the ground motion's own numbers"""
    k4 = ground(4)[0] * 480 * PI**2
    p4 = stress(4, True)[0] * 480 * PI**2
    num = quad(lambda w: w**2 * (w * w + 0.25) / (8 * PI**2) / (math.exp(2 * PI * w) + 1), 0, 12)[0]
    a, b = stress(5, False), stress(5, True)
    kept = [abs(-4 * v[1] + v[0]) for v in (a, b)]                      # what is kept: 4 x (along x) = density
    clocks = [(2 * v[0] + v[1] + 3 * v[2]) / 3 for v in (a, b)]
    ok = near(k4, 1, 1e-9) and near(p4, -11, 1e-9) and near(num, ground(5)[0], 1e-6) and max(kept) < 1e-12 \
        and near(clocks[0], clocks[1] if not mut else -clocks[1], 1e-9)
    return ok, "one kind: -%.2e/x^5 if alike at every size; a plain one: density %.2e, along %.2e, sideways %+.1e. " \
        "Light meets %.1f times more of the plain one, the clocks meet just the same: %.2e and %.2e, below " \
        "nought. Four " \
        "dimensions: 1 and -11 over 480 pi^2, as known" \
        % (num, b[0], b[1], b[2], (b[0] + b[1]) / (a[0] + a[1]), *clocks)


def inward(kG, src, top=25.0):
    """from outside to the turn and on, with that stress in the law.  Lengths in x0; r = 1 + x0^2 R"""
    d, x, s = src
    x0 = (-8 * PI / 15 * (d + x) * kG) ** 0.2
    A = 8 * PI * kG / x0**5                                            # K stress at x0, for coefficient 1

    def rhs(z, y):
        R, P, n, n1 = y
        u = A * n**-5.0
        r = 1 + x0 * x0 * R
        P1 = n1 * P / n - r * u * (d + x) / 3
        n2 = n * x0 * x0 * (u * (2 * d + x + 3 * s) / 3 - 3 * n1 * P / (n * r))
        return [P, P1, n1, n2]

    X = x0 * top
    r = math.sqrt(1 + X * X)
    turn = lambda z, y: y[1]
    end = lambda z, y: y[2] - 0.02
    end.terminal = True
    sol = solve_ivp(rhs, [top, -top], [(r - 1) / x0**2, top / r, top / r, 1 / r**3], rtol=1e-11, atol=1e-14,
                    events=[turn, end], method="DOP853")
    y = sol.y_events[0][0]
    return x0, sol.t_events[0][0], y[2], y[3], sol.t_events[0][0] - sol.t[-1]


def c7(mut=False):
    """where the sphere stops closing, and whether the clocks turn"""
    rows, txt = [], []
    for name, plain, kinds in (("alike", False, 1), ("alike", False, 5), ("plain", True, 1), ("plain", True, 5)):
        x0, z, n, n1, rest = inward(kinds * G, stress(5, plain))
        rows.append((z, n, n1, rest))
        txt.append("%s x%d: %.0f l5, %.1f clocks" % (name, kinds, x0 * z / L5, 2 * math.log(2 / (x0 * n))))
    ok = all(abs(q[0] - 1) < 1e-3 and abs(q[1] - 1) < 1e-3 and abs(q[2] - (1 if not mut else 0)) < 1e-3
             and 0.9 < q[3] < 1.01 for q in rows)
    k = ground(5)[0]
    return ok, "; ".join(txt) + "; clocks' slope there %.5f of the full one, and they stop %.2f of that height " \
        "farther. " \
        "At one l5 the plain kind's sideways push is %.0e of the need, and the clocks' own sum %.0e, wrong way" \
        % (rows[0][2], rows[0][3], stress(5, True)[2] * 4 * PI / 4, -8 * PI * k / 2)


def c8(mut=False):
    """a warm face: the turn against the heat, and the push that heat times bits would give"""
    dens = lambda th: quad(lambda w: w * w * (w * w + 0.25) * math.tanh(PI * w) / (8 * PI**2)
                           / math.expm1(2 * PI * w / th), 1e-9, 30 * th)[0] if th > 0 else 0.0
    k = dens(1.0)
    rows = []
    for th in (0, 0.5, 0.9, 0.99, 1.0):
        left = max(k - dens(th if not mut else 0), 0) / k
        rows.append((th, (2 * PI / 3 * k * left * G) ** 0.2 / L5, th))
    ok = near(rows[0][1], 762, 5e-3) and rows[-1][1] < 1e-2 and rows[1][1] > rows[2][1] > rows[3][1]
    return ok, "heat as a share of the face's own: turn at " + ", ".join("%.2f: %.0f l5" % q[:2] for q in rows) + \
        "; heat x bits would push with just that share of the need. Whole push, no turn; whole turn, no push"


def c9(mut=False):
    """how much hangs on five dimensions"""
    out = []
    for D in (4, 5, 8):                                                 # the law: height^D = const x l^(D-2) c^2
        out.append((D, (1 / L5) ** ((2 if not mut else 1) / D)))
    ok = near(out[1][1], L5 ** -0.4, 1e-9) and near(out[0][1], math.sqrt(1 / L5), 1e-9)
    a = [(2 * PI / 3 * ground(5)[0] * (g * L5) ** 3) ** 0.2 / L5 for g in (1.0, 2.0)]
    return ok and near(a[1] / a[0], 2**0.6, 1e-9), "height goes as l^((D-2)/D) c^(2/D): c over l counts as %s; " \
        "twice the least length, %.2f times the height" \
        % (", ".join("%.0f (D = %d)" % (q[1], q[0]) for q in out), a[1] / a[0])


# ------------------------------------------------------------------------------------------------------------- 10
def c10(mut=False):
    """if the clocks turn too, does the ground motion still pay?  One kind of light, straight in and out.
    Clocks n(x), light's counts u, v: T_vv = -(1/12 pi) n d_v^2 (1/n), d_v = (n/2) d_x; on a ray 4 T_vv/n^3 a dx"""
    rows = []
    for b in (1e-2, 1e-3):
        n = lambda x: math.sqrt(x * x + b * b)
        n1 = lambda x: x / n(x)
        n2 = lambda x: b * b / n(x) ** 3

        def raw(x):                                                     # by differences, straight from the first line
            d = 1e-3 * n(x)
            g = lambda y: n(y) / 2 * (1 / n(y + d / 2) - 1 / n(y - d / 2)) / d
            return -4 / n(x) ** 3 / (12 * PI) * n(x) * n(x) / 2 * (g(x + d / 2) - g(x - d / 2)) / d
        cut = [0, b, 5 * b, 50 * b, 1e4 * b]
        add = lambda g: 2 * b * b * sum(quad(g, u, v, limit=200)[0] for u, v in zip(cut, cut[1:]))
        slope, bent = lambda x: -n1(x) ** 2 / n(x) ** 3 / (12 * PI), lambda x: n2(x) / n(x) ** 2 / (12 * PI)
        rows.append((add(raw), add(slope), add(bent)))
    whole, sides, turn = rows[-1]
    ok = near(whole, sides + (turn if not mut else 0), 1e-4) and near(turn / -sides, 2, 1e-4) and whole > 0
    x0 = (2 * PI / 3 * ground(5)[0] * G) ** 0.2                         # bulk, clocks not turned: one side, in E
    side5 = -ground(5)[0] / 4 * quad(lambda q: q**4, 0, 1)[0] * 5 / x0**5 * 2 * PI**2 / E   # x0/x = q
    return ok and near(side5, -2, 1e-3), "where the clocks slope %.4f, where they turn %+.4f, in all %+.4f over " \
        "pace^2: above nought, just twice paid back. In the bulk each side gives light %.3f E down to its own " \
        "turn, so " \
        "-4 E from both; if the pay-back is the same there, the sheet that turns the clocks owes light 8 E, not 0" \
        % (sides, turn, whole, side5)


# ------------------------------------------------------------------------------------------------------------- 11
def c11(mut=False):
    """candidates for the missing sheet, sizes and signs, at one l5 and at 762 l5"""
    need = lambda h: 1 / (4 * PI * G * h)
    heat_bits = lambda h: 2 * (1 / (2 * PI * h)) * (1 / (4 * G))        # both faces: heat there x bits of a patch
    one = near(heat_bits(L5) * (1 if not mut else 2), need(L5), 1e-12)
    TS, whole = (1 / (2 * PI)) * (2 * PI**2 / (4 * G)), 2 / 3 * E       # one face, by far clocks
    rows = []
    for h in (L5, 762 * L5):
        skin = [1 / K * L * L5 for L in (1.2, 16)]
        cold = 3 / K * h                                                # lines that make a hole cold, over a depth h
        gas = -stress(5, False)[2] / h**5 * h / 4 * 5                   # five kinds' heat above the seam
        rows.append([skin[0] / need(h), skin[1] / need(h), cold / need(h), gas / need(h)])
    planes = [3 / (K * ell / a) / need(L5) for a, ell in SIZES]
    draw = [2.4 / (2 * PI**2 * ell / a) for a, ell in SIZES]            # of 2 E/c, along the way
    of_push = [d * 2 / (4 / 3) * L5 for d in draw]
    return one and near(TS, whole, 1e-9) and rows[0][1] < 1e-16, \
        "need %.4f/l5^4; heat x bits of both faces: just that (exact). Skin with its own bend: %.0e to %.0e of it, " \
        "right sign (762 l5: %.0e to %.0e). Lines that make a hole cold: %.0e (762 l5: %.0e). Five kinds of " \
        "glow: %.0e, " \
        "and the ground motion takes it back. A plane's own tension -%.0e, -%.0e: a pull. The planes' draw: " \
        "%.1e, %.1e of " \
        "the price ALONG the way, %.0e, %.0e of the push, and not sideways" \
        % (need(L5) * L5**4, rows[0][0], rows[0][1], rows[1][0], rows[1][1], rows[0][2], rows[1][2], rows[0][3],
           *planes, *draw, *of_push)


# ------------------------------------------------------------------------------------------------------------- 12
def c12(mut=False):
    """clocks: the still label, the film, and a join of the faces themselves"""
    # everlasting hole: a point beside us (X, T) and its half turn (-X, -T); the still label is atanh(T/X)
    lab = lambda X, T, dT: (math.atanh((T + dT) / X) - math.atanh(T / X)) / dT
    ours, theirs = lab(1.0, 0.2, 1e-6), lab(-1.0, 0.2, 1e-6)
    signed = [(N(x) - N(-x)) / (2 * x) for x in (1e-2, 1e-4)]           # signed pace goes straight through nought
    # film: place of a light grain against time, through a seam at h; back to front it is the same film
    F = lambda x: math.sqrt(1 + x * x) - math.asinh(1 / x)

    def place(t, h=1e-3):
        lo, hi = h, 50.0
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if F(mid) - F(h) < abs(t) else (lo, mid)
        return lo
    film = max(abs(place(t) - place(-t)) for t in (0.5, 3.0, 7.0))
    # a join of face to face, two outsides: ds^2 = -f dv^2 + 2 dv dx, r = 1 + |x|; at one v, x is light's own count.
    # Rounded, r = 1 + sqrt(x^2 + w^2): what that light meets is -3 r''/r, over the sphere in E
    w = 1e-4
    ric = lambda x: -3 * w * w / (x * x + w * w) ** 1.5 / (1 + math.sqrt(x * x + w * w))
    bill = 2 * quad(ric, 0, 40 * w)[0] / 8 / PI * 2 * PI**2 / (3 * PI / 8)
    # its times by the still clocks of the two skies, from r = 2 to r = 2: v = t + star(r) here, v = t' - star(r) there
    star = 2 + 0.5 * math.log(1 / 3)
    out = [(v - star, v + star) for v in (5.0, 6.0)]
    ok = ours > 0 > (theirs if not mut else -theirs) and near(ours, -theirs, 1e-6) and near(signed[1], 1, 1e-6) \
        and film < 1e-12 and near(bill, -4, 2e-3) and near(out[1][1] - out[0][1], 1, 1e-12)
    return ok, "still label: %+.3f here, %+.3f there while each one's own clock runs on; the signed pace goes " \
        "straight through nought, slope %.4f; the README's film through a seam is its own reverse (%.0e); a " \
        "join of the faces " \
        "themselves lets it out over there, a clock behind a clock, for %.3f E on its ray" \
        % (ours, theirs, signed[1], film, bill)


def c13(mut=False):
    """772: how long is the way open, and what goes in at n"""
    e = N(L5)
    x = math.sqrt(3)                                                    # from 2 c to 2 c
    cross = 2 * (2 - math.asinh(1 / x) - 1) + 2 * math.log(2 / e)
    reply = 2 * cross
    last = [reply / w for w in WR]
    slack = max(last) if not mut else 1.0
    return slack < 1e-23, "over in %.0f; a light sent back on the README's first comes here after %.0f clocks, " \
        "%.0e to %.0e of a write; to shut that out all must be over in %.0f; after the last quantum the seam is " \
        "needed %.0f " \
        "more" \
        % (cross, reply, min(last), max(last), cross, cross / 2)


# ------------------------------------------------------------------------------------------------------------- 14
def c14(mut=False):
    """the hill on a plane through the middle, one lobe, by stepping outward (own integrator)"""
    w = np.array([0.85, 1.03, 1.2, 1.5])
    s0, ds, S = -14.0, 0.01, 300.0
    f = lambda r: 1 - 1 / r**2
    r = 1 + 2 * math.exp(2 * (s0 - 1))
    for _ in range(50):
        r = 1 + (r + 1) * math.exp(2 * (s0 - r))
    y, d = np.exp(-1j * w * s0), -1j * w * np.exp(-1j * w * s0)

    def step(r, y, d):
        V = f(r) * (2 if not mut else 6) / r**2
        return f(r), d, (V - w * w) * y

    for _ in range(int((S - s0) / ds)):
        k1 = step(r, y, d)
        k2 = step(r + ds / 2 * k1[0], y + ds / 2 * k1[1], d + ds / 2 * k1[2])
        k3 = step(r + ds / 2 * k2[0], y + ds / 2 * k2[1], d + ds / 2 * k2[2])
        k4 = step(r + ds * k3[0], y + ds * k3[1], d + ds * k3[2])
        r, y, d = (q + ds / 6 * (a + 2 * b + 2 * c + e) for q, a, b, c, e in zip((r, y, d), k1, k2, k3, k4))
    q = np.sqrt(w * w - f(r) * 2 / r**2)
    A = 0.5 * (y * np.sqrt(q) + 1j * d / np.sqrt(q))
    B = 0.5 * (y * np.sqrt(q) - 1j * d / np.sqrt(q))
    one = np.abs(A) ** 2 - np.abs(B) ** 2
    t = w / np.abs(A) ** 2
    ok = np.max(np.abs(one / w - 1)) < 1e-4 and np.max(np.abs(100 * t * t - (81.3, 95.5, 98.8, 99.9))) < 0.15
    return bool(ok), "over at the first go: " + ", ".join("%.1f in 100 (colour %.2f)" % (100 * a * a, b)
                                                          for a, b in zip(t, w))


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]


def main():
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    bad = 0
    for i, c in enumerate(CHECKS, 1):
        if "--selftest" in arg:
            ok, txt = c()
            bad += not ok
            print("C%-2d %s  %s: %s" % (i, "ok  " if ok else "FAIL", c.__doc__.split("\n")[0], txt))
    for i, c in enumerate(CHECKS, 1):
        if "--mutants" in arg:
            caught = not c(True)[0]
            bad += not caught
            print("M%-2d %s" % (i, "caught" if caught else "NOT CAUGHT"))
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
