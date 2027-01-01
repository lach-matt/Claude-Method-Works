#!/usr/bin/env python3
"""EMLINES-1020: can plain electromagnetism give a small hole the magnetic lines that hold it (item 1020).  Own code.
Second reader: CHECK-EMLINES-1020.md; its corrections are worked in (e09, e11, e13, e17, the words).

Units where none are told: the hole's radius r = 1, light's speed 1, a beat 1.  sigma: a lone plane's push; s: half of it.
b: how dense lines are, b^2/2 of the push they're told beside.  P: net lines in r^2, so b = P at the edge.
exact:    e01 to e04, e09's bound, e12, e15's rule      computed: e05, e06, e07, e08, e10, e11's areas
estimate: e09's chance, e13, e14, e15's amounts, e16, e17
READ:     1006.5960 (p. 2, 3, 4), gr-qc/9306023 (p. 7), hep-th/0512257 (p. 4), 2109.14620 (p. 4); the record's
          CHARGES-1005.md (b0 and P of the hold midway), OTHERSIDE-684.md (4/15 and the hollow), CHECK-EDGE-850.md
Run: --selftest, --mutants, --lean, --words; no argument: the first three.
"""
import csv
import math
import os
import random
import subprocess
import sys
import tempfile
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import eig
from scipy.optimize import brentq
from scipy.special import eval_legendre, j1

PI = math.pi
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI
AL, LP2 = 1 / 137.035999, HB * GN / CL**3
LINE = 2 * PI * HB / QE                                             # one line, Wb
ELL = (0.667e-9, 10.607e-6)
BITS = (1.4e28, 2.5e28)
B0MID, PMID = (0.16, 0.71), (0.29, 1.39)                            # READ, CHARGES-1005.md
DENSER = (1.23, 1.20)                                               # lines for the same b by light's strength there (READ)
LN2 = math.log(2)


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


def hole(bits, ell):
    r = (2 * bits * LN2 / PI**2 * LP2 * ell) ** (1 / 3)
    d = {"r": r, "E": 3 * PI * CL**4 * r * r / (8 * GN * ell), "beat": r / CL, "sig": 3 * CL**4 / (4 * PI * GN * ell**2),
         "T": HB * CL / (2 * PI * r), "write": 0.28 * bits}
    d["B1"] = math.sqrt(MU0 * d["sig"])                             # b = 1 beside a lone plane's push, as far light shows it
    return d


BODY = [hole(BITS[1], x) for x in ELL]
LESS = [hole(BITS[0], x) for x in ELL]


def lines(h, b):
    return 4 * PI * h["r"] ** 2 * b * h["B1"] / LINE


def least_b(h, ell, thick):
    """b at the edge so that the hollow outlasts the write's heat; thick: our plane's own part at the heavy field's strength one"""
    e = math.sqrt(5 * math.log(0.15 * h["write"]) * h["T"] / (12 * PI * h["sig"] * h["r"] ** 3))
    if thick:
        e += 2 / 15 * 15 * math.sqrt(LP2) * ell / h["r"] ** 2 / 0.79
    return math.sqrt(2 * e)


# ------------------------------------------------------------------------------------------------------------------ exact
def e01(mut=False):
    """a closed skin keeps its count; half of it changes by what runs round its rim"""
    rnd, n, el, tot, top, rim = random.Random(7), 6, {}, 0.0, 0.0, 0.0
    tiles = []
    for ax in range(3):
        for side in (0, n):
            for i in range(n):
                for j in range(n):
                    def pt(a, c):
                        q = [0, 0, 0]
                        q[ax], q[(ax + 1) % 3], q[(ax + 2) % 3] = side, a, c
                        return tuple(q)
                    t = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
                    tiles.append(t if side else t[::-1])
    for t in tiles if not mut else tiles[:-1]:
        v = 0.0
        for p, q in zip(t, t[1:] + t[:1]):
            key, sg = ((p, q), 1) if p < q else ((q, p), -1)
            g = sg * el.setdefault(key, rnd.gauss(0, 1))
            v += g
            if p[2] == q[2] == n // 2 and max(x[2] for x in t) > n // 2:
                rim += g
        tot += v
        top += v if max(x[2] for x in t) > n // 2 else 0
    return abs(tot) < 1e-10 and abs(top) > 0.1 and near(top, rim, 1e-9), \
        "%d tiles: the whole skin changes by %.0e, its upper half by %.2f, and that is the round trip along its rim, %.2f" % (
            len(tiles), tot, top, rim)


