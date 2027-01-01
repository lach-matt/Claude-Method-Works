#!/usr/bin/env python3
"""Is all that four directions show an interaction between fields of the bulk?  Sums for ALLFIELDS-1028.md.  Own code.
Table: ALLFIELDS-1028.tsv; Lean: AllFields1028.lean.  Second reader: check_allfields.py (k01 to k17); corrected a03, a04, a14, a17, a24.

exact:    a01, a03 to a11, a14, a16, a18 to a21, a24 (by algebra, tried in numbers)   computed: a02, a12, a13, a15, a17, a22
a23: the page's counts against the table.
Words: shape, how a wave lies over the hidden ways; strength, how hard three waves act on one another here; room, a shape's
square summed with the weight its law gives; place, one spot of a hidden way cut into pieces.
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
from itertools import combinations, product

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import j1, y1

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
LEAN = "/root/sci/bin/lean/lean"
c, G, hb, qe, mu0 = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.602176634e-19, 1.25663706127e-6
HC = hb * c / qe                                                    # eV m
ELLS = (0.667e-9, 10.607e-6)
AINV = 137.035999177
SHOW = {}
# what a broken copy changes
P = dict(light_power=4, tie_power=4, cubic=1.0, even=1.0, apart=0.0, cubes=1.0, hold_share=1.0, warp_light=0, join=0.0,
         bell=1.0, bomb=0.5, flux=0.5, pointer_mix=1.0, sin2=0.23153, lbl=973.0, tau=0.054, proton=(9, 33, 37, 23),
         colour=4, ways=7, yuk=(3.6e-4, 5e-9), loose=4 / 3, lift=8.0, odd=1, ratio=4.0, sites=406, ties=(1.0, 1.0), boost=1.0,
         thirds=4 / 3, meet=1.0, neutral=2.0, short=1 / 3, mags=2, legs=3, swings=2, whole=5.46e18)


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def rod(n, rng, ring=False, hold=True):
    """A hidden way cut into n places: room weights w, ties between neighbours, a hold V; its waves and weights squared."""
    w = rng.uniform(0.4, 1.6, n)
    t = rng.uniform(0.5, 2.0, n)
    K = np.zeros((n, n))
    for i in range(n if ring else n - 1):
        j = (i + 1) % n
        K[i, i] += t[i]
        K[j, j] += t[i]
        K[i, j] -= t[i]
        K[j, i] -= t[i]
    if hold:
        K += np.diag(rng.uniform(0, 2, n))
    return w, K, *waves(w, K)


def waves(w, K):
    s = 1 / np.sqrt(w)
    m2, u = np.linalg.eigh(s[:, None] * K * s[None, :])
    return m2, s[:, None] * u                                       # columns f_n with sum w f_n f_m = 1 or 0


# ---- 1. the exact part ----------------------------------------------------------------------------------------------------
def a01():
    """In a bulk of 4 + 4 whose four directions are alike but for a size O: a plain field's room goes as O^2, its weight and
    its ties as O^4, gravity's own wave as O^2, and light's has no O in it at all."""
    O, h = sp.symbols("Omega h", positive=True)
    root = O**P["light_power"] * h                                  # sqrt|G| = O^4 x the hidden ways' own volume
    plain = sp.simplify(root / O**2)                                # one pair of our directions: slope squared
    light = sp.simplify(root / O**4)                                # two pairs: light's lines
    tie = h * O**P["tie_power"]
    return plain == O**2 * h and light == h and sp.simplify(tie - root) == 0


def a02():
    """Second road to the overlap: three fields on a cut hidden way AND along one of our directions, the whole law solved
    in all ways at once; what a wave of the third field does here is what four's own law says with the overlap as strength."""
    rng = np.random.default_rng(1028)
    ny, nx, dx = 9, 160, 0.15
    w, KA, mA, fA = rod(ny, rng)
    KB = KA + np.diag(rng.uniform(0, 2, ny))
    KC = KA + np.diag(rng.uniform(0, 3, ny))
    (mB, fB), (mC, fC) = waves(w, KB), waves(w, KC)
    lam = rng.uniform(0.5, 1.5, ny)                                 # the bulk's tie, place by place
    x = np.arange(nx) * dx
    pa, pb = np.exp(-(x - 9)**2), np.exp(-(x - 11)**2 / 2)          # waves of A and B here
    Lx = (2 * np.eye(nx) - np.eye(nx, k=1) - np.eye(nx, k=-1)) / dx**2
    src = np.outer(pa * pb, lam * fA[:, 1] * fB[:, 0])
    full = np.linalg.solve(np.kron(Lx, np.diag(w)) + np.kron(np.eye(nx), KC), src.ravel()).reshape(nx, ny)
    worst = 0
    for k in range(4):
        here = full @ (w * fC[:, k])
        g = P["cubic"] * np.sum(lam * fA[:, 1] * fB[:, 0] * fC[:, k])
        four = np.linalg.solve(Lx + mC[k] * np.eye(nx), g * pa * pb)
        worst = max(worst, np.max(abs(here - four)) / np.max(abs(four)))
    SHOW["two roads to the overlap differ by"] = worst
    return worst < 1e-9


