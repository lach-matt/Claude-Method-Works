#!/usr/bin/env python3
"""ell_matter_890.py (item 890): what light and matter say of l, the bulk's bending length.  Own code; nothing imported
from the record.   python3.11, numpy, scipy, mpmath.   [--selftest | --mutants | --tsv]    Pairs: smallest; largest l.
  m1  exact     the scales: bulk's own (two usual countings), push, heavy field; the powers with which they hang on l
  m2  computed  a neutrino's life with a held hand: full Hankel pole against the short law; print's law lacks (M/k - 1/2)
  m3  computed  life <-> l: the roof on l if the heaviest is gone; its power; the star's three lines; the second weight
  m4  estimate  the sky's own count of neutrinos as a floor under the hand, without any star
  m5  exact     light's waves on a cos^2 plane: field energy of a charge = sum over the heavy waves; bulk mass 1
  couples not
  m6  computed  nine weights as depths: least bulk mass for each; 702's cap can't hold them
  m7  estimate  the same: what the plane can pay -> heavy field -> l, by colliders, by kaons and charmed mesons together
  m8  estimate  kaons if gravity at the bulk's own scale keeps no families
  m9  estimate  the electron's electric moment: by the heavy field; by the bulk's own scale; muon's magnet
  m10 computed  light's strength: what the bulk's light would have to be; the sixth power
  m11 computed  steadiness of 1/137 and of G: how steady l is; what a moving dark energy would say
  m12 computed  gravity at short distance: both limits of the exact law; hydrogen, muonic hydrogen, lead
  m13 computed  a neutron over the bend's hill: how much more it must weigh in the bulk; no l
  m14 computed  light held by the bend alone (positronium, Z): shut by ten powers
  m15 estimate  proton by habit; neutron into a loose hand; what l they would ask
  m16 computed  highest energies: rays, neutrinos, against the scales; how rare
  m17 computed  densest matter, hottest drop, strongest field against the push
  m18 computed  the table of section 5
READ (opened): 3.8e6 s, 0.05 eV; 2.990(70) kinds (record); X_K, X_D (1812.10913, table 1); 4.1e-30 e cm (2212.11841);
  1.8(2.5)e-19 /yr (2301.03433); 9.0e29 yr (2609.09037, table 1); o-Ps law eq. 10, 17 TeV (hep-ph/0302205);
  38(63)e-11 (2505.21476, abstract); G drift (-5.0 +- 9.6)e-15 /yr (record).
  17; 37 TeV (2603.25458, table 5); 4.2e-7 (hep-ex/0609059).
Recalled: weights of the kinds at some TeV, 0.0144 GeV^3, alpha_s there, 12 GeV/fm^3, 1e15 T, hydrogen's 1e-11 eV.
"""
import math
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import betaln, j1, y1

HC = 1.973269804e-16          # GeV m
HB = 6.582119569e-25          # GeV s
LP2 = 2.61228e-70             # m^2
YR = 3.15576e7
FOOT, TOP = 0.667e-9, 10.607e-6
ELL = (FOOT, TOP)
M3NU, M2NU = 0.0503e-9, 0.0087e-9          # GeV
V = 174.1
KIND = dict(e=0.49e-3, mu=0.1027, tau=1.746, u=1.1e-3, d=2.4e-3, s=0.048, c=0.53, b=2.41, t=147.)
MUT = None


def mut(n):
    return MUT == n


# ---- scales
def own(l):                   # GeV, plain counting: hbar c / l5
    return HC / (LP2 * l) ** (1 / 3)


def ownr(l):                  # GeV, the other usual counting (8 pi inside)
    return own(l) / (8 * math.pi) ** (1 / 3)


def push(l):                  # GeV^4
    return 3 / (4 * math.pi * LP2 / HC ** 2 * (l / HC) ** 2)


def heavy(l, g=1.0):          # GeV, M^4 = g push / 2 (HEAVY-659)
    return (g * push(l) / 2) ** 0.25


def slope(f):
    return math.log(f(TOP) / f(FOOT)) / math.log(TOP / FOOT)


def m1():
    a = [slope(own), slope(lambda l: push(l) ** .25), slope(heavy)]
    ok = abs(a[0] + 1 / 3) < 1e-9 and abs(a[1] + .5) < 1e-9 and abs(a[2] + .5) < 1e-9
    h = [heavy(l) / 1e3 * (1.3 if mut('m1') else 1) for l in ELL]
    ok = ok and abs(h[1] - 8.86) < 0.05 and abs(h[0] / 1117 - 1) < 0.01
    return ok, dict(own=[own(l) for l in ELL], ownr=[ownr(l) for l in ELL], push_TeV=[push(l) ** .25 / 1e3 for l in ELL],
                    heavy_TeV=h, powers=a)


