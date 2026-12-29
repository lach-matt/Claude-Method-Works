#!/usr/bin/env python3
"""Second reader E on MANY-941 (item 941): own sums, own code; numpy only, nothing borrowed from many_941.py.
MeV unless said. Warmth: a neighbour's light over ours. W: weight on us, our ordinary matter = 1.
  check_many_941.py            print the sums          --selftest   the checks
  check_many_941.py --mutants  each check, one law broken: it has to fail     --words  my page's form, quotes and numbers
"""
import math, os, re, sys, itertools
import numpy as np

BAD = {}
def b(k, good): return BAD.get(k, good)
GF, MPL, ME, HB = 1.16638e-11, 1.22089e22, .510999, 6.58212e-22        # MeV^-2, MeV, MeV, MeV s
# our light today; 1e-4 eV-units: critical weight at h=1
T0, RC, OB = 2.3486e-10, 8.0959e-35, .0224
DARK = .120 / OB; KIND = 7 / 8 * (4 / 11) ** (4 / 3); SKY = 1 / KIND + 3.044; XTRA = .107
AGE = 4.35e17; H0 = 67.4 / 3.0857e19; OR, OM = 9.2e-5, .315; ALPHA = 1 / 137.036
gl, gw = np.polynomial.legendre.leggauss(60); S1 = 2 * math.pi ** 2 / 45

# ---- heat baths
def gas(T, m, fermi):                                  # number, energy, push of one kind, one spin
    top = 30 * T + m; p = (gl + 1) / 2 * top; w = gw / 2 * top; E = np.sqrt(p * p + m * m)
    f = 1 / (np.exp(np.minimum(E / T, 600)) + (1 if fermi else -1)); c = 1 / (2 * math.pi ** 2)
    return c * np.sum(w * p * p * f), c * np.sum(w * p * p * E * f), c * np.sum(w * p ** 4 / (3 * E) * f)
def ges(T, m, g, fermi):
    n, r, P = gas(T, m, fermi); return g * (r + P) / T / (S1 * T ** 3)
MESONS = ((139.57, 2, 0), (134.98, 1, 0), (493.7, 4, 0), (547.9, 1, 0), (775, 9, 0), (782.7, 3, 0), (892, 12, 0),
    (938.9, 8, 1),
          (957.8, 1, 0), (980, 4, 0), (1019, 3, 0), (1115.7, 4, 1), (1193, 12, 1), (1232, 32, 1), (1270, 20, 0),
              (1385, 24, 1),
          (1300, 30, 0), (1440, 16, 1), (1520, 24, 1), (1600, 80, 1), (1450, 40, 0), (1700, 180, 1))
# z(n)'s light, electrons, muons, pions and kin; its neutrinos left out
def g_theirs(T):
    s = 2 + ges(T, ME, 4, 1)
    if b('own_muons', True): s += ges(T, 105.66, 4, 1) + sum(ges(T, m, g, f) for m, g, f in MESONS)
    return s
OURS = ((.05, 3.91), (.15, 5.6), (.5, 10.0), (1, 10.6), (10, 10.75), (50, 14.4), (100, 17.2), (150, 25.6), (200, 47),
    (300, 60), (500, 67),
        # recalled table
        (1000, 74), (5000, 84), (1e4, 86), (3e4, 88), (8e4, 98), (3e5, 106.75))
def g_ours(T): return float(np.interp(math.log(T), [math.log(a) for a, _ in OURS], [y for _, y in OURS]))
_T = np.exp(np.linspace(math.log(.3), math.log(156), 110)); _memo = {}
def memo(key, f):
    k = (key, tuple(sorted((a, str(v)) for a, v in BAD.items())))
    if k not in _memo: _memo[k] = f()
    return _memo[k]
def gz(T): return float(np.interp(math.log(T), np.log(_T), memo('gz', lambda: np.array([g_theirs(t) for t in _T]))))

# ---- 1. z(n)'s heavy neutrinos, begun hot
EE = ((2 * ME, 3.358),)                                # pairs of e: the three kinds' numbers added, over GF^2 s / 12 pi
# muons, e with mu, quarks
ALL = EE + ((211.3, 3.358), (106.2, 8.0), (600, 5.16), (600, 6.65), (1000, 6.65))
def k1(x):
    t = np.linspace(0, 9, 180); y = np.exp(-np.outer(x,
        np.cosh(t) - 1)) * np.cosh(t); return np.exp(-x) * (y.sum(1) - y[:, 0] / 2) * t[1]
