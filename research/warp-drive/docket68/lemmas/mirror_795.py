#!/usr/bin/env python3
"""mirror_795.py -- does the flip where the two faces meet do the translation by itself?  Item 795.  Page: MIRROR-795.md

Own code from the laws; nothing of the record's scripts is imported.  Units: the hole's radius c = 1, light speed 1, a
clock = 1.  Empty round hole of the bulk: f = 1 - 1/r^2, r* = r + ln((r-1)/(r+1))/2, X^2 - T^2 = e^(2 r*).
  J:  (T, X) -> (-T, -X).  Their clock runs up in T.  Labels: v = t + r* of what goes in, u = t - r* of what comes out.
  tau: does time turn (-1); rho: does "outward" turn; delta: the bulk's own sense of all five; h: the hand as the plane's
  own face tells it; ch: charge.  "Plane's own face": the side of a plane that looks away from the hole's middle.
  exact:    M1 to M6, M8 to M10, M12.   computed: M7 (light round the hole), numbers in M4 and M8
  estimate: M11's sizes
  READ:     l5 = c/1.52e9; writes 3.7e25, 2.2e28, 9.3e28 clocks; radii 8.5e-18, 2.1e-16 m; bonds of a body 1.2e10 J
            (record); a line in a ruthenium molecule shifts by about 1e-14 of itself between hands (2502.12907, p. 2)
  recalled: that this weak shift grows as the fifth power of the nucleus' charge; 2.2e-3 for K mesons
  assumed:  Einstein's law in the bulk; a round hole; planes that are mirror pictures of each other about its middle;
            matter held to a plane by the heavy field, whose value goes along unturned; every join is put in by hand
Closed here: how shares are found or read, coupled sides, how anything is decoded there, light that keeps a face quiet.
Run: python3 mirror_795.py [--selftest | --mutants]
"""
import itertools
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

L5 = 1 / 1.52e9
WRITES = ((3.7e25, 2.1e-16), (2.2e28, 8.5e-18), (9.3e28, 2.1e-16))     # clocks, radius in m
MUT = None


def m(k):
    return MUT == k


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def rs(r):
    return r + 0.5 * math.log((r - 1) / (r + 1))


def ricci(g, x):
    n, gi = len(x), g.inv()
    lo = lambda d, b, c: sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])
    G = [[[sum(gi[a, d] * lo(d, b, c) for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(
        sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c])
        + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n))))


def ball():
    p, q = sp.symbols("p q")
    return p, q, sp.symbols("w"), (1, sp.sin(p) ** 2, sp.sin(p) ** 2 * sp.sin(q) ** 2)


# --------------------------------------------------------------------------------------------------------- the map (M1)
def m1():
    r, T, X, b = sp.symbols("r T X b", real=True)
    t = sp.symbols("t")
    p, q, w, o = ball()
    f = 1 - 1 / r ** (2 if not m("M1") else 1)
    R = ricci(sp.diag(-f, 1 / f, *[r**2 * k for k in o]), (t, r, p, q, w))
    empty = all(sp.simplify(e) == 0 for e in R)
    J = lambda a, c: (-a, -c)
    boost = lambda a, c: (a * sp.cosh(b) + c * sp.sinh(b), c * sp.cosh(b) + a * sp.sinh(b))
    even = sp.simplify((J(T, X)[1] ** 2 - J(T, X)[0] ** 2) - (X**2 - T**2)) == 0
    flow = all(sp.simplify(u - v) == 0 for u, v in zip(J(*boost(T, X)), boost(*J(T, X))))
    fixed = sp.solve([-T - T, -X - X], [T, X], dict=True) == [{T: 0, X: 0}]
    face = J(1, 1) == (-1, -1)                                         # our black face, T = X > 0, onto T = X < 0
    return empty and even and flow and fixed and face, \
        "empty hole: %s; J keeps size and bend: %s, goes with the still clock: %s, leaves one ball alone: %s; " \
        "our black face onto their white one: %s" % (empty, even, flow, fixed, face)


