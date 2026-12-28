#!/usr/bin/env python3
"""ell_sky_890.py -- what the sky and its beginning say of l, the bulk's bending length (item 890, brief ELL-SKY-890).

Own code, stdlib only.  Laws: the record's plane (H l/c)^2 = (1 + x)^2 - 1 + C/a^4, x = heat over push, push
sigma = 3c^4/(4 pi G l^2) (BIRTH-730, H1); heat shed into the bulk by hep-th/0206146, eqs. 18 to 25 (READ); walls in our
sky by 2609.25950, eq. B2 and tables IV, V (READ); the light field's height by LIGHTLAW-665; the step by STEP-662.

  y1  exact      heat at which it equals the push; the most our plane is trusted with; age then
  y2  computed   which l would touch the first elements, and everything later: far outside the window
  y3  computed   dark matter left over by simple dying out: how much more of it our growth leaves
  y4  computed   the heat a hot plane sheds: worked from the start, no l in it, only heat over push
  y5  computed   pitch of waves as long as the sky at the turn of its growth; slope by growth alone
  y6  computed   loudness allowed, and what LISA needs; the shortest waves: no l in them
  y7  computed   walls behind the pulsars' hum: their push, and which l has a heavy field of that size
  y8  computed   dark energy: the step (l by the ninth power) and what new data change
  y9  computed   dark energy as a swinging angle: the height asked by the new fits, and l at most for each count of
  copies
  y10 computed   seen waves of early fast growth would need a tiny l; so would plain heavy parents
  y11 computed   dark matter: old holes, the locked tide
  y12 computed   two planes side by side: sorting, heat, time together, and their errors
  y13 computed   the table at 1 nm, 0.03, 1, 10 um
  y14 computed   how often two of the ranges would touch by chance

python3 ell_sky_890.py [--selftest | --mutants | --tsv FILE | --table]
"""
import math
import sys

G, C, HB, KB = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23
GEV = 1.602176634e-10
HC = HB * C                                             # J m
HCG = HC / GEV                                          # GeV m
LP = math.sqrt(HB * G / C ** 3)
FOOT, TOP = 0.667e-9, 10.607e-6
GS = 106.75
G0S = 3.909
T0 = 2.7255 * KB / GEV                                  # GeV
MPR = 2.435e18                                          # GeV, reduced
RHO = 5.25e-10                                          # J/m3, dark energy as the record has it
MUT = {}


def m(name, a, b):
    return b if MUT.get(name) else a


# ---------------------------------------------------------------- the plane
def push(ell):                                          # J/m3
    return 3 * C ** 4 / (4 * math.pi * G * ell ** m("push", 2, 1.9))


def rho(T, g=GS):                                       # J/m3 at T in GeV
    return math.pi ** 2 / 30 * g * T ** 4 * GEV / HCG ** 3


def heat(x, ell, g=GS):                                 # GeV: heat with rho = x push
    return (x * push(ell) * HCG ** 3 / GEV / (math.pi ** 2 / 30 * g)) ** 0.25


def pixel(ell):                                         # GeV: the bulk's own pixel, as an energy
    return HCG / (LP ** 2 * ell) ** (1 / 3)


def most(ell, limit=0.107):                             # GeV: hottest the record trusts: 730's exit at this limit
    return heat(1 / (2 * share_of(limit)), ell)


def Hl(x):
    return math.sqrt((1 + x) ** 2 - 1)


def age(x, ell):                                        # s, from the start, heat only, no weight in the bulk
    return ell / C / 4 * (Hl(x) / x - m("age", 1, 0))


def ell_of_heat(x, T, g=GS):                            # l at which heat T has rho = x push
    T = T * m("late", 1, 10)
    return math.sqrt(x * 3 * C ** 4 / (4 * math.pi * G * rho(T, g)))


# ---------------------------------------------------------------- dying out of a heavy thing
def left_over(mass, ell, sv=2.2e-26):
    """pieces left for each bit of heat; mass GeV, sv cm3/s; ell None is plain growth"""
    s2 = sv * 1e-6 / C / HCG ** 2                       # GeV^-2
    y, u = None, math.log(8.0)
    h = 0.004
    while u < math.log(3e4):
        z = math.exp(u)
        T = mass / z
        H = math.sqrt(math.pi ** 2 * GS / 90) * T ** 2 / MPR
        if ell:
            H *= math.sqrt(1 + m("half", 0.5, 5.0) * rho(T) / push(ell))
        s = 2 * math.pi ** 2 / 45 * GS * T ** 3
        eq = 2 * (mass * T / 2 / math.pi) ** 1.5 * math.exp(-z) / s
        if y is None:
            y = eq
        lam = h * s * s2 / H
        y = (-1 + math.sqrt(1 + 4 * lam * (y + lam * eq * eq))) / (2 * lam)
        u += h
    return y


# ---------------------------------------------------------------- heat shed into the bulk
def zeta(s):
    n = 60
    return sum(k ** -s for k in range(1, n)) + n ** (1 - s) / (s - 1) + 0.5 * n ** -s + s * n ** (-s - 1) / 12


