#!/usr/bin/env python3.11
"""types_1104.py: which types of hole could be there already, old, and of a size that the growing way can use? (1104)
Own code and own sums, done before CHECK-MICRO-1093.md was opened. Five directions near the hole, radius under l.
Run: python3.11 -B types_1104.py [--selftest | --mutants] [--show] [t07 ...]   no argument: selftest and mutants.
Each check tNN(bad) runs as it is and once with one thing broken (bad=True); the broken copy has to fail.
Units inside: length in m, energy in J unless a name ends in G (GeV). Room in nats inside, in bits outside.
Pairs of numbers: l = 0.667 nm, an example; 10.607 um. Closed here: how a share is found or read; any device.
"""
import csv, glob, math, os, sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

pi = math.pi
HB, C, GN, EV, KB = 1.054571817e-34, 299792458., 6.6743e-11, 1.602176634e-19, 1.380649e-23
GEV = 1e9 * EV; HC = HB * C; HCG = HC / GEV                      # HCG: 1.973e-16 GeV m
AL = 1 / 137.036; ALM = 1 / (4 * AL)                              # light's strength; one magnetic line on one line
LP2 = HB * GN / C**3; YR = 3.15576e7; AGE = 13.8e9 * YR; LN2 = math.log(2)
ELL = (0.667e-9, 10.607e-6)
N0 = 1.4e28                                                       # the README, bits
FOOT = (3.3e14, 3.6e16); TOP = 1e26                               # room asked for, bits (record: one line's hole; 1093)
POLE = (51700e3, 410e3)                                           # GeV, ends of our magnetic lines (record, 778)
FEW = ((7.0e-18, 43000), (1.76e-16, 8700))                        # fewest lines that hold, at N; as the width (record)
RHO = 0.4                                                         # GeV/cm^3, dark matter near us (assumed)
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)                                         # the record's folder, read only


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------ the hole in five directions
def L5(l): return (LP2 * l)**(1 / 3)
def weight(l, r): return 3 * pi / 8 * HC * r * r / L5(l)**3        # bare, J
def nats(l, r): return pi**2 / 2 * (r / L5(l))**3
def wide(l, bits): return L5(l) * (bits * LN2 * 2 / pi**2)**(1 / 3)
def warmG(r): return HCG / (2 * pi * r)


# ------------------------------------------------------------------ the glow: plane waves round (1-1/x^2)(1-y^2/x^2)
def share(s, j, w, y=0., bulk=False, hill=1.):
    """share of a wave that gets through; s: 0, 1/2, 1 on our plane, or bulk=True: a plain wave of the whole bulk"""
    y2 = y * y

    def parts(u):
        q = math.exp(u); x = 1 + q
        return q, x, q * (x + 1) / x**2 * (1 - y2 / x**2), 2 / x**3 * (1 - y2 / x**2) + (1 - 1 / x**2) * 2 * y2 / x**3

    def V(x, h, dh):
        if bulk: return h * (j * (j + 2) / x**2 + 1.5 * dh / x + .75 * h / x**2)
        if s == 0: return h * (j * (j + 1) / x**2 + hill * dh / x)
        if s == 1: return h * j * (j + 1) / x**2 * hill
        k = j + .5; W = k * math.sqrt(h) / x
        return W * W * hill + h * k * (dh / (2 * math.sqrt(h) * x) - math.sqrt(h) / x**2)

    def rhs(u, Y):
        q, x, h, dh = parts(u); g = q / h; v = V(x, h, dh) - w * w
        return [g * Y[2], g * Y[3], g * v * Y[0], g * v * Y[1]]
    u0 = math.log(min(1e-6, 1e-5 * (1 - y2))); u1 = math.log(max(100., 40 * max(1, j) / w))
    Y = solve_ivp(rhs, (u0, u1), [1, 0, 0, -w], method="DOP853", rtol=1e-6, atol=1e-30).y[:, -1]
    q, x, h, dh = parts(u1); k = math.sqrt(w * w - V(x, h, dh))
    return (w / k) / abs((complex(Y[0], Y[1]) + 1j * complex(Y[2], Y[3]) / k) / 2)**2


