#!/usr/bin/env python3
"""check_769.py -- the second reader's sums on the neck (LACK-769), the bubble (LEAK-767) and two proofs (DIMS-767).

Own code from the laws; nothing of the read pages is imported.  hbar = c = 1; the neck's radius a = 1 and the sheet's
push (tension) = 1 in the neck's sums; b: the lines' field over the plane's own scale (they weigh b^2/2 by Maxwell).
  exact: K1's bill law, K3, K4, K5, K8's bound, K9's count and price law, K11, K13, K14, K15.
  computed: K1, K2 (second variation of sheet and lines from the embedding, by sympy), K7, K8, K12, K15's curvature.
  estimate: K3's energy set free, K6, K10, K16.   read: l, r_h, a write in clocks (record); 0.64 (hep-ph/0312335).
  assumed: thin round sheets; the bulk's bend left out near the neck; Einstein's law; Dirac's law on the plane (K9).
Run: python3 check_769.py | --selftest (every check, then a mutant of each; a mutant that crashes is NOT caught).
"""

import math
import sys
import time

import mpmath as mp
import numpy as np
import scipy.sparse as ss
import scipy.sparse.linalg as sla
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar

PI, G, C, HB, AL = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1 / 137.036
ELL, A = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)  # metres: l, and r_h at its two ends
SIG = [3 * C**4 / (8 * PI * G * l * l) for l in ELL]  # half a lone plane's push, J/m^3
E = [3 * PI * C**4 * a * a / (8 * G * l) for a, l in zip(A, ELL)]  # the README's energy, J
W = {"plain": lambda r, b: r * r + b * b / 2 / r**2, "676": lambda r, b: np.sqrt(r**4 + b * b)}
DW = {"plain": lambda r, b: 2 * r - b * b / r**3, "676": lambda r, b: 2 * r**3 / np.sqrt(r**4 + b * b)}
two = lambda f, s="%.1e": " / ".join(s % f(i) for i in (0, 1))
KEEP = {}


def gap(k, b):
    """W(r) dy/ds = W(1): the pull across any height is one number.  Twice the height, by r = 1 + u^2"""
    w0 = W[k](1.0, b)
    g = lambda u: (
        2 * u * w0 / math.sqrt(W[k](1 + u * u, b) ** 2 - w0**2)
        if u > 1e-4
        else 2 * w0 / math.sqrt(2 * w0 * DW[k](1.0, b))
    )
    return 2 * (quad(g, 0, 2)[0] + quad(g, 2, np.inf)[0])


def bill(k, b):
    """energy over two flat sheets without lines, in push x a^3"""
    w0 = W[k](1.0, b)

    def near(u):
        r = 1 + u * u
        return (
            2 * w0 * w0 / math.sqrt(2 * w0 * DW[k](1.0, b))
            if u < 1e-4
            else 2 * u * (W[k](r, b) / math.sqrt(1 - (w0 / W[k](r, b)) ** 2) - r * r)
        )

    def far(r):
        w = W[k](r, b)
        x = (w0 / w) ** 2
        s = math.sqrt(1 - x)
        return (b * b / 2 / r**2 if k == "plain" else b * b / (w + r * r)) + w * x / (s * (1 + s))

    return 8 * PI * (quad(near, 0, 1.5)[0] + quad(far, 3.25, np.inf)[0] - 1 / 3)


def k1(mut=False):
    law = max(abs(bill("676", b) / bill("676", 1e-6) - (1 + (3 if not mut else 2) * b * b)) for b in (0.5, 1.0, 1.5))
    edge = {}
    for k, lo in (("plain", 0.55), ("676", 0.7)):  # lines kept (b a^2), least gap over a
        edge[k] = minimize_scalar(lambda b: gap(k, b) / math.sqrt(b), bounds=(lo, 1.39), method="bounded").x
    unit = [s * a**3 / e for s, a, e in zip(SIG, A, E)]
    ok = law < 1e-6 and abs(gap("plain", 0) - 2.62206) < 1e-4 and abs(bill("plain", 0) - 10.983) < 1e-2
    ok = ok and abs(edge["676"] - 1) < 1e-3 and abs(edge["plain"] - 0.7533) < 2e-3
    return (
        ok,
        "bare: gap 2.622, bill 10.98. Steady side from b = %.3f (plain, gap %.2f, up to 1.414) and %.3f (676's, "
        "gap %.2f; 1.5: %.2f). 676's bill is 10.98 (1 + 3b^2), exact: b = 1 %s E, b = 1.5 %s E"
        % (
            edge["plain"],
            gap("plain", edge["plain"]),
            edge["676"],
            gap("676", 1.0),
            gap("676", 1.5),
            two(lambda i: unit[i] * bill("676", 1.0)),
            two(lambda i: unit[i] * bill("676", 1.5)),
        ),
    )


