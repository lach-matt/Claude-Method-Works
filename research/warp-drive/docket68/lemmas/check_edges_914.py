#!/usr/bin/env python3
"""check_edges_914.py: second reader on gravity at the edges of regions (item 914). Own code, written before theirs
was opened.
  python3 check_edges_914.py             prints the numbers
  python3 check_edges_914.py --selftest  checks them (k01 to k18)
  python3 check_edges_914.py --mutants   breaks each check once and asks that it fails
One arrangement, held fixed for the sum, wherever a depth is given. Survey tables typed from memory, held against
print."""
import sys, math
import numpy as np
from scipy.special import kve
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, brentq
BUG = None
def bad(n): return BUG == n
c, G, hb = 299792458.0, 6.6743e-11, 1.054571817e-34
lP2 = hb * G / c**3; AU = 1.495978707e11; pc = 3.0856775815e16; Mpc = 1e6 * pc; MAS = 1e-3 / 206264.806
ELL = (0.667e-9, 1.0607e-5); H0 = 68.3e3 / Mpc; X = 0.0080; S = 1 / 0.9920 - 1     # sky's G / laboratory's = 1 - X
near = lambda a, b, e: abs(a - b) <= e * abs(b)

def k01():
    "a pull over 5 cm: depth reached in l; share of the room deeper; extra pull there, as energy and as force; whole sky; rim"
    r = .05 if not bad('k01') else 50.
    return [(math.log(r / l), (l / r)**2, 2 / 3 * (l / r)**2, 2 * (l / r)**2, math.log(c / H0 / l),
        math.log(6.957e8 / l)) for l in ELL]
def k02():
    """the bound, own proof: with nothing below nought the room beyond y is under V1 e^(-y/V1), so the share missed
    is under
    x^2 (1 + ln 1/x^2), x = V1/r. For the energy of a pull times 4/3; a balance reads a force, up to 2.09 times that"""
    f = lambda x: 4 / 3 * x * x * (1 + math.log(1 / x / x))
    u = np.linspace(0, 20,
        200001); en = np.max((1 + u * u) * np.exp(-u)); fo = np.max((1 + u) * (1 + u * u) * np.exp(-u))
    a = f(ELL[1] / 2 / .05)
    # one plane, wave number 1/(5 cm)
    true = 4 / 3 * (1 - (2 / 20.) * kve(1, ELL[1] * 20) / kve(2, ELL[1] * 20) / ELL[1])
    return en if not bad('k02') else 3, fo, a, a * fo, f(7.3e-6 / .05), f(65e-6 / .05), true
def junction(rho, kL, kR, CL=0., CR=0., own=0., ML=1., MR=1.):
    "pace squared of our sky from the balance on our plane alone: sum M^3 sqrt(k^2 + H^2 - C) + own H^2 = push + weight"
    push = ML * kL + MR * kR
    f = lambda y: ML * math.sqrt(kL**2 + y - CL) + MR * math.sqrt(kR**2 + y - CR) + own * y - push - rho
    return brentq(f, 0, 1e9, xtol=1e-300, rtol=1e-14)
def sky(s, phi1, m=0., kind=-1, w0=0., H0_=1., N=8., out=400):
    """low law of a plane with a loose edge below it, room 1 + phi^2 (phi = the edge's depth factor times a number):
    3H^2 = rho + U - 3 psi^2, psi = phi' + H phi, psi' = U'/6 - 2 H psi; U = kind 3 m^2 (phi - phi0)^2. Units 8 pi
    G_lab = 1"""
    p0 = math.sqrt(s); psi = w0
    U = lambda p: kind * 3 * m * m * (p - p0)**2; dU = lambda p: kind * 6 * m * m * (p - p0)
    R0 = 3 * H0_**2 + 3 * psi**2 - U(phi1)
    def H(N_, p, q): return math.sqrt(max((R0 * math.exp(-3 * N_) + U(p) - 3 * q * q) / 3, 1e-300))
    def f(N_, y): h = H(N_, *y); return [y[1] / h - y[0], dU(y[0]) / 6 / h - 2 * y[1]]
    t = np.linspace(0, N, out); r = solve_ivp(f, (0, N), [phi1, psi], t_eval=t, rtol=1e-9, atol=1e-13, method='LSODA')
    h = np.array([H(a, p, q) for a, p, q in zip(r.t, *r.y)]); return r.t, r.y[0], r.y[1], h, R0 * np.exp(-3 * r.t) / 3