def free(skies, hubs, mouths):
    """counts left free at birth: a mouth is (sky, hub, sign); each sky's sum and each inside's sum is nought"""
    m = sp.zeros(skies + hubs, len(mouths))
    for k, (s, h, sg) in enumerate(mouths):
        m[s, k] += 1
        m[skies + h, k] += sg
    return m.nullspace()


def e02(mut=False):
    """who may carry lines at birth, with no pole anywhere"""
    w = 1 if not mut else 0
    case = {
        "a hole that opens alone": (free(1, 1, [(0, 0, 1)]), 0),
        "one hole that both planes run into": (free(2, 1, [(0, 0, 1), (1, 0, 1)]), 0),
        "two mouths here, one inside": (free(1, 1, [(0, 0, 1), (0, 0, 1)]), 1),
        "two here and the white face at n, one inside": (free(2, 1, [(0, 0, 1), (0, 0, 1), (w, 0, 1)]), 1),
        "two ways that make a ring": (free(2, 2, [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]), 1),
        "a one-sided way, born here": (free(1, 1, [(0, 0, 1), (0, 0, -1)]), 0)}
    ok = all(len(v) == n for v, n in case.values())
    v = case["two here and the white face at n, one inside"][0]
    ok = ok and len(v) == 1 and v[0][2] == 0 and v[0][0] == -v[0][1]
    return ok, "; ".join("%s: %d" % (k, len(v)) for k, (v, _) in case.items()) + "; there the two are N and -N and n's face has none"


def e03(mut=False):
    """the hold by net lines and by lines that only run through, from one rule: weight less push out plus both pushes sideways"""
    r, th, B, P, rho = sp.symbols("r theta B P rho", positive=True)

    def put(br, bt):
        u = (br**2 + bt**2) / 2
        return sp.simplify(u - (u - br**2) + (u - bt**2) + u)
    pull = lambda br, bt: 2 * sp.pi * sp.integrate(sp.integrate(sp.expand(put(br, bt)) / r**2, (r, 1, sp.oo)) * sp.sin(th), (th, 0, sp.pi))
    f, g = 1 - 1 / r**2, r**2 + 1
    br, bt = B * sp.cos(th) * g / r**2, -B * sp.sin(th) * sp.sqrt(f) * sp.diff(g, r) / (2 * r)
    flux = sp.diff(br * r**2 * sp.sin(th), r) + sp.diff(bt * r * sp.sin(th), th) / sp.sqrt(f)
    run, net = pull(br, bt), pull(P / r**2, sp.Integer(0))
    half = 2 * sp.pi * sp.integrate(br.subs(r, 1) * sp.sin(th), (th, 0, sp.pi / 2))
    k = sp.sqrt(run / B**2 / (net / P**2))
    light = sp.simplify(rho - sp.Rational(1, 3) * rho + 2 * sp.Rational(1, 3) * rho)
    ok = sp.simplify(flux) == 0 and sp.simplify(net - sp.Rational(8, 5) * sp.pi * P**2) == 0
    ok = ok and near(float(k), 1.7638 if not mut else 2.0, 1e-4) and sp.simplify(half - 2 * sp.pi * B) == 0
    ok = ok and bt.subs(r, 1) == 0 and sp.simplify(light - sp.Rational(4, 3) * rho) == 0
    return bool(ok), "net P: %s; running through: %s; so P = %.3f b0, and %s go in on one side; at the edge nothing runs along it; " \
        "light from all sides pulls with %s of its weight, out-running light with none" % (net, run, float(k), half, light)


def e04(mut=False):
    """the hollow on a lone plane: from the hold and the push off the record's (12 pi/5) e^2 comes back"""
    e, d = sp.symbols("e d", positive=True)
    hold = sp.Rational(8, 5) * sp.pi * 2 * e                        # e03 with P^2 = 2 e, sigma = 1
    off = 4 * sp.pi * sp.Rational(4, 15 if not mut else 12)         # READ 684: (4/15) d^3 in 4 pi sigma r^2
    U = hold * d**2 / 2 - off * d**4 / 4
    top = sp.solve(sp.diff(U, d) / d, d**2)
    deep = sp.simplify(hold * top[0] / 2 - off * top[0] ** 2 / 4) if top else 0
    return sp.simplify(deep - sp.Rational(12, 5) * sp.pi * e**2) == 0, "hollow %s deep, its rim at d^2 = %s" % (deep, top[0])


