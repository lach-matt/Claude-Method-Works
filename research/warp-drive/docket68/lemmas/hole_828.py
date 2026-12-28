#!/usr/bin/env python3
"""HOLE-828: what holds the hole at the tube's exact centre (item 828).  Own code; numpy, scipy.

Units: hole's radius c = 1, light speed 1 (a clock is 1), s = half a plane's push = 1.  The tube's sheet: S^2 times a
line in the still hole dy^2 + (1 + y^2) dOmega_3, clocks y/sqrt(1 + y^2), with 676's lines (energy sqrt(1 + b^2)).
Its second change of energy is taken by exact second-order jets of the sheet's own energy, any lobes, sheet and lines
both free; no formula of an earlier page is used.
exact:    h4 (sum of lengths), h7's reason, h8's nought, h11's count, h15's freedom sideways, h16's own clock
computed: h1 to h8, h10, h12 (holds), h15, h16
estimate: h9 (what the threads drink; snapping), h11's amounts, h12's times, h13, h14
READ:     sizes 8.5e-18, 2.1e-16 m; ell 0.667 nm, 10.607 um; a line across costs e sqrt(push) (LINKS-781, L5); known
          charges in the bulk weigh 1,100, 9 TeV (there); writes 1e-6, 6e-4 s on the lines (CHECK-772), 2e28, 9e28
          clocks as light; a hole's life 7.9e27 m^2 clocks on one plane (CORE-792); growths and holds of CHECK-TURN-823
assumed:  Einstein's law in the bulk; 676's filling with light's strength as cos^2 (H6 of FIELD-PROOF); thin sheets;
          the threads' ends keep to the tube's lines across, and are free along them
Closed here: how shares are found or read; coupled sides; quiet states of light.
Run: --selftest, --mutants, --tables, or no argument for the first two.
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.sparse import bmat, coo_matrix, diags
from scipy.sparse.linalg import eigsh, splu

PI, ALPHA, HBC, QE = math.pi, 7.2973525693e-3, 3.16152677e-26, 1.602176634e-19
GN, C = 6.6743e-11, 299792458.0
RH, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)
SPUSH = [3 * C**4 / (8 * PI * GN * v * v) for v in ELL]                 # half push, J/m^3
EREAD = [3 * PI * C**4 * r * r / (8 * GN * v) for r, v in zip(RH, ELL)]  # README's energy, J
MASS = [PI**2 * v / r for r, v in zip(RH, ELL)]                          # the same in s c^3
ECH = math.sqrt(4 * PI * ALPHA)                                          # one charge, hbar = c = 1
ONE = 2 * ECH**2                                                         # pull of one thread a line, over b r0^2
WRITE = (1e-6 * C / RH[0], 6e-4 * C / RH[1])                             # shortest writes on the lines, clocks


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


class Jet:
    """value, first and second order in a small move"""

    def __init__(s, a, b=0.0, c=0.0):
        s.a, s.b, s.c = a, b, c

    def __add__(s, o):
        o = o if isinstance(o, Jet) else Jet(o)
        return Jet(s.a + o.a, s.b + o.b, s.c + o.c)
    __radd__ = __add__

    def __sub__(s, o):
        return s + o * -1.0

    def __mul__(s, o):
        o = o if isinstance(o, Jet) else Jet(o)
        return Jet(s.a * o.a, s.a * o.b + s.b * o.a, s.a * o.c + s.b * o.b + s.c * o.a)
    __rmul__ = __mul__

    def to(s, f, f1, f2):
        return Jet(f, f1 * s.b, f1 * s.c + f2 * s.b * s.b / 2)

    def root(s):
        q = np.sqrt(s.a)
        return s.to(q, 0.5 / q, -0.25 / q**3)

    def inv(s):
        return s.to(1 / s.a, -1 / s.a**2, 2 / s.a**3)

    def sin(s):
        return s.to(np.sin(s.a), np.cos(s.a), -np.sin(s.a))

    def cos(s):
        return s.to(np.cos(s.a), -np.sin(s.a), -np.cos(s.a))


class Tube:
    """waist r0, lines b; pull = threads' whole pull; film = tension of a film across; stream = light's energy a clock"""

    def __init__(s, r0, b, pull=0.0, hole=True, far=None, n=400, film=0.0, odd=False, stream=0.0):
        s.r0, s.b, s.P, s.hole, s.film, s.odd, s.p, s.Q = r0, b, pull, hole, film, odd, stream, b * r0 * r0
        s.far = far or 60.0 * r0
        Q, pp, y0 = s.Q, stream / (4 * PI), math.sqrt(r0 * r0 - 1) if hole else r0
        kink = (pull + 4 * PI * film * r0 * r0) / (8 * PI * math.sqrt(r0**4 + Q * Q))

        def rhs(x, u):
            y, th, al = u
            r = math.sqrt(1 + y * y) if hole else y
            r1 = y / r
            N, Ny = (r1, 1 / r**3) if hole else (1.0, 0.0)
            st, ct = math.sin(th), math.cos(th)
            rho = r * st
            w = math.sqrt(rho**4 + Q * Q)
            dw = 2 * rho**3 / w
            W = N * w - pp / N
            turn = (-math.sin(al) * (Ny * w + N * dw * r1 * st + pp * Ny / N**2) + math.cos(al) * N * dw * ct) / W
            return [math.cos(al), math.sin(al) / r, turn - r1 / r * math.sin(al)]

        def end(x, u):
            return u[0] - s.far
        end.terminal = True
        so = solve_ivp(rhs, (0, 20 * s.far), [y0, PI / 2, -math.acos(kink)], rtol=1e-10, atol=1e-12, events=end,
                       dense_output=True, method="DOP853")
        S = so.t[-1]
        s.x = y0 * np.sinh(np.linspace(0, math.asinh(S / y0), n + 1))
        s.x[-1] = S
        s.h, s.nodes, s.mid = np.diff(s.x), so.sol(s.x), so.sol((s.x[1:] + s.x[:-1]) / 2)
        y, _, al = s.nodes
        s.r = np.sqrt(1 + y * y) if hole else y
        ny, nz = -np.sin(al), np.cos(al)                                 # moves along the normal; the waist straight
        ny[0], nz[0] = (0.0, 1.0) if odd else (1.0, 0.0)                 # out (even) or straight along the depth (odd)
        s.ty, s.tt = ny, nz / s.r

    def gap(s):
        """the planes' distance far off, flat measure"""
        (y, th, al), r = s.nodes[:, -1], s.r[-1]
        e = (r + y) / 2 if s.hole else y
        z, x, de, dt = e * math.cos(th), e * math.sin(th), e / r * math.cos(al), math.sin(al) / r
        return 2 * (z + x * (de * math.cos(th) - x * dt) / (de * math.sin(th) + z * dt))

    def blocks(s, l, rays=False):
        """energy = 1/2 v K v for each element, v = (move, move, lines' shift, shift) at its two ends; both sheets.
        rays: the light's part instead, v's second half the rays' own shift"""
        c, wg = leggauss(l + 4)
        P = Legendre.basis(l)
        d1, d2 = P.deriv(1), P.deriv(2)
        sn = np.sqrt(1 - c * c)
        Y, Yc, Yd = P(c), -sn * d1(c), sn * sn * d2(c) - c * d1(c)
        (y0, t0, al), h = s.mid, s.h
        o = 0 * y0
        ys0, ts0 = np.cos(al), np.sin(al) / (np.sqrt(1 + y0**2) if s.hole else y0)

        def energy(v):
            uy, ut = (v[0] * s.ty[:-1] + v[1] * s.ty[1:]) / 2, (v[0] * s.tt[:-1] + v[1] * s.tt[1:]) / 2
            dy, dt = (v[1] * s.ty[1:] - v[0] * s.ty[:-1]) / h, (v[1] * s.tt[1:] - v[0] * s.tt[:-1]) / h
            a, da, tot = (v[2] + v[3]) / 2 + o, (v[3] - v[2]) / h, 0
            for k in range(len(c)):
                q = Yc[k] ** 2 if rays else 0.0
                y, t = Jet(y0, uy * Y[k], uy * a * q), Jet(t0, ut * Y[k], ut * a * q)
                ys, ts = Jet(ys0, dy * Y[k], (dy * a + uy * da) * q), Jet(ts0, dt * Y[k], (dt * a + ut * da) * q)
                rr = (1 + y * y).root() if s.hole else y
                r2, st = rr * rr, t.sin()
                N = y * rr.inv() if s.hole else Jet(1 + o)
                hss, hff = ys * ys + r2 * ts * ts, r2 * st * st
                if rays:
                    X = Jet(o, da * Yc[k] + o)
                    tot = tot - s.p / (4 * PI) * wg[k] * (N.inv() * (hss + hff * X * X).root()).c
                    continue
                yc, tc = Jet(o, uy * Yc[k]), Jet(o, ut * Yc[k])
                eta, ec, es = Jet(o, a * Yc[k]), Jet(1 + o, a * Yd[k]), Jet(o, da * Yc[k])
                lab = eta.cos() + c[k] / sn[k] * eta.sin()
                hsc, hcc = ys * yc + r2 * ts * tc, yc * yc + r2 * tc * tc + hff
                Fc, Fs = s.Q * lab * ec, s.Q * lab * es
                D = (hss * hcc - hsc * hsc) * hff + hss * Fc * Fc - 2.0 * hsc * Fs * Fc + hcc * Fs * Fs
                tot = tot + wg[k] * (N * D.root()).c
            return tot * h * 8 * PI
        I, E = np.eye(4), np.zeros((4, 4, len(h)))
        for i in range(4):
            E[i, i] = energy(I[i])
        for i in range(4):
            for j in range(i):
                E[i, j] = E[j, i] = (energy(I[i] + I[j]) - E[i, i] - E[j, j]) / 2
        return E

    def lay(s, E, p, q, corner=0.0):
        n = len(s.x)
        at = (np.arange(n - 1), np.arange(1, n))
        i = np.concatenate([at[a] for a in (0, 1) for _ in (0, 1)] + [[0]])
        j = np.concatenate([at[b] for _ in (0, 1) for b in (0, 1)] + [[0]])
        v = np.concatenate([E[2 * p + a, 2 * q + b] for a in (0, 1) for b in (0, 1)] + [[corner]])
        return coo_matrix((v, (i, j)), shape=(n, n)).tocsc()

    def mats(s, l, tie=1.0):
        """stiffness, inertia, and which nodes are free; tie: how the threads' ends go with the lines (1: wholly)"""
        n, E, iy, L = len(s.x), s.blocks(l), 2 / (2 * l + 1), l * (l + 1)
        y, r = s.nodes[0], s.r
        r1, r2 = (y[0] / r[0], 1 / r[0] ** 3) if s.hole else (1.0, 0.0)
        out = s.P / 2 * r2 * iy + 2 * PI * s.film * (r[0] ** 2 * r2 + 2 * r[0] * r1 * r1) * iy
        if s.odd:
            out = -4 * PI * s.film * r[0] * r1 * r1                      # the film's own answer: h = const solves it
        K = s.lay(E, 0, 0, out)
        rho = r * np.sin(s.nodes[1])
        w, N, wt = np.sqrt(rho**4 + s.Q**2), (y / r if s.hole else 1 + 0 * r), np.zeros(n)
        wt[1:] += s.h / 2
        wt[:-1] += s.h / 2
        M, keep = 4 * PI * iy * wt * w / N, np.ones(n, bool)
        keep[-1] = False
        keep[0] = not (s.odd and s.P == 0 and s.film == 0)               # there it is a name only
        if l:
            Kc = s.lay(E, 0, 1, 0.0 if s.odd else -tie * s.P / 2 * r1 * L * iy)
            K = bmat([[K, Kc], [Kc.T, s.lay(E, 1, 1)]], format="csc")
            M = np.concatenate([M, 4 * PI * iy * wt * L * s.Q**2 * rho**2 / (N * w)])
            free = np.ones(n, bool)
            free[-1], free[0] = False, not s.odd
            keep = np.concatenate([keep, free])
        return K, diags(M + 1e-12).tocsc(), keep

    def low(s, l, sig=None):
        """lowest rate^2"""
        K, M, k = s.mats(l)
        i = np.where(k)[0]
        sig = sig or (-60.0 if s.hole and s.r0 < 1.2 else -1.0)
        return float(eigsh(K[i][:, i], k=1, M=M[i][:, i], sigma=sig, which="LM", return_eigenvectors=False)[0])

    def grow(s, l):
        e = s.low(l)
        return math.sqrt(-e) if e < -1e-6 else 0.0

    def grip(s, l=1, tie=1.0):
        """force for a unit that the waist is moved by, all else free (s c)"""
        K, _, k = s.mats(l, tie)
        i = np.where(k)[0]
        x = np.zeros(len(i))
        x[0] = 1
        return 1 / float(splu(K[i][:, i].tocsc()).solve(x)[0])

    def along(s):
        """force for a unit that the hole is moved by along the depth, planes held far off (s c)"""
        K, _, k = s.mats(0)
        i, n = np.where(k)[0], len(s.x)
        x = np.zeros(n)
        x[-1] = 1
        x[i] = splu(K[i][:, i].tocsc()).solve(-K[i][:, [n - 1]].toarray().ravel())
        (y, th, al), r = s.nodes[:, -1], s.r[-1]                         # a straight move bends in these coordinates
        w, N = math.sqrt((r * math.sin(th)) ** 4 + s.Q**2), y / r if s.hole else 1.0
        fix = math.cos(al) * math.sin(th) ** 2 / 2 + math.sin(al) * math.sin(th) * math.cos(th)
        return float(x @ (K @ x)) + 16 * PI * N * w * fix / r

    def patches(s, l, whole=False):
        """162 for each patch of the waist: its size (whole: its shape too) stays; lowest rate^2"""
        K, M, k = s.mats(l)
        n, m = len(s.x), K.shape[0]
        T = np.ones(m)
        off = coo_matrix((m, m))
        if l == 0:
            k[0] = False
        elif whole and l > 1:
            k[0] = k[n] = False
        else:
            k[n], T[n] = False, 0.0
            r1 = s.nodes[0][0] / s.r[0] if s.hole else 1.0
            off = coo_matrix(([-2 * r1 / (s.r[0] * l * (l + 1))], ([n], [0])), shape=(m, m))
        T = (diags(T) + off).tocsc()
        i = np.where(k)[0]
        K, M = (T.T @ K @ T).tocsc()[i][:, i], (T.T @ M @ T).tocsc()[i][:, i]
        sig = -60.0 if s.r0 < 1.2 and s.hole else -1.0
        return float(eigsh(K, k=1, M=M, sigma=sig, which="LM", return_eigenvectors=False)[0])

    def lit(s, l):
        """lowest rate^2 with the light on its way; its rays run as they will (both far ends kept)"""
        K, M, k = s.mats(l)
        n, E = len(s.x), s.blocks(l, rays=True)
        A, B, D = (s.lay(E, p, q)[:-1][:, :-1].toarray() for p, q in ((0, 0), (0, 1), (1, 1)))
        i = np.where(k)[0]
        K, M = K[i][:, i].toarray(), M[i][:, i].toarray()
        K[:n - 1, :n - 1] += A - (B @ np.linalg.solve(D, B.T) if l else 0)
        return float(eigh(K, M, eigvals_only=True, subset_by_index=[0, 0])[0])