def k03():
    """loose edges: far off two weights pull 4/3 s/(1+s) less, but the sky's pace asks only what touches our plane:
    (1) the balance on the plane has no word for an edge; (2) the low law: H^2 - rho/3 thins as heat, whatever the
    edge does"""
    s = X / (4 / 3 - X); far = 1 - (1 - s / 3) / (1 + s)
    e = [abs(junction(r, 1, 1, C, C) / (((2 + r) / 2)**2 - 1 + C) - 1) for r in (1e-3, .1, 3) for C in (0., 1e-4, -1e-4)]
    d = []
    for w0 in (0., .3 * math.sqrt(s), math.sqrt(s)):
        t, p, q, h, r = sky(s, math.sqrt(s), 0., -1,
            w0); v = (h * h - r) * np.exp((4 if not bad('k03') else 3) * t); d.append(np.ptp(v))
    return far, max(e), max(d), s
def k04():
    """a loose edge as large as that, at rest today: its weight below nought today (whole sky = 1), and against
    matter at first light; what the
    light bound (6 in 100 of light, READ in the print page) leaves: 1 + dlnphi/dlna; then s runs as size^-2: at first
    light"""
    s = k03()[3]; young = s / .300 * 1090 * (1 if not bad('k04') else 0)
    return -s, young, math.sqrt(.06 * 2.473e-5 / .683**2 / s), s * 1090**2
def k05():
    "Sun's light (2.1 +- 2.3 in 100,000) if the edge is held stiffly; then how far a holder may reach: orbits, READ 3.43e13 km"
    m = .75 * S; g = 2 * (1 + m) / (1 + 4 / 3 * m) - 2
    return g if not bad('k05') else 0, (2.1e-5 - g) / 2.3e-5, 3.43e16 * math.sqrt(m / 3) / pc
def k06():
    """an edge held softly: with the holder's strength turned over the sky goes from the laboratory's G to a weaker
    one once it is
    wider than the holder's reach: 1/(1+s), and less by the edge's own swing; an ordinary holder, one that costs
    energy, drives
    the edge off"""
    s = S; p0 = math.sqrt(s); m = .02
    t, p, q, h, r = sky(s, p0 * (1 + 1e-6), m, -1 if not bad('k06') else 1, 0., 1., 7.)
    late = np.mean((h * h / r)[t > 6]); early = (h * h / r)[t < 1].max()
    t, p2, q2, h2, r2 = sky(s, p0 * (1 + 1e-6), m, 1, 0., 1., 4.4)
    return early, late, 1 / (1 + s), abs(p2[-1] / p0)
def Csky(H, lb, s): x = H * lb; return 1 + s * 2 * (math.sqrt(1 + x * x) - 1) / x**2
def k07():
    "C: the pace from the balance, by root finding; all orbits turn alike; its price in the bulk's gravity, grain, own part"
    s = S; e = 0
    for rho in (1e-1, 30., 8e3): y = junction(rho, 1, 1, own=1 / s); e = max(e, abs(rho * s / y / Csky(math.sqrt(y),
        1, s) - 1))
    lam = 400 * Mpc / s; turn = .75 * c / lam * 3.15576e9 / MAS
    return e, turn if not bad('k07') else 1, [410 * Mpc / s / l for l in ELL], (lP2 * 410 * Mpc / s)**(1 / 3), \
        (110 * Mpc / s / 2.4e-34, 410 * Mpc / s / 2.4e-34), (110 * Mpc / s / 5e-30, 410 * Mpc / s / 5e-30)
def k08():
    """a mild form, C on a wall: one wall with a reach a1 of the sky's kind and gravity of its own. Room of that way
    over the
    wall's own, at any place u of the depth and the other walls: always 2 a1/5 of the wall's; what is left below is
    our depth law"""
    r = []
    for u in (0., .7, 5., 300.):
        side = (1 + u) * quad(lambda t: ((1 + u) * (1 + t))**-(6 if not bad('k08') else 5.5), 0,
            np.inf)[0]; r.append(2 * side * (1 + u)**5)
    two = [quad(lambda x: quad(lambda y: (1 + u + x + y)**-5, 0, np.inf)[0], 0, np.inf)[0] * (1 + u)**3 for u in (0.,
        2.)]
    return r, two[0] / two[1]
