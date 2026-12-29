#!/usr/bin/env python3
"""CHECK-WITNESS-949 (item 949): second reader of WITNESS-949.md.  Own code, nothing taken from witness_949.py.
exact:     k01 to k04, k06 to k08, k10 to k13;   computed, tried: k05, k09 (rooms), k14;   estimate: k11 (m), k15 to k18
READ:      the README's hole: r, E, clock, lines and lanes (SHARE-873, CHECK-EDGE-850); N; 3e-13; 2e-4 and R/3
(MATCH-938, STEP-943);
           13 years; 7 hours (HOLES-948).
Shape:     Om = 1 + sum |x_i| (one reach = 1), lengths dx/Om; every sum takes one arrangement, held fixed for the sum.
Closed here: how a side finds, picks or reads its partner; what couples the sides; what could send the stream to one
place.
Run: --selftest | --mutants | --words | --lint PAGE | --quotes PAGE | --lean FILE"""
import itertools
import math
import os
import random
import re
import subprocess
import sys
import time
from fractions import Fraction as Fr

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
DOC = os.path.dirname(HERE[:-1]) + "/"
HB, C, GEV = 1.054571817e-34, 299792458.0, 1.602176634e-10
N, S = 2.5e28, 2.5e28 * math.log(2)
R_H, E_H, CLK = (8.5e-18, 2.1e-16), (1.5e19, 6.1e17), (2.8e-26, 7.1e-25)
# outward, on one plane (CHECK-EDGE-850, 0.3 and 1)
LANES = ((8 * 1e9, 8 * 1.9e9), (5 * 3.8e7, 5 * 7.6e7))
WRITE, OUT = (.27e-6, .28e-3), (5e18, 2e20)                                              # s; clocks
KS = (2, 4, 8, 27)
two = lambda q, f="%.1g": "; ".join(f % x for x in q)
near = lambda a, b, tol=.03: abs(a - b) <= tol * abs(b)
acosh = lambda c: np.arccosh(np.maximum(c, 1.))
OM = lambda x: 1 + sum(x)


def solve(A, b):
    """exact: one solution of a square system, or None"""
    n = len(A)
    M = [list(map(Fr, r)) + [Fr(v)] for r, v in zip(A, b)]
    for i in range(n):
        p = next((j for j in range(i, n) if M[j][i]), None)
        if p is None:
            return None
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for j in range(n):
            if j != i and M[j][i]:
                M[j] = [v - M[j][i] * w for v, w in zip(M[j], M[i])]
    return [r[-1] for r in M]


# ------------------------------------------------------------------------------- 1. marks
def k01(bad=False):
    """the place out of its lengths, step by step, any number of ways, steps and bends: with q = |x-m|^2/(Om Om'),
    A_i = (T_i q_i - q_0)/2t_i,
    1/Om = (1 + sum g A)/(1 + sum g t/2), x_i = Om (t_i/(2 Om) - A_i).  One answer, so one place"""
    rnd, ok = random.Random(9), True
    f = lambda: Fr(rnd.randint(1, 50), rnd.randint(1, 50))
    for D in (1, 2, 3, 5, 7) * 8:
        t, g, x = ([f() for _ in range(D)] for _ in range(3))
        om = 1 + sum(a * b for a, b in zip(g, x))
        T = [1 + a * b for a, b in zip(g, t)]
        q0 = sum(v * v for v in x) / om
        q = [sum((v - (t[i] if i == j else 0)) ** 2 for j, v in enumerate(x)) / (om * T[i]) for i in range(D)]
        A = [(T[i] * q[i] - q0) / (2 * t[i]) for i in range(D)]
        u = (1 + sum(a * b for a, b in zip(g, A))) / (1 + sum(a * b for a, b in zip(g, t)) / (2 if not bad else 1))
        ok &= [(t[i] * u / 2 - A[i]) / u for i in range(D)] == x and u * om == 1
    return ok, {}