def a03():
    """Light's weightless wave is even across, so every kind feels it with one strength, whatever its own shape is, and whatever
    measure of its own it counts a place by; heavy waves of light are felt unlike by unlike kinds."""
    rng = np.random.default_rng(3)
    w, K, m2, f = rod(14, rng, hold=False)
    R = w.sum()
    first, heavy = [], []
    for _ in range(6):
        u, own = rng.normal(size=14), rng.uniform(0.2, 2, 14)       # own: the kind's measure, unlike light's w
        u /= math.sqrt(np.sum(own * u * u))
        first.append(abs(np.sum(own * u * u * (1 + (1 - P["even"]) * np.arange(14)) * f[:, 0])))
        heavy.append(np.sum(own * u * u * f[:, 1]))
    return abs(m2[0]) < 1e-12 and all(near(q, 1 / math.sqrt(R), 1e-9) for q in first) and np.ptp(heavy) > 0.05


def a04():
    """Crossing: if fields act only where they meet, what a b make of all waves and c d take up is what a c make and b d take
    up, however uneven the tie, if it has no slope across; on a rod, and on four hidden ways of three places each.  Any finite
    chain in plain four keeps it as well.  A push handed on by heavy waves is an overlap at two places."""
    rng = np.random.default_rng(4)
    ok = True
    for four in (0, 1):
        if four:
            pts = list(product(range(3), repeat=4))
            n = len(pts)
            w = rng.uniform(0.5, 1.5, n)
            K = np.zeros((n, n))
            for i, j in combinations(range(n), 2):
                if sum(abs(a - b) for a, b in zip(pts[i], pts[j])) == 1:
                    t = rng.uniform(0.5, 2)
                    K[[i, j], [i, j]] += t
                    K[i, j] -= t
                    K[j, i] -= t
            m2, f = waves(w, K)
        else:
            w, K, m2, f = rod(12, rng)
            n = 12
        tie = w * rng.uniform(-1, 2, n)                              # as uneven as one likes
        beside = (1 - P["apart"]) * f[:, :6] + P["apart"] * np.roll(f[:, :6], 1, axis=0)
        g = np.einsum("i,ia,ib,ic->abc", tie, f[:, :6], beside, f)  # fields that act only where they meet
        left, right = np.einsum("abn,cdn->abcd", g, g), np.einsum("acn,bdn->abcd", g, g)
        ok &= np.max(abs(left - right)) < 1e-10 * np.max(abs(left))
        k2 = 0.7
        pushed = np.einsum("n,n,n->", g[1, 2], g[3, 4], 1 / (m2 + k2))
        spread = np.linalg.inv(K + k2 * np.diag(w))
        ok &= near(pushed, (tie * f[:, 1] * f[:, 2]) @ spread @ (tie * f[:, 3] * f[:, 4]), 1e-8)
    return bool(ok)


