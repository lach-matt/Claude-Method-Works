#!/usr/bin/env python3
"""CHECK-TURN-823: second reader's own sums on TURN-823 (item 823).  Own code, own roads; numpy, scipy.

Units: the hole's radius c = 1, light speed 1 (a clock is 1), s = half a plane's push = 1.  Space of the still hole by
proper height y over its face: dy^2 + (1 + y^2) dOmega_3, clocks N = y/sqrt(1 + y^2).  E = pi^2 s c^2 ell.
exact:    c1, c3, c11, c12 (its algebra), c15
computed: c2, c4 to c10 (a thin light sheet with 676's lines; the second change of its energy worked from the
    embedding,
          sheet and lines both free, any lobes), c13, c14 (a thin skin round a room, five-dimensional law \
          derived afresh)
estimate: c10's amounts, c16
READ:     c = 8.5e-18, 2.1e-16 m; ell = 0.667 nm, 10.607 um; planes 3e-23 to 1e-19, 4e-21 to 1e-19 m thick (MEET-742);
          gap's wave 5e-14, 3e-11 m (GAP-769); 1e-25 E of README on the way at once (LACK-769); 7e27 quanta
          (CHECK-NEAR-793); CORE-792's holds 0.29, -0.86; its check's 1.53; light 76, 99, 92 and 26 with 29 (LACK-769)
assumed:  Einstein's law in the bulk; the planes' depth held far away; rings of weight that keep their place
Closed here: how shares are found or read; coupled sides; quiet states of light.
Run: --selftest, --mutants, or no argument for both.
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.sparse import bmat, diags
from scipy.sparse.linalg import eigsh, spsolve

PI = math.pi
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
LA = [e / c for c, e in SIZE]                                       # ell/c
NARROW = ((1.0058, 1.25), (1.0254, 1.25))                           # waist, lines: planes 1.2 and 2 c apart
WIDE = ((1.531, 1.4), (1.6, 1.25), (1.72, 1.25))


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------------------------------------ the sheet, afresh
def spot(y, th, hole):
    """radius, its slope, clocks and the first two slopes of ln(clocks), by height"""
    if hole:
        r = np.sqrt(1 + y * y)
        return r, y / r, y / r, 1 / y - y / r**2, -1 / y**2 - 1 / r**2 + 2 * y * y / r**4, 1 / r**3
    return y, 1.0 + 0 * y, 1.0 + 0 * y, 0 * y, 0 * y, 0 * y


def bump(rho, ring):
    return ring[0] * rho**2 * np.sin(PI * np.clip((rho - ring[1]) / (ring[2] - ring[1]), 0, 1)) ** 2 if ring else 0.0


def shape(r0, b, hole=True, far=60.0, ring=None):
    """from the waist out; energy per length N (sqrt(rho^4 + Q^2) + load)"""
    Q = b * r0 * r0

    def rhs(s, u):
        y, th, al = u
        r, r1, N, n1, _, _ = spot(y, th, hole)
        st, ct = math.sin(th), math.cos(th)
        rho = r * st
        w2 = rho**4 + Q * Q
        g, ny, nt = 2 * rho**4 / w2, -math.sin(al), math.cos(al) / r
        turn = ny * (n1 + g * r1 / r) + nt * g * ct / st + bump(rho, ring) / math.sqrt(w2) * ny * n1
        return [math.cos(al), math.sin(al) / r, turn - r1 / r * math.sin(al)]
    end = lambda s, u: u[0] - far
    end.terminal = True
    y0 = math.sqrt(r0 * r0 - 1) if hole else r0
    return solve_ivp(rhs, (0, 20 * far), [y0, PI / 2, -PI / 2], rtol=1e-10, atol=1e-12, events=end, dense_output=True,
                     method="DOP853", max_step=0.5 if ring else np.inf)


def gap(r0, b, hole=True, far=2000.0, ring=None):
    """the planes' distance far off, in flat measure"""
    y, th, al = shape(r0, b, hole, far, ring).y[:, -1]
    r = math.sqrt(1 + y * y) if hole else y
    e = (r + y) / 2 if hole else y
    z, x = e * math.cos(th), e * math.sin(th)
    de, dt = e / r * math.cos(al), math.sin(al) / r
    return 2 * (z + x * (de * math.cos(th) - x * dt) / (de * math.sin(th) + z * dt))