def power(s, y=0., n=12, jm=3, bulk=False, hill=1.):
    """watts of one state of motion, in hbar c^2 / r^2"""
    T = (1 - y * y) / (2 * pi); xg, wg = np.polynomial.legendre.leggauss(n); top = 15 * T; P = 0.
    for a, b in zip(xg, wg):
        w = top * (a + 1) / 2; S = 0.
        for i in range(jm):
            j = s + i; g = share(s, j, w, y, bulk, hill); S += ((j + 1)**2 if bulk else 2 * j + 1) * g
            if g < 1e-5: break
        P += w * S / (math.exp(w / T) - (1 if s != .5 else -1)) * b * top / 2 / (2 * pi)
    return P


PS, PF, PV, PB = 2.663e-3, 2.320e-3, 1.826e-3, 1.045e-3           # t01 makes them anew


def kinds(tG):
    """all that a hole of warmth t (GeV) glows in, hbar c^2/r^2: known kinds on the plane, gravity's five in the bulk"""
    f = 6 + sum(4 * (m < 3 * tG) for m in (5.1e-4, .106, 1.78)) + sum(12 * (m < 3 * tG) for m in (.3, .3, .5, 1.3, 4.2, 173))
    b = 2 + 16 * (tG > .15) + 9 * (tG > 27); return f * PF + b * PV + (tG > 40) * PS + 5 * PB


def life(l, r, only=None, K=240):
    lo = math.log(r) - 7; d = 7 / K; t = 0.
    for i in range(K):
        x = math.exp(lo + (i + .5) * d); t += 2 * weight(l, x) * d * x * x / (HB * C * C * (only or kinds(warmG(x))))
    return t


# ------------------------------------------------------------------ cold ones: a charge that is kept
KR = {}


def planecold(bad=False):
    """the cold hole whose charge keeps to a thin plane: shape at its edge, no bulk constant (r under l)"""
    if not bad and KR: return KR
    sg = -1 if bad else 1

    def rhs(p, y):
        A, a, R, r, I = y; k = 2 * a * r / (A * R)
        return [a, (-1 / A**2 - (a / A)**2 - k) * A, r, (sg / R**2 - (r / R)**2 - k) * R, R * R]

    def flat(p, y): return y[1] / y[0] + y[3] / y[2]
    flat.terminal = True; e = 1e-3
    s = solve_ivp(rhs, (e, 20), [1 - e * e / 6, -e / 3, e + e**3 / 18, 1 + e * e / 6, e**3 / 3], rtol=1e-10, atol=1e-13, events=flat)
    A, a, R, r, I = s.y[:, -1]; Q = 2 * R**3 * abs(r); X = Q**(1 / 3)
    out = {"L1": A / X, "L2": R / X, "down": s.t[-1] / X, "S": 2 * I / Q}
    if not bad: KR.update(out)
    return out


def cold(l, S, al, kept):
    """a cold hole with room S (nats), its charge in the plane or in the whole bulk; al: pull of two single carriers
    at the hole's width, in hbar c (light's: 1/137). Gives q, edge width L2, throat L1, kap = F L1^2/hc, al q"""
    if kept == "bulk":                                             # exact: S = (2 pi/3) al q^2, F L = the whole step
        q = math.sqrt(3 * S / (2 * pi * al)); r = L5(l) * (2 * S / pi**2)**(1 / 3)
        return dict(q=q, r=r, L=r / 2, kap=al * q / 2, aq=al * q, step=al * q * HCG / r)
    k = planecold(); q = math.sqrt(S / (k["S"] * pi * al)); X = (al * q * q)**(1 / 3) * L5(l)
    return dict(q=q, r=k["L2"] * X, L=k["L1"] * X, kap=al * q * (k["L1"] / k["L2"])**2, aq=al * q, step=al * q * HCG / (k["L2"] * X))


def need(l, S, al, kept, t=AGE, lose=.1):
    """the exponent B that keeps nine tenths of the charge for t: rate x t = lose x q (Schwinger's rate, five or four)"""
    h = cold(l, S, al, kept); B = 100.
    for _ in range(30):
        if kept == "bulk": G = (h["aq"] / h["r"]**2)**2.5 * C / (8 * pi**4) * 2 * pi**2 * h["r"]**3 * h["r"] / (3 * B)
        else: G = (h["aq"] / h["r"]**2)**2 * C / (4 * pi**3) * 4 * pi * h["r"]**2 * h["r"] / (2 * B)
        B = max(1., math.log(max(G * t / (lose * h["q"]), 3.)))
    return B, h