def pair_rate(T, m, ch):                               # pairs that end, a room a time
    s = 0.
    for thr, kap in ch:
        a = max(thr, 2 * m); z = np.linspace(a, a + 26 * T, 260); sig = GF ** 2 * z * z * kap / (12 * math.pi)
        y = z ** 3 * sig * np.sqrt(np.maximum(1 - (a / z) ** 2, 0)) * k1(z / T) * 2 * z
        s += np.sum((y[1:] + y[:-1]) / 2 * np.diff(z)) * T / (32 * math.pi ** 4)
    return s
def relic(m, th, ch=EE, rh=.2, steps=260):
    """begun hotter than 155 MeV of theirs; th: their heat over ours when theirs is 100 MeV; rh: right hands kept,
    over left"""
    Ts = np.exp(np.linspace(math.log(155), math.log(2), steps))
    G, NE, R = memo(('r', m, ch, steps), lambda: (np.array([gz(t) for t in Ts]), np.array([6 * gas(t, m,
        1)[0] for t in Ts]),
                                                np.array([2 * pair_rate(t, m, ch) for t in Ts])))
    Sb = gz(100) * 1e6; Too = 100 / th; So = g_ours(Too) * Too ** 3; N = None; Tf = None
    for T, g, ne, r in zip(Ts, G, NE, R):
        a = (Sb / g) ** (1 / 3) / T; To = Too / a
        for _ in range(4): To = (So / g_ours(To)) ** (1 / 3) / a
        H = 1.66 * math.sqrt(g_ours(To)) * To * To / MPL; q = ne * a ** 3
        if N is None: N = q; la = math.log(a); continue
        k = r / H * (math.log(a) - la) * a ** 3 / q ** 2; la = math.log(a)
        N = (-1 + math.sqrt(1 + 4 * k * (N + k * q * q))) / (2 * k) if k * q > 1e-12 else N
        if Tf is None and r / ne < H: Tf = T
    a0 = (So / 3.91) ** (1 / 3) / T0
    return m * N * (1 + rh) / a0 ** 3 / RC / OB, (Sb / 2) ** (1 / 3) / a0 / T0, Tf
def hot(m, **k):
    lo, hi = 1e-3, .05
    for _ in range(26):
        c = math.sqrt(lo * hi); lo, hi = (lo, c) if relic(m, c, **k)[0] > DARK else (c, hi)
    return (c,) + relic(m, c, **k)[1:]
# W of z(n)'s atoms if each grain of its heat has as many as ours; 1.5 a pair of atoms
def atoms_by_recipe(th):
    X = (gz(100) + 5.25) / g_ours(100 / th) * th ** 3; return 1.5 * X ** b('recipe', 1)

# ---- 2. begun cool
Q = 1.2933
def room(q=Q / ME):
    e = (gl + 1) / 2 * (q - 1) + 1; return float(np.sum(gw / 2 * (q - 1) * e * np.sqrt(e * e - 1) * (q - e) ** 2))
A = 1 / (878.4 * room() * ME ** 5)
def turns(T, m, nu, Q=Q):                              # a neutron's rate, a proton's; nu: neutrinos there over balance
    out = []; x = (gl + 1) / 2 * 30 * T; w = gw / 2 * 30 * T
    for sg in (1, -1):
        E = max(ME, m - sg * Q) + x; k = E + sg * Q; f = lambda y: 1 / (np.exp(np.minimum(y / T, 600)) + 1)
        r = np.sum(w * np.sqrt(np.maximum(E * E - ME ** 2, 0)) * E * np.sqrt(np.maximum(k * k - m * m, 0)) * k * f(E))
        k = max(m, ME - sg * Q) + x; E = k + sg * Q
        r += nu * np.sum(w * np.sqrt(np.maximum(E * E - ME ** 2, 0)) * E * np.sqrt(np.maximum(k * k - m * m,
            0)) * k * f(k))
        out.append(A * r)
    return out