def a24():
    """Four thirds: what two like waves of a light-like set make has on the mean, by strength squared, 4/3 of their weight
    squared, in any shape, in one hidden way or two; with a hold alike for the whole set it is less, and with one unlike for its
    turnings it can be more: 2 in this run."""
    rng = np.random.default_rng(24)
    n = 49                                                          # odd, so that no wave slips between the places
    t = 2 * math.pi * np.arange(n) / n
    D = np.array([[0 if i == j else 0.5 * (-1)**(i - j) / math.sin((t[i] - t[j]) / 2) for j in range(n)] for i in range(n)])
    bump = lambda a: 1 + 0.3 * np.cos(t + a) + 0.1 * np.sin(2 * t - a)
    got = []
    for ways, hold in ((1, 0), (1, 1), (2, 0)):
        if ways == 1:
            w, slope, V = bump(rng.uniform(0, 6)), bump(rng.uniform(0, 6)), hold * bump(1.0)
            K = D.T @ np.diag(slope) @ D + np.diag(V * np.ones(n))
        else:
            k = 21
            s = 2 * math.pi * np.arange(k) / k
            d = np.array([[0 if i == j else 0.5 * (-1)**(i - j) / math.sin((s[i] - s[j]) / 2) for j in range(k)] for i in range(k)])
            X, Y = np.meshgrid(s, s, indexing="ij")
            w = (1 + 0.2 * np.cos(X + 0.4) * np.cos(Y)).ravel()
            p1, p2 = (1 + 0.2 * np.sin(Y + X)).ravel(), (1.3 + 0.2 * np.cos(X - Y)).ravel()
            Dx, Dy = np.kron(d, np.eye(k)), np.kron(np.eye(k), d)
            K = Dx.T @ (p1[:, None] * Dx) + Dy.T @ (p2[:, None] * Dy)
        m2, f = waves(w, K)
        own = f[:, 2]                                               # a heavy wave, met with itself
        g2 = ((w * own * own * P["meet"]) @ f)**2
        got.append(np.sum(g2 * m2) / np.sum(g2) / m2[2])
    SHOW["mean of weight squared made, over one's own: one way, one way with a hold, two ways"] = [float(x) for x in got]
    even, V = np.ones(n) / math.sqrt(n), 5.0                         # a hold of 5 for the charged, P["neutral"] x 5 for the neutral
    m2, f = waves(np.ones(n), D.T @ D + P["neutral"] * V * np.eye(n))
    g2 = (even * even @ f)**2
    over = np.sum(g2 * m2) / np.sum(g2) / V
    SHOW["the same with a hold twice as strong for the neutral turning"] = float(over)
    return near(got[0], P["thirds"], 1e-6) and got[1] < 4 / 3 - 1e-3 and near(got[2], 4 / 3, 1e-4) and near(over, 2, 1e-6)


def a05():
    """Any finite table of strengths among finitely many waves is an overlap, if the tie may differ from place to place."""
    rng = np.random.default_rng(5)
    k = 3
    T = np.zeros((k, k, k))
    for a, b, d in product(range(k), repeat=3):
        T[a, b, d] = rng.integers(-9, 10)
    T = sum(np.transpose(T, p) for p in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)))
    u = rng.normal(size=(20, k))                                    # twenty places
    tri = [(a, b, d) for a in range(k) for b in range(a, k) for d in range(b, k)]
    A = np.array([[v[a] * v[b] * v[d] for v in u] for a, b, d in tri])
    tie = np.linalg.lstsq(A, np.array([T[t] for t in tri]), rcond=None)[0]
    w = np.full(20, 0.4 / np.linalg.eigvalsh(u.T @ u)[-1])
    e, V = np.linalg.eigh(np.eye(k) - (u.T * w) @ u)                # what is left is made up by k more places, without a tie
    U, W, L = np.vstack([u, V.T]), np.append(w, e), np.append(tie, np.zeros(k)) * P["cubes"]
    return bool(e.min() > 0 and np.allclose((U.T * W) @ U, np.eye(k)) and np.allclose(np.einsum("i,ia,ib,ic->abc", L, U, U, U), T))


def a06():
    """A wave's weight squared is its slope plus its hold, each summed.  Without a hold or an end the room has no end and no
    wave is here.  The pace of clocks can hold gravity, never light."""
    rng = np.random.default_rng(6)
    w, K, m2, f = rod(13, rng)
    V = K.sum(axis=1)                                               # the hold; slopes leave no row sum
    slope = np.array([f[:, n] @ (K - np.diag(V)) @ f[:, n] for n in range(13)])
    hold = np.array([np.sum(V * f[:, n]**2) for n in range(13)])
    ok = np.allclose(slope + P["hold_share"] * hold, m2)
    y, k, L = sp.symbols("y k L", positive=True)
    pace2 = sp.exp(-2 * k * y)
    grav = sp.integrate(pace2, (y, 0, L))
    light = sp.integrate(pace2**P["warp_light"], (y, 0, L))
    shut = sp.pi * k / L                                            # a wave shut in over a width L pushes by energy over width
    return bool(ok) and sp.limit(grav, L, sp.oo) == 1 / (2 * k) and sp.limit(light, L, sp.oo) == sp.oo \
        and sp.simplify(-sp.diff(shut, L) - shut / L) == 0


def herm(n, rng):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2


def rest(r, dx, dm):
    return np.einsum("iaib->ab", r.reshape(dx, dm, dx, dm))


