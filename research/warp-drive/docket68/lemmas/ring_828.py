#!/usr/bin/env python3
"""RING-828: the ring of weight round the tube, the hole in its middle, and the planes' distance (items 828, 830, 832).
Own code; numpy, scipy.  Page: RING-828.md.

Units: hole's radius c = 1 when it weighs E, light speed 1 (a clock is 1), s = half a plane's push = 1, so
E = pi^2 ell/c in s c^3.  The still hole by height y over its face: dy^2 + (1 + y^2) dOmega_3, clocks y/sqrt(1 + y^2).
The sheet carries 676's lines: energy sqrt(rho^4 + Q^2) for each length and solid angle, Q = b r0^2, r0 the waist.
exact:    r1 (holds of what is at rest), r3 (holds of what circles; flat planes, weak pull), r11's sign, r12's count
computed: r2, r4 to r7, r9, r13, r14 (thin light sheet, second change of its energy from the embedding, lines free; a
          ring as weight on it: kept in place, fast to the lines, or in pieces that circle; r9, r14: round, in time)
estimate: r8, r10, r12's price
READ:     c = 8.5e-18, 2.1e-16 m; ell = 0.667 nm, 10.607 um; write 4e19, 9e20 clocks as charge, 2e28, 9e28 as light
          (LACK-769, CHAIN-B1); a pole 51,700 and 410 TeV (CHECK-778); a hole on a plane lives 7.9e27 m^2 clocks
          (WEIGHT-784); B* x ell = 4.26e18 T m on half a push (OPEN-FIELDS-784); gap's wave (GAP-769); l5 = c/1.52e9
assumed:  Einstein's law in the bulk, thin planes, their distance held far off; r9, r14: a weight just there or gone
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest, --mutants, or no argument for both.
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.linalg as sl
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.sparse import bmat, diags
from scipy.sparse.linalg import splu, spsolve
from scipy.special import sph_harm_y

PI = math.pi
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
LA = [e / c for c, e in SIZE]
EA = [PI**2 * v for v in LA]                                        # E in s c^3
GN, CL = 6.6743e-11, 299792458.0
SJ = [3 * CL**4 / (8 * PI * GN * e * e) for _, e in SIZE]           # s in J/m^3
EJ = [a * s * c**3 for a, s, (c, _) in zip(EA, SJ, SIZE)]           # E in J
R823 = ((1.531, 1.4, 150.0), (1.6, 1.25, 100.0), (1.72, 1.25, 60.0))


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.0e"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------- a still sheet and its ring
def geo(y, th, al):
    """slopes and second slopes of ln(clocks) and ln(rho) along the sheet (t) and square to it (n)"""
    r = np.sqrt(1 + y * y)
    st, ct = np.sin(th), np.cos(th)
    ny, nt, ty, tt = -np.sin(al), np.cos(al), np.cos(al), np.sin(al)
    Ny, ly, lt = 1 / y - y / r**2, y / r**2, ct / (st * r)
    Hy, Ht = -1 / y**2 - 1 / r**2 + 2 * y * y / r**4, y / r**2 * Ny
    Ly, Lt, Lx = 1 / r**2 - 2 * y * y / r**4, -1 / (st * r) ** 2 + y / r**2 * ly, -y / r**2 * lt
    return dict(r=r, rho=r * st, N=y / r, nN=ny * Ny, tN=ty * Ny, nl=ny * ly + nt * lt, tl=ty * ly + tt * lt,
                Hn=Hy * ny**2 + Ht * nt**2, Hl=Ly * ny**2 + Lt * nt**2 + 2 * Lx * ny * nt, turn=1 / r**4)


def load(rho, ring):
    return ring[0] * np.sin(PI * np.clip((rho - ring[1]) / (ring[2] - ring[1]), 0, 1)) ** 2


def shape(r0, Q, ring=None, far=100.0, lean=0.0, circ=False):
    """from the waist out; the waist may lean off the hole's level"""
    def rhs(s, u):
        y, th, al = u
        g = geo(y, th, al)
        w2 = g["rho"] ** 4 + Q * Q
        k = g["nN"] + 2 * g["rho"] ** 4 / w2 * g["nl"]
        if ring and s > 0.3:
            m = load(g["rho"], ring) * g["rho"] ** 2
            if m:
                k += m / math.sqrt(w2) * (g["nN"] - (g["tN"] / g["tl"] * g["nl"] if circ else 0))
        return [math.cos(al), math.sin(al) / g["r"], k - y / g["r"] ** 2 * math.sin(al)]
    end = lambda s, u: u[0] - far
    end.terminal = True
    return solve_ivp(rhs, (0, 30 * far), [math.sqrt(r0 * r0 - 1), PI / 2 + lean, -PI / 2], rtol=1e-9, atol=1e-11,
                     events=end, dense_output=True, method="DOP853", max_step=max(0.4, ring[2] / 30) if ring else np.inf)


def ends(so):
    """height of the plane far off, in flat measure, and its pull on the middle over 4 pi s"""
    y, th, al = so.y[:, -1]
    r = math.sqrt(1 + y * y)
    e = (r + y) / 2
    z, x, de, dt = e * math.cos(th), e * math.sin(th), e / r * math.cos(al), math.sin(al) / r
    sl_ = (de * math.cos(th) - x * dt) / (de * math.sin(th) + z * dt)
    return z + x * sl_, x * x * sl_ + z / x


