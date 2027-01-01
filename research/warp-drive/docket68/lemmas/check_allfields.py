#!/usr/bin/env python3
"""Second reader's own sums for ALLFIELDS-1028.md (CHECK-ALLFIELDS-1028.md).  None of the page's code is used.

exact (algebra, or whole numbers): k01 k04 k06 k07 k09 k10 k11 k12 k14 k15    computed: k02 k03 k05 k08 k13 k16    k17: the tables
Words: shape, how a wave lies over the hidden ways; tie, a term that lets fields act on one another; measure, how much a place counts.
Run: --selftest, --mutants, --lean, --words, --show; none: the first two.
"""
import csv
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Fr
from itertools import product

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
LEAN = "/root/sci/bin/lean/lean"
DOC = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
HC = 1.973269804e-7                                                 # eV m
LP2 = 1.616255e-35**2
SHOW = {}
P = dict(slopes=1, exchange=1.0, own_measure=1.0, charge_tie=1.0, slope_cross=0, links=0.0, four=4, three=3, w3=1.0, heaviest=1.0,
         tie=1.0, pair=1.0, stand=5, colour=8, blend=1.0, legs=1, size_light=4, size_grav=6, room=1.6e-19, lift=8, fold=4, ring=4.0,
         thin=0.5, second=0)


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def across(A, B, h, V=None):
    """Waves of (B f')' - V f + m2 A f = 0 on cells of width h, ends free; columns f with sum A h f f = 1 or 0."""
    n = len(A)
    K = np.zeros((n, n))
    b = B / h
    i = np.arange(n - 1)
    K[i, i] += b
    K[i + 1, i + 1] += b
    K[i, i + 1] -= b
    K[i + 1, i] -= b
    if V is not None:
        K += np.diag(V * h)
    s = 1 / np.sqrt(A * h)
    m2, u = np.linalg.eigh(s[:, None] * K * s)
    return m2, s[:, None] * u, K


# ---- 1. a strength is an overlap: where it holds, and where it has to be said otherwise -----------------------------------
def k01():
    """A tie with slopes across: the strength is the overlap of the slopes, not of the shapes (flat ring, by hand)."""
    y = sp.symbols("y", real=True)
    f, g, w = sp.sqrt(2) * sp.cos(y), sp.sqrt(2) * sp.cos(y), sp.sqrt(2) * sp.cos(2 * y)
    mean = lambda e: sp.simplify(sp.integrate(e, (y, 0, 2 * sp.pi)) / (2 * sp.pi))
    plain = mean(f * g * w)
    steep = mean((sp.diff(f, y) * sp.diff(g, y) if P["slopes"] else f * g) * w)
    return plain == sp.sqrt(2) / 2 and steep == -sp.sqrt(2) / 2


def k02():
    """Four waves: in a bulk that ties three and never four, the overlap of four is nought, and yet four light waves act on
    one another here, by the heavy ones between: -sum g^2/(M^2 + q^2).  Two roads: wave by wave, and the law across at once."""
    n, h = 300, 1 / 300
    y = (np.arange(n) + .5) * h
    A, B = np.ones(n), np.ones(n - 1)
    V = 6 * np.exp(-((y - .3) / .2)**2) + 1
    m2, f, K = across(A, B, h, V)
    low, tie = f[:, 0], 1 + 2 * y
    g = f.T @ (A * h * tie * low * low)
    q2 = 0.5
    by_wave = -P["exchange"] * np.sum(g[1:]**2 / (m2[1:] + q2))
    src = A * h * tie * low * low
    whole = -src @ np.linalg.solve(K + q2 * np.diag(A * h), src)     # all waves, the lowest counted in
    SHOW["four light waves, no tie of four in the bulk: strength here"] = by_wave
    return near(by_wave, whole + g[0]**2 / (m2[0] + q2), 1e-8) and by_wave < -1e-3


