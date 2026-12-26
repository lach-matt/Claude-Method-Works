#!/usr/bin/env python3
"""edge_745.py: a black hole's edge in five dimensions. Is it the glow? Is it a stream of mass? A second opinion.

COMPUTED here: the 1+1 glow profile (exact), the greybody sums for a scalar in the bulk and for a scalar and light on a
  3-space slice, the hot layer's bits and energy, the runaway mirror and the collapsing shell of light, the stream form
  and the corridor (sympy), the thin shell (two ways), the tide, a wave run against a stream that slows (time stepping).
READ / RECALLED: the 1+1 rule T_uu = -(1/24 pi){p,u}; 4D powers 7.44e-5 and 3.365e-5 /M^2; 3/8; 25/24; exp(-2 pi w/k).
ASSUMED: r_h = c = hbar = 1, G5 = l5^3, r_h = 1.5e9 l5, no spin, no charge, free waves, the hole's pull held fixed.
Run: python3 edge_745.py [--selftest]   numpy and sympy only.
"""
import math
import sys
import time

import numpy as np
import sympy as sp

PI = math.pi
RL = 1.5e9                       # r_h / l5
ZETA3, ZETA4, ZETA5 = 1.2020569031595942, PI**4 / 90, 1.0369277551433699
ZETA = {3: ZETA3, 4: ZETA4, 5: ZETA5}
G5 = RL**-3                      # in units r_h = 1
E = 3 * PI / (8 * G5)            # in hbar c / r_h
N = 2 * PI**2 / (4 * G5)         # nats
T = 1 / (2 * PI)
MUT = {}                         # switched on only by the mutants of --selftest


# ---------------------------------------------------------------- Q1: where the glow is (straight 1+1 sum)
def t_uu(R):
    """outgoing part, state 'formed long ago, empty sky'; f = 1 - 1/R^2, kappa = 1"""
    f, f1, f2 = 1 - R**-2, 2 * R**-3, -6 * R**-4
    kap = MUT.get("kappa", 1.0)
    return (2 * f * f2 - f1**2 + 4 * kap**2) / (192 * PI)


def t_vv(R):
    f, f1, f2 = 1 - R**-2, 2 * R**-3, -6 * R**-4
    return (2 * f * f2 - f1**2) / (192 * PI)


