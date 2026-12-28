#!/usr/bin/env python3
"""check_data_907.py: second reader's own sums on DATA-907.md. Own roads; measured numbers typed in where they were READ.
  python3 check_data_907.py            prints the numbers
  python3 check_data_907.py --selftest checks them (c1 to c14)
  python3 check_data_907.py --mutants  breaks each check once and asks that it fails
  python3 check_data_907.py --words    each old text of the table stands once in its page; lines and lengths
"""
import sys, math, os, re
import numpy as np
from scipy.optimize import minimize
BUG = None
def bug(n): return BUG == n
hb, G, c, u = 1.054571817e-34, 6.67430e-11, 299792458.0, 1.66053907e-27
yr = 3.15576e7; H0 = 68.3e3 / 3.0856775815e22          # 68.3 READ, 2609.40176
near = lambda a, b, e: abs(a - b) <= e * max(abs(b), 1e-300)

# ---- the size's number
def c1():
    """number in pushes from lam in rates by turning the matrix of the kinetic term round (no formula used), n
    = 3 and 7"""
    out = []
    for n in (3, 7):
        for lam in (1.0, 1.0054):
            M = np.eye(n) - lam * np.ones((n, n)); I = np.linalg.inv(M)       # seven even stretches: K.M.K -> P.I.P
            out.append(-I[0, 1] if not bug('c1') else -I[0, 0])
    return out                                                              # 1/2, 0.49867, 1/6, 0.16652

def c2():
    """our three ways and four outside ways, lam = 1. (a) outside rates nought: ours has 1/2. (b) outside
    *pushes* nought:
    ours has 1/6. (c) outside grows at x of our pace: G(sky)/G(lab) = 1/(1 + 4x + 2x^2); which x gives 0.992, and what
    would the Moon see? (d) outside that swings to and fro with no drift: up or down?"""
    M = np.eye(7) - np.ones((7, 7)); a = -np.linalg.inv(M[:3, :3])[0, 1]; b = -np.linalg.inv(M)[0, 1]
    f = lambda x: 6.0 / -(np.array([1.] * 3 + [x] * 4) @ M @ np.array([1.] * 3 + [x] * 4))
    lo, hi = 0.0, 0.01
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > 0.9920 else (lo, m)
    x = lo; gdot = -4 * x * H0 * yr * (1 if not bug('c2') else 1e-3)        # G(lab) ~ 1/size of outside
    moon = (gdot - (-5.0e-15)) / 9.6e-15; puls = (gdot - (-1.1e-13)) / 5.1e-13
    q = np.sin(np.linspace(0, 2 * np.pi, 2001))[:-1] * 0.1                   # outside's own rate, mean nought
    w = 1.0; H = np.sqrt(w + q * q / 8) - q / 2                              # H^2 + H q + q^2/8 = w, solved for H
    return a, b, x, gdot, moon, puls, np.mean(H)**2 / w, max(abs(H * H + H * q + q * q / 8 - w))

def number(lam): return lam / (3 * lam - 1)
def lam_of(g): return (2 / g + 1) / 3
def c3():
    """the hint: 0.9920(25), safer Omega_g = -0.0059(20) (READ): lam, the number, errors off; and what 1.011(18) says"""
    r = []
    for g, s in ((0.9920, 0.0025), (1 / 1.0059, 0.0020), (1.0113, 0.018)):
        v = [number(lam_of(z)) for z in (g, g - s, g + s)]; e = abs(v[2] - v[1]) / 2
        r.append((lam_of(g) - 1, v[0], e, (0.5 - v[0]) / e))
    if bug('c3'): r[0] = (0, 0.5, 0, 0)
    return r

