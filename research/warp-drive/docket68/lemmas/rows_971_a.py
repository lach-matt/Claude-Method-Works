#!/usr/bin/env python3
"""rows_971_a.py -- item 971, list A: G1 to G3, H1 to H3, O1a to O3g (19 rows).  Own code.
Checks ROWS-971-A.tsv against the register and the two lists, does the sums again that the page calls solid, and every
counter-case.  Units: a face's radius r = 1, c = 1, a clock is r/c, unless said.
python3 rows_971_a.py [--selftest | --mutants | --words]"""
import collections, json, math, os, random, re, sys
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
import numpy as np
from scipy.integrate import quad, solve_ivp

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)
D68 = P68
TSV, PAGE = os.path.join(P68, "ROWS-971-A.tsv"), os.path.join(P68, "ROWS-971-A.md")
ROWS = "G1 G2 G3 H1 H3 H2 H2tu H2txs H2tx O1a O1bs O1cs O1b O1c O2 O3s O3 O3gs O3g".split()
G, C, H, KB = 6.67430e-11, 299792458.0, 6.62607015e-34, 1.380649e-23
HB, L2, PI = H / 2 / math.pi, math.log(2), math.pi
N_EX, N_BODY, TOP = 2742570311524972, 2.5e28, 10.607e-6


def omega(n):                                                        # the size of a round n-sphere of radius 1
    return 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)


# ---- the geometry alone -------------------------------------------------------------------------------------------
def shape(D, r, off=0):
    """f = 1 - 1/r^(D-3): the three bends, the two parts of Einstein's law for empty space, and the squared bend"""
    n, p = D - 2, D - 3 + off
    r = Fr(r); f1, f2 = p / r ** (p + 1), -p * (p + 1) / r ** (p + 2)
    k1, k2, k3 = -f2 / 2, -f1 / (2 * r), (1 / r ** p) / r ** 2
    return k1 + n * k2, 2 * k2 + (n - 1) * k3, 4 * k1 ** 2 + 8 * n * k2 ** 2 + 2 * n * (n - 1) * k3 ** 2


def a01(m=False):
    ok, tops = True, {}
    for D in range(4, 9):
        for r in (1, Fr(3, 2), 5):
            tt, ang, K = shape(D, r, 1 if m else 0)
            ok &= tt == 0 and ang == 0 and K == (D - 1) * (D - 2) ** 2 * (D - 3) / Fr(r) ** (2 * D - 2)
        tops[D] = shape(D, 1)[2]
    return ok and tops[4] == 12 and tops[5] == 72, "empty space in 4 to 8 directions; bend at the face %s, %s" % (
        tops[4], tops[5])


def energy(D, A, g=1.0):                                             # E of the empty round hole with a face of area A
    n = D - 2; r = (A / omega(n)) ** (1 / n)
    return n * omega(n) * r ** (n - 1) / (16 * PI * g)


def a02(m=False):
    """energy by area alone: dE = kappa/(8 pi G) dA with kappa = (D - 3)/2r, and E goes as A^((D-3)/(D-2))"""
    ok = True
    for D in range(4, 9):
        for A in (0.3, 2.0, 40.0):
            n = D - 2; r = (A / omega(n)) ** (1 / n); kap = (D - 3) / (2 * r) * (2 if m else 1)
            d = 1e-6 * A; slope = (energy(D, A + d) - energy(D, A - d)) / (2 * d)
            ok &= abs(slope / (kap / (8 * PI)) - 1) < 1e-7
            ok &= abs(energy(D, 2 * A) / energy(D, A) - 2 ** ((D - 3) / (D - 2))) < 1e-12
    ok &= abs(energy(4, 4 * PI) - 0.5) < 1e-12 and abs(energy(5, 2 * PI ** 2) - 3 * PI / 8) < 1e-12
    return ok, "dE = kappa dA/8 pi G in 4 to 8 directions, no warmth used"


