#!/usr/bin/env python3
"""pull_775.py -- can the entanglement between the two planes give the pull that stays round the throat?

Page: PULL-775.md

Own code from the laws; nothing of the record's scripts is imported.  Units: a = 1 the tube's radius (the README's r_h),
hbar = c = 1, s = 1 half a plane's push where the shape is worked; pairs are for the smallest and largest l.
  exact:    P1, P8 (sums), P9 (the 23), P10 (pi^2/2 and the table), P11 (the sign), P12 (the balance), P14 (thin plane).
  computed: P2, P3, P4, P5, P6 (both constants), P12 and P13 (steadiness), P15 (small runs).
  estimate: P6 (kinds), P7, P13 (how long), P14 (how slowly).
  read:     l, r_h, writes, rim of the hollow, 11 kinds, 15,800 charges, a line's draw e sqrt(push) (the record's);
            1.31e-3 (0905.2562, p. 35).    recalled: the bending of a plane under matter, k5^2 m/6.
  assumed:  Einstein's law to first order in P10; thin planes; Born and Infeld's lines on the planes; bonds
            stand upright between the planes and the planes follow at once (P11 to P15);
            the neck's inertia is its own bill (P15).
Run: python3 pull_775.py [--selftest | --mutants]
"""

import math
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

PI, GN, C, HB, LP = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.616255e-35
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
SHORT, LONG = (1e-6 * C / 8.5e-18, 6e-4 * C / 2.1e-16), (4e25, 9e28)  # writes, in clocks
HALF = 1.3110287771461  # int_1^oo dr/sqrt(r^4 - 1)


def units():
    """for both ends: half push x a^2 in N, E in J, half push x a^4/(hbar c), E a/(hbar c), l/a, (a/l5), "
    "N in nats"""
    out = []
    for l, a in zip(ELL, A0):
        s = 3 * C**4 / (8 * PI * GN * l * l)
        E = 3 * PI * a * a * C**4 / (8 * GN * l)
        out.append(
            dict(
                N=s * a * a,
                E=E,
                s=s * a**4 / HB / C,
                e=E * a / HB / C,
                L=l / a,
                l5=a / (LP * LP * l) ** (1 / 3),
                n=2 * PI**2 * a**3 / (4 * LP * LP * l),
                sE=s * a**3 / E,
            )
        )
    return out


U = units()


def two(f, s="%.0e"):
    return " / ".join(s % f(u) for u in U)


# ------------------------------------------------------------ P1, P2: sharing and force
def bits(v, da, db):
    p = np.linalg.svd(np.asarray(v, complex).reshape(da, db), compute_uv=False) ** 2
    p = p[p > 1e-15]
    return float(-(p * np.log2(p)).sum())


def p1(mut=False):
    rng = np.random.default_rng(1)
    d = 4
    worst = 0.0
    most = 0.0
    herm = lambda n: (lambda m: m + m.conj().T)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    HA, HB_ = herm(d), herm(d)
    for w in (0.0, 0.3, 1.0):  # a state from unshared to fully shared
        v = np.diag(1.0 * np.arange(d) * 0 + 1) * w + (1 - w) * np.outer([1, 0, 0, 0], [1, 0, 0, 0])
        v = v.ravel() / np.linalg.norm(v)
        H = lambda D: np.kron(HA, np.eye(d)) + np.kron(np.eye(d), HB_) + (mut * D * np.kron(HA, HB_))
        worst = max(worst, abs((v.conj() @ (H(3.8 + 0.1) - H(3.8 - 0.1)) @ v).real / 0.2))
        most = max(most, bits(v, d, d))
    # one quantum that is on both planes at once: states here, there; it can pass over with strength t(D) = exp(-D)
    pull = lambda v: (np.array(v) @ np.array([[0, 1], [1, 0]]) @ np.array(v)) * math.exp(
        -1.0
    )  # d/dD of -t (10 01 + 01 10)
    r = math.sqrt(0.5)
    st = {"even": (r, r), "odd": (r, -r), "turned": (r, 1j * r)}
    b = {k: bits([[0, v[0]], [v[1], 0]], 2, 2) for k, v in st.items()}
    f = [
        pull(st["even"]),
        pull(st["odd"]),
        (np.conj(st["turned"]) @ np.array([[0, 1], [1, 0]]) @ np.array(st["turned"])).real,
    ]
    ok = (
        worst < 1e-12
        and most > 1.99
        and max(abs(x - 1) for x in b.values()) < 1e-9
        and f[0] > 0 > f[1]
        and abs(f[2]) < 1e-12
    )
    return ok, (
        "no term with the distance: force %.0e with 0 to %.0f shared bits. One quantum on both planes "
        "shares %.0f bit "
        "each time: even it pulls (%+.2f), odd it pushes (%+.2f), a quarter turn between it does nothing (%.0f)"
        % (worst, most, b["even"], *f)
    )