def alpha():
    gs, gf, gv = 4, 90, 24
    gh = 2 / 3 * gs + 4 * gv + (1 - 2 ** -3.5) * (1 - 2 ** -2.5) * gf
    return 212625 / (64 * math.pi ** 7) * zeta(4.5) * zeta(3.5) * gh / GS ** 2, gh


def shed(x0, al, start=0.0):
    """share of the bulk's weight over the heat, late, from heat x0 over push; straight inward"""
    x, a4c, n, h = x0, start, 0.0, 0.002                # a4c = C/a^4 in units of the bend

    def f(x, w):
        H = math.sqrt(max(2 * x + x * x + w, 1e-300))
        return -4 * x - al * x * x / H, -4 * w + 2 * al * x * x * (1 + x - H) / H
    while x > 1e-6:
        k1 = f(x, a4c)
        k2 = f(x + h / 2 * k1[0], a4c + h / 2 * k1[1])
        k3 = f(x + h / 2 * k2[0], a4c + h / 2 * k2[1])
        k4 = f(x + h * k3[0], a4c + h * k3[1])
        x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        a4c += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        n += h
    return a4c / (2 * x)


def kinds(share, g=GS):                                 # share at heat with g kinds -> kinds of neutrino later
    return share * (10.75 / g) ** (1 / 3) * 10.75 / (2 * 7 / 8) * m("kinds", 1, 3)


def share_of(k, g=GS):
    return k / kinds(1.0, g)


# ---------------------------------------------------------------- waves
def pitch(x, ell, T=None):                              # Hz today, of a wave whose length over 2 pi is c/H
    T = T or heat(x, ell)
    return T0 / T * (G0S / GS) ** (1 / 3) * Hl(x) * C / ell / (2 * math.pi)


XT = math.sqrt(2) - 1                                   # H = c/l


def slope(w):                                           # of the loudness of waves let in while pressure = w rho
    return 2 * (3 * w - 1) / (3 * w + 1)


def loud(k):                                            # Omega h^2 of k kinds
    return 5.6e-6 * k


# ---------------------------------------------------------------- walls behind the hum
def wall(T, al, g=17.25, A=0.8):                        # GeV^3, 2609.25950 (B2)
    return math.sqrt(math.pi ** 2 * g / 40 / A ** 2) * al * MPR * T ** m("vol", 2, 3)


def heavy(ell):                                         # GeV, the heavy field at strength one (659): M^4 = push/2
    return (push(ell) / 2 * HCG ** 3 / GEV) ** 0.25


def ell_of_heavy(M):
    return TOP * (heavy(TOP) / M) ** 2


# ---------------------------------------------------------------- dark energy
def ell_c4(c4, r=RHO):
    return (c4 * HC / (16 * math.pi ** 2 * r)) ** 0.25


def ell_step(c, r=RHO):                                 # step = c * thickness/l; thickness = hbar c / heavy
    def f(q):
        ell = 10 ** q
        return 16 * math.pi ** 2 * r * ell ** 4 / HC - c * HCG / heavy(ell) / ell
    lo, hi = -12.0, -3.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return 10 ** lo * m("ninth", 1, 1.2)


OM = 0.31


def roll(f_, th, v0, n=260):
    """a cosine field, V = v0 (1 - cos th), at rest at first; units H0 = 1, reduced Planck = 1; H today, w today"""
    a0 = math.log(1 / 40.0)
    h = -a0 / n
    y, p = th, 0.0                                      # angle, d angle/d ln a

    def rhs(u, y, p):
        a = math.exp(u)
        rm, V = 3 * OM * a ** -3, v0 * (1 - math.cos(y))
        H2 = (rm + V) / 3 / (1 - (f_ * p) ** 2 / 6)
        dH = -(rm + H2 * (f_ * p) ** 2) / 2 / H2
        return p, -(3 + dH) * p - v0 * math.sin(y) / f_ ** 2 / H2, H2, V
    for i in range(n):
        u = a0 + i * h
        k1 = rhs(u, y, p)
        k2 = rhs(u + h / 2, y + h / 2 * k1[0], p + h / 2 * k1[1])
        k3 = rhs(u + h / 2, y + h / 2 * k2[0], p + h / 2 * k2[1])
        k4 = rhs(u + h, y + h * k3[0], p + h * k3[1])
        y += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        p += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    _, _, H2, V = rhs(0.0, y, p)
    K = H2 * (f_ * p) ** 2 / 2
    return H2, (K - V) / (K + V), y, (K + V)