def least(l, S, al, kept, t=AGE):
    """the lightest carrier (GeV) that leaves a cold hole of room S its charge; and why: 'slow' or 'never'"""
    B, h = need(l, S, al, kept, t); k = h["kap"]
    if k > B / pi: return HCG / h["L"] * math.sqrt(k * B / pi - (B / (2 * pi))**2), "slow", B, h
    return h["step"], "never", B, h


# ------------------------------------------------------------------ the checks
def t01(bad=False):
    """own glow, five directions: a state of spin 0, 1/2, 1 on the plane and a plain one of the bulk"""
    g = [power(0, hill=0. if bad else 1.), power(.5), power(1), power(0, bulk=True, jm=3)]
    return near(g[0], PS, .01) and near(g[1], PF, .01) and near(g[2], PV, .01) and near(g[3], PB, .05), g


def t02(bad=False):
    """near the cold state the glow falls as T^n: n = 4 (spin 0), 5 (neutrinos), 6.73 (light), not as T^2/r^2"""
    out = []
    for s, n in ((0, 4.), (.5, 5.), (1, 2 + 2 + 2 * (.5 + math.sqrt(.25 + 2 / (4 if not bad else 1))) )):
        p = [(1 - y * y, power(s, y, n=10, jm=1)) for y in (.99, .997)]
        m = math.log(p[1][1] / p[0][1]) / math.log(p[1][0] / p[0][0]); out.append((n, m, p[1][1] / (p[1][0] / (2 * pi))**n))
    return all(near(a, b, .01) for a, b, _ in out), out


def t03(bad=False):
    """bare: room that lasts 13.8e9 years, 1e39; 1e38 bits, and how long the wanted rooms last"""
    o = []
    for l, f in zip(ELL, FOOT):
        r = math.exp(brentq(lambda u: life(l, math.exp(u), only=.27 if bad else None) - AGE, math.log(1e-16), math.log(1e-10)))
        o.append((r, nats(l, r) / LN2, weight(l, r) / C**2, life(l, wide(l, f)), life(l, wide(l, TOP))))
    return 5e38 < o[0][1] < 2e39 and 6e37 < o[1][1] < 2e38 and o[0][4] < 1 and o[1][4] < 10, o


def t04(bad=False):
    """exact: cold hole with a charge of the whole bulk: twice the bare weight, room (2pi/3) al q^2, no warmth,
    F L = the whole step; above it the warmth is at most 0.535 of a bare one's, and dE = (3 pi/4) S r T^2"""
    T = lambda r: (1 - r**-4) / (2 * pi * r)                       # r0 = 1, charge fixed: r_- = 1/r
    r = 1.3; g = lambda x: (1 - r * r / x**2) * (1 - 1 / (r * r * x**2)); k = (g(r + 1e-6) - g(r - 1e-6)) / 2e-6 / (4 * pi)
    m = minimize_scalar(lambda x: -T(x), bounds=(1, 4), method="bounded")
    M = lambda r: 3 * pi / 8 * (r * r + r**-2); e = 1e-4; S0 = pi**2 / 2
    dE = (M(1 + e) - M(1)) / T(1 + e)**2
    al, q = .3, 50.; W = 3 * pi / 4                                # L5 = 1, r0 from W r^2 = al q^2/r ... step q al/r^... :
    r0 = (al * q * q / W)**(1 / 3)                                 # the whole weight W r0^2 is q times the step al q/r0
    room = pi**2 / 2 * r0**3 * (1 if not bad else 2)
    return near(k, T(r), 1e-5) and near(-m.fun * 2 * pi, .535, 1e-3) and near(m.x, 5**.25, 1e-4) and \
        near(dE, 3 * pi / 4 * S0, 3e-3) and near(room, 2 * pi / 3 * al * q * q, 1e-9), (k, m.x, -m.fun * 2 * pi, dE, room)


def t05(bad=False):
    """cold hole whose charge keeps to the plane, solved anew at its edge: room 0.138 x pi al q^2 (READ 0901.4236: 0.14)"""
    k = planecold(bad)
    return near(k["S"], .14, .02) and near(k["L1"], .24, .03) and near(k["L2"], .66, .01) and near(k["down"], .56, .01), k


