#!/usr/bin/env python3
"""slope_839.py -- items 839 and 840: us on the slope of a stronger universe in the bulk.  Page: SLOPE-839.md.

Own code.  Read from the record, never written: warptheorem.py (imported for its rows' names and labels), the table of
the 2020 balance in t3_powerlaw_top.py, and, for one number, the hole-and-plane solver of magnetic_rows.py.
Signs: the depth runs from the far side of the summit (bend k0), over the summit, down to us (bend k1 between), and on
past us (bend k2).  s = stretch at the summit, ours 1; R = s^2 = their gravity over ours; L = the way between by ruler.
exact:    C1 the law; C2 the kinds of filling; C3 the most with both bulk numbers kept; C4 eight dimensions, three
          ways; C6 the free gap; C8 light and gravity's wave; C11 what the summit's end does; C13 the valley
computed: C5 Newton's law near us; C7 how strong the summit may be; C9 dark energy; C10 the pull on a small hole;
          C12 the bill; C14 the table; C15 M's own field on the way up; C16 the room kept
READ:     2020's balance (95 % limits); 10.607 um; the heavy field's floor 1.9 TeV; 1.4 km from the star of 1987;
          a = 9e-27 to 3e-26 and 2e-25 to 8e-25 m; a body = 2.5e28 bits
assumed:  one arrangement at rest, flat universes, thin planes, the way between held stiff (C5, C7), 638's walls
Run: python3 slope_839.py [--selftest | --mutants | --tsv]
"""
import contextlib
import io
import itertools
import json
import math
import os
import re
import sys
import warnings

import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import iv, ive, kv, kve

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
LEM = os.path.join(D68, "lemmas")
MUT, CACHE = set(), {}
G, C, HB, QE, EPS = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 8.8541878128e-12
LP2 = HB * G / C ** 3
ELL, WALL = (0.667e-9, 10.607e-6), ((9e-27, 3e-26), (2e-25, 8e-25))
TEV4, BODY, RHO_DE, STAR = 2.0852e49, 2.5e28, 5.25e-10, 1400.0
X = math.sqrt(2) - 1                                   # the slope between over the slope beyond where most is allowed


# ---------------------------------------------------------------- the law
def room(k0, k1, k2, R):
    """the full wave's room by our metre: G5 = G x room"""
    return R / (2 * k0) + (R - 1) / (2 * k1) + 1 / (2 * k2)


def push(k0, k1, k2, R):
    """our plane's push, J/m^3 (lengths in m)"""
    return 3 * C ** 4 / (8 * math.pi * G) * (k2 - k1) / room(k0, k1, k2, R)


def like(ell):
    return 3 * C ** 4 / (4 * math.pi * G * ell ** 2)


def c1():
    """a smooth plane on a slope solves every equation: P = Pc + Pm sin u.  G and the two pushes come out of it"""
    y, c, f, K, Pc, Pm, k0, k1, k2, L = sp.symbols("y c f K Pc Pm k0 k1 k2 L", positive=True)
    u = 2 * sp.atan(sp.tanh(c * y / 2))                                 # u' = c cos u
    sn = sp.tanh(c * y)
    P = Pc + Pm * sn
    pm = f ** 2 * c                                                     # Pm must be f^2 c
    du = c / sp.cosh(c * y)
    dA = -K / 3 * P
    V = pm ** 2 / sp.cosh(c * y) ** 2 / (2 * f ** 2) - 2 * K / 3 * P ** 2 * (1 if "c1" not in MUT else 1.1)
    e1 = sp.diff(dA, y) + K / 3 * f ** 2 * du ** 2
    e2 = 6 * dA ** 2 - K * (f ** 2 * du ** 2 / 2 - V)
    F = sp.Rational
    num = {y: F(37, 100), c: F(13, 10), f: F(4, 5), K: F(9, 10), Pc: F(21, 10)}
    ok = all(abs(float(e.subs({Pm: pm}).subs(num).evalf(30))) < 1e-20
             for e in (e1, e2))
    ok &= abs(float((sp.diff(u, y) - du).subs({y: 0.4, c: 1.2}).evalf(20))) < 1e-12
    s = sp.symbols("s", positive=True)
    vol = (sp.integrate(sp.exp(2 * k1 * L) * sp.exp(-2 * k0 * y), (y, 0, sp.oo))
           + sp.integrate(sp.exp(2 * k1 * y), (y, 0, L)) + sp.integrate(sp.exp(-2 * k2 * y), (y, 0, sp.oo)))
    ok &= sp.simplify(vol - (s ** 2 / (2 * k0) + (s ** 2 - 1) / (2 * k1) + 1 / (2 * k2)).subs(s, sp.exp(k1 * L))) == 0
    ok = bool(ok)
    # the force on our plane: the step of the push across the depth = 2 x plane's push x (k1 + k2)
    ok &= sp.simplify(6 * (k2 ** 2 - k1 ** 2) / K - 2 * (3 * (k2 - k1) / K) * (k1 + k2)) == 0
    return ok, "plane's push 3(k2-k1)/K, summit's 3(k0+k1)/K; room = R/2k0 + (R-1)/2k1 + 1/2k2; the smooth " \
        "plane solves " \
        "all equations"


# ---------------------------------------------------------------- which fillings
def kinds():
    """every field told by the set S of the eight directions it turns through (0 is time, 1 to 3 ours, 4 the depth, 5 to
    7 the walls').  Weight and pushes in units of half its strength squared"""
    out = []
    for bits in itertools.product((0, 1), repeat=8):
        sgn = -1 if bits[0] else 1
        T = [sgn * (1 if b else -1) for b in bits]                      # T^M_M; weight = -T^t_t
        if "c2" in MUT:
            T[0] = -1
            T = [T[0]] + [1 if b else -1 for b in bits[1:]]             # forgets time's sign
        flat = len({T[0], T[1], T[2], T[3]}) == 1
        out.append((bits, flat, -T[0], T[4]))
    return out