def cool(m, TR, th, start=0., steps=90, c=.557):       # begun at TR of theirs, neutrinos there: start x balance
    Sb = gz(TR) * TR ** 3; Too = TR / th; So = g_ours(Too) * Too ** 3; N = None; tn = tp = 0.
    for T in np.exp(np.linspace(math.log(TR), math.log(TR / 8), steps)):
        a = (Sb / gz(T)) ** (1 / 3) / T; To = Too / a
        for _ in range(4): To = (So / g_ours(To)) ** (1 / 3) / a
        H = 1.66 * math.sqrt(g_ours(To)) * To * To / MPL; q = 2 * gas(T, m, 1)[0] * a ** 3
        if N is None: N = start * q; la = math.log(a); continue
        d = math.log(a) - la; la = math.log(a); k = GF ** 2 * c * (m * m / 2 / math.pi + .7 * T * T) / a ** 3 / H * d
        N = (-1 + math.sqrt(1 + 4 * k * (N + k * q * q))) / (2 * k) if k * q > 1e-13 else N + k * q * q
        rn, rp = turns(T, m, N / q); tn += rn * HB / H * d; tp += rp * HB / H * d
    a0 = (So / 3.91) ** (1 / 3) / T0
    return 6 * m * N / a0 ** 3 / RC / OB, (Sb / 2) ** (1 / 3) / a0 / T0, tn, tp
def ask(m, TR, start=0.):
    lo, hi = 1e-3, 3.
    for _ in range(22):
        x = math.sqrt(lo * hi); lo, hi = (lo, x) if cool(m, TR, x, start, 50)[0] > DARK else (x, hi)
    return x, cool(m, TR, x, start)
def steep(m=33, TR=5):                                 # one in 100 hotter at the start, warmth as it was
    x, r = ask(m, TR); return cool(m, TR * 1.01, x * b('steep', 1))[0] / r[0] - 1

# ---- 3. do they stay
def charged_ways(n=6):                                 # odd numbers of e+ and e-, together with no charge
    return [c for k in range(1, n + 1, b('odd', 2)) for c in itertools.product((1, -1), repeat=k) if sum(c) == 0]
# pion's square goes with the quarks' weight
def pion_wall(lighter=0.): return 139.570 * math.sqrt(1 - lighter) + ME
# into a hand of ours that weighs less, tied to z(n)'s plane as to ours
def drain(m, hand, tie=1., ours=5e-8):
    if hand >= m: return math.inf
    g2 = ours ** 2 / hand * tie ** 2; return HB / (g2 * m / math.sqrt(m * m - hand * hand) / 4 * b('drain', 1))
def tie_allowed(m, hand): return math.sqrt(drain(m, hand) / (10 * AGE))
def by_light(m, d, uu=.4):                             # a heavier kind to the lightest, one loop, light sent off
    M = m + d; at = (1776.9 / 80377) ** 2 if b('gim', True) else 2.
    return HB / (ALPHA * GF ** 2 / (128 * math.pi ** 4) * ((M * M - m * m) / M) ** 3 * (M * M + m * m) * (.75 * at
        * uu) ** 2)
def by_pairs(d, uu=.35):
    if d <= 2 * ME: return math.inf
    e = ME + (np.arange(800) + .5) * (d - 2 * ME) / 800; f = d - e
    s = float(np.sum(np.sqrt(e * e - ME ** 2) * e * np.sqrt(f * f - ME ** 2) * f)) * (d - 2 * ME) / 800
    return HB / (2 * GF ** 2 * uu ** 2 / math.pi ** 3 * s)
def life(m, d): return 1 / (1 / by_light(m, d) + 1 / by_pairs(d))
# how far it runs, today's Mpc: p0 = push over weight, at t or by today's measure
def run(p0, t=None):
    a1 = min(1., math.sqrt(2 * H0 * math.sqrt(OR) * t)) if t else 1e-14; q = p0 * a1 if t else p0
    a = np.exp(np.linspace(math.log(a1), 0, 3000)); v = q / a / np.sqrt(1 + (q / a) ** 2)
    f = v * 2.99792e5 / (a * H0 * np.sqrt(OR / a ** 4 + OM / a ** 3 + 1 - OM) * 3.0857e19)
    return float(np.sum((f[1:] + f[:-1]) / 2) * math.log(a[1] / a[0]))