def k09():
    """walls and their crossing: share of gravity's room farther off along one wall than r: (1 + r/a)^-2 exactly, all
    other ways
    summed; at 5 cm; and a weight moved past a wall pulls from afar just as its depth factor says"""
    g = lambda R: quad(lambda z: (1 + z)**-3, R, np.inf)[0] / quad(lambda z: (1 + z)**-3, 0, np.inf)[0]
    e = max(abs(g(R) * (1 + R)**(2 if not bad('k09') else 1) - 1) for R in (.3, 4., 60.))
    l5 = [(l * lP2)**(1 / 3) for l in ELL]; a = (1.5 * l5[0], 6 * l5[1]); return e, a, [(x / .05)**2 for x in a]
def k10():
    """D, our plane between unlike bulks (print's kind, nothing below nought): far side stiffness r, reach 1/kR; the
    pace is
    the laboratory's while young, weaker by the far side's share later. In 638 both sides have the same walls at our
    plane: no"""
    kR = 1e-3; r = S * kR; f = lambda rho: junction(rho, 1., kR, 0, 0, 0, 1., r) / junction(rho, 1., kR, 0, 0, 0, 1., 0.)
    return f(1e-9) if not bad('k10') else 1, f(1e-2), S * ELL[1] / (100 * Mpc)

# ---- distances: own fit
T = [(.510, 13.588, .167, 21.863, .425, -.459), (.706, 17.351, .177, 19.455, .330, -.404), (.934, 21.576, .152,
    17.641, .193, -.416),
     (1.321, 27.601, .318, 14.176, .221, -.434), (1.484, 30.512, .760, 12.817, .516, -.5), (2.330, 38.988, .531,
         8.632, .101, -.431)]
MU = np.array([.01041, .02223, .14208]); IC = np.linalg.inv(1e-9 * np.array([[.006621, .12444, -1.1929], [.12444,
    21.344, -94.001],
     [-1.1929, -94.001, 1488.4]]))
xg, wg = np.polynomial.legendre.leggauss(48); CK = 299792.458; WG = 2.473e-5; WN = WG * 7 / 8 * (4 / 11)**(4
    / 3) * 3.044 / 3
def chi2(q, s, lb, young=False, cal=1., th=False):
    h, wb, wm = .68 + q[0] / 100, .0223 + q[1] / 1e4, .1415 + q[2] / 1e3
    nu = lambda a: (1 + (.3173 * 358. * a)**1.83)**(1 / 1.83)               # one kind of 0.06 eV
    g = lambda x: np.where(x < 1e-3, 1 - x * x / 4, 2 * (np.sqrt(1 + x * x) - 1) / np.maximum(x * x, 1e-30))
    R = lambda a: wm * a**-3 + (WG + WN * (2 + nu(a))) * a**-4
    L = (h * h if young else h * h * (1 + s * g(100 * h * lb / CK))) - R(1.)
    def H(a):
        r = R(a) + L; y = r
        for _ in range(8): x = 100 * np.sqrt(y) * lb / CK; y = r * (1 + s * (1 - g(x))) if young else r / (1 + s * g(x))
        return 100 * np.sqrt(y)
    def D(z): t = .5 * math.log(1 + z) * (xg + 1); return CK * np.sum(.5 * math.log(1 + z) * wg * np.exp(t)
        / H(np.exp(-t)))
    zs = 1048 * (1 + .00124 * wb**-.738) * (1 + .0783 * wb**-.238 / (1 + 39.5 * wb**.763) * wm**(.560 / (1 + 21.1
        * wb**1.81)))
    u0, u1 = math.log(1e-9), -math.log(1 + zs); t = .5 * (u1 - u0) * xg + .5 * (u1 + u0); a = np.exp(t)
    rs = np.sum(.5 * (u1 - u0) * wg * CK / np.sqrt(3 * (1 + .75 * wb / WG * a)) / (a * H(a)))
    if th: return rs / D(zs)
    v = np.array([cal * rs / D(zs), wb, wm]) - MU
    rd = 147.05 * (wb / .02236)**-.13 * (wm / .1432)**-.23 / (math.sqrt(1 + s) if young else 1)
    X2 = v @ IC @ v + ((D(.295)**2 * CK * .295 / H(1 / 1.295))**(1 / 3) / rd - 7.942)**2 / .075**2
    for z, m, em, d, ed, r in T:
        A, B = (D(z) / rd - m) / em, (CK / H(1 / (1 + z)) / rd - d) / ed; X2 += (A * A + B * B - 2 * r * A * B) / (1
            - r * r)
    return X2