def p2(mut=False):
    """two oscillators, x1^2/2 + x2^2/2 + g x1 x2: energy gained, and shared bits; second order: gain = p x 2"""
    out = []
    for g in (0.02, 0.05, 0.1, 0.2, 0.4):
        gain = 1 - (math.sqrt(1 + g) + math.sqrt(1 - g)) / 2
        w = (1 + g) ** 0.25, (1 - g) ** 0.25
        nu = math.sqrt((1 / w[0] ** 2 + 1 / w[1] ** 2) * (w[0] ** 2 + w[1] ** 2)) / 4  # one side's own spread
        S = (nu + 0.5) * math.log2(nu + 0.5) - (nu - 0.5) * math.log2(nu - 0.5)
        out.append((g, gain, nu - 0.5, S))
    rat = [o[1] / (2 * o[2]) if not mut else o[1] / o[3] for o in out]
    ok = (
        abs(rat[0] - 1) < 1e-3
        and abs(rat[2] - 1) < 0.02
        and all(a[3] < b[3] and a[1] < b[1] for a, b in zip(out, out[1:]))
    )
    return (
        ok,
        "two trembling things that feel each other: energy gained = chance of being stirred x its price "
        "(%.4f at weak "
        "coupling, %.2f at 0.4); more pull goes with more shared bits (%.4f to %.2f)"
        % (rat[0], rat[-1], out[0][3], out[-1][3]),
    )


# ------------------------------------------------------------ P3 to P5: the need, by quadrature
def thin(b, P, r0):
    """gap far off, and gap at the ring, for a thin ring of pull 4 pi P at r0; None if the plane would fold"""
    c = math.sqrt(1 + b * b)
    A = (c + P) ** 2 - b * b
    if r0**4 <= A:
        return None
    i = quad(lambda t: 2 * c * t / math.sqrt((1 + t * t) ** 4 - 1), 0, math.sqrt(r0 - 1))[0]
    o = quad(lambda x: (c + P) / math.sqrt(1 - A * x**4 / r0**4) / r0, 0, 1)[0]
    return 2 * (i + o), 2 * i


def ring(D0, b, r0):
    top = (math.sqrt(r0**4 + b * b) - math.sqrt(1 + b * b)) * (1 - 1e-9)
    if thin(b, top, r0)[0] < D0:
        return None
    return 0.0 if thin(b, 0.0, r0)[0] > D0 else brentq(lambda P: thin(b, P, r0)[0] - D0, 0, top)


def cdf(x):
    return 0.5 * np.array([math.erf(q / math.sqrt(2)) for q in np.atleast_1d(x)])


class Shape:
    """a neck with lines b and a ring of pull 4 pi P spread by wd round r0"""

    def __init__(s, b, P, r0, wd, n=3000, far=4000.0):
        s.b, s.P, s.r0, s.wd = b, P, r0, wd
        x = np.linspace(0, math.asinh(math.sqrt(far - 1)), n)
        t = np.sinh(x)
        r = 1 + t * t
        s.lo = float(cdf((1 - r0) / wd)[0])
        c1 = math.sqrt(1 + b * b)
        c = c1 + P * (cdf((r - r0) / wd) - s.lo)
        q = r**4 + b * b - c * c
        k = 4 - 2 * c1 * P * math.exp(-(((1 - r0) / wd) ** 2) / 2) / wd / math.sqrt(2 * PI)
        s.ok = bool((q[1:] > 0).all() and k > 0)
        if s.ok:
            f = np.r_[2 * c1 / math.sqrt(k), c[1:] / np.sqrt(q[1:]) * 2 * t[1:]] * np.cosh(x)
            s.z = np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))]
            s.r, s.t = r, t
            s.D = 2 * (s.z[-1] + c[-1] / far)

    def gap(s, r):
        return 2 * np.interp(r, s.r, s.z)


def spread(D0, b, r0, wd):
    f = lambda P: (lambda q: q.D if q.ok else 1e9)(Shape(b, P, r0, wd)) - D0
    return Shape(b, brentq(f, 0, 9, xtol=1e-8), r0, wd)


def p3(mut=False):
    q = spread(8.4, 1.11, 3.16, 0.843)
    w = spread(8.4, 1.4, 3.16, 0.843)
    F = 4 * PI * q.P * (1 if not mut else 0.5)
    least = min((4 * PI * p, r) for r in np.linspace(1.6, 5, 60) if (p := ring(8.4, 1.4, r)) is not None)
    far = [
        min(4 * PI * p for r in np.linspace(0.25 * D, 0.6 * D, 40) if (p := ring(D, 1.4, r)) is not None) / D**2
        for D in (50, 100, 200)
    ]
    ok = (
        abs(F - 76) < 0.6
        and abs(q.gap(3.16) - 3.80) < 0.02
        and abs(4 * PI * w.P - 65.6) < 0.6
        and abs(least[0] - 34) < 1
    )
    return ok, (
        "own road: %.1f half pushes x a^2 at b = 1.11 (gap there %.2f a), %.1f at 1.4: %s N, %s hbar c/a^2; a thin "
        "ring at %.1f a needs %.0f at the least; from far apart it takes %.1f x gap^2. The neck itself "
        "pulls with %.0f "
        "to %.0f"
        % (
            F,
            q.gap(3.16),
            4 * PI * w.P,
            two(lambda u: F * u["N"]),
            two(lambda u: F * u["s"]),
            least[1],
            least[0],
            far[-1],
            4 * PI * math.sqrt(2),
            4 * PI * math.sqrt(1 + 1.96),
        )
    )