class Shake:
    """second change of the energy for l lobes: phi along the normal, a the lines' own shift (both free)"""

    def __init__(self, r0, b, hole=True, far=60.0, n=600, ring=None):
        so, Q = shape(r0, b, hole, far, ring), b * r0 * r0
        S, h0 = so.t[-1], min(math.sqrt(r0 * r0 - 1) if hole else 1.0, 1.0)
        s = h0 * np.sinh(np.linspace(0, math.asinh(S / h0), n + 1))
        s[-1] = S

        def f(x):
            y, th, al = so.sol(x)
            r, r1, N, n1, n2, r2 = spot(y, th, hole)
            st, ct = np.sin(th), np.cos(th)
            rho = r * st
            w = np.sqrt(rho**4 + Q * Q)
            g, ny, nt = 2 * rho**4 / w**2, -np.sin(al), np.cos(al) / r
            Hn = ny**2 * n2 + nt**2 * r * r1 * n1
            lr = ny * r1 / r + nt * ct / st
            Hl = ny**2 * (r2 / r - (r1 / r) ** 2) - 2 * ny * nt * r1 / r * ct / st + nt**2 * (r1 * r1 - 1 / st**2)
            Nn, lw, m = ny * n1, g * lr, bump(rho, ring) + 0 * r
            k, W1 = Nn + lw + m / w * Nn, Nn + lw
            U2 = N * w * (r2 / r - 2 * k * W1 + Hn + g * Hl + (4 * g - 2 * g * g) * lr**2 + W1**2) + m * N * \
            (Hn + Nn**2)
            return dict(N=N, rho=rho, w=w, U2=U2, C=N * Q / w * (Nn - k - lw), y=y, m=m, s=x)
        self.s, self.A, self.B = s, f(s), f((s[1:] + s[:-1]) / 2)
        self.h = np.diff(s)
        self.wt = np.zeros(n + 1)
        self.wt[1:] += self.h / 2
        self.wt[:-1] += self.h / 2

    def stiff(self, c):
        d = np.zeros(len(self.s))
        d[1:] += c / self.h
        d[:-1] += c / self.h
        return diags([-c / self.h, d, -c / self.h], [-1, 0, 1], format="csc")

    def mats(self, l, waist="free", spring=0.0, loose=False):
        A, B, L, t, n = self.A, self.B, l * (l + 1), self.wt, len(self.s)
        K = self.stiff(B["N"] * B["w"]) + diags(t * (A["N"] * A["rho"] ** 2 * L / A["w"] + A["U2"] + spring))
        M, keep = diags(t * A["w"] / A["N"]), np.ones(n, bool)
        if l:
            K2 = self.stiff(L * B["N"] * B["rho"] ** 2 / B["w"])
            K2 = K2 + diags(t * A["N"] * A["rho"] ** 4 / A["w"] ** 3 * L * L)
            K = bmat([[K, diags(t * A["C"] * L)], [diags(t * A["C"] * L), K2]])
            M = bmat([[M, None], [None, diags(t * L * A["rho"] ** 2 / (A["N"] * A["w"]))]])
            keep = np.ones(2 * n, bool)
            keep[-1] = False
        keep[0], keep[n - 1] = waist == "free", loose
        i = np.where(keep)[0]
        return K.tocsc()[i][:, i], M.tocsc()[i][:, i]

    def low(self, l, sig=None, **kw):
        K, M = self.mats(l, **kw)
        e, v = eigsh(K, k=1, M=M, sigma=sig if sig else (-60.0 if self.s[1] < 0.02 else -3.0), which="LM")
        return float(e[0]), v[:, 0], K, M

    def grow(self, l, **kw):
        e = self.low(l, **kw)[0]
        return math.sqrt(-e) if e < -1e-6 else 0.0

    def along(self):
        """the hole moved by one along the depth, the planes held far off: force for a unit, s c"""
        K, _ = self.mats(0, waist="kept", loose=True)
        x = np.zeros(K.shape[0])
        x[-1] = 1
        x[:-1] = spsolve(K[:-1][:, :-1].tocsc(), -K[:-1, -1].toarray().ravel())
        return 8 * PI * float(x @ (K @ x))


# ------------------------------------------------------------------------------------------------------- the checks
def c1(mut=False):
    """the floor, any still round shape: rays' law from Ricci, then the least of the bill"""
    rng, worst, slip = np.random.default_rng(5), {}, 0.0
    for D in (4, 5, 8):
        n, lo = D - 2, 9.0
        for i in range(40):
            w = 10 ** rng.uniform(-2, 0) if i else 1e-3
            a, c, x0 = rng.uniform(-0.4, 0.4) if i else 0.0, rng.uniform(0.2, 2), rng.uniform(-1, 1)
            x = np.sinh(np.linspace(-12, 12, 60001)) * 1e-3
            r1 = np.tanh(x / w) + a * np.exp(-((x - x0) / c) ** 2) * (x - x0)
            r = np.concatenate([[0], np.cumsum((r1[1:] + r1[:-1]) / 2 * np.diff(x))])
            r += 1 - r.min()
            rise = np.maximum(np.diff(r1), 0) if not mut else np.diff(r1)       # only what lies below nought
            lo = min(lo, 2 * np.sum((r[1:] ** (n - 1) + r[:-1] ** (n - 1)) / 2 * rise))
        worst[D] = lo
        l, h = 0.3, 1e-3                                             # R_kk = -n r''/r along the ray, clocks N any
        N, R = (lambda z: 1 + 0.3 * math.tanh(z)), (lambda z: math.sqrt(1 + z * z))
        d = lambda f, z: (f(z + h) - f(z - h)) / 2 / h
        dd = lambda f, z: (f(z + h) - 2 * f(z) + f(z - h)) / h / h
        ric = (N(l) * dd(N, l) + n * N(l) * d(N, l) * d(R, l) / R(l)) / N(l) ** 4 + (
            -dd(N, l) / N(l) - n * dd(R, l) / R(l)) / N(l) ** 2
        slip = max(slip, abs(ric + n * d(lambda z: d(R, z) / N(z), l) / N(l) / R(l)))
    ok = all(near(v, 4, 0.02) for v in worst.values()) and slip < 1e-4
    return ok, "what lies below nought, least of 40 shapes each in 4, 5, 8 dimensions: %.3f, %.3f, %.3f E x " \
        "(width/c)^(D-3)" \
        ", any clocks; weight above nought elsewhere on the ray takes nothing off it" % tuple(worst.values())


