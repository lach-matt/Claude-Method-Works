#!/usr/bin/env python3
"""data_907.py: own sums for DATA-907.md. Numbers that were measured are typed in with their source (READ there).
  python3 data_907.py            prints the numbers
  python3 data_907.py --selftest checks them (d1 to d17)
  python3 data_907.py --mutants  breaks each check once and asks that it fails
"""
import sys, math
import numpy as np

BUG = None
def bug(n): return BUG == n
hbar, G, c, Msun = 1.054571817e-34, 6.67430e-11, 299792458.0, 1.98841e30
Mpc, u, lP = 3.0856775815e22, 1.66053907e-27, math.sqrt(1.054571817e-34 * 6.67430e-11 / 299792458.0**3)
GeV = 1.602176634e-10

# ---------- 1. the size's own number
def size_number(lam, n):
    """in rates K: K_ij K^ij - lam K^2; in pushes: P_ij P^ij - l P^2. Einstein: lam = 1, l = 1/(n - 1)"""
    return lam / (n * lam - 1)

def d1():
    """the number in pushes that belongs to lam in rates, tried on random rates in 3 and 7 directions"""
    rng = np.random.default_rng(1); worst = 0
    for n in (3, 7):
        for lam in (1.0, 1.0054, 0.9, 1.2):
            K = rng.normal(size=(n, n)); K = K + K.T; t = np.trace(K)
            P = K - lam * t * np.eye(n); p = np.trace(P)
            l = size_number(lam, n if not bug('d1') else n + 1)
            worst = max(worst, abs((np.sum(K * K) - lam * t * t) - (np.sum(P * P) - l * p * p)))
    return worst, size_number(1, 3), size_number(1, 7)

def d2():
    """outside directions at rest: seven directions with lam give our three with the SAME lam; so 1/2 off by x is
    1/6 off by x/9"""
    rng = np.random.default_rng(2); lam = 1.0054
    k = rng.normal(size=(3, 3)); k = k + k.T; K = np.zeros((7, 7)); K[:3, :3] = k
    if bug('d2'): K[3, 3] = 0.3
    gap = abs((np.sum(K * K) - lam * np.trace(K)**2) - (np.sum(k * k) - lam * np.trace(k)**2))
    e = 1e-6; s3 = (size_number(1 + e, 3) - size_number(1 - e, 3)) / (2 * e)
    s7 = (size_number(1 + e, 7) - size_number(1 - e, 7)) / (2 * e)
    return gap, s3, s7, s3 / s7

def d3():
    """a growing sky, K_ij = H g_ij: its energy tie has (3 lam - 1)/2 of Einstein's, so G(sky)/G(lab) = 2/(3 lam - 1).
    Where the size rests (trace nought) lam drops out: waves, weights at rest"""
    lam = 1.03; H = 0.7; K = H * np.eye(3)
    f = lambda L, M: np.sum(M * M) - L * np.trace(M)**2
    ratio = f(lam, K) / f(1.0, K)
    W = np.diag([1.0, -1.0, 0.0]) + (0.1 * np.eye(3) if bug('d3') else 0)
    return ratio, (3 * lam - 1) / 2, f(lam, W) - f(1.0, W)

def lam_from_G(g): return (2 / g + 1) / 3