def second():
    """the energy of sheet + lines on X = profile + e x P_l n, A_phi = -b cos + e a sin P_l', to second order in e"""
    if "co" in KEEP:
        return KEEP["co"]
    r, c, d, k, b, e, x, xs, a, a1, t, p, p1, p2 = sp.symbols("r c d k b e x xs a a1 t p p1 p2", real=True)
    S, Q = sp.sin(t), sp.cos(t)
    rho = r - e * x * p * d  # r' = c, y' = d, r'' = -k d, y'' = k c
    rs, ys, rt, yt = (
        c - e * p * (xs * d + x * k * c),
        d + e * p * (xs * c - x * k * d),
        -e * x * p1 * d,
        e * x * p1 * c,
    )
    hs, hm, ht = rs**2 + ys**2, rs * rt + ys * yt, rho**2 + rt**2 + yt**2
    det = hs * ht - hm**2
    ft, fs = b * S + e * a * (Q * p1 + S * p2), e * a1 * S * p1
    B2 = (ht * fs**2 - 2 * hm * fs * ft + hs * ft**2) / (det * rho**2 * S**2)
    out = {}
    for n, w in (("plain", 1 + B2 / 2), ("676", sp.sqrt(1 + B2))):
        f = sp.diff(sp.sqrt(det) * rho * S * w, e, 2).subs(e, 0) / 2
        v = (x, xs, a, a1)
        out[n] = [
            [sp.lambdify((r, c, d, k, b, t, p, p1, p2), sp.diff(f, i, j), "numpy", cse=True) for j in v] for i in v
        ]
    KEEP["co"] = out
    return out


def forms(kind, b, l, S, n):
    """the four-by-four of coefficients in (x, x', a, a') at the middle of n cells, summed over the sphere"""
    h = 2 * S / n
    m = (np.arange(n) + 0.5) * h - S
    up = m[m > 0]
    w0 = W[kind](1.0, b)
    o = solve_ivp(
        lambda s, y: [y[1], w0**2 * DW[kind](y[0], b) / W[kind](y[0], b) ** 3],
        (0, up[-1]),
        [1.0, 0.0],
        t_eval=up,
        rtol=1e-10,
        atol=1e-12,
    ).y
    R, c = np.r_[o[0][::-1], o[0]], np.r_[-o[1][::-1], o[1]]
    w = W[kind](R, b)
    d, k = w0 / w, -w0 * DW[kind](R, b) / w**2
    u, q = np.polynomial.legendre.leggauss(16 + 2 * l)
    t = np.arccos(u)
    L = np.polynomial.legendre.Legendre.basis(l)
    p, d1, d2 = L(u), L.deriv(1)(u) if l else 0 * u, L.deriv(2)(u) if l > 1 else 0 * u
    p1, p2 = -np.sin(t) * d1, np.sin(t) ** 2 * d2 - u * d1
    cl = lambda z: z[:, None]
    F = np.array(
        [
            [
                (
                    (f(cl(R), cl(c), cl(d), cl(k), b, t[None], p[None], p1[None], p2[None]) * np.ones((n, len(t))))
                    * q
                    / np.sin(t)
                ).sum(1)
                * (2 * l + 1)
                / 2
                for f in row
            ]
            for row in second()[kind]
        ]
    )
    return h, R, F


def system(kind, b, l, S, n, tied=True):
    h, R, F = forms(kind, b, l, S, n)
    i = np.arange(n)
    q = np.sqrt(1 + b * b / R**4)
    L = l * (l + 1)
    at = lambda u, v: ss.csr_matrix((np.r_[np.full(n, u), np.full(n, v)], (np.r_[i, i], np.r_[i, i + 1])), (n, n + 1))
    P = [at(0.5, 0.5), at(-1 / h, 1 / h)]
    dg = lambda v: ss.diags(v * h)
    bl = lambda y, z: sum(P[g].T @ dg(F[y + g, z + j]) @ P[j] for g in (0, 1) for j in (0, 1))
    Mx = P[0].T @ dg(R * R * (1 + b * b / 2 / R**4 if kind == "plain" else q)) @ P[0]
    if l == 0:
        return bl(0, 0), Mx, R, F
    Ma = P[0].T @ dg(L * (np.ones(n) if kind == "plain" else 1 / q)) @ P[0]
    X = bl(0, 2) * (1 if tied else 0)
    return ss.bmat([[bl(0, 0), X], [X.T, bl(2, 2)]]), ss.block_diag([Mx, Ma]), R, F