def c2(mut=False):
    """the collar's shape, own equation"""
    ok, rows = near(gap(1.0, 1.0, False), 2.6220576 * math.sqrt(2), 1e-6), []
    for D, b in ((1.2, 1.0), (1.2, 1.4), (2.0, 1.0), (2.0, 1.4)):
        r0 = 1 + brentq(lambda x: gap(1 + x, b) - D, 1e-3, 0.08, xtol=1e-7)
        so = shape(r0, b, True, math.sqrt(8))
        y = so.sol(np.linspace(0, so.t[-1], 20001))[0]
        T = 2 * np.trapezoid(np.sqrt(1 + y * y) / y, dx=so.t[-1] / 20000) * (1 if not mut else 1.2)
        rows.append((D, b, math.sqrt(1 - 1 / r0**2), r0, T))
    want = ((0.13, 1.008, 10.2), (0.10, 1.005, 10.7), (0.26, 1.036, 8.6), (0.20, 1.021, 9.2))
    ok = ok and all(near(a[2], w[0], 0.05) and abs(a[3] - w[1]) < 1e-3 and near(a[4], w[2], 0.01)
                    for a, w in zip(rows, want))
    thick = [1e-19 / (0.1 * c) for c, _ in SIZE]
    return ok, "gap, lines: pace, waist, clocks: " + "; ".join("%.1f, %.1f: %.2f, %.4f, %.1f" % v for v in rows) + \
        ".  The thickest plane is %.2f, %.3f of the 0.1 c it stands off" % tuple(thick)


def c3(mut=False):
    """nothing below nought on it, for light and for clocks"""
    rng, low, own = np.random.default_rng(2), 9.0, 0.0
    for _ in range(4000):                                            # 676's stress: weight e, along -e, across -1/e
        b = rng.uniform(0, 2)
        e, a = math.sqrt(1 + b * b), rng.uniform(0, PI)
        low = min(low, e - e * math.cos(a) ** 2 - (1 / e if not mut else 2 * e) * math.sin(a) ** 2)
    y, h = 0.1, 1e-4                                                 # the hole's outside: clocks' own law is nought
    N, r = (lambda z: z / math.sqrt(1 + z * z)), (lambda z: math.sqrt(1 + z * z))
    own = ((r(y + h / 2) ** 3 * (N(y + h) - N(y)) - r(y - h / 2) ** 3 * (N(y) - N(y - h))) / h / h) / r(y) ** 3
    return low > -1e-12 and abs(own) < 1e-3, "on 676's plane every ray meets %.0e or more (b^2 sin^2/root(1 + " \
        "b^2)); " \
        "outside the hole the clocks' source is %.0e: they turn since the way leaves the weight again" % (low, own)


def c4(mut=False):
    """the sum with lobes, against what is known without it or with a tiny hole (CORE-792, C6)"""
    bare = 1 / Shake(1.0, 0.0, False).grow(0)
    zero = Shake(1.0, 1.25, False).low(1, sig=-1.0)[0]
    out = []
    for b in (1.25, 1.4):
        k = Shake(10.0, b, far=600.0, n=1500)
        e, v, K, M = k.low(1, sig=-0.005)
        v = v / v[0]
        out += [8 * PI / 3 * float(v @ (K @ v)) * 10, Shake(10.0, b, far=3000.0, n=1500).along() * 10]
    ok = near(bare, 0.875, 2e-3) and abs(zero) < 1e-4 and abs(out[0] - 0.29) < 0.05 and abs(out[1] + 0.86) < 0.05
    ok = ok and out[2] < 0 < out[3] and abs(3 * out[0] + out[1]) < (0.12 if not mut else 0.01)
    return ok, "bare tube e-fold %.3f; moved bodily %.0e; a hole of a tenth: sideways, along %.2f, %.2f (record " \
        "0.29, " \
        "-0.86), at b = 1.4 %.2f, %.2f" % (bare, zero, *out)


