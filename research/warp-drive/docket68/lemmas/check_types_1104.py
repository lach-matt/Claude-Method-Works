#!/usr/bin/env python3.11
"""check_types_1104.py: the second reader's own sums on TYPES-1104 (which types of hole could be there, old).
Own code; nothing is taken from types_1104.py. Natural units: GeV and 1/GeV inside, m, s, kg, years outside.
Run: python3.11 -B check_types_1104.py [--selftest | --mutants] [--show] [c07 ...]   no argument: both.
Each cNN(bad) runs as it is and once with one thing broken; the broken copy has to fail.
Pairs: l = 0.667 nm, an example; 10.607 um. Amounts and conditions only.
"""
import csv, math, os, re, sys

pi, LN2 = math.pi, math.log(2)
HC = 1.973269804e-16                       # GeV m
GEV, C, MP = 1.602176634e-10, 2.99792458e8, 1.220890e19
KG = GEV / C**2
AL = 1 / 137.035999; LINE = 1 / (4 * AL)   # strength of light; of one magnetic line on one line
YR = 3.15576e7; AGE = 1.38e10 * YR * C / HC  # the sky's age, 1/GeV
ELL = (0.667e-9, 10.607e-6); FOOT = (3.3e14, 3.6e16); TOP = 1e26; N = 1.4e28
POLE = (5.17e7, 4.1e5)                     # GeV, the file's own line ends
HERE = os.path.dirname(os.path.abspath(__file__))
CASES = [(l, b) for l, f in zip(ELL, FOOT) for b in (f, TOP)]


def near(a, b, t): return abs(a - b) <= t * abs(b)
def G5(l): return l / HC / MP**2
def L5(l): return G5(l)**(1 / 3)
def width(l, S): return (2 * G5(l) * S / pi**2)**(1 / 3)         # round hole with room S (nats), 1/GeV
def room(l, r): return pi**2 * r**3 / (2 * G5(l))
def bare(l, r): return 3 * pi * r * r / (8 * G5(l))


# ---- glow: states on our plane by their share (own greybody numbers from memory, checked against 4 w^2 capture)
def kinds(T):
    f = 2.32e-3; v = 1.82e-3; out = 2 * v + 6 * f + 5 * 1.04e-3
    for m, d, g in ((5.1e-4, 4, f), (.106, 4, f), (1.78, 4, f), (.3, 36, f), (1.27, 12, f), (4.2, 12, f), (173, 12, f),
                    (.3, 16, v), (85, 9, v), (125, 1, 2.66e-3)):
        out += d * g / (1 + math.exp(min(60., (m - 4.5 * T) / (1.2 * T))))
    return out


def life(l, r, n=300):
    t = 0.
    for i in range(n):
        x = r * math.exp(-7 * (i + .5) / n); t += 2 * bare(l, x) * 7 / n * x * x / kinds(1 / (2 * pi * x))
    return t


# ---- the cold edge of a charge kept to our plane: one set of steps along the fifth way, one jump at the plane
def edge(k=0., h=2e-4):
    x = 1e-3; a = (4 * k * k - 1) / 3; b = 2 * k * k - a
    y = [1 + a * x * x / 2, a * x, x + b * x**3 / 6, 1 + b * x * x / 2]; I = x**3 / 3

    def d(y):
        A, p, R, q = y; m = 2 * p * q / (A * R)
        return p, A * (4 * k * k - (1 + p * p) / A**2 - m), q, R * (4 * k * k + (1 - q * q) / R**2 - m)

    def step(y, h):
        u = d(y); v = d([a + h / 2 * b for a, b in zip(y, u)]); w = d([a + h / 2 * b for a, b in zip(y, v)])
        z = d([a + h * b for a, b in zip(y, w)]); return [a + h / 6 * (e + 2 * f + 2 * g + i) for a, e, f, g, i in zip(y, u, v, w, z)]
    g = lambda y: y[1] / y[0] + y[3] / y[2] - 2 * k
    while True:
        z = step(y, h); J = I + h / 2 * (y[2]**2 + z[2]**2)
        if g(z) < 0:
            f = g(y) / (g(y) - g(z)); y = [a + f * (b - a) for a, b in zip(y, z)]; I += f * (J - I); break
        y, I, x = z, J, x + h
    Q = (y[3] / y[2] - y[1] / y[0]) * y[2]**4; X = Q**(1 / 3)     # a n^2 G5, from the jump
    return dict(S=2 * I / Q, L1=y[0] / X, L2=y[2] / X, h=y[3] / y[2] * X, R=y[2] * k)


