#!/usr/bin/env python3
"""check_floor_898.py (items 890, 898): second reader's own sums for FOOT-890.md and FLOOR-898.md.
Own code, begun before theirs was opened.  python3.11, numpy, scipy, sympy.   [--selftest | --mutants]
Lengths in 1/M, M the heavy field's own weight.  hold c: a hand sits as sech^c, light as sech, the Higgs as sech^kap;
light's strength is sech^2/2.  Potential lam h^4/4.  Pairs: smallest; largest l, 0.667 nm; 10.607 um.
 k1  computed  known law, two loops: the Higgs's own pull at M; where it is nought
 k2  exact     strength of the forces' waves in the middle of our plane, sqrt(1+x^2)
 k3  computed  (a) least pull, and with everything the bad way (weight 5.2 times, steps, two loops by count, two errors)
 k4  computed  (a) where a foot would lie at all
 k5  computed  (b) hold 1.2: nought at, with the top quark's loops and colour's waves summed on a lattice
 k6  computed  (b) hold from which there is no nought; hold from which our vacuum outlives the sky
 k7  computed  (b) up to where the sum has to be trusted for "gone at once"; the time at 15 M
 k8  exact     second cure: what the heavy field's ripple hides, kap^2/2 Int chi^4 sech^2; a sum of squares
 k9  exact     second cure: if the pull is alike all through the bulk, the strength over which our plane gives way
 k10 computed  the same by brute force: wall and Higgs relaxed, an energy under nought at strength one
 k11 estimate  first cure's price: nine hands against the push; families that sit unlike (kaons, B mesons)
 k12 exact     if small holes did trigger (print of 2018): the roof on l in the long-lived case
 k13 exact     FLOOR's marks: small end, large end, the stretch, the domain, 22.4 and 3.99 l_P
 k14 exact     SETTLE's roundness: at the old end, the most in the domain, and at 22.4 l_P without the domain
 k15 exact     FLOOR's other numbers: E, 17 nm, 17 MeV, 25 times, the hums; B9's and RL's ranges at the old end
 k16 read      the register: 99 rows and their kinds; M1's, SETTLE's, SOURCE's, WRITEs', ARRIVALs', B9's, RL's words
 k17 computed  the joint page's chance: two marks, three named beforehand, any three of six; window's foot gone
 k18 words     every old wording of the page's tables stands once in its file or row; its lines, its last part"""
import math
import os
import random
import re
import sys

sys.dont_write_bytecode = True
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "4")
import numpy as np
from functools import lru_cache
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal, solve_banded
from scipy.interpolate import PchipInterpolator

D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUT = ""
P = 16 * math.pi ** 2
HC, LP, MP, LN2 = 1.973269804e-16, 1.616255e-35, 1.220890e19, math.log(2)          # GeV m, m, GeV
L1, L2 = 0.667e-9, 10.607e-6
BODY, EX, LEAST = 2.5e28, 2.74e15, 7.12e9
SKY = 4.35e17 / 6.582e-25                                                          # its age, 1/GeV


def m(k, a, b):
    return b if MUT == k else a


def near(a, b, t):
    return abs(a / b - 1) < t


# ------------------------------------------------------------------ the known law
def heavy(l, s=1.0):                                              # M^4 = strength x push / 2 (659), GeV
    return (s * 3 * MP ** 2 / (4 * math.pi * (l / HC) ** 2) / 2) ** .25


def start(mt=172.57, al=.1180):                                   # recalled: matching at the top quark's weight
    d, a = mt - 173.34, (al - .1184) / .0007
    return math.log(mt), np.array([.35830 + .00011 * d, .64779 + .00004 * d, 1.1666 + .00314 * a - .00046 * d,
                                   .93690 + .00556 * d - .00042 * a, .12604 + .0001 - .00004 * d])


def one(v):
    p, g, s, y, L = v
    p2, g2, s2, y2 = p * p, g * g, s * s, y * y
    return np.array([41 / 6 * p ** 3, -19 / 6 * g ** 3, -7 * s ** 3, y * (4.5 * y2 - 8 * s2 - 2.25 * g2 - 17 / 12 * p2),
                     24 * L * L - 6 * y2 * y2 + .375 * (2 * g2 * g2 + (g2 + p2) ** 2) + L * (12 * y2 - 9 * g2 - 3 * p2)])