def rivals():
    """same face, more in it: charged, turning, or two holes: energy over the empty round one's"""
    out = {}
    out["4 charge"] = [1 + q for q in (.1, .5, 1.0)]                  # E = (r+ + r-)/2G, face 4 pi r+^2
    out["5 charge"] = [1 + q * q for q in (.1, .5, 1.0)]              # E as r+^2 + r-^2, face as r+^3
    out["4 spin"] = [math.sqrt(2 / (1 + math.sqrt(1 - x * x))) for x in (.1, .6, 1.0)]
    five = []
    for a in (.25, 1.0, 2.0):                                        # mu sqrt(mu - a^2) = 1
        lo, hi = a * a, a * a + 2
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid * math.sqrt(mid - a * a) < 1 else (lo, mid)
        five.append(hi)
    out["5 spin"] = five
    out["halves"] = [2 * (1 / 2) ** (1 / 2), 2 * (1 / 2) ** (2 / 3)]
    return out


def a03(m=False):
    R = rivals()
    if m: R["halves"] = [2 * (1 / 2) ** 1.2] * 2
    return all(x > 1 for v in R.values() for x in v) and abs(R["5 spin"][2] - 4.061) < 2e-3, \
        "halves %.2f and %.2f, charge up to 2, spin 4.06 at a = 2" % tuple(R["halves"])


def tomiddle(D, e=0.0):                                              # own time from the face to the middle
    p = D - 3
    g = lambda s: 2 * s / math.sqrt((1 - s * s) ** -p - 1 + e * e) if 0 < s < 1 else 0.0          # r = 1 - s^2
    return quad(g, 0, 1, limit=400)[0]


def a04(m=False):
    v4, v5 = tomiddle(4), tomiddle(5)
    if m: v5 *= 1.1
    less = all(tomiddle(D, e) < tomiddle(D) for D in (4, 5, 6) for e in (.3, 1, 5))
    return abs(v4 - PI / 2) < 1e-7 and abs(v5 - 1) < 1e-7 and less, "%.4f and %.4f clocks at the most" % (v4, v5)


def a05(m=False):
    """at the face of -f dv^2 + 2 dv dr + r^2 dw^2 a way that light or a body can take has 2 v'r' + r^2 w'^2 = -s^2,
    v' > 0;
    at that of -f du^2 - 2 du dr + ... it has -2 u'r' + r^2 w'^2 = -s^2, u' > 0"""
    rnd = random.Random(5); ok = True
    for _ in range(2000):
        t, w, s = Fr(rnd.randint(1, 99), 7), Fr(rnd.randint(-99, 99), 9), Fr(rnd.randint(-99, 99), 8)
        black, white = -(w * w + s * s) / (2 * t), (w * w + s * s) / (2 * t)
        if m: white = -white
        ok &= black <= 0 <= white
    return ok, "the black face lets nothing out, the white one nothing in"


# ---- the figures of E(N) and r(N) ---------------------------------------------------------------------------------
def big(N): return math.sqrt(N * H * C ** 5 * L2 / (8 * PI ** 2 * G))
def small(N, ell):
    l5 = (HB * G * ell / C ** 3) ** (1 / 3); r = (2 * N * L2 / PI ** 2) ** (1 / 3) * l5
    return 3 * PI * C ** 4 * r * r / (8 * G * ell), r


def a06(m=False):
    lP2 = HB * G / C ** 3; A = 4 * N_EX * L2 * lP2
    e4 = energy(4, A, G) * C ** 4                                    # by the face alone, in four directions
    E, r = small(N_EX, TOP); l53 = lP2 * TOP
    e5 = energy(5, 4 * N_EX * L2 * l53, G * TOP) * C ** 4            # and in five
    if m: e5 *= 1.01
    ok = abs(e4 / big(N_EX) - 1) < 1e-12 and abs(e5 / E - 1) < 1e-12 and abs(big(1) - 459404002.42) < 0.5
    return ok and abs(E / 1.40394e9 - 1) < 1e-4 and abs(r / 1.02198e-20
        - 1) < 1e-4, "%.2f J x root N; %.5e J" % (big(1), E)