def arc(p, q, g, n=400):
    """the shortest way in one room: part of a circle that stands upright on Om = 0"""
    p, q, g = (np.asarray(v, float) for v in (p, q, g))
    G = g / math.sqrt(g @ g); hp, hq = (1 + g @ p) / math.sqrt(g @ g), (1 + g @ q) / math.sqrt(g @ g)
    a, b = p - hp * G, q - hq * G                                                        # feet on Om = 0
    e = (b - a); L = math.sqrt(e @ e); e = e / L
    c = (L * L + hq * hq - hp * hp) / (2 * L); r = math.hypot(c, hp)                     # centre c along e from a
    th = np.linspace(math.atan2(hp, -c), math.atan2(hq, L - c), n)
    return a + np.outer(c + r * np.cos(th), e) + np.outer(r * np.sin(th), G)


def k02(bad=False):
    """shortest ways in a room never leave it (they bow away from Om = 0); between the four marks they never pass a
    next wall either;
    from the corner (1,1,0) to the mark (1,0,0) they do"""
    rng, g = np.random.default_rng(2), np.ones(3)
    room = min(arc(rng.exponential(2, 3), rng.exponential(2, 3), g).min() for _ in range(300))
    top = {}
    for s in (.3, 1.582, 20.):
        e = np.eye(3) * s
        top[s] = max(arc(e[0], v, g).max() / s for v in (e[1], [1e-9, 0, 0]))
    s = 1.582
    out = arc([s, s, 0], [s, 0, 0], g).max() / s
    return room > -1e-9 and max(top.values()) < 1 + 1e-9 and (out > 1.01) == (not bad), dict(room=room, top=top, out=out)


def k03(bad=False):
    """that way in lengths, R = 0.15: by the plain formula; behind the next wall, where the bend is three times as
    steep along it"""
    s = .15 ** -.5 - 1
    way = lambda slopes: math.acosh(1 + sum(v * v for v in slopes) * s * s / (2 * (1 + s) * (1 + 2
        * s))) / math.sqrt(sum(v * v for v in slopes))
    a, b = way((1, 1, 1)), way((3, 1, 1) if not bad else (1, 1, 1))
    return b < a and near(a, .469, .002) and near(b, .441, .002), dict(plain=a, behind=b, less=1 - b / a)


def k04(bad=False):
    """fours of corners.  A straight sheet A|x|^2 + B.x + C = 0 has 2A = g.B.  With p_i = t_i (A t_i + B_i) a corner
    says q.p + C = 0:
    four corners not in one plane give p = 0, C = 0, so B = -A t, 2A = -A g.t, A = 0.  Four in one plane (a
    rectangle) always have a sheet"""
    rnd, n, flat = random.Random(4), 0, 0
    K = list(itertools.product((0, 1), repeat=3))
    for F in itertools.combinations(K, 4):
        none = solve([list(q) + [1] for q in F], [0] * 4) is not None
        n += none
        # show one sheet through them, any t and g
        if not none:
            t, g = [Fr(rnd.randint(1, 30), 7) for _ in range(3)], [Fr(rnd.randint(1, 30), 7) for _ in range(3)]
            p = next(p for p in itertools.product((-1, 0, 1), repeat=4) if any(p) and all(sum(a * b for a, b in zip(q,
                p)) + p[3] == 0 for q in F))
            # sheets: A(|x|^2 - t.x) + lam (p/t . x + p4) = 0, B = lam p/t - A t;  2A + A g.t = lam sum g p/t
            c = sum(g[i] * p[i] / t[i] for i in range(3)); lam = Fr(1); A = lam * c / (2 + sum(a * b for a,
                b in zip(g, t)))
            B = [lam * p[i] / t[i] - A * t[i] for i in range(3)]
            on = all(A * sum((q[i] * t[i]) ** 2 for i in range(3)) + sum(B[i] * q[i] * t[i] for i in range(3)) + lam
                * p[3] == 0 for q in F)
            flat += on and 2 * A == sum(a * b for a, b in zip(g, B))
    return (n, flat) == ((58, 12) if not bad else (64, 6)), dict(fix=n, flat=flat)