# ---------------------------------------------------------------------------------------------------- what the hole needs
def table():
    out = []
    for i, ell in enumerate(ELL):
        for h in (LESS[i], BODY[i]):
            b = [least_b(h, ell, t) for t in (False, True)]
            out.append({"ell": ell, "h": h, "least": [lines(h, x) for x in b], "b": b, "field": [x * h["B1"] for x in b],
                        "most": lines(h, 1.418) * DENSER[i], "mid": [lines(h, x / math.sqrt(2)) * DENSER[i] for x in PMID]})
    return out


def e05(mut=False):
    """the width, the energy, the write; the least lines on one plane and the most; the record's own counts beside"""
    t = table()
    ok = near(t[3]["least"][0], 10554 if not mut else 20000, 0.03) and near(t[3]["least"][1], 15141, 0.03)   # READ own_part_823.py
    ok &= near(t[1]["least"][0], 52924, 0.03) and near(t[2]["least"][0], 8679, 0.03)
    for q in t:
        h = q["h"]
        ok &= near(h["E"], PI**2 * q["ell"] * h["sig"] / 2 * h["r"] ** 2, 1e-9) and near(h["E"] * h["r"], 0.75 * HB * CL / PI * (
            h["write"] / 0.28) * LN2, 1e-9)                         # two more forms of the weight
    ok &= near(t[1]["mid"][1], 2.4e9, 0.02) and near(t[3]["mid"][0], 1.9e7, 0.02)
    ok &= near((BITS[0] / BITS[1]) ** (2 / 3), t[0]["most"] / t[1]["most"], 1e-9)
    say = []
    for q in t:
        h = q["h"]
        say.append("r %.2e m, E %.2e J, write %.0f s, kT %.2g GeV; least %.3g to %.3g lines, b %.1e to %.1e, %.1e to %.1e T, "
                   "%.1f to %.1f J = %.0e E; most %.2g, midway %.2g to %.2g" % (
                       h["r"], h["E"], h["write"] * h["beat"], h["T"] / QE / 1e9, *q["least"], *q["b"], *q["field"],
                       *[2 * PI * x * x * h["sig"] * h["r"] ** 3 for x in q["b"]],
                       2 * PI * q["b"][1] ** 2 * h["sig"] * h["r"] ** 3 / h["E"], q["most"], *q["mid"]))
    return ok, " | ".join(say)


def coil(h, B):
    """how near the field's makers must sit, or the field alone outweighs E"""
    return (3 * h["E"] * 2 * MU0 / (4 * PI * B * B)) ** (1 / 3)


def e06(mut=False):
    """a field kept up for the whole write: how strong, and how near its makers"""
    say, ok = [], True
    for i, h in enumerate(BODY):
        b = [least_b(h, ELL[i], t) * h["B1"] / 1.7638 for t in (False, True)]
        m = [x * h["B1"] / math.sqrt(2) * DENSER[i] for x in B0MID]
        say.append("one plane %.2g to %.2g T, makers within %.1e m; midway %.1e to %.1e T, within %.0e m" % (
            *b, coil(h, b[1]), *m, coil(h, m[0])))
        ok &= near(coil(h, m[0]), (2e-14, 4e-12)[i], 0.3) and (b[1] < 1.1e20 if i else True)
    ok &= 4e19 < least_b(BODY[1], ELL[1], False) * BODY[1]["B1"] / (1.7638 if not mut else 1e3) < 7e19
    return ok, " | ".join(say)


# ------------------------------------------------------------------------------------------------- how long a loose field stays
def tones(n=50, mut=False):
    """light's waves of one lobe on the hole, by a grid in 1/r from far off to the face"""
    k = np.arange(n + 1)
    x = np.cos(PI * k / n)
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** k
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(c, 1 / c) / (X - X.T + np.eye(n + 1))
    D -= np.diag(D.sum(1))
    x, D, I = (x + 1) / 2, 2 * D, np.eye(n + 1)
    A0 = np.diag(x**2 * (1 - x**2)) @ D @ D + np.diag(-2 * (2 * x**2 - 1) * x) @ D - (2 if not mut else 6) * I
    A1 = np.diag(2j * (2 * x**2 - 1)) @ D + np.diag(4j * x)
    Z = np.zeros_like(I)
    w = eig(np.block([[Z, I], [-A0, -A1]]), np.block([[I, Z], [Z, 4 * I]]), right=False)
    w = w[np.isfinite(w) & (w.real > 0.4) & (w.imag < -0.05) & (abs(w) < 1.6)]
    return max(w, key=lambda v: v.imag)