# ---------- 2. helium: how the young sky's pace fixes G(sky)
def bbn(xi, xdcrit=None, tau=878.4, eta=6.1e-10):
    """own small sum: neutrons and protons by the plain weak rates, then free decay until deuterons hold; Yp = 2 Xn"""
    me = 0.51099895; q = 1.29333 / me
    xg, wg = np.polynomial.legendre.leggauss(60)
    def integ(f, a, b): x = 0.5 * (b - a) * xg + 0.5 * (a + b); return 0.5 * (b - a) * np.sum(wg * f(x))
    p = lambda x: np.sqrt(np.maximum(x * x - 1, 0))
    fd = lambda y: 1 / (np.exp(np.minimum(y, 600)) + 1)
    lam0 = integ(lambda x: x * p(x) * (q - x)**2, 1, q)
    def rates(z, zn):
        top = q + 60 / z
        a = integ(lambda x: x * p(x) * (x - q)**2 * fd((x - q) * zn) * fd(-x * z), q, top)
        b = integ(lambda x: x * p(x) * (x + q)**2 * fd(x * z) * fd(-(x + q) * zn), 1, 1 + 60 / z)
        d = integ(lambda x: x * p(x) * (q - x)**2 * fd(-x * z) * fd(-(q - x) * zn), 1, q)
        a2 = integ(lambda x: x * p(x) * (x - q)**2 * fd(x * z) * fd(-(x - q) * zn), q, top)
        b2 = integ(lambda x: x * p(x) * (x + q)**2 * fd((x + q) * zn) * fd(-x * z), 1, 1 + 60 / z)
        d2 = integ(lambda x: x * p(x) * (q - x)**2 * fd(x * z) * fd((q - x) * zn), 1, q)
        k = 1 / (tau * lam0); return k * (a + b + d), k * (a2 + b2 + d2)
    def gee(T):          # e+ e-: energy and entropy weights, in units of a photon-like degree of freedom
        m = me / T; e = lambda y: np.sqrt(y * y + m * m)
        I = integ(lambda y: y * y * e(y) * fd(e(y)), 0, 40); J = integ(lambda y: y**4 / e(y) * fd(e(y)), 0, 40)
        r = 4 / (2 * np.pi**2) * I; pr = 4 / (6 * np.pi**2) * J
        return r / (np.pi**2 / 30), (r + pr) / (2 * np.pi**2 / 45)
    Mpl = 1.220890e22     # MeV
    hb = 6.582119569e-22  # MeV s
    def H(T, Tn, ge):
        rho = np.pi**2 / 30 * ((2 + ge) * T**4 + 3 * 7 / 4 * Tn**4)
        return math.sqrt(8 * math.pi / 3 * rho * xi) / Mpl / hb
    lnT = np.linspace(math.log(8.0), math.log(0.05), 1500); X = None; out = []
    prev = None
    for y in lnT:
        T = math.exp(y); ge, gs = gee(T); Tn = T * ((2 + gs) / 5.5)**(1 / 3)
        h = H(T, Tn, ge); gn, gp = rates(me / T, me / Tn); s = (2 + gs) * T**3
        if X is None: X = gp / (gn + gp)
        else:
            dt = (math.log(prev[1]) - math.log(s)) / 3 / (0.5 * (h + prev[0]))   # entropy s a^3 is kept
            gnm, gpm = 0.5 * (gn + prev[2]), 0.5 * (gp + prev[3]); tot = gnm + gpm; eq = gpm / tot
            X = eq + (X - eq) * math.exp(-tot * dt)
        prev = (h, s, gn, gp)
        XD = 5.67e-14 * (eta * 1e10) * T**1.5 * math.exp(2.2246 / T) * X * (1 - X)
        out.append((T, X, XD / h**0.5))    # two deuterons must meet within the pace: a weak power, taken as 1/2
    out = np.array(out)
    if xdcrit is None: return out
    i = np.argmax(out[:, 2] > xdcrit); return 2 * out[i, 1], out[i, 0]

_c = {}
def bbn_cal():
    if 'x' not in _c:
        o = bbn(1.0); i = np.argmax(2 * o[:, 1] < 0.2467); _c['x'] = o[i, 2]; _c['T'] = o[i, 0]
    return _c['x'], _c['T']

def d4():
    """own exponent of helium in G; print (2601.22239) has 0.363"""
    x, T = bbn_cal()
    a, b = bbn(1.1 if not bug('d4') else 1.3, x)[0], bbn(1 / 1.1, x)[0]
    return math.log(a / b) / math.log(1.1**2), T

YP, SYP, YTH, STH = 0.2458, 0.0013, 0.2467, 0.0002       # READ, 2601.22239 (January 2026)
def d5():
    """helium measured against helium reckoned -> G(sky)/G(lab), lam, the size's number"""
    k = 0.363; g = (YP / YTH)**(1 / k); sg = g / k * math.hypot(SYP / YP, STH / YTH)
    if bug('d5'): g = (YP / YTH)**k
    lam = lam_from_G(g); sl = 2 / (3 * g * g) * sg
    need = math.sqrt((k * 0.008 * YTH / 3)**2 - STH**2)          # error of Yp that would settle 0.8 % at three errors
    return g, sg, lam, sl, size_number(lam, 3), sl / 4 * (2 / (3 * lam - 1))**2, need