def cosine(f_, w):
    """the height that fits: highest V over dark energy today, and the angles, for w today"""
    def fit(th):
        lo, hi = 0.05, 400.0
        for _ in range(34):
            mid = math.sqrt(lo * hi)
            try:
                big = roll(f_, th, mid)[0] > 1
            except (ValueError, ZeroDivisionError, OverflowError):
                big = True
            lo, hi = (lo, mid) if big else (mid, hi)
        return lo
    d, last = 1e-4, None
    while d < 3:                                        # from the top of the hill down until w is passed
        th = math.pi - d
        v = fit(th)
        if roll(f_, th, v)[1] > w:
            break
        last, d = d, d * 1.5
    lo, hi = last or d / 1.5, d
    for _ in range(14):
        mid = math.sqrt(lo * hi)
        v = fit(math.pi - mid)
        lo, hi = (lo, mid) if roll(f_, math.pi - mid, v)[1] > w else (mid, hi)
    v = fit(math.pi - lo)
    _, w0, y, de = roll(f_, math.pi - lo, v)
    mass = math.sqrt(v) / f_ * 67.4e3 / 3.0857e22 * HB / GEV * 1e9
    return {"top": m("low", 2, 40) * v / de, "start": math.pi - lo, "now": y, "w": w0, "mass": mass}


HEIGHT = {5: 0.099, 6: 0.016, 7: 0.0045, 8: 0.0017}     # LIGHTLAW-665, 3: the most left over


# ---------------------------------------------------------------- waves of early fast growth
def lift(z):                                            # hep-th/0006007: what a plane does to them, z = H l/c
    q = math.sqrt(1 + z * z)
    big = m("lift", 1.5, 1e-9)
    return 1 / (q - z * z * math.asinh(1 / z)) if z < 10 else big * z


def early(r, ell):
    """heat-energy (GeV, fourth root) of fast growth that gives waves r"""
    goal = r * 2.1e-9
    lo, hi = -10.0, 19.0                                # log10 of H in GeV
    for _ in range(100):
        mid = (lo + hi) / 2
        H = 10 ** mid
        v = 2 / math.pi ** 2 * (H / MPR) ** 2 * lift(H * ell / HCG)
        lo, hi = (mid, hi) if v < goal else (lo, mid)
    z = 10 ** lo * ell / HCG
    x = math.sqrt(1 + z * z) - 1 if z > 1e-7 else z * z / 2
    return (x * push(ell) * HCG ** 3 / GEV) ** 0.25


def ell_early(r):                                       # l at which that energy just is the most, in pushes
    z = Hl(1 / (2 * share_of(0.107)))
    H = MPR * math.sqrt(r * 2.1e-9 * math.pi ** 2 / 2 / lift(z))
    return z * HCG / H


def ell_known(T, times):                                # l at which T is `times` push^(1/4)
    return FOOT * ((push(FOOT) * HCG ** 3 / GEV) ** 0.25 * times / T) ** 2


def ell_sky(T):                                         # l at which a sky so hot is as narrow as its heat's own wave
    return (HCG / T) ** 3 / LP ** 2 / (math.pi ** 2 / 30 * GS * 4 * math.pi / 3)


def ell_pixel(M):                                       # l whose pixel is M GeV
    return (HCG / M) ** 3 / LP ** 2


# ---------------------------------------------------------------- dark matter
def ell_hole(W, share):                                 # W in g; W = share c^2 l/G
    return G * W * 1e-3 / C ** 2 / share * m("g5", 1, 2)


def hole(ell, share=0.2):                               # g
    return share * C ** 2 * ell / G * 1e3


def tide_heat(ell):                                     # CHECK-FIELD-855: 38; 1.4 GeV, as l^(-1/3)
    return 38.0 * (ell / FOOT) ** (-1 / 3)


# ---------------------------------------------------------------- two planes
# SORTING-884, its tsv (b8), computed there, came out again in CHECK-HAND-884 (c4): count over what is asked
SORT = {3.7: ((FOOT, 1.15e3), (2.46e-8, None), (4.53e-6, 1.0), (TOP, 0.457)), 1.2: ((FOOT, 2.21e3), (TOP, 1.44))}
STAR = {1.2: ((17000 / 2220, 150 / 2220), (37 / 1.4, 0.06 / 1.4))}       # CHECK-HAND-884, 3: hands five times up, down


def count(ell, gap=3.7):
    p = [q for q in SORT[gap] if q[1]]
    q = [(math.log(a), math.log(b)) for a, b in p]
    x = math.log(ell)
    i = 0 if len(q) == 2 or x < q[1][0] else 1
    return math.exp(q[i][1] + (q[i + 1][1] - q[i][1]) / (q[i + 1][0] - q[i][0]) * (x - q[i][0]))


def ell_count(need, gap=3.7):
    lo, hi = math.log(1e-13), math.log(1e-2)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if count(math.exp(mid), gap) > need else (lo, mid)
    return math.exp(lo)


def bill():                                             # an equally warm twin, all of it still weighing: kinds
    return kinds(m("bill", 1.0, 0.5), GS)


def beside(ell):                                        # s together, each with a gravity of its own: TWINS-889, 4
    return m("beside", 4.01e-20, 4.01e-17) * (ell / FOOT)


def warming(limit):                                     # how many times more disorder cures it
    return (bill() / limit) ** 0.75


def flung(limit):                                       # 889's unfinished sum: kinds = 2.86/(gamma - 1)
    return 1 + 2.86 / limit