# ---- the neutrino's life
def life(M, l, m=M3NU):       # s; one hand held by a bulk rest energy M
    k = HC / l
    n = M / k - .5
    if n <= 0:
        return 0.0
    lg = math.log(math.pi) - math.log(n) - 2 * math.lgamma(n) + 2 * n * math.log(m / (2 * k))
    return HB / m * math.exp(min(-lg, 690))


def pole(n, x0):              # x = m/k at rest value x0; returns rate/m from the full Hankel equation
    mp.mp.dps = 30
    n = mp.mpf(n)
    g = mp.mpf(x0) ** 2 / (2 * n)
    f = lambda x: x - g * mp.hankel1(n + 1, x) / mp.hankel1(n, x)
    x = mp.findroot(f, mp.mpc(x0, -x0 * 1e-9), tol=1e-24)
    return float(-2 * mp.im(x) / mp.re(x)), float(mp.re(x))


def short(n, x):
    return math.pi / (n * math.gamma(n) ** 2) * (x / 2) ** (2 * n) * (n if mut('m2') else 1)


def m2():
    r = []
    for n, x in ((1.5, 0.02), (2.2, 0.02), (3.0, 0.05)):
        full, xr = pole(n, x)
        r.append(full / short(n, xr))
    # both hands loose (hep-th/0006046, p. 11): their half rate has pi/Gamma(n+1)^2, the pole gives n times that
    n, x = 2.2, 0.02
    mp.mp.dps = 30
    f = lambda z: mp.hankel1(n, z) / mp.hankel1(n + 1, z) - mp.mpf(x) / (2 * n)
    z = mp.findroot(f, mp.mpc(x, -1e-12), tol=1e-26)
    ratio = float(-mp.im(z) / mp.re(z)) / (math.pi / math.gamma(n + 1) ** 2 * (float(mp.re(z)) / 2) ** (2 * n))
    ok = all(abs(q - 1) < 0.02 for q in r) and abs(ratio / n - 1) < 0.02
    return ok, dict(full_over_short=r, print_law_times=ratio, should_be=n)


def roof(M, t, m=M3NU):       # l at which the life is t years
    f = lambda q: math.log(life(M, math.exp(q), m) / (t * YR))
    return math.exp(brentq(f, math.log(HC / M * .52), math.log(HC / M * 30)))


def star_hand(line, l):       # GeV: rest energy at which a steady leak equals the star's line, in the bend (exact sum)
    q = (line * l / HC) ** 2                                      
        # flat: leak = m^2/4M^2; bent: (c - 1/2)(c - 3/2) for c^2
    return (1 + math.sqrt(q + .25)) * HC / l


def roof_star(line, t, m=M3NU):
    f = lambda q: math.log(life(star_hand(line, math.exp(q)), math.exp(q), m) / (t * YR))
    return math.exp(brentq(f, math.log(1e-14), math.log(1e-7)))


def loose_sum(n):            
    # sum over loose waves of (their share at our plane)/m^2, k = 1; from the pole's own function
    mp.mp.dps = 40
    x = mp.mpf('1e-4')
    G = mp.hankel1(n + 1, x) / mp.hankel1(n, x) / x
    return float(-(mp.re(G) - 2 * n / x ** 2))


def m3():
    star = 1.257e-6
    bent = {t: roof_star(star, t) * 1e9 for t in (1e7, 1e9, 1.38e10)}
    flat = roof(star, 1e9) * 1e9
    lead = [roof(1.02e-6, t) * 1e9 for t in (1e7, 1e9)]
    p = math.log(roof(star / 2, 1e9) / roof(star, 1e9)) / math.log(2) * (0.5 if mut('m3') else 1)
    ten = roof(star, 1e10) / roof(star, 1e9) - 1
    fail = [roof(x, 1e9) * 1e9 for x in (45e-6, 60e-6)]
    off = [roof_star(star / math.sqrt(q), 1e9) * 1e9 for q in (2, 5, 14)]
    second = life(star, roof(star, 1e9), M2NU) / YR
    s = [loose_sum(n) * 2 * (n - 1) for n in (2.6, 3.4)]
    ok = 0.9 < p < 1.1 and 0.44 < bent[1e9] < 0.49 and second > 1e14 and ten < 0.05 and all(abs(x - 1) < 1e-3 for x in s)
    return ok, dict(roof_nm=bent, roof_flat_nm=flat, lead_nm=lead, power=-p, tenfold_life_moves_l_by=ten,
                    if_brake_fails_nm=fail, star_off_2_5_14_nm=off, second_weight_lasts_yr=second, bend_sum=s)