def d6():
    """the hint of September 2026 (READ, 2609.40176): 0.9920(25), and its safer form Omega_g = -0.0059(20)"""
    r = []
    for g, s in ((0.9920, 0.0025), (1 / 1.0059, 0.0020)):
        lam = lam_from_G(g if not bug('d6') else 1 / g); sl = 2 / (3 * g * g) * s; dl = sl / (3 * lam - 1)**2
        r.append((lam, sl, size_number(lam, 3), dl, (0.5 - size_number(lam, 3)) / dl, size_number(lam, 7)))
    return r

def d7():
    """distances alone can't see it (exact): all of the sky's weight times g, shapes D/r_s stay as they are"""
    def ratios(g):
        om, orad, ol = 0.143 * g, 4.17e-5 * g, 0.31 * g
        if bug('d7'): ol = 0.31
        E = lambda z: np.sqrt(om * (1 + z)**3 + orad * (1 + z)**4 + ol)
        x, w = np.polynomial.legendre.leggauss(400)
        def I(f, a, b): y = 0.5 * (b - a) * x + 0.5 * (a + b); return 0.5 * (b - a) * np.sum(w * f(y))
        rs = I(lambda L: np.exp(L) / E(np.exp(L) - 1) / np.sqrt(3 * (1 + 0.6 * 1090 / np.exp(L))),
               math.log(1061), math.log(1e8))
        return np.array([I(lambda z: 1 / E(z), 0, zz) / rs for zz in (0.3, 0.7, 1.3, 2.33, 1090)])
    return float(np.max(np.abs(ratios(0.992) / ratios(1.0) - 1)))

def d8():
    """what the hint says of clumping, against lensing. Growth: n^2 + n/2 = (3/2) G(lab)/G(sky)"""
    Og = -0.0081; n = (-0.5 + math.sqrt(0.25 + 6 * (1 - Og))) / 2; n2 = 1 - 3 * Og / 5
    s = 0.835 if not bug('d8') else 0.80
    z = lambda a, sa, b, sb: (a - b) / math.hypot(sa, sb)
    return n, n2, 1090**(n - 1), z(s, 0.010, 0.789, 0.012), z(s, 0.010, 0.815, 0.016), z(0.836, 0.0125, 0.789, 0.012)

# ---------- 3. waves
def d9():
    """1.74 s in 26 Mpc or more; the other way a head start of 10 s"""
    D = 26 * Mpc / c
    return 1.74 / D, -(10 - 1.74) / D if not bug('d9') else -(10 + 1.74) / D

DET = {  # latitude, longitude, bearings of the two arms from north, clockwise (rad); recalled, checked in d10
    'H': (0.81079526383, -2.08405676917, 5.65487724844, 4.08408092164),
    'L': (0.53342313506, -1.58430937078, 4.40317772346, 2.83238139666),
    'V': (0.76151183984, 0.18333805213, 0.33916285222, 5.05155183261)}
def dets():
    out = {}
    for k, (la, lo, a, b) in DET.items():
        n = np.array([-math.sin(la) * math.cos(lo), -math.sin(la) * math.sin(lo), math.cos(la)])
        e = np.array([-math.sin(lo), math.cos(lo), 0])
        up = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
        x, y = [math.cos(t) * n + math.sin(t) * e for t in (a, b)]
        Re, f = 6378137.0, 1 / 298.257223563; N = Re / math.sqrt(1 - (2 * f - f * f) * math.sin(la)**2)
        r = np.array([N * up[0], N * up[1], N * (1 - f)**2 * math.sin(la)])
        out[k] = (0.5 * (np.outer(x, x) - np.outer(y, y)), r)
    return out