def c2():
    k = kinds()
    flat = [q for q in k if q[1]]
    whole = all(sum(q[0][:4]) in (0, 4) for q in flat)
    up = sorted("".join(map(str, q[0])) for q in flat if q[3] > 0)
    ok = len(flat) == 32 and whole and all(q[2] == 1 for q in k) and all(q[2] + q[3] >= 0 for q in k) and len(up) == 16
    ok &= "11110000" in up and "00001100" in up and "00001111" in up and "00000110" not in up and "11111111" not in up
    # lines that turn through two walls' directions can't lie alike at all depths in 638's shape
    z, w, v, l, a = sp.symbols("z w v l a", positive=True)
    H = 1 + z / l + w / a + v / a
    ok &= sp.simplify(sp.diff(sp.log(H ** 4), z, w)) != 0
    return ok, "%d of 256 kinds keep the universes flat: those that turn through none or all four of our directions; " \
        "%d of them push across the depth, %d pull" % (len(flat), len(up), len(flat) - len(up))


# ---------------------------------------------------------------- the most with both numbers kept
def c3():
    """G of any plane <= G5 x deepest bend.  With G5 = G l and nothing deeper than 1/l: R = 1 at the most. 
    With a filling
    that deepens: beyond us only, 3/2; beyond the summit too, 3; everywhere, no end"""
    rng = np.random.default_rng(3)
    ok = True
    for _ in range(4000):
        k0, k1, k2 = rng.uniform(0.01, 1, 3)
        k1 = min(k1, k2 * 0.999)
        R = math.exp(rng.uniform(0, 8))
        ok &= R / room(k0, k1, k2, R) <= (1 if "c3" not in MUT else 0.5) + 1e-12

    def most(k0, k1, k2):
        return brentq(lambda R: room(k0, k1, k2, R) - 1, 1 - 1e-9, 1e9)
    a, b, e = most(1, 1, 1e9), most(1e9, 1, 1e9), most(1e6, 1e5, 1e6)
    ok &= abs(a - 1.5) < 1e-6 and abs(b - 3) < 1e-6 and e > 1e4
    return ok, "no filling, or one that weighs: 1; deeper beyond us only: %.2f; beyond the summit too: %.2f; " \
        "between as " \
        "well: %.0f and on" % (a, b, e)


# ---------------------------------------------------------------- eight dimensions
def ricci8(al, be):
    """R_MN of (dx^2 + dz^2 + dw^2)/H^2, H = 1 + al z + be1 w1 + be2 w2 + be3 w3, by brute force, as a number times g"""
    q = sp.symbols("t x1 x2 x3 z w1 w2 w3")
    H = 1 + al * q[4] + sum(b * v for b, v in zip(be, q[5:]))
    sig = [-1] + [1] * 7
    g = [s / H ** 2 for s in sig]
    gi = [1 / v for v in g]

    def chris(i, j, k):
        r = 0
        if i == j:
            r += sp.diff(g[i], q[k])
        if i == k:
            r += sp.diff(g[i], q[j])
        if j == k:
            r -= sp.diff(g[j], q[i])
        return r * gi[i] / 2
    Gam = [[[chris(i, j, k) for k in range(8)] for j in range(8)] for i in range(8)]
    at = {q[0]: 0, q[1]: 0, q[2]: 0, q[3]: 0, q[4]: sp.Rational(1, 3), q[5]: sp.Rational(1, 5), q[6]: sp.Rational(2, 7),
          q[7]: sp.Rational(1, 11)}
    out = []
    for j, k in ((0, 0), (1, 1), (4, 4), (5, 5), (7, 7), (4, 5), (5, 6)):
        r = sum(sp.diff(Gam[i][j][k], q[i]) - sp.diff(Gam[i][j][i], q[k]) for i in range(8))
        r += sum(Gam[i][i][m] * Gam[m][j][k] - Gam[i][k][m] * Gam[m][j][i] for i in range(8) for m in range(8))
        r = sp.nsimplify(r.subs(at)) if r != 0 else sp.Integer(0)
        out.append(sp.simplify(r / g[j].subs(at)) if j == k else sp.simplify(r))
    return out


def c4():
    """three ways to the same slope.  Each room of the bulk: R_MN = -7 (depth's slope^2 + walls' slopes^2) g_MN.
    (i), (ii): depth's slope steps, walls alike.  (iii): one constant, the walls' slope steps, our plane leans"""
    F = sp.Rational
    k1, k2, b1 = F(1, 5), F(1, 2), F(3)
    b2 = sp.sqrt(b1 ** 2 - (k2 ** 2 - k1 ** 2) / 3)
    if "c4" in MUT:
        b2 = b1
    r1 = ricci8(-k1, [F(3), F(2), F(5, 2)])
    ok = all(v == -7 * (k1 ** 2 + 9 + 4 + F(25, 4)) for v in r1[:5]) and r1[5:] == [0, 0]
    K1, K2 = k1 ** 2 + 3 * b1 ** 2, k2 ** 2 + 3 * b2 ** 2
    ok &= sp.simplify(K1 - K2) == 0 and bool(b2 < b1)
    # the plane lies where both heights agree: z (k2 - k1) = (sum w)(b1 - b2), so it leans; both sides bend alike on it
    d = [k2 - k1, b2 - b1, b2 - b1, b2 - b1]
    n1 = k1 * d[0] + b1 * sum(d[1:])
    n2 = k2 * d[0] + b2 * sum(d[1:])
    ok &= sp.simplify(n1 + n2) == 0                                     # across its own lean: like sides, exactly
    kk = [(X / l, 1 / l) for l in ELL]
    hair = [[(q[1] ** 2 - q[0] ** 2) * a * a / 6 for a in w] for q, w in zip(kk, WALL)]
    lean = [[(q[1] + q[0]) * a / 6 for a in w] for q, w in zip(kk, WALL)]
    CACHE["hair"], CACHE["lean"] = hair, lean
    ok &= 1e-35 < hair[0][0] < 1e-34 and 1e-41 < hair[1][0] < 1e-39
    return ok, "one constant to the letter: walls push less beyond us by %.1e to %.1e; %.1e to %.1e, our plane " \
        "leans by " \
        "%.0e to %.0e; %.0e to %.0e" % (tuple(hair[0]) + tuple(hair[1]) + tuple(lean[0]) + tuple(lean[1]))


