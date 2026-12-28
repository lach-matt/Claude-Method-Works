#!/usr/bin/env python3
"""heat_892.py: the laws of heat in the 8D bulk (item 892, heat).  Own code; numpy only.
   python3.11 heat_892.py            prints the numbers of the page
   python3.11 heat_892.py --selftest every check must hold
   python3.11 heat_892.py --mutants  every wrong version must be caught
Pairs are "smallest; largest l".  Units SI unless said.  Omega = 1 + |z|/l + (|w1|+|w2|+|w3|)/a, 1 at our place."""
import math
import sys
import numpy as np

HB, C, G, KB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
EV = 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
TP = LP / C
ELL = (0.667e-9, 10.607e-6)                 # the record's window
N = 2.5e28                                  # the README's bits (record)
S = N * math.log(2)                         # the same in nats
H0 = 2.19e-18                               # today's growth, 1/s (recalled)
OL, OG = 0.69, 5.4e-5                       # dark energy's and light's part of today's weight (recalled)
DN = 0.107                                  # READ limit in the record (853, 884, 890); CHECK-805 has it at 0.17
TSKY = 2.7255
LANES = ((8e9, 1.52e10), (1.9e8, 3.8e8))    # lines through one edge (1 to 1.9e9; 3.8 to 7.6e7) x lanes (8; 5)
MUT = None


def mut(name):
    return MUT == name


def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def zeta(s):
    n = 2000
    return sum(k ** -s for k in range(1, n)) + n ** (1 - s) / (s - 1) + 0.5 * n ** -s


def l5(ell):
    return (LP ** 2 * ell) ** (1 / 3)


def hole(ell, bits=N):
    """the README's round hole in five dimensions: radius, weight, warmth (as energy)"""
    r = (2 * bits * math.log(2) * l5(ell) ** 3 / math.pi ** 2) ** (1 / 3)
    E = 3 * math.pi * C ** 4 * r ** 2 / (8 * G * ell)
    return r, E, HB * C / (2 * math.pi * r)


# ---- law 0 ---------------------------------------------------------------------------------------------------------
def h01():
    """At rest in the bend, heat lies still only if own warmth x 1/Omega is one number: the full 8D books of a gas."""
    D, n = 8, np.array([0, 0, 0, 0, 1.0, .7, .5, .3])            # Omega = 1 + n.y

    def om(x):
        return 1 + n @ x

    eta = np.diag([-1.0] + [1.0] * 7)

    def T_up(x):
        o = om(x)
        warm = o if not mut("h01") else 1 / o
        p = warm ** 8
        u = np.zeros(D); u[0] = o                                 # one at rest: g_tt u u = -1
        return p * (8 * np.outer(u, u) + np.linalg.inv(eta / o ** 2))

    def lng(x):
        return -2 * D * math.log(om(x)) / 2                       # ln sqrt(-g)

    x = np.array([0, .1, .2, .3, .4, .3, .2, .1]); h = 1e-5
    dT = [(T_up(x + h * e) - T_up(x - h * e)) / (2 * h) for e in np.eye(D)]
    dl = [(lng(x + h * e) - lng(x - h * e)) / (2 * h) for e in np.eye(D)]
    g = lambda y: eta / om(y) ** 2
    dg = np.array([(g(x + h * e) - g(x - h * e)) / (2 * h) for e in np.eye(D)])
    gi = np.linalg.inv(g(x)); T = T_up(x)
    Gam = 0.5 * np.einsum('ad,bdc->abc', gi, dg) + 0.5 * np.einsum('ad,cbd->abc', gi, dg.transpose(0, 1, 2)) \
        - 0.5 * np.einsum('ad,dbc->abc', gi, dg)
    div = sum(dT[a][a] + dl[a] * T[a] for a in range(D)) + np.einsum('bac,ac->b', Gam, T)
    return np.abs(div).max() < 1e-4 * np.abs(T).max()


def contact(T_eV, ell, ghat, gstar):
    """part of our heat that goes into the bulk each second and our growth, in eV.  The loss law:
    d(weight)/dt = 315/(512 pi^3) ghat k5^2 T^8 (READ in the record, hep-th/0206146);
    growth from the record's H^2 = ((1+x)^2-1)/l^2."""
    lm = ell / (HB * C / EV)                                      # 1/eV
    mred = math.sqrt(HB * C / (8 * math.pi * G)) * C ** 2 / EV    # eV
    k5 = lm / mred ** 2
    rho = math.pi ** 2 / 30 * gstar * T_eV ** 4
    sig = 6 / (k5 * lm)
    x = rho / sig
    return 315 / (512 * math.pi ** 3) * ghat * k5 * T_eV ** 8 / rho, math.sqrt(x * (2 + x)) / lm