def two(v):
    p, g, s, y, L = v
    p2, g2, s2, y2 = p * p, g * g, s * s, y * y
    return np.array([
        p ** 3 * (199 / 18 * p2 + 4.5 * g2 + 44 / 3 * s2 - 17 / 6 * y2),
        g ** 3 * (1.5 * p2 + 35 / 6 * g2 + 12 * s2 - 1.5 * y2), s ** 3 * (11 / 6 * p2 + 4.5 * g2 - 26 * s2 - 2 * y2),
        y * (-12 * y2 * y2 + 6 * L * L - 12 * L * y2 + 131 / 16 * p2 * y2 + 225 / 16 * g2 * y2 + 36 * s2 * y2
             + 1187 / 216 * p2 * p2 - .75 * g2 * p2 - 23 / 4 * g2 * g2 + 19 / 9 * p2 * s2 + 9 * g2 * s2 - 108 * s2 * s2),
        -312 * L ** 3 - 144 * L * L * y2 + 36 * L * L * (3 * g2 + p2) - 3 * L * y2 * y2
        + L * y2 * (80 * s2 + 22.5 * g2 + 85 / 6 * p2) - 73 / 8 * L * g2 * g2 + 39 / 4 * L * g2 * p2
        + 629 / 24 * L * p2 * p2 + 30 * y2 ** 3 - 32 * y2 * y2 * s2 - 8 / 3 * y2 * y2 * p2 - 2.25 * y2 * g2 * g2
        + 10.5 * y2 * g2 * p2 - 4.75 * y2 * p2 * p2 + 305 / 16 * g2 ** 3 - 289 / 48 * g2 * g2 * p2
        - 559 / 48 * g2 * p2 * p2 - 379 / 48 * p2 ** 3]) / P


def known(E, **k):
    t, v = start(**k)
    return solve_ivp(lambda t, v: (one(v) + two(v)) / P, (t, math.log(E)), v, rtol=1e-8, atol=1e-11).y[:, -1]


def nought(**k):
    t, v = start(**k)
    e = lambda t, v: v[4]
    e.terminal = True
    r = solve_ivp(lambda t, v: (one(v) + two(v)) / P, (t, math.log(1e19)), v, rtol=1e-8, atol=1e-11, events=e)
    return math.exp(r.t[-1])


def k1():
    a = [known(heavy(l))[4] for l in (1e-10, L1, 1e-8, 1e-6, L2)]
    z = nought(mt=m("k1", 172.57, 165.))
    ok = all(abs(x - y) < 6e-4 for x, y in zip(a, (.029, .034, .042, .059, .070))) and 1e10 < z < 1e11
    return ok, "pull at M %s; nought at %.1e GeV (3.5e10 in the record)" % (" ".join("%.3f" % x for x in a), z)


def k2():
    out = []
    for x in (.7, 3., 9.):
        a2 = 1 + x * x
        w = 2 / math.pi * quad(lambda k: k * k / ((1 + k * k) * (k * k + a2)), 0, np.inf)[0]
        out.append((1 + x * x * w * m("k2", 1, .5), math.sqrt(a2)))
    return all(near(a, b, 1e-7) for a, b in out), "wave at rest plus all from M on, against the root: %s" % \
        " ".join("%.4f %.4f" % o for o in out)


# ------------------------------------------------------------------ (a) forces spread, matter and Higgs in the middle
def case_a(l, s=1., step=False, count=0, **k):
    M = heavy(l, s)

    def rate(t, v):
        x = math.exp(t) / M
        z = math.sqrt(1 + x * x)
        if step:
            K = math.sqrt(max(x * x - 1, 0))
            z = 1 + 2 / math.pi * (K - math.atan(K))
        z = m("k3", z, 1.)
        p, g, h, y, L = v
        b = one(v)
        b[3] = y * (4.5 * y * y - z * (8 * h * h + 2.25 * g * g + 17 / 12 * p * p))
        b[4] = 24 * L * L - 6 * y ** 4 + .375 * (2 * g ** 4 + (g * g + p * p) ** 2) * z * z \
            + L * (12 * y * y - z * (9 * g * g + 3 * p * p))
        r = math.sqrt(z) if count else 1.
        c = two(np.array([p * r, g * r, h * r, y, L]))
        b[3:] += c[3:]
        return b / P
    r = solve_ivp(rate, (math.log(.3 * M), math.log(12 * M)), known(.3 * M, **k), rtol=1e-7, atol=1e-10,
                  dense_output=True)
    xs = np.linspace(.3, 12, 300)
    L = r.sol(np.log(xs * M))[4]
    return float(L.min()), float(xs[L.argmin()])


