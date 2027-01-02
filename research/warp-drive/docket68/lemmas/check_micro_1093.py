#!/usr/bin/env python3.11
"""check_micro_1093.py: second reader's own sums on MICRO-1093.md and MICRO-PRINT-1093.md (2027-01-02).
Shares no code with micro_1093.py or micro_print_1093.py. Run: python3.11 -B check_micro_1093.py
Each check cNN runs as it is and once more with one thing broken (bad=True); the broken copy has to fail.
exact: c01, c03 (on field weight = hole weight), c09.  computed: c02, c05, c08, c11.  estimate: c04, c06, c07, c10."""
import math
import numpy as np
PI, LN2 = math.pi, math.log(2)
HB, C, G, QE, AL = 1.054572e-34, 2.997925e8, 6.6743e-11, 1.602177e-19, 1 / 137.036
HC, GEV, AGE, YR = HB * C, 1e9 * QE, 13.8e9 * 3.15576e7, 3.15576e7
LP2, EP = HB * G / C**3, math.sqrt(HB * C**5 / G)
ELL = (0.667e-9, 10.607e-6)
N = 1.4e28
LINE = (2.0e-22, 2.4e-20)                       # record: radius of the hole that bears one line
POLE = (51700e3, 410e3)                         # record: weight of our plane's poles, GeV
HOLD = (39500., 7950.)                          # page A: fewest lines that hold the README's hole
SC, FE, VE = 8.94 * 2.97e-4, 14.2 * 1.636e-4, 27.1 * 6.74e-5        # glow a state, hc^2/r^2 (Harris, Kanti; memory)
ALL = 4 * SC + 90 * FE + 24 * VE
near = lambda a, b, t: abs(a / b - 1) < t


def least(l): return (LP2 * l)**(1 / 3)
def weight(l, r, p=2): return 3 * PI / 8 * HC * r**p / least(l)**(p + 1)
def bits(l, r): return PI**2 / 2 / LN2 * (r / least(l))**3
def radius(l, b): return least(l) * (2 * LN2 * b / PI**2)**(1 / 3)
def warm(r): return HC / (2 * PI * r) / GEV
def cold(l, n): return least(l) * (n * n / (3 * PI * AL))**(1 / 3)    # field's weight outside r = the hole's weight


def states(t, grav=False):
    if grav: return 2 * VE
    f = 6 + 4 * (3 * t > 5.1e-4) + 4 * (3 * t > .106) + 36 * (3 * t > .3) + 4 * (3 * t > 1.8) + 24 * (3 * t > 4)
    return (f + 12 * (3 * t > 173)) * FE + (2 + 16 * (t > .15) + 6 * (t > 27)) * VE + 4 * SC * (t > 40)


def life(l, r, n=3000):
    d, s = 8 / n, 0.
    for i in range(n):
        x = r * math.exp(-(i + .5) * d)
        s += 3 * PI / 4 * x**4 / least(l)**3 / (states(warm(x)) * C) * d
    return s


def solve(f, lo, hi):
    for _ in range(90):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return lo


def torn(l, r, n, pole):                        # tearing goes as e^-this (pi m^2 over the pull)
    return 4 * PI * AL * (r * pole * GEV / HC)**2 / n


def want(r, n): return math.log(34.3**2 * n / (4 * PI**3) * C * AGE / r)        # tries in that time, a line


def c01(bad=False):
    "sizes: 7.12 bits at the least length, N at 7.0e-18; 1.76e-16 m, 1.05e19; 4.2e17 J, 47; 16 m apart"
    r = [radius(l, N) for l in ELL]
    w = [weight(l, x, 3 if bad else 2) for l, x in zip(ELL, r)]
    d = [(weight(l, least(l)) / (.4 * GEV * 1e6))**(1 / 3) for l in ELL]
    return near(bits(ELL[0], least(ELL[0])), 7.12, .01) and near(r[0], 7.0e-18, .01) and near(r[1], 1.76e-16, .01) \
        and near(w[0], 1.05e19, .01) and near(w[1], 4.2e17, .02) and near(d[0], 47, .01) and \
        near(d[1], 16.1, .01), (r, w, d)


def c02(bad=False):
    "bare holes: nothing under 1e39; 9e37 bits is 13.8e9 years old"
    r = [solve(lambda x: life(l, x) * (1e-20 if bad else 1) - AGE, 1e-18, 1e-7) for l in ELL]
    b = [bits(l, x) for l, x in zip(ELL, r)]
    return 7e38 < b[0] < 2.5e39 and 5e37 < b[1] < 2e38, (r, b)