def low(kind, b, l, S=20.0, n=500, tied=True):
    K, M, _, _ = system(kind, b, l, S, n, tied)
    N = n + 1
    on = np.ones(K.shape[0], bool)
    on[[0, n]] = False
    if l:
        on[[N, 2 * N - 1]] = False
    K, M = K.tocsr()[on][:, on].tocsc(), M.tocsr()[on][:, on].tocsc()
    return sla.eigsh(K, k=1, M=M, sigma=-2.0, which="LM", return_eigenvectors=False, ncv=60)[0]


def k2(mut=False):
    bare = low("plain", 1e-6, 0)
    tied = not mut
    one = [low(k, b, 1, tied=tied) for k, b in (("plain", 1e-6), ("plain", 0.9), ("676", 1.25))]
    rnd = [
        low(k, b, 0)
        for k, b in (("plain", 0.6), ("plain", 0.8), ("plain", 1.3), ("676", 0.8), ("676", 1.1), ("676", 1.5))
    ]
    lob = [
        low(k, b, l)
        for k, b in (("plain", 0.8), ("plain", 1.3), ("676", 1.02), ("676", 1.5))
        for l in (2, 3, 4, 5, 6)
    ]
    ok = abs(1 / math.sqrt(-bare) - 0.8755) < 0.004 and max(map(abs, one)) < 6e-3 and rnd[0] < -0.1 and rnd[3] < -0.05
    return ok and min(rnd[1], rnd[2], rnd[4], rnd[5]) > 0 and min(
        lob
    ) > 0.04, (
        "bare e-fold %.3f clocks; moved bodily %.0e; round shakes grow at b = 0.6 (plain) and 0.8 (676's), "
        "not above; 2 to 6 lobes: least rate^2 %.3f. Shakes of light's electric kind don't mix with the "
        "sheet and weigh above nought (exact)"
    ) % (
        1 / math.sqrt(-bare),
        max(map(abs, one)),
        min(lob),
    )


def k3(mut=False):
    """the hill between the steady neck and its unsteady twin at one gap and one count of lines"""
    e0 = bill("676", 1e-6)
    hill = lambda b: bill("676", 1 / b) * b**3 - bill("676", b)
    law = max(abs(hill(b) - e0 * (b - 1) ** (3 if not mut else 2)) for b in (1.1, 1.25, 1.5))
    same = max(abs(gap("676", 1 / b) * b - gap("676", b)) for b in (1.1, 1.5))
    j = lambda b: two(lambda i: e0 * (b - 1) ** 3 * SIG[i] * A[i] ** 3)
    free = [2 * s * 4 / 3 * PI * l**3 for s, l in zip(SIG, ELL)]
    return law < 1e-5 and same < 1e-6 and abs(
        free[0] / (ELL[0] * C**4 / G) - 1
    ) < 1e-9, (
        "over the hill it opens without end. Height 10.98 (b - 1)^3, exact: b = 1.1 %s J, 1.25 %s J, 1.5 %s "
        "J, or %s E. Open as far as l it has set free l c^4/G = %.0e / %.0e J"
    ) % (
        j(1.1),
        j(1.25),
        j(1.5),
        two(lambda i: e0 * 0.125 * SIG[i] * A[i] ** 3 / E[i]),
        *free,
    )


def k4(mut=False):
    """flat, still sheets: A'/A drops by kappa push/3 at a sheet; in the strip 6 (A'/A)^2 = kappa (push across)"""
    s, lo, g1, g2 = sp.symbols("s l_o g1 g2")  # g = kappa push/3
    push = sp.solve([1 / lo - s - g1, s + 1 / lo - g2], [g1, g2], dict=True)[0]
    same = {sp.simplify(tuple(push[g].subs(s, v) * lo for g in (g1, g2))[0]) for v in (1 / lo, -1 / lo)}
    like = sp.solve(push[g1] - push[g2], s)
    need = 0 if not mut else 1 / lo
    # the strip's own constant: 6 s^2 = kappa (p_bulk + p_holder), p_bulk = 6/(kappa l_i^2); so
    # p_holder = -6/(kappa l^2)
    pull = [2 * (3.71 * a) / l for a, l in zip(A, ELL)]  # pull x gap over a sheet's push
    T = (2.2e28 * A[0] / C, 3.7e25 * A[1] / C)
    off = [l * 3.71 * a / (C * t) ** 2 for l, a, t in zip(ELL, A, T)]
    three = [sp.Rational(1) - sp.Rational(2 * j, 3) for j in (1, 2)]
    return same == {0, 2} and like == [need] and three == [
        sp.Rational(1, 3),
        -sp.Rational(1, 3),
    ], (
        "one constant on both sides: the pushes are 2 and 0, never alike. Alike asks for s = 0: no bend at "
        "all, to %s of the bulk's own for one write if nothing holds the gap; or a holder that pulls %s of a "
        "push. Three like planes: strips bent by 1/3"
    ) % (
        two(lambda i: off[i], "%.0e"),
        two(lambda i: pull[i]),
    )