class Sheet:
    """second change of the energy; shift phi square to the sheet, a the lines' own; tie: what the ring is fast to"""

    def __init__(self, r0, b, ring=None, far=60.0, n=400, circ=False, tie="kept"):
        self.Q = Q = b * r0 * r0
        so = shape(r0, Q, ring, far, 0.0, circ)
        self.gap, self.pull = 2 * ends(so)[0], 4 * PI * ends(so)[1]
        S, h0 = so.t[-1], min(math.sqrt(r0 * r0 - 1), 1.0)
        self.s = h0 * np.sinh(np.linspace(0, math.asinh(S / h0), n + 1))
        self.s[-1] = S
        f = lambda x: fields(so, x, ring, Q, circ, tie)
        self.A, self.B, self.h = f(self.s), f((self.s[1:] + self.s[:-1]) / 2), np.diff(self.s)
        self.wt = np.zeros(n + 1)
        self.wt[1:] += self.h / 2
        self.wt[:-1] += self.h / 2

    def mats(self, l, loose=False, waist=True, heavy=False):
        A, B, L, t, n = self.A, self.B, l * (l + 1), self.wt, len(self.s)
        K = stiff(self.h, B["N"] * B["w"]) + diags(t * (A["N"] * A["rho"] ** 2 * L / A["w"] + A["U"]))
        more = A["m"] if heavy else 0 * A["m"]
        M, keep = diags(t * (A["w"] + more) / A["N"]), np.ones(n, bool)
        if l:
            K2 = stiff(self.h, L * B["N"] * B["rho"] ** 2 / B["w"])
            K2 = K2 + diags(t * A["N"] * A["rho"] ** 4 / A["w"] ** 3 * L * L)
            X = diags(t * A["C"] * L)
            K = bmat([[K, X], [X, K2]])
            M = bmat([[M, None], [None, diags(t * L * A["rho"] ** 2 / A["N"] * (1 / A["w"] + more / self.Q**2))]])
            keep = np.ones(2 * n, bool)
            keep[-1] = False
        keep[0], keep[n - 1] = waist, loose
        i = np.where(keep)[0]
        return K.tocsc()[i][:, i], M.tocsc()[i][:, i]

    def falls(self, l):
        return minus(self.mats(l)[0])

    def rate(self, l, heavy=False):
        K, M = self.mats(l, heavy=heavy)
        e = sl.eigh(K.toarray(), np.diag(M.diagonal()), eigvals_only=True, subset_by_index=[0, 0])[0]
        return math.sqrt(-e) if e < 0 else 0.0

    def along(self):
        """force that sends the hole back for a unit along the depth, planes held far off, s c"""
        K = self.mats(0, loose=True, waist=False)[0]
        x = np.zeros(K.shape[0])
        x[-1] = 1
        x[:-1] = spsolve(K[:-1][:, :-1].tocsc(), -K[:-1, -1].toarray().ravel())
        return 8 * PI * float(x @ (K @ x))

    def weight(self):
        return 4 * PI * float(np.sum(self.wt * self.A["m"]))

    def press(self):
        return float((self.A["m"] / self.A["rho"] ** 2 * self.A["v2"] / 2).max())


def fields(so, x, ring, Q, circ=False, tie="kept"):
    g = geo(*so.sol(x))
    w = np.sqrt(g["rho"] ** 4 + Q * Q)
    G, m = 2 * g["rho"] ** 4 / w**2, (load(g["rho"], ring) * (x > 0.3) if ring else 0 * w) * g["rho"] ** 2
    v2 = np.where(m > 0, g["tN"] / np.where(g["tl"] == 0, 1, g["tl"]), 0.0)
    vv = v2 if circ else 0 * v2
    push, W1 = g["nN"] - vv * g["nl"], g["nN"] + G * g["nl"]
    k = W1 + m / w * push
    U = g["N"] * w * (g["turn"] - 2 * k * W1 + g["Hn"] + G * g["Hl"] + (4 * G - 2 * G * G) * g["nl"] ** 2 + W1**2)
    U = U + m * g["N"] * (g["Hn"] - vv * g["Hl"] + 2 * vv * (1 - vv) * g["nl"] ** 2 + push**2)
    C = g["N"] * Q / w * (g["nN"] - k - G * g["nl"]) + (m * g["N"] * push / Q if tie == "lines" else 0)
    g.update(w=w, m=m, v2=v2, U=U, C=C)
    return g


def stiff(h, c):
    d = np.zeros(len(h) + 1)
    d[1:] += c / h
    d[:-1] += c / h
    return diags([-c / h, d, -c / h], [-1, 0, 1], format="csc")


def minus(K):
    """how many ways of falling: signs of the factors"""
    lu = splu(K.tocsc(), permc_spec="NATURAL", diag_pivot_thresh=0.0, options=dict(SymmetricMode=True))
    return int(np.sum(lu.U.diagonal() < 0))


class Both:
    """both halves, a ring on our plane alone; the waist leans till the hole is pulled neither way"""

    def __init__(self, r0, b, ring, far, n=300, span=(0.3, 0.55)):
        Q = b * r0 * r0
        off = lambda t: ends(shape(r0, Q, ring, far, t))[1] - ends(shape(r0, Q, None, far, -t))[1]
        self.lean = brentq(off, *span, xtol=1e-5) if ring else 0.0
        P = []
        for ring_, t in ((None, -self.lean), (ring, self.lean)):
            so = shape(r0, Q, ring_, far, t)
            x = np.sinh(np.linspace(0, math.asinh(so.t[-1]), n + 1))
            x[-1] = so.t[-1]
            P.append((x, fields(so, x, ring_, Q), fields(so, (x[1:] + x[:-1]) / 2, ring_, Q), ends(so)[0]))
        (x, A, B, z), (x1, A1, B1, z1) = P
        self.s, self.high = np.concatenate([-x[::-1], x1[1:]]), (z1, z)
        self.A = {k: np.concatenate([A[k][::-1], A1[k][1:]]) for k in A}
        self.B = {k: np.concatenate([B[k][::-1], B1[k]]) for k in B}
        self.h = np.diff(self.s)
        self.t = np.zeros(len(self.s))
        self.t[1:] += self.h / 2
        self.t[:-1] += self.h / 2

    def K(self, l):
        A, B, L, t = self.A, self.B, l * (l + 1), self.t
        K = stiff(self.h, B["N"] * B["w"]) + diags(t * (A["N"] * A["rho"] ** 2 * L / A["w"] + A["U"]))
        if not l:
            return K.tocsc()
        K2 = stiff(self.h, L * B["N"] * B["rho"] ** 2 / B["w"]) + diags(t * A["N"] * A["rho"] ** 4 / A["w"] ** 3 * L * L)
        X = diags(t * A["C"] * L)
        i = np.arange(1, len(t) - 1)
        i = np.stack([i, i + len(t)], 1).ravel()
        return bmat([[K, X], [X, K2]]).tocsc()[i][:, i]

    def holds(self, lobes=4):
        K, n = self.K(0), len(self.t)
        i, x = np.arange(1, n - 1), np.zeros(n)
        falls = [minus(K[i][:, i])] + [minus(self.K(l)) for l in range(1, lobes + 1)]
        x[0], x[-1] = 1.0, -1.0
        x[1:-1] = spsolve(K[i][:, i], -(K[i][:, [0, n - 1]] @ np.array([1.0, -1.0])))
        return falls, 4 * PI * float(x @ (K @ x))