def limit(f, ns=(300, 600)):
    """finer and finer steps: errors as 1/n^2 (two values) or 1/n and 1/n^2 (three)"""
    v = [f(n) for n in ns]
    if len(ns) == 2:
        return (v[1] * ns[1] ** 2 - v[0] * ns[0] ** 2) / (ns[1] ** 2 - ns[0] ** 2)
    return float(np.linalg.solve([[1, 1 / n, 1 / n**2] for n in ns], v)[0])


def side(r0, b, P=0.0, hole=True, film=0.0, tie=1.0):
    far = r0 * max(40.0, 12 * r0)
    return limit(lambda n: Tube(r0, b, P, hole, far, n, film).grip(tie=tie))


def shoot(r0, b, th0, al0, hole, far):
    """our plane from its rim at the waist outward: its depth far off, and how hard it is pulled there"""
    Q = b * r0 * r0

    def rhs(x, u):
        y, th, al = u
        r = math.sqrt(1 + y * y) if hole else y
        r1, n1 = y / r, (1 / y - y / r**2 if hole else 0.0)
        st, ct = math.sin(th), math.cos(th)
        rho = r * st
        g = 2 * rho**4 / (rho**4 + Q * Q)
        turn = -math.sin(al) * (n1 + g * r1 / r) + math.cos(al) / r * g * ct / st
        return [math.cos(al), math.sin(al) / r, turn - r1 / r * math.sin(al)]

    def end(x, u):
        return u[0] - far
    end.terminal = True
    y, th, al = solve_ivp(rhs, (0, 20 * far), [math.sqrt(r0 * r0 - 1) if hole else r0, th0, al0], rtol=1e-12,
                          atol=1e-14, events=end, method="DOP853").y[:, -1]
    r = math.sqrt(1 + y * y) if hole else y
    e = (r + y) / 2 if hole else y
    z, x, de, dt = e * math.cos(th), e * math.sin(th), e / r * math.cos(al), math.sin(al) / r
    zp = (de * math.cos(th) - x * dt) / (de * math.sin(th) + z * dt)
    return np.array([z + x * zp, x * x * zp])