def chance(spans, n=90):
    """how often two ranges as wide as these would touch if each lay anywhere in the window (by powers of ten)"""
    a, b = math.log10(FOOT), math.log10(TOP)
    w = sum(math.log10(q[1] / q[0]) for q in spans) / 2
    mids = [a + (b - a) * (i + 0.5) / n for i in range(n)]
    return sum(1 for x in mids for y in mids if abs(x - y) <= w) / n ** 2


# ---------------------------------------------------------------- everything
CACHE = {}


def compute():
    if CACHE and not MUT:
        return CACHE
    o = {}
    ends = (FOOT, TOP)
    o["heat1"] = [heat(1, e) / 1e3 for e in ends]                                # TeV
    o["pixel"] = [pixel(e) / 1e3 for e in ends]
    o["most"] = [most(e) / 1e3 for e in ends]
    o["xmost"] = 1 / (2 * share_of(0.107))
    o["age1"] = [age(1, e) for e in ends]
    k = 7 / 4 / 10.75                                                             # one kind, of all heat at 1 MeV
    o["elements"] = ell_of_heat(2 * 0.107 * k, 1e-3, 10.75)
    o["sig_el"] = (push(o["elements"]) * HCG ** 3 / GEV) ** 0.25 * 1e3            # MeV
    o["weak"] = ell_of_heat(0.02, 160.0)                                          # one in 100 of growth at 160 GeV
    o["left"] = {(M, e): left_over(M, e) / left_over(M, None) - 1
                 for M in (1e4, 1.3e5) for e in (1e-6, TOP)}
    al, gh = alpha()
    o["al"], o["gh"] = al, gh
    o["shed"] = {x: kinds(shed(x, al)) for x in (0.01, 0.1, 1, 13.4, 1000)}
    o["late"] = 0.0044 * 10.75 / 1.75                                             # LITERATURE-730's 0.0044
    o["pitch"] = {e: pitch(XT, e) for e in (FOOT, 1e-9, 1e-8, 3e-8, 1e-7, 1e-6, 1e-5, TOP)}
    o["last"] = [pitch(o["xmost"], e) for e in ends]
    o["slope"] = slope(m("w", 5 / 3, 1.0))
    o["ell_hum"] = FOOT * (pitch(XT, FOOT) / 5e-9) ** 2                            # 5 nHz
    o["ell_ground"] = FOOT * (pitch(XT, FOOT) / 25) ** 2
    o["cap"] = loud(0.107)
    o["need"] = math.sqrt(2e-13 / (1.6e-5 * (100 / GS) ** (1 / 3) * 0.1))         # share times size, CHASE-646's 2e-13
    o["short"] = T0 * (G0S / GS) ** (1 / 3) / HCG * C / (2 * math.pi)              # Hz: wave a pixel long at that heat
    fits = [(0.128, 0.147), (0.185, 0.160), (0.116, 0.133), (0.205, 0.104), (0.182, 0.178)]
    o["wall"] = sorted(wall(T, a) ** (1 / 3) / 1e3 for T, a in fits)              # TeV
    o["heavy"] = [heavy(e) / 1e3 for e in ends]
    mid = o["wall"][2] * 1e3
    o["ell_wall"] = [ell_of_heavy(mid / c ** (1 / 3)) for c in (0.1, 1, 10)]
    o["c4"] = [ell_c4(31 / 2560)]
    o["step"] = {c: ell_step(c) for c in (1, 3, 10, 30)}
    low = RHO * (1 - 0.067)
    o["drift"] = [ell_step(10, low) / ell_step(10) - 1, ell_c4(0.01, low) / ell_c4(0.01) - 1]
    o["cos"] = {(f_, w): cosine(f_, w) for f_, w in ((1.0, -0.865), (3.0, -0.865), (0.5, -0.80))}
    tops = [v["top"] for v in o["cos"].values()]
    o["copies"] = {n: [ell_c4(d, RHO * max(tops)), ell_c4(d, RHO * min(tops)), ell_c4(d)] for n, d in HEIGHT.items()}
    o["early"] = [early(0.033, e) for e in ends]
    o["seen"] = [ell_early(r) for r in (0.033, 0.001)]
    o["parent"] = [ell_sky(3e9), ell_known(3e9, 34), ell_known(3e9, 3)]          # CHASE-646: at most 3 to 34
    o["models"] = [ell_pixel(M) for M in (1e8, 1e15)]                             # 2101.08882, abstract
    o["hole"] = [ell_hole(W, 0.215) for W in (1e22, 1e23, 2e23)]                  # CHECK-OLDHOLES-887, 1
    o["tide"] = [tide_heat(e) for e in ends]
    o["bill"], o["cure"] = bill(), [warming(k_) for k_ in (0.12, 0.107, 0.088)]
    o["sort"] = [ell_count(1), ell_count(1, 1.2)]
    s = STAR[1.2]
    # the hands' own error, carried at the end of l where it counts
    o["sorterr"] = [ell_count(1 / s[1][0]), ell_count(1 / s[0][1])]
    o["mend"] = [ell_count(w) for w in o["cure"]] + [ell_count(o["cure"][1], 1.2)]
    o["menderr"] = [ell_count(o["cure"][1] / s[0][1]), ell_count(o["cure"][1] / s[0][0])]
    lo, hi = [o["ell_wall"][0], o["step"][1]], [o["ell_wall"][2], o["step"][30]]
    o["meet"] = chance([(lo[0], hi[0]), (lo[1], hi[1])])
    o["beside"] = [beside(e) for e in ends]
    o["time"] = [FOOT * t / beside(FOOT) for t in (3e-14, 1.4e-11)]               # asked, CHECK-HAND-884, 1
    o["cool"] = 2.46e-8
    o["flung"] = [flung(0.107), flung(0.088)]
    if not MUT:
        CACHE.update(o)
    return o