E0 = edge()


def cold(l, S, a):
    """cold hole of room S on the plane: a q^2, charges q, edge width R, throat L, step (GeV), pull F, weight (estimate)"""
    z = S / (E0["S"] * pi); X = (z * G5(l))**(1 / 3); q = math.sqrt(z / a); R = E0["L2"] * X; st = a * q / R
    return dict(z=z, q=q, R=R, L=E0["L1"] * X, step=st, F=st / R, M=.75 * q * st, X=X)


def heavy(l, S, a, t=AGE):
    """least weight of a carrier that leaves nine tenths of the charge in for t"""
    h = cold(l, S, a); B = 100.
    for _ in range(40): B = max(1., math.log(max(3., h["F"]**2 / (4 * pi**3) * 4 * pi * h["R"]**3 / (2 * B) * t / (.1 * h["q"]))))
    m2 = h["F"] * B / pi - (B / (2 * pi * h["L"]))**2
    return (math.sqrt(m2) if h["F"] * h["L"]**2 > B / pi else h["step"]), B, h


# ---- checks
def c01(bad=False):
    """one line's cold hole on a plane: room 0.1381 pi a n^2 = 21.4 bits, not 104; wide holes: 1.000 pi a n^2"""
    s = E0["S"] * (1 if not bad else 2); big = edge(1.)["S"]; bits = s * pi * LINE / LN2
    n = [math.sqrt(b / bits) for b in FOOT + (TOP,)]
    return near(bits, 21.4, .01) and near(big, 1, 1e-3) and near(n[0], 3.9e6, .02) and near(n[1], 4.1e7, .02) and near(n[2], 2.2e12, .03), (bits, big, n)


def c02(bad=False):
    """bare: 1.5e39; 1.1e38 bits is the least old room (the page's text had 1.9e39; 1.4e38, its own script 1.5e39; 1.1e38)"""
    o = []
    for l, b in zip(ELL, FOOT):
        lo, hi = 1e-16 / HC, 1e-10 / HC
        for _ in range(45):
            m = math.sqrt(lo * hi)
            if life(l, m, 120) * (1 if not bad else 30) < AGE: lo = m
            else: hi = m
        o.append((room(l, lo) / LN2, bare(l, lo) * KG, life(l, width(l, b * LN2)) * HC / C, life(l, width(l, TOP * LN2)) * HC / C))
    return near(o[0][0], 1.45e39, .15) and near(o[1][0], 1.06e38, .15) and near(o[0][3], .16, .05) and near(o[1][3], 4.8, .05), o


PAGE = {(0, 0): (2.0e10, 5.6e9, 5.7e8, 1.5e7), (0, 1): (2.2e9, 6.3e8, 6.4e7, 1.8e6),
        (1, 0): (5.3e8, 1.5e8, 1.5e7, 3.9e5), (1, 1): (8.7e7, 2.5e7, 2.5e6, 7.1e4)}


def c03(bad=False):
    """the window on our plane, redone: all 16 numbers of part 4; ends of our lines 950; 3,200 and 110; 530 times too light"""
    o = {}; ok = True
    for i, l in enumerate(ELL):
        for j, b in enumerate((FOOT[i], TOP)):
            o[i, j] = [heavy(l, b * LN2, a, AGE if not bad else AGE * 1e-20)[0] for a in (1, AL, 1e-6, 1e-12)]
            ok &= all(near(x, y, .03) for x, y in zip(o[i, j], PAGE[i, j])); o[i, j].append(heavy(l, b * LN2, LINE)[0] / POLE[i])
    return ok and near(o[0, 0][4], 950, .02) and near(o[1, 0][4], 3200, .02) and near(o[1, 1][4], 530, .02), o


