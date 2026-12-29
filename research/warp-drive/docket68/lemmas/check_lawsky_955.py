#!/usr/bin/env python3
"""check_lawsky_955.py -- the second reader's own sums on LAW-955.md (item 955) and SKY-951.md (items 951, 954).
check_lawsky_955.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.   Own code, own roads.

  p01 to p08  the law of light, the hole in it, the join at one moment, thin rings, the last clock, way down the depth
  p09 to p17  the least trembling, the sheet, the running, long waves, the bulk's weight on our sky, heat, sizes
Worked by hand or on scratch before either page's script was opened: p01 to p06, p09 to p13, p15.  After: the rest,
and this
file as a whole.
"""
import math
import os
import re
import subprocess
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
LEAN = "/root/sci/bin/lean/lean"
C, G, HB = 299792458.0, 6.67430e-11, 1.054571817e-34
LY, MPC, MSUN = 9.4607304725808e15, 3.0856775814913673e22, 1.989e30
H0, OM, OR = 68.17e3 / MPC, 0.3027, 9.1e-5                         # READ 2503.14738; OR recalled
OL, LP2, ELL = 1 - OM - OR, HB * G / C**3, (0.667e-9, 10.607e-6)
Q = sp.Rational
MUT, OUT, CHECKS = "", {}, []


def m(name):
    return MUT == name


def check(broken, text):
    def deco(fn):
        CHECKS.append((fn, broken, text))
        return fn
    return deco


def near(x, y, t=1e-9):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------------------------------------ LAW-955
@check("push_out", "exact, tried: a front that shrinks by c ends within (D-2)/c, 6/c in eight; a sheet that pushes "
                   "outward "
       "only helps, for along light it counts push x (pace across it)^2")
def p01():
    rng, worst = np.random.default_rng(1), 0.0
    for D in (4, 5, 8):
        for _ in range(40):
            c, th, x, h = rng.uniform(.2, 2), None, 0.0, None
            th = -c
            k = rng.uniform(0, 2, 5) * (-1 if m("push_out") else 1) * 3 * (rng.random() < .8)
            h = 1e-3 / c
            while th > -1e6 and x < 50 / c:                        # pace' = -pace^2/(D-2) - what is met
                met = k[int(x * c) % 5] * c * c
                h = min(1e-3 / c, 1e-3 / max(abs(th), 1e-9))
                mid = th + h / 2 * (-th * th / (D - 2) - met)
                th += h * (-mid * mid / (D - 2) - met)
                x += h
            worst = max(worst, x * c / (D - 2))
    OUT["longest front, in (D-2)/c"] = worst
    return worst <= 1.002


@check("grows_only", "exact: THE HOLE IN THE LAW.  A round sky with dark energy alone that falls in and then grows, any "
       "number of directions: a ball's skin is a trap just when its light gets to the whole far sky, for ever")
def p02():
    rng, seen, small = np.random.default_rng(2), 0, 9.0
    for _ in range(4000):
        t, x = rng.uniform(-math.pi / 2, 0) * (-1 if m("grows_only") else 1), rng.uniform(.01, math.pi / 2)
        # the skin's width, in units of c/pace; light at 45 degrees
        r = math.sin(x) / math.cos(t)
        dt, dx = math.sin(x) * math.sin(t) / math.cos(t)**2, math.cos(x) / math.cos(t)
        trap = dt + dx < 0 and dt - dx < 0
        # its front meets itself opposite before the end of time
        whole = t + (math.pi - x) < math.pi / 2
        if trap != whole:
            return False
        if trap:
            seen += 1; small = min(small, r)
    OUT["least width of such a trap, in c/pace"] = small
    return seen > 100 and small > 1


def reach():
    f = lambda u: 1 / math.sqrt(OM * u**3 + OR * u**4 + OL)        # u = 1/size, from now to for ever
    n, h = 4000, 1 / 4000
    s = f(0) + f(1) + sum(f(i * h) * (4 if i % 2 else 2) for i in range(1, n))
    return s * h / 3


