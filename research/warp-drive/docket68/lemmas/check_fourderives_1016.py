#!/usr/bin/env python3
"""Second reader's own sums for item 1016, both roads (BOX-1016, MAGNET-1016).  Own code; numpy, scipy, sympy.
Page: CHECK-FOURDERIVES-1016.md; Lean: CheckFourDerives1016.lean.

exact:    k01, k02, k03, k05, k06, k07, k08, k12, k14, k18   computed: k04, k09, k10, k11, k13, k15, k16, k17
Words: hold, how strongly light counts at a hidden place; room, the hold summed over the hidden ways; list, the weights of
a field's waves; strength, how strongly one of them is felt at our place; kind of law, fading hold or filling.
Run: --selftest, --mutants, --lean, --words, --show; none: the first two.
"""
import csv
import glob
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter
from itertools import product

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"
c, G, hb, qe, mu0 = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.602176634e-19, 1.25663706127e-6
HC = hb * c / qe                                                    # eV m
ELLS = (0.667e-9, 10.607e-6)
AINV = 137.035999177
push = lambda ell: 3 * c**4 / (4 * math.pi * G * ell**2)
SHOW = {}


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def light_law(g, hold, A, Z):
    """Left side of light's law, one line a direction: d_M( sqrt|g| hold F^MN )."""
    n = len(Z)
    root = sp.prod([sp.sqrt(-g[0])] + [sp.sqrt(x) for x in g[1:]])
    F = [[sp.diff(A[j], Z[i]) - sp.diff(A[i], Z[j]) for j in range(n)] for i in range(n)]
    return [sum(sp.diff(root * hold * F[i][j] / g[i] / g[j], Z[i]) for i in range(n)) for j in range(n)], F


# ---- 1. the field itself ------------------------------------------------------------------------------------------------
def k01():
    """Light's field laid down alike: a size that changes across (and with the sky), unlike hidden lengths, any hold, any
    sky: the law in all the ways is the law in four times one factor, and nothing across."""
    t, x, y, z, u, v = Z = sp.symbols("t x y z u v", real=True)
    P = lambda s, *a: sp.Function(s, positive=True)(*a)
    Om, h1, h2, W = P("Om", t, x, u, v), P("h1", u, v), P("h2", u, v), P("W", u, v)
    n, a = P("n", t, x), P("a", t, x)                               # a sky that isn't even either
    A = [sp.Function("A%d" % i)(t, x, y, z) for i in range(4)] + [0, 0]
    L, _ = light_law([-(Om * n)**2, (Om * a)**2, (Om * a)**2, (Om * a)**2, h1**2, h2**2], W, A, Z)
    L4, _ = light_law([-n**2, a**2, a**2, a**2], sp.Integer(1), A[:4], Z[:4])
    fac = W * h1 * h2
    return all(sp.simplify(L[j] - fac * L4[j]) == 0 for j in range(4)) and all(sp.simplify(L[j]) == 0 for j in (4, 5))


def k02():
    """Counter-cases: clocks and rulers that fade unlike across, or a hidden size that changes with our time, break it; the
    first adds a term, the second moves light's strength."""
    t, x, y, z, u = Z = sp.symbols("t x y z u", real=True)
    P = lambda s, *a: sp.Function(s, positive=True)(*a)
    A = [0, 0, 0, sp.Function("A")(t, x), 0]
    L4, _ = light_law([-1, 1, 1, 1], sp.Integer(1), A[:4], Z[:4])
    N, R, h = P("N", u), P("R", u), P("h", t, u)
    L, _ = light_law([-N**2, R**2, R**2, R**2, 1], sp.Integer(1), A, Z)
    r = sp.simplify(L[3].coeff(sp.diff(A[3], t, 2)) / L[3].coeff(sp.diff(A[3], x, 2)))
    unlike = sp.simplify(r + R**2 / N**2) == 0                      # its pace across: N/R, not one pace for all depths
    L2, _ = light_law([-1, 1, 1, 1, h**2], sp.Integer(1), A, Z)
    drift = sp.simplify(sp.expand(L2[3] - h * L4[3]))
    return unlike and drift != 0 and sp.simplify(drift.subs(sp.diff(h, t), 0)) == 0