def k3():
    a = [case_a(l) for l in (1e-10, L1, 1e-8, 1e-6, L2)]
    bad = [case_a(l, s=5.2 ** 4, step=True, count=1, mt=173.15, al=.1162) for l in (1e-10, L1, L2)]
    ok = all(abs(x[0] - y) < 2e-3 for x, y in zip(a, (.028, .032, .040, .055, .065))) and min(b[0] for b in bad) > .01
    return ok, "least pull %s at %.1f to %.1f M; all the bad way together %s" % (
        " ".join("%.3f" % x[0] for x in a), a[0][1], a[-1][1], " ".join("%.3f" % b[0] for b in bad))


def k4():
    of = lambda M: HC * math.sqrt(3 * MP ** 2 / (8 * math.pi)) / M ** 2
    v = [(M, of(M), case_a(of(M) * m("k4", 1, 1e8))[0]) for M in (1e9, 1e10, 3e10, 1e11)]
    ok = v[1][2] > 0 > v[3][2] and of(1e11) < 1e-18
    return ok, "a foot only for M over some 3e10 GeV, l under some 1e-18 m: " + ", ".join(
        "%.0e GeV (%.0e m) %.4f" % x for x in v)


# ------------------------------------------------------------------ (b) all spread
QS = np.array([.05, .2, .5, .75, 1, 1.5, 2, 3, 4, 6, 8, 11, 15, 20])


def waves(q, y, z):
    """light's strength between two depths, and its fifth part's (exact for the sech^2 fading)"""
    a = math.sqrt(1 + q * q)
    Y, Z = np.meshgrid(y, z, indexing="ij")
    hi, lo = np.maximum(Y, Z), np.minimum(Y, Z)
    e = 2 * np.cosh(Y) * np.cosh(Z) * np.exp(-a * (hi - lo)) / (2 * a)
    return e * (a + np.tanh(hi)) * (a - np.tanh(lo)) / (q * q), e


@lru_cache(None)
def tables(c, kap, N=120, box=5.):
    """over the wave at rest alone: top quark's loop with four and with two Higgs legs; colour in the top quark's tie;
    light's waves with four and two Higgs legs.  K^-1 of [[q, M^T], [-M, q]], left (Q_L, T_L), right (Q_R, T_R)"""
    y = np.linspace(-box, box, N)
    h = y[1] - y[0]
    ym = (y[1:] + y[:-1]) / 2
    z = np.cosh(y) ** -float(c)
    zm = np.sqrt(z[1:] * z[:-1])
    i = np.arange(N - 1)
    A = np.zeros((N - 1, N))
    A[i, i + 1], A[i, i] = zm / z[1:] / h, -zm / z[:-1] / h
    q0 = z / np.linalg.norm(z)
    ql = np.sqrt(q0[1:] * q0[:-1])
    chi = np.cosh(y) ** -float(kap)
    ov = (q0 * chi * q0).sum()
    M0, X = np.zeros((2 * N - 1,) * 2), np.zeros((2 * N - 1,) * 2)
    M0[:N - 1, :N], M0[N - 1:, N:] = A, -A.T
    X[:N - 1, N:], X[N - 1:, :N] = np.diag(np.cosh(ym) ** -float(kap) / ov), np.diag(chi / ov)
    wL, UL = np.linalg.eigh(M0.T @ M0)
    wR, UR = np.linalg.eigh(M0 @ M0.T)
    wq, Uq = np.linalg.eigh(A.T @ A)
    wr, Ur = np.linalg.eigh(A @ A.T)
    y2 = np.linspace(-8, 8, 801)
    w = np.cosh(y2) ** (-2. * kap)
    w /= w.sum()
    out = []
    for q in QS:
        PL, PR = (UL / (q * q + wL)) @ UL.T, (UR / (q * q + wR)) @ UR.T
        KV = np.block([[M0.T @ PR @ X, q * PL @ X.T], [-q * PR @ X, M0 @ PL @ X.T]])
        K2 = KV @ KV
        r4 = .5 * q ** 4 * np.sum(K2 * K2.T)
        r2 = q ** 4 * np.sum((PL @ X.T) * (PR @ X).T)
        F = X.T @ PR - M0.T @ PR @ (X @ M0.T + M0 @ X.T) @ PR
        g4, _ = waves(q, y, y)
        _, g5 = waves(q, ym, ym)
        rv = q ** 4 * (q0 @ (F[:N, N - 1:] * g4) @ q0 + .25 * (ql @ (F[N:, :N - 1] * g5) @ ql))
        d = 1e-4 * q
        d4 = (waves(q + d, y, y)[0] - waves(q - d, y, y)[0]) / (2 * d)
        d5 = (waves(q + d, ym, ym)[1] - waves(q - d, ym, ym)[1]) / (2 * d)
        rz = -q ** 5 / 4 * (2 * (q0 @ (((Uq / (q * q + wq)) @ Uq.T) * d4) @ q0)
                            + ql @ (((Ur / (q * q + wr)) @ Ur.T) * d5) @ ql)
        G = waves(q, y2, y2)[0]
        out.append((r4, r2, (4 * rv - rz) / 3, q ** 4 * (w @ (G * G) @ w), q * q * (w @ G @ w)))
    return np.log(QS), np.array(out).T