def m4():
    # 3.044 less 2.990 + 1.65 x 0.070 below: one kind may lose at most this share before the oldest light
    lost = 3.044 - (2.990 - 1.645 * 0.070)
    T = 2.7255 * (4 / 11) ** (1 / 3) * 1101 * 8.617e-5        # eV
    slow = 3.151 * T / 0.0503                                  # their clocks run slower by this
    t0 = 3.7e5 / (-math.log(1 - lost)) / slow
    if mut('m4'):
        t0 *= 1e6
    c = []
    M = []
    for l in ELL:
        f = lambda x: math.log(life(math.exp(x), l) / (t0 * YR))
        x = brentq(f, math.log(HC / l * .52), math.log(HC / l * 50))
        M.append(math.exp(x) * 1e9)
        c.append(math.exp(x) * l / HC)
    ok = 5e4 < t0 < 1e6 and 0.9e3 < M[0] < 1.25e3 and M[1] < 1
    return ok, dict(share_that_may_go=lost, least_life_yr=t0, hand_over_eV=M, in_units_of_the_bend=c,
        star_asks_eV=[star_hand(1.257e-6, l) * 1e9 for l in ELL])


# ---- light on a cos^2 plane; kinds at depths.  x = depth x heavy field's rest energy
X = np.linspace(-25, 25, 50001)
H = X[1] - X[0]
LS = -np.log(np.cosh(X))
W = np.exp(2 * LS)
IN = np.abs(X) < 20
LN2 = math.log(2)


def ln_n(b, e):
    return (2 * b - 1) * LN2 + betaln(2 * b - e, e)


def ln_o(b1, e1, b2, e2):     # overlap of a left hand at one side with a right hand at the other; e = b - shift
    d, s = (b1 - e1) - (b2 - e2), b1 + b2
    return (s - 1) * LN2 + betaln((s + d) / 2, (s - d) / 2) - .5 * (ln_n(b1, e1) + ln_n(b2, e2))


def rho(b, e):
    return np.exp(2 * b * LS + 2 * (b - e) * X - ln_n(b, e))


def en(r):                   
    # int Q^2/w: what the heavy waves give a charge spread r (its sum nought, or less light's own)
    q = np.cumsum(r) * H
    return float(np.sum(q[IN] ** 2 / W[IN]) * H)


def cost(b):                  # a held spin-half field's own energy, local law (702: 0.95 to 0.97 of it at three)
    x = np.linspace(0, 12, 3001)
    return b ** 5 / (30 * math.pi ** 2) * 2 * np.trapezoid(1 - np.tanh(x) ** 5, x)


def m5():
    a, b = rho(3, 1.5), rho(2, 1.5)
    ks = np.linspace(0.005, 12, 600)
    tot = 0
    for k in ks:
        f = (np.tanh(X) - 1j * k) * np.exp(1j * k * X) / math.sqrt((1 + k * k) * 2 * math.pi) * np.cosh(X)
        c = np.sum(((a - b) * f)[np.abs(X) < 18]) * H
        tot += 2 * abs(c) ** 2 / (1 + k * k)
    tot *= ks[1] - ks[0]
    d = en(a - b)
    same = en(rho(1, 1) - W / 2)
    # past eps = 1/2 the energy runs away with the box: compare two boxes
    r = rho(3, 0.3 if not mut('m5') else 0.9) - W / 2
    q = np.cumsum(r) * H
    box = [float(np.sum((q ** 2 / W)[np.abs(X) < z]) * H) for z in (8, 12)]
    return abs(tot / d - 1) < 0.01 and same < 1e-9 and box[1] / box[0] > 3, dict(
        waves_over_flux=tot / d, light_like_matter=same, grows_with_box=box[1] / box[0])


def even(O, e):
    f = lambda b: ln_o(b, e, b, e) - math.log(O)
    return brentq(f, e + 1e-3, 90) if f(e + 1e-3) > 0 else e


def right(b0, e, O):
    f = lambda b: ln_o(b0, e, b, e) - math.log(O)
    return brentq(f, e + 1e-3, 150) if f(e + 1e-3) > 0 else e


def m6():
    need = {k: even(m / V, .5) for k, m in KIND.items() if k != 't'}
    cap = 1.2 if not mut('m6') else 12
    least = math.exp(ln_o(cap, .5, cap, .5)) * V                  # GeV, the lightest that 702's cap can make
    ok = least > KIND['b'] and 9 < need['e'] < 11 and abs(cost(3) / 2.2 - 1) < .12 and abs(cost(2) / .27 - 1) < .2
    return ok, dict(bulk_mass_asked=need, lightest_at_1p2_GeV=least,
                    thickness_over_l=[HC / 6.67e4 / FOOT, HC / 529 / TOP], cost_at_2_3=[cost(2), cost(3)])


