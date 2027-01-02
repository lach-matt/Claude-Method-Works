#!/usr/bin/env python3
"""hollow_1042.py -- can magnetic lines rest two planes near each other?  Page: HOLLOW-1042.md.  Own code; nothing of the
record's scripts is imported.  numpy, scipy, sympy; one thread; each run under a minute.

Units unless said: the hole's radius r = 1, light's pace 1 (a beat is 1), s = half a plane's push = 1, L = l/r.
The bulk's push on each half plane: 2 s/l for each m^3 (one need N).  Pairs: l = 0.667 nm, an example; 10.607 um.
exact:    h01 h02 h03 h04 h05 h06 (still metric), h08, h12
computed: h02's grid, h07 (a sky that shuts), h09 (run in time), h13
estimate: h09 (strength of a plane), h10, h11, h13
READ:     r, l, E, quickest write 0.12 us; ms (CANSHARE-1030), widest gap 2.5 r (MIDHOLD-994), 0.5 r to 2 r (there),
          hollow of our lines 3 pi/5 b^4 (CHECK-FARADAY-1038, k02), flash road's 2.1 to 6.6 beats and N^(4/3) (WAYOUT-1000),
          wedge 15 to 38 s r^2 (NEAR-938), push 3e-19; 1e-13 needs (MATCH-938), 7e-15; 3e-9 s (CHECK-GAP-769)
Run: --selftest, --mutants, --words, --lean (the proofs, and five false copies), --table; nothing: the first three.
"""
import csv
import math
import os
import re
import sys
import time

for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import linprog, minimize

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(os.path.dirname(HERE), "HOLLOW-1042.md")
REC = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
PI, G, C = math.pi, 6.6743e-11, 299792458.0
ELL, R = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
L = [e / r for e, r in zip(ELL, R)]
BEAT = [r / C for r in R]
S = [3 * C**4 / (8 * PI * G * e * e) for e in ELL]
NEED = [2 * s / e for s, e in zip(S, ELL)]
E = [PI**2 * v for v in L]                       # the README's energy, s r^3
NBITS = 2.5e28
GAP = 1.6
QUICK = (0.12e-6, 0.12e-3)
OUT = {}


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.1e"):
    return "; ".join((f % x).replace("e-0", "e-").replace("e+0", "e").replace("e+", "e") for x in v)


def round2(v):
    return "; ".join("{:,.0f}".format(float("%.1e" % x)) for x in v)


def put(k, v, f="%.0e"):
    OUT[k] = v if isinstance(v, str) else two(v if isinstance(v, (list, tuple)) else [v], f)
    return OUT[k]


# ------------------------------------------------------------------ 1. who can rest in still lines
def h01(m=0):
    """source-free still fields in 3 and 4 directions: box(F^2) = 2 sum (dF)^2, never under nought"""
    rng = np.random.default_rng(1)
    ok = True
    for n in (3, 4):
        x = sp.symbols("x0:%d" % n)
        for _ in range(3):
            # a harmonic polynomial of order 3: random cubic less what box leaves
            V = 0
            for _ in range(4):
                a = [sp.Integer(int(v)) for v in rng.integers(-3, 4, n)]
                b = [sp.Integer(int(v)) for v in rng.integers(-3, 4, n)]
                aa, bb, ab = sum(u * u for u in a), sum(u * u for u in b), sum(u * v for u, v in zip(a, b))
                f, g = sum(u * v for u, v in zip(a, x)), sum(u * v for u, v in zip(b, x))
                rr = sum(v * v for v in x)
                # trace-free cubic f f g
                V += f * f * g - rr * (aa * g + 2 * ab * f) / sp.Integer(n + 2)
            assert sp.expand(sum(sp.diff(V, v, 2) for v in x)) == 0
            B = [sp.diff(V, v) for v in x]
            B2 = sum(b * b for b in B)
            lhs = sp.expand(sum(sp.diff(B2, v, 2) for v in x))
            rhs = sp.expand((2 if m != 1 else 1) * sum(sp.diff(b, v)**2 for b in B for v in x))
            ok &= sp.expand(lhs - rhs) == 0
    return ok, "box(F^2) = 2 sum(dF)^2 in three and four directions: what lines draw has no least point, what shuns them can"