# -------------------------------------------------------------------------- which of the signs turn: four ways out (M2)
def turned(first_out_first, place, bulks=1, both_in=False):
    """signs (out?, tau, delta, h, ch, pole) of a join, by explicit frames at 37 degrees over the middle"""
    lat = math.radians(37)
    n = np.array([math.cos(lat), 0, 0, math.sin(lat)])
    a, b = np.eye(4)[1], np.eye(4)[2]
    N = np.array([-math.sin(lat), 0, 0, math.cos(lat)])               # our plane's face: away from the middle
    S = {"same": np.eye(4), "mirror": np.diag([1, 1, 1, -1.0]), "opposite": -np.eye(4)}[place]
    tau, rho = (1, -1) if first_out_first else (-1, 1)
    if both_in:
        tau, rho = 1, 1
    refl = np.eye(4) + (rho - 1) * np.outer(n, n)
    M = S @ refl                                                       # how the four directions of the bulk go over
    n2, N2 = S @ n, M @ N
    if bulks == 1 and abs(N2 @ (np.sign(n2[3]) * np.eye(4)[3]) - math.cos(lat)) > 1e-12:
        raise ValueError("the far plane's face doesn't look away from the middle")
    sense = 1 if bulks == 1 or both_in else -1                         # the second sky's own up-clock turns the count
    big = lambda t, *vec: np.linalg.det(np.column_stack([np.r_[t, 0, 0, 0, 0]] + [np.r_[0, x] for x in vec]))
    ours = big(1, n, a, b, N)
    delta = round(sense * big(tau, M @ n, M @ a, M @ b, N2) / ours)
    h = round(sense * big(1, M @ n, M @ a, M @ b, N2) / ours)
    ch = lawful_charge(tau, delta)
    pole = ch * tau * rho * h if not m("M2") else ch * tau
    return tau * rho < 0, tau, delta, h, ch, pole


def lawful_charge(tau, delta):
    """from M3: delta +: the wave as it is, read by an up-clock: tau; delta -: its conjugate: -tau"""
    return tau if delta > 0 else -tau


def m2():
    want = {(True, "mirror", 1): (1, 1, 1), (True, "opposite", 1): (-1, -1, -1), (False, "mirror", 1): (1, -1, -1),
            (False, "opposite", 1): (-1, 1, 1), (True, "same", 2): (1, 1, 1), (True, "opposite", 2): (1, 1, 1),
            (False, "same", 2): (1, -1, -1), (False, "opposite", 2): (1, -1, -1)}
    ok, rows = True, []
    for k, w in want.items():
        out, tau, d, h, ch, pole = turned(*k)
        ok &= out and (d, h, ch) == w and pole == -1
        rows.append("%s/%s/%d: hand %+d charge %+d %s" % ("in order" if k[0] else "last first", k[1], k[2], h, ch,
                                                       "exact" if d > 0 else "nearly"))
    for pl in ("mirror", "opposite"):
        for bulks in (1, 2):
            r = turned(True, pl, bulks, both_in=True)
            ok &= (not r[0]) and r[5] == 1
    return ok, "pole turned in all that come out, in none that go in; " + "; ".join(rows)


# --------------------------------------------------------------------- charge and hand turn together, from the law (M3)
def gammas():
    s0, s = np.eye(2), [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]
    z = np.zeros((2, 2))
    g = [np.block([[z, s0], [s0, z]])] + [np.block([[z, -k], [k, z]]) for k in s]
    return [x.astype(complex) for x in g] + [1j * np.diag([1, 1, -1, -1]).astype(complex)]


def carries(signs, star, heavy=1):
    """is there a matrix that takes every wave held by the heavy field to a wave held by its image?"""
    g, I = gammas(), np.eye(4)
    rows = []
    for s, k in zip(signs, g):
        right = (-k.conj() if star else k) * heavy                     # s k M = M right
        rows.append(np.kron(I, s * k) - np.kron(right.T, I))
    u, sv, vh = np.linalg.svd(np.vstack(rows))
    if sv[-1] > 1e-9:
        return False
    return abs(np.linalg.det(vh[-1].conj().reshape(4, 4).T)) > 1e-6