# ---------------------------------------------------------------------------------------- a ring in pieces that circle
def orbit(k):
    A, s = k.A, k.s
    g = lambda x: np.gradient(x, s)
    v2 = np.clip(A["tN"] / np.where(A["tl"] == 0, 1, A["tl"]), 1e-9, 0.999)
    N, rho = A["N"], A["rho"]
    e, L, Om = N / np.sqrt(1 - v2), rho * np.sqrt(v2 / (1 - v2)), N * np.sqrt(v2) / rho
    push = A["nN"] - v2 * A["nl"]
    return dict(v2=v2, e=e, L=L, Om=Om, push=push, mp=N * N / e, Os=-2 * Om * A["tl"] * (1 - v2),
                ps=g(A["nN"]) - v2 * g(A["nl"]) + 2 * v2 * (1 - v2) * A["tl"] * A["nl"],
                ess=e * (g(A["tN"]) - v2 * g(A["tl"]) + 2 * v2 * (1 - v2) * A["tl"] ** 2),
                OL=N * (1 - v2) ** 1.5 / rho**2, hL=Om * push - 2 * e * A["nl"] * v2 * (1 - v2) / L)


def slope(s):
    D = np.zeros((len(s), len(s)))
    for i in range(1, len(s) - 1):
        D[i, i + 1], D[i, i - 1] = 1 / (s[i + 1] - s[i - 1]), -1 / (s[i + 1] - s[i - 1])
    return D


def slides(k, free=True):
    """the hole's hold along the depth when each circling piece goes to its own new place"""
    o, A, n = orbit(k), k.A, len(k.s)
    K = k.mats(0, loose=True, waist=False)[0].toarray()
    ring = np.where(A["m"] > 1e-4 * A["m"].max())[0]
    H = (o["e"] * o["ps"])[:, None] * np.eye(n) + (o["e"] * o["push"])[:, None] * slope(k.s)
    H, w = H[ring][:, 1:], (k.wt * A["m"] * A["N"] / o["e"] / o["ess"])[ring]
    K = K - (H.T @ (w[:, None] * H) if free else 0)
    x = np.zeros(n - 1)
    x[-1] = 1
    x[:-1] = np.linalg.solve(K[:-1, :-1], -K[:-1, -1])
    return 8 * PI * float(x @ K @ x)


def motion(k, l):
    """sheet, lines and circling pieces moving together, l lobes: the fastest growth"""
    o, A, n, t = orbit(k), k.A, len(k.s), k.wt
    K, M = k.mats(l)
    K, Md, nf = K.toarray(), M.diagonal(), K.shape[0]
    ring = np.where(A["m"][:n - 1] > 1e-4 * A["m"].max())[0]
    r, part = len(ring), []
    for q in range(-l, l + 1):                                       # pieces see the lobes as they run round
        f, h = 4 * PI / (2 * l + 1), 1e-5
        w = f * abs(sph_harm_y(l, q, PI / 2, 0.0)) ** 2
        d = f * abs((sph_harm_y(l, q, PI / 2 + h, 0.0) - sph_harm_y(l, q, PI / 2 - h, 0.0)) / 2 / h) ** 2
        part += [("in", q, math.sqrt(w))] * int(w > 1e-9) + [("out", q, math.sqrt(d))] * int(d > 1e-9)
    size = 2 * nf + sum(4 * r if p[0] == "in" else 2 * r for p in part)
    G, D = np.zeros((size, size), complex), slope(k.s)[ring][:, :n - 1]
    G[:nf, nf:2 * nf], G[nf:2 * nf, :nf] = np.diag(1 / Md), -K
    P, DP = np.zeros((r, nf)), np.zeros((r, nf))
    P[np.arange(r), ring], DP[:, :n - 1] = 1, D
    c = lambda x: x[ring][:, None]
    H, H1 = c(o["e"] * o["push"]) * P, c(o["e"] * o["ps"]) * P + c(o["e"] * o["push"]) * DP
    HL, n0, at, Om = c(o["hL"]) * P, c(t * A["m"] * A["N"] / o["e"]), 2 * nf, o["Om"][ring]
    for kind, q, a in part:
        i = [slice(at + j * r, at + (j + 1) * r) for j in range(4 if kind == "in" else 2)]
        for j in i:
            G[j, j] = np.diag(-1j * q * Om)
        if kind == "in":                                             # out-in shift, its pace, angle, turn
            G[i[0], i[1]], G[i[1], i[0]] = np.diag(o["mp"][ring]), np.diag(-o["ess"][ring])
            G[i[1], i[3]], G[i[2], i[0]] = np.diag(-o["Os"][ring]), np.diag(o["Os"][ring])
            G[i[2], i[3]] = np.diag(o["OL"][ring])
            G[i[1], :nf] -= a * H1
            G[i[2], :nf] += a * HL
            G[i[3], :nf] -= 1j * q * a * H
            G[nf:2 * nf, i[0]] -= a * (n0 * H1).T
            G[nf:2 * nf, i[2]] += 1j * q * a * (n0 * H).T
            G[nf:2 * nf, i[3]] -= a * (n0 * HL).T
        else:                                                        # the orbit's own plane tips
            G[i[0], i[1]], G[i[1], i[0]] = np.diag(Om / o["L"][ring]), np.diag(-Om * o["L"][ring])
            G[i[1], :nf] -= a * H
            G[nf:2 * nf, i[0]] -= a * (n0 * H).T
        at += len(i) * r
    return float(sl.eigvals(G).real.max())