def h02(m=0):
    """an endless flat plane at height y between still sources: lines kept to it weigh; one wave number at a time"""
    rng = np.random.default_rng(2)
    worst = [1e9, -1e9]
    for _ in range(300):
        k, a, b = rng.uniform(0.2, 3), rng.normal(), rng.normal()
        f = lambda y: a * math.exp(k * y) + b * math.exp(-k * y)
        d = 1e-3
        y = rng.uniform(-1, 1)
        curv = (f(y + d)**2 - 2 * f(y)**2 + f(y - d)**2) / d / d
        scale = k * k * (a * a * math.exp(2 * k * y) + b * b * math.exp(-2 * k * y))
        worst = [min(worst[0], curv / scale), max(worst[1], curv / scale)]
    sign = 1 if m != 2 else -1                            # a shunner's energy goes with + the square, a drawn plane's with -
    ok = sign * worst[0] > 3.99 and near(worst[0], 4, 1e-2)
    return ok, "a plane that shuns lines: energy's second slope is always over nought (least %.2f of its own scale), so where "\
        "nothing pushes it rests; a plane that lines draw never" % worst[0]


def h03(m=0):
    """a plane with a light term of its own (length lam) for a light of the bulk; a source at height h; grid against law"""
    res = []
    for lam, k, h in ((2.0, 1.0, 1.0), (0.3, 2.0, 0.6), (50.0, 0.7, 1.3)):
        n, top = 24001, 12.0
        y = np.linspace(-top, top, n)
        d = y[1] - y[0]
        i0, ih = n // 2, int(round((h + top) / d))
        main = np.full(n, 2 / d / d + k * k)
        main[i0] += lam * k * k / d
        main[0] = main[-1] = 1 / d / d + k * k / 2 + k / d
        rhs = np.zeros(n)
        rhs[ih] = 1 / d
        from scipy.linalg import solve_banded
        ab = np.zeros((3, n))
        ab[1], ab[0, 1:], ab[2, :-1] = main, -1 / d / d, -1 / d / d
        phi = solve_banded((1, 1), ab, rhs)
        j = (i0 + ih) // 2
        slope = (phi[j + 1] - phi[j - 1]) / 2 / d
        pull = (slope**2 - (k * phi[j])**2) / 2           # charges: lines across pull, lines along push
        law = 0.5 * (lam * k / (2 + lam * k)) * math.exp(-2 * k * (ih - i0) * d)
        res.append((pull, law if m != 3 else -law))
    ok = all(near(a, b, 2e-3) and a > 0 for a, b in res)
    return ok, "for a light of the bulk a plane with a light term of its own draws charges and pushes magnets away, equally "\
        "hard: share lam k/(2 + lam k) of the mirror image (grid %s, law %s)" % (
            ", ".join("%.4f" % a for a, _ in res), ", ".join("%.4f" % abs(b) for _, b in res))


def h04(m=0):
    """what lies on a plane: how its energy goes with depth, a the shrinking of lengths there"""
    a, B, En, rho = sp.symbols("a B E rho", positive=True)
    h = sp.diag(-a**2, a**2, a**2, a**2)
    hi = h.inv()
    F = sp.zeros(4)
    F[1, 2], F[2, 1], F[0, 3], F[3, 0] = B, -B, En, -En
    F2 = sum(hi[i, i] * hi[j, j] * F[i, j]**2 for i in range(4) for j in range(4))
    root = a**4
    light = sp.simplify(root * F2 / 4)
    if m == 4:
        light = light * a
    ok = sp.simplify(sp.diff(light, a)) == 0 and sp.diff(root, a) != 0
    # the same by the stress: energy less the three pushes along
    eta = sp.diag(-1, 1, 1, 1)
    T = sp.zeros(4)
    f2 = sum(eta[i, i] * eta[j, j] * F[i, j]**2 for i in range(4) for j in range(4))
    for i in range(4):
        for j in range(4):
            T[i, j] = sum(eta[q, q] * F[i, q] * F[j, q] for q in range(4)) - eta[i, j] * f2 / 4
    tr = sp.simplify(sum(eta[i, i] * T[i, i] for i in range(4)))
    ok &= tr == 0
    return ok, "lines that lie on a plane weigh in depth their energy less their three pushes = %s: nought, still or moving, "\
        "however dense" % tr