def whole(z, w):
    """exponent/(2 m r0) of a carrier that leaves the cold hole to infinity; z: step/weight, w: its energy/weight"""
    a, b = (w - 1) / (z - 1), (w + 1) / (z + 1)

    def g(t):
        s, c = math.sin(t), math.cos(t); u = a + (b - a) * s * s
        return math.sqrt((z * z - 1) * (u - a) * (b - u)) / (1 - u)**2 * .5 * u**-1.5 * 2 * (b - a) * s * c
    return quad(g, 0, pi / 2, limit=200)[0]


def t06(bad=False):
    """the leak through the whole outside, 5D, is never less hindered than at the edge: least exponent = edge formula,
    2 pi (k - sqrt(k^2 - m^2 L^2)); and none leaves if the carrier weighs more than the step"""
    o = []
    for z in (1.05, 1.5, 4., 40.):
        v = [whole(z, 1 + (z - 1) * f) for f in (.1, .3, .5, .7, .9, .99, .999999)]
        o.append((z, min(v), pi / 2 * (z - math.sqrt(z * z - 1)) * (1 if not bad else 2), v[0]))
    return all(near(a, b, 2e-3) and c >= a * .999 for _, a, b, c in o), o


def t07(bad=False):
    """the window: how heavy the lightest carrier has to be, for room 3e14; 4e16 and 1e26 bits, at four strengths"""
    o = {}
    for i, l in enumerate(ELL):
        for bits in (FOOT[i], TOP):
            for kept in ("bulk", "plane"):
                for al in (1., AL, 1e-6, 1e-12):
                    m, why, B, h = least(l, bits * LN2, al, kept, t=AGE if not bad else 1e-9)
                    o[i, bits, kept, al] = (m, why, B, h["step"], h["q"])
    a = o[0, FOOT[0], "bulk", AL]; b = o[1, FOOT[1], "bulk", AL]
    return 7e9 < a[0] < 9e9 and 1.9e8 < b[0] < 2.4e8 and all(v[0] <= v[3] * 1.0001 or v[1] == "never" for v in o.values()), o


def leasthole(l): return 3 * pi / 8 * HCG / L5(l)                  # GeV, a hole one least length wide


def t08(bad=False):
    """the window is open: carriers up to the least hole's weight; at which strength it closes; the weak-gravity rule
    (carrier under the cold hole's weight a charge) is kept all through it"""
    o = []
    for i, l in enumerate(ELL):
        for bits in (FOOT[i], TOP):
            f = lambda u: math.log(least(l, bits * LN2, math.exp(u), "bulk")[0] / (leasthole(l) * (1 if not bad else 1e-3)))
            o.append((bits, math.exp(brentq(f, math.log(1e-30), math.log(1e14))), leasthole(l), least(l, bits * LN2, AL, "bulk")[3]["step"]))
    return all(a[1] > AL and a[3] > a[2] for a in o), o


def t09(bad=False):
    """our own light: an electron is carried off at once; our magnetic ends are 1,000 and more times too light, and
    hold only from some 4e17; 6e21 kg on, 1e51 bits and more"""
    o = []
    for i, l in enumerate(ELL):
        S = FOOT[i] * LN2; m, why, B, h = least(l, S, ALM, "plane"); me, _, Be, he = least(l, S, AL, "plane")
        lp = math.sqrt(LP2)                                        # wide ones, four directions: r = sqrt(al) P lp
        Bw = 170.; P = Bw / pi * (1.22e19 / POLE[i])**2 * (1 if not bad else 1e-6)
        o.append((m / POLE[i], me / 5.11e-4, P, math.sqrt(ALM) * P * 2.176e-8, pi * ALM * P * P / LN2, math.sqrt(ALM) * P * lp / l))
        f = lambda u: math.log(least(l, math.exp(u) * LN2, ALM, "plane")[0] / leasthole(l))
        o[-1] += (math.exp(brentq(f, math.log(1e8), math.log(1e27))), least(l, TOP * LN2, ALM, "plane")[0] / POLE[i])
    return o[0][0] > 500 and o[1][0] > 500 and 1e17 < o[0][3] < 1e18 and 1e21 < o[1][3] < 1e22, o