# ---------------------------------------------------------------- Newton's law near us
def table():
    if "tab" not in CACHE:
        src = open(os.path.join(LEM, "t3_powerlaw_top.py"), encoding="utf-8").read()
        t = re.search(r'TABLE_11_4 = """(.*?)"""', src, re.S).group(1)
        r = np.array([[float(v) for v in q.split()] for ln in t.splitlines() for q in ln.split("|")])
        CACHE["tab"] = (r[:, 0] * 1e3, r[:, 3])                          # range in um, 95 % limit
    return CACHE["tab"]


def limit(lam):
    la, al = table()
    s = math.log(al[0] / al[1]) / (1 / la[0] - 1 / la[1])
    return np.where(lam < la[0], al[0] * np.exp(np.minimum(s * (1 / lam - 1 / la[0]), 600)),
                    np.exp(np.interp(np.log(lam), np.log(la), np.log(al))))


def stiff(q, k0, k1, k2, R):
    """how our plane answers a pull of wave number q (complex allowed): both sides' answers added"""
    right = q * kv(1, q / k2) / kv(2, q / k2)
    s = math.sqrt(R)
    q0 = q / s
    E = q0 * kve(1, q0 / k0) / kve(2, q0 / k0)
    if R - 1 < 1e-12:
        return right + E
    a = (q0 * kv(1, q0 / k1) + E * kv(2, q0 / k1)) / (q0 * iv(1, q0 / k1) - E * iv(2, q0 / k1))
    x = q / k1
    return right + q * (a * iv(1, x) - kv(1, x)) / (a * iv(2, x) + kv(2, x))


def swings(m, k0, k1, k2, R):
    q = -1j * m * (1 + 1e-9j)
    return 2 * m / math.pi * np.abs(np.imag(1 / stiff(q, k0, k1, k2, R)))


def loud(k0, k1, k2, R, n=30000):
    """how loud the second pull is in the 2020 balance, 1 = its 95 % limit; lengths in um; the way between held"""
    m = np.geomspace(1e-4, 3.0, n)
    f = 4 / 3 if "c5" not in MUT else 1.0
    return np.trapezoid(f * room(k0, k1, k2, R) * swings(m, k0, k1, k2, R) / limit(1 / m), m)


def top():
    """as loud as the record's own top, 10.607 um with like sides, HUST's 68 %"""
    if "top" not in CACHE:
        k = 1 / 10.607
        CACHE["top"] = loud(k, k, k, 1.0)
    return CACHE["top"]


def longest(R, r):
    """the longest reach between (um) for outer sides r times steeper"""
    return brentq(lambda l: loud(r / l, 1 / l, r / l, R) - top(), 2, 900, xtol=0.05)


def c5():
    k, r = 1 / 10.607, 1500.0
    m = np.geomspace(1e-6, 0.03, 40000)
    a = 4 / 3 * (1.0 if "c5" not in MUT else 0.75)
    far = np.trapezoid(a * room(k, k, k, 1) * swings(m, k, k, k, 1) * np.exp(-m * r), m)
    ok = abs(far / (2 / 3 * 10.607 ** 2 / r ** 2) - 1) < 0.01
    ks = (0.11, 0.05, 0.2)
    far = np.trapezoid(a * room(*ks, 3) * swings(m, *ks, 3) * np.exp(-m * r), m)
    want = (1 / ks[2] ** 3 + 1 / ks[0] ** 3) / (3 * room(*ks, 3)) / r ** 2
    ok &= abs(far / want - 1) < 0.02
    ok &= abs(float(np.real(stiff(1e-4, *ks, 3))) / 1e-8 / room(*ks, 3) - 1) < 1e-4
    ok &= 0.17 < top() < 0.19
    rows = [(R, longest(R, 20), longest(R, 1 / X)) for R in (1.1, 2, 10, 100, 1e4)] if "c5" not in MUT else []
    CACHE["reach"] = rows
    if rows:
        ok &= abs(rows[1][1] - 179.5) < 1 and abs(rows[1][2] - 42.6) < 0.5
    return ok, "far off: (1/k2^3 + 1/k0^3)/(3 room r^2); longest reach between, um (outer sides 20; 2.4 times " \
        "steeper) " + \
        "; ".join("R %g: %.0f, %.0f, summit %.0f, %.0f off" % (R, a, b, a * math.log(R) / 2, b * math.log(R) / 2)
                  for R, a, b in rows)


# ---------------------------------------------------------------- the free gap
def c6():
    """two-slope action: [a s^2 - b] R(g)/2K + 6a (ds)^2/2K, a = (1/k0 + 1/k1)/2, b = (1/k1 - 1/k2)/2"""
    a, b, s = sp.symbols("a b s", positive=True)
    Phi = a * s ** 2 - b
    kin = 6 * a / sp.diff(Phi, s) ** 2                                  # of (d Phi)^2
    w = sp.simplify(-kin * Phi)                                         # Brans-Dicke's number at our plane
    if "c6" in MUT:
        w = -w
    ok = sp.simplify(w + sp.Rational(3, 2) * (1 - b / (a * s ** 2))) == 0
    ok &= sp.simplify(w.subs(b, a) - sp.Rational(3, 2) * (1 / s ** 2 - 1)) == 0      # the known two-plane form
    strength = sp.simplify(1 / (2 * w + 3))
    ok &= sp.simplify(strength - a * s ** 2 / (3 * b)) == 0
    # at the summit: nearly plain gravity
    f = sp.lambdify((a, b, s), strength)

    def al(R):
        return f((1 + 1 / X) / 2, (1 / X - 1) / 2, math.sqrt(R))
    CACHE["alpha"] = al
    la, lim = table()

    def hide(R):
        return brentq(lambda l: float(limit(np.array(l))) * top() - al(R), 1.0, 300)
    CACHE["hide"] = hide
    return ok, "left free, the way between pulls %.1f times gravity at R 2, %.0f at 100: light's bending all " \
        "wrong. Held, " \
        "its wave may reach %.0f um at R 2, %.0f at 100" % (al(2), al(100), hide(2), hide(100))


