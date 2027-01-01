#!/usr/bin/env python3
"""buildb_1031.py -- second reader: CHECK-POSITIONS-X2.md; its corrections are worked in (X2).
Item 1031, builder B: the nine positions on our plane past one, two, three walls (3.x, 4.x, 6.x),
bare and laid; the bare place for all 21 that aren't in our region; what can stand in five to eight open directions.
Own code, lengths in m, times in s; each sum takes one arrangement, held fixed for the sum.

  --selftest   b01 to b24        --mutants   broken copies, each caught by its own check
  --write      writes BUILDB-1031.tsv     --table   prints the page's tables      --words   old texts stand once
(run with python3.11 -B)

Folds e of a place: clocks there run x = e^e times slower than ours, its gravity is 1/x^2 of ours, a weight there reads
1/x of itself from here. Pairs: l = 0.667 nm; 10.607 um. A wall reaches a = 1.5 to 6 l5 (the record's choice).
"""
import itertools
import math
import os
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import jn_zeros, jv

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAME = HERE
G, C, HB, KB, QE = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 10.607e-6)
WALLS = (1.5, 6.0)
LSKY = C / (67.4e3 / 3.0857e22 * math.sqrt(0.685))        # radius of our sky once only the dark energy is left
YEAR, LN2 = 3.15576e7, math.log(2)
NBODY = 2.5e28                                            # bits of a body's README, long code (record)
AL, ME, MP = 7.2973525693e-3, 0.51099895, 938.27208       # light's strength; MeV
A0 = HB * C / (ME * 1e6 * QE * AL)
LEP = 102.6e3                                             # MeV: a lasting charged lepton is heavier (READ hep-ex/0107015)
LHC = 1090e3                                              # MeV: a lasting chargino (READ 1902.01636, abstract)
TCMB = 2.7255                                             # K, our oldest light, F3
FLESH, BONES, BONDS = (2e8, 2e9), (2e10, 4e10), (1e13, 2e14)   # gravity over light, 70 kg (record)
GRAIN_G = 1e8 / (math.pi * G * 2650 ** 2 * 2.5e-7)        # the same for a 1 mm grain of rock (frame, f10)
STAR = 1e-5                                               # weakest gravity that lights a star (record, estimate)
MUT = ""
OUT = {}


def m(name):
    return MUT == name


def l5(l):
    return (LP ** 2 * l) ** (1 / 3)


def wall(l):
    return tuple(w * l5(l) for w in WALLS)


def l8(l, a):
    return ((2 / 15) * a ** 3 * l5(l) ** 3) ** (1 / 6)


def ball(d):
    return 2 * math.pi ** (d / 2) / math.gamma(d / 2)


POS = {"3.1": (1, 13.), "3.2": (1, math.log(2)), "3.3": (1, 100.), "4.1": (2, 20.), "4.2": (2, math.log(3)), "4.3": (2, 90.),
       "6.1": (3, 30.), "6.2": (3, math.log(4)), "6.3": (3, 110.)}                      # ways let go k, folds e (the frame's)
NAME = {"3.1": "well past one wall", "3.2": "one step past one wall", "3.3": "far past one wall", "4.1": "well past two walls",
        "4.2": "one step past two walls", "4.3": "far past two walls", "6.1": "well past three walls", "6.2": "one step past three walls",
        "6.3": "far past three walls"}
REG = {2: (1, 0), 3: (0, 1), 4: (0, 2), 5: (1, 1), 6: (0, 3), 7: (1, 2), 8: (1, 3)}     # depth let go, walls let go
H0 = C / LSKY                                             # our sky's growth once only the dark energy is left, 1/s


# ---- light: whose, how strong, how many ways -------------------------------------------------------------------------
def vac(r):
    """(alpha/pi)^2 units: what a pair of weight r (over the electron's) adds to the electron's own magnetism"""
    def K(s):
        return quad(lambda x: x * x * (1 - x) / (x * x + (1 - x) * s), 0, 1)[0]

    def f(t):                                              # s = 4 r^2 / (1 - t^2), ds/s = 2 t dt / (1 - t^2)
        s = 4 * r * r / (1 - t * t)
        return 2 * t / (1 - t * t) * (1 + 2 * r * r / s) * t * K(s)
    return quad(f, 0, 1, limit=200)[0] / 3


def b01():
    """our kinds at the nine would have been made here: four marks that don't lean on each other"""
    need = {k: LEP / (ME * math.exp(-e if not m("b01") else e)) for k, (_, e) in POS.items()}
    OUT["need"] = need
    ok = all(v > 4e5 for v in need.values()) and abs(need["3.2"] / 4.016e5 - 1) < 2e-3
    ok &= abs(vac(1.0) - (119 / 36 - math.pi ** 2 / 3)) < 1e-6 and abs(vac(0.5109989 / 105.6584) - 1.0942583) < 2e-4
    shift = {k: vac(math.exp(-POS[k][1])) * (AL / math.pi) ** 2 for k in ("3.2", "4.2", "6.2")}
    OUT["g2"] = shift
    ok &= all(v > 1e5 * 1e-12 for v in shift.values())               # theory and measurement agree to 1 in 1e12 of g/2 (READ)
    run = {}                                                        # an atom against a capacitor: 8e-8 (record, 1203.5425)
    for k, (_, e) in POS.items():
        wide = HB * C / (ME * 1e6 * QE * math.exp(-e))               # the grain's own wave, read here, m
        run[k] = 2 * AL / (3 * math.pi) * math.log(min(wide, 1e-2) / A0) if wide > A0 else 0.
    OUT["run"] = run
    ok &= all(run[k] > 1e-3 for k in POS if k[2] != "2") and all(run[k] < 1e-12 for k in ("3.2", "4.2", "6.2"))
    return ok, "times too light: %s; magnetism off by %.0e to %.0e; strength would run by %.1f to %.1f in 100" % (
        ", ".join("%s %.0e" % kv for kv in need.items()), min(shift.values()), max(shift.values()),
        100 * min(v for v in run.values() if v > 0), 100 * max(run.values()))