# ------------------------------------------------------------------------------------------- the sheet in time (round)
def follow(a, b, stay, end, n=80, far=None, soft=0.0, m=1.0):
    """an empty still tube, waist a, with a weight m E in its middle for so many clocks; H = sum sqrt(T^2 X'^2 +
    P^2/n^2), T = energy x clocks x length, n = length/clocks, in the flat drawing of the hole's outside"""
    Q, far = b * a * a, far or 14 * a
    top = math.asinh((far / a - 1) ** 0.5 / 0.6)
    u = 0.6 * a**0.5 * np.sinh(np.linspace(0, 1, 40 * n + 1) * top)
    um = (u[1:] + u[:-1]) / 2
    z = np.cumsum(2 * um * math.sqrt(a**4 + Q * Q) / np.sqrt((a + um**2) ** 4 - a**4) * np.diff(u))
    X = np.stack([a + u[::40] ** 2, np.concatenate([[0], z])[::40]])
    P, dt, t = np.zeros_like(X), 0.8 * np.hypot(*np.diff(X)).min(), 0.0

    def mass(t):
        if soft:
            return m * (math.tanh((t - 3 * soft) / soft) - math.tanh((t - 3 * soft - stay) / soft)) / 2
        return m if t < stay else 0.0

    def go(X, P, t):
        R2 = (X * X).sum(0)
        g = mass(t) / (4 * R2)
        N, q, dg = (1 - g) / (1 + g), 1 + g, -2 * g * X / R2
        w2, dN, dq = (q * X[0]) ** 4 + Q * Q, -2 / (1 - g * g) * dg, dg / q
        T2, n2 = w2 * N * N * q * q, (q / N) ** 2
        dT = 4 * (q * X[0]) ** 4 / w2 * (dq + np.stack([1 / X[0], 0 * X[0]])) + 2 * dN + 2 * dq
        D = np.concatenate([[[X[0, 0] - X[0, 1]], [X[1, 1]]], np.diff(X)], 1)
        s2 = (D * D).sum(0)
        L2 = (np.append(s2, s2[-1])[1:] + s2) / 2
        p2 = (P * P).sum(0) / n2
        e = np.sqrt(T2 * L2 + p2)
        k = T2 / e
        km = np.concatenate([[(k[0] + k[1]) / 2], (k[1:] + k[:-1]) / 2])
        F = np.zeros_like(X)
        F[:, :-1] = km[1:] * D[:, 1:] - km[:-1] * D[:, :-1]
        F -= (T2 * L2 * dT / 2 - p2 * (dq - dN)) / e
        V = P / (n2 * e)
        F[:, -1], V[:, -1], F[1, 0], V[1, 0] = 0, 0, 0, 0
        return V, F
    F0, low = go(X, P, 1e9)[1], a
    while t < end:
        k1 = go(X, P, t)
        k2 = go(X + dt / 2 * k1[0], P + dt / 2 * (k1[1] - F0), t + dt / 2)
        k3 = go(X + dt / 2 * k2[0], P + dt / 2 * (k2[1] - F0), t + dt / 2)
        k4 = go(X + dt * k3[0], P + dt * (k3[1] - F0), t + dt)
        X = X + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        P = P + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1] - 6 * F0)
        d = np.concatenate([[[0.0], [1.0]], X[:, 2:] - X[:, :-2], X[:, -1:] - X[:, -2:-1]], 1)
        P, t = P - (P * d).sum(0) / (d * d).sum(0) * d, t + dt        # motion square to the sheet
        low = min(low, X[0, 0])
        if not np.isfinite(X[0, 0]) or X[0, 0] < 0.52 * math.sqrt(mass(t)) or Q / X[0, 0] ** 2 > 2.9:
            return "shuts", t, low / a, X[0, 0] / a
    return "stands", t, low / a, X[0, 0] / a