XK, XD = 5.9e-13 * 1e6, 2.5e-13 * 1e6         # TeV^-2, READ, 95 %
GS2, CAB = 0.95, 0.225


def chain(e):
    q1, q2, q3 = even(KIND['u'] / V, e), even(KIND['s'] / V, e), even(KIND['b'] / V, e)
    r = [right(q1, e, KIND['u'] / V), right(q1, e, KIND['d'] / V), right(q2, e, KIND['s'] / V),
         right(q2, e, KIND['c'] / V), right(q3, e, KIND['b'] / V), 1.0]
    lep = [even(KIND[k] / V, e) for k in ('e', 'mu', 'tau')]
    tot = 6 * sum(map(cost, (q1, q2, q3))) + 3 * sum(map(cost, r)) + 3 * sum(map(cost, lep))
    g = 2 / tot                                                   # loops' share of the push at most the whole
    if mut('m7'):
        g = 1.0
    m0 = heavy(FOOT, g) / 1e3
    apart, alone = en(rho(q1, e) - rho(q2, e)), en(rho(q1, e) - W / 2)
    # kaons see the part of the mixing that sits below, charmed mesons the rest: the split that suits us best
    th = CAB / (1 + math.sqrt(XD / XK))
    mk = math.sqrt(GS2 * apart / 3 / XK) * th
    mc = [math.sqrt(GS2 * alone * z ** 2 / (6 * math.pi)) for z in (17, 37)]     # two jets, CMS 2026: against; with
    # right hands only (left hands all at one place): mixing m_d/m_s, no reason for small quark mixing then
    dr = en(rho(r[1], e) - rho(r[2], e))
    mr = math.sqrt(GS2 * dr / 3 / XK) * KIND['d'] / KIND['s']
    f = lambda m: FOOT * (m0 / m) ** 2
    return dict(g=g, heavy_foot_TeV=m0, heavy_top_TeV=m0 * math.sqrt(FOOT / TOP), kaon_TeV=mk, jets_TeV=mc[1],
        jets_weak_TeV=mc[0],
                l_19=f(1.9), l_jets=f(mc[1]), l_jets_weak=f(mc[0]), l_kaon=f(mk), l_right_only=f(mr))


def m7():
    r = {e: chain(e) for e in (0.6, 0.75, 1.0, 1.5, 2.0, 3.0)}
    out = {k: [min(z[k] for z in r.values()), max(z[k] for z in r.values())] for k in r[1.0]}
    out['times_if_share_a_tenth'] = 10 ** -.5
    ok = 1e-9 < out['l_kaon'][1] < 2e-8 and out['l_jets'][1] < 3e-7 and out['l_19'][1] < 5e-6
    return ok, out


def inv_own(M, f=own):        # l at which the bulk's own scale is M (GeV)
    return TOP * (f(TOP) / M) ** 3


def m8():
    need = [1 / math.sqrt(x) for x in (1.8e-17, 4.0e-15, 2.01e-15, 5.9e-13)]     # GeV: C4 im, C4 re, C1 im, C1 re
    if mut('m8'):
        need = [x * 1e3 for x in need]
    l = [inv_own(need[0], ownr), inv_own(need[0])]
    strong = inv_own(need[0] * 4 * math.pi)
    return 5e-5 < l[0] < 2e-4 and 1e-3 < l[1] < 4e-3, dict(
        scale_asked_GeV=need, l_im=l, l_re=[inv_own(need[1], ownr), inv_own(need[1])], l_if_as_strong_as_can_be=strong)


def m9():
    de = 4.1e-30 * 1e-2 / HC                                        # 1/GeV
    me, mmu = 0.511e-3, 0.10566
    a = 1 / 128 / (4 * math.pi)
    M = math.sqrt(a * me / de)                                      # GeV, one loop of light's heavy waves, phase one
    M1 = math.sqrt(me / (16 * math.pi ** 2) / de)                   # a loop of strength one
    if mut('m9'):
        M = M / 30
    l = lambda m: FOOT * (heavy(FOOT) / m) ** 2
    own_ = [math.sqrt(V / de), math.sqrt(math.sqrt(2) * 246.2 / 0.303 / de)]
    shy = 16 * math.pi ** 2 * 2.9e-6 / .303                         # the most, if the electron's tie isn't an accident
    da = 1.96 * 63e-11 + 38e-11
    mg = [mmu * math.sqrt(z / da) for z in (1 / 128 / math.pi, 1 / (8 * math.pi ** 2))]
    ok = 30e3 < M < 50e3 and 4e-7 < l(M) < 8e-7
    return ok, dict(heavy_over_TeV=[M / 1e3, M1 / 1e3], l=[l(M), l(M1)], l_if_five_times_weaker=l(M / math.sqrt(5.1)),
                    ten_times_sharper=l(M * math.sqrt(10)), own_scale_over_GeV=own_, l_own=[inv_own(x) for x in own_],
                    l_own_with_small_tie=[inv_own(x * math.sqrt(shy)) for x in own_], muon_TeV=[x / 1e3 for x in mg],
                    l_muon=[l(x) for x in mg])


