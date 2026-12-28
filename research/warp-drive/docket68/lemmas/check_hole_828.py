#!/usr/bin/env python3
"""CHECK-HOLE-828: second reader's own sums on HOLE-828 (what holds the hole).  Own code, own road; numpy, scipy.

Units: the hole's radius c = 1, light speed 1 (a clock is 1), s = half a plane's push = 1.  Everything is worked in the
hole's flat ("isotropic") coordinates: e the flat distance, m = 1/(4 e^2), sizes (1 + m), clocks (1 - m)/(1 + m).  A
sheet with 676's lines is then the shortest curve for the weight (1 - m) sqrt((1 + m)^4 X^4 + Q^2).  Its second change is
the energy itself, differenced twice in long numbers, sheet and lines both free.  A shift is counted in flat measure.
exact:    k2 (light hole), k3's bound, k5's laws, k8, k9's reason, k11
computed: k1, k3, k4, k6, k9, k10
estimate: k7 (snapping), k12 (kicks, life)
READ:     sizes 8.5e-18, 2.1e-16 m; ell 0.667 nm, 10.607 um; shortest writes on the lines 1e-6, 6e-4 s, as light 2e28,
          9e28 clocks; charges in the bulk 1,100; 8.9 TeV = the heavy field at strength one (HEAVY-659, 3; CHECK-769,
          0.7), its top 5,800; 46; a hole's life on one plane 7.9e27 clocks (CORE-792); lines snap from b = 1.4 on
assumed:  Einstein's law in the bulk; 676's filling; thin sheets; weights that keep their place on the sheet (k4)
Closed here: how shares are found or read; coupled sides; quiet states of light.
Run: --selftest, --mutants, or no argument for both.
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, splu

PI, ALPHA, HBC, QE = math.pi, 7.2973525693e-3, 3.16152677e-26, 1.602176634e-19
GN, C, LONG = 6.6743e-11, 299792458.0, np.longdouble
RH, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)
PUSH = [3 * C**4 / (8 * PI * GN * v * v) for v in ELL]                   # s, J/m^3
EJ = [3 * PI * C**4 * r * r / (8 * GN * v) for r, v in zip(RH, ELL)]     # E, J
LINEW, LIGHTW = (1e-6 * C / RH[0], 6e-4 * C / RH[1]), (2e28, 9e28)       # writes, clocks
ONE = 8 * PI * ALPHA                                                     # pull of one thread a line, over b r0^2


def iso(r):
    return (r + math.sqrt(r * r - 1)) / 2


def slope(X, Z, Q, hole):
    """gradient of ln(weight)"""
    e2 = X * X + Z * Z
    m = 1 / (4 * e2) if hole else 0.0
    g = (1 + m) ** 4 * X**4 + Q * Q
    c = 2 * m / e2 / (1 - m) - 4 * m / e2 * (1 + m) ** 3 * X**4 / g
    return c * X + 2 * (1 + m) ** 4 * X**3 / g, c * Z


def ray(at, Q, hole, far):
    """a half sheet from (X, Z, angle) outward: its depth far off, its pull over 4 pi"""
    def rhs(l, u):
        gx, gz = slope(u[0], u[1], Q, hole)
        return [math.cos(u[2]), math.sin(u[2]), -math.sin(u[2]) * gx + math.cos(u[2]) * gz]

    def end(l, u):
        return u[0] - far
    end.terminal = True
    X, Z, a = solve_ivp(rhs, (0, 20 * far), at, rtol=1e-12, atol=1e-13, events=end, method="DOP853").y[:, -1]
    return np.array([Z + X * math.tan(a), X * X * math.tan(a)])


class Sheet:
    """half a tube round the hole, or (rim: angle from the depth's axis) a plane that runs into the hole's face.
    P: pull of all threads; ring = (m, from, to): weights m rho^2 sin^2 on each half, in their place"""

    def __init__(s, r0, b, P=0.0, hole=True, far=40.0, n=300, odd=False, ring=None, rim=None):
        s.b, s.P, s.hole, s.odd, s.ring = b, P, hole, odd, ring
        X0 = iso(r0) if hole else r0
        m = 1 / (4 * X0 * X0) if hole and not rim else 0.0
        s.X0, s.O, s.r0, s.Q = X0, 1 + m, r0, b * r0 * r0
        if rim:
            t = math.radians(rim)
            s.Q, at = b * math.sin(t) ** 2, (0.50005 * math.sin(t), 0.50005 * math.cos(t), PI / 2 - t)
        else:
            s.W = (1 - m) * math.sqrt(s.O**4 * X0**4 + s.Q**2)
            at = (X0, 0.0, math.acos(P * (1 - m) / (8 * PI * s.W)))

        def rhs(l, u):
            X, Z, a = u
            gx, gz = slope(X, Z, s.Q, hole)
            if ring:
                e2 = X * X + Z * Z
                k = 1 / (4 * e2)
                k = s.load(X, Z) * 4 * k / e2 / (1 + k) ** 2 / (1 - k) / math.sqrt((1 + k) ** 4 * X**4 + s.Q**2)
                gx, gz = gx + k * X, gz + k * Z
            return [math.cos(a), math.sin(a), -math.sin(a) * gx + math.cos(a) * gz]

        def end(l, u):
            return u[0] - far * X0
        end.terminal = True
        so = solve_ivp(rhs, (0, 99 * far * X0), at, rtol=1e-11, atol=1e-13, events=end, dense_output=True,
                       method="DOP853", max_step=0.3 if ring else np.inf)
        S, h = so.t[-1], X0 if X0 > 0.8 or rim is None and not hole else max(X0 - 0.5, 0.02)
        s.l = h * np.sinh(np.linspace(0, math.asinh(S / h), n + 1))
        s.l[-1] = S
        s.X, s.Z, s.a = so.sol(s.l)
        s.nx, s.nz = np.sin(s.a), -np.cos(s.a)
        if not rim:
            s.nx[0], s.nz[0] = (0.0, 1.0) if odd else (1.0, 0.0)
        h = np.diff(s.l)
        s.wt = np.zeros(n + 1)
        s.wt[1:] += h / 2
        s.wt[:-1] += h / 2

    def load(s, X, Z):
        O = 1 + 1 / (4 * (X * X + Z * Z))
        m, a, b = s.ring
        return m * (O * X) ** 2 * np.sin(PI * np.clip((O * X - a) / (b - a), 0, 1)) ** 2 * O

    def energy(s, v, l):
        """each element's energy, both halves; v = moves along (nx, nz) at its two ends, the lines' shift there"""
        c, wg = [np.asarray(x, dtype=LONG)[:, None] for x in leggauss(l + 6)]
        P = Legendre.basis(l)
        sn, d1, d2 = np.sqrt(1 - c * c), P.deriv(1)(c), P.deriv(2)(c)
        Y, Yt, Ytt, h = P(c), -sn * d1, sn * sn * d2 - c * d1, np.diff(s.l).astype(LONG)
        p, q = (v[0] * s.nx[:-1], v[1] * s.nx[1:]), (v[0] * s.nz[:-1], v[1] * s.nz[1:])
        pm, qm = (p[0] + p[1]) / 2, (q[0] + q[1]) / 2
        R, Z = (s.X[:-1] + s.X[1:]) / 2 + pm * Y, (s.Z[:-1] + s.Z[1:]) / 2 + qm * Y
        Ru, Zu = (np.diff(s.X) + (p[1] - p[0]) * Y) / h, (np.diff(s.Z) + (q[1] - q[0]) * Y) / h
        Rt, Zt, a, au = pm * Yt, qm * Yt, (v[2] + v[3]) / 2, (v[3] - v[2]) / h
        lab = s.Q * (sn * np.cos(a * Yt) + c * np.sin(a * Yt))
        Ft, Fu = lab * (1 + a * Ytt), lab * au * Yt
        uu, ut, tt, ff = Ru**2 + Zu**2, Ru * Rt + Zu * Zt, Rt**2 + Zt**2 + R**2, (R * sn) ** 2
        m = 1 / (4 * (R * R + Z * Z)) if s.hole else 0.0
        D = (1 + m) ** 4 * (uu * tt - ut**2) * ff + uu * Ft**2 - 2 * ut * Ft * Fu + tt * Fu**2
        return 4 * PI * (wg * (1 - m) * np.sqrt(D) / sn).sum(0) * h

    def twice(s, l, e):
        size, h, H = np.maximum(np.hypot(s.X, s.Z), 0.3), np.diff(s.l), {}
        z = (size[:-1] + size[1:]) / 2
        ep = [np.minimum(z, 4 * h) * e] * 2 + [np.minimum(1.0, 4 * h / z) * e] * 2
        f = lambda *d: s.energy([dict(d).get(i, 0.0) * ep[i] for i in range(4)], l)
        f0, on = f(), [(f((i, 1)), f((i, -1))) for i in range(4)]
        for i in range(4):
            H[i, i] = (on[i][0] + on[i][1] - 2 * f0) / ep[i] ** 2
            for j in range(i):
                H[i, j] = H[j, i] = (f((i, 1), (j, 1)) + f((i, -1), (j, -1)) - f((i, 1), (j, -1)) - f(
                    (i, -1), (j, 1))) / (4 * ep[i] * ep[j])
        return H

    def form(s, l, tie=1.0):
        """second change: moves, lines' shifts, last the weights and far planes moved as one (sideways or in depth)"""
        n, keep = len(s.l), (s.nx.copy(), s.nz.copy())
        if l == 0 and s.odd:
            s.nx[-1], s.nz[-1] = 0.0, 1.0
        A, B = s.twice(l, 1e-4), s.twice(l, 2e-4)
        i = np.arange(n - 1)
        at = [i, i + 1, n + i, n + i + 1]
        k4 = [(a, b) for a in range(4) for b in range(4)]
        K = coo_matrix((np.concatenate([((4 * A[k] - B[k]) / 3).astype(float) for k in k4]), (np.concatenate(
            [at[a] for a, _ in k4]), np.concatenate([at[b] for _, b in k4]))), shape=(2 * n + 1,) * 2).tolil()
        if s.P and not s.odd:                                            # threads: length to r(e); ends on the lines
            r1, r2 = (1 - 1 / (4 * s.X0**2), 1 / (2 * s.X0**3)) if s.hole else (1.0, 0.0)
            K[0, 0] += s.P * r2 / (2 * l + 1)
            K[0, n] -= tie * s.P * r1 * l * (l + 1) / (2 * l + 1)
            K[n, 0] = K[0, n]
        if s.ring:
            s.dust = 8 * PI * s.wt * s.load(s.X, s.Z)
            e2, co, si = s.X**2 + s.Z**2, np.cos(s.a), np.sin(s.a)
            N1, N2 = 8 / (4 * e2 + 1) ** 2, -64 / (4 * e2 + 1) ** 3
            pn, pt, y = s.X * s.nx + s.Z * s.nz, s.X * co + s.Z * si, 1 / (2 * l + 1)
            pT, TT = (co * pt, co**2 / 3 + 2 / 3) if l else (si * pt, si**2)
            for j in np.nonzero(s.dust)[0]:
                w = s.dust[j]
                K[j, j] += w * y * (2 * N1[j] + 4 * N2[j] * pn[j] ** 2)
                K[j, 2 * n] += w * y * 4 * N2[j] * pn[j] * pT[j]
                K[2 * n, j] = K[j, 2 * n]
                K[2 * n, 2 * n] += w * (2 * N1[j] * TT[j] + 4 * N2[j] * pT[j] ** 2 * y)
        T = np.ones(2 * n + 1)
        T[n - 1] = T[2 * n - 1] = 0
        T = (diags(T) + coo_matrix(([s.nx[-1], -1 / s.X[-1]] if l else [1.0, 0.0], (
            [n - 1, 2 * n - 1], [2 * n, 2 * n])), shape=(2 * n + 1,) * 2)).tocsc()
        free = np.ones(2 * n + 1, bool)
        free[n - 1] = free[2 * n - 1] = free[2 * n] = False
        if l == 0:
            free[n:] = False
        if s.odd:
            free[n] = False
            free[0] = l > 0                                              # along the tube it is a name only
        s.nx, s.nz = keep
        return (T.T @ K.tocsc() @ T).tocsc(), free

    def grip(s, tie=1.0):
        """force for a unit that the waist is moved by sideways, all else free"""
        K, k = s.form(1, tie)
        i = np.where(k)[0]
        x = np.zeros(len(i))
        x[0] = 1
        return 1 / float(splu(K[i][:, i].tocsc()).solve(x)[0])

    def moved(s, l):
        """force on the hole for a unit that it is moved by against weights and planes, the tube free"""
        K, k = s.form(l)
        i, g = np.where(k)[0], K.shape[0] - 1
        x = splu(K[i][:, i].tocsc()).solve(-K[i][:, [g]].toarray().ravel())
        return float(K[g, g] + (K[[g]][:, i] @ x)[0])

    def inert(s, l):
        m = 1 / (4 * (s.X**2 + s.Z**2)) if s.hole else 0 * s.X
        O = 1 + m
        N, w = np.maximum((1 - m) / O, 1e-9), np.sqrt(O**4 * s.X**4 + s.Q**2)
        M = 8 * PI * s.wt * O / N / (2 * l + 1)
        return np.concatenate([M * w * O**2, M * l * (l + 1) * s.Q**2 * (O * s.X) ** 2 / w, [1.0]])

    def rate(s, l, law="free", sig=-0.3):
        """growth a clock.  law, for each patch of the waist: size, shape (size too), place"""
        K, k = s.form(l)
        n, M = len(s.l), diags(s.inert(l)).tocsc()
        if law == "place" or law != "free" and l == 0 or law == "shape" and l > 1:
            k[0], k[n] = False, k[n] and law == "place"
        elif law != "free":                                              # size kept: the lines' shift follows the move
            t = np.ones(2 * n + 1)
            t[n], k[n] = 0, False
            r, r1 = s.X0 + 1 / (4 * s.X0), 1 - 1 / (4 * s.X0**2)
            T = (diags(t) + coo_matrix(([-2 * r1 / (r * l * (l + 1))], ([n], [0])), shape=(2 * n + 1,) * 2)).tocsc()
            K, M = T.T @ K @ T, T.T @ M @ T
        i = np.where(k)[0]
        e = float(eigsh(K.tocsc()[i][:, i], k=1, M=M.tocsc()[i][:, i], sigma=sig, return_eigenvectors=False)[0])
        return math.sqrt(-e) if e < -1e-6 else 0.0


def side(r0, b, P=0.0, n=150):
    """hold sideways: two steps, less the bare tube's on the same grid (nought, the planes being endless)"""
    f = lambda k: Sheet(r0, b, P, n=k).grip() - iso(r0) * Sheet(1, b, 0.0, False, n=k).grip()
    a, c = f(n), f(2 * n)
    return c + (c - a) / 3


def deep(r0, b, P=0.0, hole=True, h=1e-4):
    """hold in depth, by the pull that reaches the planes"""
    X0 = iso(r0) if hole else r0
    m = 1 / (4 * X0 * X0) if hole else 0.0
    Q = b * r0 * r0
    a0 = math.acos(P * (1 - m) / (8 * PI * (1 - m) * math.sqrt((1 + m) ** 4 * X0**4 + Q * Q)))
    z = h * X0 if P else 0.0                                             # with threads the ends slide along the lines
    f = lambda F: ray((X0, z, a0 + h), Q, hole, F) - ray((X0, -z, a0 - h), Q, hole, F)
    k = [8 * PI * d[1] / d[0] for d in (f(100 * r0), f(200 * r0))]
    return float(2 * k[1] - k[0])


def rim(deg, Q, far=400.0):
    t = math.radians(deg)
    f = lambda F: ray((0.50005 * math.sin(t), 0.50005 * math.cos(t), PI / 2 - t), Q, True, F)
    return 2 * f(far) - f(far / 2)


def frozen(r0, b, n=1500):
    """the tube moved as it is: its four second changes added up (exact but for the sum's steps)"""
    s = Sheet(r0, b, far=60.0, n=n)
    e2 = s.X**2 + s.Z**2
    m = 1 / (4 * e2)
    g = np.sqrt((1 + m) ** 4 + (s.Q / s.X**2) ** 2)
    f2 = 2 * (1 + m) ** 2 / g * (-2 * (1 + m) + (1 - m) * (3 - 2 * (1 + m) ** 4 / g**2))
    return float(np.trapezoid(f2 * 4 * m * m / e2 * 8 * PI * s.X**2, s.l))


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------------------- the checks
def k1(mut=False):
    """the page's holds, by my road"""
    want, rows, ok = ((1.72, 1.25, -0.99, 0.20), (2.3, 1.25, -0.30, -0.11), (2.6, 1.3, -0.24, 0.02)), [], True
    for r0, b, a, d in want:
        ks, kd = side(r0, b) / Sheet(r0, b, n=8).O ** 2, deep(r0, b, hole=not mut)
        ok = ok and abs(ks - a) < 0.01 and abs(kd - d) < 0.01
        rows.append((r0, b, ks, kd))
    return ok, "waist, lines: sideways (by the waist's own metre), depth, s c: " + "; ".join("%.2f, %.2f: %+.2f, %+.2f"
                                                                                           % r for r in rows)


def k2(mut=False):
    """a light hole and anything at rest, by gravity alone: the four holds add up to nought"""
    rng, h, worst = np.random.default_rng(3), 1e-3, 0.0
    p = 2 if not mut else 1                                              # the bulk's pull: 1/r^2
    for _ in range(200):
        x = rng.normal(size=(6, 4)) * 2
        x += np.sign(x) * 0.8
        w, I = rng.normal(size=6), np.eye(4) * h
        f = lambda y: float(np.sum(w / np.linalg.norm(x - y, axis=1) ** p))
        q = [(f(I[i]) + f(-I[i]) - 2 * f(0 * I[0])) / h**2 for i in range(4)]
        worst = max(worst, abs(sum(q)) / max(map(abs, q)))
    own = [4 * PI**2 * r / v for r, v in zip(RH, ELL)]                   # 4/ell^2 times E, the bulk's own bend
    return worst < 1e-3, "any still weights, lines, planes with a bend of their own: sum/largest under %.0e.  The " \
        "bulk's own bend adds %s s c for E, the good way" % (worst, two(own, "%.0e"))


def k3(mut=False):
    """a hole of E in a tube: a bound, and how far the rule goes"""
    top = max(frozen(r, b) * r**3 for r in (1.5, 2, 3, 6, 15, 60) for b in (0, 0.5, 1, 1.25))
    edge = [brentq(lambda b: frozen(r, b, 500), 1.0, 2.5, xtol=1e-3) for r in (1.72, 2.6, 4.1, 60)]
    rows = []
    for r0, b in ((1.72, 1.25), (2.6, 1.4), (4.1, 1.35), (2.6, 3.0), (4.1, 10.0)):
        rows.append((r0, b, ((3 if not mut else 0) * side(r0, b) + deep(r0, b)) * r0**3, frozen(r0, b) * r0**3))
    ok = top < 0 and all(t < min(j, -7) for *_, t, j in rows)
    return ok, "3 x sideways + depth is under the stiff tube's own sum, and that is under nought for b to 1.25 at any " \
        "waist (x waist^3: %.2f at most; it ends at b = %s for waists 1.7, 2.6, 4.1, 60).  Beyond, computed; waist, " \
        "lines: rule, bound, x waist^3: " % (top, ", ".join("%.2f" % v for v in edge)) + "; ".join(
            "%.1f, %.2f: %.0f, %.2f" % r for r in rows)


def k4(mut=False):
    """TURN-823's near ring: it holds the tube and throws the hole off, every way"""
    rows, ok = [], True
    for r0, b, m in ((1.531, 1.4, 150), (1.72, 1.25, 60)):
        ring = (m if not mut else 5, 1.5 * r0, 4 * r0)
        a, o = Sheet(r0, b, ring=ring, n=250), Sheet(r0, b, ring=ring, n=250, odd=True)
        g, x, z = a.rate(1), a.moved(1), o.moved(0)
        ok = ok and g == 0 and x < -20 and z < -5
        rows.append((r0, x, z, math.sqrt(PI**2 * ELL[0] / RH[0] / -x), math.sqrt(PI**2 * ELL[1] / RH[1] / -x)))
    return ok, "waist: hold on the hole sideways, in depth (s c), e-fold: " + "; ".join(
        "%.2f: %.0f, %.0f, %.0e; %.0e clocks" % r for r in rows) + ".  The tube itself no longer slides"


def k5(mut=False):
    """the threads' law, without the hole's bend"""
    P, b = 0.05, 1.25
    ks = (Sheet(1, b, P, False).grip(1.0 if not mut else 0.0) - Sheet(1, b, 0.0, False).grip()) / P
    kd = deep(1, b, P, False) / P
    return near(ks, 2 / 3, 0.02) and near(kd, 2 / (3 + b * b), 1e-2), "hold / pull %.3f sideways, %.4f in depth (2/3 " \
        "and 2/(3 + b^2) = %.4f)" % (ks, kd, 2 / (3 + b * b))


def k6(mut=False):
    """one thread a line: from which waist it is enough depends on b"""
    out, ok = [], True
    for b, no, yes in ((1.15, 3.6, 4.4), (1.25, 2.2, 2.5), (1.4, 2.4, 2.8)):
        v = [min(side(r, b, ONE * b * r * r, 100), deep(r, b, ONE * b * r * r)) for r in (no if not mut else yes, yes)]
        f = lambda F: ray((iso(yes), 0, PI / 2), b * yes * yes, True, F)[0]
        ok = ok and v[0] < 0 < v[1]
        out.append((b, no, v[0], yes, v[1], 4 * f(800.0) - 2 * f(400.0)))
    return ok, "; ".join("b %.2f: waist %.1f lacks %.2f, %.1f holds with %.2f (planes %.1f c apart)" % r for r in out)


def k7(mut=False):
    """snapping: where 1,100; 9 come from, and the 'three times'"""
    e, r0, b, out = math.sqrt(4 * PI * ALPHA), 2.6, 1.3, []
    for p, r, w, wl, m in zip(PUSH, RH, LINEW, LIGHTW, (1100, 8.9)):
        ev = HBC / QE / 1e12
        T, N = e * math.sqrt(p / HBC), 2 * e * b * (r0 * r) ** 2 * math.sqrt(p / HBC)
        M = (p / HBC) ** 0.25 * ev                                       # M^4 = strength x push/2, strength one
        x = T * r * r * (r0 - 1) / 2 / PI
        out.append((M, PI * (M / ev) ** 2 / T, x * math.exp(-PI * (m / ev) ** 2 / T), *(math.sqrt(T * math.log(
            x * q) / PI) * ev / M * (1 if not mut else 2) for q in (N * w, w / 0.4, N * wl))))
    ok = near(out[0][0], 1100, 0.03) and near(out[1][0], 8.9, 0.03) and near(out[0][1], out[1][1], 1e-9)
    ok = ok and near(out[0][1], PI / e, 1e-9) and all(2.4 < v < 3.3 for o in out for v in o[3:])
    return ok, "strength one gives %s TeV, and pi/e = %.2f in the exponent at any ell.  Snaps a clock: %s.  Asked, " \
        "times that weight: %s (lines' write, none lost), %s (a third lost), %s (light's write)" % (
            two([o[0] for o in out], "%.0f"), PI / e, *(two([o[j] for o in out], f) for j, f in (
                (2, "%.0e"), (3, "%.2f"), (4, "%.2f"), (5, "%.2f"))))


def k8(mut=False):
    """a charge pulled across a line isn't held, it goes round: force/(charge x lines) of light's speed"""
    out = []
    for f in (0.02, 0.3, 0.9, 1.2):                                      # force over charge x lines; lines along z
        def rhs(t, u):
            v = u[2:] / math.sqrt(1 + u[2] ** 2 + u[3] ** 2)
            return [*v, f + (v[1] if not mut else 0), -v[0] if not mut else 0]
        T = 4000.0
        y = solve_ivp(rhs, (0, T), [0, 0, 0, 0], rtol=1e-9, atol=1e-9).y[:, -1]
        out.append((f, y[0] / T, y[1] / T))
    ok = all(near(-o[2], o[0], 0.03) and abs(o[1]) < 0.01 for o in out[:3]) and out[3][1] > 0.1
    return ok, "pull / (e B): speed along the pull, across it: " + "; ".join("%.2f: %.3f, %.3f" % o for o in out) + \
        ".  e B is b times a thread's pull (exact), so ends drift round the shift's axis and stay evenly spread"


def k9(mut=False):
    """162 for each patch of the waist: its size, its shape, its place"""
    rows, ok = [], True
    for r0, b, sig in ((1.0058, 1.25, -3.0), (1.72, 1.25, -0.3)):
        s = Sheet(r0, b, far=60.0, n=300)
        g = {w: [s.rate(l, w if not mut or w != "size" else "place", sig) for l in range(4)] for w in (
            "free", "size", "shape", "place")}
        ok = ok and g["size"][0] == g["shape"][0] == 0 == max(g["place"]) and near(g["size"][1], g["free"][1], 0.02)
        ok = ok and near(g["shape"][1], g["size"][1], 1e-6) and max(g["shape"][2:]) == 0
        ok = ok and near(g["size"][2] + 1, g["free"][2] + 1, 0.01)
        rows.append("%.3f: " % r0 + ", ".join("%s %s" % (w, " ".join("%.3f" % v for v in g[w])) for w in g))
    return ok, "waist: growth a clock, round, slide, two, three lobes: " + "; ".join(rows)


def k10(mut=False):
    """both planes run into the hole, all of E there: hold, dents, how far apart, and as it empties"""
    rows, dents, ok = [], 9.0, True
    for f, deg in ((1.0, 70), (1.25, 60), (1.4, 60), (1.4, 45), (1.4, 85)):
        q = f * math.sin(math.radians(deg)) ** 2 * (1 if not mut else 0.1)
        d, m = rim(deg + 0.05, q) - rim(deg - 0.05, q), rim(deg, q)
        rows.append((f, deg, 2 * m[0], 8 * PI * d[1] / d[0]))
        s = Sheet(1, f, n=100, rim=deg, far=80.0)
        for l in range(6):
            K, k = s.form(l)
            i, w = np.where(k)[0], 1 / np.sqrt(s.inert(l) + 1e-30)
            dents = min(dents, np.linalg.eigvalsh(w[i][:, None] * K[i][:, i].toarray() * w[i][None])[0])
    ok = near(rows[0][3], 4.5, 0.02) and near(rows[1][3], 4.5, 0.02) and rows[3][3] > 0 and dents > 0
    Q, D, left = 1.25 * 0.75, rows[1][2], []
    for x in (0.95, 0.8, 0.6):                                           # hole's width as E goes, planes and lines kept
        t = brentq(lambda t: 2 * x * rim(t, Q / x**2)[0] - D, 50, 80, xtol=1e-2)
        left.append((x * x, Q / x**2 / math.sin(math.radians(t)) ** 2))
    return ok and left[-1][1] > 3, "lines, rim's angle: planes apart, hold in depth: " + "; ".join(
        "%.2f, %d: %.2f c, %+.1f s c" % r for r in rows) + ".  Dents of 0 to 5 lobes: none falls (lowest %.0e).  As " \
        "it empties, share of E: lines' strength at the face: " % dents + "; ".join("%.2f: %.1f" % v for v in left)


def k11(mut=False):
    """straight through the middle: from our plane's rim to position n's"""
    t, off = np.radians(np.linspace(40, 85, 10)), 0.0
    for th in t:
        for ph in np.linspace(0, 6, 7):
            p = np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])
            q = -p if not mut else p * [-1, -1, 1]
            off = max(off, abs(math.acos(q[2]) - (PI - th)))             # their rim lies at the mirrored angle
    ev = [HBC / r / QE / 1e9 for r in RH]
    return off < 1e-9, "opposite points of the face: ours on theirs, off by %.0e.  In a tube neither plane touches " \
        "the hole, and one quantum of %s GeV can't leave its plane (it takes 1,100; 9 TeV)" % (off, two(ev, "%.2g"))