def let_go(r0, b, ring, end, held=False, n=90, far=30.0, weigh=1.0):
    """tube, kept ring and hole of E at rest; at t = 0 the hole is let go at one stroke (over half a clock); the ring's
    pieces stay fast to their bit of the sheet; weigh = 0: a pull that weighs nothing"""
    Q, so = b * r0 * r0, shape(r0, b * r0 * r0, ring, far)
    s = np.sinh(np.linspace(0, math.asinh(so.t[-1]), n + 1))
    s[-1] = so.t[-1]
    y, th, _ = so.sol(s)
    r, h = np.sqrt(1 + y * y), np.zeros(n + 1)
    R, d = (r + y) / 2, np.diff(s)
    X = np.stack([R * np.sin(th), R * np.cos(th)])
    X[1, 0] = 0
    h[1:] += d / 2
    h[:-1] += d / 2
    mu = load(r * np.sin(th), ring) * (r * np.sin(th)) ** 2 * h * weigh if ring else 0 * s
    P, dt, t = np.zeros_like(X), 0.8 * np.hypot(*np.diff(X)).min(), 0.0

    def go(X, P, m):
        R2 = (X * X).sum(0)
        g = m / (4 * R2)
        N, q, dg = (1 - g) / (1 + g), 1 + g, -2 * g * X / R2
        w2, dN, dq = (q * X[0]) ** 4 + Q * Q, -2 / (1 - g * g) * dg, dg / q
        T, n2 = np.sqrt(w2) * N * q, (q / N) ** 2
        dT = 2 * (q * X[0]) ** 4 / w2 * (dq + np.stack([1 / X[0], 0 * X[0]])) + dN + dq
        D = np.concatenate([[[X[0, 0] - X[0, 1]], [X[1, 1]]], np.diff(X)], 1)
        s2 = (D * D).sum(0)
        L, p2 = np.sqrt((np.append(s2, s2[-1])[1:] + s2) / 2), (P * P).sum(0) / n2
        E0 = T * L + mu * N
        e = np.sqrt(E0**2 + p2)
        k = T * E0 / (L * e)
        km = np.concatenate([[(k[0] + k[1]) / 2], (k[1:] + k[:-1]) / 2])
        F = np.zeros_like(X)
        F[:, :-1] = km[1:] * D[:, 1:] - km[:-1] * D[:, :-1]
        F -= (E0 * (T * L * dT + mu * N * dN) - p2 * (dq - dN)) / e
        V = P / (n2 * e)
        F[:, -1], V[:, -1], F[1, 0], V[1, 0] = 0, 0, 0, 0
        return V, F
    F0, top = go(X, P, 1.0)[1], X[0, 0]
    m = lambda t: 1.0 if held else max(0.0, 1 - 2 * t)
    f = lambda X, P, t: [a - c for a, c in zip(go(X, P, m(t)), (0, F0 * m(t)))]
    while t < end:
        k1 = f(X, P, t)
        k2 = f(X + dt / 2 * k1[0], P + dt / 2 * k1[1], t + dt / 2)
        k3 = f(X + dt / 2 * k2[0], P + dt / 2 * k2[1], t + dt / 2)
        k4 = f(X + dt * k3[0], P + dt * k3[1], t + dt)
        X = X + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        P = P + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        d = np.concatenate([[[0.0], [1.0]], X[:, 2:] - X[:, :-2], X[:, -1:] - X[:, -2:-1]], 1)
        P, t = P - (P * d).sum(0) / (d * d).sum(0) * d, t + dt
        if not np.isfinite(X[0, 0]) or Q / X[0, 0] ** 2 > 2.9:
            return "shuts", t
        if X[0, 0] > 2.5 * top:
            return "opens", t
    return "stands", t


# ------------------------------------------------------------------------------------------------------- the checks
def r1(mut=False):
    """whatever is at rest: the hole's four holds against it add up to nought"""
    rng, worst = np.random.default_rng(1), 0.0
    for _ in range(20):
        P, w, h = rng.normal(size=(30, 4)) * 2 + 3, rng.uniform(0, 1, 30), 1e-3
        U = lambda x: -float((w / ((P - x) ** 2).sum(1) ** (1.0 if not mut else 0.5)).sum()) / 2
        d = np.array([(U(h * e) + U(-h * e) - 2 * U(0 * e)) / h / h for e in np.eye(4)])
        worst = max(worst, abs(d.sum()) / abs(d).sum())
    ring = lambda R, z: (R * R - 3 * z * z) / (R * R + z * z) ** 3   # kept on both planes: along the depth, each weight
    return worst < 1e-4, "sum of the four over their size: %.0e.  A ring that keeps its place holds along the depth " \
        "from 1.73 heights out (%.1e at 1.7, %.1e at 1.8), and then throws off sideways by a third" % (
            worst, ring(1.7, 1.0), ring(1.8, 1.0))


def r2(mut=False):
    """no width and no count of lines holds a hole of E sideways and along the depth at once"""
    rows, bad = [], 0
    for b in (1.0, 1.1, 1.25, 1.35, 1.4):
        t = ""
        for r0 in (1.7, 2.2, 2.6, 4.0, 7.0):
            side = Sheet(r0, b, far=70 * r0, n=300).falls(1) == 0
            deep = Sheet(r0, b, far=60 * r0, n=300).along() > (0 if not mut else -9)
            bad += side and deep
            t += " " + ("s" if side else "-") + ("d" if deep else "-")
        rows.append("b %.2f:%s" % (b, t))
    return bad == 0, "waist 1.7, 2.2, 2.6, 4, 7 c; s held sideways, d along the depth: " + "; ".join(rows)


def r3(mut=False):
    """whatever is held by its own motion: E = F/h^2, so it throws the hole off along the depth"""
    low = lambda h, L: min(((-1 / (r * r + h * h) + L * L / r / r) / 2, r) for r in np.linspace(0.05, 40, 40001))
    out = []
    for h, L in ((1.0, 0.5), (2.0, 0.7), (1.5, 0.85)):
        d = 0.05
        e = [low(h + x, L)[0] for x in (-d, 0, d)]
        r = low(h, L)[1]
        if mut:
            e = [(-1 / (r * r + (h + x) ** 2) + L * L / r / r) / 2 for x in (-d, 0, d)]
        out.append((e[0] + e[2] - 2 * e[1]) / d / d * (r * r + h * h) ** 2)
    ok = all(near(x, -3, 0.03) for x in out)
    lev = []                                                         # a quantum with one turn
    for h in (1.0, 2.0):
        r = (np.arange(1500) + 0.5) * 0.04 * h
        v = 1 / r**2 - 12.0 / (2 * (r * r + h * h)) + 1 / (0.04 * h) ** 2
        lev.append(sl.eigh_tridiagonal(v, -0.5 / (0.04 * h) ** 2 * np.ones(1499), select="i", select_range=(0, 0))[0][0])
    ok = ok and near(lev[0] / lev[1], 4, 1e-6) and lev[0] < 0
    return ok, "for each unit of circling weight, times (distance)^4: %.3f, %.3f, %.3f (law: -3 at any place); a " \
        "quantum with one turn: level at one height over that at two %.4f" % (*out, lev[0] / lev[1])