def deep(r0, b, P=0.0, film=0.0, hole=True):
    """force for a unit that the hole is moved by along the depth, planes held far off (s c): from the pull that
    reaches the planes.  Threads may slide along the lines; the film follows as it will (height = const solves it)"""
    w, N = math.sqrt(1 + b * b) * r0 * r0, math.sqrt(1 - 1 / r0**2) if hole else 1.0
    kink, h = (P + 4 * PI * film * r0 * r0) / (8 * PI * w), 1e-4

    def one(far):
        f = lambda t, a: shoot(r0, b, PI / 2 + t, -math.acos(kink) + a, hole, far)
        d = (f(0, h) - f(0, -h)) / 2 / h
        if kink:
            d = (f(h, 0) - f(-h, 0)) / 2 / h - d * film * N * r0 * r0 / (2 * w * kink)
        return 8 * PI * d[1] / d[0]
    return float(2 * one(200 * r0) - one(100 * r0))


def asks(f, start):
    """threads' least pull that brings a hold f(P) from below nought to nought"""
    if start >= 0:
        return 0.0
    a, fa, b = 0.0, start, 1.0
    fb = f(b)
    while fb < 0 and b < 40:
        a, fa, b = b, fb, 2 * b
        fb = f(b)
    for _ in range(2):                                                   # nearly straight in P
        m = a - fa * (b - a) / (fb - fa)
        fm = f(m)
        a, fa, b, fb = (m, fm, b, fb) if fm < 0 else (a, fa, m, fm)
    return a - fa * (b - a) / (fb - fa)