def through(x, i, t):
    """from spots x (folded; they lie beyond wall i) to the mark t on way i: the least over where the wall is crossed"""
    j = [a for a in range(3) if a != i]; c, b = x[:, j], x[:, i]; W = 1 + x.sum(1)

    def f(p):
        V = 1 + np.abs(p).sum(1)
        return acosh(1 + 3 * (b * b + ((c - np.abs(p)) ** 2).sum(1)) / (2 * W * V)) + acosh(1 + 3 * (t * t + (p
            * p).sum(1)) / (2 * V * (1 + t)))
    p = c * (t / (t + b))[:, None]; best = f(p); h = .3 * (c.max(1) + b + t)
    for _ in range(110):
        up = np.zeros(len(x), bool)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
            q = np.abs(p + h[:, None] * np.array(d, float)); v = f(q); k = v < best - 1e-16
            p[k] = q[k]; best[k] = v[k]; up |= k
        h = np.where(up, h, h * .6)
    return best / math.sqrt(3)


def lengths(x, t, drop=False):
    a = np.abs(x); W = 1 + a.sum(1); out = [acosh(1 + 3 * (a * a).sum(1) / (2 * W)) / math.sqrt(3)]
    for i in range(3 if not drop else 2):
        e = np.zeros(3); e[i] = t
        v = acosh(1 + 3 * ((a - e) ** 2).sum(1) / (2 * W * (1 + t))) / math.sqrt(3); k = x[:, i] < 0
        v[k] = through(a[k], i, t); out.append(v)
    return np.stack(out, 1)


def k05(bad=False):
    """all eight rooms, own cloud of spots: pairs that are nearest in lengths; the least of (lengths apart)/(spots
    apart in log measure)"""
    from scipy.spatial import cKDTree
    rng, out = np.random.default_rng(5), {}
    for t in (.35, 1.582, 3.85, 19.):
        u = rng.uniform(-1, 1, (9000, 3)) * math.log(9.); x = np.sign(u) * np.expm1(abs(u))
        L = lengths(x, t, bad); d, i = cKDTree(L).query(L, k=5)
        out[t] = float((d[:, 1:] / np.linalg.norm(u[:, None] - u[i[:, 1:]], axis=2)).min())
    return min(out.values()) > .004, dict(out=out)


def k06(bad=False):
    """gravity's strength with us and two marks: one place in a room, but the mirror spot behind the third wall has
    the same strength and lengths;
    the fourth mark tells the two apart"""
    s = 1.582; x = np.array([[.4, .7, .9]]); y = x * [1, 1, -1]
    a, b = lengths(x, s)[0], lengths(y, s)[0]
    return np.allclose(a[:3],
        b[:3]) and (b[3] - a[3] > .1) == (not bad) and abs(x).sum() == abs(y).sum(), dict(apart=float(b[3] - a[3]))


def k07(bad=False):
    """the lens between our plane and the marks' straight sheet: 3 t^2/(8 l (1 + 3t/2)) thick, a = 12 grains (4e-25;
    1e-23 m), R = 0.15"""
    t = .15 ** -.5 - 1
    v = [3 * (t * a) ** 2 / ((8 if not bad else 1) * l * (1 + 1.5 * t)) for a, l in ((4e-25, .667e-9), (1e-23,
        10.607e-6))]
    return near(v[0], 6.7e-41) and near(v[1], 2.6e-42), dict(v=v)


def k08(bad=False):
    """lengths among the marks: 0.89 to us, 0.80 between two, the same at a quarter, never over arcosh(4)/root 3"""
    d = lambda c: math.acosh(1 + 3 * c) / math.sqrt(3)
    s = lambda R: R ** -.5 - 1
    us, pair = (lambda R: d(s(R) ** 2 / (2 * (1 + s(R))))), (lambda R: d(s(R) ** 2 / (1 + s(R)) ** (2 if not bad
        else 1)))
    return near(us(.15), .89, .006) and near(pair(.15), .80, .006) and near(us(.25), pair(.25),
        1e-12) and near(pair(1e-14), math.acosh(4) / math.sqrt(3), 1e-6), \
        dict(us=us(.15), pair=pair(.15), most=math.acosh(4) / math.sqrt(3))


def k09(bad=False):
    """places that lengths from marks without names can't tell apart, by the moves that swap the walls (and, for 27,
    their sides)"""
    out = {}
    for k, P, signs in ((4, [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)], (1,)), (8, list(itertools.product((0, 1),
        repeat=3)), (1,)),
                        (27, list(itertools.product((-1, 0, 1), repeat=3)), (1, -1) if not bad else (1,))):
        orb = lambda p: {tuple(f[i] * p[s[i]] for i in range(3)) for s in itertools.permutations(range(3)) for f
            in itertools.product(signs, repeat=3)}
        out[k] = sum(math.log2(len(orb(p))) for p in P) / k
    return near(out[4], 1.189, .001) and near(out[8], 1.189, .001) and near(out[27], 3.057, .001), dict(out=out)