# print's 5.7 keV grain, 2309.04533
def limit_run(): return run(3.15 * 1.676e-4 * (.12 * 94 / 5700) ** (1 / 3) / 5700)
# weights apart at which the heavier kinds' late kicks spoil small halos
def window(m=33):
    ds = np.exp(np.linspace(math.log(1e-4), math.log(20), 160)); L = 3 * limit_run()
    out = [d for d in ds if life(m, d) < 3 * AGE and run(d / m, life(m, d)) > L * b('kick', 1)]
    return min(out), max(out)
def into_our_light(share, m=33): return [HB * 192 * math.pi ** 3 / GF ** 2 / m ** b('five',
    5) / share / k for k in (.588, .126)]

# ---- 4. ripples
# n skies; unseen matter's ripple against our light's: share of it out of step
def apart(n, own=1., shared=False):
    ours, mean = 1., (1. if shared else 0.)            # own: each sky's own ripple, squared, over ours
    S2 = 9 * ((ours - mean) ** 2 + own / n) if b('three', True) else own / n
    return S2 / (1 + S2)
def apart_drawn(n, tries=6000, shared=False):
    r = np.random.default_rng(941); o = r.normal(size=tries); z = r.normal(size=(tries,
        n)).mean(1) + (o if shared else 0)
    S = 3 * (z - o); return float((S ** 2).mean() / ((o ** 2).mean() + (S ** 2).mean()))
def skies_needed(lim=.0245): return 9 * (1 - lim) / lim if b('three', True) else (1 - lim) / lim

# ---- 5. neutrons, copies, helium, sums
def bump(v, a=-18.9, r=2.75):                          # cm^2 a gram; like neutrons, spins mixed
    k = 939.565 * v / 2.99792e5 / 2 / 197.327; return b('spin',
        2) * math.pi / ((-1 / a + r * k * k / 2) ** 2 + k * k) * 1e-26 / 1.67493e-24
# atoms for each grain of light, ours 1
def light_price(n): return DARK / n / ((XTRA / SKY / n) ** .25) ** b('price', 3)
# Suns a cubic parsec; km/s
def meetings(sm, rho=.1, v=14): return rho * 6.77e-23 * sm * v * 1e5 * AGE * b('rho', 1)
def copies(lim=2e-14): return (.302822 / .938272 / lim) ** b('two', 2)
def helium(times=1.):
    X = None; s0 = None; al = 1 / (878.4 * room() * ME ** 5)
    for T in np.exp(np.linspace(math.log(12), math.log(.0736), 260)):
        n, r, P = gas(T, ME,
            1); s = 4 * math.pi ** 2 / 45 * T ** 3 + 4 * (r + P) / T; s0 = s0 or s / T ** 3; Tn = (s / s0) ** (1 / 3)
        rho = math.pi ** 2 / 15 * T ** 4 + 4 * r + 3.044 * 7 / 120 * math.pi ** 2 * Tn ** 4
        H = math.sqrt(8 * math.pi / 3 * rho) * times ** b('speed', .5) / MPL / HB; rt = [0., 0.]
        for lo, hi in ((-ME - 30 * T, -ME), (ME, Q), (Q, Q + 30 * T)):
            e = (gl + 1) / 2 * (hi - lo) + lo; w = gw / 2 * (hi - lo) * np.abs(e) * np.sqrt(np.maximum(e * e
                - ME ** 2, 0)) * (e - Q) ** 2
            f = lambda y: 1 / (1 + np.exp(np.clip(y, -500, 500)))
            rt[0] += np.sum(w * f((e - Q) / Tn) * f(-e / T)); rt[1] += np.sum(w * f(-(e - Q) / Tn) * f(e / T))
        x, y = al * rt[0], al * rt[1]
        if X is None: X = y / (x + y)
        else: q = y / (x + y); X = q + (X - q) * math.exp(-(x + y) * math.log(old / Tn) / H)
        old = Tn
    return 2 * float(X)
def each(n, kinds=SKY): return (XTRA / kinds / n) ** (1 / b('heat', 4))
def bill(far, ell, r, times):                          # our dark energy's bill, over it, from 1.6 r (record) to `far`
    return times * (1.6 * r / far) ** b('bill', 2)