def c03(bad=False):
    "one line goes cold at 2.44 least lengths, 40; 1.6 J, room 104 bits at most, if no pole is lighter"   # 1104: 2.13 and 21 bits by the solved shape
    al = 1 if bad else AL
    r = [least(l) * (1 / (3 * PI * al))**(1 / 3) for l in ELL]
    w = [weight(l, x) for l, x in zip(ELL, r)]
    fld = [HC / (8 * AL * x) for x in r]
    return near(r[0] / least(ELL[0]), 2.44, .01) and near(w[0], 39.7, .02) and near(w[1], 1.58, .02) and \
        near(fld[0], w[0], 1e-6) and near(bits(ELL[0], r[0]), 104, .02), (r, w, bits(ELL[0], r[0]))


def c04(bad=False):
    "our own poles are 4,800; 24,000 times lighter than that cold hole, and wider than it: the hole ends as a pole"
    o = []
    for l, p in zip(ELL, POLE):
        p = p * (1e6 if bad else 1)
        r = cold(l, 1)
        o.append((weight(l, r) / (p * GEV), HC / (4 * AL) / (p * GEV) / r))
    return all(a > 1000 and b > 1000 for a, b in o), o


def c05(bad=False):
    "the one-line hole of the record (2.0e-22; 2.4e-20 m) is hot whatever its line: gone down in 7e-17; 9e-13 s"
    o = [life(l, r * (10 if bad else 1)) for l, r in zip(ELL, LINE)]
    f = [HC / (8 * AL * r) / weight(l, r) for l, r in zip(ELL, LINE)]          # line's share of its weight
    return near(o[0], 7e-17, .2) and near(o[1], 9e-13, .2) and max(f) < 1e-11, (o, f)


def c06(bad=False):
    "cold holes of a fitting size: 1.8e6; 1.9e7 to 1e12 lines, 1e8 to 1e14 times our push; no pole under 2e8 to 5e10 GeV"   # 1104: 3.9e6; 4.1e7 to 2.2e12
    o = []
    for l, p in zip(ELL, POLE):
        for b in ((3.27e14 if l < 1e-8 else 3.55e16), 1e26):
            r = radius(l, b); n = math.sqrt(3 * PI * AL * (r / least(l))**3)
            m = math.sqrt(want(r, n) * n / (4 * PI * AL)) * HC / r / GEV
            crowd = n * n * HC / (32 * PI * AL * r**4) / (3 * C**4 / (4 * PI * G * l * l))      # over our plane's push
            o.append((n, m, m / p, torn(l, r, n, p * (1e5 if bad else 1)) / want(r, n), crowd))
    return all(x[3] < .01 and x[2] > 50 for x in o) and near(o[0][0], 1.77e6, .03) and near(o[1][0], 9.8e11, .03), o


def c07(bad=False):
    "with our poles a cold hole keeps its lines from some 3e17; 4e21 kg on (as HALO-854; KNOWNHOLE-1017: 1.6e17; 2.6e21)"
    o = []
    for l, p in zip(ELL, POLE):
        p = p * (100 if bad else 1)
        def f(r):
            n = math.sqrt(3 * PI * AL * (r / least(l))**3) if r < l else r / math.sqrt(LP2) * math.sqrt(4 * AL)
            return torn(l, r, n, p) - want(r, n)
        r = solve(f, 1e-20, 1e3)
        o.append((r, 3 * weight(l, r) / C**2 if r < l else r * C * C / G))
    return 1e17 < o[0][1] < 5e17 and 1e21 < o[1][1] < 6e21, o


def c08(bad=False):
    "flash over stream: bare glow 0.3 s; with the lines that hold 0.06 s at one line, 3e-4; 3e-3 (vi), 6e-5 at 0.001 N"
    o = []
    for i, l in enumerate(ELL):
        for nm, r in (('i', least(l)), ('iii', LINE[i]), ('vi', (1.2e-19, 1.85e-18)[i]), ('.001N', radius(l, N / 1e3))):
            flash = weight(l, r) * C / (2 * r)
            n = 0 if nm == 'i' or bad else max(1, HOLD[i] * r / radius(l, N))
            lane, k = 9 * n / (48 * PI), ALL
            q = lane / (lane + k) if n else 1
            w = 2 - math.sqrt(2) + math.sqrt((2 - math.sqrt(2))**2 + 3 / q)
            stream = (lane + k) * q * w * w * HC * C / r**2
            o.append((nm, flash / (k * HC * C / r**2) / bits(l, r), flash / stream / bits(l, r)))
    return all(near(x[1], .314, .01) for x in o) and .04 < o[1][2] < .08 and o[3][2] < 1e-4 and o[7][2] < 1e-3, o