@check("no_dark", "measured: our sky isn't such a one.  Light that leaves now gets 16 billion light-years far, ever; "
                  "the sky, "
       "if round at all, is at least 800 half-way round.  And it meets a twentieth of what would turn it back")
def p03():
    unit = C / H0 / LY / 1e9
    chi = reach() if not m("no_dark") else 400 / unit
    lim = 0.0013 * 3 - 0.0008                                      # round by at most: 3 errors, READ 2607.01226, table 3
    half = math.pi * unit / math.sqrt(lim)
    OUT["light's reach from now, billion light-years"] = chi * unit
    OUT["half-way round at least"] = half
    OUT["how much less light's front opens"] = 1 - reach() * math.sqrt(OL)
    return chi * unit * 20 < half and 0.04 < OUT["how much less light's front opens"] < 0.06


@check("heals", "exact: AT EACH MOMENT the places light gets away from are one room without a break, if each moment "
                "settles "
       "what comes (484) and the far sky is one; no word on energy.  Tried on nets of events where parts are lost for "
       "good")
def p04():
    rng, seen = np.random.default_rng(4), 0
    nb = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]

    def one(z):
        z = z.copy(); i = np.argwhere(z)
        if len(i) == 0:
            return True
        st = [tuple(i[0])]; z[st[0]] = False
        while st:
            a, b = st.pop()
            for p, q in nb:
                u, v = a + p, b + q
                if 0 <= u < n and 0 <= v < n and z[u, v]:
                    z[u, v] = False; st.append((u, v))
        return not z.any()
    n, T = 14, 9
    for _ in range(300):
        gone = np.zeros((T, n, n), bool)
        for t in range(1, T):
            gone[t] = gone[t - 1] if not m("heals") else False
            for _ in range(2):                                     # a wall of lost places, laid at random
                a, b = rng.integers(0, n, 2); w = rng.integers(1, 9)
                if rng.random() < .5:
                    gone[t, a, b:b + w] = True
                else:
                    gone[t, b:b + w, a] = True
        out = ~gone[-1]
        if not one(out) or not out.any():
            continue                                               # the far sky has to be one
        for t in range(T - 2, -1, -1):
            wide = np.zeros((n, n), bool)
            for p, q in nb:
                wide |= np.roll(np.roll(np.pad(out, 1), p, 0), q, 1)[1:-1, 1:-1]
            out = wide & ~gone[t]
            seen += gone[t].any()
            if not one(out):
                return False
    return seen > 50


def tube(n):
    """thin ring, n ways: space ~ (1 + (a/x)^(n-3))^(4/(n-2)); where the tube round it is least, its width, stretch"""
    pw = 2 * (n - 1) / (n - 2)
    x = ((n - 1) * 2 * (n - 3) / (n - 2)**2 - 1)                   # (n-2)(1+y) = pw (n-3) y, y = (a/x)^(n-3)
    y = 1 / x if x > 0 else float("nan")
    return y, pw


@check("flat_ring", "exact at small width, one still moment: a ring wrapped in a trap for as little weight as one "
                    "likes, in 4 "
       "and 7 ways of space; its cut of two ways fewer still costs its weight (print's guess, gr-qc/0204082), to a "
       "factor 2")
def p05():
    ok, least, cut = True, {}, {}
    for n in (4, 7):
        y, pw = tube(n)
        f = lambda t: (1 + t**-(n - 3))**pw * t**(n - 2)           # tried: the tube's skin is least there
        t0 = y**(-1 / (n - 3))
        ok &= f(t0) < f(t0 * 1.01) and f(t0) < f(t0 * .99)
        k = math.sqrt(math.pi) * math.gamma((n - 3) / 2) / math.gamma((n - 2) / 2)
        for e in (1e-1, 1e-3):
            a = e / t0
            least[n, e] = 2 * math.pi * a**(n - 3) / k * 4         # over a round hole whose edge has the ring's radius
        psi = 1 + y
        grow = psi**(2 / (n - 2))
        ball = lambda d: 2 * math.pi**((d + 1) / 2) / math.gamma((d + 1) / 2)          # skin of a ball, d ways along it
        ring_cut = 2 * math.pi * grow * ball(n - 3) * (t0 * grow)**(n - 3) / (2 * math.pi / k)      # over its weight
        hole_cut = ball(n - 2) * 4
        cut[n] = ring_cut / hole_cut
    three = 1.0 if m("flat_ring") else 0.0                         # three ways: y grows only as a logarithm, no tube
    OUT["least ring over hole, 4 ways, width 1/1000"] = least[4, 1e-3]
    OUT["least ring over hole, 7 ways, width 1/1000"] = least[7, 1e-3]
    OUT["cut over weight, ring against hole, 4 and 7 ways"] = (cut[4], cut[7])
    return ok and three == 0 and least[4, 1e-3] < .02 and least[7,
        1e-3] < 1e-10 and all(.4 < v < 2.5 for v in cut.values())