# ------------------------------------------------------------------------------- 2. the witness
def ent(p):
    p = np.asarray(p, float); p = p[p > 1e-13]
    return float(-(p * np.log2(p)).sum())


def S_of(psi, keep):
    n = psi.ndim; m = np.moveaxis(psi, keep, range(len(keep)))
    return ent(np.linalg.svd(m.reshape(int(np.prod([psi.shape[a] for a in keep])), -1), compute_uv=False) ** 2)


def k10(bad=False):
    """a record of where, copied off for good.  (i) where is no part of the list: the record has nothing of it, the
    share stays whole.
    (ii) where IS log2 k of the list's own bits: just log2 k go.  By hand never more: the look can only raise the
    places' disorder,
    and the record holds log2 k at most"""
    k, d = 4, 2
    # partner; place; what lies there; record
    a = np.zeros((d, k, d, k)); b = np.zeros((k * d, k, d, k))
    for j in range(k):
        for v in range(d):
            a[v, j, v, j if not bad else 2 * (j // 2) + v] = 1 / math.sqrt(k * d)
            b[j * d + v, j, v, j] = 1 / math.sqrt(k * d)
    use = lambda p: S_of(p, [1, 2]) - S_of(p, [0, 1, 2])
    common = S_of(a, [0]) + S_of(a, [3]) - S_of(a, [0, 3])
    return abs(common) < 1e-9 and near(use(b), math.log2(k * d) - 2, 1e-9), dict(whole=use(a), of=math.log2(d),
        inside=use(b), of2=math.log2(k * d))


def k11(bad=False):
    """in pieces, whole, and the plain law between them: E leaves in m quanta, each its own way.  All into n: k^-m;
    all into one and the same: k^(1-m)"""
    m = []
    for r, E in zip(R_H, E_H):
        T = HB * C / (2 * math.pi * r); m.append(E / (math.pi ** 2 / (12 * math.log(2)) * T))
    small = sum(1 for w in itertools.product(range(3), repeat=5) if len(set(w)) == 1) / 3 ** 5
    lg = {k: [-x * math.log10(k) for x in m] for k in KS}
    return near(small, 3.0 ** (1 - (5 if not bad else 4)), 1e-12) and all(1e28 < x < 3e28 for x in m), dict(m=m, lg=lg)


def k12(bad=False):
    """the write that keeps the size, from one lane's law (it carries pi T/6 of disorder and pi T^2/12 of energy a
    second): own road.
    k places with our lanes: the stream is root k times as warm as the hole, glow root k/3 of E and root k of N,
    share with n 1 - root k/2"""
    out = {}
    for k in (1,) + KS:
        # hole's warmth 1, lanes 1: what comes in is what glows out
        Tin = math.sqrt(k)
        time_ = 1 / (math.pi / 6 * Tin)                                                  # until the list (1) is in
        gE, gN = k * math.pi / 12 * time_ / 1.5, k * math.pi / 6 * time_                 # E = 1.5 T S for this hole
        out[k] = (gE, gN, max(0., (1 + 1 - min(gN, 2)) / 2) if not bad else 1 - gN)
    return near(out[2][0], .47, .01) and near(out[2][1], 2 ** .5, 1e-9) and near(out[2][2], 1 - 2 ** -.5,
        1e-9) and out[4][2] < 1e-12 and near(out[8][0], .94, .01), dict(out=out)


def k13(bad=False):
    """for n's k-th to be N: the hole; but the usable part with no word back is 2/k - 1 of any list however long:
    nought.  Short code's room"""
    out = {k: (k ** (1 / 3), k ** (2 / 3), max(0., 2 / k - 1), 1 / k) for k in KS + (330, 53000)}
    sp = 1 - 1.4 / 2.5
    return near(out[8][0], 2, 1e-9) and near(out[53000][1], 1411,
        .01) and max(v[2] for v in out.values()) == 0 and near(sp / (2 if not bad else 1), .22, 1e-9), dict(out=out)


# ------------------------------------------------------------------------------- 3. lines or none
FERMI = lambda x: 1 / (np.exp(np.minimum(x, 500)) + 1)
BOSE = lambda x: 1 / np.expm1(np.minimum(x, 500))
_t = lambda y, x: float(((y[1:] + y[:-1]) / 2 * np.diff(x)).sum())
X = np.linspace(1e-4, 45, 6000)
ONE = _t(X ** 3 * BOSE(X), X)


def kinds(T, root=1., free=None):
    """what a thin sheet's kinds carry off at warmth T, one light state = 1 (rays; rest energies in GeV, read root
    times ours)"""
    f = lambda m, st: _t(X ** 3 * st(np.sqrt(X * X + (root * m / T) ** 2)), X) / ONE
    v = 2 + 6 * f(0, FERMI) + sum(4 * f(m, FERMI) for m in (5.11e-4, .1057, 1.777)) + 9 * f(85, BOSE) + f(125, BOSE)
    if free if free is not None else T > .155 * root:
        return v + 16 + 12 * sum(f(m, FERMI) for m in (.002, .005, .093, 1.27, 4.18, 172.7))
    return v + 3 * f(.138, BOSE) + 4 * f(.495, BOSE) + f(.548, BOSE) + 12 * f(.78, BOSE) + 8 * f(.939, FERMI)


def k14(bad=False):
    """no lines of its own through the hole: what such a place gets in a quick write, of E.  Along lines: the first
    quantum.  Without: the first"""
    out = []
    for r, E, c, L, w in zip(R_H, E_H, CLK, LANES, WRITE):
        T = HB * C / (2 * math.pi * r) / GEV
        g = kinds(T)
        pw = 4 * math.pi * (2 * r) ** 2 * math.pi ** 2 / 120 * (T * GEV) ** 4 / (HB ** 3 * C ** 2) * g
        if bad:                                                                          # as many lanes there as here
            pw += L[0] * math.pi * (T * GEV) ** 2 / (12 * HB)
        # quanta a second in one lane, both charges
        lane = 2 * T * GEV * math.log(2) / (2 * math.pi * HB)
        out.append((T, g, pw * w / E, [1 / (lane * q * c) for q in L], T * GEV * 4.5 / (pw * c), E / pw / 2 / c))
    return all(1e-10 < o[2] < 1e-7 for o in out) and out[0][3][0] < 1e-7 and 2 < out[0][4] < 5 and near(out[0][5],
        7.9e27, .2), dict(out=out)


def k15(bad=False):
    """what our dark energy leaves open: a copy's room may differ by 3e-13; 2e-4 and a step takes R/3 of it: so R by
    9e-13; 6e-4, at 0.15 a 6e-12; 4e-3 part"""
    v = [3 * q / (.15 if not bad else 1) for q in (3e-13, 2e-4)]
    return near(v[0], 6e-12) and near(v[1], 4e-3), dict(v=v)


def k16(bad=False):
    """with rest energies: a sky of R = 0.15 against ours at the README hole's warmths; the step where quarks come
    free"""
    r = math.sqrt(.15) if not bad else 1.
    out = [kinds(T, r) / kinds(T) for T in (3.7, .147)]
    return near(out[0], 1.02, .02) and near(out[1], 3.4, .12), dict(out=out, step=kinds(.155, 1, True) / kinds(.155,
        1, False))


def ladder(places, step=4.9):
    """(warmth here in MeV, how many, times the pace, years before the end, hours): places[n] of them n steps off;
    alone 155 MeV is 13 y; 7 h"""
    s = .15 ** -.5 - 1; T = [155 / (1 + n * s) for n in range(4)]
    seq = [(T[n], places[n]) for n in (3, 2, 1, 0) if places[n]]
    c, out, cnt = float(sum(places)), [], []
    for w, m in seq:
        new = c + m * (step - 1); out.append([w, m, new / c]); c = new; cnt.append(c)
    q = [(155 / w) ** 4 for w, _ in seq] + [0]
    for i in range(len(seq)):
        left = sum((q[j] - q[j + 1]) * step / cnt[j] for j in range(i, len(seq)))
        out[i] += [13 * left, 7 * left]
    return out


def jump(places, pions=False, n=1):
    """times the pace at the step of the places n walls' steps off, all kinds of all skies counted at that warmth"""
    s = .15 ** -.5 - 1; om = [1 + j * s for j in range(4)]; T = .155 / om[n]
    had = sum(m * _t(X ** 3 * BOSE(np.sqrt(X * X + (e / .155) ** 2)), X) / ONE for m, e in ((4, .495), (1, .548), (12,
        .78))) + \
        8 * _t(X ** 3 * FERMI(np.sqrt(X * X + (.939 / .155) ** 2)), X) / ONE
    tot = lambda on: sum(places[j] * (kinds(T, 1 / om[j],
        j > n or (j == n and on)) - (had if pions and j == n and not on else 0)) for j in range(4) if places[j])
    return tot(True) / tot(False)


def k17(bad=False):
    """jumps in the pace for R = 0.15 and 3, 7, 26 further places.  With the record's 4.9 for one sky the page's
    figures come out; but that is the
    whole rise from 50 MeV to 1 GeV.  At the step itself one sky gives 3.2 to 3.7, and three further ones 2.7 to 3.1"""
    P = {3: (1, 3, 0, 0), 7: (1, 3, 3, 1), 26: (1, 6, 12, 8)}
    out = {k: ladder(p) for k, p in P.items()}
    own = {k: ["%.1f to %.1f" % (jump(p, False, n), jump(p, True, n)) for n in (3, 2, 1) if p[n]] for k, p in P.items()}
    at = [jump(P[3], q) if not bad else 3.9 for q in (False, True)]
    return near(out[3][0][2], 3.9) and [round(v[2], 1) for v in out[7][:3]] == [1.5, 2.0, 1.5] and [round(v[2],
        1) for v in out[26][:3]] == [2.2, 1.8, 1.2] \
        and [round(v[0]) for v in out[7][:3]] == [27, 37, 60] and near(kinds(1., 1, True) / kinds(.05, 1, False), 5.1,
            .06) and 2.6 < at[0] < at[1] < 3.2, dict(out=out, own=own)


def k18(bad=False):
    """what far weight could tell of a length at all: (step/distance)^2, a micrometre off; a dying hole's rows"""
    far = [(.95 * a / 1e-6) ** 2 for a in ((4e-25, 1e-23) if not bad else (1e-6, 1e-6))]
    rows_ = {k: (15 * k ** -.25, 1.35 * k ** -.25, 100 / k, k ** .5) for k in (1, 4, 8, 27)}
    return max(far) < 1e-33 and near(rows_[27][0], 6.6, .01) and near(rows_[8][3], 2.83, .01), dict(far=far, rows=rows_)


CHECKS = [globals()["k%02d" % i] for i in range(1, 19)]


def words():
    v = {f.__name__: f()[1] for f in CHECKS}
    print("a room holds its ways:", "%.0e" % v["k02"]["room"], "; between marks, farthest over a step:", {k: round(q,
        3) for k, q in v["k02"]["top"].items()}, "; corner to mark %.2f" % v["k02"]["out"])
    print(
        "corner (1,1,0) to mark (1,0,0): plain %(plain).3f, behind the next wall %(behind).3f, less by " \
        "%(less).2f" % v["k03"])
    print("fours that fix, that don't:", v["k04"]["fix"], v["k04"]["flat"], "| rooms, least ratio:", {k: round(q,
        3) for k, q in v["k05"]["out"].items()})
    print("strength and three marks: mirror spot alike; the fourth mark's length differs by %.2f" % v["k06"]["apart"],
        "| lens", two(v["k07"]["v"], "%.2g"), "m")
    print("marks: us %(us).2f, two %(pair).2f, never over %(most).2f" % v["k08"], "| not told, bits:", {k: round(q,
        2) for k, q in v["k09"]["out"].items()})
    print("record of where: usable %.2f of %.0f bits; where inside the list %.2f of %.0f" % tuple(v["k10"][k] for k
        in ("whole", "of", "inside", "of2")))
    print("quanta in E:", two(v["k11"]["m"], "%.1e"), "; log10 of the chance that all go to n:", {k: two(q,
        "%.1e") for k, q in v["k11"]["lg"].items()})
    print("write: glow of E, of N, share with n:", {k: "%.2f %.2f %.2f" % q for k, q in v["k12"]["out"].items()})
    print("k: hole, energy, usable, part:", {k: "%.2f %.4g %.0f %.2g" % q for k, q in v["k13"]["out"].items()})
    for o in v["k14"]["out"]:
        print("no lines: T %.2f GeV, kinds %.0f, of E in a quick write %.1e; first quantum, clocks: along lines %s, "
              "without %.1f; life %.1e clocks" % (o[0], o[1], o[2], two(o[3], "%.1e"), o[4], o[5]))
    print("R unlike by", two(v["k15"]["v"]), "| weaker sky takes", two(v["k16"]["out"], "%.2f"), "times ours; quarks' "
        "step %.1f" % v["k16"]["step"])
    print("jumps (MeV, places, times, years; hours before the end):",
        {k: ["%.0f %d %.1f %.3g; %.3g" % tuple(q) for q in L] for k, L in v["k17"]["out"].items()})
    print("at the step itself:", v["k17"]["own"], "; one sky from 50 MeV to 1 GeV: %.1f" % (kinds(1., 1,
        True) / kinds(.05, 1, False)))
    print("lengths in far weight, 1 um off:", two(v["k18"]["far"]), "| dying hole:",
        {k: "%.2g %.2g %.3g %.2g" % q for k, q in v["k18"]["rows"].items()})


def lint(path):
    L = open(path, encoding="utf8").read().rstrip("\n").split("\n"); bad = 0
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); bad += 1
        if re.search(r"(?i)brought near|moved from afar|\bdial\b|bulk (is )?(at rest|still|static|quiet|motionless)", l):
            print("word:", i); bad += 1
    n = len(" ".join(L).split("**For M, in plain words.**")[-1].split())
    print(len(L), "lines;", n, "words for M;", bad, "faults")
    return not bad and len(L) <= 130 and n <= 130


def quotes(path):
    """seated: each new text stands once in the page it names (rulings are never edited: a note there says it; the
    head line apart)"""
    ok, t, n = True, open(path, encoding="utf8").read(), 0
    flat = lambda s: " ".join(re.sub(r"\n> ?", "\n", s).split())
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", t, re.M):
        if name.startswith("M-RULINGS"):
            continue
        body = flat(open(DOC + name, encoding="utf8").read())
        for old, new in re.findall(r"«(.*?)» → «(.*?)»(?= ·|$)", cell):
            c = body.count(flat(new.replace("¦", "|"))); n += 1
            if c != 1:
                print("%s: %d times: %s" % (name, c, new[:90])); ok = False
    print(n, "new texts,", "each stands once" if ok else "NOT ALL")
    return ok


def lean(path):
    """the file is accepted, every broken copy in it refused"""
    exe = "/root/sci/bin/lean/lean"; src = open(path, encoding="utf8").read()
    run = lambda s: subprocess.run([exe, "-j1", "--stdin"], input=s, capture_output=True, text=True,
        timeout=55).returncode
    head = src[:src.index("/-- **Any four")]; bad = re.findall(r"--BAD (.*?)--END", src, re.S)
    good, ref = run(src) == 0, sum(run(head + b + "\nend CheckWitness949\n") != 0 for b in bad)
    print("file", "accepted" if good else "REFUSED", "; broken copies refused: %d of %d" % (ref, len(bad)))
    return good and ref == len(bad) > 0


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        words(); return 0
    if a[0] in ("--lint", "--quotes", "--lean"):
        f, d = {"--lint": (lint, "CHECK-WITNESS-949.md"), "--quotes": (quotes, "CHECK-WITNESS-949.md"),
            "--lean": (lean, "CheckWitness949.lean")}[a[0]]
        return 0 if f(a[1] if len(a) > 1 else (HERE if d.endswith(".lean") else DOC) + d) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, ZeroDivisionError, StopIteration):
                got = True
            print("broken copy of", f.__name__, "caught" if got else "MISSED")
        else:
            got = bool(f()[0]); print("ok  " if got else "FAIL", f.__name__, " ".join(f.__doc__.split())[:140])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