def a07():
    """A gauge M notices nothing of a thing X, whatever is done to X and however the two start, if their law is two laws
    side by side; and if the law isn't, some state of X is noticed."""
    rng = np.random.default_rng(7)
    dx, dm = 3, 4
    HX, HM = herm(dx, rng), herm(dm, rng)
    J = np.kron(herm(dx, rng), herm(dm, rng))
    psi = rng.normal(size=(dx * dm, 2)) + 1j * rng.normal(size=(dx * dm, 2))
    rho = psi @ psi.conj().T
    rho /= np.trace(rho).real                                       # a start in which the two are tied already
    did = np.kron(expm(1j * herm(dx, rng)), np.eye(dm))             # something done to X
    out = []
    for j in (P["join"], 0.3):
        U = expm(-0.8j * (np.kron(HX, np.eye(dm)) + np.kron(np.eye(dx), HM) + j * J))
        a, b = (rest(U @ r @ U.conj().T, dx, dm) for r in (rho, did @ rho @ did.conj().T))
        parts = np.linalg.svd(U.reshape(dx, dm, dx, dm).transpose(0, 2, 1, 3).reshape(dx * dx, dm * dm), compute_uv=False)
        out.append((np.max(abs(a - b)), np.sum(parts > 1e-9 * parts[0])))
    return out[0][0] < 1e-12 and out[0][1] == 1 and out[1][0] > 1e-3 and out[1][1] > 1


def a08():
    """Two things paired beforehand: no act on one is noticed at the other, and yet the two lists agree more than any values
    fixed beforehand allow: 2 sqrt 2 against 2."""
    s = np.array([0, 1, -1, 0]) / math.sqrt(2)
    look = lambda t: np.array([[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]])
    E = lambda a, b: P["bell"] * s @ np.kron(look(a), look(b)) @ s
    a, a2, b, b2 = 0, math.pi / 2, math.pi / 4, 3 * math.pi / 4
    S = abs(E(a, b) - E(a, b2) + E(a2, b) + E(a2, b2))
    fixed = max(abs(p * r - p * q + o * r + o * q) for p, o, r, q in product((1, -1), repeat=4))
    alone = [rest(np.kron(look(t), np.eye(2)) @ np.outer(s, s) @ np.kron(look(t), np.eye(2)).T, 2, 2) for t in (0, 0.3, 1.1)]
    return near(S, 2 * math.sqrt(2)) and fixed == 2 and all(np.allclose(r, np.eye(2) / 2) for r in alone)


def a09():
    """A thing found though the one grain of light never met it: half meet it, a quarter say nothing, a quarter find it."""
    h = math.sqrt(P["bomb"])
    split = np.array([[h, 1j * h], [1j * h, h]])
    free = split @ split @ np.array([1, 0])
    part = split @ np.array([1, 0])
    met, past = abs(part[1])**2, split @ np.array([part[0], 0])
    dark = int(np.argmin(abs(free)))                                # the way out that stays dark if nothing is there
    return near(met, 0.5) and abs(free[dark]) < 1e-12 and near(abs(past[dark])**2, 0.25) and near(abs(past[1 - dark])**2, 0.25)


def a10():
    """Round a line of magnetism the field is nought all along the way and the phase isn't: one pair's line gives half a turn."""
    x, y, F = sp.symbols("x y F", real=True)
    A = (-F * y / (2 * sp.pi * (x**2 + y**2)), F * x / (2 * sp.pi * (x**2 + y**2)))
    field = sp.simplify(sp.diff(A[1], x) - sp.diff(A[0], y))
    t = np.linspace(0, 2 * math.pi, 4001)
    X, Y = 2 + 3 * np.cos(t), 1 + 2.5 * np.sin(t) + 0.3 * np.sin(3 * t)
    far = np.trapezoid(np.gradient(np.unwrap(np.arctan2(Y, X)), t), t) / (2 * math.pi)
    h = 2 * math.pi * hb
    return field == 0 and near(far, 1, 1e-6) and near(qe * P["flux"] * h / qe * far / hb, math.pi, 1e-6)


# ---- 2. light -------------------------------------------------------------------------------------------------------------
def a11():
    """Light is the one blend of two fields that the third gives no weight.  Its resistance is the sum of theirs."""
    g, gp, v = sp.symbols("g gp v", positive=True)
    M = v**2 / 4 * sp.Matrix([[g**2, -g * gp * P["pointer_mix"]], [-g * gp * P["pointer_mix"], gp**2]])
    blend = sp.Matrix([gp, g]) / sp.sqrt(g**2 + gp**2)              # shares of the weak one and of the circle
    ok = sp.simplify(M * blend) == sp.zeros(2, 1) and sp.simplify(M.trace() - v**2 * (g**2 + gp**2) / 4) == 0
    e2 = g**2 * gp**2 / (g**2 + gp**2)
    ok &= sp.simplify(1 / e2 - 1 / g**2 - 1 / gp**2) == 0
    weak, circle = P["sin2"] * 128.945, (1 - P["sin2"]) * 128.945
    SHOW["light's 128.9 at the Z"] = (weak, circle)
    SHOW["light's weight in a lone circle wave, mean of the Z's squared"] = P["sin2"]
    return bool(ok) and near(weak, 29.85, 1e-3) and near(circle, 99.09, 1e-3)