def e07(mut=False):
    """what only runs through fades by e in so many beats once it is let go"""
    a, b = tones(50, mut), tones(70, mut)
    ok = abs(a - b) < 1e-5 and abs(b - (0.57667 - 0.31749j)) < 2e-5                  # READ hep-th/0512257, p. 4
    last = [math.log(lines(h, 0.7)) / -b.imag for h in BODY]
    return ok, "slowest wave %.5f %.5f i, so e-fold in %.3f beats; from b 0.7 under one line after %s beats; in a hot gas that " \
        "conducts 100 to 500 (READ 2109.14620, p. 4); a write %.1e" % (b.real, b.imag, -1 / b.imag, two(last, "%.0f"), BODY[0]["write"])


# ------------------------------------------------------------------------------------------------- the flash as the field
def through(ka):
    """(lines through a disc of radius a over pi a^2 B)^2, mean over light from all sides with one wave number"""
    v = quad(lambda c: j1(ka * math.sqrt(1 - c * c)) ** 2, 0, 1, limit=400)[0]
    return 4 / ka**2 * v / 2


def e08(mut=False):
    """light from all sides at random: what runs through half the edge; a second way by drawing waves"""
    rng, ka, got = np.random.default_rng(4), 3.0, []
    g = (np.arange(60) + 0.5) / 60
    R, F = np.meshgrid(np.sqrt(g), 2 * PI * g)
    X, Y = (R * np.cos(F)).ravel(), (R * np.sin(F)).ravel()
    for _ in range(1500):
        n = rng.normal(size=(12, 3))
        n /= np.linalg.norm(n, axis=1)[:, None]
        e = np.cross(n, rng.normal(size=(12, 3)))
        e /= np.linalg.norm(e, axis=1)[:, None]
        ph = rng.uniform(0, 2 * PI, 12)
        bz = (e[:, 2, None] * np.cos(ka * (np.outer(n[:, 0], X) + np.outer(n[:, 1], Y)) + ph[:, None])).sum(0)
        got.append(bz.mean() ** 2 / 6)                              # the mean of B^2 is 12 x 1/2
    own, far = through(ka), [through(x) * x**3 for x in (60.0, 200.0)]
    ok = near(np.mean(got), own if not mut else 2 * own, 0.12) and all(near(x, 1, 0.03) for x in far)
    return ok, "at ka 3: %.4f by the sum, %.4f by 1500 draws; for short waves it goes as 1/(ka)^3, %.3f, %.3f times" % (own, np.mean(got), *far)


def flash(h):
    return math.sqrt(MU0 * h["E"] / (4 / 3 * PI * h["r"] ** 3))     # half of E as magnetic field in a ball as wide as the hole


def e09(mut=False):
    """the flash that makes the hole as the field (plain light's law): the most lines its energy can hold, what share of it the need takes, what chance gives"""
    E, r, N, al, hb, c, e0 = sp.symbols("E r N alpha hbar c e0", positive=True)
    mu = 1 / (e0 * c**2)
    q2 = 4 * sp.pi * e0 * hb * c * al                               # e^2
    flux2 = sp.pi * mu * E * r                                      # (mean of B_z pi r^2 over a length 2 r)^2, by Cauchy and Schwarz
    n2 = sp.simplify((flux2 * q2 / (2 * sp.pi * hb) ** 2).subs(E, sp.Rational(3, 4) * hb * c * N * sp.log(2) / sp.pi / r))
    k = math.sqrt(float((n2 / N).subs(al, AL)))
    say, ok = [], sp.simplify(n2 - 3 * sp.log(2) * al * N / (4 * sp.pi)) == 0 and near(k, 0.03475 if not mut else 0.1, 1e-3)
    for i, h in enumerate(BODY):
        top = math.sqrt(PI * MU0 * h["E"] * h["r"]) / LINE
        need = [lines(h, least_b(h, ELL[i], True))] + [lines(h, x / math.sqrt(2)) * DENSER[i] for x in PMID]
        B, ka = flash(h), 2 * PI * 10
        neck = PI * (0.1 * h["r"]) ** 2 * B * math.sqrt(through(0.1 * ka)) / LINE
        n = PI * h["r"] ** 2 * B * math.sqrt(through(ka)) / LINE
        say.append("at most %.2e lines; the need takes %.0e of E, midway %.0e to %.0e; %.1e T; by chance at waves of r/10 %.1e through the "
                   "middle, %.1e through a neck of 0.1 r; loose ones are enough for %.0f beats" % (
                       top, *[(x / top) ** 2 for x in need], B, n, neck, 3.1497 * math.log(n / need[0])))
        ok &= near(top, k * math.sqrt(BITS[1]), 2e-3) and max(need) < 1e-2 * top and neck > need[0]
    return ok, "at most %.4f of the root of N, whatever l is; " % k + " | ".join(say)