# ---- swings of the shape in five directions -----------------------------------------------------------------------
def q_of(kind, l, x):                                                # V = f q/r^2, x = 1/r^2 (Kodama and Ishibashi)
    base = (2 * l + 3) * (2 * l + 1) / 4
    if kind == "tensor": return base + 9 * x / 4
    if kind == "vector": return base - 27 * x / 4
    mm = l * (l + 2) - 3; h = mm + 6 * x
    return (1296 * x ** 3 + 12 * (52 * mm - 12) * x ** 2 + 36 * mm * (mm - 12) * x + 16 * mm ** 3 + 60
        * mm ** 2) / (16 * h * h)


def a07(m=False):
    """no swing stands still: every hill is above nought for l >= 2, and what is smooth at the face grows as r^(l +
    3/2)"""
    ok, low = True, 9e9
    xs = np.linspace(0, 1, 2001)
    for kind in ("tensor", "vector", "scalar"):
        for l in range(2, 8):
            q = q_of(kind, l, xs) - (4 if m else 0); low = min(low, q.min()); ok &= q.min() > 0
            if l > 4: continue
            rhs = lambda r, y, k=kind, L=l: [y[1] / (1 - r ** -2), q_of(k, L, r ** -2) * y[0] / r ** 2]
            e = 1e-6; s = solve_ivp(rhs, (1 + e, 4000), [1, q_of(kind, l, 1) * e], rtol=1e-9, atol=1e-12,
                t_eval=[2000, 4000])
            ok &= s.y[0][0] > 1 and abs(math.log2(s.y[0][1] / s.y[0][0]) - (l + 1.5)) < 2e-3
    return ok, "least hill %.2f; three kinds, l = 2 to 7" % low


def ring(kind, l, n=60):
    """the slowest swing: (x^2(1-x^2) y')' - 2iw(1-2x^2) y' + (4iwx + 4w^2 - q) y = 0 on 0 <= x <= 1, x = 1/r"""
    t = np.cos(PI * np.arange(n + 1) / n); x = (1 + t) / 2
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T; dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(n + 1)); D -= np.diag(D.sum(1))
    p = x * x * (1 - x * x)
    A0 = D @ (p[:, None] * D) - np.diag(q_of(kind, l, x * x))
    A1 = 1j * (-2 * (1 - 2 * x * x)[:, None] * D + np.diag(4 * x)); A2 = 4 * np.eye(n + 1)
    Z, I = np.zeros_like(A0), np.eye(n + 1)
    M = np.block([[Z, I], [-np.linalg.solve(A2, A0), -np.linalg.solve(A2, A1)]])
    w = np.linalg.eigvals(M); w = w[(w.real > .3) & (w.imag < -1e-3)]
    return w[np.argsort(-w.imag)]


def a08(m=False):
    a, b = ring("vector", 2, 50)[0], ring("vector", 2, 70)[0]
    want = 1.134 - 0.328j if not m else 1.25 - 0.328j
    dies = all(ring(k, l, 50)[0].imag < -.1 for k in ("tensor", "vector", "scalar") for l in (2, 3))
    return abs(a - b) < 1e-3 and abs(b - want) < 2e-3 and dies, "%.4f - %.4f i" % (b.real, -b.imag)


def a09(m=False):                                                    # row H3
    lP, ok = math.sqrt(HB * G / C ** 3), True
    for ell in (TOP, 7.43e-6, 1e-12):
        G5 = G * ell; l5 = (HB * G5 / C ** 3) ** (1 / 3) * (1.001 if m else 1)
        ok &= abs((G * HB / lP ** 2) ** (1 / 3) / C - 1) < 1e-12 and abs((G5 * HB / l5 ** 3) ** (1 / 3) / C - 1) < 1e-12
    return ok, "c out of G, h-bar and the least length, both ways"