def a12():
    """Two beams of seen light all but never meet; the oldest light has nearly all gone by without a meeting."""
    me = 0.51099895e6
    s = P["lbl"] / (10125 * math.pi) / AINV**4 * 2.0**6 / me**8 * (HC * 100)**2        # cm2, grains of 2 eV
    left = math.exp(-P["tau"])
    SHOW["light on light at 2 eV, cm2"], SHOW["oldest light that met nothing since the first stars"] = s, left
    return near(s, 4.65e-64, 1e-2) and near(left, 0.947, 1e-3)


def a13():
    """A proton's weight: nine in a hundred hang on what gives quarks weight.  The electron's own tie isn't measured."""
    p = P["proton"]
    k = math.sqrt(P["yuk"][0] / P["yuk"][1])
    SHOW["electron's tie to the Higgs, under so many times the expected"] = k
    return 97 <= sum(p) <= 103 and p[0] < 10 and sum(p[1:]) > 90 and near(k, 268.3, 1e-3)


def a14():
    """Gravity's own forces are turnings that leave the hidden shape as it is; they carry a spot round within it, closed or not.
    Turnings less those that hold a spot still: colour's eight less four, light's one less none, so colour and light alone take
    five ways; the weak force and a circle three; all twelve seven.  Costs needn't add: two weak forces fit three ways."""
    rng = np.random.default_rng(14)
    a, b = np.array([1.0, 0]), np.array([-0.5, math.sqrt(3) / 2])
    roots = [a, b, a + b]
    crosswise = any(abs(r @ s) < 1e-9 for r, s in combinations(roots, 2))              # no: so no two threes in colour's eight
    hold = 0 if crosswise else P["colour"]                          # the most of colour's that stand still: a three and a circle
    beside = 1                                                      # of the weak three and the circle; two would hold the circle whole
    spin4 = [np.outer(x, y) - np.outer(y, x) for x, y in combinations(np.eye(4), 2)]
    x = rng.normal(size=4)
    two_weak = np.linalg.matrix_rank(np.array([m @ x for m in spin4]), tol=1e-9)
    return 8 + 1 - hold == 5 > 4 and 3 + 1 - beside == 3 and 8 + 3 + 1 - hold - beside == P["ways"] and two_weak == 3 and 4 * 5 // 2 == 10


def a18():
    """Each part of light makes the other: its pace squared is the product of the two ties; cut one and nothing runs."""
    n = 200
    D = (np.eye(n, k=1) - np.eye(n, k=-1)) / 2
    D[0, -1], D[-1, 0] = -0.5, 0.5
    x = np.arange(n)
    start = np.concatenate([np.exp(-(x - 60)**2 / 50), np.zeros(n)])                   # only one of the two at first
    out = []
    for a, b in (P["ties"], (1.0, 0.0), (0.25, 1.0)):
        end = expm(40 * np.block([[np.zeros((n, n)), -a * D], [-b * D, np.zeros((n, n))]])) @ start
        out.append(end)
    runs = lambda e: int(np.argmax(e[60:200]))
    both = np.sum(out[0][:n]**2), np.sum(out[0][n:]**2)
    return runs(out[0]) in (39, 40) and near(*both, 1e-3) and np.allclose(out[1][:n], start[:n]) and runs(out[2]) in (19, 20)


def boost(v, d=4):
    q = v @ v
    g = 1 / math.sqrt(1 - q)
    L = np.eye(d)
    L[0, 0] = g
    L[0, 1:] = L[1:, 0] = -g * v
    L[1:, 1:] += (g - 1) * np.outer(v, v) / q
    return L


def sides(F):
    """Electric part squared, magnetic part squared (each pair once), and how far they are from crosswise."""
    E, B = F[0, 1:], F[1:, 1:]
    return E @ E, np.sum(B * B) / 2, np.max(abs(B @ E))