def c5(mut=False):
    """the narrow collar: round, sideways, lumps; and the beads' road for the round one"""
    rows = [[Shake(*v).grow(l) for l in range(0, 11)] for v in NARROW]
    ok = near(rows[0][0], 0.97, 0.01) and near(rows[0][1], 0.956, 0.01) and near(rows[1][1], 0.849, 0.01)
    ok = ok and rows[0][8] > 0.5 and rows[1][4] > 0.4 and rows[1][5] == 0
    bead = beads(1.0058, 1.25)
    ok = ok and near(bead if not mut else 1 - bead, rows[0][0], 5e-3)
    return ok, "growth a clock, 0 (round), 1 (sideways), 2, 3 ... lobes: %s with planes 1.2 c apart, %s with 2 " \
        "c; round " \
        "by beads %.3f" % (*(", ".join("%.2f" % x for x in r if x) for r in rows), bead)


def beads(r0, b, n=400, far=30.0):
    """a chain of beads, the energy itself differenced twice"""
    so, Q = shape(r0, b, True, far), b * r0 * r0
    h0 = math.sqrt(r0 * r0 - 1)
    s = h0 * np.sinh(np.linspace(0, math.asinh(so.t[-1] / h0), n + 1))
    y, th, _ = so.sol(s)
    r = np.sqrt(1 + y * y)
    P = ((r + y) / 2)[:, None] * np.stack([np.sin(th), np.cos(th)], 1)
    p = np.concatenate([P[:-1], P[1:]], 1)

    def seg(p):
        x, z = (p[:, 0] + p[:, 2]) / 2, (p[:, 1] + p[:, 3]) / 2
        u = 1 / (4 * (x * x + z * z))
        return (1 - u) * np.sqrt(((1 + u) * x) ** 4 + Q * Q) * np.hypot(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])
    T = np.gradient(P, axis=0)
    T[0] = [0, 1]
    nr = np.stack([-T[:, 1], T[:, 0]], 1) / np.hypot(T[:, 0], T[:, 1])[:, None] / (1 + 1 / (4 *
        (P**2).sum(1)))[:, None]
    H, e = np.zeros((n + 1, n + 1)), 1e-3 * np.hypot(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])
    v = [np.concatenate([nr[:-1], 0 * nr[1:]], 1) * e[:, None], np.concatenate([0 * nr[:-1], nr[1:]], 1) * e[:, None]]
    i = np.arange(n)
    for a in (0, 1):
        for c in (0, 1):
            q = (seg(p + v[a] + v[c]) - seg(p + v[a] - v[c]) - seg(p - v[a] + v[c]) + seg(p - v[a] - v[c])) / \
            (4 * e * e)
            np.add.at(H, (i + a, i + c), q)
    d = np.diff(s)
    wt = np.zeros(n + 1)
    wt[1:] += d / 2
    wt[:-1] += d / 2
    m = 1 / np.sqrt(wt * np.sqrt((r * np.sin(th)) ** 4 + Q * Q) * r / y)[:n]
    return math.sqrt(-eigh(m[:, None] * H[:n, :n] * m[None], eigvals_only=True, subset_by_index=[0, 0])[0])


def c6(mut=False):
    """the wide one slides off sideways, and no width holds in every way by itself"""
    side = [(Shake(*v).grow(0), Shake(*v).grow(1), Shake(*v).grow(2)) for v in WIDE]
    ok = all(r[2] == 0 and 0.05 < r[1] < 0.13 for r in side) and side[0][0] == side[2][0] == 0
    seen, first = 0, {}
    for b in (1.05, 1.15, 1.25):
        for r0 in (1.7, 2.0, 2.5, 3.0, 3.6, 4.5):
            k = Shake(r0, b, far=60 * r0, n=500)
            a = k.grow(0) == 0 and k.low(1, sig=-0.5)[0] > 0
            if a and b not in first:
                first[b] = r0
            seen += a and (Shake(r0, b, far=300.0).along() > 0 or mut)
    ok = ok and seen == 0 and len(first) == 3
    al = Shake(2.6, 1.05, far=300.0).along()
    mid = [Shake(*v, far=300.0).along() for v in NARROW + WIDE]
    ok = ok and min(mid) > 0
    off = [math.sqrt(PI**2 * v / -al) for v in LA]
    return ok, "waist 1.53, 1.6, 1.72 c: round %.2f, %.2f, %.2f, sideways %.3f, %.3f, %.3f a clock (e-fold %.0f " \
        "to %.0f " \
        "clocks), no lumps.  Held round and sideways from a waist of %s (b = 1.05, 1.15, 1.25; tried), and " \
        "there the hole " \
        "drops out along the depth, e-fold %.0e, %.0e clocks.  Narrow and wide hold it there: %s s c" % (*(r[0]
        for r in side), *(r[1] for r in side),
                                                              1 / side[0][1], 1 / side[2][1], first, *off, ", " \
                                                              "".join("%.1f" % v for v in mid))