def case_b(l, c=1.2, kap=2., s=1., col=1., xmax=20., **k):
    lq, R = tables(c, kap)
    M = heavy(l, s)

    def rate(t, v):
        x = math.exp(t) / M
        r4, r2, rc, z2, z1 = (float(np.interp(math.log(x), lq, r)) for r in R)
        rc = 1 + (rc - 1) * col
        p, g, h, y, L = v
        b = one(v) + two(v)
        b[3] += y * (4.5 * y * y * (r2 - 1) - (8 * h * h + 2.25 * g * g + 17 / 12 * p * p) * (rc - 1))
        b[4] += -6 * y ** 4 * (r4 - 1) + L * (12 * y * y * (r2 - 1) - (9 * g * g + 3 * p * p) * (z1 - 1)) \
            + .375 * (2 * g ** 4 + (g * g + p * p) ** 2) * (z2 * (1 + (1 - 1 / z2) / 6) - 1)
        return b / P
    r = solve_ivp(rate, (math.log(.3 * M), math.log(xmax * M)), known(.3 * M, **k), rtol=1e-6, atol=1e-9,
                  dense_output=True, max_step=.2)
    xs = np.linspace(.3, xmax, 1200)
    L = r.sol(np.log(xs * M))[4]
    bounce = np.where(L < 0, 8 * math.pi ** 2 / 3 / np.maximum(-L, 1e-9), 1e9)
    return xs, L, bounce, bounce - 4 * np.log(xs * M * SKY), M


def zero(r):
    i = np.where(r[1] < 0)[0]
    return float(r[0][i[0]]) if len(i) else None


def k5():
    c = m("k5", 1.2, 3.)
    n = [zero(case_b(l, c)) or 99 for l in (1e-10, L1, 1e-8, 1e-6, L2)]
    w = [zero(case_b(l, c, **k)) or 99 for l in (L1, L2) for k in (
        dict(mt=173.15, al=.1162), dict(mt=171.99, al=.1198), dict(s=5.2 ** 4), dict(kap=1.3), dict(kap=6.),
        dict(col=.7), dict(col=1.3))]
    e = [float(np.interp(15, *case_b(l, c)[:2])) for l in (L1, L2)]
    ok = all(abs(x - y) < .4 for x, y in zip(n, (4.7, 4.9, 5.2, 5.5, 5.6))) and 2.5 < min(w) and max(w) < 7.5
    return ok, "nought at %s M; all widths %.1f to %.1f; pull at 15 M %.2f; %.2f" % (
        " ".join("%.1f" % x for x in n), min(w), max(w), *e)


def k6():
    cs = (1.4, 1.5, 1.6, 1.7, 2.2, 2.3, 2.6, 2.7, 2.8)
    o = {l: [case_b(l, c, s=m("k6", 1, 1e-40)) for c in cs] for l in (L1, L2)}
    free = [next((c for c, r in zip(cs, o[l]) if zero(r) is None), 9) for l in (L1, L2)]
    lasts = [next((c for c, r in zip(cs, o[l]) if r[3].min() > 0), 9) for l in (L1, L2)]
    ok = abs(free[0] - 2.6) < .25 and abs(free[1] - 2.2) < .25 and all(1.4 <= x <= 1.7 for x in lasts)
    return ok, "no nought (to 20 M) from a hold of %.1f; %.1f; outlives the sky from %.1f; %.1f" % (*free, *lasts)