def need(r0, b):
    """hold sideways, hold in depth, threads' pull asked by each (s c^2)"""
    ks, kd = side(r0, b), deep(r0, b)
    return ks, kd, asks(lambda P: side(r0, b, P), ks), asks(lambda P: deep(r0, b, P), kd)


def lines(r0, b, rh=1.0):
    """how many of 676's lines run through a tube whose hole is rh README-widths wide"""
    return [2 * b * (r0 * rh * r) ** 2 * math.sqrt(p / HBC) * ECH for p, r in zip(SPUSH, RH)]


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------------------- the checks
def h1(mut=False):
    """own sum against what is known"""
    bare = 1 / Tube(1, 0, hole=False).grow(0)
    slide = Tube(1, 1.25, hole=False).low(1)
    b = 1.25 if not mut else 1.05
    g = [Tube(1.0058, b, far=60).grow(0)] + [Tube(r, q, far=60).grow(1) for r, q in ((1.0058, b), (1.0254, b),
                                                                                    (1.531, 1.4), (1.72, b))]
    small = side(10, 1.25) * 10, deep(10, 1.25) * 10
    ok = near(bare, 0.875, 2e-3) and abs(slide) < 1e-4 and all(near(x, y, 0.01) for x, y in zip(
        g, (0.967, 0.956, 0.849, 0.110, 0.0664))) and abs(small[0] - 0.29) < 0.05 and abs(small[1] + 0.86) < 0.05
    return ok, "bare tube e-fold %.3f; a tube moved bodily costs %.0e; collar, growth a clock %s (CHECK-TURN-823: " \
        "0.97, 0.96, 0.85, 0.11, 0.066); a hole a tenth as wide: %.2f, %.2f (record 0.29, -0.86)" % (
            bare, slide, ", ".join("%.3f" % x for x in g), *small)


def h2(mut=False):
    """how stiff a hold must be, by waist; the depth by two roads"""
    rows, ok = [], True
    for r0, b in ((1.531, 1.4), (1.72, 1.25), (2.0, 1.25), (2.6, 1.25), (3.0, 1.25)):
        ks, kd = side(r0, b), deep(r0, b, hole=not mut)
        f = lambda k: limit(lambda n: Tube(r0, b, 0.0, True, k * r0, n, odd=True).along(), (400, 800))
        ok = ok and abs(2 * f(80.0) - f(40.0) - kd) < 0.02 and ks < 0
        rows.append((r0, b, ks, kd, 1 / Tube(r0, b, n=500).grow(1)))
    sc = [p * r for p, r in zip(SPUSH, RH)]
    return ok and near(rows[1][2], -0.986, 0.01), "waist, lines: sideways, depth in s c, e-fold: " + "; ".join(
        "%.2f, %.2f: %+.2f, %+.2f, %.0f" % r for r in rows) + ".  1 s c = %s N/m; 1 s c^3 = %s E" % (
            two(sc), two([1 / m for m in MASS]))