def pol():
    """answers of the three detectors to each kind of wave from NGC 4993 at 12:41:04.4 UT, 17 August 2017"""
    ra, de = math.radians(197.4504), math.radians(-23.3815)
    d = 2457983.0 + (0.4 + 4 + 41 * 60) / 86400 + 0.0 - 2451545.0       # 12h UT is the start of that Julian day
    gm = math.radians((280.46061837 + 360.98564736629 * d) % 360)
    ph = ra - gm; s = np.array([math.cos(de) * math.cos(ph), math.cos(de) * math.sin(ph), math.sin(de)])
    ea = np.array([-math.sin(ph), math.cos(ph), 0]); no = np.cross(s, ea); k = -s
    T = {'+': np.outer(ea, ea) - np.outer(no, no), 'x': np.outer(ea, no) + np.outer(no, ea),
         'b': np.outer(ea, ea) + np.outer(no, no), 'vx': np.outer(ea, k) + np.outer(k, ea),
         'vy': np.outer(no, k) + np.outer(k, no)}
    D = dets(); F = {m: np.array([np.sum(D[i][0] * T[m]) for i in 'HLV']) for m in T}
    t = np.array([-D[i][1] @ s / c for i in 'HLV'])
    return F, t, D

SNR = np.array([18.8, 26.4, 2.0]); HOR = np.array([107., 218., 58.])      # READ, 1710.05832
def d10():
    """one kind of wave alone: do the three loudnesses fit? tensor: free tilt, turn, distance; scalar: one strength"""
    F, t, D = pol()
    if bug('d10'): F = dict(F, b=np.abs(F['+']) * 0 + SNR / HOR)
    sig = np.sqrt(1 + (0.10 * SNR)**2 + np.array([0.2 * SNR[0], 0, 0])**2)  # noise, 10 % scale, H's horizon 20 %
    sc = lambda y: (lambda a: float(np.sum(((a * y - SNR) / sig)**2)))(np.sum(y * SNR / sig**2) / np.sum((y / sig)**2))
    chi_b = sc(np.abs(F['b']) * HOR)
    best, bv = 1e9, 1e9
    for ci in np.linspace(0, 1, 41):
        for ps in np.linspace(0, math.pi, 91):
            C, S = math.cos(2 * ps), math.sin(2 * ps); fp = C * F['+'] + S * F['x']; fx = C * F['x'] - S * F['+']
            y = np.hypot(fp * (1 + ci * ci) / 2, fx * ci) * HOR; a = np.sum(y * SNR / sig**2) / np.sum((y / sig)**2)
            ch = float(np.sum(((a * y - SNR) / sig)**2))
            if ch < best: best, dist, ci0 = ch, 8 / a, ci
    y = np.hypot(F['+'], F['x']) * HOR * 8 / 40.      # seen end on, 40 Mpc (READ), no free number
    base = [np.linalg.norm(D[a][1] - D[b][1]) / c * 1e3 for a, b in ('HL', 'HV', 'LV')]
    return chi_b, best, y, math.exp(-chi_b / 2), base, (t - t[2]) * 1e3, F

def d11():
    """an open flat fifth direction for the waves: strength as d^(-3/2) beyond 1 Mpc; the event would look at 40^1.5"""
    return 40.**((5 - 2) / 2) if not bug('d11') else 40.

# ---------- 4. near, and far off
from math import pi
def extra(x):
    """the bulk's extra pull in potential at distance x (in l): (8/3 pi^2) int dm/m e^(-m x)/(J1^2 + Y1^2)"""
    from mpmath import mp, quad, besselj, bessely, exp, inf, mpf
    mp.dps = 15
    f = lambda m: exp(-m * x) / m / (besselj(1, m)**2 + bessely(1, m)**2)
    pts = [0, 0.05 / x, 0.5 / x, 1 / x, 3 / x, 10 / x, 45 / x]
    return float(8 / (3 * mp.pi**2) * quad(f, pts))
def d12():
    """our depth's extra pull: laws far and near, and its size at the smallest gap measured (52 um), l = 10.607 um"""
    far = extra(60.) * 1.5 * 60**2; near = extra(0.002) * 3 * pi * 0.002 / 4
    if bug('d12'): far *= 1.2
    l = 10.607; a = extra(52 / l); e = 1e-3
    force = a + extra(52 / l) - (extra(52 / l * (1 + e)) - extra(52 / l * (1 - e))) / (2 * e) - a
    sun = 2 / 3 * (l * 1e-6 / 8.8e8)**2
    return far, near, a, force, sun