def near(a, b, t=0.03):
    return abs(a / b - 1) < t


def checks(o):
    r = []
    r.append(("y1", "exact", "heat = push at %.0f; %.2f TeV; most %.0f; %.2f TeV, %.1f pushes; pixel %.1e; %.1e TeV; "
        "age %.1e; %.1e s"
              % (*o["heat1"], *o["most"], o["xmost"], *o["pixel"], *o["age1"]),
              near(o["heat1"][0], 546) and near(o["heat1"][1], 4.33) and near(o["most"][0], 1040)
              and near(o["most"][1], 8.3) and near(o["xmost"], 13.4, 0.02)
              and near(o["age1"][1], 0.18301 * TOP / C, 1e-3)))
    r.append(("y2", "computed", "first elements feel l only from %.1e m up (push^(1/4) %.2f MeV); 160 GeV from %.1e m"
              % (o["elements"], o["sig_el"], o["weak"]),
              3e7 < o["elements"] < 5e8 and 1 < o["sig_el"] < 6 and 5e-4 < o["weak"] < 5e-3))
    q = o["left"]
    r.append(("y3", "computed", "left over: 10 TeV +%.1e at the top; 130 TeV +%.3f at the top, +%.1e at 1 um"
              % (q[(1e4, TOP)], q[(1.3e5, TOP)], q[(1.3e5, 1e-6)]),
              q[(1e4, TOP)] < 1e-4 and 0.02 < q[(1.3e5, TOP)] < 0.08 and q[(1.3e5, 1e-6)] < 0.01))
    s = o["shed"]
    r.append(("y4", "computed", "alpha %.4f (print 0.019), g-hat %.2f (166.21); kinds %.1e, %.1e, %.4f, %.4f, %.4f from "
              "heat 0.01, 0.1, 1, 13.4, 1000 pushes; print's late part %.3f"
              % (o["al"], o["gh"], s[0.01], s[0.1], s[1], s[13.4], s[1000], o["late"]),
              near(o["al"], 0.019, 0.03) and near(o["gh"], 166.21, 1e-3) and s[0.01] < s[0.1] < s[1] < s[13.4]
              and near(s[1000], kinds(o["al"] / 4), 0.12) and s[1000] < 0.02))
    p = o["pitch"]
    r.append(("y5", "computed", "pitch %.1f mHz at the foot, %.0f at 10 nm, %.1f at 0.1, %.2f at 1, %.2f at 10 um, "
        "%.2f at "
              "the top; last %.3f; %.5f Hz; slope %.3f; hum would be %.1e m, ground %.1e m"
              % (1e3 * p[FOOT], 1e3 * p[1e-8], 1e3 * p[1e-7], 1e3 * p[1e-6], 1e3 * p[1e-5], 1e3 * p[TOP], *o["last"],
                 o["slope"], o["ell_hum"], o["ell_ground"]),
              near(2 * math.pi * p[FOOT], 0.078, 0.05) and near(2 * math.pi * p[TOP], 0.62e-3, 0.05) and
                  near(o["slope"], 4 / 3, 1e-9)
              and o["ell_hum"] > 1e3 and o["ell_ground"] < 1e-13 and near(2 * math.pi * o["last"][0], 0.483, 0.03)))
    r.append(("y6", "computed", "loudest %.1e; share times size over %.1e; shortest wave %.1e Hz at any l"
              % (o["cap"], o["need"], o["short"]), 5e-7 < o["cap"] < 7e-7 and 1e-4 < o["need"] < 5e-3
              and 1e10 < o["short"] < 3e10))
    r.append(("y7", "computed", "walls behind the hum: %.0f to %.0f TeV; our heavy field %.0f; %.1f TeV; so l %.4f, "
        "%.4f, "
              "%.4f um" % (o["wall"][0], o["wall"][-1], *o["heavy"], *(1e6 * v for v in o["ell_wall"])),
              200 < o["wall"][0] < o["wall"][-1] < 400 and near(o["heavy"][1], 8.89, 0.02)
              and o["ell_wall"][0] < o["ell_wall"][1] < o["ell_wall"][2]))
    t = o["step"]
    r.append(("y8", "computed", "the step: l %.1f, %.1f, %.1f, %.1f nm; 6.7 in 100 less dark energy moves l by %.3f, "
              "as a fourth root %.3f; crossing field %.2f um" % (*(1e9 * v for v in t.values()), *o["drift"],
                                                               1e6 * o["c4"][0]),
              near(t[1], 12e-9, 0.06) and near(t[30], 26e-9, 0.06) and near(o["c4"][0], 8.244e-6, 0.01)
              and near(o["drift"][0], 0.067 * 2 / 9, 0.08)))
    c = o["cos"]
    r.append(("y9", "computed", "; ".join("reach %.1f, w %.3f: top %.2f of today's, start %.2f, now %.2f rad, %.1e eV"
                                          % (k[0], v["w"], v["top"], v["start"], v["now"], v["mass"])
                                          for k, v in c.items()) + "; l at most " + ", ".join(
        "%d: %.1f to %.1f (%.1f)" % (n, *(1e6 * u for u in v)) for n, v in o["copies"].items()),
        all(near(v["w"], k[1], 0.01) and 1 < v["top"] < 12 for k, v in c.items())
        and near(o["copies"][5][2], 13.9e-6, 0.01) and near(o["copies"][6][2], 8.8e-6, 0.01)
        and all(v[0] <= v[1] < v[2] for v in o["copies"].values())))
    r.append(("y10", "computed", "fast growth with r 0.033: %.1e; %.1e GeV; our plane bears it only for l under %.1e "
        "m, r "
              "0.001 %.1e m; parents of 3e9 GeV: %.1e m by the sky's width, %.1e, %.1e by shed heat; models %.1e, %.1e m"
              % (*o["early"], *o["seen"], *o["parent"], *o["models"]),
              1e8 < o["early"][1] < o["early"][0] < 1e10 and all(1e-29 < v < 1e-26 for v in o["seen"])
              and o["parent"][0] < 2e-8 and o["parent"][1] < 1e-12 and o["models"][0] > 1e-3 > o["models"][1]))
    r.append(("y11", "computed", "holes of 1e22, 1e23, 2e23 g: l at most %.3f, %.2f, %.2f um; the tide's heat %.0f; "
        "%.1f GeV"
              % (*(1e6 * v for v in o["hole"]), *o["tide"]),
              near(o["hole"][1], 0.35e-6, 0.03) and near(o["hole"][2], 0.7e-6, 0.03) and near(o["tide"][1], 1.5, 0.05)))
    r.append(("y14", "computed", "the hum's walls and the step would touch by chance %.2f of the time" % o["meet"],
              0.2 < o["meet"] < 0.6))
    r.append(("y12", "computed", "twin's bill %.2f kinds; cure %.1f, %.1f, %.1f; sorting under %.1f; %.0f um (%.2g to "
        "%.2g);"
              " mended %.2f, %.2f, %.2f; %.2f um (%.2g to %.2g); flung %.0f, %.0f; time enough together only for l "
              "over %.1e, "
              "%.1e m"
              % (o["bill"], *o["cure"], *(1e6 * v for v in o["sort"]), 1e6 * o["sorterr"][1], 1e6 * o["sorterr"][0],
                 *(1e6 * v for v in o["mend"]), 1e6 * o["menderr"][0], 1e6 * o["menderr"][1], *o["flung"],
                 *o["time"]),
              near(o["bill"], 2.86, 0.01) and near(o["cure"][1], 11.75, 0.02) and near(o["sort"][0], 4.53e-6, 0.01)
                  and near(o["mend"][1], 0.229e-6, 0.15) and near(o["mend"][3], 0.9e-6, 0.35)
              and 3e-4 < o["time"][0] < 1e-3 and near(o["beside"][1], 6.38e-16, 0.02)
              and o["menderr"][0] < o["mend"][1] < o["menderr"][1]))
    return r