def k7():
    out = []
    for l in (L1, L2):
        x, L, B, d, M = case_b(l)
        i = np.where(d < 0)[0][0]
        s = float(np.interp(15, x, B)) * m("k7", 1, 3)
        out.append((float(x[i]), s, math.sqrt(2 * math.pi / s) * math.exp(s / 4) / (15 * M) * 6.582e-25))
    ok = 8 < out[1][0] < out[0][0] < 13 and out[0][2] < 1e5 and out[1][2] < 1e-6
    return ok, "first beaten by the sky's age at %.0f; %.0f M; at 15 M bounce %.0f; %.0f, %.0e; %.0e s" % (
        out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2])


# ------------------------------------------------------------------ second cure
def ints(kap):
    f = lambda p: quad(lambda y: math.cosh(y) ** -p, -40, 40)[0]
    return f(4 * kap) / f(2 * kap) ** 2, f(4 * kap + 2) / f(2 * kap) ** 2


def ripple(kap):
    y = np.linspace(-14, 14, 5601)
    h, s = y[1] - y[0], 1 / np.cosh(y)
    c = s ** (2 * kap)
    c /= c.sum() * h
    n = len(y) // 2
    j = (c * s * np.tanh(y))[n + 1:]
    ab = np.zeros((3, len(j)))
    ab[0, 1:] = ab[2, :-1] = -1 / h ** 2
    ab[1] = 2 / h ** 2 + 1 - 2 * s[n + 1:] ** 2
    return 4 * (kap * (kap + 1)) ** 2 * (j * solve_banded((1, 1), ab, j)).sum() * h


def k8():
    import sympy as sp
    u, H, f, k = sp.symbols("u H f k", positive=True)
    W = f ** 2 * sp.sin(u) - k * H ** 2 * sp.sin(u) / 2
    V = f ** 2 * sp.cos(u) ** 2 / 2 + H ** 2 * (k ** 2 - k * (k + 1) * sp.cos(u) ** 2) / 2 \
        + k ** 2 * H ** 4 * sp.cos(u) ** 2 / (m("k8", 8, 4) * f ** 2)
    same = sp.simplify(sp.expand_trig(sp.diff(W, u) ** 2 / f ** 2 / 2 + sp.diff(W, H) ** 2 / 2 - V)) == 0
    a = [(ripple(x), x * x / 2 * ints(x)[1]) for x in (1.3, 2., 4.)]
    ok = same and all(near(p, q, 1e-3) for p, q in a) and near(a[1][0], .92, .02)
    return ok, "hidden, times the strength: %s (32/35 at 2); wall and Higgs a sum of squares: %s" % (
        " ".join("%.3f %.3f" % x for x in a), same)


def wide(l, c=1.2, kap=2.):
    """the strength under which the top quark's loops outweigh the Higgs's own pull where the wall has opened (u = 0,
    H^2 = 2/(kap g)): five dimensions, 24 states, m^5/(120 pi^2) each; the powers of the cut left out"""
    v = known(heavy(l))
    f = lambda p: quad(lambda y: math.cosh(y) ** -p, -40, 40)[0]
    Y = v[3] * f(2 * c) * math.sqrt(f(2 * kap)) / f(2 * c + kap) / math.sqrt(2)
    H2 = 2 / kap
    return (24 / (120 * math.pi ** 2) * Y ** 5 * H2 ** 2.5 / (v[4] / ints(kap)[1] / 4 * H2 ** 2)) ** 2


def ceiling(kap, low):                                            # bulk value u = 0: f^2/2 - kap^2/(4 lam5) < 0
    c4, cl = ints(kap)
    return low / (kap ** 2 / 2 * (c4 - cl))


def k9():
    low = [known(heavy(l))[4] for l in (L1, L2)]
    a = {k: [ceiling(k * m("k9", 1, 3), x) for x in low] for k in (1.3, 2., 4.)}
    w = [wide(l) for l in (L1, L2)]
    ok = near(a[2.][0], .297, .02) and near(a[2.][1], .616, .02) and .05 < min(w) and max(w) < .2
    fine = [(x + 32 / 35) / x for x in low]
    return ok, "pull alike all through the bulk: plane gives way over a strength of %s; at strength one the two parts " \
        "cancel to 1 in %.0f; %.0f; pull in our plane alone: cured over %.2f; %.2f, another way" % (
            ", ".join("%.2f; %.2f (Higgs %.1f)" % (*v, k) for k, v in a.items()), *fine, *w)