def h02():
    """Our plane and the bulk were never at one warmth: the loss an e-fold of growth stays under some 2 in 100."""
    ok = True
    for ell in ELL:
        top = 0
        for k in range(200):
            T = 10 ** (6 + k * 0.05)                              # 1 MeV to 1e16 eV
            loss, grow = contact(T, ell, 188.7 if not mut("h02") else 188.7e3, 106.75)
            top = max(top, loss / grow)
        ok &= top < 0.05
    return ok


def face(ell, omega):
    """the bulk's own flat face that carries the part omega of today's weight: warmth by our clock, depth in l"""
    x = (omega * (H0 * ell / C) ** 2) ** 0.25                     # r_h / a
    return HB * C / (math.pi * ell * KB) * x, math.log(1 / x), x


def h03():
    """the bulk's face: the record's 9.2e-14; 7.3e-16 K at 0.17 kinds; own warmth of heat there would be the bend's."""
    odr = 0.17 * 7 / 8 * (4 / 11) ** (4 / 3) * OG
    T = [face(e, odr) for e in ELL]
    ok = near(T[0][0], 9.2e-14, .03) and near(T[1][0], 7.3e-16, .03)
    ok &= abs(T[0][1] - 45) < 1.5 and abs(T[1][1] - 40) < 1.5
    for t, e in zip(T, ELL):
        deep = math.exp(t[1]) if not mut("h03") else math.exp(t[1] / 2)
        ok &= near(t[0] * deep, HB * C / (math.pi * e * KB), 1e-9)
    return ok


def h04():
    """still in the depth = cold: one who stands still at any depth speeds up by the bend itself, and that warms nothing;
    T^2 = (speeding up^2 - bend^2 c^4) (hbar/2 pi k c)^2."""
    n = np.array([1.0, .8, .6, .4]); kap = np.linalg.norm(n)
    ok = True
    for y in np.random.default_rng(1).random((20, 4)) * 5:
        om = 1 + n @ y
        h = 1e-6
        slope = np.array([(math.log(om - n @ (h * e)) - math.log(om + n @ (h * e))) / (2 * h) for e in np.eye(4)])
        acc = om * np.linalg.norm(slope)                          # g^ij = Omega^2
        ok &= abs(acc ** 2 - (kap ** 2 if not mut("h04") else 0)) < 1e-6
    return ok


# ---- law 1 ---------------------------------------------------------------------------------------------------------
def kept(D, Om, grad, pts):
    """how many things are kept in g = eta/Omega^2: the conformal moves of flat space with Omega psi = xi.grad Omega"""
    eta = np.diag([-1.0] + [1.0] * (D - 1)); rows = []
    for x in pts:
        o, d = Om(x), grad(x); low = eta @ x; row = []
        for A in range(D):                                        # shifts
            row.append(-d[A])
        for A in range(D):                                        # turns
            for B in range(A + 1, D):
                xi = np.zeros(D); xi[A] = eta[A, A] * x[B]; xi[B] = -eta[B, B] * x[A]
                row.append(-xi @ d)
        row.append(o - x @ d)                                     # stretch
        for A in range(D):                                        # special
            c = np.zeros(D); c[A] = 1.0
            cx = c @ low; xi = 2 * cx * x - c * (x @ low)
            row.append(2 * cx * o - xi @ d)
        rows.append(row)
    sv = np.linalg.svd(np.array(rows), compute_uv=False)
    full = D + D * (D - 1) // 2 + 1 + D
    return full - int((sv > 1e-8 * sv[0]).sum())


def h05():
    """an empty bulk keeps 36 things (10 + 16 + 10); ours keeps ten; a growing sky six, no energy among them"""
    rng = np.random.default_rng(3)
    inv = np.array([0, 0, 0, 0, 1.0, .7, .7, .7])

    def Om(x):
        return 1 + np.abs(x) @ inv

    def gr(x):
        return (np.sign(x) if not mut("h05") else 1) * inv        # wrong: a bulk whose sheets don't bend it back

    def pts(k):
        P = rng.normal(size=(150, 8)); P[:, 4:] = np.abs(P[:, 4:])
        for j in range(k):
            col = [5, 6, 7, 4][j]                                 # three walls, then our plane
            P[:, col] *= rng.choice([-1, 1], 150)
        return P

    want = [36, 28, 21, 15, 10]
    got = [kept(8, Om, gr, pts(k)) for k in range(5)]
    ours = 4 + 6; between = 4 * 4; outside = 4 + 6
    sky = [kept(4, lambda x, q=q: x[0] ** -q, lambda x, q=q: np.array([-q * x[0] ** (-q - 1), 0, 0, 0]),
                np.column_stack([rng.random(60) + .5, rng.normal(size=(60, 3))])) for q in (2, 1, -1)]
    return got == want and (ours, between, outside) == (10, 16, 10) and sky == [6, 6, 10]