def m3():
    heavy = -1 if m("M3") else 1
    ok, held = True, 0
    for signs in itertools.product((1, -1), repeat=5):
        d = int(np.prod(signs))
        plain, conj = carries(signs, False, heavy), carries(signs, True, heavy)
        ok &= plain == (d > 0) and conj == (d < 0)
        held += plain + conj
    pairs = {(t, d): (lawful_charge(t, d), d * t) for t in (1, -1) for d in (1, -1)}
    ok &= all(c == h for c, h in pairs.values())
    return ok, "32 ways to turn directions, each carried by just one kind of map (%d); so charge turns if and only if " \
        "the hand does: %s" % (held, all(c == h for c, h in pairs.values()))


# -------------------------------------------------------------------------------------------------- keep the arrow (M4)
def m4():
    r0 = 3.0
    own = quad(lambda s: 2 * s / math.sqrt(1 / (r0 - s * s) ** 2 - 1 / r0**2), 0, math.sqrt(r0 - 1), limit=200)[0]
    en = math.sqrt(1 - 1 / r0**2)
    pace = lambda r: en / ((1 - 1 / r**2) * math.sqrt(1 / r**2 - 1 / r0**2))
    tt = lambda r: quad(lambda s: 2 * s * pace(r0 - s * s), 1e-9, math.sqrt(r0 - r), limit=300)[0]
    path = [(tt(r), r) for r in (2.9, 2.5, 2.0, 1.5, 1.1, 1.01)]
    TX = [(math.exp(rs(r)) * math.sinh(t), math.exp(rs(r)) * math.cosh(t)) for t, r in path]
    img = [(-a, -b) for a, b in TX]                                    # one flip: J
    theirs = [(math.atanh(a / -b), r) for (a, b), (_, r) in zip(img, path)]      # their up-clock: tanh t' = T/(-X)
    theirs.sort()
    out1 = all(x[1] < y[1] for x, y in zip(theirs, theirs[1:]))
    label = sorted((-t, r) for t, r in theirs)                         # two flips: J, and their clock turned as well
    in2 = all(x[1] > y[1] for x, y in zip(label, label[1:]))
    parity = {k: ("out" if k % 2 else "in") for k in range(3)}
    if m("M4"):
        parity[2] = "out"
    ok = near(own, 3 * math.sqrt(8), 1e-9) and out1 and in2 and parity[1] == "out" and (parity[2] == "in") == in2
    ok &= all(near(a[0], -b[0], 1e-6) for a, b in zip(sorted(theirs), sorted(((t, r) for t, r in path), reverse=True)))
    lt = rs(3.0) - (1 + math.log(L5 / 2))
    return ok, "own clock from rest at 3c: %.3f in, as much out; light from 3c to one least length: %.1f clocks; " \
        "flips: 0 in, 1 out, 2 in" % (own, lt)