# ---- helium, own road: closed form of the weak rates, own meeting rule for deuterons
def Yhe(xi, tau=878.4, eta=6.10e-10):
    me, Q, B, mN = 0.511, 1.2933, 2.2246, 938.9; Mpl = 1.2209e22; hs = 6.5821e-22
    y, w = np.polynomial.laguerre.laggauss(40)
    def eg(T):
        m = me / T; p = y; e = np.sqrt(p * p + m * m); f = np.exp(y) / (np.exp(e) + 1) * w
        rho = 2 / np.pi**2 * np.sum(p * p * e * f); pr = 2 / (3 * np.pi**2) * np.sum(p**4 / e * f); return rho, pr
    def state(T):
        r, p = eg(T); s = (r + p + 4 * np.pi**2 / 45) * 45 / (2 * np.pi**2); Tn = T * (s / 5.5)**(1 / 3)
        rho = (np.pi**2 / 15 + r) * T**4 + 3 * 7 / 120 * np.pi**2 * Tn**4
        return math.sqrt(8 * np.pi / 3 * rho * xi) / Mpl / hs, s * T**3
    Ts = np.exp(np.linspace(math.log(10), math.log(0.055), 3000)); X = 1 / (1 + math.exp(Q / Ts[0])); h, s = state(Ts[0])
    for T in Ts[1:]:
        h1, s1 = state(T); dt = math.log(s / s1) / 3 / ((h + h1) / 2); h, s = h1, s1
        x = Q / T; k = 255 / tau * (12 + 6 * x + x * x) / x**5; back = k * math.exp(-x)
        k += 1 / tau / (1 + math.exp(-x) * 0)
        tot = k + back; eq = back / tot; X = eq + (X - eq) * math.exp(-tot * dt)
        nb = eta * 0.2436 * T**3 / 7.684e-33                               # per cm^3
        XD = 16.27 * (T / mN)**1.5 * eta * math.exp(B / T) * X * (1 - X)
        T9 = T * 11.6045; sv = 2 * 3.97e8 * T9**(-2 / 3) * math.exp(-4.258 / T9**(1 / 3)) / 6.022e23
        if XD * XD * nb * sv > X * h: return 2 * X, T
def c4():
    Y0, T = Yhe(1.0); k = math.log(Yhe(1.05)[0] / Yhe(1 / 1.05 if not bug('c4') else 1.0)[0]) / math.log(1.05**2)
    return Y0, T, k
def c5():
    """helium to the number: two groups (READ) and both weighed together; error needed to settle 0.8 %"""
    th, sth, k = 0.2467, 0.0002, 0.363; r = []
    A, B = (0.2458, 0.0013), (0.2402, 0.0040); wa, wb = A[1]**-2, B[1]**-2
    J = ((A[0] * wa + B[0] * wb) / (wa + wb), (wa + wb)**-0.5)
    for Y, s in (A, B, J):
        g = (Y / th)**(1 / k); sg = g / k * math.hypot(s / Y, sth / th)
        n0 = number(lam_of(g)); e = abs(number(lam_of(g + sg)) - number(lam_of(g - sg))) / 2; r.append((g, sg, n0, e))
    need = math.sqrt((k * 0.0080 / 3 * th)**2 - (sth if not bug('c5') else 0)**2)
    return r, need, (A[0] - B[0]) / math.hypot(A[1], B[1])

# ---- three detectors, by angles at each site (closed form), no tensors
SITE = {'H': (46.45515, -119.40766, 324.0, 234.0), 'L': (30.56289, -90.77424, 252.28, 162.28), 'V': (43.63141,
    10.50450, 19.43, 289.43)}
def resp(site, ra=197.4504, dec=-23.3815):
    la, lo, a1, a2 = SITE[site]; r = math.radians
    gm = (280.46061837 + 360.98564736629 * (2457982.5 + (12 + 41 / 60 + 4.4 / 3600) / 24 - 2451545.0)) % 360
    ha = r(gm + lo - ra); la, de = r(la), r(dec)
    alt = math.asin(math.sin(la) * math.sin(de) + math.cos(la) * math.cos(de) * math.cos(ha))
    az = math.atan2(-math.cos(de) * math.sin(ha), math.sin(de) * math.cos(la) - math.cos(de) * math.cos(ha) *
        math.sin(la))
    p = az - r(a1); s2 = math.sin(alt)**2                                    # angle from first arm
    b = -0.5 * math.cos(alt)**2 * math.cos(2 * p); fp = 0.5 * (1 + s2) * math.cos(2 * p)
    fx = math.sin(alt) * math.sin(2 * p)
    return abs(b), math.hypot(fp, fx), alt