def c04(bad=False):
    """our own line ends: cold ones, far wider than l or so, old from 3.3e17; 5.2e21 kg on; the log is 145, not 170"""
    o = []
    for m in POLE:
        B = 100.
        for _ in range(30):
            r = math.sqrt(LINE) * MP * B / (pi * m * m); F = math.sqrt(LINE) * MP / r; q = r * MP / math.sqrt(LINE)
            B = math.log(F * F / (4 * pi**3) * 4 * pi * r**3 / 2 * AGE / (.1 * q)) * (1 if not bad else 2)
        o.append((B, r * MP * MP * KG, pi * LINE * q * q / LN2))
    return near(o[0][1], 3.3e17, .03) and near(o[1][1], 5.2e21, .03), o


def c05(bad=False):
    """near the cold state, charge on the plane: neutrinos T^4.74, light T^6.45 (the 5D charged hole: 5; 6.73)"""
    f = lambda c: (4 + 2 * c, 5 + 2 * math.sqrt(.25 + 2 * c * c)); c = E0["L1"] / E0["L2"] * (1 if not bad else 1.5)
    # how much colder than by T^5 one is today: (T r)^(3/2.74), T r from the page's 1.5; 0.3; 29; 3.3 keV
    cool = [(t * 1e-6 * cold(l, b * LN2, AL)["R"])**(3 / (2 + 2 * c) - 1) * t for (l, b), t in zip(CASES, (1.5, 29, .3, 3.3))]
    a, b = f(c), f(.5); return near(a[0], 4.74, .003) and near(a[1], 6.45, .003) and near(b[1], 6.732, 1e-3), (c, a, b, cool)


def c06(bad=False):
    """on the plane: the charge presses 2e8 to 2e14 times as hard as the plane's push, l/r; like holes push each other
    1.7e8 to 1.5e14 times harder than they pull; weight 4.9 times the bare one's (estimate)"""
    o = []
    for l, b in CASES:
        h = cold(l, b * LN2, AL); o.append((E0["h"] / h["X"] * l / HC / 3, h["z"] * MP**2 / h["M"]**2, h["M"] / bare(l, width(l, b * LN2)), h["M"] * KG))
    k = 1 if not bad else 1e3
    return near(o[0][0] * k, 1.3e12, .05) and near(o[2][0], 1.8e14, .05) and near(o[1][0], 2.0e8, .05) and near(o[0][1], 1.1e12, .05) and \
        near(o[2][1], 1.5e14, .05) and near(o[3][2], 4.9, .02), o


def pairs(l, b, f):
    """opposite cold holes, a share f of dark matter: when their pull beats the spreading, how far apart, when they meet"""
    h = cold(l, b * LN2, AL); gs = lambda T: 106.75 if T > .2 else 10.75 if T > 5e-4 else 3.4
    lo, hi = 1e-12, 1e12
    for _ in range(100):
        T = math.sqrt(lo * hi); rh = f * 4.37e-10 * 2 * pi**2 / 45 * gs(T) * T**3; H2 = 8 * pi / 3 * pi**2 / 30 * gs(T) * T**4 / MP**2
        if 2 * h["z"] * rh / h["M"]**2 > H2: lo = T
        else: hi = T
    x3 = h["M"] / rh; return T, x3**(1 / 3) * HC, x3 * h["M"]**2 / (16 * h["z"]**2) * HC / C / YR


def c07(bad=False):
    """opposite ones don't keep apart: at the small end, if they were all dark matter, each would have met its like within
    a year or so of the first heat; shares over some 2e-3; 1e-5 have met by now (round paths, hidden glow; estimate)"""
    o = []
    for l, b in CASES:
        lo, hi = 1e-12, 1.
        for _ in range(40):
            f = math.sqrt(lo * hi)
            if pairs(l, b, f)[2] * (1 if not bad else 1e-12) > 1.38e10: lo = f
            else: hi = f
        o.append((pairs(l, b, 1.), lo))
    return o[0][0][2] < 10 and o[2][0][2] < 1e-3 and 5e-4 < o[0][1] < 5e-3 and 2e-6 < o[2][1] < 5e-5 and o[1][1] > .3, o