# ------------------------------------------------------------------ 2. lines in the strip
def stress(F):
    """F: 5x5 (t,1,2,3,y), flat: weight, push along (mean of three), push across"""
    eta = np.diag([-1.0, 1, 1, 1, 1])
    f2 = np.einsum("ab,ac,bd,cd", F, eta, eta, F)
    T = np.einsum("ac,bd,cd->ab", F, F, eta) - eta * f2 / 4
    return T[0, 0], (T[1, 1] + T[2, 2] + T[3, 3]) / 3, T[4, 4]


def patterns():
    out = {}
    for name, (i, j) in dict(across=(0, 4), flat=(1, 2), along=(1, 4), elong=(0, 1)).items():
        F = np.zeros((5, 5))
        F[i, j], F[j, i] = 1, -1
        r, p, y = stress(F)
        out[name] = (y / r, (r + p) / r)
    return out


def h05(m=0):
    """four patterns; the least that is unlike at every speed for one need of pull; can it be nought?"""
    P = patterns()
    names = list(P)
    want = dict(across=(-1, 2), flat=(-1, 4 / 3), along=(1, 2 / 3), elong=(1, 4 / 3))
    ok = all(near(P[q][0], want[q][0], 1e-9) and near(P[q][1], want[q][1], 1e-9) for q in names)
    w = [P[q][1] if m != 5 else P[q][1] - 4 / 3 for q in names]
    lp = linprog(w, A_eq=[[-P[q][0] for q in names]], b_eq=[1.0], bounds=[(0, None)] * 4)
    if lp.status != 0:
        return False, "no least amount"
    ok &= near(lp.fun, 4 / 3, 1e-6)
    rng = np.random.default_rng(5)                         # any pattern at all
    low = 9
    for _ in range(4000):
        A = rng.normal(size=(5, 5)) * np.exp(rng.normal(size=(5, 5)) * 1.5)
        r, p, y = stress(A - A.T)
        low = min(low, (r + p) / r)
        if y < 0:
            ok &= (r + p) / -y > 4 / 3 - 1e-9
    ok &= low > 2 / 3 - 1e-9
    return ok, "push across and (weight + push along), by weight: lines across %s, lines along pressed in %s, and so on; "\
        "for one need of pull the second is never under %.4f" % (
            "%.0f, %.0f" % P["across"], "%.0f, %.3f" % P["along"], lp.fun)


def h06(m=0):
    """still bulk, flat even planes: n a^3 (n'/n - a'/a) climbs by kappa^2 (weight + push along); from Einstein's tensor"""
    y = sp.symbols("y")
    n, a = sp.Function("n")(y), sp.Function("a")(y)
    t, x1, x2, x3 = sp.symbols("t x1 x2 x3")
    X = (t, x1, x2, x3, y)
    g = sp.diag(-n**2, a**2, a**2, a**2, 1)
    gi = g.inv()
    Gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(5)) / 2
             for k in range(5)] for j in range(5)] for i in range(5)]

    def ric(j, k):
        return sum(sp.diff(Gam[i][j][k], X[i]) - sp.diff(Gam[i][j][i], X[k]) + sum(
            Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(5)) for i in range(5))
    diff = gi[0, 0] * ric(0, 0) - gi[1, 1] * ric(1, 1)     # = -kappa^2 (weight + push)
    climb = sp.diff(n * a**3 * (sp.diff(n, y) / n - sp.diff(a, y) / a), y) / (n * a**3)
    if m == 6:
        climb = -climb
    ok = sp.simplify(diff + climb) == 0
    # both outer sides empty and ending at a face or nowhere: the climb starts at or over nought, ends at or under it
    mu, z = sp.symbols("mu z", positive=True)
    f = 1 / z**2 - mu * z**2                               # the bulk's own warm shape: n^2 = f, a = 1/z
    val = sp.simplify((sp.sqrt(f) * z**-3) * (sp.diff(sp.log(sp.sqrt(f) * z), z)) * z * z * sp.sqrt(f))
    c = sp.simplify(val)
    ok &= sp.simplify(c + 2 * mu) == 0
    return ok, "exact: from the left end to the right end the same number climbs by all (weight + push); empty ends give over "\
        "nought on the left and under nought on the right (+2mu, %s). So any lines, and no still sky" % c