def c6():
    S = np.array([18.8, 26.4, 2.0]); Z = np.array([107., 218., 58.])         # READ (first reader), 1710.05832
    R = [resp(k) for k in 'HLV']; b = np.array([x[0] for x in R]) * Z; t = np.array([x[1] for x in R]) * Z * 8 / 40
    if bug('c6'): b = t
    out = []
    for cal, hz in ((0.10, 0.20), (0.05, 0.10), (0.20, 0.20)):               # how loudness may be off: three guesses
        e2 = 1 + (cal * S)**2 + np.array([hz * S[0], 0, 0])**2; a = np.sum(b * S / e2) / np.sum(b * b / e2)
        out.append(math.exp(-np.sum((a * b - S)**2 / e2) / 2))
    share = min(S[:2] / t[:2])
    return out, t, share, b[0] / b[1], S[0] / S[1]

# ---- the rival: gravity one sharp or jittering shape
def c7():
    """k = loudness of the jitter over least. Orbit gives k at most, fringes k at least, X-rays k at most. For grains as
    balls or as soft balls, with the nuclei each experiment had. Powers of ten left (+) or shut (-)"""
    R = lambda A: 1.2e-15 * A**(1 / 3); res = []
    for soft in (False, True):
        rho = lambda m, r: m / (4 / 3 * np.pi * r**3) if not soft else m / (8 * np.pi**1.5 * r**3)
        own = 1.2 if not soft else 1 / math.sqrt(np.pi)
        r = (lambda A: R(A)) if not soft else (lambda A: R(A) / math.sqrt(5))     # same width as the ball
        MT = 1.928; Sa = 2 * 2 * (4 * np.pi / 3) * hb * G * rho(197 * u, r(197)) / MT; korb = (1.74e-15)**2 / Sa
        M, t = 172e3 * u, 2 * 0.983 / 160; fade = G / hb * own * (M / (23 * u)) * (23 * u)**2 / r(23); kmin = fade * t
        # X-ray bound is for a soft grain R0 (one print's custom), rate ~ k rho_eff, xenon nuclei
        pk = lambda A: rho(1.0, r(A)) * 8 * np.pi**1.5                          # = 1/R0^3 of the soft ball alike
        kx = 1 / (pk(131) * (4.5e-10 if not bug('c7') else 4.5e-15)**3)
        Ropen = (kmin * r(23) * (1 if not soft else 1) * (4.5e-10)**3 * (1 if soft else 8 * np.pi**1.5 / (4 / 3 *
            np.pi))**-1)**0.25
        res.append((math.log10(korb / kmin), math.log10(kx / kmin), Ropen))
    smooth = math.sqrt((1.74e-15)**2 / (2 * 2 * (4 * np.pi / 3) * hb * G * 19881 / 1.928))
    return res, math.log10(smooth)

# ---- the rival that answers the mean of all arrangements
def c8():
    """1981's test (READ): r = 0.9788 in ten runs. Chance of that if the balance feels the mean only"""
    r, n = 0.9788 if not bug('c8') else 0.2, 8
    x = np.linspace(r, 1, 200001)[:-1]; f = (1 - x * x)**(n / 2 - 1)
    norm = 2 * np.trapezoid((1 - np.linspace(0, 1, 200001)**2)**(n / 2 - 1), np.linspace(0, 1, 200001))
    return np.trapezoid(f, x) / norm

def c9():
    """a wave of gravity's own unrest: strain at 1000 Hz over the wave heard; and the squeezing that LIGO's
    rest allows"""
    wP = math.sqrt(c**5 / (hb * G)); s = math.sqrt(4 / np.pi) * 2 * np.pi * 1000 / wP
    z = math.log(0.16e-21 * wP / (math.sqrt(4 * np.pi) * 2 * np.pi * 200)) if not bug('c9') else 0
    return s, s / 1e-21, z