# ---------------------------------------------------------------- how strong may the summit be
def heavy(sig, g):
    """the heavy field's weight in TeV at push sig and strength g (659)"""
    return (g * sig / 2 / TEV4) ** 0.25


GMOST = (46 / heavy(like(ELL[1]), 1)) ** 4


def strongest(lc, g, x=None, newton=True):
    """the largest R with nothing in the bulk deeper than 1/lc, our plane's heavy field at 1.9 TeV or more, the
    room under
    the star's 1.4 km, and the second pull no louder than today's top"""
    floor = 2 * 1.9 ** 4 / g * TEV4 * (1 if "c7" not in MUT else 0.01)
    best = (1.0, None, None)
    for r in ([x] if x else (0.3, X, 0.55, 0.7, 0.8, 0.88, 0.93, 0.96)):
        k = 1 / lc

        def why(lR, r=r):
            R = math.exp(lR)
            if push(k, r * k, k, R) < floor:
                return "push"
            if room(k, r * k, k, R) > STAR:
                return "star"
            if newton and lc > 3e-6 and loud(k * 1e-6, r * k * 1e-6, k * 1e-6, R, 4000) > top():
                return "balance"
        if why(1e-4):
            continue
        lo, hi = 1e-4, 60.0
        while hi - lo > 0.01:
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if why(mid) else (mid, hi)
        if math.exp(lo) > best[0]:
            best = (math.exp(lo), r, why(hi))
    return best


def c7():
    ok = abs((1 - X) * 2 * X / (1 + X) / 2 - X * X) < 1e-12             # the best slope: push = (3 - 2 root 2) like/R
    ok &= all((1 - x) * x / (1 + x) <= X * X + 1e-12 for x in np.linspace(0.01, 0.99, 99))
    rows = [(l, strongest(l, 1), strongest(l, GMOST)) for l in (ELL[0], 1e-6, ELL[1])]
    CACHE["most"] = rows
    CACHE["steep"] = [(l, strongest(l, 1, 0.87)[0], strongest(l, GMOST, 0.87)) for l in (ELL[0], ELL[1])]
    ok &= 1.5e10 < rows[0][1][0] < 2.5e10 and 1e12 < rows[0][2][0] < 3e12 and 70 < rows[2][1][0] < 90 \
        and 4e3 < rows[2][2][0] < 7e3
    l5 = (STAR * LP2) ** (1 / 3)
    CACHE["ever"] = STAR / (4 * l5)
    return ok, "strongest summit, heavy field at strength one; at its most: " + "; ".join(
        "bulk %.3g m: %.2g (%s); %.2g (%s)" % (l, a[0], a[2], b[0], b[2]) for l, a, b in rows) + \
        "; with k1 0.87 k2: %.1g, %.1g; %.0f, %.1g; bulk's constant free: %.0e" % (
            CACHE["steep"][0][1], CACHE["steep"][0][2][0], CACHE["steep"][1][1], CACHE["steep"][1][2][0], CACHE["ever"])


# ---------------------------------------------------------------- light, gravity's wave
def c8():
    """light held by cos^2 of the heavy field's angle: its share across our plane has no bend in it; gravity's full wave
    has rest mass nought at any slope, and a line down the depth that turns in our directions splits the two"""
    y, c, Pc, Pm, K = sp.symbols("y c Pc Pm K", positive=True)
    A = -K / 3 * (Pc * y + Pm / c * sp.log(sp.cosh(c * y)))
    weight = sp.exp(4 * A) * sp.exp(-4 * A) / sp.cosh(c * y) ** 2       # volume x two metres of light's lines
    if "c8" in MUT:
        weight = sp.exp(2 * A) / sp.cosh(c * y) ** 2
    ok = sp.simplify(sp.diff(weight, Pc)) == 0 and sp.integrate(sp.simplify(weight), (y, -sp.oo, sp.oo)) == 2 / c
    ok &= abs(complex(stiff(1e-7, 0.1, 0.05, 0.2, 5))) < 1e-12          # nothing resists a wave without rest mass
    return ok, "light is held as before, exactly; gravity's wave goes at light's speed for every filling that " \
        "keeps us flat"


# ---------------------------------------------------------------- dark energy
def c9():
    """an offset at the summit counts R^2 on our plane; the unrest shut in between, five swings, in the flat drawing"""
    s, H, z = sp.symbols("s H z", positive=True)
    z5 = float(sp.zeta(5))
    per = -5 * 3 * z5 / 8                                               # in hbar c/(16 pi^2 w^4)
    if "c9" in MUT:
        per = -per * 10

    def unrest(w):
        return per * HB * C / (16 * math.pi ** 2 * w ** 4)
    w = brentq(lambda v: abs(unrest(v)) - RHO_DE, 1e-7, 1e-3)
    ok = 2.5e-5 < w < 3.5e-5 and unrest(1e-5) < 0
    between = [1 / X * l * (1 - 1 / math.sqrt(2)) for l in ELL]
    CACHE["unrest"] = [unrest(v) for v in between]
    CACHE["w"] = w
    return ok, "a gap under %.0f um (flat drawing) leaves more unrest than all our dark energy: at R 2, %.1e; " \
        "%.1e J/m^3. " \
        "The summit's push must fit to our dark energy over R^2" % (w * 1e6, *CACHE["unrest"])