def a19():
    """Light on its way: both parts equally strong and crosswise for whoever moves, in four and in eight; a charge's field
    isn't so, nor is light that stands in a box."""
    rng = np.random.default_rng(19)
    ok = True
    for d in (4, 8):
        k = np.zeros(d)
        k[0], k[1] = 1, P["boost"]
        e = np.append([0, 0], rng.normal(size=d - 2))
        F = np.outer(k, e) - np.outer(e, k)
        for _ in range(12):
            v = rng.normal(size=d - 1)
            L = boost(v / np.linalg.norm(v) * rng.uniform(0.1, 0.99), d)
            E2, B2, off = sides(L @ F @ L.T)
            ok &= near(E2, B2, 1e-8)
            if d == 4:
                n = (L @ k)[1:] / (L @ k)[0]
                ok &= abs((L @ F @ L.T)[0, 1:] @ n) < 1e-9
    q = np.zeros((4, 4))
    q[0, 1], q[1, 0] = 1, -1                                        # beside a charge at rest: electric only
    E2, B2, _ = sides(q)
    box = [(math.cos(t)**2, math.sin(t)**2) for t in (0, math.pi / 2)]                # standing light, a quarter beat apart
    return bool(ok) and (E2, B2) == (1, 0) and near(box[0][0], 1) and box[0][1] < 1e-12 and near(box[1][1], 1) and box[1][0] < 1e-12