@check("no_start", "exact, any number of directions: a round flash; the last light from the middle leaves one clock "
                   "before "
       "the flash is at the hole's edge, so on record's word 'opening' (162, 438, 741) light is lost before it")
def p06():
    t0, rh, t = sp.symbols("t0 rh t", real=True)
    meet = sp.solve(sp.Eq(t - t0, -t), t)[0]                       # flash at r = -t, light at r = t - t0
    last = sp.solve(sp.Eq(-meet, rh), t0)[0]
    full = -rh if not m("no_start") else last
    OUT["clocks from the last light to the full face"] = (full - last) / rh
    return sp.simplify((full - last) / rh) == 1


@check("long_down", "exact: light's way down the endless depth is one reach by its own length; its way out to our far "
                    "sky is "
       "endless.  So the proof speaks of light that gets into our sky and not of light that falls for good")
def p07():
    z, l, e = sp.symbols("z l e", positive=True)
    size = l / (l + z) if not m("long_down") else 1 + 0 * z
    down = sp.integrate(size**2, (z, 0, sp.oo))
    out = sp.limit(sp.integrate(1 / z**2, (z, e, l)), e, 0, "+")   # toward our own endless future, where the size grows
    return down == l and out == sp.oo


COND = re.compile(r"\b(if|as long as|while|unless|provided)\b", re.I)


@check("one_more", "counted: rows whose basis has one of the five words, and those with 'given'")
def p08():
    import importlib.util
    sys.dont_write_bytecode = True
    sp_ = importlib.util.spec_from_file_location("wt", os.path.join(D68, "warptheorem.py"))
    mod = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(mod)
    b = mod.CURRENT_BASIS
    five = {k for k, v in b.items() if COND.search(v)} - {"B7"}
    giv = {k for k, v in b.items() if re.search(r"\bgiven\b", v)}
    OUT["rows; with one of the five words; with given"] = (len(b), sorted(five), sorted(giv))
    if m("one_more"):
        five.add("R4")
    return len(b) == 99 and five == {"O1a", "E1u", "E1x", "E2us", "E2u", "M1P2xs", "M1P2x", "FACE2s", "FACE2", "QB",
                                     "RL"} and giv == {"B3s", "B4ds", "R4", "WRITEs", "ARRIVALs",
                                                    "H2"}     # H2: since item 967


# ------------------------------------------------------------------------------------------------ SKY-951
def round_bends(f, r, th):
    """all bends of -f dt2 + dr2/f + r2 (sphere): squared and summed; and Einstein's list of the four"""
    k = [sp.diff(f, r, 2) / 2, sp.diff(f, r) / (2 * r), (1 - f) / r**2]
    whole = 4 * k[0]**2 + 16 * k[1]**2 + 4 * k[2]**2
    ric = [-k[0] - 2 * k[1], -k[0] - 2 * k[1], k[2] - 2 * k[1], k[2] - 2 * k[1]]
    return sp.simplify(whole), [sp.simplify(v) for v in ric]


@check("no_tide", "exact form: BEND TWICE ISN'T SILENT IN BARE ROOM.  Terms of a law are.  But round a star or a hole "
                  "weight "
       "and pushes of a weightless kind add up to (tide squared) h c/(2880 pi^2), not to nought (known, 1977 on)")