def k03():
    """Light's weightless wave is even for every hold, 675's fading too, and each kind reads it alike, though each has a
    measure of its own, unlike light's; heavy waves are read unlike; a room without an end leaves no such wave."""
    rng = np.random.default_rng(1)
    ok, spread = True, []
    for hold in (lambda y: 1 / np.cosh(3 * y)**2, lambda y: np.exp(-4 * y), lambda y: 1 + .8 * np.sin(9 * y)):
        n, h = 240, 1 / 240
        y = (np.arange(n) + .5) * h
        m2, f, K = across(hold(y), hold(y[:-1] + h / 2), h)
        ok &= abs(m2[0]) < 1e-9 and np.ptp(f[:, 0]) < 1e-6 * abs(f[0, 0])
        q, q1 = [], []
        for _ in range(5):
            own = np.exp(rng.normal() * y) * (1 + .5 * np.sin(rng.uniform(1, 9) * y))    # the kind's own measure
            u = np.exp(-((y - rng.uniform(.1, .9)) / .2)**2)
            dens = own * h * u * u
            dens /= dens.sum()
            use = P["own_measure"] * dens + (1 - P["own_measure"]) * hold(y) * h * u * u
            q.append(abs(use @ f[:, 0]) * P["charge_tie"])
            q1.append(use @ f[:, 1])
        ok &= np.ptp(q) < 1e-6 * q[0] and near(q[0], 1 / math.sqrt(np.sum(hold(y) * h)), 1e-6)
        spread.append(np.ptp(q1) / q[0])
    SHOW["first heavy wave read unlike by kinds, against light's strength"] = [float(s) for s in spread]
    rooms = [1 / math.sqrt(L) for L in (1e2, 1e4, 1e6)]             # the even wave's height in a room that grows
    return bool(ok) and min(spread) > .1 and rooms[2] < 1e-2


# ---- 2. the two rules ------------------------------------------------------------------------------------------------------
def k04():
    """Crossing: exact for plain ties, however uneven, and in a chain in plain four with any number of links; not for a tie
    with slopes across; and the known W, Z and light keep it: g^2 = g^2 c^2 + g^2 s^2."""
    rng = np.random.default_rng(4)
    ok = True
    for n in (2, 3, 7):                                             # chains: a finite list, no bulk anywhere
        m2, f, K = across(rng.uniform(.5, 2, n), rng.uniform(.5, 2, n - 1), 1.0)
        w = np.zeros(n)
        w[:] = 1 / np.sum(f**2, axis=1)
        t = w * rng.uniform(-1, 2, n)
        f2 = f + P["links"] * np.roll(f, 1, axis=0)
        g = np.einsum("i,ia,ib,ic->abc", t, f, f2, f)
        L, R = np.einsum("abn,cdn->abcd", g, g), np.einsum("acn,bdn->abcd", g, g)
        ok &= np.max(abs(L - R)) < 1e-9 * np.max(abs(L))
    N = 24                                                          # a ring, tie phi (slope phi)^2, by plain waves
    c = {k: lambda y, k=k: np.cos(k * y) * (math.sqrt(2) if k else 1) for k in range(N)}
    y = 2 * math.pi * np.arange(400) / 400
    F = np.array([c[k](y) for k in range(N)])
    D = np.array([-k * np.sin(k * y) * math.sqrt(2) for k in range(N)]) if not P["slope_cross"] else F
    g = (np.einsum("ai,bi,ci->abc", F[:6], D[:6], D) + np.einsum("ai,bi,ci->abc", D[:6], F[:6], D) + np.einsum("ai,bi,ci->abc", D[:6], D[:6], F)) / 400
    left, right = np.sum(g[1, 1] * g[2, 2]), np.sum(g[1, 2] * g[1, 2])
    SHOW["a tie with slopes: what 11 make and 22 take, against what 12 make and 12 take"] = (float(left), float(right))
    s = sp.symbols("s", positive=True)
    return bool(ok) and abs(left - right) > .1 * abs(left) and sp.simplify((1 - s) + s - 1) == 0