def c7(mut=False):
    """planes 1.2 to 2 c apart with these lines: no second waist, so outward it opens for good; the wide one is K5's"""
    g = {}
    for Q in (1.0159, 1.2645, 1.4137):
        g[Q] = [gap(r0, Q / r0**2) for r0 in (1.0058, 1.03, 1.1, 1.3, 1.6, 2, 3, 6, 12)]
    ok = all(np.all(np.diff(v) > 0) for v in g.values()) and all(v[3] > (2 if not mut else 4) for v in g.values())
    sl = lambda r0, b: gap(r0 + 1e-3, b * (r0 / (r0 + 1e-3)) ** 2) - gap(r0 - 1e-3, b * (r0 / (r0 - 1e-3)) ** 2)
    st = [brentq(lambda r: sl(r, b), 1.4, 2) for b in (1.25, 1.4)]
    ok = ok and near(st[1], 1.53, 2e-3)
    return ok, "gap for waists 1.006 to 12 c at one count of lines: %s: one still shape only, a hilltop.  Round " \
        "it stands " \
        "from %.2f, %.2f c (b = 1.25, 1.4): the second is CHECK-CORE-792's 1.53" % (
            ", ".join("%.1f" % v for v in g[1.2645]), *st)


def c8(mut=False):
    """how far out something quite stiff may grip and still hold the narrow one"""
    out = []
    for r0, b in NARROW:
        for l in (0, 1):
            f = lambda S: Shake(r0, b, far=S, n=250).low(l, sig=-60.0)[0]
            y0 = math.sqrt(r0 * r0 - 1)
            out.append(brentq(f, y0 + 0.03, 1.5, xtol=1e-3))
    ok = all(near(a, w, 0.03) for a, w in zip(out, (0.197, 0.198, 0.429, 0.437) if not mut else (1, 1, 1, 1)))
    return ok, "a grip without give at a height of %.2f, %.2f c (round, sideways; planes 1.2 c apart) or %.2f, " \
        "%.2f c (2 c) " \
        "just holds; farther out nothing does.  792's ring lies from 1.5 waists on" % tuple(out)


def c9(mut=False):
    """the ring drawn by the hole itself, on the wide one"""
    rows, bad = [], 0
    for (r0, b), m in zip(WIDE, (150, 100, 60)):
        ring = (m if not mut else 5, 1.5 * r0, 4 * r0)
        k = Shake(r0, b, ring=ring)
        bad += max(k.grow(l) for l in range(5)) > 0
        w = 4 * PI * float(np.sum(k.wt * k.A["m"]))
        rows.append((*(w / (PI**2 * v) for v in LA), gap(r0, b, far=80.0, ring=ring)))
    far = Shake(1.6, 1.25, ring=(400, 3 * 1.6, 5 * 1.6)).grow(1)
    fall = (2.75 * 1.6) ** 2
    return bad == 0 and far > 0.05, "weights that keep their place 1.5 to 4 waists out hold it, 0 to 4 lobes: " \
        "%s E on each " \
        "plane, planes then %.1f to %.1f c apart.  At 3 to 5 waists four times as much still leaves %.2f a " \
        "clock.  Let go, " \
        "the ring falls in after some %.0f clocks" % ("; ".join("%.0e, %.0e" % r[:2] for r in rows),
        rows[2][2], rows[0][2],
                                                     far, fall)


def c10(mut=False):
    """what a hold on the narrow one has to be, and what the record has"""
    need = []
    for r0, b in NARROW:
        k = Shake(r0, b, n=350)
        y0 = math.sqrt(r0 * r0 - 1)
        f = lambda q: k.low(0, spring=q * np.exp(-(k.A["y"] - y0) / y0) * k.A["rho"] ** 2)[0]
        need.append(brentq(f, 1, 60, xtol=1e-2))
    ok = near(need[0], 16.3, 0.05) and near(need[1], 6.7, 0.05)
    kept = max(Shake(*v).grow(l, waist="kept") for v in NARROW + WIDE for l in (0, 1, 2, 4, 8, 10))
    if mut:
        kept = Shake(*NARROW[0]).grow(1)
    push = [2 / v / 0.1 for v in LA]                                 # one need, over the height
    slow = [w / c for w, (c, _) in zip((5e-14, 3e-11), SIZE)]
    lit = [1e-25 * PI**2 * v / (4 * PI * 0.2 * 0.1**2) for v in LA]  # README's light: energy at once, over the waist
    ok = ok and kept == 0 and need[1] / push[0] > 1e7 and min(slow) > 1e3 and max(lit) < 1e-9
    return ok, "needed within the height of the waist: %.0f, %.1f s/c, against every lobe up to 10 or 4.  " \
        "Planes' gap field: " \
        "%.0e, %.0e s/c, answers in %.0e, %.0e clocks.  README's own light %.0e, %.0e.  Waist kept in place, " \
        "lines free: " \
        "nothing grows, 0 to 10 lobes, narrow and wide" % (*need, *push, *slow, *lit)