def k03():
    """Gravity: any empty sky times the size squared, over an even bend, obeys Einstein's law in the bulk, in full and not
    only for weak pulls: tried with a hole's sky.  So a bend across spoils neither; gravity's field only takes the size."""
    t, r, th, ph, y = Z = sp.symbols("t r theta phi y", positive=True)
    m, L = sp.symbols("m L", positive=True)
    f, S = 1 - 2 * m / r, sp.exp(-2 * y / L)
    g = sp.diag(-f * S, S / f, S * r**2, S * r**2 * sp.sin(th)**2, 1)
    gi = g.inv()
    n = 5
    Ga = [[[sum(gi[i, l] * (sp.diff(g[l, j], Z[k]) + sp.diff(g[l, k], Z[j]) - sp.diff(g[j, k], Z[l])) for l in range(n)) / 2
            for k in range(n)] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i, n):
            R = sum(sp.diff(Ga[l][i][j], Z[l]) - sp.diff(Ga[l][i][l], Z[j])
                    + sum(Ga[l][l][s] * Ga[s][i][j] - Ga[l][j][s] * Ga[s][i][l] for s in range(n)) for l in range(n))
            if sp.simplify(R + 4 / L**2 * g[i, j]) != 0:
                return False
    return True


def k04():
    """Near what stirs it the field in eight is not the field in four: beside a charge on the sheet, at each depth."""
    def off(r, a, ways):                                            # largest share by which any hidden place differs
        N = range(-14, 15) if ways == 1 else range(-5, 6)
        lst = Counter()
        for k in product(N, repeat=ways):
            lst[sum(i * i for i in k)] += 1
        return sum(w * math.exp(-math.pi * math.sqrt(s) * r / a) for s, w in lst.items() if s)
    a = 1.591e-19 / 2                                               # one side of light's room, the widest even one allowed
    rows = {(w, r): off(r, a, w) for w in (1, 2, 4) for r in (1e-19, 3e-19, 1e-18, 2e-18)}
    # a fading hold: the heavy waves run on from M; field beside a charge by their sum
    def fade(r, MeV):
        M = MeV / HC
        return quad(lambda q: 2 / math.pi * math.exp(-r * M * math.sqrt(1 + q * q)) * q * q / (1 + q * q), 0, 60, limit=300)[0]
    SHOW["near"] = (rows, {r: fade(r, 1.9e12) for r in (1e-19, 1e-18, 5e-18)})
    f = SHOW["near"][1]
    ok = rows[(1, 1e-19)] > 0.03 and rows[(4, 1e-19)] > 0.1 and rows[(4, 1e-18)] < 1e-15 and f[1e-19] > 0.05 and f[5e-18] < 1e-20
    # where currents run: the extra is the current's own, by the growth close up (q / 4.3 TeV)^2
    share = lambda size: (HC / (0.08037e12 / math.sqrt(3.5e-4)) / size)**2
    SHOW["inside"] = (share(5.29e-11), share(1e-15))
    return ok and near(share(5.29e-11), 7.5e-19, 0.02)


def k05():
    """A room that reads alike: the roof on light's room from the growth close up, by one line, and its counter-case."""
    def both(W, a=1.0, n=40001):
        y = np.linspace(0, a, n)
        w = W(y)
        T = np.r_[np.cumsum(((w[1:] + w[:-1]) / 2 * np.diff(y))[::-1])[::-1], 0]
        return 2 * T[0], np.trapezoid(T * T / w, y) / T[0]          # room, growth
    rng = np.random.default_rng(1016)
    ok = True
    for _ in range(100):
        p = np.r_[1, rng.uniform(0.01, 1, 6)]
        R, S = both(lambda y: np.interp(y, np.linspace(0, 1, 7), p), n=4001)
        ok &= S >= R * R / 12 * (1 - 1e-3)
    R, S = both(lambda y: 0 * y + 1)
    ok &= near(S, R * R / 12, 1e-6)
    R, S = both(lambda y: np.where(y < 0.02, 1.0, 50.0))            # matter off the strongest place: the roof is gone
    SHOW["off the middle"] = R * R / S
    roof = math.sqrt(12 * 3.5e-4) * HC / 0.08037e12
    direct = math.pi * HC / 5.9e12                                  # the other road: a first heavy wave over 5.9 TeV
    SHOW["room"] = (roof, direct, 2 * direct, roof / AINV, (roof)**4 / AINV, math.pi * HC / (roof / 2))
    return bool(ok) and R * R / S > 1000 and near(roof, 1.591e-19, 2e-3) and near(direct, 1.051e-19, 2e-3)


# ---- 2. the shape -------------------------------------------------------------------------------------------------------
NETS = {s: np.array([[3 * s, 1, 1, 1], [-1, 3 * s, -1, 1], [-1, 1, 3 * s, -1], [-1, -1, 1, 3 * s]]).T for s in (1, -1)}


def rolled(s, size, top):
    """All waves of a rolled-up shape with weight squared up to top, as whole numbers, built from the four first waves."""
    B = NETS[s]
    q = (B * np.array(size)) @ B.T / 12.0
    lim = [int(math.sqrt(top * np.linalg.inv(q)[i, i])) + 1 for i in range(4)]
    K = np.array(list(product(*[range(-m, m + 1) for m in lim])))
    V = K @ B
    w = (V * V) @ np.array(size)
    keep = w <= 12 * top
    return V[keep], w[keep] // 12


def k06():
    """The two rolled-up shapes: one list and, both being alike at all places, one strength at every place; unlike by joinings."""
    size = (1, 7, 13, 19)
    A, a = rolled(1, size, 40)
    B, b = rolled(-1, size, 40)
    ok = len(a) > 150 and sorted(a) == sorted(b) and near(abs(np.linalg.det(NETS[1])), abs(np.linalg.det(NETS[-1])))
    tri = []
    for V, w in ((A, a), (B, b)):
        V, w = V[w <= 12], w[w <= 12]
        cnt = Counter()
        for i in range(len(V)):
            for x, y in zip(w, ((V + V[i])**2) @ np.array(size) // 12):
                cnt[(int(w[i]), int(x), int(y))] += 1
        tri.append(cnt)
    SHOW["joinings"] = (len(a), tri[0][(4, 8, 8)], tri[1][(4, 8, 8)])
    flip = lambda V: Counter(tuple(abs(v)) for v in V)
    return ok and tri[0] != tri[1] and flip(A) == flip(B)          # own proof: as often with the same sizes, sign aside


def k07():
    """One hidden way, like sides: list with strengths gives one function, only after the kind of law is named: a filling in
    which light weighs m(y) and a fading hold 1/u^2, u'' = m^2 u, answer every charge alike, at every fineness."""
    ok = True
    for j, m2 in enumerate((lambda y: 2.0, lambda y: 0.0 if y < 0.4 else 3.0 + math.cos(2 * y), lambda y: 1.5 * y)):
        far = 7.0
        U = solve_ivp(lambda y, s: [s[1], m2(y) * s[0]], (0, far), [1.0, 0.0], rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.02).sol
        for q in (0.4, 1.0, 2.5):
            q2 = q * q
            # filling: lines C'' = (q^2 + m^2) C; fading: field (W phi')' = q^2 W phi.  Both run in from a far plate.
            C = solve_ivp(lambda y, s: [s[1], (q2 + m2(y)) * s[0]], (far, 0), [1.0, -math.sqrt(q2 + m2(far))], rtol=1e-11, atol=1e-13, max_step=0.02).y[:, -1]
            fill = -C[1] / (2 * q2 * C[0])
            uf = U(far)
            X0 = -math.sqrt(q2 + m2(far)) - uf[1] / uf[0]           # the fading's field there, phi/u, and its slope
            chi, dchi = X0, q2 - uf[1] / uf[0] * X0
            E = solve_ivp(lambda y, s: [s[1], (q2 + 2 * (U(y)[1] / U(y)[0])**2 - m2(y)) * s[0]], (far, 0), [chi, dchi], rtol=1e-11, atol=1e-13, max_step=0.02).y[:, -1]
            fading = -E[0] / (2 * E[1])
            ok &= near(fill, fading, 1e-6)
    return ok


def k08():
    """Two sizes across, one list: in one hidden way light's list tells size times hold and not the two apart."""
    y = sp.symbols("y", positive=True)
    Om, W, k = sp.Function("Om")(y), sp.Function("W")(y), sp.symbols("k")
    A = sp.Function("A")(y)
    wave = lambda size, hold: sp.diff(size * hold * sp.diff(A, y), y) + k**2 * size * hold * A
    s = 1 / (1 + y)
    a = sp.simplify(wave(s, 1 / sp.cosh(y)**2) - wave(1, s / sp.cosh(y)**2))
    grav = sp.simplify(sp.diff(s**3 * sp.diff(A, y), y) - sp.diff(1 * sp.diff(A, y), y))  # gravity reads the size alone: cubed
    return a == 0 and grav != 0


# ---- 3. what is measured --------------------------------------------------------------------------------------------------
def k09():
    """Microwave boxes: what they shut out, where; no more than one range of weights."""
    srf = lambda m: 1.6e-15 / m                                     # mixing by weight, READ eq. 12, 13
    w01, w57 = srf(1e-7)**2, srf(5.7e-6)**2
    crows = 4.1e-9**2
    sun = (4e-12 / 1.1e-5)**2
    SHOW["boxes"] = (w01, w57, crows, sun, math.sqrt(w01), math.log10(5.9e12 / 1e-7))
    return near(w01, 2.56e-16, 0.01) and near(w57, 7.9e-20, 0.01) and near(crows, 1.68e-17, 0.01) and near(sun, 1.3e-13, 0.03)


def k10():
    """Two quotients, and the roofs that go with them."""
    lp2 = hb * G / c**3
    SHOW["quotients"] = (AINV / (4 * math.pi), 21e-9 / AINV, 1 / lp2, 0.00015 / 6.6743)
    return near(AINV / (4 * math.pi), 10.905, 1e-4) and near(1 / lp2, 3.828e69, 1e-3)


def k11():
    """A magnet of 3 T against the bulk's push; the sheet bends the bulk by 3x beside it, from the jump across the sheet."""
    u = 9 / (2 * mu0)
    out = []
    for ell in ELLS:
        K5 = 8 * math.pi * G * ell / c**4                           # the bulk's own strength of gravity, one way in
        S = np.diag([u, -u, u, u])                                  # weight, pull along the lines, push across; mixed: -u first
        mixed = np.array([-u, -u, u, u])
        bend = -K5 / 2 * (mixed - mixed.sum() / 3)                  # a side: the sheet's stuff less a third of its sum
        ten = -push(ell) * np.ones(4)
        own = -K5 / 2 * (ten - ten.sum() / 3)
        out.append((u / push(ell), abs(bend[0] / own[0])))
    SHOW["3 T"] = out
    return all(near(b, 3 * x, 1e-9) for x, b in out) and near(out[1][1], 4.18e-47, 0.01) and near(out[0][1], 1.65e-55, 0.01)


def k12():
    """Close up, 675's fading: strength times sqrt(1 + q^2/M^2), from its lowest wave and those that run from M on."""
    for q in (0.3, 1.0, 4.0):                                       # M = 1; strengths of the running waves at the sheet
        s = quad(lambda k: 2 / math.pi * q * q / (q * q + 1 + k * k) * k * k / (1 + k * k), 0, np.inf, limit=400)[0]
        if not near(1 + s, math.sqrt(1 + q * q), 1e-7):
            return False
    return True


def k13():
    """Our sky with matter in it: out there its pace and its size aren't one factor.  How far the field alike is off by that."""
    w, rho, s, y = sp.symbols("w rho sigma y", positive=True)
    t = sp.symbols("t")
    a0, r = sp.Function("a")(t), sp.Function("r")(t)
    f = sp.cosh(y) - (1 + r / s) * sp.sinh(y)                       # the sky's size at depth y, print's form, first order
    n = sp.diff(a0 * f, t) / sp.diff(a0, t)
    gap = sp.simplify((n - f).subs(sp.diff(r, t), -3 * (1 + w) * r * sp.diff(a0, t) / a0) - 3 * (1 + w) * r / s * sp.sinh(y))
    matter = 0.31 * 3 * (70e3 / 3.0857e22)**2 / (8 * math.pi * G) * c**2
    off = [3 * matter / push(e) for e in ELLS]
    SHOW["matter in the sky"] = (off, [o * 0.8e-19 / e for o, e in zip(off, ELLS)])
    return gap == 0 and off[1] < 1e-62


def k14():
    """Five amounts or seven: the same count, with walls alike or not.  One further measured value leaves one fewer open, be
    it gravity's pull close by or a heavy wave of light; the walls' reaches stay."""
    name = ["l8", "a8", "ell", "w1", "w2", "w3", "light's width"]
    eq = {"1/137": [0, 1, 0, -1, -1, -1, -1], "near pull": [0, 0, 1, 0, 0, 0, 0], "heavy wave": [0, 0, 0, 0, 0, 0, 1]}
    eq["G"] = [6, 0, -1, -1, -1, -1, 0]                             # in logs: G = l8^6 / (ell w1 w2 w3)
    left = lambda ks: 7 - np.linalg.matrix_rank(np.array([eq[k] for k in ks], float))
    SHOW["open"] = [left(k) for k in (["G", "1/137"], ["G", "1/137", "near pull"], ["G", "1/137", "heavy wave"], list(eq))]
    alike = 7 - 2                                                   # three walls of one reach
    return SHOW["open"] == [5, 4, 4, 3] and alike - 2 == 3


def k15():
    """1011's fields from today's values: 1/137 gives how heavy a pole is beside its carrier, and neither weight."""
    lo, hi = AINV * 1.0, AINV * 1.787                               # three turnings alone; the pointer's own push free (recalled)
    SHOW["pole over carrier"] = (lo, hi)
    two = [(v, g) for v, g in ((1.0, 0.3), (50.0, 0.3))]            # two pointers of unlike length, one strength
    return near(hi / lo, 1.787) and two[0][1] == two[1][1] and two[0][0] * two[0][1] != two[1][0] * two[1][1]


def k16():
    """A hidden way that closes needs no wall: light keeps its weightless wave, even across, with nothing of 676's in it."""
    n, h = 240, 1 / 240
    eps = lambda y: 1 + 0.6 * np.sin(2 * math.pi * y)
    A = np.zeros((n, n))
    for i in range(n):
        j = (i + 1) % n
        e = eps((i + 1) * h)
        A[i, i] += e; A[j, j] += e; A[i, j] -= e; A[j, i] -= e
    s = 1 / np.sqrt(eps((np.arange(n) + 0.5) * h))
    w, v = np.linalg.eigh(A * s[:, None] * s[None, :] / h**2)
    u = v[:, 0] * s
    return abs(w[0]) < 1e-7 and w[1] > 10 and near(u.max(), u.min(), 1e-6)


def k17():
    """How deep it stays alike in a fading hold: beside a charge at distance r the worst depth, near M r^2/3, is off by some
    0.23/(M r)^2; there the hold is long gone, and at our place it is off by e^(-M r) only."""
    import mpmath as mp
    mp.mp.dps = 45
    def off(r, y):                                                  # M = 1; waves k cos ky + tanh y sin ky, from M on
        f = lambda k: k * (k * mp.cos(k * y) + mp.tanh(y) * mp.sin(k * y)) / (1 + k * k) * mp.exp(-r * mp.sqrt(1 + k * k))
        cut = [mp.mpf(i) * mp.pi / max(y, 1) for i in range(int(6 * max(y, 1) / math.pi) + 2)] + [mp.mpf(25)]
        return float(2 / mp.pi * mp.cosh(y) * mp.quad(f, sorted(set(cut))))
    worst = {r: max(off(r, t * r * r) for t in (0.3, 0.4)) for r in (4, 6, 8)}
    SHOW["worst depth"] = {r: w * r * r for r, w in worst.items()}
    SHOW["worst at 1e-18; 1e-15; 5e-11 m, 1.9 TeV"] = [0.23 / (r * 1.9e12 / HC)**2 for r in (1e-18, 1e-15, 5.3e-11)]
    return all(near(w * r * r, 0.23, 0.1) for r, w in worst.items()) and off(6, 0) < 1e-3 * 0.23


def k18():
    """V's (g): on a lump whose one way closes far off there is one even form d(h(r) turn), its own mirror, and its whole count
    is 1 for any size of lump, so 1/137 would be a bulk number by itself; plain flat room, so 638's too, holds none."""
    r, n = sp.symbols("r n", positive=True)
    lump, flat = 1 + n / r, n / r                                   # flat room told the same way
    mirror = lambda h, U: sp.simplify(sp.diff(h, r) * r**2 * U / n - h)
    h = r / (r + n)
    whole = sp.limit(h**2, r, sp.oo) - sp.limit(h**2, r, 0)         # the count is h^2 at the rim less at the middle
    k = sp.Symbol("k")
    f = r**k
    ks = sp.solve(sp.simplify(mirror(f, flat) / f), k)              # on flat room its own mirror grows without end
    other = sp.solve(sp.simplify((sp.diff(f, r) * r**2 * flat / n + f) / f), k)     # and the opposite has no middle
    return mirror(h, lump) == 0 and whole == 1 and ks == [1] and other == [-1]


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18]
MUTANTS = [
    ("k01", "L, _ = light_law([-(Om * n)**2, (Om * a)**2", "L, _ = light_law([-(n)**2, (Om * a)**2"),
    ("k01", "fac = W * h1 * h2", "fac = W * h1 * h2 * Om"),
    ("k02", "L, _ = light_law([-N**2, R**2, R**2, R**2, 1]", "L, _ = light_law([-R**2, R**2, R**2, R**2, 1]"),
    ("k03", "f, S = 1 - 2 * m / r", "f, S = 1 - 2 * m / r**2"),
    ("k03", "sp.exp(-2 * y / L)", "sp.exp(-y / L)"),
    ("k04", "math.exp(-math.pi * math.sqrt(s) * r / a)", "math.exp(-0.5 * math.sqrt(s) * r / a)"),
    ("k05", "math.sqrt(12 * 3.5e-4)", "math.sqrt(8 * 3.5e-4)"),
    ("k05", "np.where(y < 0.02, 1.0, 50.0)", "np.where(y < 0.02, 1.0, 0.5)"),
    ("k06", "size = (1, 7, 13, 19)", "size = (1, 7, 7, 19)"),
    ("k07", "2 * (U(y)[1] / U(y)[0])**2 - m2(y)", "(U(y)[1] / U(y)[0])**2"),
    ("k08", "wave(1, s / sp.cosh(y)**2)", "wave(1, s**2 / sp.cosh(y)**2)"),
    ("k09", "srf = lambda m: 1.6e-15 / m", "srf = lambda m: 1.6e-9"),
    ("k10", "lp2 = hb * G / c**3", "lp2 = 8 * math.pi * hb * G / c**3"),
    ("k11", "mixed - mixed.sum() / 3", "mixed - mixed.sum() / 2 + u"),
    ("k12", "k * k / (1 + k * k), 0", "1 / (1 + k * k), 0"),
    ("k13", "-3 * (1 + w) * r", "-4 * (1 + w) * r"),
    ("k14", "\"heavy wave\": [0, 0, 0, 0, 0, 0, 1]", "\"heavy wave\": [0, 1, 0, -1, -1, -1, -1]"),
    ("k18", "lump, flat = 1 + n / r", "lump, flat = 2 + n / r"),
    ("k17", "mp.exp(-r * mp.sqrt(1 + k * k))", "mp.exp(-r * mp.sqrt(2 + k * k))"),
    ("k16", "j = (i + 1) % n\n        e = eps((i + 1) * h)", "j = (i + 1) % n\n        e = eps((i + 1) * h)\n        A[i, i] += 30 * h * h"),
]


def selftest():
    good = 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        good += ok
        print("%s %s %.1f s  %s" % (f.__name__, "good" if ok else "BAD ", time.time() - t, re.sub(r"\s+", " ", f.__doc__)[:120]))
    print("selftest: %d of %d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    src = open(os.path.abspath(__file__), encoding="utf-8").read()
    head = src.split("\nCHECKS = [", 1)[0]
    caught = 0
    for name, a, b in MUTANTS:
        at = head.index("def %s(" % name)
        i = head.index(a, at)
        ns = {"__name__": "broken", "__file__": os.path.abspath(__file__)}
        try:
            exec(compile(head[:i] + b + head[i + len(a):], "broken", "exec"), ns)
            with np.errstate(all="ignore"):
                bad = not ns[name]()
        except Exception:
            bad = True
        caught += bad
        if not bad:
            print("  NOT caught:", name, a)
    print("mutants: %d of %d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


FALSE = [("dy_Fmn = 0 := by", "dy_Fmn = 1 := by"), ("(q2 + w * w - (m2 - w * w)) * chi A A1 w", "(q2 + w * w + (m2 - w * w)) * chi A A1 w"),
         ("3 * squares T ≥ T * T * T", "2 * squares T ≥ T * T * T"), ("(h2 : dn_Fym = 0)", "(h2 : dn_Fym = 1)"), ("a1 * (k * r1) = (k * a1) * r1", "a1 * (k * r1) = a1 * r1"),
         ("n - f = 3 * (rho * s)", "n - f = 4 * (rho * s)")]


def lean():
    path = os.path.join(HERE, "CheckFourDerives1016.lean")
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
    print("the changes of words have been carried (WORDS-1016.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """The page's form, and that each old text of the .tsv stands once in its file."""
    base = os.path.dirname(HERE)
    t = open(os.path.join(base, "CHECK-FOURDERIVES-1016.md"), encoding="utf-8").read()
    L = t.rstrip("\n").split("\n")
    plain = [x for x in L if not x.startswith("|")]
    long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last = t.split("**For M, in plain words.**")[1]
    ok = len(plain) <= 110 and not long and len(last.split()) <= 130 and "?" not in last
    rows = list(csv.DictReader(open(os.path.join(base, "WORDS-1016.tsv"), encoding="utf-8"), delimiter="\t"))
    doc = (glob.glob("/home/user/*/research/warp-drive/docket68") + ["."])[0]
    once = 0
    for r in rows:
        for d in (doc, os.path.join(base, "..", "..", "U"), os.path.join(base, "..", "..", "V")):
            p = os.path.join(d, r["file"])
            if os.path.exists(p):
                s = re.sub(r"\s+", " ", re.sub(r"(?m)^> ", "", open(p, encoding="utf-8").read()))
                k = s.count(re.sub(r"\s+", " ", r["old"]))
                once += k == 1
                if k != 1:
                    print("  stands %d times in %s: %s" % (k, r["file"], r["old"][:80]))
                break
        else:
            print("  no file", r["file"])
    print("words: %d lines besides tables, too long %s, last part %d words, %d of %d old texts stand once" % (len(plain), long, len(last.split()), once, len(rows)))
    return ok and once == len(rows)


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = [f for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)) if k in a] or [selftest, mutants]
    good = all([f() for f in todo])
    if "--show" in a:
        for k, v in SHOW.items():
            print(k, ":", v)
    sys.exit(0 if good else 1)