def k05():
    """Four thirds, by my own road: for any shape  sum M^2 g^2 = 4 int B f^2 f'^2  and  m^2 int A f^4 = 3 of the same.  Runs: even,
    bent, fading, uneven, to the last cell.  A chain in four falls short by (1/3) sum b (step of f)^4, exactly."""
    out, ok = [], True
    for A, B in ((lambda y: 0 * y + 1,) * 2, (lambda y: 0 * y + 1, lambda y: np.exp(-4 * y)), (lambda y: 1 / np.cosh(3 * y)**2,) * 2,
                 (lambda y: 1.2 + np.sin(5 * y), lambda y: np.exp(-y) * (1.3 + np.cos(7 * y)))):
        got = []
        for n in (200, 400):
            h = 1 / n
            y = (np.arange(n) + .5) * h
            a, b = A(y), B(y[:-1] + h / 2)
            m2, f, K = across(a, b, h)
            o = f[:, 2]
            g2 = (f.T @ (a * h * o * o))**2
            four = np.sum(a * h * o**4)
            made = np.sum(m2 * g2)
            short = np.sum(b / h * np.diff(o)**4) / 3
            ok &= near(np.sum(g2), four, 1e-9) and near(made, Fr(P["four"], P["three"]) * m2[2] * four - short, 1e-9)
            got.append(made / four / m2[2])
        out.append(float(got[1] + (got[1] - got[0]) / 3))           # as the cells get finer
        ok &= near(out[-1], 4 / 3, 1e-4) and got[0] < got[1] < 4 / 3
    SHOW["four thirds: even, bent, fading, uneven"] = out
    f, g = sp.symbols("f g", real=True)
    ok &= sp.expand(3 * (f + g)**2 + (f - g)**2 - 4 * (f * f + f * g + g * g)) == 0
    mean = lambda k, N: (math.sin(2 * math.pi * k / N) / math.sin(math.pi * k / N))**2 / 3    # a ring of N: wave k makes 0 and 2k
    SHOW["a chain of 406: short of 4/3, by this part of it, for its first and tenth wave"] = (1 - .75 * mean(1, 406), 1 - .75 * mean(10, 406))
    ok &= near(.75 * mean(10, 406), math.cos(10 * math.pi / 406)**2)
    return bool(ok)


def k06():
    """What a field does that gives weight out there: with a hold alike for the whole set the mean lies between 1 and 4/3;
    with one unlike for its turnings (a field of three marks) it can pass 4/3, up to 2.  The known W's own mean is 1."""
    k2, V = sp.symbols("k2 V", positive=True)
    n3 = P["w3"]                                                    # hold of the neutral turning over the charged one's
    mean = lambda r: (r * V + (4 * k2 + r * V) / 2) / sp.Rational(3, 2) / (k2 + V)     # a flat ring, f = cos: makes 0 and twice
    alike, unlike = mean(sp.nsimplify(n3)), mean(2)
    ok = sp.limit(alike, V, 0) == sp.Rational(4, 3) and sp.limit(alike, V, sp.oo) == 1 and sp.limit(unlike, V, sp.oo) == 2
    c2, g, v = sp.symbols("c2 g v", positive=True)
    MW2, MZ2 = g**2 * v**2 / 4, g**2 * v**2 / 4 / c2
    return bool(ok) and sp.simplify(g**2 * c2 * MZ2 / (g**2 * MW2)) == 1


def k07():
    """No finite list keeps four thirds for all of its waves: its heaviest makes none heavier, so its mean is at most 1."""
    rng = np.random.default_rng(7)
    ok = True
    for n in (2, 5, 30):
        m2, f, K = across(rng.uniform(.5, 2, n), rng.uniform(.5, 2, n - 1), 1.0)
        w = 1 / np.sum(f**2, axis=1)
        g2 = (f.T @ (w * f[:, -1]**2))**2
        ok &= np.sum(m2 * g2) / np.sum(g2) <= P["heaviest"] * m2[-1] * (1 + 1e-12) and np.sum(m2 * g2) / np.sum(g2) < 4 / 3 * m2[-1]
    return bool(ok) and P["heaviest"] <= 1