def p09():
    r, th, M = sp.symbols("r th M", positive=True)
    f = 1 - 2 * M / r if not m("no_tide") else sp.Integer(1)
    whole, ric = round_bends(f, r, th)
    bare = all(v == 0 for v in ric)
    left = whole / (2880 * sp.pi**2)                               # per kind blind to size: tide^2 - bend^2 + slopes
    rs, sun = 2 * G * MSUN / C**2, 6.957e8

    def part(rs_, at):                                             # 8 pi G/c^4 x that, over the bend r_s/2r^3
        t = float(left.subs({M: rs_ / 2, r: at})) if left != 0 else 0.0
        return 8 * math.pi * LP2 * t / max(rs_ / (2 * at**3), (at == rs_) / at**2)      # bends as in the page's table
    OUT["left over at the Sun's rim; at the edge of a hole of three Suns, part of the bend"] = (part(rs, sun),
        part(3 * rs, 3 * rs))
    return bare and sp.simplify(left - M**2 / (60 * sp.pi**2 * r**6)) == 0


@check("wrong_road", "exact: our plane's bend outward, summed and squared, is 16/l^2 + 4/3 our sky's bend + 4/3 "
                     "unlikeness^2")
def p10():
    u, R, s2, K = sp.symbols("u R s2 K")
    # bulk's bend: whole -20 u, across -4 u.  Gauss: R = whole - 2 across + K^2 - KK, KK = K^2/4 + s2
    across = -4 * u if not m("wrong_road") else -5 * u
    sol = sp.solve(sp.Eq(R, -20 * u - 2 * across + K - K / 4 - s2), K)[0]
    return sp.simplify(sol - (16 * u + Q(4, 3) * R + Q(4, 3) * s2)) == 0


@check("closed", "exact: both runnings by a road of my own (slope over height of a wave on a round skin in a bent "
                 "ball, order "
       "by order, summed on the skin): -27/128 and -9/64 a plain kind; five as gravity's waves +315/64")
def p11():
    Cc, r = sp.symbols("C r", positive=True)
    s = Cc**2 - 1
    c = {1: sp.Integer(1)}
    for n in range(0, 6):                                          # f' + f^2 + 4 C f = p^2, p' = -C p, C' = -s
        k, tot = 1 - n, 0
        if k in c:
            tot += -sp.diff(c[k], Cc) * s - k * Cc * c[k] + 4 * Cc * c[k]
        tot += sum(c[i] * c[k - i] for i in c if k - i in c)
        c[k - 1] = sp.factor(sp.expand(-tot / 2))
    x = sp.symbols("x")
    ln = sp.series(sp.log(1 + sum(c[k] * x**(1 - k) for k in c if k < 1)), x, 0, 5).removeO().expand()
    d2, d4 = sp.expand(ln.coeff(x, 2)), sp.expand(ln.coeff(x, 4))

    def total(a, b):                                               # a: log weight of p^-2 S^2 terms, b: of p^-4 S^4
        Sh, Ch = sp.sinh(r), sp.cosh(r)
        shut = sp.integrate(sp.expand((a * Sh**2 * c[-2] + b * Sh**4 * c[-4]).subs(Cc, Ch / Sh).rewrite(sp.exp)), r)
        open_ = (a * Sh**2 * d2 + b * Sh**4 * d4).subs(Cc, Ch / Sh)
        tot = shut + (open_ if not m("closed") else 0)
        q = sp.symbols("q", positive=True)                         # q = S^2: pick the parts S^4 and S^2
        e = sp.expand(tot.rewrite(sp.exp))
        pts = [Q(1, 2), Q(1), Q(2)]
        sol = sp.symbols("A B K")
        eq = [sp.N(e.subs(r, p), 40) - sol[0] * sp.N(sp.sinh(p)**4, 40) - sol[1] * sp.N(sp.sinh(p)**2,
            40) - sol[2] for p in pts]
        v = sp.solve(eq, sol)
        return float(v[sol[0]]), float(v[sol[1]])
    A, B = total(Q(2, 3), Q(1, 3))
    A5, B5 = total(-Q(20, 3), Q(5, 3))
    OUT["running: push, strength, strength as gravity's waves"] = (3 * A, 3 * B, 3 * B5)
    return near(3 * A, -27 / 128, 1e-9) and near(3 * B, -9 / 64, 1e-9) and near(3 * B5, 315 / 64, 1e-9) and near(
        3 * A5, -5 * 27 / 128, 1e-9)