def a20():
    """Three electric and three magnetic parts go by four directions alone; in eight 7 and 21, of which 22 are nought for a
    field like ours; a light of three marks has 35 and 35 in eight, and only there as many of each."""
    parts = lambda D, legs: (math.comb(D - 1, legs), math.comb(D - 1, legs + 1))
    one = [D for D in range(2, 13) if parts(D, 1)[0] == (D - 1) * (D - P["mags"]) // 2]
    three = [D for D in range(5, 13) if parts(D, P["legs"])[0] == parts(D, P["legs"])[1]]
    nought = 4 + 3 * 4 + math.comb(4, 2)
    return one == [4] and parts(8, 1) == (7, 21) and nought == 22 == 28 - 6 and three == [8] and parts(8, 3) == (35, 35)


def a21():
    """Light told by two potentials, each the other's turn: the tie leaves two swings and not four, and both tell one light."""
    k = np.array([0, 0, 1.0])
    curl = lambda v: 1j * np.cross(k, v)
    count = {}
    for w in (1.0, 1.3):
        rows = []
        for i in range(6):                                          # each potential's change is the other's curl
            v = np.zeros(6, complex)
            v[i] = 1
            A, Z = v[:3], v[3:]
            rows.append(np.concatenate([-1j * w * A - curl(Z), -1j * w * Z + curl(A), [k @ A, k @ Z]]))
        count[w] = 6 - np.linalg.matrix_rank(np.array(rows).T, tol=1e-9)
    return count[1.0] == P["swings"] and count[1.3] == 0


def a22():
    """Along magnetic lines laid across its way light turns into gravity's wave and back; whole after 5.5e18 tesla metres."""
    rate = math.sqrt(4 * math.pi * G / mu0) / c**2
    sky = math.sin(rate * 3e-10 * 3e20)**2
    SHOW["light turned into gravity's wave across a galaxy's field"] = sky
    return near(math.pi / 2 / rate, P["whole"], 2e-3) and near(sky, 6.7e-16, 2e-2)


# ---- 3. what it foretells -------------------------------------------------------------------------------------------------
def loose(r, ell):
    """Gravity's loose waves beside its held one, at our place, in an evenly bent bulk."""
    if r / ell > 1e4:
        return P["loose"] / 2 * (ell / r)**2
    f = lambda x: math.exp(-x * r / ell) / (x * (j1(x)**2 + y1(x)**2))
    top = min(5, 20 * ell / r)
    cut = [0, 0.01 * top, 0.1 * top, top, 3 * top, 8 * top]
    return P["loose"] * 2 / math.pi**2 * sum(quad(f, a, b, limit=400)[0] for a, b in zip(cut, cut[1:]))


def a15():
    """Amounts: gravity's pull energy close up at both lengths; light's first heavy waves; how unlike the weak force may be
    for kinds at unlike depths; a wave that is nought at our place is never made or lost one by one if the sides are alike."""
    R = 1.6e-19
    pull = [(loose(52e-6, e), loose(10e-6, e)) for e in ELLS]
    SHOW["gravity's extra pull energy at 52 and 10 um"] = pull
    SHOW["first heavy waves of light in an even room, TeV (nought here; strongest here)"] = (math.pi * HC / R / 1e12, 2 * math.pi * HC / R / 1e12)
    n = 401                                                         # a weak field in an even room, its weight tied at a place
    got = []
    for m, at in ((80.3602e9, n // 2), (91.1876e9, n // 2), (91.1876e9, 0)):
        h = R / n
        K = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / h**2
        K[0, 0] = K[-1, -1] = 1 / h**2
        K[at, at] += (m / HC)**2 * n
        m2, f = np.linalg.eigh(K)
        u = f[:, 0]
        got.append((np.ptp(u) / abs(np.mean(u)), (m * R / HC)**2))
    SHOW["weak force unlike by, at most (W, Z, tied in the middle; Z, tied at one end)"] = [float(q) for q, _ in got]
    ok = near(got[0][0], got[0][1] / P["lift"], 1e-2) and near(got[1][0], 6.8e-4, 1e-2) and near(got[2][0], got[2][1] / 2, 1e-2)
    w, K, m2, f = rod(15, np.random.default_rng(15), hold=False)
    w, K = w + w[::-1], K + K[::-1, ::-1]
    m2, f = waves(w, K)
    even = [np.sum(w * f[:, 0] * f[:, 0] * f[:, P["odd"]]), np.sum(w * f[:, 2] * f[:, 2] * f[:, P["odd"]])]
    ok &= max(map(abs, even)) < 1e-10 and abs(f[7, 1]) < 1e-10
    return bool(ok) and near(pull[0][0], 1.1e-10, 1e-2) and near(pull[1][0], 0.0221, 1e-2) and near(pull[1][1], 0.282, 1e-2) \
        and near(pull[0][1], 2.97e-9, 1e-2)


def a16():
    """In closed flat hidden ways the next weight is never more than twice the last; a long ring reaches twice; so do the
    two shapes of 1016 stay under it.  Counter-case: a shape pinched at its middle, with something in it, leaps farther."""
    def leap(m2):
        m2 = sorted({round(x, 9) for x in m2 if x > 1e-9})
        return max(b / a for a, b in zip(m2, m2[1:]))
    rng = np.random.default_rng(16)
    worst = 0
    for _ in range(40):
        d = rng.integers(1, 5)
        B = np.diag(rng.uniform(0.3, 3, d)) + np.triu(rng.uniform(-0.5, 0.5, (d, d)), 1)
        q = np.array(list(product(range(-4, 5), repeat=d))) @ B
        m2 = np.sum(q * q, axis=1)
        safe = 16 * np.linalg.svd(B, compute_uv=False)[-1]**2        # the list is whole up to here
        m2 = m2[m2 <= safe]
        if len({round(x, 9) for x in m2}) > 3:
            worst = max(worst, leap(m2))
    ring = leap([n * n for n in range(1, 9)])
    box = []
    for s in (1, -1):
        B = np.array([[3 * s, -1, -1, -1], [1, 3 * s, 1, -1], [1, -1, 3 * s, 1], [1, 1, -1, 3 * s]]) * np.sqrt([1, 7, 13, 19]) / math.sqrt(12)
        q = np.array(list(product(range(-3, 4), repeat=4))) @ B
        box.append(leap([x for x in np.sum(q * q, axis=1) if x < 20]))
    n = 400
    t = np.ones(n - 1)
    t[n // 2] = 1e-3                                                # two halves that hang together by a thread
    K = np.diag(np.append(t, 0) + np.append(0, t)) - np.diag(t, 1) - np.diag(t, -1)
    pinched = leap(np.linalg.eigvalsh(K)[:5] * n * n)
    SHOW["greatest leap in weight squared: flat shapes, ring, 1016's two, pinched"] = (worst, ring, box, pinched)
    return worst <= P["ratio"] + 1e-6 and near(ring, 4) and max(box) <= 4 and pinched > 4


def a17():
    """A chain of fields in plain four directions copies a hidden ring's first ten weights to 1 in 1,000 with 406 links.  It
    falls short of four thirds, by one third of its steps to the fourth; no finite list keeps that rule for its heaviest wave."""
    def off(N):
        m = 2 * N * np.sin(math.pi * np.arange(1, 11) / N)
        return np.max(abs(m / (2 * math.pi * np.arange(1, 11)) - 1))
    w, K, m2, f = rod(9, np.random.default_rng(17), ring=True, hold=False)
    ok, t = True, np.array([-K[i, (i + 1) % 9] for i in range(9)])
    for k in range(1, 9):
        o = f[:, k]
        g2, four = ((w * o * o) @ f)**2, np.sum(w * o**4)
        ok &= near(g2 @ m2, 4 / 3 * m2[k] * four - P["short"] * np.sum(t * (np.roll(o, -1) - o)**4), 1e-9)
    ok &= (((w * o * o) @ f)**2 @ m2) / four <= m2[8]
    SHOW["the chain of 406 falls short of 4/3 by this part of it, first and tenth wave"] = tuple(math.sin(k * math.pi / 406)**2 for k in (1, 10))
    return bool(ok) and off(P["sites"]) < 1e-3 <= off(P["sites"] - 1)


def table():
    return list(csv.DictReader(open(os.path.join(BASE, "ALLFIELDS-1028.tsv"), encoding="utf-8"), delimiter="\t"))


def a23():
    """The page's counts are the table's."""
    rows = [r for r in table() if r["kind"] == "observed"]
    by = {k: sum(r["by known law"].startswith(k) for r in rows) for k in ("together", "one", "neither")}
    t = open(os.path.join(BASE, "ALLFIELDS-1028.md"), encoding="utf-8").read()
    t = re.sub(r"\s+", " ", t)
    SHOW["kinds"] = (len(rows), by)
    return sum(by.values()) == len(rows) and "%d kinds" % len(rows) in t \
        and "%d are several fields together, %d one field by itself, %d neither" % (by["together"], by["one"], by["neither"]) in t


CHECKS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23, a24]
MUTANTS = [(a01, "light_power", 3), (a01, "tie_power", 2), (a02, "cubic", 1.02), (a03, "even", 0.98), (a04, "apart", 0.1),
           (a05, "cubes", 0.9), (a06, "hold_share", 0.5), (a06, "warp_light", 1), (a07, "join", 0.01), (a08, "bell", 0.7),
           (a09, "bomb", 0.4), (a10, "flux", 1.0), (a11, "pointer_mix", 0.9), (a11, "sin2", 0.25), (a12, "lbl", 97.3),
           (a12, "tau", 0.54), (a13, "proton", (30, 20, 30, 20)), (a13, "yuk", (3.6e-4, 5e-8)), (a14, "colour", 5),
           (a14, "ways", 6), (a15, "loose", 1.0), (a15, "lift", 2.0), (a15, "odd", 2), (a16, "ratio", 2.0), (a17, "sites", 300), (a17, "short", 0.0), (a24, "neutral", 1.0),
           (a18, "ties", (1.0, 0.5)), (a19, "boost", 0.9), (a20, "mags", 3), (a20, "legs", 2), (a21, "swings", 4),
           (a22, "whole", 5.46e17),
           (a24, "thirds", 1.0), (a24, "meet", np.linspace(0, 1, 49))]


def selftest():
    good = 0
    for f in CHECKS:
        t = time.time()
        try:
            ok = bool(f())
        except Exception as e:                                      # a check that stumbles isn't passed
            ok = False
            print("  ", f.__name__, type(e).__name__, e)
        good += ok
        print("%s %s %.2f s  %s" % (f.__name__, "ok " if ok else "BAD", time.time() - t, f.__doc__.split(".")[0].replace("\n    ", " ")))
    print("selftest: %d of %d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for f, key, wrong in MUTANTS:
        right = P[key]
        P[key] = wrong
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


FALSE = [("x a * y b * z c * S N", "x a * y b * S N"), ("5 ≤ ways := by", "6 ≤ ways := by"), ("7 ≤ ways := by", "8 ≤ ways := by"), ("3 * ((f + g) * (f + g)) + (f - g) * (f - g)", "3 * ((f + g) * (f + g))"), ("k + 2 = 4", "k + 2 = 8"),
         ("= a * b * (k * k) * E := by", "= a * (k * k) * E := by"), ("(1 - v * v) * (E", "(1 + v * v) * (E"),
         ("g * (g' * s) - g' * (g * s) = 0", "g * (g * s) - g' * (g' * s) = 0"), ("v o * v q ≤ 2", "v o * v q ≤ 1"),
         ("S N (fun i => f0 * (q i * (v i * v i))) := by", "S N (fun i => q i * (v i * v i)) := by"),
         ("(there : E ≠ 0) : w = 0", "(there : E ≠ 0) : k = 0")]


def lean():
    path = os.path.join(HERE, "AllFields1028.lean")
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
    """The page's form."""
    t = open(os.path.join(BASE, "ALLFIELDS-1028.md"), encoding="utf-8").read()
    L = t.rstrip("\n").split("\n")
    plain = [x for x in L if not x.startswith("|")]
    long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    ok = len(plain) <= 110 and not long and "Second reader: `CHECK-ALLFIELDS-1028.md`" in "\n".join(L[1:3])
    print("words: %d lines besides tables, too long %s; the old texts are tried by check_allfields.py" % (len(plain), long))
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = [f for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)) if k in a] or [selftest, mutants]
    good = all([f() for f in todo])
    if "--show" in a:
        for k, v in SHOW.items():
            print(k, ":", v)
    sys.exit(0 if good else 1)