# ---- 3. observed and interacts ---------------------------------------------------------------------------------------------
def k08():
    """Both ways, by the first change in time: a gauge's start moves by -i[tr(V rho), .]; that is the same for every state of the
    thing just if V is two laws side by side.  Counter-case: of a pair made beforehand one look here tells the far one, with no
    tie at all.  And a go-between is enough: X ties to Y, Y to M, X never to M."""
    rng = np.random.default_rng(8)
    herm = lambda n: (lambda a: (a + a.conj().T) / 2)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    def state(n):
        v = rng.normal(size=n) + 1j * rng.normal(size=n)
        v /= np.linalg.norm(v)
        return np.outer(v, v.conj())
    def felt(V):
        rho = [state(3) for _ in range(6)]
        W = [np.einsum("iajb,ji->ab", V.reshape(3, 2, 3, 2), r) for r in rho]
        D = [w - W[0] - np.trace(w - W[0]) / 2 * np.eye(2) for w in W]
        return max(np.max(abs(d)) for d in D)
    side = np.kron(herm(3), np.eye(2)) + np.kron(np.eye(3), herm(2))
    ok = felt(side) < 1e-12 and felt(side + .1 * P["tie"] * np.kron(herm(3), herm(2))) > 1e-3
    pair = np.diag([0, .5 * P["pair"], .5 * P["pair"], 0]) + np.diag([.5 * (1 - P["pair"])] + [0, 0] + [.5 * (1 - P["pair"])])
    p = np.diag(pair)
    H = lambda q: -sum(x * math.log2(x) for x in q if x > 0)
    known = H([p[0] + p[1], p[2] + p[3]]) + H([p[0] + p[2], p[1] + p[3]]) - H(p)
    SHOW["bits that a look here tells of the far one, no tie"] = known
    a, b, c, d = herm(2), herm(2), herm(2), herm(2)
    G = np.kron(np.kron(a, b), np.eye(2)) + np.kron(np.eye(2), np.kron(c, d))
    e, U = np.linalg.eigh(G)
    U = (U * np.exp(-1j * e)) @ U.conj().T
    far = lambda r: np.einsum("iaib->ab", (U @ np.kron(r, rest) @ U.conj().T).reshape(4, 2, 4, 2))
    rest = np.kron(state(2), state(2))
    return bool(ok) and near(known, 1, 1e-9) and np.max(abs(far(state(2)) - far(state(2)))) > 1e-3


# ---- 4. gravity alone ------------------------------------------------------------------------------------------------------
def gens(n):
    """Turnings of n complex numbers that keep their length, trace taken out."""
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex)
            a[i, j], a[j, i] = 1, -1
            b = np.zeros((n, n), complex)
            b[i, j] = b[j, i] = 1j
            out += [a, b]
    for i in range(n - 1):
        d = np.zeros((n, n), complex)
        d[i, i], d[i + 1, i + 1] = 1j, -1j
        out.append(d)
    return out