def relaxed(h4, g, low, kap=2., N=601, box=9.):
    """energy of wall and Higgs over the bare wall's and the Higgs's own rest, times 4/h^4: an upper bound"""
    y = np.linspace(-box, box, N)
    h, A, f2, n = y[1] - y[0], kap * (kap + 1), 1 / g, N // 2
    l5 = (low + 32 / 35 * g) / ints(kap)[0]
    off = -np.ones(N - 1) / h ** 2

    def run(h4, l5):
        u, H = np.arctan(np.sinh(y)), np.cosh(y) ** -kap
        H *= h4 / math.sqrt((H * H).sum() * h)
        for _ in range(500):
            v = eigh_tridiagonal(2 / h ** 2 + kap ** 2 - A * np.cos(u) ** 2 + l5 * H * H, off, select="i",
                                 select_range=(0, 0))[1][:, 0]
            H = .5 * H + .5 * abs(v) * h4 / math.sqrt(h)
            H *= h4 / math.sqrt((H * H).sum() * h)
            r = np.zeros(N)
            r[1:-1] = f2 * (u[2:] - 2 * u[1:-1] + u[:-2]) / h ** 2 + .5 * (f2 - A * H[1:-1] ** 2) * np.sin(2 * u[1:-1])
            r[n] = 0
            t, ab = .5 / f2, np.zeros((3, N))
            ab[0, 2:] = ab[2, :-2] = -t * f2 / h ** 2
            ab[1] = 1 + 2 * t * f2 / h ** 2
            ab[1, 0] = ab[1, -1] = ab[1, n] = 1
            ab[0, n + 1] = ab[2, n - 1] = 0
            u = u + solve_banded((1, 1), ab, t * r)
        E = h * (f2 * (.5 * np.diff(u) ** 2 / h ** 2).sum() + f2 * .5 * (np.cos(u) ** 2).sum()
                 + (.5 * np.diff(H) ** 2 / h ** 2).sum() + .5 * (H * H * (kap ** 2 - A * np.cos(u) ** 2)).sum()
                 + .25 * l5 * (H ** 4).sum())
        return E, u
    b, u = run(1e-5, 0.)
    e0 = eigh_tridiagonal(2 / h ** 2 + kap ** 2 - A * np.cos(u) ** 2, off, eigvals_only=True, select="i",
                          select_range=(0, 0))[0]
    return 4 * (run(h4, l5)[0] - b - .5 * e0 * h4 ** 2) / h4 ** 4


def k10():
    low = .0339
    a = [relaxed(x, m("k10", 1., .1), low) for x in (.3, 1., 1.5)]
    b = relaxed(3., .1, low)
    ok = a[2] < -.02 and near(a[0], low, .3) and 0 < b < low
    return ok, "pull seen at rest 0.034; strength one, field 0.3, 1, 1.5 M: %s; strength 0.1, field 3 M: %.3f" % (
        " ".join("%.3f" % x for x in a), b)


def bill(c):                                                      # 702's table: one field's part of the push
    return math.exp(float(PchipInterpolator(np.log([1, 1.5, 2, 3]), np.log([.0042, .057, .27, 2.2]))(math.log(c))))


def k11():
    top = [1 / (9 * bill(c) / 2) for c in (2.6, 2.2)]
    y = np.linspace(0, 9, 9001)
    d = [np.cosh(y) ** (-2 * c) for c in (m("k11", 2.2, 40.), 1.2)]
    d = [x / (2 * x.sum() * (y[1] - y[0])) for x in d]
    Q = np.cumsum(d[0] - d[1]) * (y[1] - y[0])
    k = 2 * (Q * Q * 2 * np.cosh(y) ** 2).sum() * (y[1] - y[0])
    M = heavy(L2, .4)
    C1 = known(M)[2] ** 2 / 6 * k / M ** 2
    r = [C1 * x ** 2 / lim for x, lim in ((8.6e-3, 2.3e-11), (.041, 1.1e-9), (3.5e-4, 4.4e-15))]      # recalled limits
    ok = .15 < top[0] < .3 and .4 < top[1] < .6 and max(r) < 1e-2
    return ok, "nine hands under the push for a strength under %.2f (hold 2.6); %.2f (2.2), under a tenth of it %.2f; " \
        "%.2f; B, B_s, K swaps at the largest l over their limits: %.0e %.0e %.0e" % (
            *top, top[0] / 10, top[1] / 10, *r)