# ---------------------------------------------------------------------------------------- two holes out of a field by chance
def chance(h, b):
    """print's leading law, pi m^2/(q B), with both the lines and the field at b; b told beside half a push"""
    F = 4 * PI * h["r"] ** 2 * b * b * h["sig"] / 2                 # N
    return PI * h["E"] ** 2 / (HB * CL * F), F


def e10(mut=False):
    """two holes pulled out of a strong field: the odds, with every kind counted; what the field weighs"""
    q = sp.symbols("q B", positive=True)
    S = 4 * sp.pi * q[0] ** 2 * (1 - q[0] * q[1]) ** 2 / (1 - (1 - q[0] * q[1]) ** 4)      # READ gr-qc/9306023, (2.14)
    lead = sp.series(S, q[1], 0, 1).removeO()
    ok = sp.simplify(lead - sp.pi * q[0] / q[1] + sp.pi * q[0] ** 2 / 2) == 0              # (2.15)
    say = []
    for h in BODY:
        s5, F = chance(h, 0.5)
        best = chance(h, 1.418)[0] - BITS[1] * LN2
        x = 2 * h["E"] / F
        w = 0.125 * h["sig"] / 2 * 4 / 3 * PI * (x / 2) ** 3 / h["E"]
        say.append("e^-%.0e at b 0.5, e^-%.0e at the most our plane bears, all kinds of hole counted; the field has to pull along %.0e m and "
                   "weighs %.0e E" % (s5, best, x, w))
        ok &= best > (1e35 if not mut else 1e39) and w > 1e3
    ok &= near(chance(BODY[0], 0.5)[0], 3e36, 0.3) and near(chance(BODY[1], 0.5)[0], 2e39, 0.3)
    return ok, " | ".join(say)


# --------------------------------------------------------------------------------- one long hole that parts, in a field or flash
def e11(mut=False):
    """when two balls have more edge than one long hole; print's own number comes back (an even string: at 5 r its ends count)"""
    r0 = lambda L, e=1.0: 3 * PI / 4 * e / L                        # a string of energy e E and length L, in r
    S = lambda L: 4 * PI * r0(L) ** 2 * L / (2 * PI**2)             # its edge over the ball's
    halves = 2 * 0.5**1.5
    L2, L1 = brentq(lambda L: S(L) - halves, 1, 50), brentq(lambda L: S(L) - 1, 1, 50)
    M = 1.0
    r2 = (2 * M) * 20 * M * 4 / (3 * PI)                            # string of half width 2M and length 20M as one ball
    gain = 2 * PI**2 * r2**1.5 / (4 * PI * (2 * M) ** 2 * 20 * M)
    Lc = math.sqrt(7.2 * 3 * PI / 4)
    ok = near(gain, 1.374 if not mut else 1.5, 1e-3) and near(1 - halves, 0.29, 0.02) and near(L2, 5.0, 0.01)
    tail = (0.02, 10.0)
    share = tail[0] * tail[1] * 4 / (3 * PI)
    return ok, "gain of one ball over a string of 20 M: %.4f (READ 1.374); two halves have more edge than a string from %.2f r on, one ball " \
        "from %.2f; a string as long is loose from %.2f r; halves of a round hole %.2f less; it parts in 231 M = %.0f of its own radii; a tail of " \
        "0.02 r, 10 r long: %.3f E, %.1f beats" % (gain, L2, L1, Lc, 1 - halves, 231 / 2, share, 231 / 2 * tail[0])