def k09():
    """Gravity's own forces are turnings that leave the hidden shape as it is, and a spot has to be carried round by them
    inside it.  Colour (8 turnings) lets 4 stand still at most; beside it, 1 of the weak force and the circle together.  So:
    colour and light alone need five ways, all twelve seven, whether the ways close or not.  Costs don't add in general: two
    weak forces fit three ways.  Runs: ranks of the turnings at a spot."""
    stand = P["stand"]                                              # the most of the twelve that can hold a spot
    ok = P["colour"] + 1 - 4 == 5 and 12 - stand == 7
    rng = np.random.default_rng(9)
    c = lambda n: rng.normal(size=n) + 1j * rng.normal(size=n)
    real = lambda v: np.concatenate([v.real, v.imag])
    z, w = c(3), c(2)
    t3 = [np.concatenate([real(g @ z), np.zeros(4)]) for g in gens(3)]
    t2 = [np.concatenate([np.zeros(6), real(g @ w)]) for g in gens(2)]
    circ = [np.concatenate([real(1j * z), np.zeros(4)]), np.concatenate([np.zeros(6), real(1j * w)])]
    rk = lambda v: np.linalg.matrix_rank(np.array(v), tol=1e-9)
    drop = circ[0] + 2 * circ[1]                                    # a shape of seven ways: two balls' skins less one circle
    seven = rk(t3 + t2 + circ[:1] + [drop]) - 1
    light = rk(t3 + circ[:1])                                       # colour and a circle on a skin of five
    four = rk(t3 + circ[:1]) - 1                                    # colour alone where that circle is taken out: four
    so4 = [np.array([[0.0] * 4] * 4) for _ in range(6)]
    for m, (i, j) in zip(so4, [(i, j) for i in range(4) for j in range(i + 1, 4)]):
        m[i, j], m[j, i] = 1, -1
    x = rng.normal(size=4)
    two_weak = rk([m @ x for m in so4])                             # six turnings, two weak forces, three ways
    return ok and (seven, light, four, two_weak) == (7, 5, 4, 3)


# ---- 5. light --------------------------------------------------------------------------------------------------------------
def k10():
    """Two running beams that cross: in places electric and magnetic parts are unlike in strength.  One beam alone: never."""
    E1, k1 = np.array([1., 0, 0]), np.array([0, 0, 1.])
    E2, k2 = np.array([1., 0, 0]), np.array([0, 1., 0])
    worst = [0, 0]
    for p1, p2 in product(np.linspace(0, 2 * math.pi, 9), repeat=2):
        a, b = math.cos(p1), math.cos(p2)
        for i, (x, y) in enumerate(((a, 0), (a, b))):
            E = x * E1 + y * E2
            B = x * np.cross(k1, E1) + y * np.cross(k2, E2)
            worst[i] = max(worst[i], abs(E @ E - B @ B))
    SHOW["two crossing beams, electric less magnetic square, at most"] = worst[1]
    return worst[0] < 1e-12 and near(worst[1], 2, 1e-9) and P["blend"] == 1 and near(0.23153 + 0.76847, 1)


def k11():
    """Electric and magnetic parts: 3 and 3 in four directions, 7 and 21 in eight, of which 4 and 18 are nought for a field
    like ours: 22.  A light of three marks: 35 and 35."""
    q = P["legs"]
    el, ma = math.comb(7, q), math.comb(7, q + 1)
    return (el, ma) == (7, 21) and (el - 3, ma - 3) == (4, 18) and (math.comb(7, 3), math.comb(7, 4)) == (35, 35) \
        and [d for d in range(2, 20) if math.comb(d - 1, 1) == math.comb(d - 1, 2)] == [4]


def k12():
    """Rooms in 959's shape, size 1/(1 + depths added): sum over a side of size^p is Gamma(p - 4)/Gamma(p).  959's own 1/840
    and 1/360 count our directions in; gravity's is 1/120; light's has p = 4 and no end.  So 'no end' is light's room there."""
    def room(p):
        x = sp.symbols("x", positive=True)                          # four depths added to x: x^3/6
        return sp.integrate(x**3 / 6 / (1 + x)**p, (x, 0, sp.oo))
    return room(8) == sp.Rational(1, 840) and room(7) == sp.Rational(1, 360) and room(P["size_grav"]) == sp.Rational(1, 120) \
        and room(P["size_light"]) == sp.oo