COLS = (1e-9, 3e-8, 1e-6, 1e-5)


def table():
    """y13: what l says back"""
    o, rows = compute(), []

    def add(name, unit, f, how):
        rows.append((name, unit, [f(e) for e in COLS], how))
    add("heat that equals our plane's push", "TeV", lambda e: heat(1, e) / 1e3, "exact, kinds recalled")
    add("most heat the record trusts", "TeV", lambda e: most(e) / 1e3, "computed on 0.107")
    add("age when heat falls under the push", "s", lambda e: age(1, e), "exact for heat alone")
    add("extra growth for the first elements", "of all", lambda e: rho(1e-3, 10.75) / push(e) / 2, "computed")
    add("extra growth when the hot rule stops, 130 GeV", "of all", lambda e: rho(130.0) / push(e) / 2, "computed")
    add("pitch of the sky's own wave at the turn (aH/2pi)", "mHz", lambda e: 1e3 * pitch(XT, e), "computed")
    add("pitch, whole wave one l long", "mHz", lambda e: 2e3 * math.pi * pitch(XT, e), "computed, as 646")
    add("pitch at the most heat", "mHz", lambda e: 1e3 * pitch(o["xmost"], e), "computed")
    add("least weight of holes that fell in at one push", "g", lambda e: hole(e, 0.215), "estimate, CHECK-OLDHOLES-887")
    add("pitch of the hum of their birth (aH/2pi)", "mHz", lambda e: 1e3 * pitch(1.0, e), "computed")
    add("least weight of holes that are all the dark matter", "g",
        lambda e: 6.1e15 * (e / FOOT) ** (math.log(4.8e13 / 6.1e15) / math.log(TOP / FOOT)), "OLDHOLES-887, between "
            "ends")
    add("count by hands beside c(n), over what is asked", "times", lambda e: count(e), "SORTING-884, between its values")
    add("the same after the warming that cures the heat", "times", lambda e: count(e) / o["cure"][1], "the same")
    add("time c(n) and we lie side by side, own gravities", "s", lambda e: beside(e), "TWINS-889, as l")
    add("heavy field at strength one", "TeV", lambda e: heavy(e) / 1e3, "computed")
    add("height the light field's copies must leave over", "", lambda e: 16 * math.pi ** 2 * RHO * e ** 4 / HC
        * o["cos"][(1.0, -0.865)]["top"], "computed, reach 1, w -0.865")
    return rows