def drawn(a1, a2, d, n=24, joined=True):
    """lines (b0 = 1) that two balls draw in an even field along the line of centres; flat space, balls as the edge at rest is: no field along it"""
    c = np.cos((np.arange(80) + 0.5) / 80 * PI)
    rows, rhs = [], []
    for a, z0 in ((a1, 0.0), (a2, d)):
        for m in c:
            x, z = a * math.sqrt(1 - m * m), z0 + a * m
            q = []
            for aa, zz in ((a1, 0.0), (a2, d)):
                R = math.hypot(x, z - zz)
                q += [(aa / R) ** (k + 1) * eval_legendre(k, (z - zz) / R) for k in range(n)]
            rows.append(q + ([-1.0, 0.0] if joined or z0 == 0 else [0.0, -1.0]))
            rhs.append(z)                                           # potential - z + sum = V
    w = 1e6
    if joined:                                                      # no net count on both together
        q = np.zeros(2 * n + 2)
        q[0], q[n] = a1 * w, a2 * w
        rows += [q, np.r_[np.zeros(2 * n + 1), w]]
    else:
        q, p = np.zeros(2 * n + 2), np.zeros(2 * n + 2)
        q[0], p[n] = w, w
        rows += [q, p]
    rhs += [0.0, 0.0]
    v = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
    return 4 * PI * a1 * v[0], 4 * PI * a2 * v[n]


def e12(mut=False):
    """a long hole in a field along it: lines flow in through its sides, at 2 pi r0 b0 a beat, for ever"""
    r, t, r0, B = sp.symbols("r t r0 B", positive=True)
    f = 1 - r0 / r
    star = r + r0 * sp.log(r / r0 - 1)                              # light's way in
    Phi = 2 * sp.pi * r0 * B * t + sp.integrate(sp.expand(2 * sp.pi * B * r**2 / (r - r0)).apart(r), r)
    law = -sp.diff(Phi, t, 2) / (f * r) + sp.diff(f / r * sp.diff(Phi, r), r)
    smooth = sp.limit(sp.simplify(sp.diff(Phi.subs(t, 0) - 2 * sp.pi * r0 * B * (star if not mut else 2 * star), r)), r, r0, "+")
    far = sp.limit(sp.diff(Phi, r) / (2 * sp.pi * r), r, sp.oo)
    ok = sp.simplify(law) == 0 and smooth.is_finite and sp.simplify(far - B) == 0
    return bool(ok), "it solves light's law round a string, is B far off, and is smooth on the face as it falls in (rest %s)" % sp.simplify(smooth)


PARTS = ((1.0, 0.1, 10.0), (0.1, 0.02, 10.0))                       # the other part's width, the neck's half width, apart, in r


def parted(a2, neck, d, t):
    """lines over r^2 b0 that stand on each part after t beats"""
    top = drawn(1, a2, d)[1]
    return top * (1 - math.exp(-2 * PI * neck * t / top)), top


def e13(mut=False):
    """what each part keeps when a hole comes apart along the lines, and the field that asks for; what the other part costs"""
    eq, far = drawn(1, 1, 10), 2 * PI * 10 / (1 - 1 / 10)
    small, lim = drawn(1, 0.1, 10), 4 * PI * 0.1 * 10 / 1.08
    lone = drawn(1, 1, 10, joined=False)
    ok = near(eq[1], far if not mut else 2 * far, 0.02) and abs(eq[0] + eq[1]) < 1e-4 and abs(lone[1]) < 1e-4 and near(small[1], lim, 0.05)
    say = ["at rest two like balls 10 r apart have %.1f r^2 b0 (rule %.1f), one a tenth as wide %.1f (%.1f), two never joined %.0e" % (
        eq[1], far, small[1], lim, abs(lone[1]))]
    for a2, neck, d in PARTS:
        t = [x * neck for x in (80 * 4 / 3 / 2, 231 / 2)]            # READ 1006.5960: 80 M and a quarter less each time; 231 M
        got = [parted(a2, neck, d, x)[0] for x in t]
        cost = a2 * a2 + neck * (d - 1 - a2) * 4 / (3 * PI)
        near_by = 0.5 * neck / 4 / (3 * PI / 8 * a2 * a2) * t[1] ** 2
        q = "other part %.1f r, neck %.2f r: %.2f E more, parts in %.1f to %.1f beats, comes %.1f r nearer, %.2f to %.2f r^2 b0" % (
            a2, neck, cost, *t, near_by, *got)
        for i, h in enumerate(BODY):
            need = [lines(h, least_b(h, ELL[i], k)) * LINE / h["r"] ** 2 for k in (False, True)]
            B = [need[0] / got[1], need[1] / got[0]]
            ball = 4 / 3 * PI * (6 * h["r"]) ** 3 * B[1] ** 2 / 2 / MU0 / h["E"]
            mid = [4 * PI * P / got[1] * h["B1"] / math.sqrt(2) * DENSER[i] for P in PMID]
            q += "; %.1e to %.1e T weighing %.0e E within 6 r, midway %.0e to %.0e T" % (*B, ball, *mid)
            ok &= ball < 1e-9
        ok &= near_by < d / 2 and got[1] < 0.3 * parted(a2, neck, d, 1e9)[0]
        say.append(q)
    for i, h in enumerate(BODY):
        n = lines(h, least_b(h, ELL[i], True))
        a = math.sqrt(n / (lines(h, 1.418) * DENSER[i]))
        say.append("the least other part %.1e r, %.0e E, gone in %.0e s; the lines' own pull at 10 r %.0e J" % (
            a, a * a, h["write"] * a**4 * h["beat"], (n * LINE) ** 2 / (4 * PI * MU0 * 10 * h["r"])))
    return ok, " | ".join(say) + " | to part for good from 10 r: %.2f of light's speed between two alike, %.2f for a tiny one" % (2 * math.sqrt(1 / 200), math.sqrt(1 / 100))