def h06():
    """the leak at rest passes nothing: a field held by its slope at our plane (u' = b u) sends no stream through it, and
    what a leak makes (push = - weight) grows with room as pure work: heat = dE + push dV = 0"""
    b = 2.48
    f = lambda z, w: complex(math.cos(w * z) + b / w * math.sin(w * z)) * complex(.3, .8)
    ok = True
    for w in (.5, 1.7, 4.0):
        h = 1e-6
        u, du = f(0, w), (f(h, w) - f(-h, w)) / (2 * h)
        if mut("h06"):
            du = du + 1j * w * u
        ok &= abs((u.conjugate() * du).imag) < 1e-6
    rho = 5.3e-10
    for w, heat in ((-1, 0.0), (1 / 3, 4 / 3)):
        ok &= abs((rho * (1 + w)) / rho - heat) < 1e-12
    return ok


# ---- weight + push = warmth x disorder -----------------------------------------------------------------------------
def gas(d, T, m=0.0, stat=-1):
    """free gas in d directions, one kind, hbar = c = k = 1: weight, push, disorder, each by its own sum"""
    om = 2 * math.pi ** (d / 2) / math.gamma(d / 2) / (2 * math.pi) ** d
    x = np.linspace(1e-6, 60 * T + 5 * m, 400001)
    E = np.sqrt(x * x + m * m)
    f = 1 / (np.exp(np.minimum(E / T, 700)) + stat)
    mm = x ** (d - 1)
    tz = lambda y: float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)
    rho = om * tz(mm * E * f); p = om * tz(mm * x * x / E * f / d)
    ln = lambda y: np.log(np.maximum(y, 1e-300))
    s = -om * tz(mm * (f * ln(f) + stat * (1 - stat * f) * ln(1 - stat * f)))
    return rho, p, s


def h07():
    """weight + push = warmth x disorder, for any gas with no kept count, in any number of directions, any rest mass"""
    ok = True
    for d in (1, 3, 4, 7):
        for m in (0.0, 2.0):
            for st in (-1, 1):
                rho, p, s = gas(d, 1.0, m, st)
                left = rho + p if not mut("h07") else rho - p
                ok &= abs(left / s - 1) < 2e-3
    return ok


def h08():
    """so M's 822 (every speed alike) leaves the whole no heat: a warm gas isn't alike for all who move,
    push = - weight is"""
    v = .6; g = 1 / math.sqrt(1 - v * v); B = np.eye(8); B[0, 0] = B[1, 1] = g; B[0, 1] = B[1, 0] = g * v
    eta = np.diag([-1.0] + [1.0] * 7); u = np.eye(8)[0]
    hot = 8 * np.outer(u, u) + eta; empty = -3.0 * eta
    chg = lambda T: np.abs(B @ T @ B.T - T).max()
    return chg(empty) < 1e-12 and (chg(hot) > 1 if not mut("h08") else chg(hot) < 1e-12)


def h29():
    """what makes light's pace c unlike from depth to depth, at rest: A^4 dc/dn = 8 pi G5 T0 x (all disorder deeper),
    a gas's and a face's alike.  A gas lies on a black face, both at one warmth, pull on each other counted (five
    dimensions, l = 1, k5^2 = 8 pi G5 = K); then empty faces in five and in eight."""
    K, rh = 30.0, 1.0
    r = 1.6; m = rh ** 4; N = math.sqrt(r * r - m / r ** 2)
    T0 = rh / math.pi                                             # one warmth, for face and gas
    A0 = 0.0

    def slope(r, y):
        m, N, D = y
        T = T0 / N; p = 3 * T ** 5; rho = 4 * p; s = 15 * T ** 4  # p = 3 T^5: s = dp/dT
        F = r * r - m / r ** 2
        return np.array([2 * K / 3 * rho * r ** 3, N * r * (K * p + 6 - 3 * F / r ** 2) / (3 * F),
                         r ** 3 * (s if not mut("h29") else rho) / math.sqrt(F)])

    def pull(r, y):
        m, N, _ = y; F = r * r - m / r ** 2
        Np = slope(r, y)[1]
        return r ** 4 * math.sqrt(F) * (Np / r - N / r ** 2)

    y = np.array([m, N, A0]); start = pull(r, y); h = 2e-3
    for _ in range(3000):
        k1 = slope(r, y); k2 = slope(r + h / 2, y + h / 2 * k1)
        k3 = slope(r + h / 2, y + h / 2 * k2); k4 = slope(r + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); r += h
    gain = pull(r, y) - start
    ok = near(gain, K * T0 * y[2], 1e-5) and gain > .05 * start
    for D in (5, 8):                                              # flat black faces: pull = 8 pi G T S at every depth
        n = D - 1
        for q in (1.2, 2.0, 3.0):
            c = lambda q: math.sqrt(1 - q ** -n)
            d = (c(q + 1e-5) - c(q - 1e-5)) / 2e-5
            ok &= near(q ** D * c(q) * d, 8 * math.pi * n / (4 * math.pi) / 4, 1e-5)
    return ok