def tsv(path):
    o = compute()
    out = ["what\tvalue\tunit\tlaw, power of l\tkind\thow sure\tleans on\tcheck"]

    def add(*a):
        out.append("\t".join(str(q) for q in a))
    um = 1e6
    add("first elements, extra heat under 0.107", "%.2g" % o["elements"], "m, at most", "heat/push ~ "
        "l^2", "B", "computed",
        "helium, deuterium; growth law", "y2")
    add("dark matter that died out, 130 TeV: more left at the largest l", "%.3f" % o["left"][(1.3e5, TOP)], "of all",
        "l^2", "I", "computed", "a heavy thing, its strength known", "y3")
    add("shed heat, straight inward, hot start", "%.4f" % o["shed"][1000], "kinds", "none", "none", "computed on READ "
        "law",
        "particles known", "y4")
    add("hottest start by the extra heat (646)", "3 to 34", "push^(1/4)", "heat ~ l^(-1/2)", "B with a heat known",
        "READ, 646", "0.107", "-")
    for e in (FOOT, 1e-9, 1e-8, 3e-8, 1e-7, 1e-6, 1e-5, TOP):
        add("pitch at l = %.4g um, the sky's own; one l long" % (e * um), "%.3g; %.3g"
            % (1e3 * o["pitch"][e], 2e3 * math.pi * o["pitch"][e]), "mHz", "l^(-1/2)", "I", "computed", "a source then",
            "y5")
    add("slope by growth alone, after a flat start", "%.4f" % o["slope"], "", "-", "D", "exact; cancelled, "
        "READ", "-", "y5")
    add("loudest that the extra heat allows", "%.2g" % o["cap"], "Omega h2", "none", "B", "computed", "0.107", "y6")
    add("shortest waves of the heat, today", "%.3g" % o["short"], "Hz", "none", "none", "computed", "-", "y6")
    add("the hum as our bend", "%.2g" % o["ell_hum"], "m", "l^(-1/2)", "D", "computed", "-", "y5")
    add("the hum as walls: push^(1/3)", "%.0f to %.0f" % (o["wall"][0], o["wall"][-1]), "TeV", "-", "I", "computed on "
        "READ",
        "pulsars", "y7")
    add("the hum as walls of our heavy field", "%.2g, %.2g, %.2g" % tuple(um * v for v in o["ell_wall"]), "um",
        "mass ~ l^(-1/2)", "I", "guess", "strength one; push of 0.1, 1, 10 mass^3", "y7")
    add("dark energy as the step, C = 1, 3, 10, 30", ", ".join("%.1f" % (1e9 * v) for v in o["step"].values()), "nm",
        "l^(-9/2)", "I", "computed; C put in", "strength one; dark energy", "y8")
    for n, v in o["copies"].items():
        add("dark energy as a swinging angle, %d copies" % n, "%.1f to %.1f; %.1f before" % tuple(um * q for q in v),
            "um, at most", "l^(-4)", "B with an if", "computed", "665's law; w today", "y9")
    for k, v in o["cos"].items():
        add("cosine field, reach %.1f, w %.3f" % (k[0], v["w"]), "%.2f; %.2f; %.2g" % (v["top"], v["now"], v["mass"]),
            "highest over today's; angle now; eV", "-", "-", "computed", "matter 0.31", "y9")
    add("waves of fast growth seen, r 0.033; 0.001", "%.1e; %.1e" % tuple(o["seen"]), "m, at most", "about l^(-1)",
        "I", "computed", "our plane there and trusted", "y10")
    add("plain heavy parents, 3e9 GeV: by the sky's width; by shed heat", "%.1e; %.1e" % tuple(o["parent"][:2]),
        "m, at most", "l^(-1/3); l^(-1/2)", "I", "estimate", "surplus made at home", "y10")
    add("old holes as all the dark matter, 1e23; 2e23 g at most", "%.2f; %.2f (0.05 to 11, CHECK-OLDHOLES-887)"
        % tuple(um * v for v in o["hole"][1:]), "um, at most", "l", "I", "estimate", "fell in; never past one "
            "push", "y11")
    add("side by side long enough, each its own gravity", "%.1e; %.1e" % tuple(o["time"]), "m, at least", "l", "D",
        "computed on TWINS-889", "a common hole; 3e-14; 1.4e-11 s asked", "y12")
    add("sorting by hands beside c(n)", "%.1f (%.2f to "
        "%.0f)" % (um * o["sort"][0], *(um * v for v in o["sorterr"][::-1])),
        "um, at most", "about l^(-0.9)", "I", "computed", "shut gap; two hands alike; a star's line", "y12")
    add("the same, heat cured by a later warming", "%.2f (%.3f to %.1f)" % (um * o["mend"][1],
        *(um * v for v in o["menderr"])), "um, at most", "the same", "I", "computed", "the same and 0.107", "y12")
    add("the same, limit 0.12; 0.088", "%.2f; %.2f" % (um * o["mend"][0], um * o["mend"][2]), "um", "the same", "I",
        "computed", "the same", "y12")
    add("the same, c(n) cooler", "%.3f" % (um * o["cool"]), "um, at most", "the same", "I", "SORTING-884", "the "
        "same", "-")
    add("ranges of the hum's walls and the step touch by chance", "%.2f" % o["meet"], "of the "
        "time", "-", "-", "computed", "-",
        "y14")
    for name, unit, v, how in table():
        add("at 1 nm, 0.03, 1, 10 um: " + name, "; ".join("%.3g" % q for q in v), unit, "-", "back", how, "-", "y13")
    for i, how, what in SOURCES:
        add("source " + i, what, "-", "-", "-", how, "-", "-")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    return len(out) - 1