# ---------------------------------------------------------------- the pull on a small hole
def pull(k1, k2):
    """in 4 pi x push x r_h^2, down the slope; like sides 0; 671's two to one is pi/24"""
    return math.pi / 8 * (k2 + k1) / (k2 - k1)


def solver():
    if "mr" not in CACHE:
        sys.path.insert(0, LEM)
        with contextlib.redirect_stdout(io.StringIO()):
            import magnetic_rows as mr
        CACHE["mr"] = mr
    return CACHE["mr"]


def charges(ell, p, R=2.0, e=None):
    """the least field that can hold it (record's solver), and the count of charges for a body on the example slope"""
    mr = solver()
    if e is None:
        def most(e):
            best = -9
            for d in (24, 20, 17, 15, 14):
                try:
                    best = max(best, mr.meets(d, e)[0])
                except ValueError:
                    break
            return best
        e = brentq(lambda v: most(v) - p, 0.6, 3, xtol=0.01)
    k = 1 / ell
    v = room(k, X * k, k, R)
    rh = (2 * BODY * math.log(2) / math.pi ** 2 * LP2 * v) ** (1 / 3)
    field = math.sqrt(2 * e * push(k, X * k, k, R) / (EPS * C * C))
    return e, field * 4 * math.pi * rh ** 2 / (2 * math.pi * HB / QE), rh, 2 / math.sqrt(rh * (1 + X) * k)


def c10():
    p = pull(X, 1) if "c10" not in MUT else math.pi / 8 * (1 - X) / (1 + X)
    ok = abs(pull(-0.5, 1) - math.pi / 24) < 1e-12 and abs(p - math.pi / 8 * (1 + math.sqrt(2))) < 1e-12
    ok &= abs(pull(-1, 1)) < 1e-15
    res = [charges(l, p) for l in ELL] if ok else [(0, 0, 0, 0)] * 2
    CACHE["pull"] = (p, res)
    ok = ok and 0.9 < res[0][0] < 1.2 and 5e7 < res[1][1] < 3e8
    return ok, "pull %.2f (two to one 0.13, like sides 0), never under %.2f; a body needs %.1e; %.1e charges; " \
        "unheld it is " \
        "off in %.0e; %.0e of its clocks" % (p, math.pi / 8, res[0][1], res[1][1], res[0][3], res[1][3])


# ---------------------------------------------------------------- the summit's end
def after(r, x=X):
    """our gravity at r (in 1/k2) once the summit's push is gone and the depth rises for ever on that side,
    over before"""
    m = np.geomspace(1e-5, 60 / r, 40000)
    q = -1j * m * (1 + 1e-9j)
    d = q * iv(1, q / x) / iv(2, q / x) + q * kv(1, q) / kv(2, q)
    now = np.trapezoid(2 * m / math.pi * np.abs(np.imag(1 / d)) * np.exp(-m * r), m)
    was = 1 / room(1, x, 1, 2) + np.trapezoid(swings(m, 1, x, 1, 2) * np.exp(-m * r), m)
    return now / was


def c11():
    x = X
    grown = [sum(math.exp(2 * x * y) * 0.01 for y in np.arange(0, n, 0.01)) for n in (10, 20)]
    ok = grown[1] > 50 * grown[0]                                       # the room runs off: no plane's own gravity
    gone = [after(r) for r in (1, 3, 10)]
    ok &= 0.4 < gone[0] < 0.6 and gone[2] < 1e-3
    news = [1 / X * l * (1 - 1 / math.sqrt(2)) / C for l in ELL]
    # push and filling both gone: like sides at depth k2, our push fits only half the difference
    h2 = 1 - ((1 - x) / 2) ** 2 if "c11" not in MUT else ((1 - x) / 2) ** 2 - 1
    ok &= h2 > 0 and all(1 - ((1 - q) / 2) ** 2 > 0 for q in np.linspace(0, 1, 50))
    fall = [math.pi / 2 * l / C / math.sqrt(abs(h2)) for l in ELL]
    # a slow change: d ln G = -(2 a R/room) d(k1 L)
    a = (1 + 1 / x) / 2
    drift = 1e-13 / (2 * a * 2 / room(1, x, 1, 2))
    CACHE["end"] = (gone, news, fall, drift)
    return ok, "push gone: news in %.1e; %.1e s, then our gravity is %.2f, %.2f, %.0e of itself at 1, 3, 10 " \
        "reaches; push " \
        "and magnetism gone: our sky falls in within %.1e; %.1e s" % (*news, *gone, *fall)


# ---------------------------------------------------------------- the bill
def c12():
    """floor 4E at the narrow spot, by the clocks of the place; read from a plane at stretch 1 it counts s
    times as much"""
    s = math.sqrt(2) if "c12" not in MUT else 1 / math.sqrt(2)
    scale = (room(1, X, 1, 2)) ** (-1 / 3)                              # E over the record's, same l
    kb = 3 * math.pi * C ** 4 / 8 / G
    E = []
    for l in ELL:
        v = l * room(1, X, 1, 2)
        rh = (2 * BODY * math.log(2) / math.pi ** 2 * LP2 * v) ** (1 / 3)
        E.append(kb * rh ** 2 / v)
    ok = abs(4 * s - 5.657) < 1e-3 and abs(scale - 0.7175) < 1e-3 and 1e19 < E[0] < 1.3e19
    CACHE["bill"] = (scale, E)
    return ok, "R 2, in E read here: spot at our end 4, at the summit's %.2f, there and home 8 to %.1f; their " \
        "clocks read " \
        "%.2f and 4; E itself is %.2f of the record's, a body's %.1e; %.1e J" % (4 * s, 8 * s, 4 / s, scale, *E)