def h30():
    """a flat sky with heat in it can't stand still: dH/dt = - 4 pi G x warmth x disorder (light: a = t^1/2)"""
    ok = True
    for t in (1.0, 7.0):
        H = 1 / (2 * t); rho = 3 * H * H / (8 * math.pi)          # G = c = 1
        Ts = rho + rho / 3 if not mut("h30") else rho
        ok &= near(-1 / (2 * t * t), -4 * math.pi * Ts, 1e-12)
    return ok


# ---- the glow ------------------------------------------------------------------------------------------------------
def glow(d, T):
    """energy a (d-dimensional) cubic metre, one kind, T in K"""
    return 2 * math.pi ** (d / 2) / math.gamma(d / 2) / (2 * math.pi) ** d * math.gamma(d + 1) * zeta(d + 1) \
        * (KB * T) ** (d + 1) / (HB * C) ** d


def h09():
    """warmth to the power d + 1; pushes 1/d; disorder a unit of energy (d+1)/d: 2, 4/3, 5/4, 8/7;
    in three directions it is the known one"""
    ok = near(2 * glow(3, 1.0), 7.5657e-16, 1e-4)
    for d in (1, 3, 4, 7):
        ok &= near(glow(d, 2.0) / glow(d, 1.0), 2 ** (d + 1 if not mut("h09") else d), 1e-9)
        rho, p, s = gas(d, 1.0)
        ok &= near(p, rho / d, 1e-4) and near(s / rho, (d + 1) / d, 2e-3)
    return ok


def windows(ell):
    """warmth over which one depth, then all eight directions, are felt; the bulk's own top warmth"""
    out = [HB * C / (KB * ell)]
    for m in (1.53, 6.0):
        a = m * l5(ell); l8 = ((2 / 15) * a ** 3 * l5(ell) ** 3) ** (1 / 6)
        out += [HB * C / (KB * a), HB * C / (KB * l8)]
    return out


def h10():
    """the eighth power has no room of its own: where it would start, the bulk is within a factor 5 of its top warmth"""
    w = [windows(e) for e in ELL]
    return all(1 < x[2] / x[1] < 5 and 1 < x[4] / x[3] < (5 if not mut("h10") else 1.5) for x in w)


def h11():
    """a warm bulk seen from our plane goes by the FOURTH power, and at one warmth outweighs our light 3e52; 8e60 times
    (45 pi/8 (l/l_P)^2, exact)"""
    r = []
    for e in ELL:
        u = lambda T: 3 * C ** 2 / (8 * math.pi * G) * (math.pi * KB * T * e / (HB * C)) ** 4 * C ** 2 / e ** 2
        if not near(u(2.0) / u(1.0), 16 if not mut("h11") else 256, 1e-9):
            return False
        r.append(u(1.0) / (2 * glow(3, 1.0)))
    return all(near(x, 45 * math.pi / 8 * (e / LP) ** 2, 1e-6) for x, e in zip(r, ELL))


# ---- Carnot and wiping ---------------------------------------------------------------------------------------------
def h12():
    """an engine between two depths of a bulk at one warmth gives nought; by own warmths it would seem to give much"""
    T0 = 1.0
    ok = True
    for o in (1.41, 10.0):
        own_low, own_up = T0 * o, T0                              # deeper is hotter by its own clock
        Q = 1.0                                                   # heat taken at depth, own measure
        got = Q / o                                               # what it counts for up here
        waste = Q * own_up / own_low                              # what law 2 makes us leave up here
        work = got - waste if not mut("h12") else Q - waste
        ok &= abs(work) < 1e-12
    return ok


def h13():
    """wiping N bits: 7.2e7 J at 300 K; into the README's own hole 2/3 E, for E = 3/2 warmth x disorder there"""
    ok = near(S * KB * 300, 7.2e7, .01)
    for e, E0 in zip(ELL, (1.5e19, 6.1e17)):
        r, E, kT = hole(e)
        ok &= near(E, E0, .03) and near(S * kT / E, 2 / 3 if not mut("h13") else 1 / 2, 1e-9)
    return ok