def r4(mut=False):
    """circling pieces on the bent sheet"""
    out = []
    for r0, b in ((1.6, 1.25), (2.2, 1.1), (2.5, 1.1)):
        k = Sheet(r0, b, far=30 * r0, n=400)
        h, rho = orbit(k)["ess"], k.A["rho"]
        i = np.where((h[1:] > 0) & (h[:-1] <= 0))[0]
        out.append(rho[i[0] + 1] / r0)
    N, rho = k.A["N"], k.A["rho"]
    light = np.gradient(np.log(N / rho), k.s)[5:-5]                   # light circles where this is nought
    hold = []
    for r0, b, A in ((2.6, 1.1, 1.0), (2.6, 1.1, 4.0), (2.2, 1.25, 10.0)):
        k = Sheet(r0, b, ring=(A, 2.4 * r0, 5 * r0), far=200.0, n=160, circ=True)
        hold.append((slides(k, False), slides(k, not mut)))
    k = [Sheet(1.6, 1.25, ring=(A, 3.84, 8.0), far=32.0, n=90, circ=True) for A in (1.0, 10.0)]
    g = [motion(x, 1) for x in k] + [motion(Sheet(2.6, 1.1, ring=(4.0, 6.24, 13.0), far=52.0, n=90, circ=True), 1)]
    ok = all(1.8 < x < 2.4 for x in out) and light.max() < 0 and all(y < 0 for _, y in hold)
    ok = ok and all(0.08 < x < 0.09 for x in g[:2]) and 1e-3 < g[2] < 1e-2
    return ok, "circles are steady from %.1f, %.1f, %.1f waists on (waist 1.6, 2.2, 2.5 c), and light has none off " \
        "the waist.  Hold along the depth, pieces kept, then free: %s s c.  Sideways with 1 and 10 s of them at 1.6 " \
        "c: off in %.0f, %.0f clocks (11 bare); at 2.6 c, where the bare tube is held, they throw it off in %.0f" % (
            *out, "; ".join("%.1f, %.1f" % x for x in hold), 1 / g[0], 1 / g[1], 1 / g[2])


def r5(mut=False):
    """a ring that is fast to the tube's own lines, and otherwise free"""
    out = []
    for r0, b, A in ((1.6, 1.25, 100.0), (2.2, 1.1, 8.0), (2.5, 1.1, 1.5)):
        k = Sheet(r0, b, ring=(A, 1.5 * r0, 4 * r0), far=40 * r0, n=200, tie="lines" if not mut else "kept")
        out.append((k.rate(1, heavy=True), [k.falls(l) for l in range(2, 7)]))
    ok = all(x > 0 and not any(y) for x, y in out)
    return ok, "slides off sideways, e-fold in %s clocks (waist 1.6, 2.2, 2.5 c); no lumps of 2 to 6 lobes" % ", ".join(
        "%.0f" % (1 / x if x else 0) for x, _ in out)


def r6(mut=False):
    """823's ring if something keeps it: its press; and how light it may be"""
    P, W = [], []
    for r0, b, A in R823:
        k = Sheet(r0, b, ring=(A, 1.5 * r0, 4 * r0))
        P.append(k.press() * (1 if not mut else 2))
        W.append(k.weight())
    small = Sheet(2.5, 1.1, ring=(1.2, 3.75, 10.0), far=150.0)
    held = not any(small.falls(l) for l in range(5)) and Sheet(2.5, 1.1, ring=(1.2, 3.75, 10.0), far=300.0).along() > 0
    ok = held and P[0] > 3 and P[1] > 1.9 and 0.9 < P[2] < 1.1 and small.press() < 0.02
    r = 1 / math.sqrt(0.06)                                          # a hole of 0.06 E in a tube one README wide
    lite = Sheet(r, 1.1, ring=(1.1, 1.5 * r, 4 * r), far=60 * r)
    ok = ok and not any(lite.falls(l) for l in range(4))
    ok = ok and Sheet(r, 1.1, ring=(1.1, 1.5 * r, 4 * r), far=200.0).along() > 0
    pulls = Sheet(1.6, 1.25, far=400.0).pull, 4 * PI * 2.56 * math.sqrt(1 + 1.25**2)
    return ok, "press %.1f, %.1f, %.1f s (over one the plane buckles), weight %s E.  At a waist of 2.5 c, planes " \
        "%.1f c apart, %s E holds tube and hole every way, packed to 1.2 s, press %.3f s.  The tube draws its planes " \
        "with %.0f s c^2 round the hole, %.0f if empty.  A hole of 0.06 E: %s E" % (
            *P, ", ".join(two([w / e for e in EA]) for w in W), small.gap, two([small.weight() / e for e in EA], "%.1e"),
            small.press(), *pulls, two([lite.weight() / r**3 / e for e in EA]))


def r7(mut=False):
    """a kept ring on our plane alone"""
    ring = (30.0, 3.0, 8.0) if not mut else None
    k = Both(2.0, 1.25, ring, 80.0)
    falls, deep = k.holds()
    W = 4 * PI * float(np.sum(k.t * k.A["m"]))
    return not any(falls) and deep > 0, "waist 2 c: %s E on ours, none on theirs; the hole then lies %.1f c from our " \
        "plane and %.1f from theirs; ways of falling with 0 to 4 lobes %s, along the depth %+.1f s c" % (
            two([W / e for e in EA]), *k.high, falls, deep)