def trips():                                           # every arrangement and every step that leaves the skies standing
    st = [(x, y, at) for x in (0, 1) for y in (0, 1) for at in 'on' if (x if at == 'o' else y)]
    ok = lambda s, t: (s[:2] == t[:2]) if b('stand', True) else True
    seen = {s: {s} for s in st}
    for _ in st:
        for s in st: seen[s] |= {t for u in seen[s] for t in st if ok(u, t)}
    return [(s, t) for s in st for t in seen[s] if s[2] == 'o' and t[2] == 'n']

def near(x, y, f): return abs(x - y) <= f * abs(y)
CHECKS = {
 'q01 begun hot, all weight: warmth today 0.006 (33 MeV), 0.0045 (139)': lambda: near(hot(33)[1], .0060,
     .06) and near(hot(139)[1], .0044, .07),
 'q02 at letting go it is near the page: 0.009, 0.007': lambda: near(hot(33, rh=.1)[0], .0095,
     .06) and hot(33)[1] / hot(33)[0] > .6,
 'q03 more ways to end change it by under 1 in 10': lambda: near(hot(33, ch=ALL)[1], hot(33)[1], .10) and hot(33,
     ch=ALL)[2] < hot(33)[2] and hot(33)[1] > .0055,
 'q04 its atoms by our recipe: 1 in 1e7 or less of its weight': lambda: 1e-8 < atoms_by_recipe(hot(33)[0]) / DARK < 1e-7,
 'q05 begun cool with none there: 0.14 at 5 MeV, 0.03 to 0.05 at 10': lambda: near(ask(33, 5)[1][1], .14,
     .08) and .03 < ask(33, 10)[1][1] < .05 and steep() > .1,
 'q06 one in 100 hotter a start: some 13 in 100 more weight': lambda: .11 < steep() < .17,
 'q07 hot start turns every neutron many times, cool one in 5 at most': lambda: (lambda th: sum(turns(100, 33,
     1)) * HB / (1.66 * math.sqrt(86) * (100 / th) ** 2 / MPL))(.0092) * b('evens', 1) > 1 > 5 * ask(33, 5)[1][2],
 'q08 the lightest stays by spin and charge alone, under 140; 131 with lighter quarks': lambda: not charged_ways()
     and near(pion_wall(), 140.08, 1e-4) and near(pion_wall(.12), 131.4, .005),
 'q09 a hand of ours under its weight drains it: 1e-5 s at 14 MeV, 1e-9 at 1.3 keV': lambda: near(drain(33, 14),
     1.3e-5, .1) and near(drain(33, 1.3e-3), 1.4e-9, .1) and drain(33, 34) == math.inf,
 'q10 or its tie there is under 2e-12 of ours': lambda: near(tie_allowed(33, 14), 1.8e-12, .1),
 'q11 heavier kinds: seconds past 1.1 MeV apart, 1e3 years under 1': lambda: life(33, 5) < 30 and 1e10 < life(33,
     1.0) < 1e11,
 'q12 kicks spoil it from 0.002 to 1.03 MeV apart, at 33 MeV': lambda: .001 < window()[0] < .003 and .95 <
     window()[1] < 1.06,
 'q13 as a cold thing: runs under 10 pc, print allows 0.03 Mpc or so': lambda: run(3.15 * 2.35e-4 * .0045 / 33e6
     * b('slow', 1)) < 1e-5 < .01 < limit_run() < .1,
 'q14 a share of ours in it shows: 4e-28 some 3e24 s, 2e-25 under 1e23': lambda: near(into_our_light(4e-28)[0],
     3.1e24, .1) and max(into_our_light(2e-25)) < 1e23,
 'q15 skies begun by themselves: 0.9 out of step, however many': lambda: apart(1e9) > .89 and near(apart(40),
     apart_drawn(40), .02),
 'q16 with our ripples shared and own ones as large: 358, not 40': lambda: near(skies_needed(), 358,
     .01) and near(apart(358, shared=True), .0245, .01) and near(apart_drawn(40, shared=True), 9 / 49, .08),
 'q17 neutrons 13.4, 10.9; 18, 84, 100 worlds; 15 if the quarks trade weights': lambda: near(bump(30), 13.4,
     .01) and math.ceil(bump(3000) / .63) == 18 and math.ceil(bump(350) / .16) == 84 and math.ceil(bump(1000)
         / .13) == 101 and math.ceil(bump(3000, -17.3) / .63) == 15,
 'q18 a price: 63 times our atoms for each grain of light': lambda: near(light_price(18), 63, .03),
 'q19 neutrons don\'t fall in on themselves: a few meetings in our age': lambda: 1 < meetings(bump(30) / 18) < 10
     and meetings(bump(30) / 84) < 1,
 'q20 plain copies 2.6e26': lambda: near(copies(), 2.6e26, .01),
 'q21 helium 0.244; 0.31, 0.34, 0.37': lambda: near(helium(), .2445, .01) and near(helium(2), .307,
     .01) and near(helium(3), .343, .01) and near(helium(4), .369, .01),
 'q22 warmths 0.346, 0.291, 0.205, 0.115, 0.061, 0.394; endless 0.305': lambda: [math.floor(1000 * each(n)) for n
     in (1, 2, 8, 80, 1000)] == [346, 291, 205, 115, 61] and math.floor(1000 * each(1,
         1 / KIND)) == 394 and math.floor(1000 * each(math.pi ** 2 / 6)) == 305,
 'q23 a neighbour one l off still spoils dark energy 1e10; 2e2 times': lambda: near(bill(6.67e-10, 0, 8.5e-18, 3e25),
     1.2e10, .1) and near(bill(1.0607e-5, 0, 2.1e-16, 2e23), 2e2, .1),
 'q24 every trip has their sky in our arrangement, at both ends': lambda: len(trips()) > 0 and all(s[1] and t[1]
     and s[0] and t[0] for s, t in trips())}