def k5(mut=False):
    """the tube's wall: outer bulk inside the tube, strip round it.  Its bend's force against the bulk's push on it"""
    r, k1_ = 1.0, 2.0
    Wb = lambda b: b * b
    bend = [1 * 2 - b * b * 2 / (1 + b * b) for b in (0.0, 1.25)]  # round pull less the lines' own push out
    k = [-DW["676"](1.0, b) / W["676"](1.0, b) for b in (0.0, 1.25)]  # the profile's bend, by the still shape
    T_s = 1.0
    bal = [T_s * k[0] + bend[0] * (1 if not mut else 0.5), k[1] + bend[1]]
    rest = [2 * a / l for a, l in zip(A, ELL)]  # 6/(kappa l^2) over push/a
    gain = [rest[i] * 4 / 3 * PI * 4.2 / bill("676", 1.25) for i in (0, 1)]
    return max(map(abs, bal)) < 1e-12 and max(
        rest
    ) < 1e-7, (
        "the outer bulk runs through the tube, the strip lies round it; every wall has outer bulk on one "
        "side and strip on the other, as the flat sheets have. The bulk pushes the wall outward with %s of "
        "its own pull, %s of the bill: a small shift, no break"
    ) % (
        two(lambda i: rest[i]),
        two(lambda i: gain[i]),
    )


def k6(mut=False):
    """one gap for the whole sky: which READMEs find a neck of their own size in it"""
    f = lambda b: (gap("676", b) / gap("676", 1.0)) ** (2 if not mut else 8)  # E goes as r_h^2
    g = [gap("676", b) for b in (1.0, 1.4, 1.5)]
    return abs(f(1.5) - 1.625) < 1e-3 and abs(
        f(1.4) - 1.48
    ) < 1e-3, (
        "gap %.2f, %.2f, %.2f radii at b = 1, 1.4, 1.5; at one gap the README's energy may differ by %.2f "
        "times (b to 1.5) or %.2f (to 1.4)"
    ) % (
        *g,
        f(1.5),
        f(1.4),
    )


def wave(kind, b, w, l, light, S=70.0):
    """over the neck: light of the electric kind, (p f')' + (w^2 p - L/(p r^2)) f = 0, p^2 = 1 + B^2; or one number"""
    w0 = W[kind](1.0, b)
    L = l * (l + 1)
    o = solve_ivp(
        lambda s, y: [y[1], w0**2 * DW[kind](y[0], b) / W[kind](y[0], b) ** 3],
        (0, S),
        [1.0, 0.0],
        rtol=1e-10,
        atol=1e-12,
        dense_output=True,
    ).sol

    def q(s):
        r = o(abs(s))[0]
        p = math.sqrt(1 + b * b / r**4) if light and kind == "676" else 1.0
        return p, L / r**2 / p + (0 if light else w0**2 * DW[kind](r, b) / W[kind](r, b) ** 3 / r) - w * w * p

    k = math.sqrt(-q(S)[1])
    y = solve_ivp(lambda s, y: [y[1] / q(s)[0], q(s)[1] * y[0]], (S, -S), [1 + 0j, 1j * k], rtol=1e-8, atol=1e-10).y[
        :, -1
    ]
    return 1 / abs((y[0] + y[1] / (1j * k)) / 2) ** 2


def mixed(kind, b, w, S=50.0, n=4000, tied=True):
    """light whose own lines lie along the sheet's, one lobe, with the sheet free to shake: over, as
    shakes, back, back"""
    K, M, R, F = system(kind, b, 1, S, n, tied)
    N, r = n + 1, R[-1]
    g1, g3 = F[1, 1][-1], F[3, 3][-1]
    K = (K - w * w * M).astype(complex).tolil()
    a = lambda s, r: np.exp(s * 1j * w * r) * (1 + s * 1j / w / r)
    x = lambda s, r: a(s, r) / r
    D = lambda f, s: (f(s, r + 1e-5) - f(s, r - 1e-5)) / 2e-5 / f(s, r)
    for i, f, g in ((0, x, g1), (n, x, g1), (N, a, g3), (2 * N - 1, a, g3)):
        K[i, i] -= g * D(f, 1)
    v = np.zeros(2 * N, complex)
    v[N] = g3 * (D(a, -1) - D(a, 1)) * a(-1, r)
    u = sla.spsolve(K.tocsc(), v)
    c = g1 / r**2 / g3
    return [
        abs(z) ** 2
        for z in (u[-1] / a(1, r), u[n] / x(1, r) * c**0.5, (u[N] - a(-1, r)) / a(1, r), u[0] / x(1, r) * c**0.5)
    ]