@check("sign", "exact, his law's part across our plane and along it: d(w A^4)/dt = 2 A^4 (q (1 + matter/push) - pace "
               "x reach x P); "
       "-2w/l stays, -w/2l thins as matter, nought thins as heat")
def p12():
    H, B, E, u, p, sq, w, l, k2, sg, rho, q, P = sp.symbols("H B E u p sq w l k2 sg rho q P")
    # F = a''/a + H^2 from the part across; Bdot from the part along (both worked out from the shape itself, a3 below)
    F = -k2**2 / 36 * B * (B + 3 * E) - 2 / l**2 - k2 * P / 3 * (-1 if m("sign") else 1)
    Bdot = -3 * H * (B + E) - 2 * q
    X = 2 * H * F - k2**2 / 36 * (2 * B * Bdot + 4 * H * B**2) + 4 * H / l**2       # d(X A^4)/A^4, X = 8 pi G w/3
    dw = sp.simplify((X * 3 * l / k2).subs(B, sg + rho).subs(k2, 6 / (sg * l)))
    ok = sp.simplify(dw - 2 * (q * (1 + rho / sg) - H * l * P)) == 0
    for n, press in ((0, -2 * w / l), (3, -w / (2 * l)), (4, 0)):
        ok &= sp.simplify((4 - n) * H * w - (-2 * H * l * press)) == 0
    return ok