# ---- holes ---------------------------------------------------------------------------------------------------------
def h14():
    """round holes: E = (D-2)/(D-3) T S and heat room -(D-2) S: 4D 2, -2; 5D 3/2, -3; 8D 6/5, -6.
    The bulk's flat face +3 S"""
    ok = True
    for D in (4, 5, 8):
        A = lambda r: r ** (D - 2) / 4 * 2 * math.pi ** ((D - 1) / 2) / math.gamma((D - 1) / 2)
        M = lambda r: (D - 2) * 2 * math.pi ** ((D - 1) / 2) / math.gamma((D - 1) / 2) * r ** (D - 3) / (16 * math.pi)
        T = lambda r: (D - 3) / (4 * math.pi * r)
        h = 1e-5; r = 1.3
        dM, dA, dT = [(f(r + h) - f(r - h)) / (2 * h) for f in (M, A, T)]
        ok &= near(dM, T(r) * dA, 1e-8)                           # heat = warmth x disorder, step by step
        ok &= near(M(r), (D - 2) / (D - 3) * T(r) * A(r), 1e-9)
        ok &= near(dM / dT, (-(D - 2) if not mut("h14") else (D - 2)) * A(r), 1e-6)
    s = lambda T: T ** 3
    ok &= near((s(1.001) - s(.999)) / .002, 3 * s(1.0), 1e-5)
    return ok


def h15():
    """our strength of gravity = the bulk's count of disorder under one of our areas, added down all 16 rooms:
    2 l a^3/15"""
    n = 400
    x, w = np.polynomial.legendre.leggauss(n)
    t = (x + 1) / 2; s = t / (1 - t); jac = w / 2 / (1 - t) ** 2
    pw = -6 if not mut("h15") else -7
    room = float(np.sum(jac * (1 + s) ** pw * s ** 3 / 6))        # sum of four depths = s has room s^3/3!
    return near(16 * room, 2 / 15, 1e-9)


# ---- the README's books ---------------------------------------------------------------------------------------------
def write():
    """clock = r/c, warmth of the hole 1/(2 pi) in hbar/clock.  Lanes in on one plane, glow out on both, size kept."""
    Th = 1 / (2 * math.pi); Ts = math.sqrt(2) * Th if not mut("h16") else Th
    P = lambda T: math.pi / 12 * T * T; sig = lambda T: math.pi / 6 * T
    t = 1 / sig(Ts)                                               # clocks x lanes / S
    Eh = 1.5 * Th                                                 # E / S
    return t, P(Ts) * t / Eh, 2 * P(Th) * t / Eh, 2 * sig(Th) * t


def h16():
    """the quick write: sqrt72 S/lanes, 0.47 E in and out, 1.41 N bits of glow for N in: law 2 with 0.41 N to spare"""
    t, ein, eout, bits = write()
    return near(t, math.sqrt(72), 1e-9) and near(ein, eout, 1e-9) and near(eout, .4714, 1e-3) \
        and near(bits, math.sqrt(2), 1e-9)


def leaving(x):
    """the README runs out, stream x times as warm as the face at each moment (w: what is left).
    Gives time x lanes/S, bits out"""
    w = (np.arange(200000) + .5) / 200000
    Tw = w ** (-1 / 3) / (2 * math.pi)
    dE = Tw / 200000                                              # energy that must go, for each step of S
    Ts = x * Tw
    return float(np.sum(dE / (math.pi / 12 * Ts ** 2))), float(np.sum(dE * 2 / Ts))


def h17():
    """the leaving: at twice the face's warmth just N bits go out, in 9/2 S/lanes; hotter is quicker but breaks law 2"""
    t, b = leaving(2.0 if not mut("h17") else 1.0)
    t2, b2 = leaving(2.2)
    return near(t, 4.5, 1e-3) and near(b, 1, 1e-9) and t2 < t and b2 < 1


def h18():
    """the hole can't keep one warmth by itself: a push off its size grows 0.47 e-folds in a quick write, no more"""
    t, _, eout, _ = write_plain()
    E, dt = 1.001, 1e-4
    sign = 1 if not mut("h18") else -1
    for _ in range(int(1 / dt)):
        E += sign * eout * (1 - 1 / E) * dt                       # feed kept, glow goes as 1/E
    return near((E - 1) / .001, math.exp(.4714), 2e-3)


def write_plain():
    global MUT
    keep, MUT = MUT, None
    out = write(); MUT = keep
    return out