def k7(mut=False):
    num = wave("676", 1.25, 1.03, 0, False)
    lon = [wave("676", b, 1.03, 1, True) for b in (1.0, 1.25, 1.5)]
    pl = [wave("plain", 0.9, w, 1, True) for w in (1.03, 1.7)]
    m, q = mixed("676", 1.25, 1.03, tied=not mut), mixed("plain", 0.9, 1.03)
    ok = (
        abs(num - 0.83) < 0.01
        and abs(lon[0] - 0.76) < 0.01
        and lon[1] > 0.98
        and abs(sum(m) - 1) < 2e-3
        and abs(m[1] - 0.29) < 0.01
    )
    return ok and abs(m[0] - 0.256) < 0.01 and abs(
        pl[0] - 0.11
    ) < 0.01, (
        "one-number field %.0f in 100; light, one kind %.0f, %.0f, %.0f (plain %.0f, %.0f); other kind %.0f "
        "and %.0f as shakes, sum %.4f (plain %.0f and %.0f)"
    ) % (
        100 * num,
        *[100 * v for v in lon],
        *[100 * v for v in pl],
        100 * m[0],
        100 * m[1],
        sum(m),
        100 * q[0],
        100 * q[1],
    )


def k8(mut=False):
    """what a carrier without lobes can bring: one track.  A track with energy E in time T: at most sqrt(pi E T/3)"""
    e = 4.14e27
    S = 4 * PI / 3 * e
    tau = (3.7e25, 2.2e28, 9.3e28)  # E and S = N by the area law; clocks
    pure = [math.sqrt(PI * e * t / 3) / S for t in tau]
    short = 4 * S * (1 if not mut else 3)
    ws = np.r_[np.linspace(0.15, 1.7, 14), 2.5]
    g = [wave("676", 1.25, x, 0, False, 60.0) for x in ws]
    w = np.linspace(2e-3, 30, 15000)
    y = np.interp(w, np.r_[0, ws], np.r_[0, g])
    n = lambda be: 1 / np.expm1(np.minimum(be * w / np.maximum(y, 1e-9), 600))

    def got(t):
        en = lambda be: np.trapezoid(w * n(be) / np.maximum(y, 1e-9), w) * t / 2 / PI / e
        q = n(math.exp(brentq(lambda z: math.log(en(math.exp(z))), -11, 5))) + 1e-300
        return np.trapezoid((1 + q) * np.log1p(q) - q * np.log(q), w) * t / 2 / PI / S

    hill = [got(t) for t in tau]
    ok = all(abs(p / (0.5 * math.sqrt(t / S)) - 1) < 1e-9 for p, t in zip(pure, tau))
    return ok and abs(math.sqrt(PI * e * short / 3) / S - 1) < 1e-9 and hill[2] < pure[
        2
    ], (
        "exact: half the root of (clocks/N) of the N, so all of it from 4 N = %.1e clocks up. In writes of "
        "3.7e25, 2.2e28, 9.3e28 clocks: %.3f, %.2f, %.2f of it; past the neck's hill %.3f, %.2f, %.2f. "
        "Shortest write: %.0f kinds of such fields needed"
    ) % (
        short,
        *pure,
        *hill,
        4 * S / tau[0],
    )


def k9(mut=False):
    """charged matter in the lines (Dirac): round part's square is (j + 1/2)^2 - (n/2)^2, nought at j = (n-1)/2"""
    n = 7
    q = sp.Rational(n, 2)
    j = q - sp.Rational(1, 2)
    lam = (j + sp.Rational(1, 2)) ** 2 - q**2
    up = n + 1 + (0 if not mut else 1)
    tracks = int(2 * j + 1)
    nxt = (j + sp.Rational(3, 2)) ** 2 - q**2  # the next one up: n + 1
    price = (
        lambda b: 2
        * (
            quad(
                lambda u: 2
                * u
                / math.sqrt(1 - (1 + b * b) / ((1 + u * u) ** 4 + b * b))
                / math.sqrt((1 + u * u) ** 4 + b * b),
                1e-9,
                6,
            )[0]
            + quad(lambda r: 1 / math.sqrt(r**4 - 1), 37, np.inf)[0]
        )
        / 2
    )
    I = [price(b) for b in (1.0, 1.5)]
    u = [HB * C / a / 1.602176634e-10 for a in A]
    N = [1.40e9, 5.38e7]
    ok = lam == 0 and tracks == n and nxt == up and max(abs(v - 1.31103) for v in I) < 1e-3
    return (
        ok,
        "n lines give n tracks without lobes for each charged kind; there the neck's size drops out and the particle"
        " runs free, rest mass and all: nothing comes back (exact). A lone charge needs %.2f / %.4f GeV more, a"
        " neutral pair nothing. The next track up: %.0f / %.1f TeV"
        % (*[1.31103 * AL * v for v in u], *[math.sqrt(m) * v / 1e3 for m, v in zip(N, u)]),
    )