def c08(bad=False):
    """charge by chance in the first heat (print's way, 1906.04858 p. 5), 5D spreading, hidden heat as warm as ours: born at
    its cold size a hole gets room for 4e8; 1e10 bits at the most; born wider, chance is enough at one corner only"""
    def got(l, r, a, m):
        T = (3 / (4 * pi * G5(l) * r) / (pi**2 / 30 * 106.75))**.25 * (1 if not bad else 1e4)
        n = .1827 * T**3 if T > m else 2 * (m * T / 2 / pi)**1.5 * math.exp(-m / T)
        return E0["S"] * pi * a * 2 * n * 4 * pi / 3 * r**3, T
    o = []
    for (l, b), top in zip(CASES, (3.3e-14, 3.3e-14, 3.4e-13, 3.4e-13)):
        r0 = width(l, b * LN2); best = (0,)
        for p in range(0, 25):
            m = heavy(l, b * LN2, 10.**-p)[0]
            for i in range(0, 61):
                r = r0 * (top / HC / r0)**(i / 60); best = max(best, (got(l, r, 10.**-p, m)[0] / (b * LN2), p, r * HC))
        o.append((got(l, r0, 1., 0.)[0] / LN2, got(l, r0, 1., 0.)[1], best))
    return near(o[0][0], 4e8, .05) and near(o[2][0], 1.4e10, .05) and 1 < o[0][2][0] < 10 and all(x[2][0] < .1 for x in o[1:]), o


def shed(mr, d=0., n=500):
    """one charged half-turn kind, weight mr/r, step d/r: (net carriers a beat, energy a beat), capture (p+w)^2 a hand"""
    N_ = P = 0.
    for i in range(n):
        p = (i + .5) * 5 / n; w = math.sqrt(p * p + mr * mr); g = (p + w)**2 * (p / w) * 5 / n / (2 * pi) * 2
        f = lambda e: 1 / (math.exp(min(700., 2 * pi * e)) + 1)
        N_ += g * (f(w - d) - f(w + d)); P += g * w * (f(w - d) + f(w + d))
    return N_, P


def c09(bad=False):
    """the 2 pi: a step d sheds d/(3 pi) = 0.106 d carriers a beat, and room goes at 2 pi P a beat (warmth 1/2 pi r). So charge goes as
    d ln q / d ln S = 0.106 a S / (2 pi P). The page's drain() leaves the 2 pi out: 6.3 times too quick"""
    n, P = shed(0., .01); k = n / .01; P4 = P / 4                  # P4: one state's watts, known 2.32e-3
    S, q, a = 1e6, 1e3, 1e-7; S1, q1 = S, q                         # stepped by hand over many beats
    for _ in range(2000):
        q1 -= shed(0., a * q1, 60)[0] * 10; S1 -= .27 / (1 / (2 * pi)) * 10      # carriers out; watts over warmth
    run = math.log(q / q1) / math.log(S / S1); law = k * a * S / (.27 * (2 * pi if not bad else 1))
    return near(k, 1 / (3 * pi), .01) and near(P4, 2.32e-3, .01) and near(run, law, .03), (k, P4, run, law)


TAB = {}


def drain(l, S0, a, m, two=2 * pi, K=90):
    o = 0.; d = math.log(1.33 * N * LN2 / S0) / K
    for i in range(K):
        S = S0 * math.exp((i + .5) * d); r = width(l, S); j = round(20 * math.log(max(m * r, 1e-3)))
        if j not in TAB: TAB[j] = shed(math.exp(j / 20), .003, 200)[0] / .003 if j < 60 else 0.
        o += a * TAB[j] * S * d / (two * kinds(1 / (2 * pi * r)))
    return o


def strip(l, b, two=2 * pi):
    out = []; S = b * LN2; w = .5 * math.log(S)
    for j in range(-112, -70):
        a = 10**(j / 4); h = cold(l, S, a)
        if drain(l, S, a, h["step"], two) < w: continue
        lo, hi = h["step"], h["step"] * 1e4
        for _ in range(22):
            m = math.sqrt(lo * hi)
            if drain(l, S, a, m, two) >= w: lo = m
            else: hi = m
        out.append((a, h["step"], lo, h["q"]))
    return out