SOURCES = (
    ("hep-th/0206146", "READ, pages", "heat shed into the bulk, eqs. 18 to 26"),
    ("hep-th/0511186", "READ, pages", "waves from before: growth and depth cancel, eq. 56, section VI"),
    ("2612.35388", "READ, pages", "extra heat, tables 4 to 11"),
    ("2609.25950", "READ, pages", "walls behind the pulsars' hum, eq. B2, table V"),
    ("2611.17725", "READ, pages", "cosine field against the data, 5.2 to 5.4, table III"),
    ("2611.40843", "READ, whole", "fields that never were under -1, table 1"),
    ("2611.37391", "extract", "no compelling case for a change, 27 November 2026"),
    ("doi 10.5281/zenodo.25521553", "extract", "five years of the survey: 2027"),
    ("2611.26305", "READ-A", "2.8 to 4.2 standard errors for a change"),
    ("2610.28739", "READ-A", "the hum comes down to pairs of holes"),
    ("2611.23371", "READ-A", "something new in the hum: 1.5, not 2.8"),
    ("2611.35404", "READ-A", "gamma-ray pulsars: under 3.72e-15"),
    ("2608.23477", "READ-A", "ground detectors: under 2.0e-9 at 25 Hz"),
    ("2607.13741", "READ-A", "gigahertz ideas: strain near 1e-30"),
    ("2608.07453", "READ-A", "next surveys: error under 0.03 kinds"),
    ("2603.22391", "READ-A", "oldest light 2.81 +- 0.12 kinds"),
    ("astro-ph/0208133", "READ-A", "first elements: bulk scale over 13 TeV"),
    ("2101.08882", "READ-A", "growth models on such a plane: bulk scale 1e5 to 1e12 TeV, l from 3 cm to 3e-23 m"))
MUTANTS = {"push": "y1", "age": "y1", "half": "y3", "kinds": "y4", "w": "y5", "bill": "y12", "low": "y9", "vol": "y7",
           "ninth": "y8", "lift": "y10", "g5": "y11", "late": "y2",
           "beside": "y12"}


def selftest():
    rows = checks(compute())
    t = table()
    rows.append(("y13", "computed", "table of %d rows; push heat %.0f to %.1f TeV" % (len(t), t[0][2][0], t[0][2][3]),
                 len(t) == 16 and all(len(q[2]) == 4 for q in t) and t[0][2][0] > t[0][2][3]
                 and abs(t[8][2][1] / 8.68e21 - 1) < 0.02))
    for a in rows:
        print("%-4s %-9s %-5s %s" % (a[0], a[1], "ok" if a[3] else "FAIL", a[2]))
    n = sum(1 for a in rows if a[3])
    print("%d of %d" % (n, len(rows)))
    return n == len(rows)


def mutants():
    caught = 0
    for name, row in MUTANTS.items():
        MUT.clear()
        MUT[name] = 1
        try:
            bad = [a[0] for a in checks(compute()) if not a[3]]
        except (ValueError, ZeroDivisionError, OverflowError) as err:
            bad = [row, repr(err)[:30]]
        MUT.clear()
        caught += row in bad
        print("%-6s breaks %-20s %s" % (name, ",".join(bad), "caught" if row in bad else "MISSED"))
    print("%d of %d" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--mutants" in a:
        sys.exit(0 if mutants() else 1)
    if "--tsv" in a:
        print(tsv(a[a.index("--tsv") + 1]))
    elif "--table" in a:
        for q in table():
            print("%-52s %-6s %s | %s" % (q[0], q[1], "  ".join("%9.3g" % v for v in q[2]), q[3]))
    else:
        sys.exit(0 if selftest() else 1)