# ---------------------------------------------------------------- the valley
def c13():
    """weight + push across the depth, for any mix of ordinary fields: never below nought.  A valley asks for it"""
    rng = np.random.default_rng(13)
    k = [q for q in kinds() if q[1]]
    low = 9.0
    for _ in range(2000):
        w = rng.uniform(0, 1, len(k)) * (1 if "c13" not in MUT else rng.choice([-1, 1], len(k)))
        v = rng.normal()                                                # any energy of place: weight v, push -v
        low = min(low, sum(a * (q[2] + q[3]) for a, q in zip(w, k)) + v - v)
    ok = low >= -1e-12
    ask = [-(3 * C ** 4 / (8 * math.pi * G * l)) * 2 / l for l in ELL]   # two like slopes: -3 (ka + kb)/K, J/m^3
    have = [-5 * 5 * 3 * float(sp.zeta(5)) / 8 * HB * C / (16 * math.pi ** 2 * l ** 4) for l in ELL]
    short = [a / h for a, h in zip(ask, have)]
    CACHE["valley"] = (ask, short)
    ok &= all(s > 1e50 for s in short)
    return ok, "a valley asks %.1e; %.1e J/m^3 below nought in all; no field of the ordinary sign gives any; " \
        "gravity's own " \
        "unrest falls short %.0e; %.0e times" % (*ask, *short)


# ---------------------------------------------------------------- M's own field on the way up
def c15():
    """the separate field's mass^2 is -2.51 to -2.98 over l^2 (702).  Where the bulk bends less it may be under
    its floor,
    -4 k1^2: then it runs off by itself once the way is long enough (both planes shutting it out: the longest
    there is)"""
    out = []
    for m2 in (2.51, 2.98):
        least = math.sqrt(m2) / 2
        nu = math.sqrt(m2 / X ** 2 - 4)
        # check by the wave itself: rest mass nought, shut at both ends
        y = np.linspace(0, math.pi / nu, 20001)
        h = np.exp(2 * y) * np.sin(nu * y)
        res = (np.gradient(np.gradient(h, y), y) - 4 * np.gradient(h, y)
               + m2 / X ** 2 * h * (1 if "c15" not in MUT else 1.3))
        out.append((least, math.exp(2 * math.pi / nu), np.abs(res[50:-50]).max() / np.abs(h).max() / nu ** 2))
    ok = all(q[2] < 1e-3 for q in out) and 0.78 < out[0][0] < 0.8 and 0.85 < out[1][0] < 0.87 and 5 < out[1][1] < 6.5
    CACHE["floor"] = out
    return ok, "safe at any R if k1 is over %.2f to %.2f of k2; at 0.41 only up to R %.1f to %.1f" % (
        out[0][0], out[1][0], out[1][1], out[0][1])


# ---------------------------------------------------------------- the room kept as it is
def c16():
    """every reach shrunk alike until the room is l again: then G, G5, E and every small hole are the record's.  The
    second reader's shape is k0 = k1 = k2/2; the example is k0 = k2, k1 = 0.41 k2"""
    out = []
    for k0, k1, k2 in ((0.5, 0.5, 1.0), (1.0, X, 1.0)):
        v = room(k0, k1, k2, 2.0) * (1 if "c16" not in MUT else 0.5)
        far = (1 / k2 ** 3 + 1 / k0 ** 3) / 2 / v ** 3                  # of today's extra pull far off
        ours = (k2 - k1) * v / 2                                        # our push over the record's
        wide = brentq(lambda l: loud(k0 * v / l, k1 * v / l, k2 * v / l, 2.0, 8000) - top(), 5, 400, xtol=0.05)
        hair = [[(v * v - 1) * a * a / 6 / l ** 2 for a in w] for l, w in zip(ELL, WALL)]
        out.append((v, far, ours, wide, v * v, hair, math.log(2) / 2 / k1 / v))
    big = [l / 4 / (l * LP2) ** (1 / 3) / ((1 + 1 / X) / 2) for l in ELL]      # reaches down to four least lengths
    CACHE["kept"] = (out, big)
    ok = abs(out[0][0] - 3.5) < 1e-9 and abs(out[1][0] - 2.7071) < 1e-3 and all(q[3] > 30 and q[1] < 0.2 for q in out)
    ok &= X * out[1][0] > 0.87 and 1e16 < big[0] < 3e16
    return ok, "reader's; example: reaches 1/%.2f; 1/%.2f, our push %.2f; %.2f, extra pull far off %.2f; %.2f of " \
        "today's, " \
        "room allowed up to %.0f; %.0f um, walls a hair less everywhere (example) %.0e to %.0e; %.0e to %.0e; most R " \
        "%.0e; %.0e" % (out[0][0], out[1][0], out[0][2], out[1][2], out[0][1], out[1][1], out[0][3], out[1][3],
                  *out[1][5][0], *out[1][5][1], *big)