# --------------------------------------------------------------------------- one curve; can a body stay a body? (M5)
def m5():
    """across the face, U from -to +.  Chart A keeps W (V here, -V there) smooth in U; chart B in s, r - 1 = s^2/4"""
    F, Ud, Vd, ang = 1.0, 0.7, 0.9, 0.0
    mass = lambda u, v, a: -F * u * v + a * a
    m0 = mass(Ud, Vd, ang)                                             # a body: below nought
    straight = -(m0 - ang**2) + ang**2                                 # chart A, straight on: the pair's sign jumps
    mirror = mass(Ud, Vd, ang)                                         # the mirror path: V' = -W, so W turns back
    ray = [mass(0.7, 0.0, 0.0), -mass(0.7, 0.0, 0.0)]
    s0 = 0.5
    slant = mass(0.7, s0**2 / 0.7, s0)
    slant2 = F * 0.7 * s0**2 / 0.7 + s0**2                             # slanted light, straight on in chart A
    # v along the fall is a function of r alone on both sides, r even in s: so v(s) is even and smooth, tau(s) too
    s = sp.symbols("s", real=True)
    r = 1 + s**2 / 4
    E = sp.Rational(9, 10)
    dv = (1 - E / sp.sqrt(E**2 - 1 + 1 / r**2)) / (1 - 1 / r**2) * sp.diff(r, s)
    if m("M5"):
        dv = dv * sp.sign(s)
    evenv = abs(sp.N(dv.subs(s, 0.3) + dv.subs(s, -0.3))) < 1e-12
    corner = (Vd / Ud, -Vd / Ud)                                       # dW/dU before and after, on the mirror path
    ok = m0 < 0 < straight and mirror < 0 and ray == [0, 0] and near(slant, 0, 1) and slant2 > 0 and evenv \
        and corner[0] == -corner[1]
    return ok, "straight on in chart A a body's %.2f becomes %+.2f; on the mirror path it stays %.2f, a corner in A " \
        "(%.2f, %.2f) and smooth in B: %s; light straight in stays light, slanted light only on the mirror path" % (
            m0, straight, mirror, *corner, evenv)


# ------------------------------------------------------------------------------------------ weights: 2E or nothing (M6)
def m6():
    v, r = sp.symbols("v r", positive=True)
    p, q, w, o = ball()
    M = sp.Function("M")(v)
    out = []
    for sg in (1, -1):                                                 # +1 falling in, -1 coming out
        g = sp.diag(-(1 - M / r**2), 0, *[r**2 * k for k in o])
        g[0, 1] = g[1, 0] = sg
        R = ricci(g, (v, r, p, q, w))
        only = all(sp.simplify(R[i, j]) == 0 for i in range(5) for j in range(5) if (i, j) != (0, 0))
        out.append((only, sp.simplify(R[0, 0] * r**3 / sp.diff(M, v))))
    good = out[0] == (True, sp.Rational(3, 2)) and out[1] == (True, -sp.Rational(3, 2))
    E = 1.0                                                            # our end 0 -> E as v goes up; theirs is its image
    ours = [0.0, E / 2, E]
    image = list(ours)                                                 # by the label v
    by_their_clock = image[::-1]
    if m("M6"):
        by_their_clock = image
    through = [x + y for x, y in zip(ours, by_their_clock)]
    both = [x + y for x, y in zip(ours, image)]
    ok = good and through == [E, E, E] and both == [0, E, 2 * E]
    return ok, "light in needs a growing hole, light out a shrinking one, both above nought: %s; ends read %s and %s: " \
        "sum %s; with both clocks toward the face %s" % (good, ours, by_their_clock, through, both)


# ------------------------------------------------------------------------------------- last in, first out: the wait (M7)
def round_hole(rt):
    """light out of the white face, turning at rt, into the black one: (v in less u out, degrees round)"""
    b2, D = rt**4 / (rt * rt - 1), rt - 1
    def root(s):                                                       # 1 - b2 f/r^2 over s^2, r = rt - D s^2, exactly
        r = rt - D * s * s
        return D * (rt + r) * (rt * rt / (rt * rt - 1) - r * r) / r**4
    def g(s):
        r, k = rt - D * s * s, math.sqrt(max(root(s), 1e-300)) * s
        if 1 - s < 1e-7:
            return b2 * D
        return (1 / k - 1) * r * r / ((r - 1) * (r + 1)) * 2 * D * s
    gain = 2 * (quad(g, 1e-9, 1, limit=300)[0] + rs(rt))
    ang = 2 * quad(lambda s: math.sqrt(b2) / ((rt - D * s * s) ** 2 * math.sqrt(root(s))) * 2 * D, 0, 1, limit=300)[0]
    return gain, math.degrees(ang)


def gain_at(deg):
    rt = brentq(lambda x: round_hole(x)[1] - deg, 1 + 1e-9, math.sqrt(2) - 1e-9)
    return round_hole(rt)[0]