def bisect(fun, a, b):
    fa = fun(a)
    for _ in range(200):
        m = (a + b) / 2
        if (fun(m) > 0) == (fa > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


def r_at_share(s):
    return bisect(lambda R: t_uu(R) * 48 * PI - s, 1 + 1e-9, 1e3)


def faller_density(R, e=1.0):
    """T_ab u^a u^b for one who falls with energy e per unit mass (e = 1: from rest far away)"""
    f = 1 - R**-2
    root = math.sqrt(e * e - f)
    ud, vd = (e + root) / f, 1 / (e + root)
    return t_uu(R) * ud**2 + t_vv(R) * vd**2 + 2 * (f * -6 * R**-4 / (96 * PI)) * ud * vd


# ---------------------------------------------------------------- greybody sums (RK4 in the tortoise coordinate)
def power(kind, dim=5, wmax=None, nw=70, lmax=7, h=0.04, rend=260.0):
    """power of one kind of wave, one polarization. kind: 'bulk' (dim 5), 'scalar' or 'light' on a 3-space slice"""
    m = dim - 3
    temp = m / (4 * PI)
    wmax = wmax or 15 * temp
    w = (np.arange(nw) + 0.5) * wmax / nw
    ls = np.arange(1 if kind == "light" else 0, lmax + 1)
    W, L = np.meshgrid(w, ls)
    n = 3 if kind == "bulk" else 2
    lam = L * (L + n - 1)

    def pot(x):                                   # x = R - 1
        R = 1 + x
        f, f1 = -math.expm1(-m * math.log1p(x)), m * R**(-m - 1)
        if kind == "light":
            return f, f * lam / R**2
        return f, f * (lam / R**2 + n / 2 * f1 / R + n * (n - 2) / 4 * f / R**2)

    y = -14.0 / m                                 # y = ln(R - 1): start hugging the edge
    x = math.exp(y)
    psi, dpsi, rs = np.ones_like(W, complex), -1j * W, 0.0

    def rhs(x, p, d):
        f, V = pot(x)
        return f, d, (V - W**2) * p

    while x < rend:                               # RK4 on (R, psi, psi')
        k1 = rhs(x, psi, dpsi)
        k2 = rhs(x + h / 2 * k1[0], psi + h / 2 * k1[1], dpsi + h / 2 * k1[2])
        k3 = rhs(x + h / 2 * k2[0], psi + h / 2 * k2[1], dpsi + h / 2 * k2[2])
        k4 = rhs(x + h * k3[0], psi + h * k3[1], dpsi + h * k3[2])
        x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        psi = psi + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        dpsi = dpsi + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        rs += h
    # far form: Hankel series in 1/(w R) for V = (nu^2 - 1/4)/R^2
    R = 1 + x
    nu2 = lam + (0.25 if n == 2 else 1.0)
    z = W * R
    ser, dser, term = np.ones_like(z, complex), np.zeros_like(z, complex), np.ones_like(z, complex)
    for k in range(1, 7):
        term = term * (4 * nu2 - (2 * k - 1)**2) / (8 * k) * 1j / z
        ser, dser = ser + term, dser - k * term / R
    inn, dinn = np.conj(ser), -1j * W * np.conj(ser) + np.conj(dser)
    out, dout = ser, 1j * W * ser + dser
    a_in = (psi * dout - dpsi * out) / (inn * dout - dinn * out)
    gam = 1 / np.abs(a_in)**2
    deg = (L + 1)**2 if kind == "bulk" else 2 * L + 1
    integ = deg * W * gam / np.expm1(W / temp) / (2 * PI)
    return integ.sum() * (wmax / nw), w, gam


def gas(d):
    """pressure p0 of one kind in d space dimensions at T = 1: p = p0 T^(d+1); s = (d+1) p0 T^d; u = d p0 T^(d+1)"""
    d = MUT.get("gasdim", d)
    return math.gamma((d + 1) / 2) * ZETA[d + 1] / PI**((d + 1) / 2)


def disc(P, bulk=False):
    """radius of a black ball at heat T with power P per kind (Stefan-Boltzmann, flux through its skin)"""
    if bulk:
        flux = 4 * gas(4) * 2 / (3 * PI) * T**5
        return (P / flux / (2 * PI**2))**(1 / 3)
    return math.sqrt(P / (3 * gas(3) / 4 * T**4) / (4 * PI))


# ---------------------------------------------------------------- Q2: the hot layer
def layer(d, space=4, outer=1.0):
    """nats and far-weighed energy of one kind between proper distance d and outer; R^2 = 1 + rho^2, f = rho^2/R^2"""
    y = np.linspace(math.log(d), math.log(outer), 20001)
    rho = np.exp(y)
    R = np.sqrt(1 + rho**2)
    tl = T * R / rho
    shell = (2 * PI**2 * R**3) if space == 4 else (4 * PI * R**2)
    p0 = gas(space)
    si = (space + 1) * p0 * tl**space * shell * rho
    ei = space * p0 * tl**(space + 1) * (rho / R) * shell * rho
    dy = y[1] - y[0]

    def simp(v):
        return dy / 3 * (v[0] + v[-1] + 4 * v[1:-1:2].sum() + 2 * v[2:-1:2].sum())
    return simp(si), simp(ei)


def layer_lead(space):
    """leading law: nats = c4 (r_h/d)^3 in the bulk, c3 (r_h/d)^2 on the slice, one kind"""
    return 5 * ZETA5 / (32 * PI**4) if space == 4 else 1 / 90


def energy_share(D):
    """far-weighed energy of a layer holding all N, over the hole's energy, D spacetime dimensions"""
    return sp.Rational(D - 1, D) * sp.Rational(D - 3, D - 2)


# ---------------------------------------------------------------- Q3: mirror and collapse
u = sp.symbols("u", real=True)


def mirror_flux(p):
    c = MUT.get("schwarz", sp.Rational(3, 2))
    p1, p2, p3 = p.diff(u), p.diff(u, 2), p.diff(u, 3)
    return sp.simplify(-(p3 / p1 - c * (p2 / p1)**2) / (24 * sp.pi))


def shell_flux(Rs):
    """glow far away while a shell of light falls in, at the ray that left the shell at radius Rs (exact)"""
    x = Rs**-2
    return (3 * x**2 - 2 * x**3) / (48 * PI)


def shell_flux_numeric(Rs, h=0.02):
    """the same from the ray map itself: p = v0 - 2 Rs, u = v0 - 2 r*(Rs), by finite differences"""
    def rs_of_u(uu):
        return bisect(lambda R: -2 * (R + 0.5 * math.log((R - 1) / (R + 1))) - uu, 1 + 1e-14, 60)
    u0 = -2 * (Rs + 0.5 * math.log((Rs - 1) / (Rs + 1)))
    q = [-2 * rs_of_u(u0 + k * h) for k in range(-3, 4)]
    p1 = (q[6] - 9 * q[5] + 45 * q[4] - 45 * q[2] + 9 * q[1] - q[0]) / (60 * h)
    p2 = (2 * q[6] - 27 * q[5] + 270 * q[4] - 490 * q[3] + 270 * q[2] - 27 * q[1] + 2 * q[0]) / (180 * h * h)
    p3 = (-q[6] + 8 * q[5] - 13 * q[4] + 13 * q[2] - 8 * q[1] + q[0]) / (8 * h**3)
    return -(p3 / p1 - 1.5 * (p2 / p1)**2) / (24 * PI)


def beta_ratio(w, eps=0.1, wp=1.0):
    """|beta|^2/|alpha|^2 of the runaway mirror by direct sum over the reflected wave, damped by eps"""
    y = np.linspace(-40, math.log(45 / eps), 400001)
    x = np.exp(y)
    base = np.exp(1j * w * y - eps * x) * x
    a = np.sum(base * np.exp(1j * wp * x))
    b = np.sum(base * np.exp(-1j * wp * x))
    r = abs(a)**2 / abs(b)**2
    r = min(r, 1 / r)
    return r, math.exp(-4 * w * math.atan(wp / eps))


# ---------------------------------------------------------------- Q4: the stream
def stream_checks():
    """sympy: Painleve-Gullstrand form, emptiness, slope; then the corridor's Einstein tensor"""
    t, R, x, a, th, ph = sp.symbols("t R x a theta phi", positive=True)
    v = MUT.get("river", lambda r: 1 / r)(R)
    f = 1 - R**-2
    res = {}
    # dT = dt + v/f dR : -dT^2 + (dR + v dT)^2 must equal -f dt^2 + dR^2/f
    dt, dR = sp.symbols("dt dR")
    dT = dt + v / f * dR
    res["pg"] = sp.simplify(sp.expand(-dT**2 + (dR + v * dT)**2 - (-f * dt**2 + dR**2 / f)))
    # flat slices, momentum of space v: 16 pi G rho = (3/R^3) d(R^2 v^2)/dR
    res["rho"] = sp.simplify(3 / R**3 * sp.diff(R**2 * v**2, R))
    res["slope"] = sp.simplify(sp.diff(v, R).subs(R, 1))

    def einstein(ff, rr, c):
        X = [t, c, th, ph, sp.symbols("chi")]
        g = sp.diag(-ff, 1 / ff, rr**2, rr**2 * sp.sin(th)**2, rr**2 * sp.sin(th)**2 * sp.sin(ph)**2)
        gi = g.inv()
        n = 5
        G = [[[sum(gi[i, s] * (g[s, j].diff(X[k]) + g[s, k].diff(X[j]) - g[j, k].diff(X[s])) for s in range(n)) / 2
               for k in range(n)] for j in range(n)] for i in range(n)]

        def ric(j, k):
            return sp.simplify(sum(G[i][j][k].diff(X[i]) - G[i][j][i].diff(X[k])
                                   + sum(G[i][i][s] * G[s][j][k] - G[i][k][s] * G[s][j][i] for s in range(n))
                                   for i in range(n)))
        r = [ric(i, i) for i in range(n)]
        sc = sp.simplify(sum(gi[i, i] * r[i] for i in range(n)))
        return r, [sp.simplify(gi[i, i] * r[i] - sc / 2) for i in range(n)]
    r, _ = einstein(f, R, R)
    res["ricci"] = [sp.simplify(q) for q in r]
    rr = sp.sqrt(x**2 + a**2)
    ff = 1 - 1 / rr**2
    _, gm = einstein(ff, rr, x)
    res["rho_corr"] = sp.simplify(-gm[0] - 3 * a**2 / rr**6)            # zero if 8 pi G rho = 3 a^2/R^6
    res["nec_corr"] = sp.simplify(-gm[0] + gm[1] + 3 * ff * a**2 / rr**4)  # zero if rho + p_x = -3 f a^2/R^4
    vx = 1 / rr
    xh = sp.sqrt(1 - a**2)
    res["corr_mass"] = sp.limit(rr**2 * (1 - ff * sp.diff(rr, x)**2), x, sp.oo) - (1 + a**2)
    res["corr_slope"] = sp.simplify(sp.diff(vx, x).subs(x, xh) + xh)
    return res


# ---------------------------------------------------------------- Q5: the shell and the tide
def shell(R0, D=5):
    """8 pi G s and 8 pi G p of a still thin shell, flat inside, holding the whole mass (junction conditions)"""
    n = MUT.get("shelln", D - 2)
    m = D - 3
    f = 1 - R0**-m
    q = math.sqrt(f)
    s = n * (1 - q) / R0
    p = m * R0**(-m - 1) / (2 * q) + (n - 1) * (q - 1) / R0
    return s, p


def nearest(D, w=1.0):
    """nearest R0 with p <= w s, found by bisection on the junction conditions"""
    def fun(R):
        s, p = shell(R, D)
        return p - w * s
    return bisect(fun, 1 + 1e-9, 1e3)


def nearest_exact(D, w=1):
    q = sp.Rational(D - 3) / (D - 3 + 2 * (D - 2) * w)
    return 1 / (1 - q**2)                      # R0^(D-3) / r_h^(D-3)


def shell_energy_way(R0):
    """8 pi G p in 5D by the other road: E = m - 2 G m^2/(3 pi R^2), dE = 0 at fixed stuff, dm = -p dA (G = 1)"""
    q = math.sqrt(1 - R0**-2)
    m = 3 * PI * R0**2 * (1 - q) / 4
    return 8 * PI * (4 * m**2 / (3 * PI * R0**3)) / (q * 6 * PI**2 * R0**2)


def shell_growth(w):
    """growth rate^2 of a small push, shell's own time, stuff with p = w s: a(a+2)/R0^2 with a = 3w"""
    return 3 * w * (3 * w + 2) / float(nearest_exact(5, sp.nsimplify(w)))


def shell_growth_numeric(w, h=1e-4):
    """E(R) = m - 2 G m^2/(3 pi R^2) with m ~ R^(-3w): returns (E'/m, -E''/m) at the resting place, by differences"""
    R0 = float(nearest_exact(5, sp.nsimplify(w)))**0.5
    m0 = 3 * PI * R0**2 * (1 - math.sqrt(1 - R0**-2)) / 4

    def en(R):
        m = m0 * (R / R0)**(-3 * w)
        return m - 2 * m**2 / (3 * PI * R**2)
    a, b, c = en(R0 - h), en(R0), en(R0 + h)
    return (c - a) / (2 * h) / m0, -(c - 2 * b + a) / h**2 / m0


# ---------------------------------------------------------------- Q6: a wave against a stream that slows down
def white_face(k0=12.0, kc=0.7, sk=0.16, D=0.5, Lbox=200.0, n=2048, tmax=122.0, dt=0.03):
    """(d_t + d_x U)(d_t + U d_x) phi = -F(-i d_x)^2 phi, U = -v(x), F = k0 tanh(k/k0): short waves are slower.
    v = 1 - D on the left, 1 + D on the right, slope 1 at the face x = 0. A packet goes in from the left."""
    dx = Lbox / n
    x = -140 + dx * np.arange(n)
    v = 1 + D * np.tanh(x / D) - D * (1 + np.tanh((x - 40) / 2.0))
    v = np.where(x > 20, 1 - D * np.tanh((x - 40) / 2.0), v)
    U = -v
    k = 2 * PI * np.fft.fftfreq(n, dx)
    F = np.abs(k) if MUT.get("onecone") else k0 * np.tanh(np.abs(k) / k0)
    cut = np.abs(k) < 0.92 * PI / dx
    F2, ik = F**2 * cut, 1j * k * cut
    Fs = np.maximum(F, 1e-9)
    x0 = -45.0
    a0 = np.where(k > 0, np.exp(-(k - kc)**2 / (4 * sk**2) - 1j * k * (x0 - x[0])), 0)
    phik = a0 / np.sqrt(2 * Fs)
    pik = -1j * Fs * phik
    phi, pi = np.fft.ifft(phik), np.fft.ifft(pik)

    def norms(phi, pi):
        pk, qk = np.fft.fft(phi), np.fft.fft(pi)
        plus = np.abs(np.sqrt(Fs / 2) * pk + 1j * qk / np.sqrt(2 * Fs))**2
        minus = np.abs(np.sqrt(Fs / 2) * pk - 1j * qk / np.sqrt(2 * Fs))**2
        minus[np.abs(k) < 1e-6] = plus[np.abs(k) < 1e-6] = 0
        return plus, minus

    def rhs(phi, pi):
        pk = np.fft.fft(phi)
        return (-U * np.fft.ifft(ik * pk) + pi,
                -np.fft.ifft(ik * np.fft.fft(U * pi)) - np.fft.ifft(F2 * pk))
    p0, m0 = norms(phi, pi)
    for _ in range(int(tmax / dt)):
        a1, b1 = rhs(phi, pi)
        a2, b2 = rhs(phi + dt / 2 * a1, pi + dt / 2 * b1)
        a3, b3 = rhs(phi + dt / 2 * a2, pi + dt / 2 * b2)
        a4, b4 = rhs(phi + dt * a3, pi + dt * b3)
        phi = phi + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        pi = pi + dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    p1, m1 = norms(phi, pi)
    tot = p0.sum()
    out = {"plus": p1.sum() / tot, "minus": m1.sum() / tot, "table": [],
           "beyond": (np.abs(phi)**2)[(x > 3) & (x < 30)].sum() / (np.abs(phi)**2).sum(),
           "back": p1[(k > 0.5 * k0)].sum() / tot}
    # the steady stream keeps w = F(k) - v k; compare quanta per unit w, sent in and sent back, on the slow side
    vs, kk = 1 - D, np.fft.fftshift(k)

    def dens(spec, kw):
        slope = abs(1 / math.cosh(kw / k0)**2 - vs)
        return np.interp(kw, kk, np.fft.fftshift(spec)) / slope
    for w in (0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5):
        k_in = bisect(lambda q: k0 * math.tanh(q / k0) - vs * q - w, 0, 0.8 * k0)
        k_same = bisect(lambda q: k0 * math.tanh(q / k0) - vs * q - w, 0.9 * k0, 5 * k0)
        k_odd = bisect(lambda q: k0 * math.tanh(q / k0) - vs * q + w, 0.9 * k0, 5 * k0)
        sent = dens(p0, k_in)
        out["table"].append((w, dens(p1, k_same) / sent, dens(m1, -k_odd) / sent, 1 / math.expm1(2 * PI * w)))
    return out


# ---------------------------------------------------------------- checks
def close(a, b, tol):
    return abs(float(a) - float(b)) <= tol * max(1e-300, abs(float(b)))


CACHE = {}


def cached(key, fun):
    k = (key, tuple(sorted(MUT)))
    if k not in CACHE:
        CACHE[k] = fun()
    return CACHE[k]


def group_glow():
    yield "far value is pi T^2/12", close(t_uu(1e6), PI * T**2 / 12, 1e-9)
    yield "closed form (1-x)^2(1+2x)", all(close(t_uu(R) * 48 * PI, (1 - R**-2)**2 * (1 + 2 * R**-2), 1e-9)
                                           for R in (1.1, 1.5, 3.0, 9.0))
    yield "half at sqrt 2", close(r_at_share(0.5), math.sqrt(2), 1e-9)
    yield "net flow is the same everywhere", close(t_uu(1.2) - t_vv(1.2), PI * T**2 / 12, 1e-9)
    yield "faller with half the energy meets -4/(48 pi)", close(faller_density(1 + 1e-4, 0.5), -4 / (48 * PI), 1e-2)
    yield "faller meets 23/(192 pi)", close(faller_density(1 + 1e-4), 23 / (192 * PI), 1e-3)


def group_power():
    yield "4D scalar 7.44e-5/M^2", close(cached("s4", lambda: power("scalar", 4))[0] / 4, 7.44e-5, 0.01)
    yield "4D light 3.365e-5/M^2", close(2 * cached("l4", lambda: power("light", 4))[0] / 4, 3.365e-5, 0.01)


def group_layer():
    s, e = layer(1e-3)
    yield "bulk law 5 zeta5/(32 pi^4 d^3)", close(s, layer_lead(4) * 1e9, 1e-4)
    yield "energy is 4/5 T S", close(e, 0.8 * T * s, 1e-9)
    s, e = layer(1e-3, 3)
    yield "slice law 1/(90 d^2)", close(s, 1e6 / 90, 1e-3)
    yield "4D share 3/8", energy_share(4) == sp.Rational(3, 8)
    yield "5D share from the sum", close(0.8 * T * N / E, energy_share(5), 1e-12)


def group_mirror():
    for nm, p in (("still", u), ("steady", u / 3), ("evenly accelerated", -1 / (4 * u))):
        yield nm + " mirror gives nothing", mirror_flux(p) == 0
    yield "runaway mirror gives the hole's flow", mirror_flux(-sp.exp(-u)) == 1 / (48 * sp.pi)
    yield "shell of light: ray map = closed form", all(close(shell_flux_numeric(R), shell_flux(R), 1e-3)
                                                       for R in (1.1, 1.41421356, 2.5))
    r, want = beta_ratio(0.3)
    yield "beta/alpha by direct sum", close(r, want, 1e-3)


def group_stream():
    r = cached("stream", stream_checks)
    yield "stream form equals the still form", r["pg"] == 0
    yield "no mass in the stream", r["rho"] == 0 and all(q == 0 for q in r["ricci"])
    yield "slope at the edge -1", r["slope"] == -1
    yield "corridor: 8 pi G rho = 3a^2/R^6", r["rho_corr"] == 0
    yield "corridor: rho + p_x = -3 f a^2/R^4", r["nec_corr"] == 0
    yield "corridor: the support outside weighs a^2 E", sp.simplify(r["corr_mass"]) == 0
    yield "corridor: slope at the face -sqrt(1-a^2)", r["corr_slope"] == 0


def group_shell():
    yield "4D 25/24", close(nearest(4), 25 / 24, 1e-9) and nearest_exact(4) == sp.Rational(25, 24)
    yield "5D sqrt(16/15)", close(nearest(5)**2, 16 / 15, 1e-9) and nearest_exact(5) == sp.Rational(16, 15)
    for w in (1.0, 1 / 3):
        slope, grow = shell_growth_numeric(w)
        yield f"p = {w:.2f} s: rests, and a push grows", abs(slope) < 1e-6 and close(grow, shell_growth(w), 1e-5)
    yield "pressure by the energy road", all(close(shell(R)[1], shell_energy_way(R), 1e-9) for R in (1.04, 1.5, 4.0))


def group_white():
    r = cached("white", white_face)
    yield "nothing gets past the face", r["beyond"] < 1e-3
    yield "it comes back as short waves", r["back"] > 0.9
    yield "back minus odd-signed = sent", close(r["plus"] - r["minus"], 1, 0.01)
    yield "odd-signed share follows 1/(e^{2 pi w}-1)", all(close(b, c, 0.03) for _, a, b, c in r["table"])


GROUPS = [group_glow, group_power, group_layer, group_mirror, group_stream, group_shell, group_white]
MUTANTS = [("the edge's pull halved in the glow", {"kappa": 0.5}, group_glow),
           ("hot layer counted in three dimensions", {"gasdim": 3}, group_layer),
           ("mirror rule with 1 in place of 3/2", {"schwarz": sp.Integer(1)}, group_mirror),
           ("stream falling as 1/R^2", {"river": lambda r: 1 / r**2}, group_stream),
           ("shell with two angles in place of three", {"shelln": 2}, group_shell),
           ("one light cone in the laboratory stream", {"onecone": True}, group_white)]


def run(group):
    """returns (failed names, crashed)"""
    bad = []
    try:
        for name, ok in group():
            if not ok:
                bad.append(name)
    except Exception as err:                      # a crash is reported, and does not count as a catch
        return bad, repr(err)
    return bad, None


def selftest():
    t0, good = time.time(), True
    for g in GROUPS:
        bad, crash = run(g)
        n = 0 if crash else sum(1 for _ in g())
        good &= not bad and not crash
        print(f"{g.__name__:14s} {n:2d} checks  {'ok' if not bad and not crash else 'FAIL ' + str(bad) + str(crash)}")
    for name, sw, g in MUTANTS:
        MUT.update(sw)
        with np.errstate(all="ignore"):
            bad, crash = run(g)
        MUT.clear()
        caught = bool(bad) and crash is None
        good &= caught
        print(f"mutant: {name:42s} {'caught by: ' + '; '.join(bad) if caught else 'NOT CAUGHT ' + str(crash)}"[:200])
    print(f"{'ALL OK' if good else 'FAILED'} in {time.time() - t0:.1f} s")
    return 0 if good else 1


def report():
    print(f"E = {E:.4e} hbar c/r_h; N = {N:.4e} nats = {N / math.log(2):.4e} bits; T = 1/(2 pi) = {T:.5f}")
    print("\nQ1 where. outgoing (1-x)^2(1+2x)/48pi, ingoing -x^2(3-2x)/48pi, x = 1/R^2, net 1/48pi =", f"{1/48/PI:.6f}")
    for s in (0.01, 0.1, 0.5, 0.9, 0.99):
        R = r_at_share(s)
        print(f"  share {s:4.2f} at R = {R:.5f} r_h, {math.sqrt(R * R - 1):.4f} r_h of ruler from the edge")
    print(f"  steepest growth at R = sqrt(7/5) = {math.sqrt(1.4):.4f}; faller at the edge meets"
          f" {faller_density(1 + 1e-4):.5f} hbar c/r_h^2 (23/192pi = {23 / 192 / PI:.5f})")
    for kind, dim, pol, nm in (("scalar", 5, 1, "scalar on the slice"), ("light", 5, 2, "light on the slice"),
                               ("bulk", 5, 1, "scalar in the bulk")):
        P, w, gam = power(kind, dim)
        b = kind == "bulk"
        print(f"  {nm:20s} power {pol * P:.4e} hbar c^2/r_h^2, {pol * P / E:.3e} E a clock;"
              f" black ball radius {disc(P, b):.3f} r_h (short-wave limit 2)")
        for ww in (0.2, 0.5, 1.0):
            i = int(np.argmin(abs(w - ww)))
            print(f"      w = {w[i]:.3f}: share turned back, lowest three l:", np.round(1 - gam[:3, i], 4))
    print("\nQ2 hot layer")
    c4 = layer_lead(4)
    print(f"  bulk kind: {c4:.4e} (r_h/d)^3 nats = {c4 / (PI**2 / 2):.4e} N at d = l5; slice kind: (r_h/d)^2/90 nats"
          f" = {RL**2 / 90 / N:.3e} N at d = l5")
    for g in (1, 5):
        sh = g * c4 / (PI**2 / 2)
        print(f"  g = {g}: share at d = l5 {sh:.4e}; all of N at d = {sh**(1 / 3):.4f} l5")
    print(f"  g for all N at d = l5: {PI**2 / 2 / c4:.0f}; g4: {90 * N / RL**2:.3e}; g4 = 107 at d ="
          f" {math.sqrt(107 * RL**2 / 90 / N):.3e} l5")
    print("  energy of a full layer over E: bulk", energy_share(5), " slice", sp.Rational(3, 4) / sp.Rational(3, 2),
          " 4D", energy_share(4), f"; at d = l5, g = 5: {0.8 * T * 5 * c4 * RL**3 / E:.3e} E")
    print("\nQ3 mirror")
    for nm, p in (("still", u), ("steady", u / 3), ("evenly accelerated", -1 / (4 * u)), ("runaway", -sp.exp(-u))):
        print(f"  {nm:20s} gives {mirror_flux(p)}")
    for R in (3, 2, math.sqrt(2), 1.1, 1.01):
        print(f"  shell of light at R = {R:.3f}: glow is {48 * PI * shell_flux(R):.4f} of its last value")
    for w in (0.1, 0.3, 1.0):
        print(f"  w = {w}: |beta|^2/|alpha|^2 direct {beta_ratio(w)[0]:.5f}, closed form {beta_ratio(w)[1]:.5f},"
              f" undamped limit {math.exp(-2 * PI * w):.5f}")
    for uu in (1, 5, 10):
        print(f"  {uu:2d} clocks on: light sent in comes back with {math.exp(-2 * uu):.2e} of its flow;"
              " the glow is unchanged")
    x = RL**-2 / 2
    ago = -2 * (1 + x + 0.5 * math.log(x / 2))
    print(f"  the infalling shell is seen within a ruler length l5 of the edge {ago:.1f} clocks after"
          " it was seen at r* = 0")
    print("\nQ4 stream:", {k: str(v) for k, v in stream_checks().items()})
    for a in (0.5, 0.9, 0.99, 1.0):
        q = math.sqrt(1 - a * a)
        print(f"  a = {a}: faces at x = +-{q:.4f}, top speed {1 / a:.4f}, |dv/dx| there {q:.4f},"
              f" heat {q / 2 / PI:.4f}")
    print("\nQ5 shell")
    for w, nm in ((1.0, "p = s"), (1 / 3, "p = s/3 (light)")):
        R0 = nearest(5, w)
        s, p = shell(R0)
        print(f"  {nm:16s} R0 = {R0:.5f} r_h, f = {1 - R0**-2:.4f}, 8 pi G s = {s:.4f}/r_h, 8 pi G p = {p:.4f}/r_h,"
              f" push grows at {math.sqrt(shell_growth(w)):.3f} per r_h/c of its own time")
    for R0 in (1.01, 1.0001):
        s, p = shell(R0)
        print(f"  at R0 = {R0}: p/s = {p / s:.2f}")
    print("  4D:", nearest(4), "; tide at the edge +3 along, -1 on each of three sides (c^2/r_h^2); R_abcd^2 = 72/r_h^4")
    print("\nQ6 white face")
    print(f"  one cone: wave squeezed e-fold a clock; r_h to l5 in {math.log(RL):.1f} clocks; one quantum hbar c/r_h"
          f" reads E in {math.log(E):.1f} clocks")
    print(f"  slower short waves, k0 = 1/l5, w = 1: turned at (3w/2k0)^(2/3) = {(1.5 / RL)**(2 / 3):.2e} r_h"
          f" from the face, after {math.log(math.sqrt((1.5 / RL)**(2 / 3)) * RL):.1f} clocks")
    r = white_face()
    print(f"  run: same-signed back {r['plus']:.4f}, odd-signed back {r['minus']:.4f}, difference"
          f" {r['plus'] - r['minus']:.4f}, past the face {r['beyond']:.1e}")
    for w, a, b, c in r["table"]:
        print(f"    w = {w:.2f} (far wavelength {2 * PI / w:4.1f} r_h): same-signed {a:.4f}, odd-signed {b:.4f}"
              f" (law {c:.4f}), back per one sent {a + b:.3f}")
    for lam in (2 * PI, 10, 20, 36, 100):
        print(f"    law: wavelength {lam:6.2f} r_h: quanta back per quantum sent {1 / math.tanh(2 * PI**2 / lam):.4f}")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    report()