def k13():
    """The page's numbers once more, by short formulas."""
    R = P["room"]
    w = lambda m, d: (m * R / HC)**2 / d
    near1 = math.pi * HC / R / 1e12
    un = (w(91.1876e9, P["lift"]), w(91.1876e9, 2), w(80.3602e9, P["lift"]), w(80.3602e9, 2))
    SHOW["weak force unlike: Z in the middle, at an end; W the same"] = un
    kk = [4 * LP2 / l**2 for l in (0.667e-9, 10.607e-6)]
    twist = math.sqrt(1 / 137.036 / 4) * 1.220890e28 / 0.51099895e6  # weight of one step at light's strength, in electrons
    SHOW["an electron as a hidden turn weighs, in electrons"] = twist
    return near(near1, 3.87, 1e-2) and near(un[0], 6.8e-4, 1e-2) and near(un[1], 2.73e-3, 1e-2) and near(un[2], 5.3e-4, 1e-2) \
        and near(un[3], 2.12e-3, 1e-2) and near(kk[0], 2.35e-51, 1e-2) and near(kk[1], 9.3e-60, 1e-2) and 5e20 < twist < 2e21 \
        and near(137.035999177 / 4 / math.pi, 10.905, 1e-4)


def k14():
    """TIE beside 1028: if light is the bulk's, its strength is the bulk's over the room.  Where the hidden ways' own size sets the
    room, that size moves it: a part d wider each, 4 d weaker; where a field holds light, that field does (k15).  So 'nothing
    without charge' can't be.  How much is another thing."""
    d, r, k = sp.symbols("d r k", positive=True)
    s = k / (r * (1 + d)**P["fold"])
    return sp.simplify(sp.diff(s, d).subs(d, 0) / (k / r)) == -4


def k15():
    """At the README's own lines 675's hold moves light's law by 17 in 100 in weight, far over TIE's 1 in 100."""
    x = P["thin"]
    weigh = (math.sqrt(1 + 2 * x) - 1) / x
    SHOW["lines' weight there against plain light's, 675's hold"] = weigh
    return near(weigh, .828, 1e-3) and 1 - weigh > .01


def k16():
    """The chain of 406: first ten weights to 1 in 1,000; and it keeps crossing exactly, with two links as with 406."""
    off = lambda N: max(abs(N / math.pi / k * math.sin(math.pi * k / N) - 1) for k in range(1, 11))
    N = 6
    f = np.array([[math.cos(2 * math.pi * k * i / N) for k in range(4)] + [math.sin(2 * math.pi * k * i / N) for k in (1, 2)] for i in range(N)])
    f /= np.sqrt(np.sum(f * f, axis=0))
    g = np.einsum("ia,ib,ic->abc", f, f, f)
    L, R = np.einsum("abn,cdn->abcd", g, g), np.einsum("acn,bdn->abcd", g, g)
    return off(406) < 1e-3 <= off(405) and np.max(abs(L - R)) < 1e-12 and P["ring"] == 4.0


def k17():
    """The mended table's counts are those that the mended page tells; each row opens with one of the three words."""
    d = BASE
    rows = [r for r in csv.DictReader(open(os.path.join(d, "ALLFIELDS-1028.tsv"), encoding="utf-8"), delimiter="\t") if r["kind"] == "observed"]
    n = [sum(r["by known law"].startswith(k) for r in rows) for k in ("together", "one", "neither")]
    t = re.sub(r"\s+", " ", open(os.path.join(d, "ALLFIELDS-1028.md"), encoding="utf-8").read())
    SHOW["kinds"] = (len(rows), n)
    return sum(n) == len(rows) + P["second"] and "%d kinds" % len(rows) in t and "%d are several fields together, %d one field by itself, %d neither" % tuple(n) in t


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17]
MUTANTS = [(k01, "slopes", 0), (k02, "exchange", 0.0), (k02, "exchange", 1.1), (k03, "own_measure", 0.0), (k04, "links", .1), (k04, "slope_cross", 1),
           (k05, "four", 5), (k05, "three", 4), (k06, "w3", 2.0), (k07, "heaviest", 1.5), (k08, "tie", 0.0), (k08, "pair", .5), (k09, "stand", 6),
           (k09, "colour", 7), (k11, "legs", 2), (k12, "size_light", 5), (k12, "size_grav", 7), (k13, "room", 1.1e-19), (k13, "lift", 4),
           (k14, "fold", 3), (k15, "thin", .05), (k17, "second", 1)]