def shut(D, l, kind):
    """a sky with one need of pull from lines, set off at rest: seconds till it has shut"""
    p = dict(across=6, threads=3)[kind]
    f = lambda q: 2 * q / math.sqrt((1 - q * q)**-p - 1) / (1 - q * q)    # A = 1 - q^2
    return quad(f, 0, 1, limit=400)[0] * math.sqrt(l**3 / 2 / D) / C


def h07(m=0):
    """how long: lines that fill the strip, all over, at rest to begin with"""
    D = [GAP * r for r in R]
    if m == 7:
        D = [d * 1e4 for d in D]
    ac = [shut(d, l, "across") for d, l in zip(D, ELL)]
    th = [shut(d, l, "threads") for d, l in zip(D, ELL)]
    ok = all(near(a, PI / 6 * math.sqrt(l**3 / 2 / (GAP * r)) / C, 1e-4) for a, l, r in zip(ac, ELL, R))
    ok &= all(near(a, PI / 3 * math.sqrt(l**3 / 2 / (GAP * r)) / C, 1e-4) for a, l, r in zip(th, ELL, R))
    # from rest by another road: dH/dt = -3 w D c^2/l^3; the record's 7e-15; 3e-9 s was for 3.71 radii
    rate = [1 / math.sqrt(6 * 3.71 * r / l**3) / C for r, l in zip(R, ELL)]
    ok &= 0.3 < rate[0] / 7e-15 < 1.5 and 0.3 < rate[1] / 3e-9 < 1.5
    put("shut_across", ac), put("shut_threads", th, "%.1e")
    short = [q / t for q, t in zip(QUICK, th)]
    put("shut_short", short)
    put("alike", [l**3 / (3 * d * (C * q)**2) for l, d, q in zip(ELL, [GAP * r for r in R], QUICK)])
    ok &= all(3e-19 < float(v) for v in [OUT["alike"].split("; ")[0]])
    ok &= float(OUT["alike"].split("; ")[1]) > 1e-13
    return ok, "such a sky has shut after %s s (lines across), %s s (threads); the quickest write is %s times as long; what "\
        "fills the strip has to be alike at every speed to %s of a need" % (
            OUT["shut_across"], OUT["shut_threads"], OUT["shut_short"], OUT["alike"])


def h08(m=0):
    """gap and sidewise shift: the bulk's push, a pull by lines or threads across, a push by lines pressed in along"""
    need, pull, fl = 1.0, 1.7, 0.9                         # per m^3, in needs; flux^2/2 in needs r^2
    U = lambda v: -need * v[0] + pull * math.hypot(v[0], v[1]) + (fl / v[0] if m != 8 else -fl / v[0])
    best = minimize(U, [1.0, 0.3], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-14, maxiter=4000)).x
    want = math.sqrt(fl / (pull - need))
    d = 1e-4
    cD = (U([want + d, 0]) - 2 * U([want, 0]) + U([want - d, 0])) / d / d
    cx = (U([want, d]) - 2 * U([want, 0]) + U([want, -d])) / d / d
    ok = near(best[0], want, 1e-4) and abs(best[1]) < 1e-4 and near(cD, 2 * fl / want**3, 1e-3) and near(cx, pull / want, 1e-3)
    # even lines and no marks: no sidewise slope at all; pull alone: a slope all the way
    return ok, "pull %.1f needs, push %.1f: a least point at %.3f r, steady in the gap (%.2f) and sidewise (%.2f) if the "\
        "threads are fast at both ends" % (pull, fl, want, cD, cx)