def c10():
    """our shape by itself: G at the laboratory's distances against G for the sky (l = 10.607 um)"""
    l = 1.0607e-5 if not bug('c10') else 1e-2; lab = 2 * l * l / (3 * 0.05**2); sky = (H0 * l / c)**2
    return lab, sky, 0.05 * math.sqrt(1.5 * 0.0081), 0.0081 / lab                # l that 0.8 % would ask, at 5 cm

def c11():
    """clumps against lensing (READ, 2601.14559): 0.789(12); 0.815 +0.016 -0.021"""
    z = lambda b, sb: (0.835 - b) / math.hypot(0.010, sb); n = (-1 + math.sqrt(1 + 24 * 1.0081)) / 4
    return z(0.789, 0.012), z(0.815, 0.016 if not bug('c11') else 0.001), 1090**(n - 1)

def c12():
    """two of today's heaviest: turn by gravity against 0.1; pace of the first growth from r < 0.035"""
    M, t, d, w = 172e3 * u, 2 * 0.983 / 160, 1e-6, 133e-9
    ph = G * M * M * t / hb * (2 * w * w / (d * (d * d - w * w))) * (1 if not bug('c12') else 1e9)
    return ph, math.log10(0.1 / ph), 86.6e-6 / M, math.pi * 2.435e18 * math.sqrt(2.1e-9 * 0.035 / 2)

# ---- the sky's distances: does the light field of 665 take over the hint? (DESI DR2 table IV; prior READ, 2503.14738
# A1, A2)
BAO = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459), (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
       (0.934, 21.576, 0.152, 17.641, 0.193, -0.416), (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
       (1.484, 30.512, 0.760, 12.817, 0.516, -0.500), (2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
MU = np.array([0.01041, 0.02223, 0.14208])
CI = np.linalg.inv(1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001,
    1488.4]]))
gx, gw = np.polynomial.legendre.leggauss(48); OR = 2.4728e-5 * (1 + 0.22710732 * 3.044); K = 2997.92458
WN = 0.06 / 93.14
def quad(f, a, b): y = 0.5 * (b - a) * gx + 0.5 * (a + b); return 0.5 * (b - a) * np.sum(gw * f(y))
def pace(wb, wm, h, de): return lambda z: np.sqrt((wm + WN) * (1 + z)**3 + OR * (1 + z)**4 + (h * h - wm - WN - OR) *
    de(z)) / K
def theta(wb, wm, H, g):
    x = wm + WN; g1 = 0.0783 * wb**-0.238 / (1 + 39.5 * wb**0.763); g2 = 0.560 / (1 + 21.1 * wb**1.81)
    zs = 1048 * (1 + 0.00124 * wb**-0.738) * (1 + g1 * x**g2)
    f = lambda L: np.exp(L) / np.sqrt(wm * np.exp(3 * L) + OR * np.exp(4 * L)) * K / np.sqrt(3 * (1 + 30330 * wb /
        np.exp(L)))
    rs = quad(f, math.log(1 + zs), math.log(1e5)) + quad(f, math.log(1e5), math.log(1e9))
    D = quad(lambda z: 1 / H(z), 0, 2) + quad(lambda L: np.exp(L) / H(np.exp(L) - 1), math.log(3), math.log(1 + zs))
    return rs / D * g**-0.5
one = lambda z: 1 + 0 * z
CAL = 0.0104110 / theta(0.02237, 0.1430 - WN, pace(0.02237, 0.1430 - WN, 0.6736, one), 1.0)
def chi2(wb, wm, h, de, g=1.0, prior=True):
    H = pace(wb, wm, h, de); rd = 147.05 * (wb / 0.02236)**-0.13 * (wm / 0.1432)**-0.23 * g**-0.5
    DM = lambda z: quad(lambda y: 1 / H(y), 0, z) / rd
    t = ((0.295 * DM(0.295)**2 / H(0.295) / rd)**(1 / 3) - 7.942)**2 / 0.075**2
    for z, m, sm, k, sk, r in BAO:
        a, b = (DM(z) - m) / sm, (1 / H(z) / rd - k) / sk; t += (a * a - 2 * r * a * b + b * b) / (1 - r * r)
    if prior: d = np.array([CAL * theta(wb, wm, H, g), wb, wm]) - MU; t += d @ CI @ d
    return t