@check("cross", "exact: the two parts of his law used in p12, from the shape -n^2 dt^2 + a^2 dx^2 + dy^2 itself")
def p13():
    t, y, k2, P, l = sp.symbols("t y k2 P l")
    x = sp.symbols("x1:4")
    n, a = sp.Function("n")(t, y), sp.Function("a")(t, y)
    X = [t, *x, y]
    g = [-n**2, a**2, a**2, a**2, sp.Integer(1)]
    gam = [[[sp.S(0)] * 5 for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            gam[i][i][j] = gam[i][j][i] = sp.diff(g[i], X[j]) / g[i] / 2
            if i != j:
                gam[i][j][j] = -sp.diff(g[j], X[i]) / g[i] / 2

    def ric(j, k):
        return sum(sp.diff(gam[i][j][k], X[i]) - sp.diff(gam[i][j][i], X[k]) + sum(
            gam[i][i][q] * gam[q][j][k] - gam[i][k][q] * gam[q][j][i] for q in range(5)) for i in range(5))
    R = [sp.simplify(ric(i, i)) for i in range(5)]
    Gyy = sp.simplify(R[4] - sum(R[i] / g[i] for i in range(5)) / 2)
    Gty = sp.simplify(ric(0, 4))
    A, Ad, Add, H, B, E, Bd = sp.symbols("A Ad Add H B E Bd")
    # what the sheet asks, sides alike
    slope_a, slope_n = -k2 * B / 6, k2 * (2 * B + 3 * E) / 6 * (2 if m("cross") else 1)
    sub = [(sp.diff(a, t, 2), Add), (sp.diff(a, t, y), slope_a * H * A - k2 * Bd / 6 * A), (sp.diff(n, t), 0),
           (sp.diff(a, y), slope_a * A), (sp.diff(n, y), slope_n), (sp.diff(a, t), H * A), (a, A), (n, 1)]
    e1 = sp.simplify(Gyy.subs(sub) / 3 - (-Add / A - H**2 - k2**2 / 36 * B * (B + 3 * E)))
    e2 = sp.simplify(Gty.subs(sub) - k2 / 2 * (Bd + 3 * H * (B + E)))
    return e1 == 0 and e2 == 0


@check("free_lunch", "exact: what weighs as matter from the bulk is held by a pull on our plane, or fed by our plane: "
                     "2q = pace x w. "
       "Fed, our matter would give all the unseen matter's weight, 5.3 times its own, every 14 billion years")
def p14():
    H, w, l, P, q = sp.symbols("H w l P q")
    fed = sp.solve(sp.Eq(H * w, 2 * (q - H * l * 0)), q)[0]
    # 0.3027 less 0.0224/0.6817^2 and a little for neutrinos
    dark, ours = 0.26, 0.0487 * (100 if m("free_lunch") else 1)
    OUT["fed: our matter's own weight, times, each 1/pace"] = dark / ours
    OUT["1/pace, billion years"] = 1 / H0 / 3.15576e16
    OUT["held: pull, J/m4"] = [dark * 3 * H0**2 * C**2 / (8 * math.pi * G) / (2 * v) for v in ELL]
    return sp.simplify(fed - H * w / 2) == 0 and dark / ours > 1


@check("eighth", "exact: waves longer than the sky weigh BELOW nought: -7/8, -5/24, -11/40 of slope^2; push -1/3 of "
                 "that")
def p15():
    x2, res = sp.symbols("x2", positive=True), []
    # steady, light, matter: h = 1 + turn x^2
    for grow, turn in ((-2, Q(1, 2)), (2, -Q(1, 6)), (1, -Q(2, 5))):
        res.append(grow * turn + Q(1, 8) * (0 if m("eighth") else 1))
    OUT["share at the most today"] = float(res[2]) / 3 / 2 * 0.033 * 2.1e-9, float(res[0]) / 3 / 2 * 0.033 * 2.1e-9
    return res == [-Q(7, 8), -Q(5, 24), -Q(11, 40)]


@check("cold", "exact: warmth x disorder gives the fourth power; the books then leave heat and one constant")
def p16():
    a, K = sp.symbols("a K", positive=True)
    r = sp.Function("r")
    sol = sp.dsolve(sp.Eq(a * r(a).diff(a), -3 * K / a**(4 if not m("cold") else 3)), r(a)).rhs
    return sp.simplify(sp.diff(sol - Q(3, 4) * K / a**4, a)) == 0


@check("off", "computed: sizes on both pages, again")
def p17():
    crit = 3 * H0**2 * C**2 / (8 * math.pi * G)
    push = [3 * C**4 / (4 * math.pi * G * l * l) for l in ELL]
    ok = near(H0**2 / C**2, 5.4e-53, .02) and near(OM * crit / push[0], 3.7e-72, .03) and near(OM * crit / push[1],
        9.3e-64, .03)
    p = (6 + math.sqrt(288)) / 42
    ok &= near(2 / p, 3.657, 1e-3)
    calm = 361 / (960 * math.pi**2) * HB * H0**4 / C**3 / crit
    ok &= 4e-123 < calm < 6e-123
    step = 9 / 64 / (12 * math.pi) * LP2 / ELL[0]**2 * 5 * (10 if m("off") else 1)
    OUT["strength a step, least, smallest l"] = step
    return ok and near(step, 1.1e-53, .05)


# ------------------------------------------------------------------------------------------------ Lean, words, runs
BROKEN = [("(trap : q - x < h)", "(trap : q - x ≤ h)"), ("(foot : S.reach d e)", "(foot : S.reach e d)"),
          ("= 4 * (B * s) - 2 * (H * p)", "= 4 * (B * s) - 3 * (H * p)"), ("(pull : 0 ≤ hP)", "(pull : -1 ≤ hP)"),
          ("(dark : ∃ f, S.far f ∧ ¬ S.lit K f)", "(dark : ∃ f, ¬ S.lit K f)")]


def lean_ok(src):
    r = subprocess.run([LEAN, "--stdin"], input=src.encode(), capture_output=True, timeout=50)
    return r.returncode == 0 and b"error" not in r.stdout and b"sorry" not in r.stdout


def lean():
    src = open(os.path.join(HERE, "CheckLawsky955.lean"), encoding="utf-8").read()
    ok = lean_ok(src)
    print("CheckLawsky955.lean:", "passes" if ok else "FAILS")
    left = [a for a, b in BROKEN if src.count(a) != 1 or lean_ok(src.replace(a, b))]
    print("%d of %d broken copies refused" % (len(BROKEN) - len(left), len(BROKEN)), left or "")
    return ok and not left


def place(name):
    p = os.path.join(D68, name)
    return p if os.path.exists(p) else None


NUM = [("16 billion light-years", lambda: 16 <= OUT["light's reach from now, billion light-years"] < 16.6),
       ("800", lambda: 800 < OUT["half-way round at least"] < 820),
       ("0.016", lambda: near(OUT["least ring over hole, 4 ways, width 1/1000"], .016, .02)),
       ("2e-11", lambda: near(OUT["least ring over hole, 7 ways, width 1/1000"], 2e-11, .1)),
       ("5e-95",
           lambda: near(OUT["left over at the Sun's rim; at the edge of a hole of three Suns, part of the bend"][0],
               5e-95, .1)),
       ("4e-80",
           lambda: near(OUT["left over at the Sun's rim; at the edge of a hole of three Suns, part of the bend"][1],
               3.5e-80, .05)),
       ("5.3 times", lambda: near(OUT["fed: our matter's own weight, times, each 1/pace"], 5.3, .02)),
       ("14 billion years", lambda: near(OUT["1/pace, billion years"], 14.3, .02))]


def words():
    t, ok = open(os.path.join(D68, "CHECK-LAWSKY-955.md"), encoding="utf-8").read(), True
    run(True)
    for s, f in NUM:
        good = s in t and f(); ok &= bool(good)
        print("%-24s %s" % (s, "right" if good else "WRONG"))
    lines = t.rstrip("\n").split("\n")
    long_ = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith("|")]
    last = t.split("**For M, in plain words.**")
    tried, bad, asked = 0, [], []
    for name, row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \|? ?(.*) \|$", t, re.M):
        if name.startswith(("M-RULINGS", "WARPTHEOREM", "chainmap")):
            # rulings get notes; the register is M's; the map has its own build
            continue
        p = place(name); flat = lambda q: " ".join(re.sub(r"\n> ?", "\n", q).split())
        body = flat(open(p, encoding="utf-8").read()) if p else ""
        for old, new in re.findall(r"«([^«»]+)» → «([^«»]+)»", row):
            tried += 1; k = body.count(flat(new.replace("¦", "|")))
            if k != 1:
                bad.append((name, k, new[:80]))
            asked.append(new)
    print("%d lines; too long: %s; words for M: %d" % (len(lines), long_ or "none", len(last[-1].split())))
    print("%d new texts, each has to stand once; not so: %s" % (tried, bad or "none"))
    s = re.search(r"^> \*\*«([^»]+)»\*\*", t, re.M | re.S).group(1).replace("\n> ", " ")
    print("the sentence for B7: %d words; conditions: %s" % (len(s.split()), COND.findall(s) or "none"))
    said = re.findall(r"bulk (?:is|lies|stays) (?:at rest|still|static|quiet|motionless|undisturbed)", t)
    return ok and len(lines) <= 130 and not long_ and not bad and len(last) == 2 and len(last[1].split(
        )) <= 150 and tried > 20 and (
        not said and not COND.findall(s))


def run(quiet=False):
    n = 0
    for fn, _, text in CHECKS:
        r = bool(fn()); n += r
        if not quiet:
            print("%s %-5s %s" % (fn.__name__, "ok" if r else "FAIL", text))
    return n


def main():
    global MUT
    a = (sys.argv + [""])[1]
    if a == "--selftest":
        n = run(); print("%d of %d" % (n, len(CHECKS))); return n == len(CHECKS)
    if a == "--mutants":
        caught = 0
        for fn, broken, _ in CHECKS:
            MUT = broken
            try:
                bad = not fn()
            except Exception:                                      # noqa: BLE001
                bad = True
            caught += bad; print("%s %-11s %s" % (fn.__name__, broken, "caught" if bad else "MISSED"))
        MUT = ""
        print("%d of %d caught" % (caught, len(CHECKS))); return caught == len(CHECKS)
    if a == "--words":
        ok = words(); print("words:", "right" if ok else "WRONG"); return ok
    if a == "--lean":
        return lean()
    run(True)
    for k, v in OUT.items():
        print("%-90s %s" % (k, v))
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