def k10(mut=False):
    """the mouth is a free pole: what it weighs, and the Earth's field on it"""
    B1 = [math.sqrt(4e-7 * PI * s) for s in SIG]
    flux = [B * 4 * PI * a * a for B, a in zip(B1, A)]
    f0 = 4.135667696e-15
    kg = [bill("676", 1.0) * s * a**3 / C**2 * (1 if not mut else 1e3) for s, a in zip(SIG, A)]
    acc = [f / (4e-7 * PI) * 5e-5 / m for f, m in zip(flux, kg)]
    return 5 < acc[0] < 40 and 3e3 < acc[
        1
    ] < 3e4, (
        "b = 1: %.1e / %.1e lines, %.1e / %.1e T; it weighs %.0e / %.0e kg; the Earth's 5e-5 T pulls it with "
        "%.0f / %.0e m/s^2; its field at 1 cm is %.0e / %.0e T"
    ) % (
        *[f / f0 for f in flux],
        *B1,
        *kg,
        *acc,
        *[f / 4 / PI / 1e-4 for f in flux],
    )


def k11(mut=False):
    """nothing below nought: push and 676's lines on any ray, by the law's own stress; the bulk's
    constant drops out"""
    rng = np.random.default_rng(4)
    least = 9.0
    for _ in range(3000):
        v = rng.normal(size=4)
        v /= np.linalg.norm(v)
        b = rng.uniform(0, 1.5)
        q = math.sqrt(1 + b * b)
        rho, along, cross = q, -q, -1 / q  # energy, push along the lines, across
        T = rho + along * v[0] ** 2 + cross * (v[1] ** 2 + v[2] ** 2)
        least = min(least, T if not mut else -T)
    return least >= -1e-12, "least of 3000 rays: %.4f of the push. Along the lines on the sheet: nought" % least


def k12(mut=False):
    """the bubble: its own shake, its edge of steadiness, its weight, light on the plane"""
    c2 = lambda r, o, c, d: (
        2 * o * o * c * r**3 - 3 * o * o * c * r * r + 8 * c - 8 * d * r * r + 22 * d * r - 12 * d
    ) / (
        r * (2 * r - 3) * (r - 1)
    )  # round shake of h_rr, by own linearising

    def grow(o):
        y = [1 + 0j + (o * o - 8) / 2 * 1e-4, (o * o - 8) / 2 + 0j]
        path = [1 + 1e-4, 1.25, 1.5 + 0.25j, 1.75, 12.0]
        for a, b in zip(path, path[1:]):
            y = solve_ivp(
                lambda t, y: [(b - a) * y[1], (b - a) * c2(a + (b - a) * t, o, *y)], (0, 1), y, rtol=1e-10, atol=1e-12
            ).y[:, -1]
        return (y[1] + o * y[0]).real * math.exp(-12 * o)

    o = brentq(grow, 0.8, 0.95)
    b = minimize_scalar(lambda b: b * b / math.sqrt(b * b - 1), bounds=(1.05, 4), method="bounded").x

    def light(q2):
        f = lambda r: 1 - (1 - q2) / r
        U = 12.0
        k = math.sqrt(1.03**2 - 2 * f(1 + U * U) / (1 + U * U) ** 2)
        g = lambda u, y: [
            y[1] * 2 * math.sqrt(1 + u * u) / f(1 + u * u),
            (2 * f(1 + u * u) / (1 + u * u) ** 2 - 1.03**2) * y[0] * 2 * math.sqrt(1 + u * u) / f(1 + u * u),
        ]
        y = solve_ivp(g, (-U, U), [1 + 0j, -1j * k], rtol=1e-9, atol=1e-11).y[:, -1]
        return 1 / abs((y[0] - y[1] / (1j * k)) / 2) ** 2

    T = [light(q) for q in (1.0, 0.5 if not mut else 0.9, 0.1)]
    wt = lambda q: 8 / 3 * (3 - 2 * q * q) / q
    ok = (
        abs(1 / o - 1.141) < 0.003
        and abs(1 - 1 / b**2 - 0.5) < 1e-3
        and abs(T[1] - 0.683) < 0.005
        and T[0] < 0.05
        and T[2] > 0.99
    )
    return (
        ok,
        "bare it runs off e-fold in %.3f clocks; its lines steady it from gate^2 = %.3f down; weight %.2f E bare, "
        "%.1f E at 0.71; the README's colour %.1f, %.1f, %.1f in 100 at gates 1, 0.71, 0.32"
        % (1 / o, 1 - 1 / b**2, wt(1), wt(0.5**0.5), *[100 * t for t in T]),
    )