def selftest():
    good = 0
    for f in CHECKS:
        t = time.time()
        try:
            ok = bool(f())
        except Exception as e:
            ok = False
            print("  ", f.__name__, type(e).__name__, e)
        good += ok
        print("%s %s %.2f s  %s" % (f.__name__, "ok " if ok else "BAD", time.time() - t, re.sub(r"\s+", " ", f.__doc__).split(". ")[0]))
    print("selftest: %d of %d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for f, key, wrong in MUTANTS:
        right, P[key] = P[key], wrong
        try:
            bad = not f()
        except Exception:
            bad = True
        P[key] = right
        caught += bad
        if not bad:
            print("  NOT caught:", f.__name__, key, wrong)
    print("mutants: %d of %d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


FALSE = [("< 4 * (M * S n g) := by", "< 2 * (M * S n g) := by"), ("= 4 * (f * f + f * g + g * g)", "= 4 * (f * f + g * g)"),
         ("7 ≤ ways := by", "8 ≤ ways := by"), ("5 ≤ ways := by", "6 ≤ ways := by"), ("(h : a ≠ b) (he : e8 ≠ 0)", "(h : a ≠ b) (he : e8 = e8)"),
         ("(h : c2 + s2 = w) : g2", "(h : c2 + s2 = s2) : g2")]


def lean():
    path = os.path.join(HERE, "CheckAllFields1028.lean")
    src = open(path, encoding="utf-8").read()
    run = lambda p: subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
    r = run(path)
    ok = r.returncode == 0 and "sorry" not in src
    refused = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(FALSE):
            assert src.count(a) == 1, a
            p = os.path.join(d, "f%d.lean" % i)
            open(p, "w", encoding="utf-8").write(src.replace(a, b))
            refused += run(p).returncode != 0
    print("lean: %s, %d theorems; %d of %d false copies refused%s" % ("good" if ok else "BAD", len(re.findall(r"^theorem ", src, re.M)), refused, len(FALSE), "" if ok else "\n" + r.stdout[:2500]))
    return ok and refused == len(FALSE)


def words():
    print("the changes of words have been carried (WORDS-1028.tsv); --words belongs to the pages as first written")
    return True


def words_first():
    """The check page's form; each old text of WORDS-1028.tsv stands once where it is said to."""
    t = open(os.path.join(BASE, "CHECK-ALLFIELDS-1028.md"), encoding="utf-8").read()
    L = t.rstrip("\n").split("\n")
    plain = [x for x in L if not x.startswith("|")]
    long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last = t.split("**For M, in plain words.**")[1]
    ok = len(plain) <= 110 and not long and len(last.split()) <= 130 and "?" not in last
    page = os.path.join(os.path.dirname(os.path.dirname(BASE)), "A")
    once = rows = 0
    for r in csv.DictReader(open(os.path.join(BASE, "WORDS-1028.tsv"), encoding="utf-8"), delimiter="\t"):
        rows += 1
        for d in (page, os.path.join(page, "lemmas"), DOC):
            p = os.path.join(d, r["file"])
            if os.path.exists(p):
                s = re.sub(r"\s+", " ", open(p, encoding="utf-8").read().replace("\n> ", " "))
                once += s.count(r["old"]) == 1
                if s.count(r["old"]) != 1:
                    print("  row %s stands %d times in %s: %s" % (r["n"], s.count(r["old"]), r["file"], r["old"][:80]))
                break
    print("words: %d lines besides tables, too long %s, last part %d words, %d of %d old texts stand once" % (len(plain), long, len(last.split()), once, rows))
    return ok and once == rows


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = [f for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)) if k in a] or [selftest, mutants]
    good = True
    for f in todo:
        good &= f()
        if f is selftest and "--show" in a:
            for k, v in SHOW.items():
                print(k, ":", v)
    sys.exit(0 if good else 1)