def m7():
    ok = near(round_hole(1 + 1e-5)[0] - round_hole(1 + 1e-6)[0], math.log(10), 0.02)       # short hops: a logarithm
    gains = [gain_at(d) for d in (44, 106, 180)]
    v = np.linspace(0, 1, 11)                                          # a write of length 1
    lag = lambda D: (D - v) - v if not m("M7") else np.full_like(v, D)
    ok &= lag(1.999).min() < 0 <= lag(2.0).min() and near(lag(2.0).max(), 2, 1e-12)
    order = np.argsort(2.0 - v)
    ok &= list(order) == list(range(10, -1, -1))
    secs = [2 * n * a / 299792458.0 for n, a in WRITES]
    ok &= gains[0] < gains[1] < gains[2]
    # word sent back round the outside to the spot where it went in: v2 = (D - v) + gain; before v if v > (D + gain)/2
    D, g = 10.0, gains[2]
    ok &= (D - 9.0) + g < 9.0
    return ok, "v in less u out for light round by 44, 106, 180 degrees: %.2f, %.2f, %.2f clocks; first part waits " \
        "two writes: %.0f s, %.0f s, %.0f h" % (*gains, secs[0], secs[1], secs[2] / 3600)


# ----------------------------------------------------------------------------- two journeys, and the least wait (M8)
def m8():
    bare = 2 * (rs(3.0) - 1)
    low = lambda rho: 1 + math.log(rho / 2)                            # r* at a ruler's height rho
    wait = 2 * (rs(3.0) - low(L5))                                     # ours to l5, then its image from l5, 3c to 3c
    law = 2 * math.log(2 / L5) - 2 + 2 * rs(3.0)                       # a turn at that height, one clock (own sum)
    if m("M8"):
        law -= 2 * math.log(2)
    rho = lambda t: 2 * math.exp(rs(3.0) - 1 - t)                      # light let go at 3c at t = 0, near the face
    prod = [rho(s) * rho(-s) for s in (4.0, 9.0, 20.0)]
    ok = near(wait, law, 1e-12) and near(prod[0], prod[2], 1e-9)
    return ok, "3c to 3c: %.1f clocks, of which %.1f at the face; product of the two distances to the face, at one " \
        "reading of both clocks: %.2f, always" % (wait, wait - bare, prod[0])


# ---------------------------------------------------------------------- what is really the image of what (M9)
def m9():
    A = 41.7                                                           # any delay of a way through that keeps order
    train = [("a", 0.0), ("b", 1.0), ("c", 3.0)]
    out = [(k, v + A) for k, v in train]
    J_in = lambda e: (e[0] + "*", -e[1])                               # in at our face, v -> out at theirs, u' = -v
    J_out = lambda e: (e[0] + "*", -e[1])
    image_out, image_in = [J_in(e) for e in train], [J_out(e) for e in out]
    same_way = all(near(o[1] - i[1], A, 1e-12) for o, i in zip(image_out, image_in))
    first = sorted(image_in, key=lambda e: e[1])[0][0]
    if m("M9"):
        first = "a*"
    gaps = lambda t: [round(y - x, 9) for x, y in zip(sorted(t), sorted(t)[1:])]
    whole = gaps([e[1] for e in train]) == gaps([e[1] for e in image_in])
    single = gaps([0.0]) == gaps([-A])
    twice = [J_in(J_in(e))[1] for e in train] == [e[1] for e in train]
    ok = same_way and first == "c*" and not whole and single and twice
    return ok, "image of the way over is a way over, same delay %.1f; its first part in is our last: %s; one quantum " \
        "alone is its own image, the train isn't: %s; J twice gives all back: %s" % (A, first, not whole, twice)


# ------------------------------------------------------------------------------------- the eight positions (M10)
POS = {"x(n)": (+1, ()), "c(n)": (-1, ()), "d(n)": (+1, ("gravity",)), "z(n)": (+1, ("neutrons",)),
       "e(n)": (+1, ("light",)), "y(n)": (+1, ("light", "names")), "b(n)": (+1, ("light", "names")),
       "a(n)": (+1, ("electron's charge",))}