# ---- below nought --------------------------------------------------------------------------------------------------
def h19():
    """4 E below nought = the disorder of 6 READMEs at the hole's warmth; by the bits' law (READ) it turns the bits'
    pace by 6 N a clock, so N bits bear it 1/6 clock if they only fall, 1/3 clock each way if they rise and fall alike"""
    Th = 1 / (2 * math.pi); E = 1.5 * S * Th
    need = 4 * E / Th / S
    turn = 2 * math.pi * 4 * E / S                                # change of (bits a clock), in N
    # a tent of height N: up at pace a, down at b, a + b = turn
    side = min(max(1 / a, 1 / (turn - a)) for a in np.linspace(.01, turn - .01, 4001))
    return near(need, 6 if not mut("h19") else 4, 1e-9) and near(turn, 6, 1e-9) and near(side, 1 / 3, 1e-3)


def loan(lanes):
    """clocks for which so many lanes can lie 4 E below nought in all: an empty lane shut in a length t has -pi/(24 t)"""
    E = 1.5 * S / (2 * math.pi)
    return lanes * math.pi / 24 / (4 * E)


def h20():
    """the lines there are could owe 4 E for 6e-20 to 1e-19; 1.5 to 3e-21 of a clock (estimate);
    5 lanes a bit would do for one"""
    a = [loan(x) for p in LANES for x in p]
    per_bit = 1 / loan(1) / N
    return a[1] < 2e-19 and a[3] < 4e-21 and near(per_bit, 5.1 if not mut("h20") else 1, .03)


# ---- the whole and its parts ---------------------------------------------------------------------------------------
def nats(psi, keep, n):
    t = np.moveaxis(psi.reshape([2] * n), keep, range(len(keep))).reshape(2 ** len(keep), -1)
    p = np.linalg.svd(t, compute_uv=False) ** 2
    p = p[p > 1e-15]
    return float(-(p * np.log(p)).sum())


def h21():
    """one state: the whole has no disorder at any moment; its parts' disorder adds up to just what they share, and that
    grows from an unshared start.  Either side of any cut has the same."""
    n = 10; rng = np.random.default_rng(7)
    psi = np.zeros(2 ** n, complex); psi[0] = 1
    if mut("h21"):
        psi = rng.normal(size=2 ** n) + 1j * rng.normal(size=2 ** n)   # shared from the start
        psi /= np.linalg.norm(psi)
    tot = []
    for step in range(60):
        i, j = rng.choice(n, 2, replace=False)
        m = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); w, v = np.linalg.eigh(m + m.conj().T)
        U = v @ np.diag(np.exp(-.35j * w)) @ v.conj().T
        t = np.moveaxis(psi.reshape([2] * n), (i, j), (0, 1)).reshape(4, -1)
        psi = np.moveaxis((U @ t).reshape([2] * n), (0, 1), (i, j)).reshape(-1)
        tot.append(sum(nats(psi, [k], n) for k in range(n)))
    cut = abs(nats(psi, [0, 1, 2], n) - nats(psi, list(range(3, n)), n)) < 1e-9
    whole = abs(np.linalg.norm(psi) - 1) < 1e-9 and nats(psi, list(range(n)), n) < 1e-9
    return cut and whole and tot[0] < 1.5 and tot[-1] > .9 * n * math.log(2) - .6 and tot[-1] > 4 * tot[0]


def h22():
    """the whole's arrow: a sum that is its own film back holds, for each way in which the parts' sharing grows,
    one in which it falls just so"""
    rng = np.random.default_rng(5); d = 16
    m = rng.normal(size=(d, d)); H = (m + m.T) / 2                # real: its own film back
    w, v = np.linalg.eigh(H)
    psi0 = np.zeros(d); psi0[0] = 1.0
    ent = lambda t: nats((v * np.exp(-1j * w * t)) @ (v.T @ psi0), [0, 1], 4)
    grow = ent(.3) - ent(0)
    back = ent(-.3) - ent(0)
    fall = ent(0) - ent(-.3)
    return grow > .05 and near(back, grow, 1e-9) and (fall < 0 if not mut("h22") else fall > 0)


# ---- gravity's law from heat's --------------------------------------------------------------------------------------
def h23():
    """heat = warmth x disorder on every ray at a point fixes 35 of gravity's 36 parts in eight directions; what is kept
    fixes the last but for one number, the bulk's constant.  In 4D 9 of 10."""
    rng = np.random.default_rng(2)
    out = []
    for D in (4, 5, 8):
        rows = []
        for _ in range(200):
            k = rng.normal(size=D - 1); k = np.concatenate([[np.linalg.norm(k)], k])
            if mut("h23"):
                k[0] *= 1 + rng.random()                          # not light any more
            rows.append(np.outer(k, k)[np.triu_indices(D)])
        out.append(np.linalg.matrix_rank(np.array(rows), tol=1e-8))
    return out == [9, 14, 35]