def c11(mut=False):
    """the filled room's skin: weight nought, and whose faces its push belongs to"""
    q = 1e-3
    r = 1 / math.sqrt(1 - q * q)
    h = 1 / r**4                                                     # one share: both sides at pace q
    fi, fo = 1 - h * r * r, 1 - 1 / r**2
    weight, push = 3 * (math.sqrt(fi) - math.sqrt(fo)) / r, (1 / r**3 + h * r) / q  # x 8 pi G
    out, inn = 1.0, h / math.sqrt(h)                                 # pull of the hole's face; of the room's own edge
    edge = 1 / math.sqrt(h)
    both = (out + (inn if not mut else 0)) / q                       # heat x bits by the skin's own clock, x 8 pi G
    ell2 = [v**2 for v in LA]
    return abs(weight) < 1e-6 and near(push, both, 1e-5) and near(edge, 1, 1e-5), "weight %.0e, push %.1f = " \
        "heat x bits of " \
        "the hole's face, %.1f, and of the filling's own edge (radius %.6f c), %.1f: no white face in it.  The " \
        "filling is " \
        "%.0e, %.0e times the bulk's own constant, with the other sign" % (weight, push, out / q, edge, inn / q, *ell2)


def c12(mut=False):
    """round motion by the skin's weight: over nought it swings, under nought it runs off, ever faster toward nought"""
    q, rows = 0.05, []

    def rate2(share, w):
        r = 1 / math.sqrt(1 - q * q)
        h = share * (1 - q * q) / r**2
        a, fi1, fi2, fo1, fo2 = math.sqrt(1 - h * r * r), -2 * h * r, -2 * h, 2 / r**3, -6 / r**4
        F1 = fi1 / 2 / a - fo1 / 2 / q
        F2 = fi2 / 2 / a - fi1**2 / 4 / a**3 - fo2 / 2 / q + fo1**2 / 4 / q**3
        e = (a - q) / r
        e1 = (F1 - e) / r
        e2 = -(4 + 3 * w) * e1 / r
        return -q * q * (F2 - 2 * e1 - r * e2) / (1 / a - 1 / q)
    for x in (5e-4, 5e-6):
        rows.append((rate2(1 - x, 0.5 / q**2), rate2(1 + x, 0.5 / q**2)))
    r, w, nudge = 1 / math.sqrt(1 - q * q), 0.5 / q**2, []            \
        # weight exactly nought, then a shift outward, inward
    p = 2 / (r**3 * q)
    for d in (1e-5, -1e-5):
        R = r + d
        T = -p / (1 + w) * (1 - (R / r) ** (-3 * (1 + w))) * R / 3
        fi, fo = 1 - R * R / r**4, 1 - 1 / R**2
        nudge.append((((fi - fo) / T + T) / 2) ** 2 - fi)            # speed^2 that the joining law allows
    ok = all(a < 0 < b for a, b in rows) and near(rows[1][1] / rows[0][1], 100 if not mut else 1, 0.05)
    ok = ok and nudge[0] > 0 > nudge[1]
    return ok, "1 in 2,000 of E under nought: off at %.1f a clock; 1 in 200,000: %.0f.  At exactly nought a " \
        "shift outward " \
        "sends it off too, speed^2 = %.1f x shift" % (*(math.sqrt(v[1]) for v in rows), nudge[0] / 1e-5)


def law5(r, s, k, m, h):
    """five-dimensional gravity, one harmonic, growth s: d/dr of (size K, radial B, crossed H); clocks A = -B - K"""
    P = r * r - m - h * r**4
    dK = np.array([-(r * r - 2 * m) / (r * P), 1 / r, k / (3 * r * r * s)])
    dH = np.array([2 * r**3 * s, r**3 * s, -(r * r + m - 3 * h * r**4)]) / (r * P)
    a, b, c = np.array([-1.0, -1, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])
    dB = dK + (m * (a - 2 * b) + r * r * (-h * r * r * a + r * s * c + b) - P * (a + 3 * b)) / (r * P)
    return np.array([dK, dB, dH])


def tie(r, s, k, m, h):
    P = r * r - m - h * r**4
    return np.array([r**3 * s * (-h * k * r**4 + 12 * h * m * r * r - k * m + k * r * r + 3 * r**4 * s * s - 3
        * r * r),
                     -r * s * P * (k * r * r + 6 * m - 3 * r * r), -P * (-h * k * r**4 + k * m + 3 * r**4 * s * s)])