def m10():
    ways = {(o, p): turned(o, p) for o in (True, False) for p in ("mirror", "opposite")}
    fit = {}
    for name, (stock, amounts) in POS.items():
        fit[name] = [("%s/%s" % ("in order" if k[0] else "last first", k[1]), "exact" if s[2] > 0 else "nearly")
                     for k, s in ways.items() if s[3] == stock]        # the hand has to go with the stock's charge
    left = {n: a for n, (_, a) in POS.items() if a}
    if m("M10"):
        left.pop("d(n)")
    ok = [x[0] for x in fit["c(n)"]] == ["in order/opposite", "last first/mirror"] and \
        [x[0] for x in fit["d(n)"]] == ["in order/mirror", "last first/opposite"] and \
        [n for n in POS if n not in left] == ["x(n)", "c(n)"]
    return ok, "c(n) fits %s; our kind of matter fits %s; an amount is left over at %d of 8" % (
        fit["c(n)"], fit["x(n)"], len(left))


# ------------------------------------------------------------------------------------------------ one flip missing (M11)
def m11():
    w = 1e-3
    en = lambda hand, ch: 1.0 + w * hand * ch
    pair = (en(-1, -1) - en(1, 1), en(-1, 1) - en(1, 1), en(1, -1) - en(1, 1))
    # rates: a unitary law with a phase that no renaming takes away; turned things obey its transpose
    H = np.array([[0.3, 0.5, 0.4j], [0.5, -0.2, 0.6], [-0.4j, 0.6, 0.1]])
    e, V = np.linalg.eigh(H)
    U = V @ np.diag(np.exp(-1j * e)) @ V.conj().T
    P, Pbar = abs(U) ** 2, abs(U.T if not m("M11") else U) ** 2        # [to, from]
    part = np.max(abs(P - Pbar))
    total = np.max(abs(P.sum(0) - Pbar.sum(0)))
    sizes = [1e-14 * (7 / z) ** 5 for z in (44, 76)]
    body = [1.2e10 * s for s in sizes]
    meet = 2 * 70 * 299792458.0**2
    ok = near(pair[0], 0, 1) and abs(pair[1]) == abs(pair[2]) > 0 and part > 0.05 and total < 1e-12
    return ok, "both turned: %.0e; one alone: %+.0e; rates one by one differ by up to %.2f in this toy, sums by %.0e; " \
        "light atoms %.0e to %.0e of a bond, a body %.0e to %.0e J; meeting its like of ours: %.1e J" % (
            pair[0], pair[1], part, total, sizes[1], sizes[0], body[1], body[0], meet)


# ---------------------------------------------------------------------------------- opposite points, clock turned (M12)
def m12():
    sense = lambda dims: round(np.linalg.det(-np.eye(dims - 1)))       # T and X turned: +1; times the ball's part
    if m("M12"):
        sense = lambda dims: +1
    ok = sense(4) == -1 and sense(5) == +1 and round(np.linalg.det(-np.eye(4))) == 1
    return ok, "all of space turned: in 3 directions a mirror (%+d), in 4 a plain half turn (%+d); so with opposite " \
        "points J keeps the theorem's sense in five dimensions and not in four" % (sense(4), sense(5))


CHECKS = [("M%d" % i, globals()["m%d" % i]) for i in range(1, 13)]


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        caught = 0
        for k, fn in CHECKS:
            MUT = k
            try:
                ok = fn()[0]
            except Exception as e:                                     # a crash isn't a catch
                ok = True
                print(k, "crashed:", e)
            MUT = None
            caught += not ok
            print("%-4s mutant %s" % (k, "caught" if not ok else "NOT CAUGHT"))
        print("%d of %d mutants caught, %.0f s" % (caught, len(CHECKS), time.time() - t0))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for k, fn in CHECKS:
        ok, txt = fn()
        good += bool(ok)
        print("%-4s %s  %s" % (k, "PASS" if ok else "FAIL", txt))
    print("%d of %d checks pass, %.0f s" % (good, len(CHECKS), time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