def c09(bad=False):
    "whole states: an old hole of s bits, grown to N + s + g, tells as a blank one grown to N + g; its keeper nothing"
    rng = np.random.default_rng(5)
    def S(psi, keep, n):
        t = psi.reshape([2] * n); rest = [i for i in range(n) if i not in keep]
        m = np.transpose(t, keep + rest).reshape(2**len(keep), -1)
        p = np.linalg.svd(m, compute_uv=False)**2; p = p[p > 1e-14]
        return float(-(p * np.log2(p)).sum())
    def told(a, s, room, g):                                   # a bits in, s old ties, room left, g bits glowed
        m = room + g; z = rng.normal(size=(2**m, 2**(a + s))) + 1j * rng.normal(size=(2**m, 2**(a + s)))
        v = np.linalg.qr(z)[0] / 2**((a + s) / 2); psi = v.T.reshape(-1); n = a + s + m
        A = list(range(a)); E = list(range(a, a + s)); H = list(range(a + s, a + s + room))
        D = list(range(a + s + room, n))
        i = lambda X: (S(psi, A, n) + S(psi, X, n) - S(psi, A + X, n)) / 2
        return i(H), i(D + E) if s or g else 0, i(E) if s else 0
    f = lambda *a: np.mean([told(*a) for _ in range(6)], axis=0)
    a, s, g = 2, 3, 1
    old, fresh, short = f(a, s, a + g + (s - 2 if bad else s), g), f(a, 0, a + g, g), f(a, s, a + g + s - 2, g)
    return old[0] > fresh[0] - .05 and old[0] > 1.5 and old[2] < 1e-6 and short[0] < old[0] - .3, (old, fresh, short)


def c10(bad=False):
    "burden, k = 1: life = S^2 r/c, as weight^3.5 in our bulk: old from 27; 0.4 g (A 34; 0.5); README stops at 0.354 N"
    k = 0 if bad else 1
    S = lambda l, r: bits(l, r) * LN2
    r = [solve(lambda x: S(l, x)**(1 + k) * x / C - AGE, 1e-24, 1e-9) for l in ELL]
    g = [weight(l, x) / C**2 * 1e3 for l, x in zip(ELL, r)]
    ex = math.log((S(1e-9, 2e-19)**(1 + k) * 2e-19) / (S(1e-9, 1e-19)**(1 + k) * 1e-19)) / math.log(4)
    half = [radius(l, N) / math.sqrt(2) for l in ELL]
    y = [S(l, x)**(1 + k) * x / C / YR for l, x in zip(ELL, half)]
    return 5 < g[0] < 70 and .1 < g[1] < 1 and near(ex, 3.5, 1e-6) and near(bits(ELL[0], half[0]) / N, .354, .01) and \
        1e21 < y[0] < 1e22 and 3e22 < y[1] < 4e23, (r, g, [bits(l, x) for l, x in zip(ELL, r)], ex, y)


def c11(bad=False):
    "plain gravity's one-line weight (1.3e-7 kg) is cold there, in our bulk 1.4e5; 1,100 GeV warm: A and B both hold"
    flat = EP / (2 * math.sqrt(AL)) / C**2
    o = []
    for l in ELL:
        r = cold(l, 1) if bad else math.sqrt(flat * C**2 * 8 / (3 * PI) / HC) * least(l)**1.5
        o.append((r, warm(r), life(l, r), r / cold(l, 1)))
    return near(flat, 1.27e-7, .01) and all(x[1] > 500 and x[2] < 1e-11 and x[3] > 1e4 for x in o), (flat, o)


ALLC = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11]
if __name__ == '__main__':
    good = caught = 0
    for f in ALLC:
        a, x = f(); b, _ = f(True); good += bool(a); caught += not b
        print(f.__name__, 'ok  ' if a else 'FAIL', '| broken copy', 'caught' if not b else 'NOT CAUGHT', '|', f.__doc__)
        print('     ', x)
    print('%d of %d; broken copies caught %d of %d' % (good, len(ALLC), caught, len(ALLC)))