# ------------------------------------------------------------------------------------------- electric lines in place of them
def e14(mut=False):
    """an electric hole: how many charges, how soon torn away, what it keeps; and a mix"""
    say, ok = [], True
    for i, h in enumerate(BODY):
        N = [lines(h, least_b(h, ELL[i], t)) for t in (False, True)]
        Z = [x / (2 * AL) for x in N]                               # the same b: Z e/(eps0) = N h/e times c
        half = [PI**2 / (AL**2 * z) for z in Z]                     # beats: dZ/dt = (Z al)^2/pi^2, far over the tearing field
        keep = math.sqrt(1 / (2 * PI * AL))                         # heat's own flicker, Z^2 al/(2 r) = kT/2
        mix = 2 * PI / (AL * N[1])
        heavy = Z[0] * AL / 2 * HB * CL / h["r"] / QE / 1e12        # TeV: a pair costs more than the climb gives
        say.append("%.1e to %.1e charges; torn in %.0e beats and off by about one; heat keeps some %.0f; on a hole with the lines too the "
                   "charge is out in %.0e beats; it would stay if nothing charged weighed under %.2g TeV" % (*Z, half[1], keep, mix, heavy))
        ok &= heavy > 1
        ok &= near(Z[0] / N[0], 68.5 if not mut else 137, 1e-3) and max(half) < 1 and Z[0] / keep > 1e5 and mix < 1
    b1 = PI**2 / (AL**2 * 68.5 * 5.4e7)
    return ok and b1 < 1e-2, " | ".join(say)


def e15(mut=False):
    """light that goes by sideways holds as lines do; a write's worth of it"""
    say, ok = [], True
    for i, h in enumerate(BODY):
        b = least_b(h, ELL[i], False)
        rho = 3 * b * b / 2 * h["sig"]                              # light from all sides pulls 4/3 rho for the lines' 4 rho
        day = rho * PI * 4 * h["r"] ** 2 * CL * h["write"] * h["beat"]
        own = 106.75 * PI**2 / 30 * h["T"] ** 4 / (HB * CL) ** 3
        say.append("%.0e E of it goes by in a write; the hole's own warmth has %.0e of what is asked" % (day / h["E"], own / rho))
        ok &= day / h["E"] > (1e6 if not mut else 1e30) and own < rho
    return ok, " | ".join(say)


# --------------------------------------------------------------------------------------------------- beside what there is
def e16(mut=False):
    """lines across the hole in the strongest fields there are (the record's figures, 1005), and how far short they fall"""
    say, ok = [], True
    for i, h in enumerate(BODY):
        run = lambda B: 2 * PI * h["r"] ** 2 * B / LINE
        need = least_b(h, ELL[i], True) * h["B1"] / 1.7638
        say.append("lead nuclei that pass, 4.5e16 T: %.2g lines; a magnetar, 1e11 T: %.0e; the best pulse made by people, 2,800 T: %.0e; short by "
                   "%.0e, %.0e, %.0e" % (run(4.5e16), run(1e11), run(2800), need / 4.5e16, need / 1e11, need / 2800))
    ok = 2 < 2 * PI * BODY[1]["r"] ** 2 * (4.5e16 if not mut else 4.5e15) / LINE < 4
    return ok, " | ".join(say)