def t10(bad=False):
    """the fewest lines that hold, ending in a cold hole of another charge, aren't shed: the step al_m P/r is 0.8 of
    an end's weight, alike at every width; at its edge 0.4"""
    o = [ALM * P * HCG / r / m * (1 if not bad else 2) for (r, P), m in zip(FEW, POLE)]
    return all(.7 < x < .95 for x in o), o


def t11(bad=False):
    """spin: room = 2 pi sqrt(J1 J2) for the cold one with two spins, nought with one; gone in some 3e2; 8e3 s and less (estimate)"""
    a, b = .7, .4; mu = (a + b)**2; rp2 = a * b                    # cold: r+^2 = ab, mu = (a+b)^2; G5 = 1
    area = 2 * pi**2 * (rp2 + a * a) * (rp2 + b * b) / math.sqrt(rp2); M = 3 * pi * mu / 8
    J1, J2 = 2 / 3 * M * a, 2 / 3 * M * b * (1 if not bad else 2); S = area / 4
    o = []
    for l in ELL:
        r = wide(l, TOP); J = TOP * LN2 / (2 * pi); o.append(J * 2 * pi * r / C / 1e-3)        # one quantum a turn, 1 in 1,000
    return near(S, 2 * pi * math.sqrt(J1 * J2), 1e-9) and max(o) < 1e7, (S, 2 * pi * math.sqrt(J1 * J2), o)


def t12(bad=False):
    """how warm an old one still is: dE = (3 pi/4) S r T^2 is spent by neutrinos (six states, T^5) and light (T^6.73)"""
    o = []; ok = True; K5 = 6 * 25.06; K7 = 2 * 537.6               # t02's own constants
    for i, l in enumerate(ELL):
        for bits in (FOOT[i], TOP):
            S = bits * LN2; r = wide(l, bits); A = 3 * pi / 4 * S; t = AGE * C / r
            T = (2 * A / (3 * K5 * t))**(1 / 3)                    # neutrinos alone, T in 1/r, t in r/c
            g = lambda u, y: [-(K5 * math.exp(5 * y[0]) + (0 if bad else K7) * math.exp(6.7321 * y[0])) / (2 * A) * math.exp(u - 2 * y[0])
                              * (1 if not bad else 100)]
            n = solve_ivp(g, (math.log(t) - 40, math.log(t)), [math.log(1e-2)], method="LSODA", rtol=1e-8).y[0, -1]
            ok &= near(math.exp(n), T, .05); o.append((bits, T * HCG / r, T * 2 * pi, 2 / (3 * pi * S) * HCG / r))
    return ok and all(x[2] < 1e-3 and x[3] < x[1] for x in o), o


def drain(l, S0, al, mG, kept="plane", bits_end=1.33 * N0):
    """how many e-folds of its hidden charge a hole sheds while it glows from the README's room down to S0"""
    o = 0.; K = 160; a, b = math.log(S0), math.log(bits_end * LN2); d = (b - a) / K
    for i in range(K):
        S = math.exp(a + (i + .5) * d); r = L5(l) * (2 * S / pi**2)**(1 / 3); mr = mG * r / HCG
        o += al * (r0al(l, S0) / r if kept == "bulk" else 1) * chi(mr) * S * d / (2 * pi * kinds(warmG(r)))      # (Q) room goes at watts/warmth = 2 pi kinds a beat
    return o


def r0al(l, S0): return L5(l) * (2 * S0 / pi**2)**(1 / 3)


CHI = {}


def chi(mr):
    """net carriers shed a beat for each unit of step/warmth, one charged half-turn kind (both hands, both signs)"""
    if not CHI:
        ws = np.linspace(.01, 3.2, 24); CHI["w"] = ws
        CHI["g"] = np.array([2 * share(.5, .5, w) + 4 * share(.5, 1.5, w) for w in ws])
    w = np.linspace(max(mr, .01), max(mr, .01) + 3., 200); g = np.interp(w, CHI["w"], CHI["g"], right=CHI["g"][-1])
    y = g * 2 * 2 / (4 * np.cosh(np.minimum(pi * w, 300))**2) * 2 * pi
    return float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(w)) / (2 * pi) / (2 * pi) * 2 * pi)