def h3(mut=False):
    """no still pull holds it every way: three times the sideways hold and the depth's never come out over nought"""
    top, ways = -9.0, set()
    for r0 in (1.72, 2.0, 2.6, 3.0, 4.08, 6.0):
        for b in (1.05, 1.15, 1.25, 1.35):
            ks, kd = side(r0, b), deep(r0, b)
            top = max(top, ((3 if not mut else 0) * ks + kd) * r0**3)
            ways.add((3 if ks < 0 else 0) + (1 if kd < 0 else 0))
    return top < 0 and ways <= {1, 3, 4}, "24 tubes, waist 1.7 to 6, b 1.05 to 1.35: 3 x sideways + depth is at most " \
        "%.1f / waist^3 s c; ways that fall: %s, never none" % (top, sorted(ways))


def h4(mut=False):
    """threads from the hole to the waist, without the hole's own bend: 2P/3 sideways, 2P/(3 + b^2) in depth"""
    P, b, tie = 0.02, 1.25, 1.0 if not mut else 0.0
    base = side(1, b, 0, hole=False)
    ks, kd = side(1, b, P, hole=False, tie=tie) - base, deep(1, b, P, hole=False)
    slip = side(1, b, P, hole=False, tie=0.0) - base
    rng = np.random.default_rng(1)
    x = rng.normal(size=(200000, 4))
    x[:, 3] = 0
    x /= np.linalg.norm(x, axis=1)[:, None]
    d, far = 0.02, []
    for e in ((d, 0, 0, 0), (0, 0, 0, d)):
        far.append((np.mean(np.linalg.norm(x - e, axis=1)) - 1 + np.mean(np.linalg.norm(x + e, axis=1)) - 1) / d**2)
    ok = near(ks, 2 * P / 3, 0.02) and near(kd, 2 * P / (3 + b * b), 2e-3) and slip < 0
    ok = ok and near(far[0], 2 / 3, 0.02) and near(far[1], 1, 0.02)
    return ok, "hold / pull: sideways %.3f, depth %.3f (they slide along the lines; %.3f and %.3f if held fast to " \
        "their spots, by summed lengths).  If the ends may slip across the lines: %.2f, they throw it off" % (
            ks / P, kd / P, *far, slip / P)


SHAPES = ((1.531, 1.4), (1.72, 1.25), (2.0, 1.25), (2.3, 1.25), (2.6, 1.3), (3.0, 1.3), (4.08, 1.35), (14.14, 1.35))


def h5(mut=False):
    """how many threads: one on every line is enough from a waist of 2.4 holes out"""
    out = []
    for r0, b in SHAPES:
        ks, kd, ps, pd = need(r0, b)
        out.append((r0, b, max(ps, pd), max(ps, pd) / (ONE * (1 if not mut else 0.2) * b * r0 * r0)))
    ok = out[3][3] > 1 > out[4][3] and out[0][3] > 10 and out[-1][3] < 0.01
    return ok, "waist, lines: pull asked in s c^2 (threads for each line): " + "; ".join(
        "%.2f, %.2f: %.2f (%.2g)" % v for v in out)


def h6(mut=False):
    """with one thread a line nothing falls: round, sideways, lobes; alike and opposite over and under"""
    low, holds = 9.0, []
    for r0, b in ((2.6, 1.3), (3.0, 1.3), (4.08, 1.35)):
        P = ONE * b * r0 * r0 * (1 if not mut else 0)
        for l in range(6):
            low = min(low, Tube(r0, b, P, n=300).low(l), Tube(r0, b, P, n=300, odd=True).low(l))
        holds.append((r0, side(r0, b, P), deep(r0, b, P), Tube(r0, b, P).gap()))
    return low > -1e-6 and min(min(h[1:3]) for h in holds) > 0, "waist: hold sideways, in depth (s c), planes: " + \
        "; ".join("%.2f: %+.2f, %+.2f, %.1f c" % h for h in holds) + "; lowest rate^2, 0 to 5 lobes: %.0e" % low


def h7(mut=False):
    """162 for each patch of the waist: the slide changes no patch"""
    rows, ok = [], True
    for r0, b in ((1.0058, 1.25), (1.0254, 1.25), (1.531, 1.4), (1.72, 1.25), (2.6, 1.3)):
        t = Tube(r0, b, far=60)
        g = [math.sqrt(max(-t.patches(l, w), 0)) for l, w in ((0, False), (1, False), (2, True), (3, True))]
        free = t.grow(1)
        if mut:
            g[1] = 0.0
        ok = ok and g[0] == g[2] == g[3] == 0 and near(g[1], free, 0.04)
        rows.append((r0, free, g[1]))
    return ok, "sideways, free and with every patch kept as it is: " + "; ".join(
        "%.3f: %.4f, %.4f" % r for r in rows) + " a clock.  Round and lumps stop"