def c10(bad=False):
    """the strip Y09, redone: a 2e-26 to 2e-21; 2e-23, carriers 2; 0.2 to some 700; 6 GeV, at the widest 5; 3 times wide, 5e17
    to 2e21 charges, rooms up to some 3e18 bits and no more; the first hole itself has to be born under some 16/a nats"""
    two = 2 * pi if not bad else 1; o = []
    for l, b in zip(ELL, FOOT):
        s = strip(l, b, two); o.append((s[0][0], s[-1][0], s[0][1], s[-1][2], s[-1][3], s[0][3], max(x[2] / x[1] for x in s), len(strip(l, 2e18, two)), len(strip(l, 1e19, two))))
    return 1e-26 < o[0][0] < 3e-26 and 1e-21 < o[0][1] < 4e-21 and 1e-23 < o[1][1] < 4e-23 and all(x[7] > 0 and x[8] == 0 for x in o), o


def c11(bad=False):
    """a cold hole on a plane weighs as q^(4/3), more than its pieces; but it breaks into small ones far too slowly: the
    exponent is 4 and more times what the age asks"""
    o = []
    for l, b in CASES:
        for a in (1., AL, 1e-6):
            m, B, h = heavy(l, b * LN2, a); best = 1e99
            for i in range(0, 200):
                q = 10**(i / 20)
                if q > h["q"] / 10: break
                M = max(3 * pi / 8 / L5(l) * (1 if not bad else .1), .75 * (a * q * q)**(2 / 3) / E0["L2"] / L5(l)); best = min(best, pi * M * M / (q * h["F"]))
            o.append(best / B)
    return min(o) > 4, o


def c12(bad=False):
    """lines: our galaxy's own field (3e-10 T, made anew in 1e15 s; rule READ 2007.03703 p. 8, 9) leaves them 4e-8; 3e-9 of dark
    matter at the small end, far under the 2 to 5 in 100 of the magnet search"""
    o = []
    for l, b in zip(ELL, FOOT):
        h = cold(l, b * LN2, LINE); flow = .4e6 * 2.3e5 / h["M"]      # a m^2 a second, all dark matter
        v = math.sqrt(2 * h["q"] * 4.1357e-15 / 1.2566e-6 * 3e-10 * 1e19 / (h["M"] * KG)) / C   # reached over 1e19 m, over c
        o.append((3e-10 / (6 * pi * 4.1357e-15 * 1e15 * h["q"]) * 4 * pi / flow * (1 if not bad else 1e6), 1.4e-12 * 4 * pi / flow, v))
    return near(o[0][0], 3.5e-8, .1) and near(o[1][0], 3.1e-9, .1) and near(o[0][1], .05, .05) and o[0][2] > 1e-3, o


def c13(bad=False):
    """no charge that our own matter bears will do: a long pull tied to matter's count has g < 1e-24 (READ 1408.6845 p. 3), so our
    room asks 8e31 charges, 8e31 GeV of matter, 3e11 times the hole's weight; the strip lies 1e23 above that limit"""
    a = (1e-24 if not bad else 1.)**2 / (4 * pi); h = cold(ELL[0], FOOT[0] * LN2, a)
    return h["q"] * .94 / h["M"] > 1e10 and 2e-26 / a > 1e20, (a, h["q"], h["q"] * .94 / h["M"], 2e-26 / a)


def c14(bad=False):
    """feeding as much opposite charge: 2.7e8 to 1.5e14 carriers, 2e8 to 1.5e13 J, at most some 1e-6 of E; what stays otherwise: a
    cold hole with the first one's least room, 2.4e-14; 2.6e-12 N"""
    o = []
    for l, b in CASES:
        m, B, h = heavy(l, b * LN2, AL); E = bare(l, width(l, N * LN2)); o.append((h["q"], h["q"] * m * GEV, h["q"] * m / E * (1 if not bad else 1e7), b / N))
    return all(x[2] < 1e-5 for x in o) and near(o[0][0], 2.7e8, .02) and near(o[0][3], 2.4e-14, .03), o