def h24():
    """a warm gas's 36 parts are the 36 second slopes of ONE number, Phi, by the warmth's arrow
    (8 numbers)"""
    eta = np.diag([-1.0] + [1.0] * 7); D = 8
    b = np.array([1.3, .2, -.1, .3, .15, .05, -.2, .1])           # arrow: along the flow, as long as 1/warmth
    pw = -(D - 2) / 2 if not mut("h24") else -D / 2
    Phi = lambda y: (-(y @ eta @ y)) ** pw / (D - 2)
    h = 1e-3; I = np.eye(D)
    hess = np.array([[(Phi(b + h * I[i] + h * I[j]) - Phi(b + h * I[i] - h * I[j]) - Phi(b - h * I[i] + h * I[j])
                       + Phi(b - h * I[i] - h * I[j])) / (4 * h * h) for j in range(D)] for i in range(D)])
    q = -(b @ eta @ b); u = eta @ b / math.sqrt(q)
    T = q ** (-D / 2) * (eta + D * np.outer(u, u))                # push = warmth^8
    return np.abs(hess - T).max() < 1e-4 * np.abs(T).max() and abs(np.trace(eta @ T)) < 1e-9


# ---- for the 36 ------------------------------------------------------------------------------------------------------
def sympl(M, J):
    return np.sort(np.abs(np.linalg.eigvals(1j * J @ M).real))[::2]


def h25():
    """four places and four pushes at one warmth: 36 stiffnesses K, 36 spreads V = -2 x slopes of ln Z; V follows from
    K by the pairing J alone; the 36 moves that keep J keep the disorder, a move that only keeps the volume doesn't"""
    rng = np.random.default_rng(11); n = 4
    J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    m = rng.normal(size=(8, 8)); K = m @ m.T / 8 + np.eye(8)
    lnZ = lambda K: -sum(math.log(2 * math.sinh(e / 2)) for e in sympl(K, J))
    A = 1j * J @ K; w, R = np.linalg.eig(A)
    V = (R @ np.diag(1 / np.tanh(w / 2)) @ np.linalg.inv(R) @ (1j * J) / 2).real
    ok = np.abs(V - V.T).max() < 1e-9 and np.linalg.eigvalsh(V).min() > 0
    h = 1e-5
    for i, j in ((0, 0), (0, 5), (2, 3), (6, 7)):
        d = np.zeros((8, 8)); d[i, j] += h / 2; d[j, i] += h / 2
        ok &= abs((lnZ(K + d) - lnZ(K - d)) / (2 * h) + V[i, j] / 2) < 1e-6
    dis = lambda V: sum((x + .5) * math.log(x + .5) - (x - .5) * math.log(x - .5) for x in sympl(V, J))
    q = rng.normal(size=(8, 8)); q = (q + q.T) / 20
    if mut("h25"):
        X = rng.normal(size=(8, 8)) / 60; X -= np.trace(X) / 8 * np.eye(8)
    else:
        X = J @ q
    w, R = np.linalg.eig(X); Sm = (R @ np.diag(np.exp(w)) @ np.linalg.inv(R)).real
    return ok and abs(np.linalg.det(Sm) - 1) < 1e-9 and abs(dis(Sm @ V @ Sm.T) - dis(V)) < 1e-8


def h26():
    """counts: 8 kept amounts: 8 first slopes, 36 second, 120 third; equal corners make 36 of 64; heat's own stream
    28 of 49;
    rubbing 406; a solid's stiffness 21 in three directions, 406 in seven; 666 in eight"""
    sym = lambda n: n * (n + 1) // 2
    return (sym(8), math.comb(10, 3), sym(7), sym(sym(3)), sym(sym(7)), sym(sym(8))) == \
        (36, 120, 28, 21, 406, 666 if not mut("h26") else 36)


# ---- ends -------------------------------------------------------------------------------------------------------------
def h27():
    """the README's energy at n is work, not heat: to dump its N bits at 300 K takes 7.2e7 J, 5e-12; 1e-10 of E"""
    a = [S * KB * 300 / hole(e)[1] for e in ELL]
    return near(a[0], 4.7e-12, .05) and near(a[1], 1.18e-10 if not mut("h27") else 1, .05)


def h28():
    """a sky's top of disorder, by its edge: some 3e122, the same at every depth of one bulk; the coldest an hour can be
    here 2e-30 K, deeper by own clocks 1/a times that"""
    H = H0 * math.sqrt(OL); ok = True
    for a in (1.0, .71, .1):
        Hn, ln = H / a, LP * a if not mut("h28") else LP          # own clock, own Planck length
        ok &= near(math.pi * (C / (Hn * ln)) ** 2, math.pi / (H * TP) ** 2, 1e-9)
    return ok and near(HB * H / (2 * math.pi * KB), 2.2e-30, .03) and 2.5e122 < math.pi / (H * TP) ** 2 < 4e122