# ---------------------------------------------------------------- the table of results
H, N, F, W = "holds as is", "holds, number or ground changes", "falls as worded", "wants new work"
ROWS = {
    "G1": (W, "both ends' laws hold with the room V for l; its middle goes with GMID"),
    "G2": (N, "E(N) at the small end by V^(-1/3): 0.72 of the figure"),
    "G3": (W, "r_h by V^(1/3), 1.39 times; r0 as is; the family between goes with GMID"),
    "H1": (H, "G5 is still one, and a wide hole's area counts with our G (exact at leading order)"),
    "H3": (N, "l5 = (V l_P^2)^(1/3), 1.39 times"),
    "H2": (H, ""),
    "H2tu": (N, "the hole sits off the middle: trace 0.27 to 0.97 r_h for 1 to 12 times the least charge"),
    "H2txs": (H, "one G5"),
    "H2tx": (W, "a hole wider than the way to the summit lies in both universes"),
    "O1a": (H, ""), "O1bs": (H, ""), "O1cs": (H, ""), "O1b": (H, ""), "O1c": (H, ""),
    "O2": (N, "surface gravity c^2/r_h: 0.72 at the small end"),
    "O3s": (N, "held only by charges: 2e9; 7e7 for a body, not none; 16,000"),
    "O3": (W, "one of the three on like sides: its argument goes"),
    "O3gs": (N, "but for the hole's own slide, which now has a steady pull, 0.95"),
    "O3g": (W, "its clause on opposite motion is for like sides"),
    "Z1q": (F, "'our plane is q = 1' fails; the law is K tau = -(1/k1 - 1/k2)/2 R4 + R5'/(2 k2) - R5''/(2 k1), (k,k): "
            "the sign of R4 is turned"),
    "Z1ts": (N, "the bulk's zero holds; our plane's own reading isn't zero off the middle"),
    "Z1t": (W, "with B2t"), "Z2rs": (F, "the two readings differ, as at 676"), "Z2r": (W, "with M1"),
    "Z3a": (H, ""), "Z3bs": (H, "r_h and clocks 1.39 times"), "Z3b": (H, ""), "Z3q": (H, ""),
    "Z3c": (N, "needs the way to the summit held, and their matter ordinary"),
    "Z3d": (H, "it reads the sum"),
    "B1": (N, "side by side, each with its own bend"), "B2": (H, "one side at a time"),
    "B2ts": (F, "Tangherlini holds; 'the plane totally geodesic' doesn't"),
    "B2t": (W, "a wide hole's bulk with a second plane in it"),
    "B3s": (N, "with the charges"), "B3": (W, "with B2t"),
    "B4a": (H, "two sides, one end each; the summit's sky is in our bulk with one gravity"),
    "B4ds": (N, "with the charges"), "B4d": (W, "with B2t"),
    "B5a": (N, "our push 3(k2 - k1)/K is above nought; 0.11 of the figure; 'holds its own gravity' is no longer "
     "true of us"),
    "B5cs": (H, "position n's"), "B5c": (H, "position n's"), "B5pu": (H, ""), "B5px": (H, ""),
    "B5b": (H, "a smooth plane on a slope keeps it at every point (exact)"),
    "B6": (F, "our sides aren't alike: 1/G = V/G5 in its place; leaks k2 and -k1"),
    "B6'": (W, "push and offset no longer fix our universe, the push gives k2 - k1 only; a definition, so M's to word"),
    "B8": (H, ""), "B9": (N, "each stretch by itself; in way (iii) a steps by 1e-35 to 1e-40"),
    "B10": (H, "it is the law of way (i)"), "B7": (H, ""), "I1": (H, ""), "I2": (H, ""),
    "I3s": (N, "with the charges"), "I3": (W, "with CLOSE and GMID"),
    "E1us": (N, "with the charges; the share to the bulk to be run again"),
    "E1u": (F, "a hole wider than the way to the summit shines into their light too, half if they have as many kinds"),
    "E2us": (H, ""), "E2u": (H, ""), "E1xs": (N, "with the charges; the far side takes another share"),
    "E1x": (F, "as E1u"), "E2xs": (H, ""), "E2x": (H, ""),
    "E3": (N, "0.72 of the figure: under the ceiling"),
    "E4rs": (N, "our plane's reading, to be run again"), "E4r": (W, "with M1"),
    "R0": (H, ""), "R1": (H, ""), "R2": (H, ""), "R3": (H, ""), "R4": (H, ""), "R5": (H, ""), "R6": (H, ""),
    "RECON": (H, ""), "ENCODE": (H, ""),
    "M1s": (N, "read off the middle"), "M1": (W, "eq. (17) with a summit in reach"),
    "M1P2xs": (H, "position n's own outside"), "M1P2x": (W, "with M1"),
    "FARs": (W, "a surface round the hole now has to close over the summit"), "FAR": (W, "the same"),
    "WRITEs": (N, "with the charges; clocks 1.39 times"), "WRITE": (W, "one of the three on like sides"),
    "ARRIVALs": (N, "the charges have to be in within 1e4; 3e5 clocks"), "ARRIVAL": (H, ""),
    "G0s": (F, "without a charge there is no still small corridor on a slope"),
    "GMID": (W, "one of the three on like sides"),
    "SETTLEs": (N, "it settles off the middle"), "SETTLE": (W, "asks a formation alike on both sides"),
    "SETTLEa": (W, "its large end with SETTLE"),
    "CLOSEs": (N, "with the charges; life in clocks as is, clocks 1.39 times"),
    "FACE2s": (N, "energy 0.72"), "CLOSE": (F, "as E1u: a shorter life"), "FACE2": (H, ""),
    "SOURCEs": (N, "aim at a point 1.39 times wider"), "SOURCE": (N, "the seed to be run again"),
    "QB": (H, ""),
    "MB": (N, "the least charge is no longer that of our plane's own part: 2e9; 7e7 for a body; rest off the middle"),
    "RL": (H, ""),
}
PAGES = [
    ("HEAVY-659, OURPLANE-660", F, "the wave of the field across our plane is the same (exact); 'closed, one "
     "full turn, one "
     "bulk both sides' isn't: its two rest places lie at unlike heights. Second leak 2.58 to be run again"),
    ("656, 785 (rulings)", H, "what leaks in is our gravity: 1/G = V/G5"),
    ("GRAVLEAK-650, CELLS-702 (k_n/k = G_n/G)", F, "two leaks a plane; 'twice our G has half our l' isn't so in "
     "one bulk"),
    ("CELLS-702, one G5", H, "exact; in way (iii) to 1 part in 1e34 or better"),
    ("QUIET-654, ZERO-665, COPIES-667 (six copies)", W, "the mirror in the depth goes: only the first two pushes stay "
     "forbidden (669), and the near side ends at the summit"),
    ("INSIDE-702 (l up to 10.7 um by dark energy)", F, "needs like sides; 670's way, height 0.32 swing^3, is "
     "for 2 to 1"),
    ("SHARED-671, INSIDE-670", N, "come back, with their signs turned on the near side"),
    ("OTHERSIDE-684 (pull nought, 25,000 charges)", F, "pull 0.95; 2e9; 7e7 charges"),
    ("ROCKING-698", F, "all of it needs like sides, by its own words"),
    ("694: the board's 'alike in the size of every amount'", F, "they differ in amount; M's 'a turned sign "
     "makes another cell' "
     "stands"),
    ("BULKMAP-815 (we are the summit)", F, "one way leads up; two planes make 135 regions, the count is exact"),
    ("BULKMAP-815, the bends and slopes", N, "off our plane down the bend is k2, up it is k1"),
    ("NEIGHBOURS-788 (ours is the strongest)", F, "along a wall it still is; in the depth not"),
    ("OPEN-SHARED-784, H11", N, "one summit, exact; 'alike sides put it at ours' is the part that goes"),
    ("BEAT-814", H, "their Planck length and light by the shared beat: root of R; one beat (exact)"),
    ("ENERGY-785, 787 (what E counts for)", H, "it counts root of R times as much at the summit"),
    ("DEPTH-823 (what holds a plane)", N, "same law with the summit as the strong one; a holder is needed all the more"),
    ("VALUE-823 (value sets gravity)", W, "on the gentler way up M's own field is under its floor if k1 < 0.79 "
     "to 0.86 k2 "
     "(C15); above that its run is steeper there"),
    ("ORIGIN-807 (1/V = (15/512) x all four)", F, "says so itself: 'not with unlike sides'"),
    ("LAW-729, 1 to 4", H, "way (i)"),
    ("LAW-729, 5, 'keep K8 and let a step'", N, "exact, but our plane leans (C4)"),
    ("MAGNET-754, 3 ('such a border wouldn't stay still')", F, "on a slope a border of two unlike fillings does "
     "stand (C1)"),
    ("FORCE-702 (a new force of 3e-8 holds a body)", F, "back to 674: it can't"),
    ("PULL-641 (one K5 = 1/l^2)", N, "two of them, one a side; the 8D constant moves by 1e-35 to 1e-40 or not at all"),
    ("LACK-769, GAP-769, BRIDGE-790 (the tube beside us)", W, "the strip between two like planes bends by (k1 + "
     "k2)/2; over "
     "a tube that is 1e-8; 2e-11"),
    ("CENTRE-768 (the turn at the exact centre)", H, "weights don't touch it; what they leave to be run again"),
    ("TURN-823, 836 (the bill)", N, "4 E at the place; E 0.72; root of R as read from here"),
    ("GLOW-743, ROWS (half the bulk's glow each side)", W, "not half and half"),
    ("WRITE-702", N, "more charges, a faster write; clocks 1.39 times"),
    ("STILL-685, 817", H, ""),
    ("ALLOW-804, FIELD-804 (one light on every plane)", H, "'like or unlike sides' is in its words"),
    ("219 to 230 (2b, 2c: twice our gravity)", H, "gains: the slope is a place for them in our own bulk"),
]