CAL = .0104110 / chi2((-.64, .7, .9), 0., 100., th=True)
def low(s, lb, young=False):
    r = minimize(chi2, [.3, .5, 0], (s, lb, young, CAL), 'Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-5,
        maxiter=700))
    return r.fun, (.1415 + r.x[2] / 1e3 + .06 / 93.14) / (.68 + r.x[0] / 100)**2
def k11():
    "a sky that pulls as the laboratory while young, weaker by s later: best s, its error, gain; gain at 0.0081"
    b = low(0., 100.)[0]; o = []
    for lb in (10., 100., 400., 1000.):
        ss = [0, .0081, .015, .0225]; F = [0] + [low(x, lb)[0] - b for x in ss[1:]]; p = np.polyfit(ss, F, 2)
        o.append((lb, -p[1] / 2 / p[0], p[0]**-.5, p[1]**2 / 4 / p[0] * (-1 if bad('k11') else 1), F[1]))
    return o
def k12():
    "the same with G itself, for everything, stronger while young: the very same gains, so the lean isn't an edge's own"
    b = low(0., 100.)[0]; return [(low(s, 100.)[0] - b, low(s, 100., True)[0] - b + bad('k12')) for s in (.0081, .015)]
def k13():
    "the stars' distances (matter 0.334(18), 0.330(15), 0.356(27), recalled) go the other way: what they take back at 0.8; 1.5"
    m0 = low(0., 100.)[1]; o = []
    for s in (.0081, .015):
        m = low(s, 100.)[1] / (1 + s); o.append([((m - a)**2 - (m0 - a)**2) / e**2 * (-1 if bad('k13') else 1) for a,
            e in ((.334, .018), (.330, .015), (.356, .027))])
    return m0, o
def k14():
    """one second summit, four true numbers: its room over ours; its pull counted by our weights; by its own, near
    by, bend like
    ours; by its own, over its whole sky"""
    A2 = S; V2 = A2; ours = 1.; tot = ours + V2
    return V2 / ours, ours / V2, 1 / (V2 / A2), 1 / (tot / A2) if not bad('k14') else 1
def k15():
    "depths for a change at 100 Mpc. A: room behind s/1 on one side, reach L' e^d = 200 Mpc; B: m^2 = (1 + 1/s) 2 e^(-4d)/l^2"
    s = X / (4 / 3 - X); o = []
    for l in ELL:
        R = 200 * Mpc; d = brentq(lambda d: math.log(math.exp(-2 * d) * (R * math.exp(-d) / l - 1) / 2 / s), 5, 60)
        f = .5 * math.log(100 * Mpc / l * math.sqrt(2 * (1 + 1 / s))) if not bad('k15') else 9; o.append((d,
            R * math.exp(-d) / AU, f, 2 * f - .5 * math.log(1 / s)))
    return o, 3 * c**4 / (4 * math.pi * G * ELL[1]**2)
def k16():
    """M's weak edge is where a side turns level: G = 2 G5/(lL + lR), its room without end. How far we are from it:
    with 14.6
    um for like sides and c V^2 fixed, the slacker side's reach"""
    o = []
    for t in (1., .5, .01):
        # room = (lL + lR)/2, lR = t lL
        cc = 4 * (1 - t + t * t) / (1 + t)**2; V = 14.6e-6 / math.sqrt(cc); o.append(2 * V / (1 + t))
    G_ = lambda lL, lR: 2 / (lL + lR); return o if not bad('k16') else [1], G_(1, 1), G_(1, 1e9)
def k17():
    "print's two sides: how wide the sky was at first light, Mpc; clumps since then, in 100; other plane's weight that cancels"
    H = lambda z: H0 / c * math.sqrt(.300 * (1 + z)**3 + 9.0e-5 * (1 + z)**4 + .7)
    n = (-1 + math.sqrt(1 + 24 * (1 + S))) / 4; return 1 / H(1090) / Mpc, 100 * (1091**(n - 1) - 1) * (1
        if not bad('k17') else -1), S