def h8(mut=False):
    """a skin across the tube with the hole in its middle: nought by itself; it trades sideways for depth"""
    flat = max(abs(deep(1, 1.25, 0, f, hole=False)) for f in (0.1, 1.0))
    rows, ok = [], flat < 1e-4
    for r0, b in ((2.6, 1.1), (4.08, 1.1), (6.0, 1.2)):
        f = brentq(lambda v: deep(r0, b, 0, v), 1e-2, 1.5, xtol=1e-3)
        ks = [limit(lambda n: Tube(r0, b, 0, True, r0 * max(40.0, 12 * r0), n, v).grip(), (150, 300, 600))
              for v in (0, f)]
        ok = ok and ks[0] > 0 > ks[1]
        rows.append((r0, b, f, *ks))
    if mut:
        ok = ok and all(r[4] > 0 for r in rows)
    own = [2 * 4.2 * 2.6 * r / v for r, v in zip(RH, ELL)]               # height 2 s/ell, as thick as the gap
    return ok, "without the hole's bend it adds %.0e.  A skin that just holds the depth: " % flat + "; ".join(
        "waist %.2f, b %.2f: %.2f s, sideways %+.3f -> %+.3f" % r for r in rows) + \
        ".  The gap's own field makes one of %s s" % two(own)


def h9(mut=False):
    """the threads' amounts"""
    r0, b = 2.6, 1.3
    N = lines(r0, b)
    T = [ECH * math.sqrt(p / HBC) for p in SPUSH]                        # one thread's pull, 1/m^2
    P = [n * t * HBC / (p * r * r) for n, t, p, r in zip(N, T, SPUSH, RH)]
    W = [v * (r0 - 1) / m for v, m in zip(P, MASS)]
    ev = HBC / QE
    known = [PI * (m * 1e12 / ev) ** 2 / t for m, t in zip((1100, 9) if not mut else (11000, 90), T)]
    snap = [t * r * r * (r0 - 1) / 2 / PI * math.exp(-k) for t, r, k in zip(T, RH, known)]
    want = [math.sqrt(t * math.log(n * t * r * r * (r0 - 1) / 2 / PI * w) / PI) * ev / 1e12 for t, n, r, w in zip(
        T, N, RH, WRITE)]
    drink = 2 * ALPHA * b / math.sqrt(1 + b * b)                         # charge on thread, set against the light's flow
    ok = near(P[0], ONE * b * r0 * r0, 1e-6) and near(P[0], P[1], 1e-6) and near(T[0] * HBC, 3.1e17, 0.03)
    ok = ok and all(s > 1e2 for s in snap) and all(2 < w / k < 4 for w, k in zip(want, (1100, 9)))
    return ok, "one thread pulls %s N; one a line: %s of them, %s C, pull %.2f s c^2 at both sizes, weight %s E.  " \
        "With the record's 1,100; 9 TeV for charges in the bulk each snaps %s times a clock; to last a write on the " \
        "lines they have to weigh over %s TeV.  An end is held across its line by up to %.2f of its thread's pull.  " \
        "Light's first swing gives them some %.1f in 100" % (two([t * HBC for t in T]), two(N), two([n * QE for n in N]),
                                                       P[0], two(W), two(snap, "%.0e"), two(want, "%.0f"), b,
                                                       100 * drink)


def h10(mut=False):
    """README's light on its way: it doesn't hold, and how much of it the tube bears"""
    rows, ok = [], True
    for r0, b in ((1.72, 1.25), (1.72, 1.4), (2.6, 1.3)):
        Q = b * r0 * r0
        sl = lambda p: Tube(r0 + 1e-3, Q / (r0 + 1e-3) ** 2, far=400.0, n=8, stream=p).gap() - Tube(
            r0 - 1e-3, Q / (r0 - 1e-3) ** 2, far=400.0, n=8, stream=p).gap()
        hi = 0.1
        while sl(hi) < 0 and hi < 60:
            hi *= 2
        top = brentq(sl, hi / 2, hi, xtol=1e-2)
        p = min(top, 5.0) if not mut else -5.0
        e = [Tube(r0, b, far=40.0, n=110, stream=v).lit(1) for v in (1e-9, p)]
        ok = ok and e[1] < e[0] < 0
        rows.append((r0, b, top, *(m / top for m in MASS), p, *(math.sqrt(-v) for v in e)))
    return ok, "waist, lines: bears at most, s c^3 a clock; all of E takes, clocks; slide a clock without and with " \
        "light: " + "; ".join("%.2f, %.2f: %.1f; %.0e, %.0e; with %.1f %.4f -> %.4f" % r for r in rows)


def h11(mut=False):
    """turning: needs an even number of falling ways, and how much of it"""
    r0, b = 2.3, 1.25
    ks, kd = side(r0, b), deep(r0, b)
    g = Tube(r0, b, n=500).grow(1)
    want = [math.sqrt(-ks * m) + math.sqrt(-kd * -ks / g**2) for m in MASS]  # k1 k2 > 0: g^2 over (..)^2
    have = 2 * (-ks / g**2) / r0**4 * (1 if not mut else 1e5)                # tube's inertia, space dragged round
    short = [w / have for w in want]
    return ks < 0 and kd < 0 and min(short) > 30, "all four ways fall at waist 2.3, b 1.25 (%+.2f, %+.2f), an even " \
        "number; but sideways has to be turned into depth, tube against hole: asked %s s c x clock, a hole that spins " \
        "as fast as one can gives under %.0f: %s times too weak" % (ks, kd, two(want), have, two(short, "%.0e"))