def k13(mut=False):
    """the bubble's plane with flat endless bulk on its far sides (the tube filled): what the plane must carry"""
    a, r = sp.symbols("a r", positive=True)
    y1 = sp.sqrt(a / (r - a))
    n = sp.sqrt(1 + y1**2)  # Flamm's surface
    kr, kt = sp.simplify(sp.diff(y1, r) / n**3), sp.simplify(y1 / (r * n))
    K = kr + 2 * kt
    rho, along, cross = K, kr - K, kt - K
    s = sp.sqrt(a / r**3)
    v = [sp.simplify(z / s) for z in (rho, rho + along, rho + cross)]
    want = [sp.Rational(3, 2), -sp.Rational(1, 2), 1] if not mut else [sp.Rational(3, 2), sp.Rational(1, 2), 1]
    return (
        all(sp.simplify(p - q) == 0 for p, q in zip(v, want)),
        (
            "density +3/2, but density + push along the way -1/2, times sqrt(a/r^3)/(8 pi G5). The joined bulk has"
            " one far end and no hole through it: the theorem is silent there"
        ),
    )


def k14(mut=False):
    """proof B: v = (u, z), size -u^2 + Re z^2, turned by b t with b^2 = 4 + 3 al^2: never both below
    nought all the way"""
    rng = np.random.default_rng(7)
    best = -9.0
    x = np.linspace(0, PI * (1 if not mut else 0.6), 721)
    for _ in range(6000):
        al = rng.normal() * 0.7
        be = math.sqrt(4 + 3 * al * al)
        z, y = rng.normal(size=2) @ [1, 1j], rng.normal(size=2) @ [1, 1j]
        s = (z * y).real
        u = math.exp(rng.normal()) * (abs(s) ** 0.5 + 0.05)
        v = s / u  # u v = Re(z y): at right angles
        P, Q = u * np.exp(-al * x), v * np.exp(al * x)
        zz, yy = z * np.exp((al + 1j * be) * x / 2), y * np.exp(-(al + 1j * be) * x / 2)
        best = max(
            best,
            min(
                ((P**2 - (zz**2).real) / (P**2 + abs(zz) ** 2)).min(),
                ((Q**2 - (yy**2).real) / (Q**2 + abs(yy) ** 2)).min(),
            ),
        )
    return (
        best <= 0,
        "best of 6000 tries: margin %.1e (a way through needs more than 0; with 0.6 of the turn there are many)"
        % best,
    )


def curl(g, X, act):
    """Ricci by nested differences"""
    n, h, H = len(X), mp.mpf(10) ** -9, mp.mpf(10) ** -7

    def gam(Y):
        gi, d = g(Y) ** -1, [mp.zeros(n) for _ in range(n)]
        for a in act:
            U, V = list(Y), list(Y)
            U[a] += h
            V[a] -= h
            d[a] = (g(U) - g(V)) / (2 * h)
        return [
            mp.matrix(n, n)
            + mp.matrix(
                [
                    [sum(gi[a, e] * (d[b][e, c] + d[c][e, b] - d[e][b, c]) for e in range(n)) / 2 for c in range(n)]
                    for b in range(n)
                ]
            )
            for a in range(n)
        ]

    Z, D = gam(X), {}
    for a in act:
        U, V = list(X), list(X)
        U[a] += H
        V[a] -= H
        p, q = gam(U), gam(V)
        D[a] = [(p[i] - q[i]) / (2 * H) for i in range(n)]
    tr = [sum(Z[a][a, b] for a in range(n)) for b in range(n)]
    R = mp.zeros(n)
    for b in range(n):
        for c in range(n):
            R[b, c] = (
                sum(D[a][a][b, c] for a in act)
                - (sum(D[c][a][a, b] for a in range(n)) if c in act else 0)
                + sum(tr[e] * Z[e][b, c] for e in range(n))
                - sum(Z[a][c, e] * Z[e][a, b] for a in range(n) for e in range(n))
            )
    return R