def low(f, x, st, n=900):
    s = np.vstack([x] + [np.array(x) + np.eye(len(x))[i] * st[i] for i in range(len(x))])
    for _ in range(2):
        r = minimize(f, x, method='Nelder-Mead', options=dict(initial_simplex=s, xatol=1e-7, fatol=1e-4, maxiter=n))
        x, s = r.x, None
    return r
def field(f, th, A, n=160, L=-4.0):
    """665's angle: height A(1 - cos)/2, in units of today's weight of matter; from standing start to now"""
    h = -L / n; x, y = th * f, 0.0; Ls, rh = [], []
    def go(L, x, y):
        m, r = math.exp(-3 * L), 2.9e-4 * math.exp(-4 * L); v = A * (1 - math.cos(x / f)) / 2
        E = (m + r + v) / (1 - y * y / 6)
        return y, -(3 - 0.5 * (3 * m + 4 * r) / E - 0.5 * y * y) * y - 1.5 * A * math.sin(x / f) / f / E, E, E - m - r
    for i in range(n + 1):
        a = go(L, x, y); Ls.append(L); rh.append(a[3])
        if i == n: break
        b = go(L + h / 2, x + h / 2 * a[0], y + h / 2 * a[1]); d = go(L + h / 2, x + h / 2 * b[0], y + h / 2 * b[1])
        e = go(L + h, x + h * d[0], y + h * d[1])
        x += h / 6 * (a[0] + 2 * b[0] + 2 * d[0] + e[0]); y += h / 6 * (a[1] + 2 * b[1] + 2 * d[1] + e[1]); L += h
    p = y * y * a[2] / 6; v = A * (1 - math.cos(x / f)) / 2
    return (lambda z: np.interp(-np.log1p(z), Ls, rh) / rh[-1]), rh[-1], (p - v) / (p + v), x / f
_L = {}
def base():
    if 'L' not in _L: _L['L'] = low(lambda x: chi2(x[0] / 100, x[1], x[2], one), [2.24, 0.142, 0.68], [0.02, 0.001,
        0.005])
    return _L['L'].fun
def c13():
    """held against print's own fits first; then the light field"""
    L = base(); cpl = lambda a, b: (lambda z: (1 + z)**(3 * (1 + a + b)) * np.exp(-3 * b * z / (1 + z)))
    B = low(lambda x: chi2(0.0223, x[0], x[1], one, prior=False), [0.142, 0.68], [0.005, 0.01])
    W = low(lambda x: chi2(x[0] / 100, x[1], x[2], cpl(x[3], x[4])), [2.24, 0.142, 0.65, -0.6, -1.2], [0.02, 0.001,
        0.01, 0.2, 0.4])
    best = []
    for f, th in ((0.6, 2.4), (0.6, 2.9), (1.0, 1.8), (1.0, 2.4), (1.0, 2.9), (2.0, 1.2), (2.0, 2.4)):
        def F(x):
            de, r, w, t = field(f, th, x[2]); return chi2(x[0] / 100, x[1], math.sqrt((x[1] + WN) * (1 + r) + OR), de)
        q = low(F, [2.24, 0.140, 2.3 / ((1 - math.cos(th)) / 2)], [0.01, 0.001, 0.2], 70)
        w, t = field(f, th, q.x[2])[2:]
        best.append((f, th, q.fun - L - (3 if bug('c13') else 0), w, t))
    return L, B.fun, (B.x[0] + WN) / B.x[1]**2, W.fun - L, W.x[3:], best
def c14():
    """one G for everything, but another one in the young sky (up to the oldest light): which way do the
    distances lean?"""
    f = lambda g: low(lambda x: chi2(x[0] / 100, x[1], x[2], one, g), [2.24, 0.142, 0.68], [0.02, 0.001, 0.005], 400).fun
    gs = np.array([0.996, 1.004, 1.012, 1.020]); v = [f(g) for g in gs]; p = np.polyfit(gs - 1, v, 2)
    g0 = 1 - p[1] / (2 * p[0])
    return (g0 if not bug('c14') else 2 - g0), p[0]**-0.5, np.polyval(p, g0 - 1) - base(), f(0.992) - base()