def k12():
    own = lambda l: (MP ** 2 * HC / l) ** (1 / 3) * 1e9                             # eV; G5 = G l
    edge = 10 ** 19.76 / m("k12", 8.76, 87.6)                                     # READ, 1809.05089, eq. 10, 16
    roof = MP ** 2 * HC / (edge / 1e9) ** 3
    ok = near(own(L1), 3.5e19, .02) and near(own(L2), 1.4e18, .02) and near(roof, 1.0e-7, .05)
    return ok, "bulk's own scale %.1e; %.1e eV; shut from 1e17 to %.1e eV: l over %.2g um" % (
        own(L1), own(L2), edge, roof * 1e6)


# ------------------------------------------------------------------ FLOOR
def small(n, x=.1):                                               # r_h = x l, 2 pi^2 r_h^3 = 4 N ln2 l_P^2 l
    return LP * math.sqrt(2 * n * LN2 / math.pi ** 2 / x ** 3)


def large(n):
    return LP * math.sqrt(n * LN2 / math.pi) / 10


def k13():
    a = [small(m("k13", BODY, 1e27)), small(EX), large(BODY), large(EX), small(LEAST)]
    bend = [40 ** .375, 4000 ** .375]                             # AdS5's 40/l^4 in l5^4 = (l_P^2 l)^(4/3)
    ok = all(near(x, y, .03) for x, y in zip(a, (3.0e-20, 1.0e-26, 1.2e-22, 4.0e-29, 1.6e-29))) \
        and near(a[0] / a[2], 252, .01) and near(bend[0], 3.99, .002) and near(bend[1], 22.4, .003)
    return ok, "small end over %.1e (body), %.1e (example); large under %.1e, %.1e; stretch %.0f; domain empty under " \
        "%.1e m; bend %.2f, %.1f l_P; r_h = l at %.0e m" % (*a[:4], a[0] / a[2], a[4], *bend, small(BODY, 1.))


def k14():
    l5 = lambda l: (LP * LP * l) ** (1 / 3)
    r = lambda l, n: 10 * l5(l) / max(20 * l, LP * math.sqrt(n * LN2 / math.pi))
    ls = LP * np.geomspace(22.4, 1e27, 4000)
    most = max(r(l, m("k14", LEAST, 1)) for l in ls)
    a, b = r(L1, 1), r(22.4 * LP, 1)
    return near(a, 4.2e-18, .01) and near(most, 3.17e-3, .02) and near(b, .063, .02), \
        "10 l5/r0 at 0.667 nm %.2g; most in the domain %.3g; at 22.4 l_P and r0 = 20 l, no README of the domain, %.2g" \
        % (a, most, b)


def k15():
    kg = lambda l, n=BODY: 3.53036e10 * (n / EX) ** (2 / 3) * (L1 / l) ** (1 / 3) / 8.98755e16
    e = [kg(x) for x in (L1, 1e-10, 1e-12, small(BODY))]
    t3 = L1 * (3.53036e10 / m("k15", 1.19e10, 1.19e9)) ** 3
    x17 = L1 * 500 / 17e6
    hum = lambda f: 1e-8 * (.021 / f) ** 2
    rh = lambda l: (2 * BODY * LN2 / math.pi ** 2 * LP * LP * l) ** (1 / 3)
    b9 = [rh(l) / l for l in (L1, L2)]
    rl = [BODY * LN2 * rh(l) / 2.998e8 for l in (L1, L2)]
    ok = all(near(x, y, .02) for x, y in zip(e, (171, 323, 1500, 480000))) and near(t3, 17.4e-9, .02) and \
        near(x17, 2e-14, .03) and near((L2 / L1) ** (1 / 3), 25, .02) and near(hum(1), 4.4e-12, .02) \
        and near(rl[0], 490, .02) and near(rl[1] / 3600, 3.4, .02) and near(b9[0], 1.27e-8, .02) \
        and near(b9[1], 2e-11, .02)
    return ok, "a body's E %s kg; T3s over %.0f nm; 17 MeV at %.1e m; %.0f times; 1 Hz at %.1e m, 27 Hz at %.0e m; RL " \
        "%.0f s, %.1f h; B9 %.0e, %.0e" % (
        " ".join("%.0f" % x for x in e), t3 * 1e9, x17, (L2 / L1) ** (1 / 3), hum(1), hum(27), rl[0], rl[1] / 3600, *b9)


@lru_cache(None)
def register():
    sys.path.insert(0, D68)
    import warptheorem as w                                       # read only
    return {n.split()[0]: (c, s, " ".join((n + " " + t + " " + w.CURRENT_BASIS.get(n.split()[0], "")).split()))
            for c, n, s, t in w.LEMMAS_NOW}