def r8(mut=False):
    """784's list at the new amounts: 3e-6; 5e-9 E, packed to 1.2 s (lightest, kept), up to 9e-5; 1e-7 E, 150 s"""
    flux = [4 * PI * c * c * 4.26e18 / e / 4.135667696e-15 for c, e in SIZE]     # lines for b = 1 in a waist of c
    tev = 1.602176634e-7
    pole = (51700 * tev, 410 * tev)
    n = [1.1 * 2.5**2 * f for f in flux]
    like = [a * p / e for a, p, e in zip(n, pole, EJ)]
    x = np.linspace(0, 400, 400001)
    core = np.trapezoid(np.sqrt(x**4 + 1) - x * x, x) + 0.5 / 400     # energy of a pole over 4 pi s (its core)^3
    pack = 3 * core * (1 if not mut else 100)
    need = (2348 / EA[0], 2348 / EA[1])
    count = [w * e / p for w, e, p in zip(need, EJ, pole)]
    stream = [10 / t for t in (4e19, 9e20)]
    glow = [7.9e27 * (w / 12) ** 2 for w in need]
    ok = near(flux[0], 1.4e9, 0.02) and near(flux[1], 5.4e7, 0.02) and max(a / b for a, b in zip(like, need)) < 1e-4
    ok = ok and pack < 5 and max(a / b for a, b in zip(stream, need)) < 1e-10
    return ok, "poles for the lightest ring %s, the tube's own lines %s; as many like poles as lines weigh %s E; a " \
        "pole weighs %.1f s over its own core; README on its way (charge) %s E; twelve small holes glow away in %s " \
        "clocks" % (two(count), two(n, "%.1e"), two(like), pack, two(stream, "%.1e"), two(glow))


def r9(mut=False):
    """E in the middle of an empty tube for an instant, and what is left of the tube when it goes"""
    d = [follow(1.0, 1e-9, 0.5, t, n=70, m=1e-4)[3] for t in (3.0, 4.0)]
    g = math.log((d[1] - 1) / (d[0] - 1))
    q, rows = 1.0 if not mut else 0.2, []
    for a in (1.2, 1.5, 1.7):
        lo, hi = 0.5, 8.0
        for _ in range(5):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if follow(a, 1.25, m, m + 5 * a, n=60, m=q)[0] == "stands" else (lo, m)
        rows.append(hi)
    long = [follow(a, 1.25, 40.0, 85.0, n=60, far=22 * a, soft=5.0, m=q) for a in (1.8, 2.1)]
    ok = near(g, 1 / 0.875, 0.03) and near(rows[0], 2.0, 0.15) and near(rows[1], 3.9, 0.15) and near(rows[2], 5.9, 0.15)
    ok = ok and long[0][0] == "shuts" and long[1][0] == "stands" and abs(long[1][3] - 1) < 0.1
    return ok, "bare tube grows by %.2f a clock (record 1.14).  Waist 1.2, 1.5, 1.7 c: the lines snap if E stays " \
        "over %.1f, %.1f, %.1f clocks; if less, the tube swings back.  In slowly, 40 clocks, out slowly: 1.8 c %s, " \
        "2.1 c %s (narrowest %.2f of it, at the end %.2f)" % (g, *rows, long[0][0], long[1][0], *long[1][2:])


def r10(mut=False):
    """E in the middle for the whole write; beside it part by part, and a weight that grows"""
    write = (4e19, 9e20)
    part = [10 / t for t in write]
    wide = [(math.sqrt(p) if not mut else p) * 1.52e9 for p in part]
    k = Sheet(2.6, 1.1, far=300.0)
    off = [math.sqrt(e / -k.along()) for e in EA]
    seed = [t / (2 * 7.9e27) for t in (4e19, 9e20, 2e28, 9e28)]
    bear = [math.sqrt(2 * 4 * PI * 1.6 / e) for e in EA]              # lines and wall push some 4 pi x 1.6 s a^2
    times = [t / o for t, o in zip(write, off)]
    ok = 0.7 < wide[0] < 0.8 and min(times) > 1e12 and near(k.gap, 9.85, 0.01) and seed[2] > 1
    ok = ok and k.falls(1) == 0
    return ok, "whole write: waist 2.6 c, planes %.1f c apart, held sideways with no ring; off along the depth e-fold " \
        "in %s clocks, %s of these in a write.  Part by part %s E at once, a hole of %s least lengths.  Growing: it " \
        "glows faster than it is fed below %.0e; %.0e E as charge, always as light (%.1f; %.1f E).  What lies on the " \
        "waist falls in from %s E on" % (
            k.gap, two(off), two(times), two(part, "%.1e"), two(wide, "%.2f"), *seed, two(bear))


def r11(mut=False):
    """can M's field of 649 rest the two planes at their distance?"""
    best = {}
    for m2 in (-3.0, -2.65, 3.0, 7.0):                                # 6A'^2 = (field's slope)^2/2 + 6 - m2 u/2, in ell
        u = np.linspace(0, 40, 4001)
        still = 6 - m2 * u / 2 * (1 if not mut else -1)               # field at rest in the middle, bend nought there
        best[m2] = float(u[np.argmax(still <= 0)]) if (still <= 0).any() else math.inf
    ok = math.isinf(best[-3.0]) and math.isinf(best[-2.65]) and near(best[7.0], 12 / 7, 0.01)
    D = [9 * c for c, _ in SIZE]
    wave = [math.sqrt(e * d / 8) for (_, e), d in zip(SIZE, D)]
    size = [v * (9 / 4.2) ** (2 / 3) for v in (230.0, 0.121)]
    dark = [0.5 * (e / d) ** 2 / 0.0022 for (_, e), d in zip(SIZE, D)]
    return ok, "mass^2 x ell^2 = -3, -2.65: no value unbends the strip; 3, 7: weight %.1f, %.1f.  769's holder at 9 " \
        "c: wave %s m, value's size %.0f; %.2f TeV; the dark energy's height there %s times ours (at 4.2 c %s)" % (
            best[3.0], best[7.0], two(wave), *size, two(dark), two([x * (9 / 4.2) ** 2 for x in dark]))