# ---- the counter-cases: two worlds alike in all that is solid -----------------------------------------------------
def a10(m=False):
    """no further direction, or one a millionth of a millimetre deep"""
    ell = 1e-9 if not m else 1e-4
    seen = 2 * ell ** 2 / (3 * 52e-6 ** 2)
    e4, e5, top = big(N_BODY), small(N_BODY, ell)[0], small(N_BODY, TOP)[0]
    return seen < 1e-9 and e4 / e5 > 1e3, "pull at 52 um off by %.0e; E %.1e or %.1e J (%.1e at the top)" % (seen, e4,
        e5, top)


def a11(m=False):
    """unlike sides: a flat sheet lies at rest between depths l1 and l2, its push 3(1/l1 + 1/l2), our gravity 2
    G5/(l1 + l2)"""
    ok = True
    for l1, l2 in ((Fr(10), Fr(10)), (Fr(12), Fr(8)), (Fr(19), Fr(1))):
        k1, k2 = 1 / l1, 1 / l2; push, mean = 3 * (k1 + k2), (k1 - k2) / 2
        ok &= push * 4 * mean == 6 * (k1 ** 2 - k2 ** 2)             # the sheet's push on its bend = the pressures' gap
        ok &= 2 / (l1 + l2) == Fr(1, 10)                             # one and the same gravity far off
    lean = (Fr(1, 12) - Fr(1, 8)) / 2 if not m else 0
    return ok and lean != 0 and (Fr(1, 10) - Fr(1, 10)) / 2 == 0, "same pull far off; what is loose falls to one side"