MUT = {'q01': {'own_muons': False}, 'q02': {'own_muons': False}, 'q03': {'own_muons': False}, 'q04': {'recipe': .5},
    'q05': {'steep': .9}, 'q06': {'steep': .97}, 'q07': {'evens': 1e-6},
       'q08': {'odd': 1}, 'q09': {'drain': .01}, 'q10': {'drain': 9}, 'q11': {'gim': False}, 'q12': {'kick': 1e3},
           'q13': {'slow': 1e3}, 'q14': {'five': 3}, 'q15': {'three': False}, 'q16': {'three': False},
       'q17': {'spin': 4}, 'q18': {'price': 2}, 'q19': {'rho': 30}, 'q20': {'two': 1}, 'q21': {'speed': 1},
           'q22': {'heat': 3}, 'q23': {'bill': 1}, 'q24': {'stand': False}}
def selftest(broken=False):
    n = 0
    for k, f in CHECKS.items():
        BAD.clear()
        if broken: BAD.update(MUT[k[:3]])
        try: r = bool(f())
        except Exception as x: r = False; print('   ', k[:3], repr(x)) if not broken else None
        BAD.clear(); r = r != broken; n += r; print(('ok   ' if r else 'FAIL ') + (k[:3] + ' broken copy caught '
            + str(MUT[k[:3]]) if broken else k))
    print('%d of %d' % (n, len(CHECKS))); return n == len(CHECKS)