# ------------------------------------------------------------------ 3. what a hold costs, and how long it lasts
def h09(m=0):
    """what it takes to keep one spot still for T beats: pull F(T) = 4 pi s R (2/3) T^2/L on a ball R, run in time"""
    v, Rb, d, n = 900.0, 2.0, 0.02, 4500
    q = d * np.arange(1, n + 1)
    vol = 4 / 3 * PI * Rb**3
    u, w, t, dt = 0 * q, 0 * q, 0.0, 0.5 * d
    amp = 4 * PI * Rb * 2 / 3 / v * (1 if m != 9 else 0.5)
    far = []
    while t < 30:
        ball = np.where(q < Rb, amp * t * t / vol, 0)
        a = np.empty(n)
        a[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / d / d + (2 / v - ball[1:-1]) * q[1:-1]
        a[0] = (u[1] - 2 * u[0]) / d / d + (2 / v - ball[0]) * q[0]
        a[-1] = 2 / v * q[-1]
        w += dt * a
        u = u + dt * w
        t += dt
    centre, free = u[0] / q[0], t * t / v
    ok = abs(centre) < 0.12 * free
    # a plane bears a pull of 4 pi s R^2 on a ball R at the most: so R = T^2/L, and a pull weighs pull x gap or more
    T = [(E[i] * L[i]**2 / (4 * PI * GAP))**0.25 for i in (0, 1)]
    ok &= all(4 * PI * (x * x / l)**2 * GAP / e < 1.0001 for x, l, e in zip(T, L, E)) and all(x < l for x, l in zip(T, L))
    put("E_beats", T), put("E_s", [x * b for x, b in zip(T, BEAT)])
    put("E_short", [q0 / b / x for q0, b, x in zip(QUICK, BEAT, T)])
    Dm = [GAP * r for r in R]
    full = [nd * d0 * 4 / 3 * PI * (C * q0)**3 / (e * s * r**3) for nd, d0, q0, e, s, r in zip(NEED, Dm, QUICK, E, S, R)]
    put("full_E", full)
    return ok, "a pull that grows as the square of the time keeps the spot (left: %.3f, free: %.2f). All of E as pull keeps it "\
        "for %s beats, %s s; the quickest write is %s times as long and would take %s E" % (
            centre, free, OUT["E_beats"], OUT["E_s"], OUT["E_short"], OUT["full_E"])


def h10(m=0):
    """left to themselves: gap = D0 + 2 T^2/L; any hole; the flash road"""
    top = 2.5
    free = [[math.sqrt((top - d0) * l / 2) for l in L] for d0 in (1.2, 0.5)]
    ok = near(math.sqrt(0.8 * L[0] / 2), 5.6e3, 0.02) and near(math.sqrt(0.8 * L[1] / 2), 1.4e5, 0.02)     # NEAR-938's own
    big = NBITS**(1 / 9)
    L2 = [l / big for l in L] if m != 10 else [l / big**3 for l in L]
    fl = [[math.sqrt((top - d0) * l / 2) for l in L2] for d0 in (1.2, 0.5)]
    grow = [2 * 30.0**2 / l for l in L2]                   # thirty beats in the larger hole
    ok &= all(v > 30 for q in fl for v in q) and max(grow) < 0.05
    put("free_lo", round2(free[0])), put("free_hi", round2(free[1])), put("flash_lo", round2(fl[0])), put("flash_hi", round2(fl[1])), put("grow30", grow)
    put("big", big, "%.0f"), put("bigE", big**2, "%.0e")
    put("free_s", [x * b for x, b in zip(free[1], BEAT)])
    return ok, "unheld they stay on the hole %s beats (from 1.2 r), %s (from 0.5). In the flash road's hole, %s times as wide, "\
        "%s to %s of its own beats; in 30 the gap grows by %s of its radius" % (
            OUT["free_lo"], OUT["free_hi"], OUT["big"], OUT["flash_lo"], OUT["flash_hi"], OUT["grow30"])


def h11(m=0):
    """how alike must gravity be at so near a place; how far off is half of it; can n's lines catch a falling hole?"""
    unlike = [1 - math.exp(-2 * 2.5 / l) for l in L]
    half = [math.log(2) / 2 * l if m != 11 else 2.0 for l in L]
    put("unlike", unlike, "%.0e"), put("half", half, "%.0e")
    hill = 3 * PI / 5                                      # height of the hollow our lines make, over b^4, whole push x r^3
    drop = hill / (PI**2 / 2)                              # a fall through D radii gives pi^2/2 x D in the same unit
    far = [(math.e - 1) * PI**2 / 2 * l / hill for l in L]
    put("drop", drop, "%.2f"), put("far", far, "%.0e")
    ok = near(drop, 0.382, 2e-3) and min(half) > 1e7 and max(unlike) < 1e-7
    return ok, "within 2.5 r gravity is ours to %s; half of ours lies %s r off. n's own lines at b = 1 catch the hole only "\
        "from a fall of %s r; from one fold off they are %s times too weak" % (
            OUT["unlike"], OUT["half"], OUT["drop"], OUT["far"])


def h12(m=0):
    """the register: does any row or any premise ask that the two planes lie near each other?"""
    rows = list(csv.reader(open(os.path.join(REC, "ROWS-998.tsv"), encoding="utf-8"), delimiter="\t"))[1:]
    prem = list(csv.reader(open(os.path.join(REC, "PREMISES-998.tsv"), encoding="utf-8"), delimiter="\t"))[1:]
    if m == 12:
        rows = rows + [["FAKE", "n's plane lies near ours while the README leaves.", "", "", "", "", "", "", ""]]
    pat = re.compile(r"two planes|both planes|planes? (?:lies?|rests?|is|are)[^.]{0,30}(?:near|beside|apart)|near ours|beside "
                     r"ours|(?:gap|distance) between[^.]{0,20}plane|planes? (?:near|apart)", re.I)
    hits = [(r[0], x.group(0)) for r in rows for j in (1, 2) for x in pat.finditer(r[j])]
    hits += [(r[0], x.group(0)) for r in prem for x in pat.finditer(r[1])]
    st = open(os.path.join(REC, "STATEMENT-998.md"), encoding="utf-8").read()
    aside = len(re.findall(r"one hole that our plane and n's both drain alike", re.sub(r"\s+", " ", st)))
    inst = sum(1 for p in prem if p[3] == "yes")
    world = [p for p in prem if p[0] == "WORLD"][0]
    ok = [h[0] for h in hits] == ["PAIRS"] and len(rows) == 100 and inst == (14 if any(p[0] == "SIDES" and p[3] == "no" for p in prem) else 15) and aside == 1
    ok &= "empty near it" in world[1] and world[2].startswith("12:") and "empty near it" in re.sub(r"[\s>]+", " ", st)
    return ok, "%d rows, %d premises (%d in the statement): none asks for two planes near each other; one aside under the "\
        "statement does, and PAIRS counts nought pairs for that aside (%s). WORLD, under 12 rows, has in and out empty near "\
        "the hole" % (len(rows), len(prem), inst, hits)


def h13(m=0):
    """the one place where magnetic lines can keep a gap: a wedge between two halves that are one plane elsewhere"""
    lo, hi = (15.0, 2.0), (38.0, 3.0)
    en = [[F * GAP / e for e in E] for F in (lo[0], hi[0])]
    b = [math.sqrt(2 * F * GAP / (4 / 3 * PI * 2.5**3) / 2) for F in (15.0, 38.0)]     # whole push = 2 s; weight b^2/2
    # still shape: half planes apart by 2 x 0.8 at the hole, closing as 1/distance
    F = [4 * PI * (0.8 if m != 13 else 0.08) * q for q in (1.5, 3.8)]
    ok = near(F[0], 15, 0.02) and near(F[1], 38, 0.02) and 0.5 < b[0] < b[1] < 1.41
    put("wedge_lo", en[0]), put("wedge_hi", en[1], "%.0e"), put("wedge_b", "%.1f to %.1f" % tuple(b))
    return ok, "a push of 15 to 38 s r^2 across %.1f r weighs %s to %s E: lines as dense as b = %s" % (
        GAP, OUT["wedge_lo"], OUT["wedge_hi"], OUT["wedge_b"])


def h14(m=0):
    """a magnet or a charge at the middle between two like planes; which way does each plane go? sum over the images"""
    def force(R1, kind):
        # one wave number k=1, planes at 0 and D, source in the middle: amplitude on each side by all images
        D, k = 1.0, 1.0
        q = R1 * math.exp(-k * D)
        up = math.exp(-k * D / 2) / (1 + q)                # field that reaches a plane, in units of 1/2k, images summed
        # stress just inside the plane: coming wave up, thrown-back wave -R1 up
        return (1 if kind == "charge" else -1) * 2 * R1 * up * up
    ch = [force(x, "charge") for x in (0.1, 0.5, 1.0)]
    mg = [force(x, "magnet") for x in (0.1, 0.5, 1.0)]
    if m == 14:
        mg = [-x for x in mg]
    # by a direct sum for the field between two planes, 2x2, in place of the images
    def direct(R1):
        D, e = 1.0, math.exp(-0.5)
        M = np.array([[1, R1 * math.exp(-D)], [R1 * math.exp(-D), 1]])
        a, b = np.linalg.solve(M, [e, e])                  # waves that come onto the lower and the upper plane
        return 2 * R1 * a * a
    # one light whose strength runs thin between the planes: two sheets joined by a weak tie g, which grows as they near
    en = lambda g, k=1.0: 0.5 * np.linalg.inv(np.array([[k * k + g, -g], [-g, k * k + g]]))[0, 0]
    thin = all(en(g * 1.01) < en(g) for g in (1e-3, 0.1, 1, 30))          # charges: less energy when nearer, so a pull
    ok = thin and all(x > 0 for x in ch) and all(x < 0 for x in mg) and all(near(direct(x), c, 1e-9) for x, c in zip((0.1, 0.5, 1.0), ch))
    return ok, "a charge between two such planes draws both in, a magnet between them pushes both out (%s; %s)" % (
        ", ".join("%.3f" % x for x in ch), ", ".join("%.3f" % x for x in mg))


CHECKS = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14]