CHECKS = {
    'c1': lambda r: near(r[0], 0.5, 1e-9) and near(r[1], 0.49867, 2e-5) and near(r[2], 1 / 6, 1e-9) and near(r[3],
        0.16652, 2e-5),
    'c2': lambda r: near(r[0], 0.5, 1e-9) and near(r[1], 1 / 6, 1e-9) and near(r[2], 0.0020, 0.02) and r[4] < -50 and
        abs(r[5]) < 1.2
        and r[6] > 1 and r[7] < 1e-12,
    'c3': lambda r: near(r[0][1], 0.4987, 1e-4) and 3.1 < r[0][3] < 3.4 and 2.8 < r[1][3] < 3.0 and r[2][1] > 0.5,
    'c4': lambda r: 0.22 < r[0] < 0.27 and 0.06 < r[1] < 0.09 and near(r[2], 0.363, 0.12),
    'c5': lambda r: near(r[0][0][2], 0.4983, 2e-4) and near(r[0][0][3], 0.0024, 0.05) and r[0][1][2] < 0.49 and
        near(r[1], 1.3e-4, 0.05),
    'c6': lambda r: all(x < 0.2 for x in r[0]) and min(r[0]) < 0.01 and near(r[1][0], 19.0, 0.02) and near(r[1][1],
        32.7, 0.02) and r[2] > 0.79,
    'c7': lambda r: all(6 < x[0] < 8 and -6 < x[1] < -4 and 3e-14 < x[2] < 8e-14 for x in r[0]) and near(r[1], 4.7,
        0.01),
    'c8': lambda r: r < 2e-6,
    'c9': lambda r: 1e-41 < r[0] < 1e-39 and near(r[2], 41, 0.01),
    'c10': lambda r: r[0] < 1e-7 and r[1] < 1e-60 and r[3] > 1e5,
    'c11': lambda r: 2.8 < r[0] < 3.1 and 1.0 < r[1] < 1.1 and near(r[2], 1.035, 2e-3),
    'c12': lambda r: near(r[0], 2.3e-17, 0.03) and near(r[1], 15.6, 0.01) and near(r[2], 3e17, 0.02) and near(r[3],
        4.6e13, 0.02),
    'c13': lambda r: near(r[2], 0.2975, 0.01) and near(r[3], -8.0, 0.05) and all(b[2] > -0.05 for b in r[5]),
    'c14': lambda r: 1.005 < r[0] < 1.015 and r[2] < -3 and r[3] > 5}
def passes(n): return bool(CHECKS[n](globals()[n]()))
def words():
    "in the record the changes are worked in: each old wording is gone from its page, or stands once"
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); bad = 0
    flat = lambda s: re.sub(r'\s+', ' ', re.sub(r'\n(> )?', ' ', s))
    page = open(os.path.join(root, 'CHECK-DATA-907.md'), encoding='utf8').read()
    for line in page.split('\n'):
        m = re.match(r'\| \*\*In `([^`]+)`:\*\*', line)
        if not m: continue
        t = flat(open(os.path.join(root, m[1]), encoding='utf8').read()); prs = re.findall(r'«(.*?)» → «(.*?)»', line)
        bad += sum(t.count(flat(o.replace('¦', '|'))) > 1 or o == n for o, n in prs); print(m[1], len(prs), 'changes')
    print('wrong:', bad); return bad == 0


if __name__ == '__main__':
    if len(sys.argv) == 1:
        for n in CHECKS: print(n, globals()[n]())
    elif sys.argv[1] == '--selftest':
        b = [n for n in CHECKS if not passes(n)]; print(len(CHECKS) - len(b), 'of', len(CHECKS), 'pass', b)
        sys.exit(bool(b))
    elif sys.argv[1] == '--mutants':
        miss = []
        for n in CHECKS:
            BUG = n
            if passes(n): miss.append(n)
        BUG = None; print(len(CHECKS) - len(miss), 'of', len(CHECKS), 'broken copies caught', miss); sys.exit(bool(miss))
    elif sys.argv[1] == '--words': sys.exit(not words())