# ---------- 5. holes
def area(m, chi): return 8 * pi * (G * m * Msun / c**2)**2 * (1 + math.sqrt(1 - chi * chi)) / 1e6
def d13():
    """GW250114: areas in km^2 from the masses and turns that were read; bits = area/(4 lP^2 ln 2)"""
    A0 = area(33.6, 0) + area(32.2, 0); A0s = area(33.6, 0.26) + area(32.2, 0.26); A1 = area(62.7, 0.68)
    if bug('d13'): A1 = area(33.6 + 32.2, 0.68) / 2
    return A0, A0s, A1, A1 / A0 - 1, A1 * 1e6 / (4 * lP**2 * math.log(2)), (33.6 + 32.2 - 62.7)

# ---------- 6. is gravity not quantum? the two-sided squeeze, with 2026's numbers
def push_noise(M, m, R, rho):
    """growth of the push of a body M made of nuclei (m, R), least kind (the 1/r kernel): (4 pi/3) hbar G int mu^2"""
    uni = M * rho; lump = M * m / (4 / 3 * pi * R**3)
    return 4 * pi / 3 * hbar * G * max(uni, lump)
def fade(N, m, R, M, Rb, d):
    """loss of sharpness of a body in two places d apart, same kernel, per second"""
    return G / hbar * (N * 1.2 * m * m / R + 1.2 * M * M / Rb - M * M / d)
def d14():
    """k: how much louder than least the noise is. Noise gives k at most, sharp fringes give k at least; with nuclei as
    grains, then with a grain R0 of its own: where does the window open?"""
    MT, rho = 1.928, 19881.0; Sa = (1.74e-15)**2                         # LISA Pathfinder, READ, 2403.08912
    R = lambda A: 1.2e-15 * A**(1 / 3)
    S = lambda lump: 2 * 2 * push_noise(MT, 197 * u if lump else 0, R(197), rho) / MT**2
    floor = math.sqrt(Sa / S(False)); korb = Sa / S(True)
    M = 172e3 * u; N = 172e3 / 23; g26 = fade(N, 23 * u, R(23), M, 4e-9, 133e-9)       # 172 kDa, READ, 2507.21211
    g19 = fade(25e3 / 14, 14 * u, R(14), 25e3 * u, 2.5e-9, 266e-9)                     # 25 kDa, 133 a second, READ there
    t = 2 * 0.983 / 160; kmin = g26 * t; kmin19 = g19 / 133.
    X = 4.5e-10 if not bug('d14') else 4.5e-15                   # no X-rays: R0^3/k over X^3 (2610.35608)
    kx = (R(23) / X)**3
    R0 = (kmin * R(23) * X**3)**0.25                             # k at least ~ 1/R0, k at most ~ R0^3
    return dict(floor=math.log10(floor), fade=g26, kmin=kmin, orbit=math.log10(korb / kmin),
                orbit19=math.log10(korb / kmin19), xray=math.log10(kx / kmin), open_from=R0, t=t)

def d15():
    """two weights sharing by gravity: phase in the best that exists, against one turn (1 rad)"""
    M = 172e3 * u; t = 2 * 0.983 / 160; d, w = 1e-6, 133e-9
    f = lambda m, t, d, w: G * m * m * t / hbar * (1 / (d - w) + 1 / (d + w) - 2 / d) / (1 if not bug('d15') else 1e-6)
    return f(M, t, d, w), f(1e-14, 2.0, 200e-6, 100e-6), 86.6e-6 / M

def d16():
    """r below 0.035: the pace of the first growth, if its waves are gravity's own pairs"""
    As = 2.1e-9; Mp = 2.435e18; r = 0.035 if not bug('d16') else 0.35
    H = pi * Mp * math.sqrt(As * r / 2); V = (3 * H * H * Mp * Mp)**0.25
    return H, V, -r / 8

def d17():
    """light's one speed: 2025's claim (3.0e17 GeV) against 2024's limit (1.0e20 GeV): times too large"""
    return 1.0e20 / 3.0e17 if not bug('d17') else 1.0