def c15(bad=False):
    """laws for all holes: core coldest at x^2 = 2a, so the law's length is 2.5e4; 1.2e5 least lengths for our room; memory: life
    times S gives 7e22; 1.6e22 bits. Both stop every hole, and no opposite charge undoes that"""
    o = []
    for l, b in zip(ELL, FOOT):
        lo, hi = 1e18, 1e28
        for _ in range(50):
            x = math.sqrt(lo * hi)
            if life(l, width(l, x * LN2), 80) * x * LN2 < AGE: lo = x
            else: hi = x
        o.append((width(l, b * LN2) / L5(l) / math.sqrt(2 if not bad else 4), lo))
    return near(o[0][0], 2.5e4, .03) and near(o[1][0], 1.2e5, .03) and near(o[0][1], 7e22, .1) and near(o[1][1], 1.6e22, .15), o


QUOTES = {"0901.4236": "the black hole behaves like a 5d black hole of radius", "1105.2558": "dynamically stable for axisymmetric perturbations for all radii",
          "1805.02675": "the regular core is exponentially unstable", "1408.6845": "most importantly also applicable for a completely massless",
          "1906.04858": "like-charged PeBHs have no net force", "2007.00667": "unless the charge is extremely small", "2201.08380": "unproven assumptions",
          "1103.4758": "extremal black holes are more likely to exist on the brane", "2401.09087": "it would become energetically (very) costly",
          "2402.14069": "currently not known", "2608.12139": "no such effect exists", "2610.18997": "establish a conditional no-go result"}


def c16(bad=False):
    """the corrected table: 30 rows, 15 columns, each record row once; page lines at most 121 characters; no old number left;
    twelve quotations found in the papers, where the papers are at hand"""
    rows = list(csv.reader(open(os.path.join(os.path.dirname(HERE), "TYPES-1104.tsv"), encoding="utf-8"), delimiter="\t")); got = [x for r in rows[1:] for x in r[14].split() if x != "-"]
    page = open(os.path.join(os.path.dirname(HERE), "TYPES-1104.md"), encoding="utf-8").read(); t = page + "\n".join("\t".join(r) for r in rows)
    if bad: rows[3] = rows[3][:-1]
    old = [s for s in ("1.9e39", "1.4e38", "3e-27 to 1e-19", "up to some 1e20") if s in re.sub(r"\(was [^)]*\)", "", t)]
    miss = []
    for k, s in QUOTES.items():
        for p in ("print/r_%s.txt", "print/new/r_%s.txt", "print/%s.txt"):
            f = os.path.join(HERE, p % k)
            if os.path.exists(f):
                z = re.sub(r"\s+", " ", re.sub(r"-\n", "", open(f, errors="replace").read()))
                if s not in z and s.replace("-", "") not in z.replace("-", ""): miss.append(k)
                break
    return len(rows) == 31 and all(len(r) == 15 for r in rows) and len(got) == len(set(got)) == 127 and not old and not miss and \
        all(len(x) <= 121 or x.startswith("|") for x in page.split("\n")), (len(rows), len(got), old, miss)


CHECKS = [globals()["c%02d" % i] for i in range(1, 17)]


def run(c, bad=False):
    try: ok, v = c(bad)
    except (ValueError, ZeroDivisionError, OverflowError, IndexError, FileNotFoundError) as e: ok, v = False, repr(e)
    return bool(ok), v


if __name__ == "__main__":
    a = sys.argv[1:]; pick = [x for x in a if x[0] == "c"]; cs = [c for c in CHECKS if not pick or c.__name__ in pick]
    both = "--selftest" not in a and "--mutants" not in a; rc = 0
    if both or "--selftest" in a:
        n = 0
        for c in cs:
            ok, v = run(c); n += ok; print("pass" if ok else "FAIL", c.__name__, " ".join(c.__doc__.split()))
            if "--show" in a or not ok: print("    ", v)
        print("%d of %d checks pass" % (n, len(cs))); rc |= n != len(cs)
    if both or "--mutants" in a:
        n = 0
        for c in cs:
            ok, _ = run(c, True); n += not ok; print("NOT CAUGHT" if ok else "caught", c.__name__)
        print("%d of %d broken copies caught" % (n, len(cs))); rc |= n != len(cs)
    sys.exit(rc)