def h12(mut=False):
    """a hole of E, a light one, none; the tube in README-widths"""
    rows = []
    for m, r0, b in ((1.0, 1.72, 1.25), (1.0, 2.6, 1.3), (0.06, 1, 1.25), (0.06, 1, 1.35), (5e-3, 1, 1.25),
                     (5e-3, 1, 1.35), (2e-4, 1, 1.25)):
        c = math.sqrt(m)
        r = r0 if m == 1 else 1 / c
        if r < 20:
            ks, kd, ps, pd = need(r, b)
        else:                                                            # a small hole: holds go as 1/waist
            ks, kd = side(10, b) * 10 / r, deep(10, b) * 10 / r
            ps, pd = 0.0, -kd * r / 2 * (3 + b * b)
        fall = [math.sqrt(v / c / -kd) * c if kd < 0 else 0 for v in MASS]
        inert = side(4.08, 1.4) / -Tube(4.08, 1.4, n=500).grow(1) ** 2 * (r / 4.08) ** 3
        slide = math.sqrt(inert / -ks) * c if ks < 0 else 0                # estimate; close in, computed:
        if r < 5 and ks < 0:
            slide = c / Tube(r, b, n=500).grow(1)
        share = max(ps, pd) / (ONE * b * r * r)
        rows.append((m, r * c, b, Tube(r, b).gap() * c, ks * c, kd * c, slide, *fall, share,
                     *(share * v for v in lines(r, b, c)), *(7.9e27 * m * m / w for w in WRITE)))
    ok = rows[0][8 + 1] > 5 and 0.05 < rows[3][9] < 0.2 and rows[5][9] < 0.01 and all(
        1e4 < v < 1e5 for v in (rows[2][7], rows[4][7], rows[6][7] * (1 if not mut else 1e3)))
    return ok, "weight/E, waist, b: planes; sideways, depth (s r_h); slide, falls (clocks of r_h); threads a " \
        "line, threads; life on one plane in writes on the lines\n" + "\n".join(
            "      %.0e %.2f %.2f: %.1f; %+.1e, %+.1e; %.0f, %.0e, %.0e; %.2g, %.0e, %.0e; %.0e, %.0e" % r for r in rows)


def h13(mut=False):
    """let go and not held: how long till it is gone, against how fast the README can go"""
    out = []
    for r0, b, top in ((1.72, 1.4, 2.8), (2.6, 1.3, 21.0)):
        g, k = Tube(r0, b, n=500).grow(1), -side(r0, b)
        for m, e, r in zip(MASS, EREAD, RH):
            unit = e * r / HBC / m                                       # one s c^3 clock, in hbar
            d = math.sqrt(g / (2 * k * unit))                            # a still start's own unrest, in c
            out.append((r0, math.log(0.1 / d) / g, m / top * (1 if not mut else 1e-9)))
    return all(v[2] > 1e4 * v[1] for v in out), "waist: gone after, README needs at least (clocks): " + "; ".join(
        "%.2f: %.0f, %.0e" % v for v in out)


def h14(mut=False):
    """the hole as the tube's anchor: README's knocks, evenly from all round"""
    out = []
    for m, e, r, w in zip(MASS, EREAD, RH, WRITE):
        n = e * r / HBC                                                  # grains of about one hbar c/r_h
        free = 62.0 / m * n                                              # the tube's own weight, hbar/clock
        t = [(9 * (v * n if v else free) ** 2 * w / n) ** (1 / 3) / w * (1 if not mut else 1e6) for v in (0, 5e-3, 1)]
        out.append(t)
    return all(v[0] < 1e-8 and v[2] < 1e-2 and v[2] / v[0] > 1e4 for v in out), "out of its place by its own width " \
        "after this part of the shortest write: tube alone %.0e; %.0e; tied to 5e-3 E %.0e; %.0e; tied to E %.0e; " \
        "%.0e" % tuple(out[j][i] for i in range(3) for j in range(2))


def run_in(deg, Q, far=300.0):
    """a plane that runs into the hole at this angle from the depth's axis, with so many lines (Q = field x size^2 at
    the face): its height far off, its pull there"""
    th, e = math.radians(deg), 1e-4
    g = 1 / (1 + (Q / math.sin(th) ** 2) ** 2) * math.cos(th) / math.sin(th)

    def rhs(x, u):
        y, t, al = u
        r = math.sqrt(1 + y * y)
        st, ct = math.sin(t), math.cos(t)
        rho = r * st
        k = 2 * rho**4 / (rho**4 + Q * Q)
        turn = -math.sin(al) * (1 / y - y / r**2 + k * y / r**2) + math.cos(al) / r * k * ct / st
        return [math.cos(al), math.sin(al) / r, turn - y / r**2 * math.sin(al)]

    def end(x, u):
        return u[0] - far
    end.terminal = True
    y, t, al = solve_ivp(rhs, (0, 20 * far), [e, th + g * e * e / 2, g * e], rtol=1e-11, atol=1e-13, events=end,
                         method="DOP853").y[:, -1]
    r = math.sqrt(1 + y * y)
    v = (r + y) / 2
    z, x, de, dt = v * math.cos(t), v * math.sin(t), v / r * math.cos(al), math.sin(al) / r
    zp = (de * math.cos(t) - x * dt) / (de * math.sin(t) + z * dt)
    return np.array([z + x * zp, x * x * zp])


def h15(mut=False):
    """the README as the hole itself, both planes running into it: held midway by its own lines, free sideways"""
    rows, ok = [], True
    for field, deg in ((1.0, 70), (1.25, 60), (1.4, 60)):
        q = field * math.sin(math.radians(deg)) ** 2 if not mut else 0.0
        d, m = run_in(deg + 0.05, q) - run_in(deg - 0.05, q), run_in(deg, q)
        rows.append((field, 2 * m[0], 4 * PI * m[1], 8 * PI * d[1] / d[0]))
        ok = ok and rows[-1][3] > 1 and rows[-1][2] > 0
    return ok, "lines at the face, planes apart, draw on each, hold in depth: " + "; ".join(
        "%.2f: %.2f c, %.1f s c^2, %+.1f s c" % r for r in rows) + ".  Sideways every place is as good (exact)"