def k18():
    "the two hints' own part: 1/(l H0)^2 = 0.0103 to 0.0140 with a fading dark energy (READ, 2609.39039); as edge C's reach"
    o = [c / H0 / math.sqrt(w) for w in (.0140, .0103,
        .00326)]; return [x / Mpc / 1e3 for x in o], [x * S / Mpc * (1 if not bad('k18') else 9) for x in o]
CHECKS = {
 'k01': lambda r: near(r[1][0], 8.46, .001) and near(r[0][0], 18.13, .001) and near(r[1][1], 4.5e-8,
     .01) and near(r[1][4], 71.6, .01),
 'k02': lambda r: abs(r[0] - 1) < 1e-9 and near(r[1], 2.085, .001) and near(r[2], 2.9e-7, .01) and near(r[5], 3.2e-5,
     .01) and r[6] < r[2],
 'k03': lambda r: near(r[0], .0080, 1e-9) and r[1] < 1e-9 and r[2] < 1e-7,
 'k04': lambda r: 21 < r[1] < 23 and .02 < r[2] < .025 and 7000 < r[3] < 7500,
 'k05': lambda r: near(r[0], -.0040, .01) and 174 < r[1] < 176 and .04 < r[2] < .06,
 'k06': lambda r: abs(r[0] - 1) < 2e-3 and .96 < r[1] < r[2] and r[3] > 5,
 'k07': lambda r: r[0] < 1e-6 and near(r[1], .096,
     .01) and 1e32 < r[2][1] < 2e32 and 2e36 < r[2][0] < 3e36 and 7e-15 < r[3] < 8e-15 and r[4][0] > 1e60
         and r[5][1] < 1e57,
 'k08': lambda r: all(near(x, .4, 1e-6) for x in r[0]) and near(r[1], 1, 1e-6),
 'k09': lambda r: r[0] < 1e-9 and r[2][1] < 1e-45,
 'k10': lambda r: near(r[0], .992, 1e-4) and near(r[1], 1, 2e-3) and 2e-32 < r[2] < 4e-32,
 'k11': lambda r: all(1.9 < o[1] / o[2] < 2.3 and 3.7 < o[3] < 4.7 and -4.1 < o[4] < -2.2 for o in r),
 'k12': lambda r: all(abs(a - b) < .03 for a, b in r),
 'k13': lambda r: near(r[0], .3008, .003) and all(.3 < x < 1.6 for o in r[1] for x in o),
 'k14': lambda r: near(r[1], 124, .001) and near(r[2], 1, 1e-9) and near(r[3], 1 / 125, .001),
 'k15': lambda r: near(r[0][1][0], 24.3, .01) and near(r[0][0][0], 27.5,
     .01) and 35 < r[0][1][2] < 36.5 and 67 < r[0][1][3] < 70 and near(r[1], 2.57e53, .01),
 'k16': lambda r: near(max(r[0]), 16.9e-6, .01) and r[2] < 1e-8,
 'k17': lambda r: near(r[0], .193, .01) and 3.3 < r[1] < 3.5,
 'k18': lambda r: 290 < r[1][0] < r[1][1] < 360}
def passes(n):
    try: return bool(CHECKS[n](globals()[n]()))
    except Exception as e: return False if BUG else print(n, repr(e))
def show(o):
    if isinstance(o, (tuple, list, np.ndarray)): return '(' + ', '.join(show(x) for x in o) + ')'
    return f'{o:.5g}' if isinstance(o, (float, np.floating)) else str(o)
if __name__ == '__main__':
    if len(sys.argv) == 1:
        for n in CHECKS: print(n, show(globals()[n]()))
    elif sys.argv[1] == '--selftest':
        b = [n for n in CHECKS if not passes(n)]; print(len(CHECKS) - len(b), 'of', len(CHECKS), 'pass',
            b); sys.exit(bool(b))
    elif sys.argv[1] == '--mutants':
        miss = []
        for n in CHECKS:
            BUG = n
            if passes(n): miss.append(n)
        BUG = None; print(len(CHECKS) - len(miss), 'of', len(CHECKS), 'broken copies caught', miss); sys.exit(bool(miss))