def m10():
    # e^2(M) = g5^2 M/2 (whole of sech^2 is 2): the bulk's light, in its own Planck lengths
    e2 = 4 * math.pi / 128
    kap = lambda l, x=e2: 2 * x / (heavy(l) / own(l))
    full = 24 * math.pi ** 3                                        # as strong as a five-dimensional light can be there
    p = slope(kap)
    l = FOOT * (full / kap(FOOT)) ** (1 / p)
    ok = abs(p - 1 / 6) < 1e-9 and 1e-16 < l * (1e6 if mut('m10') else 1) < 1e-13
    return ok, dict(bulk_light=[kap(x) for x in ELL], power=1 / p, l=l, factor_two=2 ** (1 / p),
                    factor_to_reach_foot=(FOOT / l) ** p, strong_force_l=FOOT * (full / kap(FOOT, .95)) ** (1 / p))


def m11():
    al = 1.8e-19 + 1.96 * 2.5e-19
    ld = 2 * al * (1e4 if mut('m11') else 1)                        # alpha goes as heavy field, l^-1/2
    gd = 5.0e-15 + 1.96 * 9.6e-15
    H0 = 6.9e-11
    return ld < 2e-18 and gd / ld > 1e4, dict(l_drift_per_yr=ld, by_G=gd, in_the_sky_s_age=ld * 1.38e10,
                                              one_plus_w=[4 / 3 * ld / H0, 4 / 3 * gd / H0])


def extra(x):                
    # gravity over Newton's less one, x = r/l; the exact law (tensor kept) as a sum over loose waves
    f = lambda m: math.exp(-m * x) / m / (j1(m) ** 2 + y1(m) ** 2)
    cut = [1e-12, 1e-3, .1, 1, 10, 60 / x if x < 1 else 60 / x + 1]
    cut = sorted(set(c for c in cut if c <= max(60 / x, 1e-3))) + [60 / x]
    s = sum(quad(f, a, b, limit=300)[0] for a, b in zip(cut, cut[1:]) if b > a)
    return 8 / (3 * math.pi ** 2) * s


def m12():
    far = extra(60.) / (2 / (3 * 60. ** 2))
    near = extra(2e-3) / (4 / (3 * math.pi * 2e-3)) * (2 if mut('m12') else 1)
    G = 6.6743e-11
    ev = 1.602176634e-19
    me, mmu, mp_, a0 = 9.109e-31, 1.8835e-28, 1.6726e-27, 5.29177e-11
    red = mmu * mp_ / (mmu + mp_)
    e1 = lambda l: G * me * mp_ * 4 * l / (3 * math.pi) * 2 / a0 ** 2 / ev
    amu = a0 * me / red
    e2 = lambda l: G * mmu * mp_ * 4 * l / (3 * math.pi) / 4 / amu ** 2 / ev      # 2s: <1/r^2> = 1/(4 a^2)
    R = 1.2e-15 * 208 ** (1 / 3)
    pb = lambda l: G * (208 * mp_) ** 2 / 2 * 4 * l / (3 * math.pi) * 9 / 4 / R ** 2 / ev
    ok = abs(far - 1) < .02 and abs(near - 1) < .05
    return ok, dict(far=far, near=near, hydrogen_eV=[e1(l) for l in ELL], l_hydrogen=1e-11 / e1(1.0),
                    muonic_eV=[e2(l) for l in ELL], l_muonic=2e-6 / e2(1.0), lead_eV=[pb(l) for l in ELL],
                    l_lead=1e5 / pb(1.0), stronger_at_atom=[4 * l / (3 * math.pi * a0) for l in ELL])


def m13():
    m = 0.93957
    S = math.log(9.0e29 * YR * m / HB)
    r = []
    for l in ELL:
        f = lambda b: 2 * m * math.cosh(b) * l / HC * (b - math.tanh(b)) - S * (1e6 if mut('m13') else 1)
        r.append(math.cosh(brentq(f, 1e-7, 5)) - 1)
    return r[0] < 2e-3 and r[1] < 1e-5, dict(hill=S, over_its_weight_by=r)