def r12(mut=False):
    """one line of the bulk through both planes"""
    rng, ok = np.random.default_rng(4), True
    for _ in range(200):                                              # pressed-off piece: closed, any bumps, one line
        c, z, x = rng.uniform(-0.1, 0.1, 6), np.linspace(-3, 3, 6001), rng.uniform(-0.3, 0.3)
        ang = np.arctan2(z, x)
        f = np.hypot(x, z) - 1 - sum(a * np.cos((j + 1) * ang) for j, a in enumerate(c)) * 0.5
        f = f if not mut else z - c[0]                                # wrong: a lone plane isn't closed
        s = np.sign(f)
        cross = (s[1:] - s[:-1]) / 2                                  # +1 out, -1 in
        ok = ok and cross.sum() == 0 and abs(cross).sum() >= 2
    flux = [4 * PI * c * c * 4.26e18 / e / 4.135667696e-15 for c, e in SIZE]
    poles = [1.25 * 1.2**2 * f for f in flux]
    joule = [p * t * 1.602176634e-7 for p, t in zip(poles, (51700, 410))]
    return ok, "a line goes into the closed piece as often as out: one pole of each sign, sum nought.  For a tube of " \
        "1.2 c: %s of them on each plane, %s J, %s E, to be paid at each plane" % (
            two(poles, "%.1e"), two(joule), two([j / e for j, e in zip(joule, EJ)]))


def over(r0, b, w, ring=None, far=50.0):
    """light's first swing, one lobe: share over at one go, by 676's law"""
    Q, turn = b * r0 * r0, []
    so = shape(r0, Q, ring, far)
    for start in ([1.0, 0.0], [0.0, 1.0]):
        def rhs(s, u):
            y, th, _ = so.sol(s)
            r = math.sqrt(1 + y * y)
            rho, N = r * math.sin(th), y / r
            v = math.sqrt(rho**4 + Q * Q)
            return [u[1] * rho**2 / (N * v), (2 * N / v - w * w * v / (N * rho**2)) * u[0]]
        f, g = solve_ivp(rhs, (0, so.t[-1]), start, rtol=1e-7, atol=1e-9).y[:, -1]
        y, th, _ = so.y[:, -1]
        r = math.sqrt(1 + y * y)
        z, g = w * r * math.sin(th), g * r / y
        j, dj = math.sin(z) / z - math.cos(z), math.cos(z) / z - math.sin(z) / z**2 + math.sin(z)
        n, dn = -math.cos(z) / z - math.sin(z), math.sin(z) / z + math.cos(z) / z**2 - math.cos(z)
        turn.append(math.atan2(j * g - f * w * dj, f * w * dn - n * g))
    return math.sin(turn[0] - turn[1]) ** 2


def r13(mut=False):
    """what ring and width do to light on its way"""
    c = (0.85, 1.03, 1.2)
    old = [over(1.0058, 1.25 if not mut else 0.5, w) for w in c]
    bare = [over(1.6, 1.25, w) for w in c]
    ring = [over(1.6, 1.25, w, (100.0, 2.4, 6.4)) for w in c]
    wide = [over(2.5, 1.1, w, (1.2, 3.75, 10.0)) for w in c]
    ok = near(old[0], 0.75, 0.02) and near(old[1], 0.92, 0.02)
    ok = ok and max(abs(a - b) for a, b in zip(bare, ring)) < 0.02 and min(wide) > 0.99
    p = lambda v: ", ".join("%.0f" % (100 * x) for x in v)
    return ok, "in 100 at one go, colours 0.85, 1.03, 1.2: %s at 1.006 c (record 75, 92, 100); 1.6 c without and with " \
        "823's ring %s and %s; 2.5 c %s" % (p(old), p(bare), p(ring), p(wide))


def r14(mut=False):
    """the whole let go at one stroke (163, 432): what the tube does then"""
    law = [2.6220576 * math.sqrt(x + 1 / x) for x in (1.0, 2.9)]      # gap over root(lines) of a still empty tube
    rows = []
    for r0, b, A in R823:
        ring = (A, 1.5 * r0, 4 * r0)
        k = Sheet(r0, b, ring=ring)
        light = let_go(r0, b, ring, 30.0, mut, weigh=0.0)[1]
        rows.append((k.gap / math.sqrt(k.Q), *let_go(r0, b, ring, 90.0, mut), light))
    bare = [(Sheet(r, 1.1).gap / math.sqrt(1.1 * r * r), let_go(r, 1.1, None, 60.0, mut)[0]) for r in (2.6, 2.0)]
    ok = all(r[1] == "shuts" for r in rows) and all(x < law[0] and w == "opens" for x, w in bare)
    ok = ok and let_go(1.6, 1.25, (100.0, 2.4, 6.4), 20.0, True)[0] == "stands"
    return ok, "gap over root of lines: under %.2f no empty tube stands and it opens, over %.2f its lines snap.  " \
        "823's rings: %s: the tube shuts after %s clocks, %s if what pulls weighs nothing.  With no ring, waist 2.6 " \
        "and 2 c: %.2f, %.2f, and it %s, %s" % (*law, ", ".join("%.2f" % r[0] for r in rows), ", ".join("%.0f" % r[2]
        for r in rows), ", ".join("%.0f" % r[3] for r in rows), bare[0][0], bare[1][0], bare[0][1], bare[1][1])


CHECKS = [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14]


def main():
    arg, bad = sys.argv[1:] or ["--selftest", "--mutants"], 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            ok, txt = c()
            bad += not ok
            print("R%-2d %s %4.1fs %s: %s" % (i, "ok  " if ok else "FAIL", time.time() - t, c.__doc__, txt), flush=True)
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            t = time.time()
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, FloatingPointError):
                caught = True
            bad += not caught
            print("M%-2d %s %4.1fs" % (i, "caught" if caught else "NOT CAUGHT", time.time() - t), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