def h16(mut=False):
    """an instant: how far a tube round it runs off, how well it must be aimed, and what the README's light can't do"""
    rows, ok = [], True
    for r0, b in ((1.0058, 1.25), (1.72, 1.25), (2.6, 1.3)):
        g = Tube(r0, b, far=60).grow(1)
        rows.append((r0, *(0.1 * math.exp(-g * t) for t in (2, 10, 44, 64, WRITE[0] if not mut else 2))))
        ok = ok and rows[-1][5] < 1e-300
    own = 2 * quad(lambda u: math.sin(u), 0, PI / 2)[0]                  # Int r dr/sqrt(1 - r^2), in and out
    x = brentq(lambda k: (1 - k * k) * math.sin(k) - k * math.cos(k), 2, 3)  # least round room for light's first swing
    e = [v * r / HBC for v, r in zip(EREAD, RH)]
    heat = [(v / (PI**2 / 15 * 4 * PI / 3)) ** 0.25 for v in e]
    bits = [4 / 3 * v / h / math.log(2) for v, h in zip(e, heat)]
    size = [(2.5e28 / v) ** (4 / 3) for v in bits]
    lands = [n * 2.0 / PI for n in lines(1.0, 1.25)]                     # charges of one kind, colour 1, over 2 r_h
    ok = ok and near(own, 2, 1e-9) and near(x, 2.744, 1e-3) and min(size) > 1e9
    return ok, "own clock, face to middle and out: %.0f clocks.  Off by at most (c) at the start, to be within 0.1 c " \
        "after 2; 10; 44; 64 clocks: " % own + "; ".join("waist %.2f: %.0e, %.0e, %.0e, %.0e" % r[:5] for r in rows) + \
        ".  Light of the README's colour needs a room %.1f r_h wide.  As light E holds %.0e bits within r_h; N bits " \
        "need %.0e r_h, %s m.  Charges of one kind that fit the tube at that colour: %s" % (
            x / 1.03, bits[0], size[0], two([s * r for s, r in zip(size, RH)], "%.0e"), two(lands, "%.0e"))


def waist(apart, Q, c):
    """the narrower still tube between planes so far apart, so many lines, a hole c wide in it (r_h); 0: none"""
    f = lambda r: Tube(r / c, Q / r**2, far=max(400.0, 60 * r / c), n=8).gap() * c - apart
    rs = np.linspace(max(1.02 * c, 0.12 * apart), 0.32 * apart, 14)
    v = [f(r) for r in rs]
    for a, b, x, y in zip(rs, rs[1:], v, v[1:]):
        if x * y < 0:
            return brentq(f, a, b, xtol=1e-6)
    return 0.0


def h17(mut=False):
    """the README gathers in the middle, from nought to E, planes and lines as they are; or it passes part by part"""
    ends = {m: waist(4.2, 1.25, math.sqrt(m)) for m in (0.01, 0.26, 0.35)}  # the tube that is one README wide
    near6 = waist(6.22, 1.4 * 1.531**2, 0.2)
    Q, rows = 1.4 * 9, []
    D = Tube(3.0, 1.4, far=400.0, n=8).gap() * (1 if not mut else 0.95)
    for m in (0.01, 0.2, 0.5, 1.0):
        c = math.sqrt(m)
        w = waist(D, Q, c)
        ks, kd, ps, pd = need(w / c, Q / w**2)
        up = Tube(w / c, Q / w**2, n=500, far=40 * w / c).low(0) > 0
        rows.append((m, w, Q / w**2, ks * c, kd * c, max(ps, pd) * m / (ONE * Q), up))
    ok = ends[0.01] > 0 and ends[0.26] > 0 and ends[0.35] == 0 == near6 and all(r[6] and r[5] < 0.6 for r in rows)
    ok = ok and all(3 * r[3] + r[4] < 0 for r in rows)
    l5 = [(1.616255e-35**2 * v) ** (1 / 3) for v in ELL]
    part = [10 / w for w in WRITE]                                       # in the middle at any time, ten clocks' worth
    wide = [math.sqrt(p) * r / v for p, r, v in zip(part, RH, l5)]
    gain = [w / (2 * 7.9e27) for w in (*WRITE, 2e28, 9e28)]              # below this it glows away faster than it fills
    return ok and max(wide) < 1, "planes 4.2 apart: the tube is gone past 0.26 to 0.35 E; 6.2 apart: none yet at " \
        "0.04 E.  %.1f apart, weight: waist, lines; sideways, depth (s r_h); threads a line: " % D + "; ".join(
            "%.2f E: %.2f, %.2f; %+.3f, %+.3f; %.2f" % r[:6] for r in rows) + ".  Part by part %s E are there at " \
        "once, as a hole %s least lengths wide.  It fills faster than it glows from %s E on (lines), %s (light), on " \
        "one plane" % (two(part), two(wide, "%.2f"), two(gain[:2]), two(gain[2:]))


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17]


def main():
    arg, bad = sys.argv[1:] or ["--selftest", "--mutants"], 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            ok, txt = c()
            bad += not ok
            print("h%-2d %s %4.1fs %s: %s" % (i, "ok  " if ok else "FAIL", time.time() - t, c.__doc__, txt), flush=True)
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, IndexError, RuntimeError, np.linalg.LinAlgError):
                caught = True
            bad += not caught
            print("m%-2d %s %4.1fs" % (i, "caught" if caught else "NOT CAUGHT", time.time() - t), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