def side(s, k, m, h, r, out):
    """one side's lump: (size, clocks, bend in time, bend along) for itself, and for a shift of the skin"""
    a = max(r + max(10 / s, 3), 8 if s < 5 else 0) if out else 0.02 * r
    w, V = np.linalg.eig(law5(a, s, k, m, h))
    c, V = tie(a, s, k, m, h), np.real(V)
    good = [(np.real(w[i]) * (-1 if out else 1), i) for i in range(3) if abs(c @ V[:, i]) < 1e-2 * (abs(c) @
        abs(V[:, i]))]
    v = V[:, max(good)[1]] if good else np.cross(c, [1.0, 0, 0])

    def f(x, y):
        d = law5(x, s, k, m, h) @ y
        return d - (y @ d) / (y @ y) * y
    v = solve_ivp(f, (a, r), v / np.linalg.norm(v), rtol=1e-7, atol=1e-11, method="LSODA").y[:, -1]
    (K, B, H), (dK, dB, _) = v, law5(r, s, k, m, h) @ v
    g, g1, g2 = 1 - m / r**2 - h * r * r, 2 * m / r**3 - 2 * h * r, -6 * m / r**4 - 2 * h
    q = math.sqrt(g)
    amp = [K, -B - K, s * H / q - q * (dB + dK) / 2 - g1 * B / (4 * q), q * dK / 2 - q * B / (2 * r)]
    amp = np.array(amp) * (-1 if amp[1] > 0 else 1)                  # an eigenvector has no sign of its own
    return amp, q * np.array([2 / r, g1 / g, s * s / q**3 + g2 / (2 * q) - g1 * g1 / (4 * q**3),
                              g1 / (2 * q * r) - q / r**2 + k / (3 * r * r * q)])


def det(s, l, q, share, w):
    k, r = l * (l + 2), 1 / math.sqrt(1 - q * q)
    h = share * (1 - q * q) / r**2
    a, x = side(s, k, 1.0, 0.0, r, True)
    b, y = side(s * math.sqrt(1 - h * r * r) / q, k, 0.0, h, r, False)
    law = lambda c: c[2] + (2 + 3 * w) * c[3]
    M = np.array([[a[0], -b[0], (x - y)[0]], [a[1], -b[1], (x - y)[1]], [law(a), -law(b), law(x - y)]])
    M = M / abs(M).max(axis=0)
    return np.linalg.det(M / abs(M).max(axis=1)[:, None])


def c13(mut=False):
    """the skin that all but weighs nought buckles, and the faster the less it weighs"""
    q, w = 0.05, 0.5 / 0.05**2
    plain = brentq(det, 0.8, 1.2, args=(2, 0.25, 0.0, 1.0), xtol=1e-3)
    out = [brentq(det, a, b, args=(2, q, 1 - x, w), xtol=1e-2) for x, a, b in ((5e-4, 4, 6), (5e-6, 40, 56))]
    his = brentq(det, 300, 380, args=(2, q, 0.9999999, w), xtol=1)
    ok = near(plain, 0.987, 5e-3) and near(out[0], 5.04, 0.01) and near(out[1] / out[0], 10 if not mut else 1, 0.06)
    ok = ok and his > 300
    return ok, "plain room %.2f, as the page.  Filled, 2 lobes, stiffness x pace^2 = 1/2: 1 in 2,000 of E on " \
        "the skin: %.1f " \
        "a clock; 1 in 200,000: %.0f; the page's own 'just nought' (1 in 1e7): %.0f, past the 30 where its " \
        "search ends" % (
            plain, *out, his)


def c14(mut=False):
    """at exactly nought the page's band is right"""
    q, s = 0.05, np.geomspace(0.2, 300, 12)
    flips = {}
    for W in (0.1, 0.5, 1.0):
        y = [det(x, 2, q, 1.0, W / q**2) for x in s]
        flips[W] = sum(u * v < 0 for u, v in zip(y, y[1:]))
    ok = flips[0.1] == 1 and flips[1.0] == 1 and flips[0.5] == (0 if not mut else 1)
    return ok, "changes of sign from 0.2 to 300 a clock, 2 lobes, stiffness x pace^2 = 0.1, 0.5, 1: %d, %d, %d" \
        % tuple(
        flips.values())


def c15(mut=False):
    """one way or not, for what stands: with no face as much back as over; a steady flow or a face is one-way"""
    def run(V, sign):
        x, t = -3.0 * sign, 0.0
        while x * sign < 3 and t < 60:
            x, t = x + (V(x) + sign) * 2e-3, t + 2e-3
        return t if t < 60 else math.inf
    slow, fast = (lambda x: 0.8 * math.exp(-x * x)), (lambda x: (1.2 if not mut else 0.9) * math.exp(-x * x))
    a = (run(slow, 1), run(slow, -1), run(fast, 1), run(fast, -1))
    return a[1] < 60 and math.isinf(a[3]) and a[2] < 60, "space that flows steadily, at 0.8 of light's speed: " \
        "over %.1f, back " \
        "%.1f clocks; at 1.2 (FACE-793's door): over %.1f, back never.  Both stand" % a[:3]