def register():
    sys.path.insert(0, D68)
    with contextlib.redirect_stdout(io.StringIO()):
        import warptheorem as w
    return [(n.split()[0], s) for _, n, s, _ in w.LEMMAS_NOW]


ONLY_ROOM = ("G2", "H3", "O2", "E3", "FACE2s", "SOURCEs")            # what changes in them is the room alone


def lines():
    out = [("result", "kind", "label now", "on the slope",
            "what changes (numbers for R = 2, bends as today: the room grows)",
            "with every reach shrunk till the room is today's (C16)")]
    for k, s in register():
        out.append((k, "row", s, ROWS[k][0], ROWS[k][1] or "nothing", H if k in ONLY_ROOM else "the same verdict"))
    out += [(p, "page or ruling", "", v, t or "nothing", "the same verdict") for p, v, t in PAGES]
    return out


def c14():
    reg = register()
    names = [k for k, _ in reg]
    rows = dict(ROWS)
    if "c14" in MUT:
        rows.pop("GMID")
    ok = sorted(names) == sorted(rows) and [k for k, s in reg if s == "PROVED on like sides"] and \
        all(rows.get(k, (0,))[0] == W for k, s in reg if s == "PROVED on like sides")
    old = {r["row"]: r["at671"] for r in json.load(open(os.path.join(LEM, "data", "alike_sides.json")))["rows"]}
    ok = bool(ok) and all(ROWS[k][0] != H for k, v in old.items() if v == 1)     # what fell at 671 never "holds as is"
    n = {v: sum(1 for k in ROWS if ROWS[k][0] == v) for v in (H, N, F, W)}
    m = {v: sum(1 for p in PAGES if p[1] == v) for v in (H, N, F, W)}
    CACHE["count"] = (n, m)
    return ok, "%d rows: %d hold, %d with a number, %d fall, %d want work; %d pages and rulings: %d, %d, %d, %d" % (
        len(ROWS), n[H], n[N], n[F], n[W], len(PAGES), m[H], m[N], m[F], m[W])


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]


def main():
    if "--tsv" in sys.argv:
        with open(os.path.join(HERE, "SLOPE-839.tsv"), "w", encoding="utf-8") as f:
            f.writelines("\t".join(r) + "\n" for r in lines())
    if "--mutants" in sys.argv:
        bad = 0
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__)
            CACHE.pop("top", None)
            try:
                ok = f()[0]
            except (ValueError, KeyError, ZeroDivisionError, OverflowError):
                ok = False
            bad += bool(ok)
            print("broken %s: %s" % (f.__name__.upper(), "NOT CAUGHT" if ok else "caught"))
        return bad
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%s %s: %s" % ("ok  " if ok else "FAIL", f.__name__.upper(), text))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