def k15(mut=False):
    """DIMS-767's six-dimensional shape, rebuilt in another frame: empty, smooth, light with hidden
    motion gets through"""
    mp.mp.dps = 40
    al, u = 0.6, 1.9
    be = math.sqrt(2 + al * al) * (1 if not mut else 1.02)
    M = np.zeros((4, 4))
    M[:2, :2], M[2:, 2:] = [[al, -be], [be, al]], [[-al, -be], [be, -al]]
    J = np.diag([1.0, -1, 1, -1])
    c, s = math.cos(u / 2), math.sin(u / 2)
    e, P = np.array([c, s, c, -s]), np.array([c, -s, -c, -s])
    X0 = J @ expm(-M * PI / 2)
    X0 = (X0 + X0.T) / 2
    Q = np.linalg.svd((X0 @ e)[None])[2][1:].T
    w, V = np.linalg.eigh(Q.T @ X0 @ Q)
    T = np.column_stack([Q @ V / np.sqrt(abs(w)), e / math.sqrt(-e @ X0 @ e)])
    B = np.linalg.solve(T, M @ T)
    p = (P @ T)[:3]
    et = np.diag([-1.0, 1, 1, -1])
    Bm = mp.matrix(B.tolist())
    met = mp.diag([-1, 1, 1, -1])

    def g(X):
        x, l = mp.pi / 2 - mp.atan(X[3]), X[3]
        ci = mp.expm(-Bm * x) * met
        f = -(met * mp.expm(Bm * x))[3, 3]
        L = mp.matrix([[ci[i, j] for j in range(3)] for i in range(3)]) ** -1
        a = [Bm[i, 3] * mp.cos(X[4]) for i in range(3)]
        N = mp.zeros(6)
        N[3, 3], N[4, 4] = f, f * (1 + l * l)
        La = [sum(L[i, j] * a[j] for j in range(3)) for i in range(3)]
        for i in range(3):
            for j in range(3):
                N[i, j] = L[i, j]
            N[i, 5] = N[5, i] = La[i]
        N[5, 5] = f * (1 + l * l) * mp.sin(X[4]) ** 2 + sum(a[i] * La[i] for i in range(3))
        return N

    R = curl(g, [mp.mpf(0)] * 3 + [mp.mpf(".4"), mp.mpf("1.2"), mp.mpf(0)], [3, 4])
    big = float(max(abs(v) for v in R))
    xs = np.linspace(0, PI, 401)
    inv = [(expm(-B * x) @ et)[:3, :3] for x in xs]
    f = [-(et @ expm(B * x))[3, 3] for x in xs]
    go = max(p @ I @ p for I in inv)
    n = B[:3, 3]
    ring = min(n @ np.linalg.inv(I) @ n for I in inv)
    return big < 1e-9 and min(
        f
    ) > 0 and go < 0 and ring < 0, (
        "empty to %.0e, smooth (least size %.2f), light's push stays below nought (%.2f), the pole's ring "
        "turns to time (%.1f): the shape holds, and so does its price"
    ) % (
        big,
        min(f),
        go,
        ring,
    )


def k16(mut=False):
    """a second plane beside ours: what known particles, their warmth and the gap's own mass say"""
    t, D = (1e-19, 1e-19), [3.71 * a for a in A]
    tail = [2 * d / s for d, s in zip(D, t)]
    f = [(s / 1.602176634e-10 * (1.97327e-16) ** 3) ** 0.25 / 1e3 for s in SIG]
    warm = (1 / 6.14) ** (0.25 if not mut else 0.5)  # one more neutrino's worth at most
    hold = [0.5 * (d / 5e-5) ** 2 for d in D]  # curvature x gap^2 over the push
    return abs(warm - 0.635) < 0.01 and min(
        tail
    ) > 500, (
        "a known particle reaches across with e^-%.0f or less; shaking the sheets starts at %.0f / %.1f TeV; "
        "their warmth must be under %.2f of ours; a range under 5e-5 m asks a holder of %s of the push"
    ) % (
        min(tail),
        *f,
        warm,
        two(lambda i: hold[i], "%.0e"),
    )


CHECKS = [(n, globals()[n]) for n in ("k%d" % i for i in range(1, 17))]


def main():
    bad, t0 = 0, time.time()
    for n, fn in CHECKS:
        ok, note = fn()
        bad += not ok
        print("%-4s%s %s" % (n.upper(), "ok " if ok else "BAD", note), flush=True)
    print("checks: %d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    if "--selftest" in sys.argv:
        got = []
        for n, fn in CHECKS:
            try:
                got.append(not fn(True)[0])
            except Exception as x:  # a crash is no catch
                print(n, "mutant crashed:", x)
                got.append(False)
        print(
            "mutants caught: %d of %d, %.0f s; missed: %s"
            % (sum(got), len(got), time.time() - t0, [n for (n, _), g in zip(CHECKS, got) if not g])
        )
        bad += len(got) - sum(got)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