def d18():
    """if the hint were the law: the size gets a wave of its own, c_s^2 >= (lam - 1)/2e-7 (READ, 2609.40176, eq. 4)"""
    return math.sqrt(0.0054 / (2e-7 if not bug('d18') else 2e-1))

def report():
    print('d1', d1()); print('d2', d2()); print('d3', d3()); print('d4 exponent, T(MeV)', d4())
    print('d5 G,s,lam,s,l,s', d5()); print('d6', d6()); print('d7', d7()); print('d8', d8()); print('d9', d9())
    r = d10()
    print('d10 chi2 scalar %.1f tensor %.2f' % r[:2], 'end on, 40 Mpc:', r[2], 'chance %.3f' % r[3], r[4], r[5])
    for k, v in r[6].items(): print('   ', k, np.round(v, 3))
    print('d11', d11()); print('d12', d12()); print('d13', d13()); print('d14', d14()); print('d15', d15())
    print('d16', d16()); print('d17', d17()); print('d18', d18())

near = lambda a, b, e: abs(a - b) <= e * max(abs(b), 1e-300)
CHECKS = {   # every check as a yes or no; what it is held against is print's number, a second way, or an exact law
    'd1': lambda r: r[0] < 1e-10 and r[1] == 0.5 and near(r[2], 1 / 6, 1e-12),
    'd2': lambda r: r[0] < 1e-10 and near(r[1], -1 / 4, 1e-6) and near(r[2], -1 / 36, 1e-6),
    'd3': lambda r: near(r[0], r[1], 1e-12) and abs(r[2]) < 1e-12,
    'd4': lambda r: near(r[0], 0.363, 0.03) and 0.065 < r[1] < 0.085,
    'd5': lambda r: near(r[0], 0.990, 1e-3) and near(r[1], 0.0146, 0.01) and near(r[4], 0.4983, 1e-3),
    'd6': lambda r: near(r[0][0] - 1, 0.0054, 0.01) and near(r[0][2], 0.49867, 1e-4) and 2.8 < r[1][4] < 3.0,
    'd7': lambda r: r < 1e-12,
    'd8': lambda r: near(r[0], r[1], 1e-4) and near(r[2], 1.035, 2e-3) and 2.8 < r[3] < 3.1 and r[4] < 1.2,
    'd9': lambda r: near(r[0], 7e-16, 0.1) and near(r[1], -3e-15, 0.1),
    'd10': lambda r: (r[0] > 6 and r[1] < 0.5 and near(r[4][0], 10.0, 0.01) and near(r[4][1], 27.3, 0.01)
                      and near(r[5][1], 22, 0.05) and near(r[5][0] - r[5][1], 3, 0.15)),
    'd11': lambda r: near(r, 253, 0.01),
    'd12': lambda r: near(r[0], 1, 0.02) and near(r[1], 1, 0.01) and near(r[2], 0.022, 0.03),
    'd13': lambda r: near(r[0], 240000, 0.03) and near(r[3], 0.57, 0.02),
    'd14': lambda r: 4.5 < r['floor'] < 5 and 6.5 < r['orbit'] < 7.2 and r['xray'] < -4 and r['open_from'] > 4e-14,
    'd15': lambda r: near(r[0], 2.3e-17, 0.03) and r[1] > 0.1,
    'd16': lambda r: near(r[0], 4.6e13, 0.02) and near(r[1], 1.4e16, 0.01),
    'd17': lambda r: near(r, 333, 0.01),
    'd18': lambda r: near(r, 164, 0.01)}
def passes(n): return bool(CHECKS[n](globals()[n]()))
if __name__ == '__main__':
    if len(sys.argv) == 1: report()
    elif sys.argv[1] == '--selftest':
        bad = [n for n in CHECKS if not passes(n)]
        print(len(CHECKS) - len(bad), 'of', len(CHECKS), 'pass', bad); sys.exit(bool(bad))
    elif sys.argv[1] == '--mutants':
        missed = []
        for n in CHECKS:
            BUG = n
            try: got = passes(n)
            except Exception: got = False
            if got: missed.append(n)
        BUG = None; print(len(CHECKS) - len(missed), 'of', len(CHECKS), 'broken copies caught', missed)
        sys.exit(bool(missed))