def t13(bad=False):
    """END: a grown hole keeps a charge with heavy carriers to the last. It can shed it only if the force is so feeble
    that the cold first hole never could (carrier above the step) and the warm one still does: a strip, 2e-26 to some 2e-21 (Q)"""
    o = []
    for i, l in enumerate(ELL):
        S = FOOT[i] * LN2; heavy = drain(l, S, AL, least(l, S, AL, "plane")[0]); strip = []
        for p in range(-30, -14):
            al = 10.**p; h = cold(l, S, al, "plane"); lo = h["step"]; want = .5 * math.log(S)
            f = lambda u: drain(l, S, al, math.exp(u)) - want
            if f(math.log(lo)) <= 0: continue
            hi = math.exp(brentq(f, math.log(lo), math.log(1e14), xtol=.01)); strip.append((p, lo, hi, h["q"], math.sqrt(al) * 1.22e19))
        o.append((heavy, strip))
    return all(x[0] < (1e-3 if not bad else -1) and x[1] and x[1][-1][0] < -15 for x in o), o


def t14(bad=False):
    """a smooth core made by law, f = 1 - m x^2/(x^4 + m a): coldest at m = 4a, x^2 = 2a; the law's length for our room"""
    a = 1.; m = 4 * a if not bad else 5 * a; x2 = np.roots([1, -m, m * a])
    o = [wide(l, f) / math.sqrt(2) / L5(l) for l, f in zip(ELL, FOOT)]
    return abs(x2[0] - x2[1]) < 1e-6 and near(x2[0].real, 2 * a, 1e-6), (o, [f / N0 for f in FOOT])


def t15(bad=False):
    """charge that is kept only by winding or by a counting rule: the field of a broken force is gone after 1/m, so m has
    to be under 1.5e-33 eV, and the count N above the charge; a global monopole only scales the warmth, no stop"""
    m = HB / AGE / EV; e = .1; f = lambda x: 1 - e - 1 / x**2; r = 1 / math.sqrt(1 - e)
    T = (f(r + 1e-6) - f(r - 1e-6)) / 2e-6 / (4 * pi); q = [cold(l, S * LN2, 1., "bulk")["q"] for l, S in zip(ELL, FOOT)]
    return 1e-33 < m < 2e-33 and near(T, (1 - e) / (2 * pi * r) * (1 if not bad else 1.1), 1e-5) and q[0] > 1e6, (m, T, q)


def t16(bad=False):
    """wider than l: room over 7e51; 2e60 bits, 1e23 times the README's and more: old, but far too roomy"""
    o = [pi * l * l / LP2 / LN2 * (1 if not bad else 1e-30) for l in ELL]; return all(x > 1e50 for x in o), o


def t17(bad=False):
    """long ones: one round hole has more room than a string longer than 5.3 widths: it breaks up; the drops are bare"""
    L = (4 / pi**2) * (3 * pi / 4)**3; S = lambda z: pi * z; R = lambda z: pi**2 / 2 * (4 * z / (3 * pi))**1.5
    return near(S(L), R(L) * (1 if not bad else 1.1), 1e-9) and R(2 * L) > S(2 * L), L


def t18(bad=False):
    """off our plane in an evenly bent bulk: it falls away and ages only (pi/2) l/c, however long we wait: old, but gone"""
    o = []
    for l, f in zip(ELL, FOOT):
        tau = quad(lambda u: 1 / (1 + u * u), 0, math.inf)[0] * l / C * (1 if not bad else 1e6)
        o.append((tau, life(l, wide(l, f), only=5 * PB), kinds(1.) / (5 * PB), math.log(AGE / life(l, wide(l, TOP), only=5 * PB))))
    return all(a < b for a, b, _, _ in o) and near(o[0][0], pi / 2 * ELL[0] / C, 1e-6), o


def t19(bad=False):
    """inside the densest matter (7e17 kg/m^3): food pi r^2 rho c^3 meets the glow at one width, and the balance tips"""
    rho = 7e17; k = kinds(.07); r = (k * HB / (pi * rho * C))**.25; d = lambda x: pi * x * x * rho * C**3 - k * HB * C * C / x**2
    return d(1.1 * r) > 0 > d(.9 * r) * (1 if not bad else -1), (r, [nats(l, r) / LN2 for l in ELL], [life(l, r) for l in ELL])


def t20(bad=False):
    """made today: the best ray on a proton gives 7.5e5 GeV; the least hole asks 4.2e10; 1.7e9, our rooms 5e19 GeV"""
    e = math.sqrt(2 * .938 * 3e11) * (1 if not bad else 1e6); o = [(leasthole(l) / e, weight(l, wide(l, f)) / GEV / e) for l, f in zip(ELL, FOOT)]
    return all(a > 1e3 and b > 1e13 for a, b in o), (e, o)