def selftest(say=True):
    good = True
    for f in CHECKS:
        t = time.time()
        ok, s = f()
        good &= ok
        if say:
            print("%s %s %4.1fs  %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t, s))
    if say:
        print("selftest:", "all %d pass" % len(CHECKS) if good else "FAILED")
    return good


def mutants():
    caught = 0
    for i, f in enumerate(CHECKS, 1):
        try:
            ok, _ = f(i)
        except (AssertionError, ValueError, ZeroDivisionError, FloatingPointError) as e:
            ok = False
        caught += not ok
        if ok:
            print("NOT caught:", f.__name__)
    print("mutants: %d of %d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


FALSE = [("(law : a + b + c = -q)", "(law : a + b + c = q)"), ("2 * c + 4 * d = 0) : N = 0", "2 * c + 4 * d = 4) : N = 0"),
         ("4 * N ≤", "5 * N ≤"), ("(r : right ≤ 0)", "(r : right ≤ 1)"), ("(h : D < D') :\n    f < e", "(h : D' < D) :\n    f < e")]


def lean():
    import subprocess
    import tempfile
    exe, src = "/root/sci/bin/lean/lean", os.path.join(HERE, "Hollow1042.lean")
    t = open(src, encoding="utf-8").read()
    good = subprocess.run([exe, src], capture_output=True, text=True, timeout=55)
    n = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(FALSE):
            assert t.count(a) == 1, a
            f = os.path.join(d, "F%d.lean" % i)
            open(f, "w", encoding="utf-8").write(t.replace(a, b))
            n += subprocess.run([exe, f], capture_output=True, text=True, timeout=55).returncode != 0
    print("lean: %s; %d of %d false copies refused" % ("clean" if good.returncode == 0 else good.stdout, n, len(FALSE)))
    return good.returncode == 0 and n == len(FALSE)


def words():
    selftest(False)
    t = open(PAGE, encoding="utf-8").read()
    lines = t.split("\n")
    lines = lines[:-1] if lines and lines[-1] == "" else lines
    bad = ["line %d: %d" % (i, len(x)) for i, x in enumerate(lines, 1) if len(x) > 121 and not x.startswith("|")]
    if sum(not x.startswith("|") for x in lines) > 110:          # tables excepted (the common brief)
        bad.append("%d lines" % len(lines))
    for k in ("shut_across", "shut_threads", "shut_short", "alike", "E_beats", "E_short", "full_E", "flash_lo", "flash_hi",
              "unlike", "half", "drop", "far", "wedge_lo", "wedge_hi", "wedge_b", "free_lo", "free_hi", "bigE", "E_s"):
        if OUT[k] not in re.sub(r"\s+", " ", t):
            bad.append("%s = %s isn't on the page" % (k, OUT[k]))
    last = t.split("**For M, in plain words.**")[-1]
    if len(last.split()) > 130 or "?" in last:
        bad.append("last paragraph: %d words" % len(last.split()))
    print("words: %d lines; the changes of words have been carried or wait for M; %s" % (len(lines), "good" if not bad else "; ".join(bad)))
    return not bad


if __name__ == "__main__":
    arg = sys.argv[1:] or ["--selftest", "--mutants", "--words"]
    res = []
    if "--selftest" in arg:
        res.append(selftest())
    if "--mutants" in arg:
        res.append(mutants())
    if "--lean" in arg:
        res.append(lean())
    if "--words" in arg:
        res.append(words())
    if "--table" in arg:
        selftest(False)
        for k, v in OUT.items():
            print(k, "\t", v)
    sys.exit(0 if all(res) else 1)