def a12(m=False):
    """a hole that keeps bits and one that loses them: two READMEs, stirred, let out piece by piece.  Any few pieces look
    alike in both worlds; all of them together tell the two apart in the first world only"""
    rng = np.random.default_rng(12); n = 10; d = 2 ** n
    U = np.linalg.qr(rng.normal(size=(d, 2)) + 1j * rng.normal(size=(d, 2)))[0].T
    few = [(lambda M: M @ M.conj().T)(u.reshape(4, d // 4)) for u in U]
    apart = np.abs(np.linalg.eigvalsh(few[0] - np.eye(4) / 4)).sum() / 2
    whole = abs(np.vdot(U[0], U[1])) if not m else 1.0
    t = HB * C ** 3 / (8 * PI * G * 3 * 1.98841e30 * KB)
    return apart < .1 and whole < 1e-9 and t < 1e-7, "two pieces of ten differ from plain heat by %.2f; the whole " \
        "tells all; " \
        "three suns glow at %.1e K" % (apart, t)


def a13(m=False):
    """one inside, two clocks.  By its size: each wave turns its phase only, all of it is there at the end, none
    comes back.
    By a constant of gravity's: the falling part runs off a half line, and only the rising one makes it whole"""
    k = np.linspace(1, 3, 41); a = np.exp(-(k - 2) ** 2 / .1); a /= np.linalg.norm(a)
    size = [np.linalg.norm(a * np.exp(1j * 9 / k * (1.7 - Y))) for Y in (1.7, .8, 0.0)]
    n = 200; fall = np.exp(-(np.arange(n) - 60) ** 2 / 200.0); fall /= np.linalg.norm(fall); rise = np.zeros(n)
    alone, both = [], []
    for step in range(121):
        if step in (0, 60, 120): alone.append(float(fall @ fall)); both.append(float(fall @ fall + rise @ rise))
        out = fall[0]; fall = np.r_[fall[1:], 0]; rise = np.r_[0 if m else out, rise[:-1]]
    ok = max(abs(s - 1) for s in size) < 1e-12 and .4 < alone[1] < .6 and alone[2] < 1e-6 and min(both) > 1 - 1e-9
    return ok, "by the size 1, 1, 1 and no turn; by the other clock %.1f, %.1f, %.0e alone and 1 with the " \
        "turn" % tuple(alone)


def a14(m=False):
    """at a far side with gravity g times ours one energy has room for g N; one room has energy g^(-1/2), five:
    g^(-1/3)"""
    ok = True
    for g in (.5, 1.0, 4.0):
        A = 4 * PI; lp2 = 1.0
        same_E = 4 * PI * (g * 1.0) ** 2 / (g * lp2) / A              # r = 2gE; bits as area over the far cells
        same_N = energy(4, A * g, g) / energy(4, A, 1)
        five = energy(5, 2 * PI ** 2 * g, g) / energy(5, 2 * PI ** 2, 1)
        ok &= abs(same_E - g) < 1e-12 and abs(same_N - g ** -.5) < 1e-12 and abs(five - g ** (-1 / 3)) < 1e-12
    if m: ok = same_E == same_N
    return ok, "at half our gravity: room for half the bits, or 1.41 times the energy"


def a15(m=False):
    """a README of N bits in a hole with room for 2N: nothing is broken, and E is another"""
    N, room = 7, 14 if not m else 7
    f = {k: k * 129 % 2 ** room for k in range(2 ** N)}               # one-to-one into the larger room
    return len(set(f.values())) == 2 ** N and 2 ** (2
        / 3) > 1 and room > N, "one-to-one, with 1.59 (four: 1.41) times E(N)"


def pullback(law, e):
    """(A h')' = B h, A = r^2 f T_o, B = 2 (T_o - T_s)/r^2: how strongly lines at rest draw a hole back to our sheet"""
    def T(r):
        x = e / r ** 4
        return {"wave": ((1 + 2 * x) ** .5, (1 + 2 * x) ** -.5), "stiff": (1 + x, 1 - x),
                "slow": (1 + math.log1p(x), 1 + math.log1p(x) - 2 * x / (1 + x))}[law]
    def rhs(r, y):
        o, s = T(r); return [y[1] / ((r * r - 1) * o), 2 * (o - s) / r ** 2 * y[0]]
    d = 1e-7; o, s = T(1)
    y = solve_ivp(rhs, (1 + d, 3e3), [1, 2 * (o - s) * d], rtol=1e-10, atol=1e-14).y[:, -1]
    return y[1] / y[0], T(1)[1]


def a16(m=False):
    laws = ("wave", "stiff", "slow"); sgn = -1 if m else 1
    weak = [sgn * pullback(k, 1e-3)[0] / 1e-3 for k in laws]
    back = all(sgn * pullback(k, e)[0] > 0 for k in laws for e in (.01, .3, 3.0))
    most = pullback("stiff", 3.0)[1] < 0 < pullback("wave", 3.0)[1]
    return back and most and all(abs(w - .8) < .01 for w
        in weak), "4/5 e for three fadings; a most by one, none by another"


def a17(m=False):
    """QB: the mean size stays above nought, the mean of 1/size^8 has no end; by a falling watch the mean size does,
    too"""
    cut = [quad(lambda y: y ** -2 * math.exp(-y * y), c, 6, limit=400)[0] for c in (1e-2, 1e-3, 1e-4)]
    grid = np.linspace(-4, 4, 401); w = np.exp(-grid ** 2 / 2); w /= w.sum(); least = 9
    for t in np.linspace(.8, 1.2, 81):
        te = 1 + .03 * grid; left = np.where(t < te, te ** 2 - t ** 2, 2 * te * (t - te) - (t - te) ** 2)
        least = min(least, float((w * (0 if m else left)).sum()))
    return cut[1] / cut[0] > 9 and cut[2] / cut[
        1] > 9 and least > .01, "mean of the bend: ten times more for each cut; " \
        "least mean size^2 %.3f" % least


def a18(m=False):                                                    # how long a white face lasts with its own glow
    # dE/dt as 1/r^2, E as r^2: one clock's glow = E/(2 life)
    life = 8.57e14 * (1 if not m else 1e3)
    t = math.log(4 * life)
    return abs(t - 35.8) < .1, "%.1f clocks for the example" % t


def a19(m=False):
    """where the white face opens: whatever is done beyond our face, our side's own record is the same"""
    rng = np.random.default_rng(7); d = 6
    psi = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); psi /= np.linalg.norm(psi)
    ours = lambda p: p @ p.conj().T
    seen = []
    for _ in range(3):
        U = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))[0]
        if m: U = U * np.linspace(.5, 1, d)
        seen.append(ours(psi @ U))
    return max(np.abs(s - ours(psi)).max() for s in seen) < 1e-12, "three skies, one record here"