def m14():
    m = 1.022e-3
    k = m / math.sqrt(4.2e-7 / 1.2e5)
    l = [HC / k, HC / 17e3]
    at = 1.2e5 * (m * FOOT / HC) ** 2 / (1e20 if mut('m14') else 1)
    return l[0] < 1e-18 and at > 1e6, dict(bend_over_GeV=[k, 17e3], l=l, short_of_foot=[FOOT / x for x in l],
        rate_at_foot=at)


def m15():
    mp_, w0 = 0.93827, 0.13
    A = 2.5
    t = lambda M: HB / (mp_ / (32 * math.pi) * (w0 * A) ** 2 / M ** 4) / YR
    lp = TOP * (2.4e34 / t(own(TOP))) ** -.75
    tn = lambda M: HB / (0.0144 ** 2 / M ** 5) / YR
    ln = TOP * (9.0e29 / tn(own(TOP))) ** -.6
    lv = TOP * (1.1e33 / tn(own(TOP))) ** -.6
    if mut('m15'):
        lp *= 1e12
    dd = lambda M: M ** 5 / 0.25 ** 6 * HB                         # neutron to its opposite
    return lp < 1e-23 and ln < 1e-11, dict(proton_by_habit_yr=[t(own(l)) for l in ELL], l_proton=lp,
                                           neutron_to_loose_hand_yr=[tn(own(l)) for l in ELL], l_neutron=ln,
                                           l_with_pion=lv, to_opposite_s=[dd(own(l)) for l in ELL])


def m16():
    m = 0.938
    s = lambda E: math.sqrt(2 * E * 1e-9 * m) / 1e3                 # TeV
    r = dict(ray_2021_TeV=s(2.44e20), neutrino_2023_TeV=s(2.2e17))
    E = [own(l) ** 2 / (2 * m) * 1e9 for l in ELL]
    r['ray_that_would_reach_own_scale_eV'] = E
    r['energy_where_push_is_met_eV'] = [push(l) ** .5 / (2 * m) * 1e9 for l in ELL]
    new = math.pi * 0.3894 / heavy(TOP) ** 2                        # mb, one part on one part at strength one
    r['one_in'] = 1 / (new * 1e3 / 500) * (1e-9 if mut('m16') else 1)       # some 1,000 parts, air 500 mb
    return E[1] > 1e26 and r['one_in'] > 1e6, r


def m17():
    l = lambda q: TOP * math.sqrt(push(TOP) / q)
    star = 1e18 * 8.98755e16 / 1.602177e-10 * HC ** 3               # GeV^4
    drop = 12 * (HC * 1e15) ** 3
    b = 6.026e18 / 1e15
    if mut('m17'):
        star *= 1e30
    return l(star) > 1e3 and l(drop) > 1e2, dict(star_l=l(star), drop_l=l(drop), field_l=b, star_GeV=star ** .25)


def m18():
    r = []
    for l in (1e-9, 3e-8, 1e-6, 1e-5):
        hand = brentq(lambda M: math.log(life(M, l) / (1e9 * YR)), HC / l * .52, HC / l * 50) * 1e9
        dec = math.log10(l / FOOT)
        c = hand * 1e-9 * l / HC
        off = (1.257e-6 * l / HC) ** 2 / ((c - .5) * (c - 1.5))     # how many times the star's line would have to be off
        r.append(dict(l=l, own_GeV=own(l), push_TeV=push(l) ** .25 / 1e3, heavy_TeV=heavy(l) / 1e3,
                      heavy_if_depths_TeV=120 * math.sqrt(FOOT / l), hand_gone_in_1Gyr_eV=hand, star_off_by=off,
                      gravity_at_25um=2 / 3 * (l / 25e-6) ** 2, higgs_tie_off_sd=dec / math.hypot(1.2, 1.46),
                      moment_over_limit=(38.9 / (heavy(l) / 1e3)) ** 2, kaon_own=(TOP / l) ** (-2 / 3) *
                      (2.357e8 / ownr(TOP)) ** 2, proton_habit_yr=8.7e7 * (TOP / l) ** (4 / 3)))
    ok = r[-1]['gravity_at_25um'] > .1 and r[0]['gravity_at_25um'] < 1e-8 and r[0]['heavy_TeV'] > (1e5 if mut('m18')
        else 900)
    return ok, dict(rows=r)