def b02():
    """one light field, any strength that is nowhere nought on the way: one weightless wave, even across, so one charge for
    all; nought at one spot: two lights"""
    n = 240; y = np.linspace(0, 10, n); h = y[1] - y[0]
    rng = np.random.default_rng(3); ok = True; worst = 0
    for kind in range(4):
        f = (1 + y) ** -2. if kind == 0 else np.exp(-3 * y / 3) if kind == 1 else 1 - .9999 * np.exp(-(y - 4) ** 2) if kind == 2 else .05 + rng.random(n)
        g = (f[:-1] + f[1:]) / 2
        if m("b02"): g[n // 2] = 0
        K = np.zeros((n, n))
        for i in range(n - 1):
            K[i, i] += g[i]; K[i + 1, i + 1] += g[i]; K[i, i + 1] -= g[i]; K[i + 1, i] -= g[i]
        w, v = eigh(K / h / h, np.diag(f), subset_by_index=(0, 1))
        ok &= abs(w[0]) < 1e-7 and w[1] > 1e-5
        worst = max(worst, v[:, 0].std() / abs(v[:, 0].mean()))
    f = np.cos(np.linspace(0, math.pi, n)) ** 2; g = (f[:-1] + f[1:]) / 2; g[n // 2 - 1] = 0; f = f + 1e-9
    K = np.diag(np.r_[g, 0] + np.r_[0, g]) - np.diag(g, 1) - np.diag(g, -1)
    w = eigh(K / h / h, np.diag(f), subset_by_index=(0, 2), eigvals_only=True)
    ok &= abs(w[1]) < 1e-6 < w[2]
    return ok and worst < 1e-5, "four holds, a dip to 1e-4 among them: one wave, even to %.0e; a spot of nought: two" % worst


def local_light(k, nu=None):
    """own length, in walls' reaches, from which our light has four directions at a place e folds along k ways let go.
    Weight of the light field past the walls: pace^-4 in all (727), so pace^-(1+k) once the held ways are summed"""
    n = 1 + k; nu = (n + 1) / 2
    return n, nu, k + n + 2                                          # the loose waves fade as (reach/r)^(2k+3) beside 1/r


def b03():
    """at all nine our light has four directions at the width of an atom and of a core: WAYS doesn't fail there"""
    n, nu, p = local_light(1)
    I = lambda u: quad(lambda x: x * jv(nu, x) ** 2 * math.exp(-x * u), 0, min(300, 60 / u), limit=400)[0]
    got = []
    for e in (16., 28.):
        root = brentq(lambda s: 2 * math.exp(e) * I(math.exp(s)) - 1, 0, 20, xtol=1e-6)
        got.append(root)
    slope = (got[1] - got[0]) / 12
    ok = abs(slope - 1 / p) < 4e-3 and p == (5 if not m("b03") else 6)
    frm = {}
    for key, (k, e) in POS.items():
        p = local_light(k)[2]
        frm[key] = [math.exp(e / p) * wall(l)[1] for l in ELLS]
    OUT["four"] = frm
    worst = max(x[1] for x in frm.values())
    return ok and worst < 1e-15 < A0, "slope %.4f against 1/5; four ways from %.0e m at the worst; a core is 1e-15, an atom 5e-11" % (slope, worst)


def b04():
    """the sky's heat at a place that shares our light: our oldest light, F3, read there x times as warm"""
    T = {k: TCMB * (math.exp(e) if not m("b04") else 1) for k, (_, e) in POS.items()}
    lim = math.log(310 / TCMB); OUT["F3"] = T; OUT["F3 folds"] = lim
    ok = all((T[k] > 310) == (k[2] != "2") for k in POS) and abs(lim - 4.734) < 2e-3
    atom = math.log(3000 / TCMB); ok &= abs(atom - 7.0) < .01                  # 3,000 K: where our own sky's atoms came whole (record)
    return ok, "310 K from %.2f folds on, 3,000 K from %.2f; %s" % (lim, atom, ", ".join("%s %.2g" % kv for kv in T.items()))


def b05():
    """a sky that grows is never colder than its growth: h-bar H / 2 pi k (known law, recalled), own clocks"""
    T0 = HB * H0 / (2 * math.pi * KB)
    T = {k: T0 * math.exp(e) for k, (_, e) in POS.items()}
    lim = math.log(310 / T0); OUT["grow"] = T; OUT["grow folds"] = lim
    if m("b05"): T = {k: T0 for k in T}
    ok = abs(T0 / 2.2e-30 - 1) < .02 and all((T[k] > 310) == (k[2] == "3") for k in POS) and abs(lim - 74.0) < .1
    atom = math.log(3000 / T0); ok &= abs(atom - 76.3) < .1
    return ok, "here %.1e K; 310 K from %.1f folds on, 3,000 K from %.1f; 3.3 %.0e, 4.3 %.0e, 6.3 %.0e K" % (T0, lim, atom, T["3.3"], T["4.3"], T["6.3"])


def b06():
    """from where on a grain's own wave is wider than its sky"""
    e = math.log(LSKY * ME * 1e6 * QE / (HB * C)); p = math.log(LSKY * MP * 1e6 * QE / (HB * C)); OUT["wave"] = (e, p)
    sky = {k: LSKY * math.exp(-POS[k][1]) for k in POS}; OUT["sky"] = sky
    if m("b06"): e += 5
    return 88.5 < e < 89.5 and 96 < p < 97 and all(POS[k][1] > e for k in ("3.3", "4.3", "6.3")), \
        "electron %.1f folds, proton %.1f; skies %.1e; %.1e; %.1e m" % (e, p, sky["3.3"], sky["4.3"], sky["6.3"])


def b07():
    """kinds of n's own that carry OUR light, all weights one number heavier: as read here 2.0e5 times ours (or 2.1e6 by the
    newer machine); their form is ours in their own atom lengths; what gravity over light is then; how deep they may lie"""
    f = LEP / ME; g = f * f if not m("b07") else f; f2 = LHC / ME
    deep = [math.log(HB * C / l8(l, a) / (f * MP * 1e6 * QE)) for l in ELLS for a in wall(l)]
    OUT["heavy"] = (f, g, f2 * f2, min(deep), max(deep))
    ok = abs(f / 2.008e5 - 1) < 1e-3 and abs(g / 4.03e10 - 1) < 5e-3 and g > FLESH[1] * 15 and g > BONES[1] and f2 * f2 < GRAIN_G
    ok &= 7.5 < min(deep) < 9 and 12 < max(deep) < 12.5 and max(deep) < 13
    return ok, "%.1e times as heavy: gravity over light %.1e (%.0e) against flesh 2e8 to 2e9, bones 2e10 to 4e10, a grain %.0e; room down to %.1f to %.1f folds" % (
        f, g, f2 * f2, GRAIN_G, min(deep), max(deep))


def yuk(D, n=6000, rmax=60.):
    r = np.linspace(rmax / n, rmax, n); h = r[1] - r[0]
    V = -np.exp(-r / D) / r
    w, v = eigh_tridiagonal(1 / h ** 2 + V, np.full(n - 1, -.5 / h ** 2), select="i", select_range=(0, 0))
    return w[0], float((v[:, 0] ** 2 * r).sum())


def b08():
    """the pull that makes a join needn't be weightless: hydrogen stands while it reaches 0.84 atom lengths, and has our
    size to 1 in 100 from a reach of some nine on"""
    def slope(D):
        s = solve_ivp(lambda r, u: [u[1], -2 * math.exp(-r / D) / r * u[0]], (1e-8, 60 * D), [1e-8, 1.], rtol=1e-10, atol=1e-13)
        return s.y[1][-1]
    crit = brentq(slope, .5, 1.2, xtol=1e-6)
    one = brentq(lambda D: yuk(D)[1] / yuk(1e9)[1] - 1.01, 4, 40, xtol=1e-3)
    if m("b08"): crit *= 1.19
    ev = lambda D: HB * C / (D * A0) / QE
    OUT["reach"] = (crit, one, ev(crit), ev(one))
    return abs(crit - .83991) < 2e-4 and 7 < one < 11 and abs(yuk(1e9)[0] + .5) < 1e-3, \
        "stands from %.4f atom lengths (a light of %.1f keV), size to 1 in 100 from %.1f (%.0f eV)" % (crit, ev(crit) / 1e3, one, ev(one))


# ---- five to eight open directions ------------------------------------------------------------------------------------
def b09():
    """a pull that ends, with a floor: depth x width^2 needed, in units of hbar^2 / 2M, in d ways to go"""
    half = {3: math.pi / 2, 5: math.pi, 7: brentq(lambda x: math.sin(x) / x - math.cos(x), 4, 4.7)}
    need = {d: (half[d] if d in half else jn_zeros(d // 2 - 2, 1)[0]) ** 2 for d in range(3, 8)}
    for d in (3, 4, 5, 6, 7):                                          # second road: count the knot by running outward at no energy
        def u_end(q):
            s = solve_ivp(lambda r, y: [y[1], -(d - 1) / r * y[1] - q * y[0]], (1e-6, 1), [1, 0], rtol=1e-9, atol=1e-12)
            return s.y[1][-1] + (d - 2) * s.y[0][-1]                   # outside it has to run as r^(2-d)
        q = brentq(u_end, .3 * need[d], 1.3 * need[d])
        if abs(q / need[d] - 1) > 1e-4: return False, "d=%d: %.4f, %.4f" % (d, q, need[d])
    if m("b09"): need[4] = need[3]
    dq = 35 * 2.1 ** 2 * 938.9 / 197.327 ** 2                          # heavy hydrogen's core: 35 MeV deep, 2.1e-15 m wide (recalled)
    OUT["need d"] = need; OUT["deuteron"] = dq
    return need[3] < dq < need[4] and all(need[d] < need[d + 1] for d in range(3, 7)), \
        ", ".join("%d ways %.2f" % kv for kv in need.items()) + "; heavy hydrogen's core has %.2f" % dq


def b10():
    """neighbours of a grain in the tightest even heap, counted: 12 here; 24, 40, 72, 126 in four to seven ways"""
    D = lambda n: 2 * n * (n - 1)
    brute = {n: sum(1 for v in itertools.product((-1, 0, 1), repeat=n) if sum(x * x for x in v) == 2 and sum(v) % 2 == 0) for n in (3, 4, 5)}
    e8 = [tuple(2 * x for x in v) for v in itertools.product((-1, 0, 1), repeat=8) if sum(x * x for x in v) == 2]
    e8 += [v for v in itertools.product((-1, 1), repeat=8) if math.prod(v) == 1]
    r1, r2 = (2, 2) + (0,) * 6, (0, -2, 2) + (0,) * 5
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    e7 = [v for v in e8 if dot(v, r1) == 0]; e6 = [v for v in e7 if dot(v, r2) == 0]
    got = (brute[3], brute[4], brute[5], len(e6), len(e7))
    if m("b10"): got = (12, 20, 40, 72, 126)
    OUT["near"] = got
    return got == (12, 24, 40, 72, 126) and len(e8) == 240 and D(4) == 24, str(got)


def b11():
    """a hand is lost where a fourth way is open that is longer than the thing: its mirror image is a plain turn"""
    hand = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1], [0, 0, 0]], float) * np.array([[1.], [1.1], [1.2], [1.3], [0]])
    mirror = hand * [-1, 1, 1]
    p4 = np.c_[hand, np.zeros(5)]
    def turn(t):
        R = np.eye(4); c, s = math.cos(t), math.sin(t); R[0, 0] = c; R[0, 3] = -s; R[3, 0] = s; R[3, 3] = c
        return p4 @ R.T
    dist = lambda P: np.linalg.norm(P[:, None] - P[None], axis=2)
    ok = all(np.allclose(dist(turn(t)), dist(p4)) for t in np.linspace(0, math.pi, 7)) and np.allclose(turn(math.pi)[:, :3], mirror)
    ok &= np.allclose(turn(math.pi)[:, 3], 0)
    vol = lambda P: np.linalg.det(P[1:4] - P[0])
    ok &= vol(hand) * vol(mirror) < 0                                   # in three ways no turn does it
    signs = [s for s in itertools.product((-1, 1), repeat=3) if math.prod(s) == 1]
    ok &= (-1, 1, 1) not in signs
    if m("b11"): ok &= np.allclose(turn(math.pi / 2)[:, :3], mirror)
    return ok, "turned half round through the fourth way a left hand lies as a right one; no length changes on the way"


def b12():
    """the bare places: how wide, how long, how many bits; nothing lies at rest"""
    res = {}; we = HB * C / (ME * 1e6 * QE)                                # an electron's own wave
    for r, (dep, k) in REG.items():
        rows = []
        for l in ELLS:
            for a in wall(l):
                b = 1 / math.sqrt(dep / l ** 2 + k / a ** 2)              # length of the place's own bend
                t = math.pi / 2 * b / C
                bits = (ball(4) / (4 * LN2) * (b / l5(l)) ** 3) if k == 0 else ball(7) / (4 * LN2) * (b / l8(l, a)) ** 6
                rows.append((b, t, bits, C * C / b))
        res[r] = rows
    if m("b12"): res[3] = [(1e-9, 1, 1, 1)] * 4
    OUT["bare"] = res; OUT["wave/place"] = {r: (we / max(x[0] for x in res[r]), we / min(x[0] for x in res[r])) for r in res}
    b = lambda r, i=0: [x[i] for x in res[r]]
    ok = abs(b(2)[0] / .667e-9 - 1) < 1e-9 and max(b(2)) < 1.1e-5 and all(max(b(r)) < 1e-24 for r in res if r != 2)
    ok &= OUT["wave/place"][2][1] < 1e-3 and all(OUT["wave/place"][r][0] > 4e11 for r in res if r != 2)   # room for an electron in 2 only
    ok &= min(b(2, 2)) > 1e52 and abs(min(b(3, 2)) / 302 - 1) < .01 and max(b(3, 2)) < 2e4
    # second road for the time: a ray crosses pi/2 bends while the thing falls off, by the thing's own watch
    s = solve_ivp(lambda s, y: [y[1], (2 * y[1] ** 2 + y[0] ** 2) / y[0]], (0, 1.5), [1, 0], rtol=1e-10, atol=1e-12)
    ok &= abs(s.y[0][-1] * math.cos(1.5) - 1) < 1e-4
    return ok, "; ".join("%d: %.1e to %.1e m, %.0e to %.0e bits" % (r, min(b(r)), max(b(r)), min(b(r, 2)), max(b(r, 2))) for r in res)


def b13():
    """a hole of the place's own past k walls, no wider than the place's bend: 1/k^3 of the bits that the frame gives"""
    bits = {k: sorted(ball(7) / (4 * LN2) * (a / math.sqrt(k) / l8(l, a)) ** 6 for l in ELLS for a in wall(l)) for k in (1, 2, 3)}
    wid = {k: [(a / math.sqrt(k)) / l8(l, a) for l in ELLS for a in wall(l)] for k in (1, 2, 3)}
    if m("b13"): bits[2] = bits[1]
    OUT["own hole"] = {k: (v[0], v[-1]) for k, v in bits.items()}; OUT["own hole grains"] = {k: (min(v), max(v)) for k, v in wid.items()}
    ok = all(abs(bits[1][0] / bits[k][0] / k ** 3 - 1) < 1e-9 for k in (2, 3)) and 290 < bits[1][0] < 310 and 1.9e4 < bits[1][-1] < 2e4
    return ok, "; ".join("%d let go %.0f to %.0f bits" % (k, v[0], v[-1]) for k, v in bits.items())


def own_gravity(k, e):
    """own metre: where five directions begin and where four do. Our gravity's one wave sees l as l/x there (815), and the
    loose waves fade as (reach/r)^(2k+4) beside it, 1/x^2 as strong"""
    five, four = [], []
    for l in ELLS:
        for a in wall(l):
            lo = max(a, a * math.exp(3 * e / (2 * k + 5))); hi = max(.85 * l / math.exp(e), a * math.exp(e / (k + 2)))
            five.append(lo); four.append(hi)
    return five, four


def b14():
    """the hole for a body's README by n's own rulers, and whether it reaches out to the place"""
    r = [(4 * LN2 * NBODY / ball(4)) ** (1 / 3) * l5(l) for l in ELLS]
    E = [3 * NBODY * LN2 * HB * C / (4 * math.pi) / x for x in r]
    broad = sorted(x / a for x, l in zip(r, ELLS) for a in wall(l))      # the hole in walls' reaches
    out, cover = {}, {}
    for key, (k, e) in POS.items():
        x = math.exp(e); far = (x - 1) / math.sqrt(k) if not m("b14") else 1  # straight distance from our place, in reaches
        cover[key] = "yes" if far < broad[0] / 3 else "no" if far > broad[-1] * 3 else "at its edge"
        out[key] = ([y / x for y in r], [y * x for y in E])
    OUT["hole"] = (r, E, broad, out, cover)
    ok = abs(r[0] / 8.49e-18 - 1) < .01 and abs(E[0] / 1.5e19 - 1) < .05 and abs(E[1] / 6.1e17 - 1) < .02
    ok &= cover == {"3.1": "yes", "3.2": "yes", "3.3": "no", "4.1": "at its edge", "4.2": "yes", "4.3": "no", "6.1": "no", "6.2": "yes", "6.3": "no"}
    return ok, "%.1e; %.1e m; %.0e to %.0e reaches; %s" % (*r, broad[0], broad[-1], cover)


# ---- what stands there, if its kinds are its own ----------------------------------------------------------------------
SPEED = {"body": (math.sqrt(8 * 1e3 / 1e3), math.sqrt(8 * 1e4 / 1e3), 1.7), "grain": (math.sqrt(8 * 1e8 / 2650),) * 2 + (1e-3,),
         "water": (math.sqrt(4.8 * QE / 1.6605e-27),) * 2 + (1e-10,), "atom": (AL * C,) * 2 + (5.29e-11,), "core": (.2 * C,) * 2 + (1e-15,)}


def b15():
    """the verdicts for the nine, body, molecule, grain, by whose light and kinds"""
    grow = {k: H0 * math.exp(e) for k, (_, e) in POS.items()}
    V = {}
    for key, (k, e) in POS.items():
        g = math.exp(-2 * e); f, go = OUT["heavy"][:2] if "heavy" in OUT else (LEP / ME, (LEP / ME) ** 2)
        for t in ("body", "water", "grain"):
            lo, hi, size = SPEED[t]
            torn = grow[key] * size > lo; hot = OUT["grow"][key] > 310 if "grow" in OUT else False
            V[key, t, "ours"] = ("no", "HOLD") if not m("b15") else ("yes", "")
            lim = {"body": FLESH[1], "water": 1e40, "grain": GRAIN_G}[t]
            V[key, t, "heavy"] = ("no", "no room") if e > OUT["heavy"][4] else ("no", "WEIGHT") if go > lim else ("open", "HEAVY")
            V[key, t, "own"] = ("no", "SKY, COLD, if kept (KEPT)") if torn or hot else ("open", "TWIN" + (", STOCK, START" if t == "body" and g < STAR else ""))
    OUT["V"] = V; OUT["speed"] = {(k, t): grow[k] * SPEED[t][2] for k in POS for t in SPEED}
    body = {k: V[k, "body", "own"] for k in POS}
    ok = all(V[k, t, "ours"][0] == "no" for k in POS for t in ("body", "water", "grain"))
    ok &= {k for k in POS if body[k][0] == "open"} == {"3.1", "3.2", "4.1", "4.2", "6.1", "6.2"}
    ok &= all(V[k, "body", "heavy"][0] == "no" for k in POS) and {k for k in POS if V[k, "water", "heavy"][0] == "open"} == {"3.2", "4.2", "6.2"}
    return ok, "own kinds, a body: %s" % body


def b16():
    """what a full sky at the place weighs on ours, one alone and all alike beside it, in our atoms; the warmth it may have"""
    res = {}
    for key, (k, e) in POS.items():
        R = math.exp(-2 * e); alike = math.comb(3, k) * 2 ** k
        res[key] = (R * R * .5, R * R * .5 * (3 if k == 1 else 12 if k == 2 else 8), alike)
    top = (.107 / 7.45) ** .25; OUT["weighs"] = res; OUT["warm"] = top
    if m("b16"): top = 1
    five = .05 * 5.4                                                     # of all unseen matter at most some 5 in 100 (READ 1310.3278), in our atoms
    OUT["five"] = five
    ok = abs(res["3.2"][0] - 1 / 32) < 1e-12 and [res[k][2] for k in ("3.2", "4.2", "6.2")] == [6, 12, 8] and abs(top - .346) < 2e-3
    ok &= all(v[1] < five for v in res.values())
    return ok, "half full: 3.2 %.3f, three of them %.3f; 4.2 %.4f, twelve %.3f; 6.2 %.4f, eight %.3f; of %.2f; begun at most %.2f as warm, read here" % (
        *res["3.2"][:2], *res["4.2"][:2], *res["6.2"][:2], five, top)


def b17():
    """the other two forces shared as light is: kinds of neutrino 6 against 2.984 (READ), and our strong pull undone"""
    holds = lambda places: 33 - 2 * (6 + 6 * places) > 0                  # more than 16 kinds of quarks and it no longer holds
    nnu = 3 + 3
    if m("b17"): nnu = 3
    return (nnu - 2.9840) / .0082 > 300 and holds(1) and not holds(2) and not holds(3), \
        "%.0f times the error off; one place beside us leaves the strong pull standing, two don't" % ((nnu - 2.984) / .0082)


def b18():
    """the largest firm thing by n's own rulers, and what it would be here"""
    Y, rho = 1e8, 2650.
    w = {}
    for key, (k, e) in POS.items():
        g = math.exp(-2 * e)
        byown = 2 * math.sqrt(3 * Y / (2 * math.pi * G * g * rho ** 2))     # own pull in the middle = firmness: width
        bysky = math.sqrt(8 * Y / rho) / (H0 * math.exp(e))
        w[key] = (min(byown, bysky), "its own pull" if byown < bysky else "its sky's growth")
    here = 2 * math.sqrt(3 * Y / (2 * math.pi * G * rho ** 2)); hole = 2 * math.sqrt(3 * C ** 2 / (8 * math.pi * G * rho))
    if m("b18"): w["4.1"] = (1e9, "")
    OUT["rock"] = w; OUT["rock here"] = here; OUT["rock hole"] = hole
    ok = w["4.1"][0] > hole > w["3.1"][0] and w["4.1"][1] == "its sky's growth" and w["3.1"][1] == "its own pull" and abs(w["3.2"][0] / here - 2) < 1e-9
    return ok, "; ".join("%s %.0e m (%s)" % (k, *v) for k, v in w.items()) + "; here %.0e; here a hole from %.1e" % (here, hole)


def b19():
    """joined rings and skins: in which places a list can be carried by what is linked with what (dimension count)"""
    res = {}
    for k in (1, 2, 3):
        d = 3 + k                                                         # ways to go on our plane past k walls
        pairs = [(p, d - 1 - p) for p in range(1, d - 1) if p <= d - 1 - p]
        res[k] = (d, pairs, (k, k) in pairs)                               # a magnetic pole there is a closed sheet of k ways
    if m("b19"): res[2] = (5, [], False)
    OUT["links"] = res
    lists = lambda s: s * (s - 1) // 2
    return res[1][2] is False and res[2][2] is True and res[3][2] is False and lists(160) > 12700, \
        "past two walls skins link with skins, one whole number a pair; past one rings link with skins only; %s" % {k: v[1] for k, v in res.items()}


def b20():
    """a clump or a path: kinetic price falls as 1/s^2, a light's gain as 1/s^(D-3): a least size only for D = 4"""
    s = np.geomspace(1e-4, 1e4, 20001); res = {}
    for D in range(4, 9):
        g = 1.0 if D != 5 else .6
        E = .5 / s ** 2 - g / s ** (D - 3.)
        i = int(np.argmin(E)); res[D] = 0 < i < len(s) - 1 and E[i] < 0
    if m("b20"): res[5] = True
    return res == {4: True, 5: False, 6: False, 7: False, 8: False}, str(res)


def b21():
    """the nine aren't one test: which conditions fail at each, whatever its light"""
    fails = {}
    for key, (k, e) in POS.items():
        f = ["HOLD"]
        if OUT["F3"][key] > 310: f.append("COLD by our oldest light")
        if OUT["speed"][key, "body"] > SPEED["body"][1]: f.append("SKY")
        if OUT["grow"][key] > 310: f.append("COLD by growth")
        if e > OUT["wave"][0]: f.append("SHAPE: no electron is a grain there")
        fails[key] = f
    if m("b21"): fails["3.1"] = ["HOLD"]
    OUT["fails"] = fails
    kinds = {tuple(v) for v in fails.values()}
    return len(kinds) == 3 and all(len(fails[k]) == 1 for k in ("3.2", "4.2", "6.2")) and all(len(fails[k]) == 2 for k in ("3.1", "4.1", "6.1")), str(fails)


def b22():
    """the table on disk is this program's"""
    try:
        a = open(os.path.join(HERE, "BUILDB-1031.tsv"), encoding="utf-8").read()
    except OSError as x:
        return False, str(x)
    t = table()
    if m("b22"): t += "x"
    return a == t and a.count("\n") == 1 + 9 * 12 + 21, "%d rows" % (a.count("\n") - 1)


def b23():
    """the tally of all 24 if kinds of their own are allowed on our plane as KIND is off it: the frame's table, my nine"""
    L = [x.rstrip("\n").split("\t") for x in open(os.path.join(FRAME, "POSITIONS-1031.tsv"), encoding="utf-8")]
    col = {"body": "expected, laid (b): a 70 kg body", "water": "expected: one molecule (water, or one hand of an amino acid)", "grain": "expected: a grain of 1 mm"}
    res = {}
    for t, c in col.items():
        i = L[0].index(c); old = {x[0]: x[i].split(":")[0] for x in L[1:]}
        new = {k: (OUT["V"][k, t, "own" if not m("b23") else "ours"][0] if k in POS else v) for k, v in old.items()}
        n = lambda q: tuple(sum(v == w for v in q.values()) for w in ("yes", "open", "no"))
        res[t] = (n(old), n(new))
    OUT["tally"] = res
    return res == {"body": ((2, 8, 14), (2, 14, 8)), "water": ((4, 9, 11), (4, 15, 5)), "grain": ((4, 9, 11), (4, 15, 5))}, str(res)


def b24():
    """X2, by 1034: a mark that needs no looking: the Z's whole width, and how heavy a charged kind has to be by it"""
    mz = 91.1876; w = 1.1663787e-5 * mz ** 3 / (6 * math.sqrt(2) * math.pi) * 1e3 * (2 * .23122) ** 2
    if m("b24"): w = 5.
    least = {k: mz / 2 * 1e3 / (ME * math.exp(-e)) for k, (_, e) in POS.items()}
    OUT["Z"] = (w, least); own = {k: 13.8e9 * math.exp(-e) for k, (_, e) in POS.items()}; OUT["own time"] = own
    return 70 < w < 72 and w > 5 * 11.4 and min(least.values()) > 1e5, "a charge with no weak share adds %.0f MeV, room 11.4 (READ hep-ex/0509008, pdf p. 264); n's electron %.0e times and more under 45.6 GeV" % (w, min(least.values()))


CHECKS = [b01, b02, b03, b04, b05, b06, b07, b08, b09, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23, b24]


# ---- the table --------------------------------------------------------------------------------------------------------
def num(x, d=1):
    return "%.*e" % (d, x) if x and (abs(x) >= 1e4 or abs(x) < 1e-2) else "%.3g" % x


def span(v, d=1):
    """small l; large l, each over the wall's two reaches"""
    f = []
    for i in (0, 2):
        a, b = sorted(v[i:i + 2]); f.append(num(a, d) if abs(a / b - 1) < 1e-6 else "%s to %s" % (num(a, d), num(b, d)))
    return "; ".join(f)


def long_time(s):
    return "%.3g billion years" % (s / YEAR / 1e9) if s > 1e15 else "%.1e years" % (s / YEAR) if s > YEAR else "%.1e s" % s


Q = ["1 amounts, and the law that lets them be", "2 open directions, their length, what holds", "3 gravity by distance, own metres", "4 light: which form, made by what", "5 which grains last",
     "6 atoms and elements", "7 the largest thing, and what ends it", "8 the sky", "9 stock", "10 the hole for a body's README, own rulers", "11 the CAN", "12 premises"]


def rows(key):
    k, e = POS[key]; x = math.exp(e); R = math.exp(-2 * e); reg = {1: 3, 2: 4, 3: 6}[k]; B = OUT["bare"][reg]
    b = [q[0] for q in B]; t = [q[1] for q in B]; V = OUT["V"]; far = key[2] == "3"; near = key[2] == "2"
    w, why = OUT["rock"][key]; r, E, broad, hol, cover = OUT["hole"]; f, go, go2, d1, d2 = OUT["heavy"]; g1 = R < STAR
    dist = [math.log(x) * a / math.sqrt(k) for l in ELLS for a in wall(l)]; grains = [y / l8(l, a) for y, (l, a) in zip(dist, [(l, a) for l in ELLS for a in wall(l)])]
    v = lambda t, o: "%s%s" % (V[key, t, o][0], ": " + V[key, t, o][1] if V[key, t, o][1] else "")
    four = OUT["four"][key]; sky = OUT["sky"][key]; grow = long_time(1 / (H0 * x)); ws = OUT["weighs"][key]
    g5, g4 = own_gravity(k, e); room5 = all(y > 3 * z for y, z in zip(g4, g5))
    ownh = OUT["own hole"][k]; gh = OUT["own hole grains"][k]
    hole = "%.1e; %.1e m; %.1e; %.1e J; room N" % (*hol[key][0], *hol[key][1])
    hole = {"yes": hole + "; one hole, it reaches the place from ours", "no": "none that fits: one of the place's own holds too little, one of ours doesn't reach it", "at its edge": hole + ", if it reaches: the place lies %.1f to %.1f of the hole's radius out" % ((x - 1) / math.sqrt(k) / broad[-1], (x - 1) / math.sqrt(k) / broad[0])}[cover[key]]
    a = [None] * 12
    a[0] = ("%.3g folds down, an equal part along each way let go; own distance past the walls %s m, %.1f to %.1f grains; gravity %s of ours; the shape allows every such place (638), nothing asks for one (961)" % (e, span(dist), min(grains), max(grains), num(R)),
            "the same, with %d wall%s that lean%s, an eighth of our walls' push, each of a further sort of charge (961); light, electron, cores as ours" % (k, "" if k == 1 else "s", "s" if k == 1 else ""),
            "the same; its own light and own kinds, with our numbers or any inside 1001's walls; neutral to our light to 1 in 1e15 (READ hep-ph/0001179)", "exact; premise")
    a[1] = ("%d: our four and %d past the wall%s; a place is %s m wide (its own bend). Our plane holds it from in and out, nothing along the rest" % (4 + k, k, "" if k == 1 else "s", span(b)),
            "4: the walls laid hold the rest; the ways along them are %.0e times and more shorter than an atom" % (A0 / max(a_ for l in ELLS for a_ in wall(l))), "the same", "exact on 638")
    a[2] = ("1/r^6 under about half a reach, %s1/r^2 from %s m on, %s of ours" % ("1/r^3 from %s m, " % span(g5) if room5 else "", span(g4), num(R)), "the same", "the same", "computed")
    a[3] = ("F1, ours, is there: one wave, even along the walls, held by their bend and by 675's field in and out. Made by our charges. It holds no charge there, for none stays. F3 (made by the hot start) reads %s K there" % num(OUT["F3"][key]),
            "the joins would be B1, the electric pull, made by its charges, as strong as ours from %.0e; %.0e m on. Our tries make F1 quanta that fall into charged pairs, its own too: its electron reads %s MeV here, and under 45,600 none could hide from the Z's whole width, looked for or not, under 102,600 none from a search" % (*four, num(ME / x)),
            "a further light (no code yet: K7), made by its own charges only, weightless or at least reaching 0.84 atom lengths (under 4.4 keV of weight). F1 passes it by. F3 warms it not", "exact; READ; computed")
    a[4] = ("none of its own is there", "by law all of ours, as here. Seen: none" , "as here, if its numbers are ours", "deduced")
    a[5] = ("none" , "none" , "none: its sky is %s m wide, %.1g of an electron's own wave" % (num(sky), sky / 3.8616e-13) if far else "as here, 82 of the first 90", "computed")
    a[6] = ("no grain that weighs under %s GeV: its own wave is wider than the place, an electron's %.0e to %.0e times. What is there is off in %s s, 1.6 times a ray's way across" % (span([HB * C / y / QE / 1e9 for y in b]), *OUT["wave/place"][reg], span(t)),
            "-", "nothing that is made of atoms%s" % ("; cores stand" if key == "4.3" else "; no core either") if far else "a firm rock %s m wide, ended by %s%s" % (num(w), why, "; stars, from stuff enough" if near else "; no star can burn" if R < STAR else ""), "estimate")
    a[7] = ("our own sky's: one light, so one heat", "our own heat: %s K by its thermometer%s" % (num(OUT["F3"][key]), ", no atom keeps whole" if OUT["F3"][key] > 2e5 else ""),
            "e-folds in %s, radius %s m, never colder than %s K by its growth; begun at most %.2f as warm as ours as read here%s" % (grow, num(sky), num(OUT["grow"][key]), OUT["warm"], "" if near else "; for a body under %s K as read here" % num(310 / x)), "exact; recalled; computed")
    a[8] = ("nothing stays, so nothing", "nothing", ("as much as its sky was born with (premise). Half full it weighs %s of our atoms on us, all its likes %s" % (num(ws[0]), num(ws[1]))) + ("" if near else "; but no star there makes the heavier elements; own time since our sky began, if kept, %.1e years" % (13.8e9 / x) if not far else ""), "exact; premise")
    a[9] = ("the same hole as for the sheet laid, if it reaches", hole, hole, "exact on 1001")
    a[10] = ("body no, water no, a hand no, grain no: HOLD, nothing keeps an electron at the place. Hole: one of %.0f to %.0f bits, %.1f to %.1f grains in radius, on its way out" % (*ownh, *gh),
             "body no, water and a hand no, grain no: HOLD%s. If its charged grains were %.0e times as heavy as ours, read here (HEAVY): body %s, molecule %s, grain %s. Hole: %.0f to %.0f bits of its own, unsure" % (
                 ", and COLD by our oldest light" if OUT["F3"][key] > 310 else "", f, v("body", "heavy"), v("water", "heavy"), v("grain", "heavy"), *ownh),
             "body %s; water %s; one hand %s; grain %s; hole as left" % (v("body", "own"), v("water", "own"), v("water", "own"), v("grain", "own")), "measured; estimate")
    a[11] = ("WORLD, WALLS, ALIKE; ROOM for the bits", "WORLD, WALLS, ALIKE, KIND's wall half (%d further sort%s), NMATTER; or HEAVY in its place" % (k, "" if k == 1 else "s"), "WORLD, WALLS, ALIKE, KIND's wall half (%d), TWIN%s" % (k, ", STOCK" if g1 else ""), "-")
    return a


OTHER = {2: ("2.1", "2.2", "2.3"), 3: ("3.1", "3.2", "3.3"), 4: ("4.1", "4.2", "4.3"), 5: ("5.1", "5.2", "5.3"), 6: ("6.1", "6.2", "6.3"), 7: ("7.1", "7.2", "7.3"), 8: ("8.1", "8.2", "8.3")}


def barerow(r):
    B = OUT["bare"][r]; dep, k = REG[r]; b = [q[0] for q in B]; t = [q[1] for q in B]; n = [q[2] for q in B]
    d = 4 + dep + k
    s = "%d open directions; %s m wide; a thing let go is off in %s s (own watch); light: %s" % (
        d, span(b), span(t), "F1, ours, but no charge stays" if not dep else "none (675 shuts F1 out); only gravity's waves (G2) and the unrest (U2)")
    why = "no light there, and no atom in five directions" if r == 2 else "an electron's own wave is %.0e to %.0e times as wide as the place%s" % (*OUT["wave/place"][r], "" if not dep else ", and no light is there")
    can = "70 kg body no: %s; water no: the same; one hand no: the same%s; 1 mm grain no: the same; hole: %s" % (
        why, ", and the fourth way turns left into right" if dep else "",
        "yes, falling: room for %s bits, a body's README fits in 8.5e-18; 2.1e-16 m" % span(n) if r == 2 else "%.0f to %.0f bits at most, falling, unsure" % (min(n), max(n)))
    return s, can


def table():
    h = ["position", "question", "bare", "laid, our kinds, our light (F1)", "laid, kinds and a light of its own (TWIN)", "how sure"]
    L = [h]
    for key in POS:
        for q, a in zip(Q, rows(key)): L.append([key, q] + list(a))
    for r, ks in OTHER.items():
        s, can = barerow(r)
        for key in ks: L.append([key, "bare place (all 21)", s + ". " + can, "-", "-", "exact on 638; ROOM"])
    return "\n".join("\t".join(map(str, x)) for x in L) + "\n"


WORDS = [
    ("FRAME-1031.md", "3. **The nine on our plane (3, 4, 6) give one no nine times,** for one reason: our light. They count as one test.",
     "3. **The nine on our plane (3, 4, 6) give no for our kinds,** by our light; they are three tests and not one, and for kinds of their own six of them are open (BUILDB-1031.md)."),
    ("FRAME-1031.md", "Past a wall **open:** a hole of that place's own holds at the most 300 to 19,000 bits (f06), and is",
     "Past one wall **open:** a hole of that place's own holds at the most 300 to 19,000 bits (f06), past two 38 to 2,400, past three 11 to 720 (b13), and is"),
    ("FRAME-1031.md", "atoms but our own (measured). On our plane's opposite, a hair away, the light isn't ours. *So 5.2, 7.2, 8.2 get what",
     "atoms that carry our charge (measured), and not those of kinds with a light of their own (TWIN, BUILDB-1031.md). On our plane's opposite, a hair away, the light isn't ours. *So 5.2, 7.2, 8.2 get what"),
    ("FRAME-1031.md", "*Gravity, alike in all eight by light's count (815, f07):* by eight directions under 0.46 a, five up to 0.85 \u2113, four",
     "*Gravity, alike in all eight by light's count (815, f07; by its own metre a place on our plane has five only up to 0.85 \u2113 \u00d7 e^(\u2212e), 1031 B):* by eight directions under 0.46 a, five up to 0.85 \u2113, four"),
]


def words():
    print("the changes of words have been carried or wait (CHECK-POSITIONS-X1.tsv, -X2.tsv); --words belongs to the page as first written")
    return True


def words_first():
    ok = True
    for f, old, _ in WORDS:
        t = open(os.path.join(FRAME, f), encoding="utf-8").read(); n = t.count(old)
        print(n, f, old[:60]); ok &= n == 1
    return ok


def run(only=None):
    OUT.clear(); res = {}
    for f in CHECKS:
        try: res[f.__name__] = f()
        except Exception as x: res[f.__name__] = (False, "%s: %s" % (type(x).__name__, x))
    return res


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--selftest":
        res = run()
        for f in CHECKS: print("%s %s %s: %s" % ("ok  " if res[f.__name__][0] else "FAIL", f.__name__, f.__doc__.split("\n")[0], res[f.__name__][1]))
        bad = [k for k, v in res.items() if not v[0]]
        print("%d of %d pass" % (len(res) - len(bad), len(res))); sys.exit(bool(bad))
    if arg == "--mutants":
        run(); keep = dict(OUT); caught = 0
        for f in CHECKS:
            OUT.clear(); OUT.update(keep); MUT = f.__name__
            try: ok = bool(f()[0])
            except Exception: ok = False
            caught += not ok
            if ok: print("NOT CAUGHT", f.__name__)
        print("%d of %d broken copies caught" % (caught, len(CHECKS))); sys.exit(caught != len(CHECKS))
    if arg == "--write":
        run(); open(os.path.join(HERE, "BUILDB-1031.tsv"), "w", encoding="utf-8").write(table()); print("written")
    if arg == "--table":
        run(); print(table())
    if arg == "--words": sys.exit(not words())