def a20(m=False):
    """nothing lost twice: what the README's twin shares with our glow and with n adds up to 2 S, never to 4 S"""
    rng = np.random.default_rng(3); k = 4
    V = np.linalg.qr(rng.normal(size=(64, k)) + 1j * rng.normal(size=(64, k)))[0].T.reshape(k, 8, 8) / 2  # twin, glow, n
    def S(M):
        p = np.linalg.eigvalsh(M); p = p[p > 1e-14]; return float(-(p * np.log2(p)).sum())
    r = S(np.einsum("abc,dbc->ad", V, V.conj())); g = S(np.einsum("abc,adc->bd", V, V.conj()))
    n = S(np.einsum("abc,abd->cd", V, V.conj()))
    tot = (r + g - n) + (r + n - g)
    if m: tot *= 2
    return abs(r - 2) < 1e-9 and abs(tot - 2
        * r) < 1e-9, "two bits: the two shares add up to %.0f, whole at both would be 8" % tot


def a21(m=False):
    """near the middle: a small hole's inside (line, three round ways) and a wide one's on a bent bulk (line, two,
    depth)"""
    small5, wide = (Fr(-1, 2),) + (Fr(1, 2),) * 3, (Fr(-1, 3), Fr(2, 3), Fr(2, 3), Fr(0))
    if m: wide = small5
    ok = all(sum(p) == 1 and sum(q * q for q in p) == 1 for p in (small5, wide))
    R5 = lambda s: math.sqrt(1 - (1 - s) ** 2)
    grow = math.log(R5(1e-6) / R5(1e-8)) / math.log(100)
    return ok and small5 != wide and abs(grow - .5) < 1e-4, "both solve the law; QB's sum is done for the first alone"


def a22(m=False):
    """how many bits have a face as wide as the narrowest place where our gravity was measured, 52 um"""
    lP2 = HB * G / C ** 3; r = 52e-6 if not m else 52e-9
    N = PI * r * r / (L2 * lP2); far = 52e-6 / small(N_BODY, TOP)[1]
    return N > 1e61 and far > 1e11, "%.1e bits; a body's hole is %.0e times narrower than 52 um at the least" % (N, far)


def a23(m=False):
    """L068 with a02: fed slowly, giving nothing back, each bit costs 4 ln 2 areas at the least; so N bits take E(N)
    or more"""
    rnd = random.Random(23); ok = True; N = 4000
    for D in (4, 5):
        n, best = D - 2, energy(D, 4 * L2 * N)
        for waste in (0, .3, 2.0):
            A = 4 * L2 * 100; E = energy(D, A)
            for _ in range(N - 100):
                d = 4 * L2 * (1 + waste * rnd.random()) * (.5 if m else 1); r = ((A + d / 2) / omega(n)) ** (1 / n)
                E += (D - 3) / (2 * r) * d / (8 * PI); A += d
            ok &= E > best * (1 - 1e-3) and (waste > 0 or abs(E / best - 1) < 2e-3) and (waste == 0 or E > best * 1.01)
    return ok, "E(N) is the least that N bits cost, by heat's second law, in four directions and in five"


def a24(m=False):
    """no magnetic charge anywhere: Maxwell's law is kept with nought for it, and a small hole has nothing that draws
    it back"""
    k = [pullback("wave", e)[0] for e in ((0.0, 1e-6, 1e-4) if not m else (1e-2, 1e-6, 1e-4))]
    return abs(k[0]) < 1e-12 and k[0] < k[1] < k[2], "pull back %.0e with no lines, %.0e and %.0e with a few" % tuple(k)