ROWS = [
 # side, road, seen or assumed, law, power of l, l, honest error, kind, leans on, sharpen and when, how known, check
 ('light', '1/137 as thickness over the bulk light', 'measured 1/137; IF bulk light and bulk gravity give out at one '
     'length',
  'e^2 = g5^2 M/2, g5^2 = 24 pi^3 l5', '1/6', '2e-15 m', 'x64 for each factor 2; 8.3 times brings the foot, 42 the top',
  'D (nothing left of it)', 'heavy field at strength one; l5', 'nothing planned', 'computed', 'm10'),
 ('light', 'steadiness of 1/137', 'measured drift 1.8(2.5)e-19 a year', '1/137 goes as l^-1/2 if ties stay', '-1/2',
  'none; l steady to 1.3e-18 a year (95 %)', '-', 'M (of the drift, not of l)', 'heavy field law', 'better ion clocks, '
  'nuclear clock',
  'computed on READ 2301.03433', 'm11'),
 ('light', 'light on light', 'measured limit', 'B*l = 6.026e18 T m', '-1/2', 'under 1.7 mm', '95 %', 'B upper', 'the '
     'push answers light',
  'see FIELD-ELL-778', 'READ in the record', '-'),
 ('light', 'light held by the bend alone', 'positronium gone unseen under 4.2e-7; Z', 'rate = 1.2e5 (m l)^2', '2',
  'under 3.6e-19 m; 1.2e-20 m', 'order of magnitude', 'D (shut by 2e9 at the foot: light needs its own holder, '
  '675)', 'two extra closed ways',
  '-', 'computed on READ hep-ph/0302205, hep-ex/0609059', 'm14'),
 ('light', 'strongest field, 1e15 T in lead on lead', 'recalled', 'field under B*', '-1', 'under 6 km', 'x3', 'B '
     'upper, idle', 'the push answers light', '-',
  'computed on recalled', 'm17'),
 ('light', "the bulk's own light (606, 823)", 'nothing seen', 'l its wavelength', '1', 'none', '-', 'no road '
     'yet', '606', '-', 'record', '-'),
 ('matter', 'how long the heaviest neutrino lasts', 'hinted, not seen; IF a loosely held hand sits at our plane',
  'rate = m pi/(n Gamma(n)^2) (m l/2)^2n, n = M l - 1/2', '1 (in 1/M)', 'under 0.46 nm (0.01 to 1 billion years: 0.42 '
  'to 0.46)',
  '0.68, 1.1, 2.0 nm if the star is 2, 5, 14 times off; 0.010 to 0.014 if its brake fails', 'I upper',
  "a hand; the star of 1987 (print's toy star and its brake)", 'Euclid with oldest light: 0.03 eV; next near star',
  'computed; hint READ 2612.27357, 2601.04312', 'm3'),
 ('matter', "the sky's own count of neutrinos", '2.990(70) kinds at the oldest light', 'one kind may lose 0.17: life '
     'over 1.7e5 years', '1',
  'hand x l over 3.7 (foot), 19 (top): 1,090 eV; 0.36 eV', 'x3 in life moves it 1 to 2 in 100', 'B lower on hand x l, '
  'not on l', 'a hand',
  'coming oldest-light surveys', 'estimate', 'm4'),
 ('matter', 'nine weights as depths in our plane, two jets',
  'measured jets; IF weights are depths, forces spread as cos^2, loops pay at most the push',
  'bulk masses of 4 to 13 -> strength 1e-5 to 1e-4 -> M^4 = g push/2', '-1/2', 'under 0.2 um', 'x5 either way', 'I '
  'upper',
  'heavy field law; 675; 702', 'HL-LHC: some 1.5 times in M', 'estimate on READ 2603.25458', 'm7'),
 ('matter', 'the same, kaons and charmed mesons', 'measured mixing; the same IF, and left hands of two families '
     'apart', 'the same', '-1/2',
  'under 2 to 7 nm (right hands only: 43 to 138 nm)', 'x5 either way', 'I upper', 'the same root', 'slow: held by '
  'theory',
  'estimate on READ 1812.10913', 'm7'),
 ('matter', "kaons against gravity at the bulk's own scale", 'measured mixing; IF gravity keeps no families and turns '
     'the phase',
  '1/M5^2 < 1.8e-17 /GeV^2', '-1/3', 'under 90 um; 2.2 mm (two usual countings)', '1.1 um if as strong as can be; none '
  'if a law keeps families',
  'I upper', 'l5 alone', 'slow', 'estimate on READ 1812.10913', 'm8'),
 ('matter', "the electron's electric moment, heavy field",
  'measured under 4.1e-30 e cm; IF the ties have a turned phase of order one, strength one', 'd/e = (1/137)/(4 pi) '
  'm/M^2', '-1/2', 'under 0.5 um',
  '0.05 (stronger loop) to 2.8 (looser reading of the limit); 27 times more at the strongest heavy field', 'I '
  'upper', 'heavy field law',
  'ACME III: ten times sharper, in its last stage: 0.05 um', 'estimate on READ 2212.11841', 'm9'),
 ('matter', "the same, the bulk's own scale", 'the same; IF gravity makes it at full strength', 'd/e = '
     'v/M5^2', '-1/3', 'under 2 to 38 um',
  "4 to 65 cm once the electron's own small tie is no accident", 'D (its own weight speaks against the IF)', 'l5 '
  'alone', '-', 'estimate', 'm9'),
 ('matter', "the muon's magnet", 'measured, 38(63)e-11 over the sum', '(1/137)/pi (m/M)^2', '-1/2', 'under 1 to 5 '
     'cm', '95 %',
  'B upper (at strength one)', 'heavy field law', 'theory, not data', 'estimate on READ-A 2505.21476', 'm9'),
 ('matter', 'hydrogen; muonic hydrogen; lead', 'measured lines and weights', 'gravity 4l/(3 pi r) times '
     'stronger', '1', 'under 5e16; 1e16; 2e17 m', 'x10',
  'B upper, idle', 'gravity alone', '-', 'computed on recalled', 'm12'),
 ('matter', 'a neutron slips off', 'none in 9.0e29 years', 'hill 2 M l (b - tanh b)', '-', 'none: it need weigh only '
     '8e-4; 1.3e-6 more in the bulk',
  '-', 'D', 'bend', 'JUNO', 'computed on READ 2609.09037', 'm13'),
 ('matter', "a neutron turns into a loose hand, bulk's own scale", 'none seen; one flash in LZ (2.6 sd)', 'rate = 2e-4 '
     'GeV^6/M5^5', '-1/3',
  'under 5e-13 m; with a pion 7e-15 m', 'x10', 'D (heavies are kept by a law, or by distance)', 'l5; a hand', 'LZ, '
  'JUNO', 'estimate', 'm15'),
 ('matter', 'the proton by habit', 'over 2.4e34 years', 'life goes as M5^4', '-1/3', 'under 1.5e-25 m', 'x30', 'D (the '
     'same)', 'l5', '-', 'estimate', 'm15'),
 ('matter', "the neutrino its own opposite at the bulk's own scale", '0.050 eV', 'v^2/M5', '-1/3', '1.3e-22 '
     'm', '-', 'D', 'l5', '-',
  'record (HAND-884)', '-'),
 ('matter', 'the Higgs tie', "weights of Higgs and top, strong force; IF the Higgs's pull ends at the bulk's own scale",
  'zero of its pull = hbar c/l5', '-1/3', '0.667 nm',
  'powers of ten: 1.2 a sd of the top, 1.5 of the strong force; the top of the window is 2.2 sd off', 'I (one value, '
  'the only one)', 'l5',
  'top and strong force some 8 times better for a factor 2', 'record; error computed', 'm18'),
 ('own scale', 'most energetic rays', '2021 ray, 677 TeV a hit; neutrino of 2023, 20 TeV', 'new hits as '
     'pi/M^2', '1', 'none', 'one hit in 3e7 at the top',
  'D (too rare to show)', 'heavy field law', '-', 'computed', 'm16'),
 ('own scale', 'densest star; hottest drop', '1e18 kg/m^3; 12 GeV/fm^3', 'under the push', '-1', 'under 18 km; 4 '
     'km', 'x2', 'B upper, idle', 'the push',
  '-', 'computed on recalled', 'm17'),
]
HEAD = 'side road seen_or_assumed law power_of_l l honest_error kind leans_on sharpen how_known check'.split()