def k12(mut=False):
    """how long, how firmly: strays, and the hole's own life"""
    n, unit = [e * r / HBC for e, r in zip(EJ, RH)], [p * r**4 / HBC for p, r in zip(PUSH, RH)]
    hold = [100 / u * (1 if not mut else 1e9) for u in unit]             # n kicks of hbar/r on E: 1/2 hbar c/r of heat
    bare = [100 * a / (62 * u) / u for a, u in zip(n, unit)]
    stray = [w / math.sqrt(3 * a) * r for w, a, r in zip(LINEW, n, RH)]
    life = [7.9e27 / 2 / w for w in (*LINEW, *LIGHTW)]
    ok = max(hold) < 1e-13 and near(bare[0], 2e-10, 0.3) and near(bare[1], 1e-4, 0.3) and life[1] > 1e6 > 1 > life[2]
    return ok, "sideways, to stay within c/10: %s s c with E in it, %s bare (record 2e-10; 1e-4).  Left free it " \
        "strays %s m in the shortest write.  Between two planes it lasts %s writes on the lines, %s as light" % (
            two(hold, "%.0e"), two(bare, "%.0e"), two(stray), two(life[:2], "%.0e"), two(life[2:], "%.2f"))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12]


def main():
    arg, bad = sys.argv[1:] or ["--selftest", "--mutants"], 0
    for flag, mut in (("--selftest", False), ("--mutants", True)):
        for i, c in enumerate(CHECKS if flag in arg else [], 1):
            t = time.time()
            try:
                ok, txt = c(mut)
            except (ValueError, ZeroDivisionError, RuntimeError, np.linalg.LinAlgError) as x:
                ok, txt = False, repr(x)
            bad += ok if mut else not ok
            if mut:
                print("m%-2d %s %4.1fs" % (i, "NOT CAUGHT" if ok else "caught", time.time() - t), flush=True)
            else:
                print("k%-2d %s %4.1fs %s: %s" % (i, "ok  " if ok else "FAIL", time.time() - t, c.__doc__, txt),
                      flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