def t21(bad=False):
    """glow slowed by memory (a guess; life times the room in nats): old from 7e22; 1.6e22 bits (record: the same)"""
    o = [math.exp(brentq(lambda u: life(l, wide(l, math.exp(u))) * (math.exp(u) * LN2)**(1 if not bad else .5) - AGE, math.log(1e10), math.log(1e35))) for l in ELL]
    return near(o[0], 7e22, .05) and near(o[1], 1.6e22, .05), o


def t22(bad=False):
    """counts: weight of the cold first holes, and how many would pass if they were all of the dark matter"""
    o = []; planecold()
    for l, f in zip(ELL, FOOT):
        r = wide(l, f); Mb = 2 * weight(l, r) / C**2; h = cold(l, f * LN2, AL, "plane"); Mp = .75 * h["q"] * h["step"] * GEV / C**2
        for M, b in ((Mb, f), (Mp, f), (2 * weight(l, wide(l, TOP)) / C**2, TOP)):
            d = RHO * GEV / C**2 * 1e6; F = d * 2.3e5 / M; aq2 = b * LN2 / (KR["S"] * pi)
            # passing a m^2 a year; share allowed by the magnet search; push/pull between two; years of a swing of the swarm
            o.append((M, F * YR, 1.4e-12 * 4 * pi / F * (1 if not bad else 1e-9), aq2 * HC / (GN * M * M), M / math.sqrt(4 * pi * aq2 * HC * d) / YR))
    return all(1e-3 < x[2] for x in o) and all(x[3] > 1e6 and x[4] < 1e8 for x in o), o


def t23(bad=False):
    """one of our magnetic lines alone, cold on a thin plane: room 21 bits, not 104"""
    k = planecold(); S = k["S"] * pi * ALM / LN2 * (1 if not bad else 5); return 20 < S < 23, S


NOHOLE = {"BH-L03", "BH-L09", "BH-L10", "BH-L11"}


def t24(bad=False):
    """the record's 76 formulas (59 + 21 rows with f, less 4 that are no hole) stand each under one type of TYPES-1104.tsv"""
    T = list(csv.DictReader(open(os.path.join(D68, "TYPES-1104.tsv")), delimiter="\t")); got = [x for t in T for x in t["record rows"].split() if x != "-"]
    if bad: got = got[1:]
    every, want = set(), set()
    for fn in ("BLACK-736.tsv", "WHITE-736.tsv"):
        for w in csv.DictReader(open(os.path.join(D68, fn)), delimiter="\t"):
            f = w["f"].strip() not in ("", "-", "none"); want |= {w["id"]} if f else set()
            if f or fn[0] == "B" and w["id"][3] in "TL": every.add(w["id"])
    return len(want) == 80 and len(want - NOHOLE) == 76 and sorted(got) == sorted(every), (len(T), len(want - NOHOLE), len(every), sorted(every ^ set(got)))


CHECKS = [globals()['t%02d' % i] for i in range(1, 25)]
def run(c, bad=False):
    try: ok, v = c(bad)
    except (ValueError, ZeroDivisionError, FileNotFoundError) as e: ok, v = False, repr(e)
    return bool(ok), v


if __name__ == "__main__":
    a = sys.argv[1:]; show = "--show" in a; names = [x for x in a if x[0] == "t"]
    cs = [c for c in CHECKS if not names or c.__name__ in names]; both = "--mutants" not in a and "--selftest" not in a; rc = 0
    if both or "--selftest" in a:
        n = 0
        for c in cs:
            ok, v = run(c); n += ok; print(("pass " if ok else "FAIL ") + c.__name__, " ".join(c.__doc__.split()))
            if show or not ok: print("     ", v)
        print("%d of %d checks pass" % (n, len(cs))); rc |= n != len(cs)
    if both or "--mutants" in a:
        n = 0
        for c in cs: ok, _ = run(c, True); n += not ok; print(("NOT CAUGHT " if ok else "caught ") + c.__name__)
        print("%d of %d broken copies caught" % (n, len(cs))); rc |= n != len(cs)
    sys.exit(rc)