CHECKS = [('m%d' % (i + 1), f) for i, f in enumerate(
    (m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15, m16, m17, m18))]


def show(x):
    if isinstance(x, dict):
        return '{' + ', '.join('%s: %s' % (k, show(v)) for k, v in x.items()) + '}'
    if isinstance(x, (list, tuple)):
        return '[' + ', '.join(show(v) for v in x) + ']'
    return '%.4g' % x if isinstance(x, (int, float, np.floating)) else str(x)


def main(argv):
    global MUT
    if '--mutants' in argv:
        caught = 0
        for n, f in CHECKS:
            MUT = n
            try:
                ok = f()[0]
            except Exception:                                       # a copy that can't be solved is caught too
                ok = False
            caught += not ok
            print(n, 'caught' if not ok else 'MISSED')
        MUT = None
        print('%d of %d broken copies caught' % (caught, len(CHECKS)))
        return caught != len(CHECKS)
    if '--tsv' in argv:
        print('\t'.join(HEAD))
        for row in ROWS:
            assert len(row) == len(HEAD), row
            print('\t'.join(row))
        return 0
    bad = 0
    for n, f in CHECKS:
        ok, d = f()
        bad += not ok
        print(n, 'ok  ' if ok else 'FAIL', '' if '--selftest' in argv else show(d))
    print('%d of %d checks pass' % (len(CHECKS) - bad, len(CHECKS)))
    return bad > 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