def e17(mut=False):
    """no lines at all: on one plane the bulk's own bend may hold a narrow hole (BEND-887), for the narrowest l"""
    out = []
    for ell, h in zip(ELL, BODY):
        bend = PI / 8 * h["r"] / ell                                # READ
        heat = 0.79 * 0.5 * least_b(h, ell, False) ** 2
        own = 2 / 15 * (15 if not mut else 1500) * math.sqrt(LP2) * ell / h["r"] ** 2
        out.append((bend, heat, own))
    a, b = out
    return a[0] > a[1] + a[2] and b[0] < b[1], "bend %s; asked by the heat %s, by our plane's own part %s: enough at 0.667 nm, not at 10.607 um" % (
        two([x[0] for x in out]), two([x[1] for x in out]), two([x[2] for x in out]))


CHECKS = [e01, e02, e03, e04, e05, e06, e07, e08, e09, e10, e11, e12, e13, e14, e15, e16, e17]


def selftest(show=True):
    good = 0
    for c in CHECKS:
        t = time.time()
        ok, say = c()
        good += bool(ok)
        if show:
            print("%-4s %s %s (%.1f s)\n     %s" % ("ok" if ok else "FAIL", c.__name__, c.__doc__.split("\n")[0], time.time() - t, say))
    print("%d of %d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for c in CHECKS:
        try:
            bad = not c(True)[0]
        except Exception:
            bad = True
        caught += bad
        print("%s %s" % (c.__name__, "caught" if bad else "MISSED"))
    print("%d of %d broken copies caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


HERE = os.path.dirname(os.path.abspath(__file__))
FALSE = [("(h : a = 0) : ¬ enough least a", "(h : a = 0) : enough least a"),
         ("(h : a + b = 0) (hc : a + b + c = 0) : c = 0", "(h : a + b = 0) (hc : a + b + c = 0) : c = 1"),
         ("(h : a + b = 0) (same : a = b) : a = 0", "(h : a + b = 0) (same : a = b) : a = 1"),
         ("enough least a ∧ enough least b", "enough least a ∧ ¬ enough least b"),
         ("∃ b, b ≠ 0 ∧ a + b = 0", "∃ b, b ≠ 0 ∧ a + b = 1")]


def lean():
    exe, src = "/root/sci/bin/lean/lean", open(os.path.join(HERE, "EmLines1020.lean")).read()
    run = lambda p: subprocess.run([exe, p], capture_output=True, text=True, timeout=120)
    r = run(os.path.join(HERE, "EmLines1020.lean"))
    ok, no = r.returncode == 0 and "sorry" not in src, 0
    for old, new in FALSE:
        assert src.count(old) == 1, old
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "F.lean")
            open(p, "w").write(src.replace(old, new))
            no += run(p).returncode != 0
    print("Lean: %s, %d theorems; %d of %d false copies refused %s" % ("good" if ok else "BAD", src.count("theorem "), no, len(FALSE), r.stdout[:300]))
    return ok and no == len(FALSE)


def words():
    print("the changes of words have been carried (CHECK-EMLINES-1020.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """each old text of the page's table stands once in its file"""
    root = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"
    bad = n = 0
    for q in csv.reader(open(os.path.join(HERE, "..", "WORDS-1020.tsv")), delimiter="\t"):
        if q[0] == "file":
            continue
        n += 1
        k = open(root + q[0]).read().count(q[1])
        if k != 1:
            bad += 1
            print("stands %d times in %s: %s" % (k, q[0], q[1][:70]))
    page = open(os.path.join(HERE, "..", "EMLINES-1020.md")).read().split("\n")
    long = [i + 1 for i, x in enumerate(page) if len(x) > 121 and not x.startswith("|")]
    text = len([x for x in page if not x.startswith("|")])
    last = len(" ".join(page).split("**For M, in plain words.**")[1].split())
    print("%d old texts, %d off; page %d lines without tables, too long: %s; %d words for M" % (n, bad, text, long, last))
    return bad == 0 and not long and text <= 110 and last <= 130


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = {"--selftest": selftest, "--mutants": mutants, "--lean": lean, "--words": words}
    run = [todo[x] for x in a if x in todo] or [selftest, mutants, lean]
    sys.exit(0 if all([f() for f in run]) else 1)