CHECKS = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22,
          h23,
          h24, h25, h26, h27, h28, h29, h30]


def numbers():
    pr = lambda name, a, b: print(f"  {name:<78s} {a:.3g}; {b:.3g}")
    print("Pairs: smallest; largest l.")
    q = [hole(e) for e in ELL]
    pr("README's hole: radius, m", q[0][0], q[1][0]); pr("  weight E, J", q[0][1], q[1][1])
    pr("  warmth, K", q[0][2] / KB, q[1][2] / KB)
    odr = DN * 7 / 8 * (4 / 11) ** (4 / 3) * OG
    f = [face(e, odr) for e in ELL]
    pr("bulk's face, most: K by our clock", f[0][0], f[1][0]); pr("  depth, l", f[0][1], f[1][1])
    pr("  own warmth where it stands, K", *[HB * C / (math.pi * e * KB) for e in ELL])
    pr("one warmth with our plane: bulk outweighs our light", *[45 * math.pi / 8 * (e / LP) ** 2 for e in ELL])
    pr("same weight as our light, as a face: K", *[face(e, OG)[0] for e in ELL])
    pr("  so disorder times ours", *[TSKY / face(e, OG)[0] for e in ELL])
    T0 = KB * TSKY / EV
    pr("time for today's light to run into the bulk, s", *[HB / EV / contact(T0, e, 8, 2)[0] for e in ELL])
    part = lambda k, e: (lambda q: q[0] / q[1])(contact(10 ** (6 + k * .05), e, 188.7, 106.75))
    pr("most lost an e-fold of growth, ever", *[max(part(k, e) for k in range(200)) for e in ELL])
    w = [windows(e) for e in ELL]
    pr("fifth power from, K", w[0][0], w[1][0]); pr("eighth from (walls 1.5 l5), K", w[0][1], w[1][1])
    pr("  bulk's top, K", w[0][2], w[1][2])
    pr("eighth from (walls 6 l5), K", w[0][3], w[1][3]); pr("  bulk's top, K", w[0][4], w[1][4])
    for T in (300, TSKY):
        print(f"  wiping N bits at {T} K: {S * KB * T:.3g} J")
    pr("  into the bulk's face, J", *[S * KB * x[0] for x in f])
    pr("  into the README's own hole, J", *[S * x[2] for x in q])
    print("  the scan's one pass, 1.6e15 J, over the price at 310 K: %.3g" % (1.6e15 / (S * KB * 310)))
    print("  quick write: clocks x lanes/S %.4f, E in %.4f, E out %.4f, bits of glow %.4f N" % write())
    print("  leaving at 1, 2, 2.2 times the face's warmth: (clocks x lanes/S, bits out in N)",
          [tuple(round(v, 3) for v in leaving(x)) for x in (1, 2, 2.2)])
    print("  4 E on the lines there are, clocks:", ["%.2g" % loan(x) for p in LANES for x in p],
          " lanes a bit for one clock %.2f" % (1 / loan(1) / N))
    pr("  below nought that N bits bear while they run out (9/2 S/lanes), E", *[4 / 6 / (4.5 * S / p[1]) for p in LANES])
    pr("price of N at 300 K over E", *[S * KB * 300 / x[1] for x in q])
    H = H0 * math.sqrt(OL)
    top = math.pi / (H * TP) ** 2
    print("  sky's top of disorder %.3g nats, %.3g bits; coldest here %.3g K"
          % (top, top / math.log(2), HB * H / (2 * math.pi * KB)))
    print("  engine between our light and the bulk's face wastes", ["%.2g" % (x[0] / TSKY) for x in f])
    print("  one way instead of two, a bit a quantum: %.2f to %.2f N" % (4e27 / N, 6e27 / N))


def main():
    global MUT
    if "--selftest" in sys.argv:
        bad = [c.__name__ for c in CHECKS if not c()]
        print(f"{len(CHECKS) - len(bad)} of {len(CHECKS)} hold", bad or "")
        return 1 if bad else 0
    if "--mutants" in sys.argv:
        missed = []
        for c in CHECKS:
            MUT = c.__name__
            try:
                if c():
                    missed.append(MUT)
            finally:
                MUT = None
        print(f"{len(CHECKS) - len(missed)} of {len(CHECKS)} wrong versions caught", missed or "")
        return 1 if missed else 0
    numbers()
    return 0


if __name__ == "__main__":
    sys.exit(main())