def light(r0, b, om, hole=True, plain=False, far=60.0):
    """share over, one lobe: electric side along the lines; then magnetic side (as light, as shakes of the plane)"""
    so, Q = shape(r0, b, hole, far), b * r0 * r0
    k = 0.0 if plain else Q

    def at(s):
        y, th, al = so.sol(s)
        r, r1, N, n1, n2, r2 = spot(float(y), float(th), hole)
        st, ct = math.sin(th), math.cos(th)
        rho = r * st
        w = math.sqrt(rho**4 + Q * Q)
        g, ny, nt = 2 * rho**4 / w**2, -math.sin(al), math.cos(al) / r
        lr = ny * r1 / r + nt * ct / st
        Hn = ny**2 * n2 + nt**2 * r * r1 * n1
        Hl = ny**2 * (r2 / r - (r1 / r) ** 2) - 2 * ny * nt * r1 / r * ct / st + nt**2 * (r1 * r1 - 1 / st**2)
        kg = ny * n1 + g * lr
        U = N * w * (Hn + g * Hl + (4 * g - 2 * g * g) * lr**2 - kg * kg + r2 / r)
        return N, rho, w, U, -2 * N * Q / w * g * lr, r1 * math.cos(al) * st + ct * math.sin(al)

    def rhs(s, u):
        N, rho, w, U, C, _ = at(s)
        v = math.sqrt(rho**4 + k * k)
        return [u[1] * rho**2 / (N * v), (2 * N / v - om**2 * v / (N * rho**2)) * u[0], u[3] / (N * w),
                (2 * N * rho**2 / w + U - om**2 * w / N) * u[2] + 2 * C * u[4], u[5] * w / (2 * N * rho**2),
                (4 * N * rho**4 / w**3 - 2 * om**2 * rho**2 / (N * w)) * u[4] + 2 * C * u[2]]
    S, SM, E = so.t[-1], [], []
    N, rho, w, _, _, dr = at(S)
    z = om * rho
    j, dj = math.sin(z) / z - math.cos(z), math.cos(z) / z - math.sin(z) / z**2 + math.sin(z)
    n, dn = -math.cos(z) / z - math.sin(z), math.sin(z) / z + math.cos(z) / z**2 - math.cos(z)
    for par in (0, 1):
        u = np.zeros((6, 3))
        for i in range(3):
            u[2 * i + par, i] = 1.0
        y = [solve_ivp(rhs, (0, S), u[:, c], rtol=1e-8, atol=1e-10, method="DOP853").y[:, -1] for c in range(3)]
        y = np.array(y).T
        F = np.array([rho * y[2], math.sqrt(2) * y[4]])[:, 1:]
        G = np.array([dr * y[2] + rho * y[3] / (N * w), math.sqrt(2) * y[5] * w / (2 * N * rho**2)])[:, 1:]
        A, B = F * om * dn - n * G, j * G - F * om * dj
        SM.append((A - 1j * B) @ np.linalg.inv(A + 1j * B))
        f, g = y[0, 0], y[1, 0] / N
        E.append(math.atan2(j * g - f * om * dj, f * om * dn - n * g))
    T = (SM[0] - SM[1]) / 2
    return math.sin(E[0] - E[1]) ** 2, abs(T[1, 1]) ** 2, abs(T[0, 1]) ** 2


def c16(mut=False):
    """light over the collar by the lines' own law, both swings; and how soon its own unrest tips it"""
    flat = light(1.0, 1.25, 1.03, False)
    rows = [[light(*v, om, plain=mut) for om in (0.85, 1.03, 1.2)] for v in NARROW]
    ok = near(flat[0], 0.99, 0.01) and near(flat[1], 0.26, 0.05) and near(flat[2], 0.29, 0.05)
    ok = ok and near(rows[0][0][0], 0.745, 0.01) and near(rows[1][0][0], 0.977, 0.01)
    k = Shake(*NARROW[0])
    e, v, _, M = k.low(0)
    v, g = v / v[0], math.sqrt(-e)
    tip = []
    for ell in LA:
        unit = 1.03 * 7e27 / (PI**2 * ell)                           # s c^3 in quanta of one a clock
        d = 1 / math.sqrt(2 * 8 * PI * float(v @ (M @ v)) * unit * g)
        tip.append(math.log(0.1 / d) / g)
    return ok, "at one go, in 100, colours 0.85, 1.03, 1.2, electric side along the lines: %s; magnetic side as " \
        "light + as " \
        "shakes: %s (planes 1.2; 2 c apart; no hole %.0f, %.0f + %.0f).  Set quite still it is off by its own " \
        "unrest after " \
        "%.0f, %.0f clocks" % ("; ".join(", ".join("%.0f" % (100 * x[0]) for x in r) for r in rows), "; ".join(
            ", ".join("%.0f + %.0f" % (100 * x[1], 100 * x[2]) for x in r) for r in rows), *(100 * x for x in \
            flat), *tip)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]


def main():
    arg, bad = sys.argv[1:] or ["--selftest", "--mutants"], 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            ok, txt = c()
            bad += not ok
            print("c%-2d %s %4.1fs %s: %s" % (i, "ok  " if ok else "FAIL", time.time() - t, c.__doc__, txt),
            flush=True)
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, IndexError, np.linalg.LinAlgError):
                caught = True
            bad += not caught
            print("m%-2d %s %4.1fs" % (i, "caught" if caught else "NOT CAUGHT", time.time() - t), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