def show():
    for m in (33, 60, 100, 139):
        for nm, ch in (('e', EE), ('all', ALL)): c, t, Tf = hot(m, ch=ch); print('hot %3d %-3s: then %.4f, today '
            '%.4f, lets go at %.0f MeV' % (m, nm, c, t, Tf))
    print('their light, muons and pions at 110, 140 MeV: %.1f, %.1f where the page has 5.5' % (gz(110), gz(140)))
    print('atoms by our recipe: W %.1e, of its weight %.1e' % (atoms_by_recipe(hot(33)[0]),
        atoms_by_recipe(hot(33)[0]) / DARK))
    for m in (33, 60, 100):
        for TR in (5, 7, 10, 15):
            for st in (0, 1): x, r = ask(m, TR, st); print('cool %3d from %2d, %s: today %.4f, neutron turns %.3f, '
                                                           'proton %.3f' % (m, TR, 'full' if st else 'none', r[1],
                                                               r[2], r[3]))
    print('one in 100 hotter: +%.3f' % steep()); print('pion wall %.2f; quarks 12, 14 in 100 lighter %.1f, %.1f' % (
        pion_wall(), pion_wall(.12), pion_wall(.14)))
    for h in (1.3e-3, .06, 14, 25, 32): print('our hand %6g MeV: drained in %.1e s; tie allowed %.1e' % (h, drain(33,
        h), tie_allowed(33, h)))
    for d in (.001, .003, .01, .1, 1, 1.1, 1.5, 5): t = life(33,
        d); print('apart %.3f: life %.1e s, runs %.3f Mpc' % (d, t, run(d / 33, t)))
    print('kicks spoil it, %.4f to %.2f MeV apart (33 MeV); print\'s limit grain runs %.3f Mpc' % (window()
        + (limit_run(),)))
    print('runs, begun hot: %.1e Mpc' % run(3.15 * 2.35e-4 * .0045 / 33e6)); print('into our light',
        ['%.0e' % x for s in (4e-28, 2e-25) for x in into_our_light(s)])
    print('out of step, 1, 40, endless: %.2f %.2f %.2f; drawn 40: %.2f; needed with ours shared %.0f' % (apart(1),
        apart(40), apart(1e9), apart_drawn(40), skies_needed()))
    print('neutrons', [round(bump(v), 2) for v in (30, 350, 1000, 3000)], 'trade', round(bump(3000, -17.3), 2),
        'worlds', [round(x, 1) for x in (bump(3000) / .63, bump(350) / .16, bump(1000) / .13, bump(300) / .165)])
    print('price 18, 84: %.0f, %.0f; meetings %.1f, %.1f' % (light_price(18), light_price(84),
        meetings(bump(30) / 18), meetings(bump(30) / 84)))
    print('helium', [round(helium(k), 3) for k in (1, 2, 3, 4)]); print('copies %.1e' % copies(), 'kinds %.2f, half '
        'gravity %.2f' % (SKY, SKY / 4)); print('bill one l off %.1e; %.1e' % (bill(6.67e-10, 0, 8.5e-18, 3e25),
            bill(1.0607e-5, 0, 2.1e-16, 2e23)))
def words():
    here = os.path.dirname(os.path.abspath(__file__)); t = open(os.path.join(here, '..', 'CHECK-MANY-941.md'),
        encoding='utf-8').read(); L = t.rstrip('\n').split('\n'); bad = 0
    long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith('|')]; last = t[t.index('**For M, in '
        'plain words.**'):].split('\n\n')[0]
    last = re.sub(r'\*\[9\d\d:.*?\]\*', '', last, flags=re.S)                # later notes don't count
    n = len(last.replace('**For M, in plain words.**', '').split()); print('lines %d (100), too long %s, for M %d '
        'words (150)' % (len(L), long, n)); bad += len(L) > 100 or bool(long) or n > 150
    base = os.path.join(here, '..')
    for row in L:
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', row)
        if not m: continue
        body = open(os.path.join(base, m[1]), encoding='utf-8').read(); flat = ' '.join(body.split()); c = 0
        for part in m[2].split(' · «'):
            old, new = part.lstrip('«').split('» → «', 1); k = ' '.join(new.split('»')[0].replace('\\|',
                '|').split()); c += 1
            if old.startswith('No second reader yet'): k = 'Second reader: `CHECK-MANY-941.md`'
            h = flat.count(k)                       # the corrections are worked in: the new words stand, once
            if h != 1: bad += 1; print('  %s: %d times: %s' % (m[1], h, k[:90]))
            if 'Q2' not in new: bad += 1; print('  no (Q2):', new[:70])
        print('%s: %d changes looked up' % (m[1], c))
    one = ' '.join(t.split())
    for k, v in {'hot 33': '%.3f' % hot(33)[1], 'hot 139': '%.4f' % (round(hot(139)[1] / 5, 4) * 5),
        'price': '%.0f' % light_price(18), 'skies': '%.0f' % skies_needed(), 'step': '%.1f' % apart(1e9),
            'trade': '15', 'copies': '3e26'}.items():
        r = v in one; bad += not r; print(('ok   ' if r else 'NOT THERE ') + k + ': ' + v)
    return not bad
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a: sys.exit(not selftest())
    if '--mutants' in a: sys.exit(not selftest(True))
    if '--words' in a: sys.exit(not words())
    show()