def second(l, b, P=0.0, r0=3.16, wd=0.0, G=0.0, shell=None, n=130, far=400.0, mut=False):
    """lowest second changes of plane and lines together, l lobes.  wd > 0: a spread ring of pull that keeps its place.
    wd = 0: a thin shell; shell = (Q, J2) or 'like' lets it slide (energy
    sqrt((2Qh)^2 + J2/r^2), or a bare pull with flux G)
    """
    c1 = math.sqrt(1 + b * b)
    L = l * (l + 1.0)
    k0 = n * 2 // 5
    if wd:
        sh = Shape(b, P, r0, wd)
        s = np.sinh(np.linspace(0, math.asinh(math.sqrt(far - 1)), n + 1))
    else:
        s0 = math.sqrt(r0 - 1)
        s = np.r_[np.linspace(0, s0, k0 + 1), s0 * (math.sqrt(far - 1) / s0) ** (np.arange(1, n - k0 + 1) / (n - k0))]
    m = 2 * n + 3
    A = np.zeros((m, m))
    turn = lambda x: 0.5 * PI * min(1.0, x * x / 1.2)
    dr = [(-math.cos(turn(x)), math.sin(turn(x))) for x in s]
    h = 0.0
    lo, hi = s[k0 // 2], s[k0 + (n - k0) // 6]
    hat = lambda x: max(0.0, (x - lo) / (s[k0] - lo) if x <= s[k0] else (hi - x) / (hi - s[k0]))
    for i in range(n):
        H = s[i + 1] - s[i]
        ix = [i, i + 1, n + 1 + i, n + 2 + i, m - 1]
        for q in (-1 / math.sqrt(3), 1 / math.sqrt(3)):
            t = (1 + q) / 2
            x = s[i] + t * H
            r = 1 + x * x
            F = b
            c = c1
            p = p1_ = p2_ = z = 0.0
            if wd:
                u = (r - r0) / wd
                p = P * math.exp(-u * u / 2) / wd / math.sqrt(2 * PI)
                p1_ = -u / wd * p
                p2_ = (u * u - 1) / wd**2 * p
                c = c1 + P * (0.5 * math.erf(u / math.sqrt(2)) - sh.lo)
                z = float(np.interp(x, sh.t, sh.z))
            elif i >= k0:
                F, c = b + G, c1 + P
            W = math.sqrt(r**4 + F * F)
            rw = 2 * x
            zw = c * rw / math.sqrt(W * W - c * c)
            S = math.hypot(rw, zw)
            e0 = S * W
            if i < k0:
                h += H / 2 * zw
            B = np.zeros((6, 5))  # rows: dr, dr', dz, dz', lines u, u'
            for j, (v, d) in enumerate(((1 - t, -1 / H), (t, 1 / H))):
                B[:4, j] = dr[i + j][0] * v, dr[i + j][0] * d, dr[i + j][1] * v, dr[i + j][1] * d
                B[4:, 2 + j] = v, d
            if shell:
                va, vb = hat(s[i]), hat(s[i + 1])
                B[0, 4], B[1, 4] = va * (1 - t) + vb * t, (vb - va) / H
            Wr, Wb = 2 * r**3 / W, F / W
            Wrr = 6 * r * r / W - 4 * r**6 / W**3
            Wbb = 1 / W - F * F / W**3
            Wrb = -2 * r**3 * F / W**3
            a, d = rw / S, zw / S
            Y = np.array(
                [
                    [S * Wrr + p2_ * z * rw, a * Wr + p1_ * z, d * Wr, S * Wrb, p1_ * rw],
                    [a * Wr + p1_ * z, W * d * d / S, -W * a * d / S, a * Wb, p],
                    [d * Wr, -W * a * d / S, W * a * a / S, d * Wb, 0],
                    [S * Wrb, a * Wb, d * Wb, S * Wbb, 0],
                    [p1_ * rw, p, 0, 0, 0],
                ]
            )
            V = np.array([B[0], B[1], B[3], L * B[4], B[2]])
            K = V.T @ Y @ V
            if l:
                no, ta, up = rw * B[2] - zw * B[0], rw * B[0] + zw * B[2], B[5]
                g = F if not mut else 0.0
                K += (
                    L
                    / e0
                    * (
                        r * r * np.outer(no, no)
                        + g * (np.outer(ta, up) + np.outer(up, ta))
                        + r * r * np.outer(up, up)
                    )
                )
            A[np.ix_(ix, ix)] += H / 2 * K
    A[n, n] += far * (l + 1)
    if shell and shell != "like":
        Q, J2 = shell
        e = lambda y, r: math.sqrt(4 * Q * Q * y * y + J2 / r**2) / 2
        d = 1e-4
        f = e(h, r0)
        yy, rr = (e(h + d, r0) - 2 * f + e(h - d, r0)) / d / d, (e(h, r0 + d) - 2 * f + e(h, r0 - d)) / d / d
        yr = (e(h + d, r0 + d) - e(h + d, r0 - d) - e(h - d, r0 + d) + e(h - d, r0 - d)) / 4 / d / d
        A[np.ix_([k0, m - 1], [k0, m - 1])] += np.array([[yy, yr], [yr, rr]])
    keep = list(range(n + 1)) + (list(range(n + 1, 2 * n + 1)) if l else []) + ([m - 1] if shell else [])
    return float(np.linalg.eigvalsh(A[np.ix_(keep, keep)])[0])


def p4(mut=False):
    """plane and lines shaken together, with a pull that keeps its place"""
    low = lambda l, b, w: second(l, b, spread(8.4, b, 3.16, w).P, wd=w, mut=mut)
    bare = [second(0, b, mut=mut) for b in (0.95, 1.0, 1.05)]
    move = second(1, 1.2, mut=mut)
    wide = [min(low(l, b, 0.843) for l in range(4)) for b in (1.11, 1.4)]
    side = [low(1, 1.25, w) for w in (0.3, 0.7, 0.9)]
    ok = bare[0] < -1e-3 and abs(bare[1]) < 1e-3 and bare[2] > 1e-3 and abs(move) < 1e-4
    ok = ok and min(wide) > 1e-4 and side[0] < -1e-4 and side[1] < -1e-4 and side[2] > 1e-4
    return ok, (
        "test: a bare neck turns steady at b = 1 (%+.4f, %+.4f, %+.4f), and moved bodily costs %.0e. With a pull that "
        "keeps its place, spread by 0.84 a, round to 3 lobes: lowest %+.4f at b = 1.11, %+.4f at 1.4. Sideways the "
        "neck stays only if the pull is spread by 0.8 a or more: %+.4f, %+.4f, %+.4f at 0.3, 0.7, 0.9 a"
        % (*bare, move, *wide, *side)
    )


def p5(mut=False):
    k = 2 * HALF * math.sqrt(1 + 1.4**2)
    wide = 8.4 / k * (1 if not mut else 2)
    bill = 10.98 * (1 + 3 * 1.4**2)
    lines = wide**2
    own = math.sqrt((8.4 / 2 / HALF) ** 2 - 1)
    D = 100.0
    cost = 1e9
    for x in np.linspace(37, 80, 44):  # a dimple drawn down from far
        P = ring(D, 1.4, x)
        c = math.sqrt(1 + 1.96) + (P or 0.0)
        if P:
            el = (
                8
                * PI
                * c
                * c
                / x
                * quad(lambda q: (lambda w: 1 / w / (1 + w))(math.sqrt(1 - c * c * q**4 / x**4)), 0, 1)[0]
            )
            cost = min(cost, (el + 4 * PI * P * thin(1.4, P, x)[1]) / D**3)
    far = [(1 / u["sE"] / min(cost, bill / k**3)) ** (1 / 3) for u in U]
    ok = abs(wide - 1.86) < 0.01 and abs(own - 3.04) < 0.02 and cost > 0.3 and 800 < far[0] < 1300
    return ok, (
        "no pull at all: a throat %.2f a wide, with b = 1.4 and %.1f times the lines, stands between "
        "planes at rest 8.4 a "
        "apart (one of width a would ask for b = %.1f). A dimple from far apart costs %.2f half push x "
        "gap^3, so with all "
        "of E the planes can rest at most %.0e / %.0e a apart, %.0e / %.0e m"
        % (wide, lines, own, cost, *far, *(f * a for f, a in zip(far, A0)))
    )


# ------------------------------------------------------------ P6 to P9: amounts of sharing
def shared(D, L, m):
    """free field on a line, mass m: nats shared by two long blocks D apart (own lattice sum)"""
    t = (np.arange(20000) + 0.5) / 20000
    k = PI * t**3
    w = 3 * PI * t * t / 20000
    om = np.sqrt(m * m + 4 * np.sin(k / 2) ** 2)
    n = 2 * L + D
    cs = np.cos(np.outer(np.arange(n), k))
    X, Pp = (cs * w / om).sum(1) / 2 / PI, (cs * w * om).sum(1) / 2 / PI

    def ent(i):
        j = np.abs(i[:, None] - i[None, :])
        nu = np.sqrt(np.clip(np.linalg.eigvals(X[j] @ Pp[j]).real, 0.25, None))
        e = nu - 0.5
        return ((nu + 0.5) * np.log(nu + 0.5)).sum() - (e[e > 1e-14] * np.log(e[e > 1e-14])).sum()

    return 2 * ent(np.arange(L)) - ent(np.r_[0:L, L + D : n])


def kappa(D):
    x = np.array([0.3, 0.6, 1.0, 1.5, 2.1, 2.8, 3.6])
    y = np.log([shared(D, 7 * D, v / D) for v in x])
    g = np.linspace(0.02, 9, 900)
    co = np.polyfit(x, y, 4)
    f = np.where(
        g < 3.6, np.exp(np.polyval(co, g)), np.exp(np.polyval(co, 3.6) + np.polyval(np.polyder(co), 3.6) * (g - 3.6))
    )
    return (g * g * f).sum() * (g[1] - g[0]) / (2 * PI * PI)


ZETA5 = 1.0369277551433699


def p6(mut=False):
    c4 = math.gamma(2.5) * ZETA5 / (4 * PI) ** 2.5  # energy per m^3 = -c4/gap^4 a kind
    mode = -quad(lambda k: k**3 * math.log1p(-math.exp(-2 * k)), 0, 40)[0] / (16 * PI**2)
    ks = [kappa(D) for D in (4, 6, 8)]
    x = [1 / 4, 1 / 6, 1 / 8]
    kap = float(np.polyval(np.polyfit(x, ks, 2), 0))
    q = spread(8.4, 1.11, 3.16, 0.843)
    r = np.linspace(2, 6, 4001)
    g = q.gap(r)
    sm = lambda f: float(((f[1:] + f[:-1]) / 2 * np.diff(r)).sum())
    I5 = sm(4 * PI * r * r * (1 / g**5 - 1 / 8.4**5))
    I3 = sm(4 * PI * r * r / g**3)
    out = []
    for u in U:
        need = 76 * u["s"]
        full = need / (4 * c4 * I5)
        weak = need / ((1.5 / u["L"]) ** 2 / (128 * PI**2) * I3)
        out.append((full, weak, u["l5"] ** 3, 1.31e-3 * I3 * full, u["n"] / (1.31e-3 * I3 * full)))
    if mut:
        c4 *= 2
    ok = (
        abs(mode / c4 - 1) < 1e-6
        and abs(kap / 1.31e-3 - 1) < 0.12
        and all(o[0] < o[2] / 1e3 and o[1] > 1e8 * o[2] for o in out)
    )
    ok = ok and 0.5e23 < out[0][0] < 2e23 and 0.7e20 < out[1][0] < 2.5e20
    return ok, (
        "empty space's pull: energy -%.3e/gap^4 a kind (mode by mode the same); bits shared across the "
        "gap %.2e nats a "
        "kind/gap^3 (own sum; 1.31e-3 READ), so %.1f hbar c/gap a bit. The need asks for %.0e / %.0e "
        "kinds if thrown back "
        "whole, %.0e / %.0e as our plane throws them; known 11; gravity bears at most %.0e / %.0e. "
        "They'd share %.0e / %.0e "
        "nats there, 1 in %.0e / %.0e of N"
        % (
            c4,
            kap,
            c4 / 1.31e-3 * math.log(2),
            out[0][0],
            out[1][0],
            out[0][1],
            out[1][1],
            out[0][2],
            out[1][2],
            out[0][3],
            out[1][3],
            out[0][4],
            out[1][4],
        )
    )


def p7(mut=False):
    """a law that is the same all over the sky: the holder's stiffness 4 k s/(l D0) has to beat its slope at rest"""
    P1 = 76 / (4 * PI / 3 * 3**3)
    D0, D1 = 8.4, 3.8
    lack, reach, tail = [], [], []
    for u in U:
        st = 4 / (u["L"] * D0)
        top = st * D0**6 / 5 / D1**5 if not mut else P1
        lack.append(P1 / top)
        reach.append(1 / brentq(lambda m: math.log(m * P1 / st) - m * (D0 - D1), 0.5, 60))
        t = np.geomspace(0.05, 30, 4000)
        fine = 4 / t**2 * np.exp(-D0 / t) < st
        tail.append((4 / t * np.exp(-D1 / t))[fine].max() / P1)
    best = 4 / math.e / D1 / P1
    ok = (
        abs(lack[0] / 1.2e6 - 1) < 0.3
        and lack[1] > 5e8
        and 0.15 < reach[1] < reach[0] < 0.3
        and best < 1
        and max(tail) < 1e-2
    )
    return ok, (
        "if the holder is to keep our whole sky from being drawn down, empty space's pull at the throat "
        "is %.0e / %.0e times "
        "too weak (holder k = 1; as 1/k). A pull of short range stays local by itself only if it dies "
        "off within %.2f / %.2f "
        "a. The planes' own tails, 4 s/t e^(-gap/t), reach %.2f of the need at best, and %.0e / %.0e if "
        "the sky is to hold"
        % (*lack, *reach, best, *tail)
    )


def p8(mut=False):
    g = 3.8
    out = []
    for u in U:
        F = 76 * u["s"]
        Nb = u["n"] / math.log(2)
        per = F / Nb if not mut else F
        few = F * g * g
        out.append((per, F * 4.6 / Nb, u["e"] / Nb, few, Nb / few, few / 3 / u["e"], F * g / u["e"]))
    flow = 7e-20 / out[0][6]
    a, b = out
    ok = a[0] < 1e-7 and a[1] < 1e-6 and a[4] > 1e6 and b[4] > 1e9 and flow < 1e-11 and abs(a[6] / 3.7e-7 - 1) < 0.05
    return ok, (
        "spread over all N bits: %.0e / %.0e hbar c/a^2 of pull and %.0e / %.0e hbar c/a of energy a "
        "bit, where a bit of "
        "the README weighs %.2f. At hbar c/gap^2 a bit, %.0e / %.0e bits do it, 1 in %.0e / %.0e; they "
        "weigh %.0e / %.0e E. "
        "What pulls over a gap weighs at least pull x gap, %.1e / %.1e E; of the README at most 7e-20 E "
        "is there at once"
        % (a[0], b[0], a[1], b[1], a[2], a[3], b[3], a[4], b[4], a[5], b[5], a[6], b[6])
    )


def p9(mut=False):
    """F = T dS/dD"""
    out = []
    for u in U:
        F = 76 * u["s"]
        warm = F * 2 * PI / u["n"]
        own = F * 4 * PI * u["L"] / u["n"]
        least = F * 4.6 / u["n"]
        out.append((warm, own, least, 2 * u["e"] / F))
    back = [
        2 * PI * u["e"] / (4 * PI * u["L"]) / (u["s"]) * (1 if not mut else 2) for u in U
    ]  # T = 1/(4 pi l), dS = 2 pi E dx
    kel = [o[2] * HB * C / a / 1.380649e-23 for o, a in zip(out, A0)]
    ok = all(abs(o[1] - 76 * 3 / PI**2) < 0.05 for o in out) and all(abs(b - PI**2 / 2) < 1e-9 for b in back)
    return ok, (
        "at an empty hole's warmth N would have to rise by %.0e / %.0e of itself for each radius nearer; "
        "at a cold mouth "
        "nothing helps. At the only warmth a still plane has, hbar c/(4 pi l), by %.1f times itself; a "
        "weight E gives back "
        "just gravity's own push there, %.3f. If all of N came in on the way: %.0e / %.0e K"
        % (out[0][0], out[1][0], out[0][1], back[0], *kel)
    )


# ------------------------------------------------------------ P10: weight, light, stuff under tension
def p10(mut=False):
    """a hole of E on one plane; the other plane's energy in its field: clocks and lengths both"""

    def f1(D):  # v = r_h^2/(4 dist^2): clocks run (1 - v)/(1 + v), lengths (1 + v)^2; the part without D is taken off
        body = lambda v: -v * v - v**3 if not mut else 0.0  # (1 - v)(1 + v)^2 = 1 + v - v^2 - v^3; v is below
        lead = 1 if not mut else -2  # the mutant leaves the lengths out
        flat = lambda q: 4 * PI * (D * math.tan(q)) ** 2 * D / math.cos(q) ** 2
        rest = quad(lambda q: flat(q) * body(math.cos(q) ** 2 / 4 / D / D), 0, PI / 2 - 1e-9)[0]
        return rest + lead * -(PI**2) / 2 * D  # int 4 pi r^2 dr/(4 (r^2 + D^2)) = (its end) - pi^2 D/2

    whole = {D: -(f1(D + 0.01) - f1(D - 0.01)) / 0.02 for D in (3.8, 40.0)}
    byl = [u["E"] / (2 * u["L"] * a) / u["N"] for u, a in zip(U, A0)]  # E c^2/(2 l), as a wall pushes
    T = lambda rho, p, y: np.diag([rho, *p, y])
    eta = np.diag([-1.0, 1, 1, 1, 1])
    wall = T(1, (-1, -1, -1), 0)

    def push(X):  # two sources by gravity's law in five dimensions: X.w - (trace X)(trace w)/3
        return -3 * ((eta @ X @ eta * wall).sum() - (eta * X).sum() * (eta * wall).sum() / 3) * PI**2 / 2

    stuff = {
        "at rest": T(1, (0, 0, 0), 0),
        "light": T(1, (1 / 3,) * 3, 0),
        "strings along the plane": T(1, (-1 / 3,) * 3, 0),
        "a stiffer plane": T(1, (-1,) * 3, 0),
        "stiffest": T(1, (1,) * 3, 0),
    }
    v = {k: push(X) for k, X in stuff.items()}
    w = math.sqrt(1 + 1.25**2)
    bi = push(T(w - 1, (1 - w, 1 - 1 / w, 1 - 1 / w), 0)) / (w - 1)  # Born and Infeld's lines
    bend = 1 / 6 * (8 * PI) * (3 * PI / 8) / (4 * PI) / (PI**2 / 2 / (4 * PI))  # k5^2 E/6 against push/(4 pi s)
    ok = (
        abs(whole[40.0] / (PI**2 / 2) - 1) < 0.002
        and all(abs(x / (PI**2 / 2) - 1) < 1e-9 for x in byl)
        and abs(v["light"]) < 1e-12
    )
    ok = (
        ok
        and abs(v["at rest"] - PI**2 / 2) < 1e-9
        and v["stiffest"] < 0
        and v["strings along the plane"] > v["at rest"]
        and bi > 0
    )
    ok = ok and abs(bend - 1) < 1e-9
    return ok, (
        "a hole of E on the one plane pushes the other away with %.3f half pushes x a^2 at 3.8 a, %.3f "
        "far off, pi^2/2 to "
        "first order, whatever the gap; E c^2/(2 l) is the same, and so is the bending of a plane under "
        "matter (%.3f). For E "
        "(+ pushes): %s, the neck's lines at b = 1.25 %+.1f. 76 inward takes %.1f E below nought"
        % (whole[3.8], whole[40.0], bend, ", ".join("%s %+.1f" % (k, x) for k, x in v.items()), bi, 76 / (PI**2 / 2))
    )


# ------------------------------------------------------------ P11 to P13: what keeps a pull at its place
def p11(mut=False):
    """the same slope draws the bond inward; a single bond let go at rest at 3 a, in the shape of P3"""
    q = spread(8.4, 1.11, 3.16, 0.843)
    g = q.gap
    r, p, t, dt = 3.16, 0.0, 0.0, 0.002
    sl = lambda r: (g(r + 0.02) - g(r - 0.02)) / 0.04 * (1 if not mut else -1)
    grow = all(sl(x) > 0 for x in np.linspace(1.1, 60, 200))
    f0 = sl(3.16)
    while r > 1.05 and t < 50:
        p -= dt * g(r) * sl(r) / math.sqrt(g(r) ** 2 + p * p)
        r += dt * p / math.sqrt(g(r) ** 2 + p * p)
        t += dt
    ok = grow and 2 < t < 10
    return ok, (
        "the gap widens at every step outward, so all that pulls is drawn inward, by pull x slope: %.0f "
        "half pushes x a^2 "
        "at the ring. Let go at rest at 3.2 a, a bond is in the throat after %.1f clocks" % (76 * f0, t)
    )


def p12(mut=False):
    K = quad(lambda t: 2 * t / math.sqrt((1 + t * t) ** 4 - 1), 0, math.sqrt(2.0))[0]
    out = []
    for b in (1.1, 1.25, 1.4):
        c = math.sqrt(1 + b * b)
        P = (4.2 - c * HALF) / (HALF - K)
        G = -b + math.sqrt(b * b + P * P + 2 * c * P)
        out.append((G / P, second(0, b, P, 3.0, G=G, shell="like"), second(1, b, P, 3.0, G=G, shell="like"), G / b))
    e = math.sqrt(4 * PI / 137.036)
    same = [e * math.sqrt(u["s"]) / u["s"] / (e / math.sqrt(u["s"])) for u in U]
    cnt = [76 * u["s"] / (e * math.sqrt(u["s"])) for u in U]
    newt = [e * math.sqrt(u["s"]) * HB * C / a / a for u, a in zip(U, A0)]
    sign = 1 if not mut else -1
    ok = all(1.04 < o[0] < 1.05 and sign * o[1] < -1e-3 and o[2] < -1e-3 for o in out) and all(
        abs(x - 1) < 1e-9 for x in same
    )
    return ok, (
        "bonds whose ends push as like poles do stand still if the push is %.3f to %.3f of the natural "
        "one, at any distance; "
        "and there they are on a hilltop, round (%+.3f) and sideways (%+.3f). They'd need %.0f times the "
        "neck's lines. By 676's law "
        "a line's draw e sqrt(push) is just the even case, 1.000: %.1e / %.1e N each, so %.0e / %.0e "
        "charges; we have 15,800"
        % (out[-1][0], out[0][0], out[1][1], out[1][2], out[1][3], *newt, *cnt)
    )


def p13(mut=False):
    out = []
    for b in (1.05, 1.25, 1.4):
        P = ring(8.4, b, 3.0)
        c = math.sqrt(1 + b * b)
        W = 81 + b * b
        h = thin(b, P, 3.0)[1] / 2
        x = 6 * (math.sqrt(W - c * c) - math.sqrt(W - (c + P) ** 2))
        E = 2 * h * P + x
        Q = math.sqrt(P * E / 2 / h)
        out.append(
            (
                4 * PI * E,
                math.sqrt(x / E),
                second(0, b, P, 3.0, shell=(Q, x * E * 9 * (1 if not mut else -0.2))),
                4 * PI * P,
                2 * h,
            )
        )
    E, v, low, F, g = out[1]
    ga2 = 1 / (1 - v * v)
    life = 6 * PI * g * ga2 / (F * (v * v / 3) ** 2)
    most = [F * math.sqrt(ga2) * u["s"] * g * g for u in U]
    ok = all(o[2] > 1e-3 for o in out) and 0.6 < v < 0.85 and 30 < life < 100
    return ok, (
        "bonds that circle the throat at 3 a and %.2f of light's speed: round, steady (%+.3f to %+.3f). "
        "They weigh %.0f "
        "half pushes x a^3, %s E, and lose their swing in some %.0f clocks x their number. At most %.0e "
        "/ %.0e fit, so %.0e / "
        "%.0e clocks; the shortest write is %.0e / %.0e"
        % (v, out[0][2], out[2][2], E, two(lambda u: E * u["sE"]), life, *most, *(life * m for m in most), *SHORT)
    )


def p14(mut=False):
    P, r0 = 76 / 4 / PI, 3.16
    n = 4000
    far = 40.0
    dx = far / n
    r = np.arange(n + 1) * dx
    u = np.zeros(n + 1)
    old = u.copy()
    k = int(round(r0 / dx))
    dt = dx
    rise = None
    src = P / r0 / dx  # r x height, waves at light's speed
    T = 25.0
    for i in range(int(T / dt)):
        new = np.zeros_like(u)
        new[1:-1] = u[2:] + u[:-2] - old[1:-1]
        new[k : k + 2] += src * dt * dt / 2
        old, u = u, new
        if rise is None and u[k] > 0.999 * P:
            rise = (i + 1) * dt
    ut, ur = (u - old) / dt, np.diff(u) / dx
    m = r[1:] > 12
    wave = 4 * PI * float((ut[1:][m] ** 2 / 2 + ur[m] ** 2 / 2).sum() * dx) * 2
    want = 4 * PI * P * P / r0 * (1 if not mut else 2)
    rim = 10.98 * 0.25**3
    slow = 2 * 4 * PI * P * P / rim
    ok = abs(rise - 2 * r0) < 0.1 and abs(wave / want - 1) < 0.02 and 3e3 < slow < 1e4
    return ok, (
        "a pull put on at one go draws the planes down in %.1f clocks, once light has crossed the ring, "
        "and then they stand; "
        "half its work, %.0f half pushes x a^3 = %s E, runs off as waves. The neck's rim is only %.2f "
        "high at b = 1.25, so the "
        "pull should come on over %.0e clocks or more"
        % (rise, wave, two(lambda u: wave * u["sE"], "%.1e"), rim, slow)
    )


def swarm(N, T, spin, dt=0.1, seed=5, b=1.25, D0=8.4, Qt=8.0, soft=0.35):
    """N bonds round a neck that may move; the planes follow at once, small slopes but for the neck's own shape"""
    rng = np.random.default_rng(seed)
    c1 = math.sqrt(1 + b * b)
    q = Qt / N
    s = np.linspace(0, 30, 20001)
    r = 1 + s * s
    f = np.r_[1.0, 2 * s[1:] / np.sqrt(r[1:] ** 4 - 1)]
    I = np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * s[1])]
    n = rng.normal(size=(N, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    x = np.clip(rng.normal(3, 0.5, N), 1.6, None)[:, None] * n
    e = np.cross(n, rng.normal(size=(N, 3)))
    e /= np.linalg.norm(e, axis=1)[:, None]
    live = np.ones(N, bool)
    xn, pn = np.zeros(3), np.zeros(3)
    g, p, inert = np.full(N, 3.5), np.zeros((N, 3)), 10.98 * (1 + 3 * b * b) / 4 / PI

    def field(g):
        P = np.where(live, q * q * g / np.sqrt((q * g) ** 2 + (p**2).sum(1)), 0.0)
        d = x[:, None] - x[None]
        i = 1 / np.sqrt((d**2).sum(2) + soft**2)
        np.fill_diagonal(i, 0)
        dn = x - xn
        rn = np.linalg.norm(dn, axis=1)
        g = np.clip(D0 + 2 * c1 * (np.interp(np.sqrt(np.clip(rn, 1, None) - 1), s, I) - HALF) - 2 * i @ P, 0.05, None)
        own = (2 * c1 / np.sqrt(np.clip(rn**4 - 1, 1e-3, None)) / rn)[:, None] * dn
        return g, P, 2 * ((i**3 * P)[:, :, None] * d).sum(1) + own, (P[:, None] * own).sum(0), rn

    for _ in range(80):
        g, P, gr, fn, rn = field(g)
        p = (
            spin
            * np.sqrt(P * np.clip((gr * n).sum(1), 0, None) * rn * np.sqrt((q * g) ** 2 + (p**2).sum(1)))[:, None]
            * e
        )
    log = []
    for k in range(int(round(T / dt)) + 1):
        if k % int(round(2 / dt)) == 0:
            log.append((k * dt, live.mean(), float(np.linalg.norm(xn))))
        p = p - dt / 2 * P[:, None] * gr
        pn = pn + dt / 2 * fn
        x = np.where(live[:, None], x + dt * p / np.sqrt((q * g) ** 2 + (p**2).sum(1))[:, None], x)
        xn = xn + dt * pn / inert
        g, P, gr, fn, rn = field(g)
        p = p - dt / 2 * P[:, None] * gr
        pn = pn + dt / 2 * fn
        live = live & (rn > 1.05)
    return log


def p15(mut=False):
    rest, turn = swarm(150, 12, 0.0 if not mut else 1.0), swarm(150, 60, 1.0)
    half = next((t for t, f, _ in rest if f < 0.5), 99)
    gone = next((t for t, f, _ in rest if f < 0.02), 99)
    off = next((t for t, _, d in turn if d > 1.5), 99)
    ok = half <= 6 and gone <= 12 and turn[5][1] > 0.9 and off < 60
    return ok, (
        "150 bonds let go at rest: half are in the throat after %.0f clocks, all after %.0f. Set "
        "circling, %.0f in 100 are left after "
        "10 and %.0f after 60, but the neck has left their middle after %.0f (200 to 1,200 bonds, "
        "w/nb.py, nbf.py: after 20 to 90)"
        % (half, gone, 100 * turn[5][1], 100 * turn[-1][1], off)
    )


CHECKS = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15]


def main(argv):
    t = time.time()
    bad = 0
    mut = "--mutants" in argv
    for f in CHECKS:
        try:
            ok, msg = f(True) if mut else f()
        except Exception as e:  # a mutant may break the sum outright
            ok, msg = False, "breaks: %s" % type(e).__name__
            if not mut:
                raise
        good = ok if not mut else not ok
        bad += not good
        print(
            "%s %s: %s"
            % (
                f.__name__.upper(),
                ("holds" if ok else "FAILS") if not mut else ("caught" if not ok else "MISSED"),
                msg if not mut else (f.__doc__ or f.__name__).split("\n")[0],
            )
        )
    print(
        "%d of %d %s, %.0f s"
        % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks hold", time.time() - t)
    )
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