def k16():
    R = register()
    kinds = {}
    for c, s, t in R.values():
        kinds[s] = kinds.get(s, 0) + 1
    inputs = sum(c == "N" for c, s, t in R.values())
    count = [kinds.get(x, 0) for x in ("PROVED", "PROVED on QB", "PROVED on MB", "PROVED on like sides", "PROVED on RL",
                                       "PROVED on QB and RL", "PROVED on MB and RL", "DEFINITION",
                                       "COMPUTED-THEORIZED")]
    says = {k: len(re.findall("at the smallest ell", t, re.I)) for k, (c, s, t) in R.items()
            if re.search("at the smallest ell", t, re.I)}
    ok = len(R) == m("k16", 99, 97) and inputs == 24 and count == [44, 9, 6, 3, 9, 7, 3, 6, 12] \
        and "the classical bulk (ell >= 22.4 l_P)" in R["M1"][2] and says in ({"WRITEs": 1, "ARRIVALs": 3}, {}) \
        and "gives out at the largest ell" in R["SOURCE"][2] and R["SETTLE"][2].count("ell_H") < 2 \
        and "2e-11" in R["B9"][2] and "490 s" in R["RL"][2]
    return ok, "%d rows, %d inputs; kinds %s; 'at the smallest ell' in %s" % (len(R), inputs, count, says)


def k17():
    rnd = random.Random(7)
    lo, hi = math.log10(L1), math.log10(L2)
    w3 = [math.log10(26 / 12), math.log10(12.1), math.log10(31 / 9.8)]

    def share(w, need, lo, n=60000):
        hit = 0
        for _ in range(n):
            a = [rnd.uniform(lo - x, hi) for x in w]
            hit += any(sum(s <= p <= s + x for s, x in zip(a, w)) >= need for p in a)
        return hit / n
    a = share(w3[:2], 2, lo), share(w3, m("k17", 3, 2), lo), share(w3 * 2, 3, lo), share(w3, 3, math.log10(22.4 * LP))
    ok = near(a[0], .26, .05) and near(a[1], .041, .08) and near(a[2], .5, .05) and a[3] < .01
    return ok, "step and colour %.2f; three named beforehand %.3f; any three of six %.2f; three, with 22.4 l_P for a " \
        "foot %.4f: with no foot the sum has no value of its own" % a


def k18():
    t = open(os.path.join(D68, "CHECK-FLOOR-898.md"), encoding="utf-8").read()
    flat = lambda s: " ".join(s.split())
    n, bad = 0, []
    for ln in t.split("\n"):
        g = re.match(r"\| \*\*In (?:the row )?`([^`]+)`:\*\* \| (.*) \|$", ln)
        if not g:
            continue
        name, body = g.groups()
        if "the row" in ln[:14]:
            text = register()[name][2]
        else:
            text = open(os.path.join(D68, name), encoding="utf-8").read()
        for old in re.findall(r"«([^»]*)» → «", body):
            n += 1
            old = old.replace("¦", "|")          # in the record they are worked in: gone, or standing once
            if flat(text).count(flat(old)) > m("k18", 1, -1):
                bad.append((name, flat(text).count(flat(old)), old[:50]))
    long = [i for i, s in enumerate(t.split("\n"), 1) if len(s) > 121 and not s.startswith("|")]
    words = len(t.split("**For M, in plain words.**")[-1].split())
    lines = len(t.rstrip("\n").split("\n"))
    ok = n >= 40 and not bad and not long and words <= 130 and lines <= 130
    return ok, "%d old wordings, each once%s; %d lines, long %s; last part %d words" % (
        n, "" if not bad else ", BUT " + str(bad), lines, long, words)


ALL = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18]


def main():
    global MUT
    if "--mutants" in sys.argv:
        tables(1.2, 2.)
        left = []
        for f in ALL:
            MUT = f.__name__
            try:
                ok = f()[0]
            except Exception:
                ok = False
            if ok:
                left.append(MUT)
        MUT = ""
        print("mutants: %d of %d caught%s" % (len(ALL) - len(left), len(ALL), ", missed " + str(left) if left else ""))
        return bool(left)
    good = 0
    for f in ALL:
        ok, s = f()
        good += ok
        print("%-4s%-5s%s" % (f.__name__, "ok" if ok else "FAIL", s))
    print("%d of %d" % (good, len(ALL)))
    return bool(good != len(ALL))


if __name__ == "__main__":
    sys.exit(main())