SUMS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22,
    a23, a24]


# ---- the table against the register and the lists -----------------------------------------------------------------
def table(text=None):
    L = [l.split("\t") for l in (text or open(TSV, encoding="utf8").read()).rstrip("\n").split("\n")]
    return L[0], [dict(zip(L[0], r)) for r in L[1:]], all(len(r) == len(L[0]) for r in L)


def lists():
    rd = lambda n: {l.split("\t")[0]: l.split("\t")[3] for l in open(os.path.join(P68, n.replace('.tsv', '-971.tsv')),
        encoding="utf8").read().split(
        "\n")[1:] if l}
    return rd("STANDS.tsv"), rd("DROPPED.tsv")


def register():
    sys.path.insert(0, D68)
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        import warptheorem as w
    return {n.split()[0]: s for c, n, s, t in w.LEMMAS_NOW}


VERDICTS = ("stands", "stands on open premises", "leans on dropped laws", "a name", "can't tell")
PREM = ("edge", "nothing lost", "wider", "one wave", "like sides", "clock", "nothing stays", "empty inside",
    "one weight",
        "run back", "there", "one way", "own count", "lines")


def t01(rows, reg, st, dr): return [r["row"] for r in rows] == ROWS
def t02(rows, reg, st, dr): return all(reg[r["row"]].lower() == r["status now"].lower() for r in rows)
def t03(rows, reg, st, dr):
    ids = [i for r in rows for i in re.findall(r"L\d{3}", r["solid grounds"])]
    return ids and all(st.get(i) in ("sound", "in print", "derived") for i in ids)
def t04(rows, reg, st, dr):
    ids = [i for r in rows for i in re.findall(r"L\d{3}", r["open premises"])]
    return ids and all(st.get(i, "").startswith("derived with") for i in ids)
def t05(rows, reg, st, dr):
    ids = [i for r in rows for i in re.findall(r"L\d{3}", r["dropped laws"])]
    return ids and all(i in dr for i in ids)
def t06(rows, reg, st, dr):
    for r in rows:
        v, p, d = r["verdict"], r["open premises"] != "none", not r["dropped laws"].startswith("none")
        if v not in VERDICTS or (v == VERDICTS[0] and (p or d)) or (v == VERDICTS[1] and (d or not p)) or (
                v == VERDICTS[2] and not d): return False
        if any(x not in PREM for x in re.findall(r"\[([a-z ]+)\]", r["open premises"])): return False
    return True
def t07(rows, reg, st, dr):
    return all(r["what is left"] and r["gap"] and r["can it be closed"] and re.search(r"\.(py|md):\d+",
        r["source"]) for r in rows)
def t08(rows, reg, st, dr):                                          # each source is there, at a line that exists
    for r in rows:
        for f, n in re.findall(r"([\w./-]+\.(?:py|md)):(\d+)", r["source"]):
            p = os.path.join(D68, f)
            if not os.path.exists(p) or int(n) > len(open(p, encoding="utf8").read().split("\n")): return False
    return True
def t09(rows, reg, st, dr):                                          # every sum named in the table is one of ours
    names = {f.__name__ for f in SUMS}; used = set(re.findall(r"\ba\d\d\b",
        " ".join(" ".join(r.values()) for r in rows)))
    return used and used <= names


CHECKS = [t01, t02, t03, t04, t05, t06, t07, t08, t09]


def counts(rows=None):
    rows = rows or table()[1]
    return collections.Counter(r["verdict"] for r in rows)


def onwhat(rows, key):                                               # rows by premise or by dropped law
    out = collections.defaultdict(list)
    for r in rows:
        for x in (re.findall(r"\[([a-z ]+)\]", r["open premises"]) if key == "p" else re.findall(r"L\d{3}",
            r["dropped laws"])):
            if r["row"] not in out[x] and not (key == "d"
                and r["dropped laws"].startswith("none")): out[x].append(r["row"])
    return {k: v for k, v in out.items() if v}


def selftest(only=None):
    bad = 0
    for f in SUMS:
        ok, say = f(); bad += not ok; print("%s %s  %s" % ("ok  " if ok else "FAIL", f.__name__, say))
    rows = table(); reg, (st, dr) = register(), lists(); bad += not rows[2]
    for f in CHECKS:
        ok = bool(f(rows[1], reg, st, dr)); bad += not ok; print("ok  " if ok else "FAIL", f.__name__)
    print(dict(counts(rows[1])))
    return bad


def mutants():
    left = [f.__name__ for f in SUMS if f(True)[0]]
    reg, (st, dr) = register(), lists(); txt = open(TSV, encoding="utf8").read(); h, rows, _ = table(txt)
    def broke(f, change):
        import copy
        R = copy.deepcopy(rows); change(R); return not f(R, reg, st, dr)
    M = [(t01, lambda R: R.pop()), (t02, lambda R: R[0].update({"status now": "OPEN"})),
         (t03, lambda R: R[0].update({"solid grounds": "L088"})), (t04,
             lambda R: R[0].update({"open premises": "L226"})),
         (t05, lambda R: R[0].update({"dropped laws": "L004"})), (t06,
             lambda R: R[1].update({"open premises": "[edge]"})),
         (t07, lambda R: R[3].update({"gap": ""})), (t08, lambda R: R[3].update({"source": "lemmas/gmid.py:99999"})),
         (t09, lambda R: R[3].update({"gap": "a99"}))]
    left += [f.__name__ for f, c in M if not broke(f, c)]
    print("%d broken copies, %d missed %s" % (len(SUMS) + len(M), len(left), left)); return len(left)


def words():
    p = open(PAGE, encoding="utf8").read(); L = p.split("\n"); c = counts(); bad = 0
    rows = table()[1]; P, D = onwhat(rows, "p"), onwhat(rows, "d")
    say = {"stands": "**%d stand** on solid ground alone" % c[VERDICTS[0]],
           "open": "**%d stand on open premises**" % c[VERDICTS[1]],
               "lean": "**%d lean on dropped laws**" % c[VERDICTS[2]],
           "E4": "%.1e J" % big(N_BODY), "E5": "%.1e J" % small(N_BODY, TOP)[0], "root": "459,404,002.42",
           "halves": "%.2f" % rivals()["halves"][1], "ring": "1.134 − 0.328 i", "glow": "%.0e K" % (HB * C ** 3 / (
               8 * PI * G * 3 * 1.98841e30 * KB)), "face": "35.8",
                   "seen": "%.0e bits" % (PI * 52e-6 ** 2 / (L2 * HB * G / C ** 3)),
                       "off": "%.1e" % (2 * 1e-18 / (3 * 52e-6 ** 2))}
    for k in ("wider", "edge", "clock", "like sides", "there", "lines"):
        say["p " + k] = "[%s] %d" % (k, len(P[k]))
    for k in ("L088", "L114", "L189", "L034", "L186"): say[k] = "%s %d" % (k, len(D[k]))
    for k, s in say.items():
        s = s.replace("e+", "e").replace("e-0", "e-"); ok = s in p; bad += not ok; print("ok  " if ok else "MISSING",
            k, "|", s)
    long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    plain = p.split("**For M, in plain words.**")[-1].split()
    print("lines", len(L), "too long", long, "plain words",
        len(plain)); bad += len(L) > 111 or bool(long) or len(plain) > 150
    bad += "No second reader yet." not in L[1]
    # what is left stands word for word on the page, if quoted
    for r in rows:
        for q in re.findall(r"«[^»]+»", r["what is left"]):
            if q not in p.replace("\n", " "): bad += 1; print("NOT ON PAGE", r["row"], q[:80])
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(1 if (mutants() if "--mutants" in a else words() if "--words" in a else selftest()) else 0)
