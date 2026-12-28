#!/usr/bin/env python3
"""hand_884.py (item 884, the neutrino's other hand in our own bulk).  Own code; nothing is imported from the record.
  t1  exact     one plane, hand held by an edge M: the weight's law; it knows tie and bulk pixel only as tie^2 x l5
  t2  exact     a hand with no edge of the right sense, or with a plain rest energy: the neutrino weighs nought (ranks)
  t3  computed  the ways a hand can be ours: rest energy, reach, share in our plane's thickness, tie, at both ends of l
  t4  computed  roads from the weights to l: plain leak; own opposite; ties of the nine charged kinds; how many hit
  t5  computed  the tie counted in our own Planck length: the hand's rest energy, the same at every l
  t6  computed  the weights: least sums by order, room for the lightest, rest energies if one tie serves all
  t7  estimate  hands made by the tie in a hot start: the held one; the loose waves above M (one number for all l, all T)
  t8  estimate  made by the bulk's gravity; by a light of the count, far-reaching or heavy; heat of full seas
  t9  exact     an even heat makes hands and opposites evenly, to second order in the tie; what breaks it
  t10 exact     a loose hand can't settle on a plane by itself; how rarely heat catches one; where it is after a time
  t11 exact     two turned planes: how a held hand goes over; the times; what the Sun and a far star say
  t12 exact     a slow neutrino is half hand; how many such hands are at home, against what the half asks
  t13 computed  one hand, four places: what each asks, and whether one rest energy serves
  t14 computed  633's fermion and the hand: rest energies, gravity's running, the hands' unrest on our plane
  t15 exact     loose while hotter than its rest energy, held after: what is made on each side of that mark
  t16 computed  a neutrino's life with a held hand in the bend; what a loss of the oldest neutrinos would say of l
  t17 exact     which hand leaves the bulk's shape just as it is; how far ours is off
  t18 computed  the count kept or broken: how many times more waves; my rate and the print page's
READ in the record: l, 1.3 keV and 0.09 eV (CHECK-NEUTRON-866), 0.107 kinds (853), heavy field 1.1e6; 8.9e3 GeV (659),
  what our plane bears 1,330; 10.5 TeV (BIRTH-730), radius from N = 2.5e28 bits (834), 0.082 eV (PRINT-881, extract).
Recalled: rates (0.01 y^2 T), 106.75 kinds, 130 GeV for the hot rule, ties of the charged kinds, the Sun's 1e-12 eV^2.
python3.11, numpy, scipy.   [--selftest | --mutants | --tsv]    Pairs: smallest; largest l.
"""
import math
import os
import random
import sys
from fractions import Fraction as F

import numpy as np
from scipy.optimize import brentq

HC = 1.973269804e-16                                   # GeV m
HB = 6.582119569e-25                                   # GeV s
C = 2.99792458e8
LP2 = 2.61228e-70                                      # m^2
MPL = HC / math.sqrt(LP2)                              # GeV
V = 174.1                                              # GeV
Z3 = 1.2020569031595942
ELL = (0.667e-9, 10.607e-6)
L5 = tuple((LP2 * x) ** (1 / 3) for x in ELL)          # m, the bulk's pixel
l5 = tuple(x / HC for x in L5)                         # 1/GeV
RH = tuple(1.515e9 * x for x in L5)                    # radius of the README's hole, m
MH = (1.1e6, 8.9e3)                                    # GeV, heavy field
BEARS = (1.33e6, 1.05e4)                               # GeV, fourth root of our plane's push
D21, D31 = 7.5e-5, 2.53e-3                             # eV^2
M2, M3 = math.sqrt(D21) * 1e-9, math.sqrt(D31) * 1e-9  # GeV, lightest nought
STAR, SUNM = 1.257e-6, 0.09e-9                         # GeV: the hand's least rest energy: star 1987; Sun, largest l
HOT = 130.0                                            # GeV, where the hot rule stops
G0 = 106.75
DE = (2.24e-12) ** 4                                   # GeV^4
AGE = 4.35e17                                          # s
TIES = dict(e=0.511e-3, mu=0.10566, tau=1.77686, u=2.16e-3, d=4.7e-3, s=0.0935, c=1.273, b=4.183, t=172.6)
MUT = None
OUT = {}


def mut(n):
    return MUT == n


def pr(a, f='%.2g'):
    return '; '.join(f % x for x in a)


# ----------------------------------------------------------------------------------------------- t1, t2, t11: the law
def sweep(mu, left, segs, right):
    """R' = -mR + mu L, L' = mL - mu R.  ('L', g2): our neutrino, L jumps by g2 R/mu; ('R', g2): theirs, R by -g2 L/mu"""
    k = math.sqrt(left * left - mu * mu)
    R, L = (1.0, -mu / (k - left)) if left < 0 else (mu / (k + left), 1.0)
    for a, b in segs:
        if a == 'L':
            L += b * R / mu
        elif a == 'R':
            R -= b * L / mu
        else:
            k = math.sqrt(a * a - mu * mu)
            c, s = math.cosh(k * b), math.sinh(k * b) / k
            R, L = R * (c - a * s) + L * mu * s, L * (c + a * s) - R * mu * s
    k = math.sqrt(right * right - mu * mu)
    r, q = (1.0, mu / (k + right)) if right > 0 else (-mu / (k - right), 1.0)
    return R * q - L * r


def roots(f, lo, hi, n=4000):
    g = np.geomspace(lo, hi, n)
    v = [f(x) for x in g]
    return [brentq(f, a, b, xtol=1e-15) for a, b, x, y in zip(g, g[1:], v, v[1:]) if x * y < 0]


def weight(g2, M):
    """held by an edge M (both sides): m^2 = g2 (M + sqrt(M^2 - m^2))/2, g2 = tie^2 v^2 l5"""
    m2 = g2 * M
    for _ in range(400):
        m2 = g2 * (M + math.sqrt(max(M * M - m2, 0))) / 2
    return math.sqrt(m2)


def t1():
    bad = 0
    for M, g2 in ((1.0, 0.01), (1.0, 0.3), (2.0, 1.1)):
        r = roots(lambda u: sweep(u, -M, [('L', g2)], M), 1e-4, M * 0.99999)
        w = weight(g2, M) * (1.01 if mut('t1') else 1)
        bad += not (len(r) == 1 and abs(r[0] / w - 1) < 1e-8)
    top = weight(2.0 - 1e-9, 1.0)                       # at g2 = 2M the neutrino is as heavy as its hand and runs off
    # tie and pixel can't be told apart: same tie^2 l5, other tie, other l5
    a = weight((3e-5 * V) ** 2 * l5[0], 1.3e-6)
    b = weight((3e-5 * math.sqrt(l5[0] / l5[1]) * V) ** 2 * l5[1], 1.3e-6)
    return bad == 0 and abs(top - 1) < 1e-3 and abs(a / b - 1) < 1e-12, dict(
        law='m^2 = tie^2 v^2 l5 (M + sqrt(M^2 - m^2))/2: three cases by the full equations', top=top, same=a / b)


def rank(rows):
    rows, r = [list(x) for x in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c] != 0:
                q = rows[i][c] / rows[r][c]
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def t2():
    rnd = random.Random(884)
    left = {}
    for sense in (1, 0, -1):                            # hand kept; plain rest energy, no edge; edge of the other sense
        for _ in range(12):
            n = rnd.randint(4, 7)
            nl, nr = (n, n + 1) if sense == 1 else (n, n) if sense == 0 else (n + 1, n)
            if mut('t2'):
                nr = n + 1
            rows = [[F(rnd.choice((-1, 1)) * rnd.randint(1000, 99999)) if 0 <= c - r <= 1 or (sense == -1 and r - c == 1)
                     else F(0) for c in range(nr)] for r in range(nl)]
            rows.append([F(rnd.randint(1, 9999)) if c in (n // 2, n // 2 + 1) else F(0) for c in range(nr)])
            free = len(rows) - rank(rows)               # left hands with no weight, the bulk's own kept one included
            left.setdefault(sense, set()).add(free - (nl - min(nl, nr)))
    # and by the full equations: no state under the gap but the weightless one
    none = [roots(lambda u: sweep(u, a, [('L', 0.3)], b), 1e-6, 0.999) for a, b in ((1.0, 1.0), (1.0, -1.0))]
    ok = left == {1: {0}, 0: {1}, -1: {1}} and none == [[], []]
    return ok, dict(weightless_neutrinos_by_sense=left, other_states=none)


# ------------------------------------------------------------------------------------------------ t3 to t6: the weights
def tie_for(m, M, i):
    return m / (V * math.sqrt(l5[i] * M))


def t3():
    rows = {}
    as_z = [(0.033 / V) ** 2 / l5[i] for i in (0, 1)]
    for name, M in (('as other matter, by the heavy field', MH), ('by an edge, as close as z(n) asks', as_z),
                    ('as loose as the star allows', (STAR, STAR)),
                    ('spread as gravity is', [HC / x for x in ELL])):
        share = [-math.expm1(-2 * M[i] / MH[i]) for i in (0, 1)]
        rows[name] = dict(M=M, reach=[HC / x for x in M], share=share, tie=[tie_for(M3, M[i], i) for i in (0, 1)])
    if mut('t3'):
        rows['as loose as the star allows']['tie'] = [1.0, 1.0]
    loose = rows['as loose as the star allows']['tie']
    need = M3 / V                                       # what has to be explained
    leak = [need / x for x in loose]
    dec = [math.log10(x) / math.log10(need) for x in leak]
    # on another plane 1.2 radii off, tie one: how heavy it must be for the tail to give 0.05 eV
    tail = [brentq(lambda M: math.sqrt(M * l5[i]) * math.exp(-M * 1.2 * RH[i] / HC) / need - 1, 1.0 / (RH[i] / HC),
                   1e4 / (RH[i] / HC)) for i in (0, 1)]
    under_tau = [TIES['tau'] / V / x for x in loose]
    ok = 1200 < as_z[0] < 1340 and 45 < as_z[1] < 56 and 4e-5 < loose[0] < 6e-5 and 8e-6 < loose[1] < 1.2e-5 \
        and 0.5 < dec[1] < dec[0] < 0.7 and 300 < tail[0] < 450
    return ok, dict(rows=rows, need=need, leak=leak, part_of_the_powers=dec, tail=tail, under_tau=under_tau)


def ell_of(l5m):
    return l5m ** 3 / LP2


def roads(m, tie):
    """three laws, each gives l from a weight and a tie"""
    grav = LP2 / (m / (tie * V)) ** 2                   # m = tie v sqrt(l5/l): (l5/l) = (LP2/l^2)^(1/3)
    a = math.sqrt(LP2) / (m / (tie * V)) ** 3
    b = ell_of(2 * m / (tie * V) ** 2 * HC)             # own opposite: m = tie^2 v^2 l5/2
    c = ell_of((m / (tie * V)) ** 2 / STAR * HC)        # held at the star's edge
    return (a, b, c) if grav else None


def t4():
    plain = roads(M3, 1.0)[0]
    check = V * math.sqrt((LP2 * plain) ** (1 / 3) / plain)
    if mut('t4'):
        check *= 3
    habit = ell_of(M3 / V ** 2 * HC)                    # own opposite, by the bulk's own scale, strength one
    kappa = [M3 / (V ** 2 * x) for x in l5]
    pairs = [math.sqrt(2 * M3 / (V ** 2 * x)) for x in l5]
    tau = roads(M3, TIES['tau'] / V)[1]
    mu = 0.5 * TIES['mu'] ** 2 * (LP2 * tau) ** (1 / 3) / HC
    hits, all_l = [], []
    for k, w in TIES.items():
        for name, m in (('m3', M3), ('m2', M2)):
            for law, x in zip(('as gravity', 'own opposite', 'star edge'), roads(m, w / V)):
                all_l.append(math.log10(x))
                if ELL[0] <= x <= ELL[1]:
                    hits.append((law, k, name, x))
    all_l.sort()
    core = all_l[len(all_l) // 10: -(len(all_l) // 10)]
    luck = len(all_l) * 0.8 * math.log10(ELL[1] / ELL[0]) / (core[-1] - core[0])
    ok = abs(check / M3 - 1) < 1e-6 and 100 < plain < 1e4 and habit < 1e-20 and 0.5e-9 < tau < 2e-9 and M2 / mu > 20 \
        and len(hits) < 2.5 * luck + 3
    return ok, dict(plain_leak_m=plain, over_balances=plain / 14.6e-6, habit_m=habit, kappa=kappa, tie_with_pairs=pairs,
                    tau_nm=tau * 1e9, second_short_by=M2 / mu, tried=len(all_l), hits=hits, luck=luck)


def t5():
    M = [(m / V) ** 2 * MPL * 1e9 for m in (M3, M2)]    # eV, at a tie of one in our own Planck length
    if mut('t5'):
        M = [x * 100 for x in M]
    lost = lambda m, mm: m * m / (4 * mm * mm)          # noqa: E731  part of a neutrino that is in the depth
    cap = (0.5e-5) ** 2 / 2                             # the star's line, READ in the record
    one = sum(w * lost(m, M[0] * 1e-9) for w, m in ((0.303, M2), (0.0222, M3))) / cap
    line = math.sqrt(sum(w * m * m for w, m in ((0.303, M2), (0.0222, M3))) / (4 * cap)) * 1e9
    return 900 < M[0] < 1150 and abs(line / 1257 - 1) < 0.02 and 1 < one < 3, dict(
        eV=M, reach_nm=HC / (M[0] * 1e-9) * 1e9, over_the_stars_line=one, line_eV=line)


def t6():
    s = lambda a: a + math.sqrt(a * a + D21) + math.sqrt(a * a + D31)                                # noqa: E731
    inv = lambda a: a + math.sqrt(a * a + D31) + math.sqrt(a * a + D31 - D21)                        # noqa: E731
    top = brentq(lambda a: s(a) - 0.082, 0, 0.1)
    gap = D31 / D21 * (3 if mut('t6') else 1)
    M1 = 5.0
    M = [M1 * (top ** 2 + d) / top ** 2 for d in (0, D21, D31)]
    ok = 0.058 < s(0) < 0.060 and 0.098 < inv(0) < 0.102 and abs((M[2] - M[0]) / (M[1] - M[0]) - gap) < 1e-6
    return ok, dict(least_sum=(s(0), inv(0)), lightest_under=top, steps=gap, heaviest_over_lightest=M[2] / M[0])


# ------------------------------------------------------------------------------------------------- t7 to t9: hot start
def growth(T):
    return 1.66 * math.sqrt(G0) * T * T / MPL


KAP = 0.01 * 2.356 / math.pi + 2.356 / (16 * math.pi ** 2)   # scatterings, and two falling together, over all waves


def waves(M, T, m=M3):
    """loose waves made in one growth of e, over one full sea of hands: rate KAP g5^2 T^2, g5^2 = (m/v)^2/M"""
    return KAP * (m / V) ** 2 / M * T * T / growth(T)


def sea():
    return 0.75 * Z3 / math.pi ** 2 / (2 * math.pi ** 2 / 45 * G0)       # one kind, one sign, per disorder


BS = 6.1e-10 * (2 * Z3 / math.pi ** 2) / (2 * math.pi ** 2 / 45 * 3.909)
ASK = 79 / 28 * BS                                                       # the count to be parted, per disorder


def t7():
    x2k2 = np.trapezoid([x * x * bessk2(x) for x in np.linspace(1e-6, 40, 40001)], np.linspace(1e-6, 40, 40001)) / 2
    held = 0.01 * (M3 / V) ** 2 * HOT / growth(HOT)
    one = [waves(STAR, T) for T in (HOT, 1e4, 1e6)]
    folds = [math.log(b / HOT) for b in BEARS]
    made = [one[0] * f for f in folds]
    eps = [ASK / (2 * sea() * x) for x in made]
    top = [STAR * x / (ASK / (2 * sea())) for x in made]
    early = [STAR * x * 0.047 / 0.107 * 1e9 for x in made]
    if mut('t7'):
        one[1] *= 7
    ok = abs(x2k2 / 2.356 - 1) < 0.01 and max(one) / min(one) - 1 < 1e-9 and held < 1e-10 and 1e-4 < one[0] < 1e-2 \
        and eps[0] < 1e-3 and top[1] > 0.01
    return ok, dict(held_only=held, a_growth_of_e=one[0], growths=folds, made=made, asked=ASK / (2 * sea()),
                    unevenness_asked=eps, heaviest_hand_GeV=top, early_sky_asks_eV=early,
                    heat_in_kinds=[x * 0.047 * 1.5 for x in made])


def bessk2(x):
    from scipy.special import kn
    return kn(2, x)


def t8():
    grav = [(BEARS[i] * l5[i]) ** 6 * MPL / (1.66 * math.sqrt(G0) * BEARS[i]) for i in (0, 1)]
    heat = (10.75 / G0) ** (4 / 3)
    if mut('t8'):
        heat = (10.75 / G0)
    warm = (10.75 / G0) ** (1 / 3)
    tnu = 2.7255 * (4 / 11) ** (1 / 3)
    kinds = G0 * (3 * heat / 0.107) ** (3 / 4)
    fill = 0.107 / (3 * heat)
    # a light of the count: far-reaching, a^2 T against growth at 1 MeV with 10.75 kinds; heavy: 0.1 T^5/(M/g)^4
    al = math.sqrt(1.66 * math.sqrt(10.75) * 1e-3 / MPL)
    ag = 0.9383 ** 2 / MPL ** 2
    heavy = [(0.1 * b ** 5 / growth(b)) ** 0.25 for b in BEARS]
    ok = max(grav) < 1e-10 and 0.045 < heat < 0.049 and 3 * heat > 0.107 and al / ag > 1e20 and heavy[1] > 1e6
    return ok, dict(gravity=grav, one_full_sea=heat, three=3 * heat, warmth_over_neutrinos=warm, kelvin=warm * tnu,
                    kinds_needed=kinds, fill_allowed=fill, far_light_over_gravity=al / ag,
                    against_allowed=al / ag / 1.6e-13, heavy_light_GeV=heavy)


def t9():
    rng = np.random.default_rng(884)
    n, top = 5, 2
    H, A = {}, {}
    z = lambda: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))                               # noqa: E731
    for q in range(0, top + 1):
        h = z()
        H[q] = (h + h.conj().T) / 2
        H[-q] = H[q].conj()
    H[0] = np.real(H[0]).astype(complex)                # the mirror turns count and time: H(-q) = H(q)*
    for q in range(1, top + 1):                         # A[q] takes the count from q to q - 1; mirror: A[1-q] = A[q]^T
        A[q] = z()
        A[1 - q] = A[q].T
    if mut('t9'):
        A[0] = z()
    eig = {q: np.linalg.eigh(H[q]) for q in H}

    def out(sign, bias=0.0, x=0.7):
        """hands (sign 1) or opposites (-1) given off, each line weighed by a smooth function of its energy"""
        tot = 0.0
        for q in H:
            r = q - sign
            if r not in H:
                continue
            B = A[q] if sign == 1 else A[q + 1].conj().T
            ea, ua = eig[q]
            eb, ub = eig[r]
            amp = np.abs(ub.conj().T @ B @ ua) ** 2
            w = np.exp(-(ea - bias * q))[None, :]
            tot += float((amp * w * np.exp(-x * (ea[None, :] - eb[:, None]) ** 2)).sum())
        return tot
    even = [out(1, x=x) / out(-1, x=x) - 1 for x in (0.0, 0.3, 0.7, 2.0)]
    lean = [(out(1, b) - out(-1, b)) / (out(1, b) + out(-1, b)) / b for b in (1e-3, 1e-2)]
    phases = float(np.abs(np.imag(H[1])).max())
    ok = max(abs(x) for x in even) < 1e-9 and phases > 0.1 and 0.05 < abs(lean[0]) < 3 \
        and abs(lean[0] / lean[1] - 1) < 0.05
    nxt = [(M3 / V) ** 2 / STAR * b / (8 * math.pi ** 2) for b in BEARS]       # tie^2 l5 T over a loop
    return ok, dict(next_order=nxt, hands_over_opposites_less_one=even, with_a_steady_lean_per_unit=lean,
                    lean_asked=[t7()[1]['unevenness_asked'][i] for i in (0, 1)] if not MUT else None)


# ---------------------------------------------------------------------------------------- t10, t11: where a hand goes
def t10():
    # along the plane energy and push are both kept, so E^2 - p^2 is: loose M^2 + k^2, held m^2 < M^2
    rnd = random.Random(1)
    worst = min((M * M + rnd.uniform(0, 50) ** 2) / (rnd.uniform(0, 0.999) * M) ** 2 for M in (0.3, 1, 7) for _ in
                range(200))
    if mut('t10'):
        worst = 0.5
    # caught by a hot plane like ours in one crossing: made per time = caught x those that would cross in full heat
    n4 = 2 * 0.75 * Z3 / math.pi ** 2
    x = np.linspace(1e-6, 60, 60001)
    n5 = 4 * (2 * math.pi ** 2) / (2 * math.pi) ** 4 * np.trapezoid(x ** 3 / (np.exp(x) + 1), x)
    caught = [KAP * (M3 / V) ** 2 / STAR * b * n4 / (n5 * 4 / (3 * math.pi)) for b in BEARS]
    down = [math.log(C * AGE / e) for e in ELL]                    # depth in l after a time t, by our clock: ln(ct/l)
    off = [e / C for e in ELL]
    return worst > 1 and max(caught) < 1e-12 and 80 < down[0] < 84 and 71 < down[1] < 75, dict(
        least_ratio=worst, caught=caught, depth_now_in_l=down, depth_now_m=[a * b for a, b in zip(down, ELL)],
        first_l_down_s=off)


def split(M, D):
    """two turned edges D apart: the weight that joins the two held hands: d = M exp(-sqrt(M^2 - d^2) D)"""
    return brentq(lambda d: math.log(M / d) - math.sqrt(M * M - d * d) * D, M * math.exp(-M * D) * 0.5, M * (1 - 1e-12))


def t11():
    M, D, g2 = 1.0, 6.0, 0.0009
    d = split(M, D)
    if mut('t11'):
        d *= 2
    bare = roots(lambda u: sweep(u, -M, [(M, D)], -M), 1e-5, 0.9)
    both = roots(lambda u: sweep(u, -M, [('L', g2), (M, D), ('R', g2)], -M), 1e-3, 0.9)
    m = weight(g2, M)
    ok = len(bare) == 1 and abs(bare[0] / d - 1) < 1e-6 and len(both) == 2 and abs((both[1] - both[0]) / d - 1) < 0.02 \
        and abs((both[0] + both[1]) / (2 * m) - 1) < 0.01
    # times: weights m +- d/2, so a neutrino is on the other plane after pi hbar E/(m d)
    as_z = [(0.033 / V) ** 2 / l5[i] for i in (0, 1)]
    rest = {}
    for far in (1.2, 2.0, 3.7):
        x = [as_z[i] * far * RH[i] / HC for i in (0, 1)]
        rest[far] = (x[0], math.pi * HB / (as_z[0] * math.exp(-x[0])))
    cross = [far * RH[i] / C for far in (1.2, 3.7) for i in (0, 1)]
    sun = 1e-12 / (2 * M2 * 1e9)                                   # eV
    lens = math.log(STAR * 1e9 / sun)
    star = 4 * math.pi * 1e7 / (3.086e20 / (HC * 1e9))              # eV^2, 10 MeV from 10 kpc
    far = math.log(STAR * 1e9 / (star / (2 * M3 * 1e9)))
    old = math.log(STAR / (math.pi * HB / AGE))
    beside = []
    for i in (0, 1):
        dist = 1.2 * RH[i] / HC
        beside.append(brentq(lambda x: math.log(x * 1e9 / sun) - x * dist, 5 / dist, 200 / dist))
    # a loose hold with a turned plane beside it: held only by k = 2 M^2 D, so it lets go
    go = [HC / (2 * STAR ** 2 * 1.2 * RH[i] / HC) for i in (0, 1)]
    return ok, dict(let_go_reach_m=go, join=d, weights=both, at_rest_s=rest, cross_s=cross, sun_eV=sun,
                    nm=[k * HC / STAR * 1e9 for k in (lens, far, old)], far_star_eV2=star, always_beside_GeV=beside)


def t12():
    t = 8.617333e-5 * 2.7255 * (4 / 11) ** (1 / 3)                  # eV
    p = 3.151 * t
    part = lambda m: 0.5 * (1 - p / math.hypot(p, m * 1e9))         # noqa: E731
    if mut('t12'):
        part = lambda m: 0.5 * (1 + p / math.hypot(p, m * 1e9))     # noqa: E731
    parts = [part(M3), part(M2), part(1e-15)]
    hands = 112 * (parts[0] + parts[1])
    half = 0.7e-10 * 411
    full = 2 * 0.75 / 2 * 3.909 / G0 * 411                          # a full sea of hands, one kind, both signs, per cm^3
    return 0.47 < parts[0] < 0.5 and parts[2] < 1e-3 and hands / half > 1e9 and abs(half / full * 4e8 - 1) < 0.05, dict(
        hand_in_each=parts, per_cm3=hands, half_per_cm3=half, times=hands / half, one_in=full / half,
        hot_rule_one_in=full / (0.7e-10 * 411) / (ASK / BS * 6.1 / 0.7))


def t13():
    z = 0.033
    full = [(z / V) ** 2 / l5[i] for i in (0, 1)]                   # tie one
    top = t7()[1]['heaviest_hand_GeV'] if MUT != 't7' else (1, 1)
    # one rest energy M for both: z's hand must outweigh z's neutrino, whatever the tie
    tie = [math.sqrt(2 * z * z / (t + math.sqrt(t * t - z * z)) / l5[i]) / V if t > z else None
           for i, t in enumerate(top)]
    if mut('t13'):
        top = [x * 1e6 for x in top]
    clash = [full[i] / top[i] for i in (0, 1)]
    eps = [z / t for t in top]
    made = [waves(full[i], BEARS[i]) * math.log(BEARS[i] / full[i]) for i in (0, 1)]
    short = [ASK / (2 * sea()) / x for x in made]
    ours = [tie_for(M3, full[i], i) for i in (0, 1)]
    return min(clash) > 100 and max(short) > 100, dict(
        z_at_tie_one=full, most_for_the_half=top, apart=clash, one_sided_at_33_MeV=eps, z_tie_then=tie,
        made_with_z_hand=made, short_by=short, our_tie=ours)


def t14():
    run = lambda m: -m * (m - 1) * (m * m - m - 3) / 2              # noqa: E731  FERMION-633's law
    if mut('t14'):
        run = lambda m: 0.0                                         # noqa: E731
    at = [STAR * e / HC for e in ELL]
    want = 1.6726 * HC / 21.5e-6 * 1e9                              # eV: 633's best, by its own l
    three = 2.23024 * HC / 23.4e-6 * 1e9
    need = [2.23 * HC / e * 1e9 for e in ELL]
    unrest = 3 * STAR ** 4 / (16 * math.pi ** 2) / DE               # for each unit of the logarithm
    ok = abs(run(1.6726) - 135 / 128) < 1e-3 and at[0] > 4 and want < 0.02 and unrest > 1e20 and run(at[0]) < -50
    return ok, dict(hand_in_1_over_l=at, best_633_eV=(want, three), sun_over_it=SUNM * 1e9 / want,
                    star_over_it=STAR * 1e9 / want, most_that_mends_eV=need, runs=[run(x) for x in at],
                    three_over_gravity=3 * run(at[0]) / (135 / 128), unrest_over_dark_energy=unrest)


def t15():
    M = (STAR, 0.014, 1270.0)
    out = {}
    for x in M:
        above, below = waves(x, 10 * x), 0.01 * (M3 / V) ** 2 * max(x, HOT) / growth(max(x, HOT))
        out[x] = (above, below, above / below)
    if mut('t15'):
        out[STAR] = (1e-12, 1.0, 1e-12)
    # held part of what is made at warmth T: M against T, whatever the tie
    part = [0.01 * x / (KAP * 1e4 + 0.01 * x) for x in M]
    return all(v[2] > 0.1 for v in out.values()) and part[0] < 1e-8, dict(loose_held=out, held_part_at_10_TeV=part)


# ------------------------------------------------------------------------------- t16 to t18: beside the print page
GYR = 3.156e16                                                      # s


def life(M, ell, m=M3):
    """the bend lets even a heavy hand's neutrino run off in the end: p^2 = m^2 x K(n+1)/(2 n K(n)), n = M l - 1/2"""
    from scipy.special import jv, yv
    n, y = M * ell / HC - 0.5, m * ell / HC
    a = float(yv(n, y))
    if not abs(a) < 1e150:
        return math.inf
    return HB / m * math.pi * n * (float(jv(n, y)) ** 2 + a * a)


def in_depth(M, ell):
    """part of the first kind's neutrino that a hot star finds out in the depth, over the star's line"""
    n = M * ell / HC - 0.5
    x = (0.303 * M2 ** 2 + 0.0222 * M3 ** 2) * (ell / HC) ** 2
    return x / (4 * n * (n - 1)) / ((0.5e-5) ** 2 / 2) if n > 1 else math.inf


def hold_for(ell, t):
    return brentq(lambda M: math.log(life(M, ell) / t), 1.6 * HC / ell, 60 * HC / ell)


def t16():
    # by another road: the hill it has to get through, 2 M l (ln(2M/m) - 1), against the full law
    M, e = 1.2e-6, ELL[0]
    n = M * e / HC - 0.5
    hill = 2 * n * (math.log(2 * n * HC / e / M3) - 1)
    full = math.log(life(M, e) * M3 / HB)
    need = [[hold_for(x, t * GYR) for t in (0.01, 1)] for x in ELL]
    top = {}
    for k in (1, 2, 5, 14):                            # how far the star's line may be off
        top[k] = [brentq(lambda x: math.log(in_depth(hold_for(x, t * GYR), x) / k), 0.12e-9, 5e-9) * 1e9
                  for t in (0.01, 1)]
    over = [in_depth(need[i][1], ELL[i]) for i in (0, 1)]
    own = (M3 / V) ** 2 * MPL                          # t5's hand, 1.02 keV
    red = own / math.sqrt(8 * math.pi)                 # by the other usual Planck length
    lead = [brentq(lambda x: math.log(life(own, x) / (t * GYR)), 0.4e-9, 5e-9) * 1e9 for t in (0.01, 1)]
    second = life(need[0][1], ELL[0], M2) / GYR
    if mut('t16'):
        full /= 2
    ok = abs(full / hill - 1) < 0.05 and 1.0e-6 < need[0][0] < need[0][1] < 1.4e-6 and top[1][1] < top[5][1] < 2 \
        and over[1] > 1e6 and 0.6 < lead[0] < lead[1] < 1.2
    return ok, dict(hill=(hill, full), hand_keV=[[x * 1e6 for x in a] for a in need], over_star=over,
                    l_at_most_nm=top, with_own_planck_tie_nm=lead, second_kind_Gyr=second,
                    lead_over_star=in_depth(own, lead[1] * 1e-9), other_planck_length=(red * 1e6, in_depth(red, 4e-9)),
                    stays_Gyr_at_1257_eV=[life(STAR, x) / GYR if x < 1e-8 else math.inf for x in (0.667e-9, 1e-9, 2e-9)])


def t17():
    """does a hand spoil the bulk's shape?  Its energy has to lie in the depth just as gravity does: exp((3/l - 2M) y)"""
    fits = 1.5                                         # M l at which the profile is flat: the hand spread as gravity is
    slope = lambda Ml: 3 - 2 * Ml                      # noqa: E731
    if mut('t17'):
        fits = 1.0
    G = 1 / MPL ** 2
    cm = 0.01 / HC                                     # 1/GeV
    now = 0.5 * 112 * (M3 + M2) / cm ** 3              # GeV^4, the hands in our slow neutrinos
    hot = [t7()[1]['made'][i] / 9 * 2 * 7 / 8 / G0 for i in (0, 1)] if MUT != 't7' else (1, 1)
    mis = [8 * math.pi * G * now * (e / HC) ** 2 * (STAR * e / HC) for e in ELL]
    worst = [6 * h for h in hot]                       # start: our plane's own push in heat, of it a growth's hands
    return slope(fits) == 0 and max(mis) < 1e-50, dict(fits_exactly_at_Ml=fits, ours_Ml=[STAR * e / HC for e in ELL],
                                                       misfit_now=mis, slope_change_at_the_start=worst)


def t18():
    """count kept: tie^2 l5 v^2 = m^2/M.  Count broken by the hand: 2m.  So so many times more waves"""
    more = 2 * STAR / M3
    kept = waves(STAR, 1e4)
    if mut('t18'):
        more = 1e-3
    theirs = (M3 / V) ** 2 * 2.435e18 / (math.pi * 1.3e-6)
    conv = (8 * math.pi) ** (1 / 6) * math.sqrt(2)     # their tie against mine
    return more > 1e4 and more * kept > 1, dict(times_more=more, seas_a_growth=(kept, more * kept),
                                                print_a_growth=theirs,
                                                apart=theirs / kept, tie_convention=conv, in_l=conv ** 6,
                                                tau_tie_theirs_pm=t4()[1]['tau_nm'] * 1e3 / conv ** 6)


CHECKS = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18]


def tsv():
    r = {f.__name__: f()[1] for f in CHECKS}
    rows = [('what', 'smallest l', 'largest l', 'unit', 'how sure', 'check')]

    def two(what, a, unit, sure, chk):
        rows.append((what, '%.3g' % a[0], '%.3g' % a[1], unit, sure, chk))

    def one(what, a, unit, sure, chk):
        rows.append((what, '%.3g' % a, '%.3g' % a, unit, sure, chk))
    for k, v in r['t3']['rows'].items():
        two('hand held ' + k + ': rest energy', v['M'], 'GeV', 'computed', 't3')
        two('  reach', v['reach'], 'm', 'computed', 't3')
        two('  part of it within our plane', v['share'], '', 'computed', 't3')
        two('  tie for 0.0503 eV', v['tie'], '', 'computed', 't3')
    one('weight over the Higgs value, to be explained', r['t3']['need'], '', 'computed', 't3')
    two('the most a leak explains, as a factor', r['t3']['leak'], '', 'computed on READ 1.3 keV', 't3')
    two('the same, as a part of the powers of ten', r['t3']['part_of_the_powers'], '', 'computed', 't3')
    two('tie under the tau\'s, at best', r['t3']['under_tau'], 'times', 'computed', 't3')
    two('hand on another plane 1.2 radii off, tie one: rest energy', r['t3']['tail'], 'GeV', 'computed', 't3')
    q = r['t4']
    one('l if the leak is gravity\'s and the tie one', q['plain_leak_m'], 'm', 'computed; out', 't4')
    one('l if own opposite by the bulk\'s scale', q['habit_m'], 'm', 'computed; out', 't4')
    two('own opposite: strength asked', q['kappa'], '', 'computed', 't4')
    two('own opposite by a loose hand: tie asked', q['tie_with_pairs'], '', 'computed', 't4')
    one('l if own opposite with the tau\'s tie', q['tau_nm'] * 1e-9, 'm', 'computed; second weight fails', 't4')
    one('  second weight short by', q['second_short_by'], 'times', 'computed', 't4')
    one('laws tried', q['tried'], '', 'count', 't4')
    one('  in the window', len(q['hits']), '', 'count', 't4')
    one('  by luck', q['luck'], '', 'estimate', 't4')
    for law, k, name, x in q['hits']:
        one('  hit: %s, tie of %s, for %s' % (law, k, name), x, 'm', 'computed', 't4')
    one('hand with a tie of one in our own Planck length: rest energy', r['t5']['eV'][0], 'eV', 'computed', 't5')
    one('  loss in the star of 1987 over its line', r['t5']['over_the_stars_line'], 'times', 'estimate', 't5')
    one('least sum of weights, normal order', r['t6']['least_sum'][0], 'eV', 'computed', 't6')
    one('least sum of weights, turned order', r['t6']['least_sum'][1], 'eV', 'computed', 't6')
    one('lightest one under (sum under 0.082)', r['t6']['lightest_under'], 'eV', 'computed', 't6')
    q = r['t7']
    one('held hands made by the tie, over a full sea', q['held_only'], '', 'estimate', 't7')
    one('loose waves at 1.3 keV in one growth of e', q['a_growth_of_e'], 'full seas',
        'estimate, 5 times either way', 't7')
    two('  all, down to 130 GeV', q['made'], 'full seas', 'estimate', 't7')
    one('  asked, if all of one sign', q['asked'], 'full seas', 'computed', 't7')
    two('  unevenness asked', q['unevenness_asked'], '', 'estimate', 't7')
    two('  heaviest hand that could do it, all of one sign', q['heaviest_hand_GeV'], 'GeV', 'estimate', 't7')
    two('  heat', q['heat_in_kinds'], 'kinds', 'estimate', 't7')
    two('  early sky asks a rest energy over', q['early_sky_asks_eV'], 'eV', 'estimate', 't7')
    q = r['t8']
    two('hands made by the bulk\'s gravity', q['gravity'], 'full seas', 'estimate', 't8')
    one('heat of one full sea', q['one_full_sea'], 'kinds', 'computed', 't8')
    one('heat of three', q['three'], 'kinds', 'computed', 't8')
    one('warmth of such hands today', q['kelvin'], 'K', 'computed', 't8')
    two('heavy light of the count: full seas if weight over strength is under', q['heavy_light_GeV'], 'GeV',
        'estimate', 't8')
    q = r['t10']
    two('loose hand caught by a hot plane in one crossing', q['caught'], '', 'estimate', 't10')
    two('depth today of a hand let go at the start', q['depth_now_m'], 'm', 'exact in the bulk at rest', 't10')
    two('time to the first l down', q['first_l_down_s'], 's', 'exact', 't10')
    q = r['t11']
    two('c(n) 1.2 radii off: time across, loose', q['cross_s'][:2], 's', 'exact', 't11')
    two('c(n) 3.7 radii off: time across, loose', q['cross_s'][2:], 's', 'exact', 't11')
    for k, v in q['at_rest_s'].items():
        one('held as close as z(n) asks, %.1f radii off: time over, at rest' % k, v[1], 's',
            'computed, smallest l', 't11')
    two('c(n) always 1.2 radii off: hand has to weigh over', q['always_beside_GeV'], 'GeV', 'estimate', 't11')
    one('nearest lasting turned twin plane, by the Sun (1.3 keV)', q['nm'][0] * 1e-9, 'm', 'estimate', 't11')
    one('  a star 10 kpc off would tell to', q['nm'][1] * 1e-9, 'm', 'estimate', 't11')
    q = r['t12']
    one('hand in a slow neutrino of 0.050 eV', q['hand_in_each'][0], '', 'exact law', 't12')
    one('hands at home that way', q['per_cm3'], 'a cm^3', 'computed', 't12')
    one('the half asks', q['half_per_cm3'], 'a cm^3', 'computed', 't12')
    q = r['t13']
    two('hand for z(n), tie one', q['z_at_tie_one'], 'GeV', 'computed', 't13')
    two('  over the most that makes our half', q['apart'], 'times', 'estimate', 't13')
    two('  hands too few by, if z(n)\'s hand is ours', q['short_by'], 'times', 'estimate', 't13')
    q = r['t14']
    two('hand of 1.3 keV', q['hand_in_1_over_l'], '1/l', 'computed', 't14')
    one('633\'s fermion at its own l', q['best_633_eV'][0], 'eV', 'computed', 't14')
    one('three hands\' unrest over our dark energy', q['unrest_over_dark_energy'], 'times', 'estimate', 't14')
    q = r['t16']
    two('hand by which the heaviest neutrino is gone in 0.01 Gyr', [x[0] for x in q['hand_keV']], 'keV',
        'computed', 't16')
    two('hand by which it is gone in 1 Gyr', [x[1] for x in q['hand_keV']], 'keV', 'computed', 't16')
    two('  the star of 1987 then over its line by', q['over_star'], 'times', 'estimate', 't16')
    for k, v in q['l_at_most_nm'].items():
        one('l at most, if gone in 1 Gyr and the star\'s line is off by %d' % k, v[1] * 1e-9, 'm', 'estimate', 't16')
    two('l, if gone in 0.01; 1 Gyr with the 1.02 keV hand', [x * 1e-9 for x in q['with_own_planck_tie_nm']], 'm',
        'lead on a lead (not a pair in l)', 't16')
    two('hand and the bulk\'s shape: misfit now', r['t17']['misfit_now'], '', 'estimate', 't17')
    one('count broken: times more loose waves', r['t18']['times_more'], 'times', 'computed', 't18')
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'HAND-884.tsv'), 'w') as fh:
        fh.write('\n'.join('\t'.join(x) for x in rows) + '\n')
    print(len(rows) - 1, 'rows')


def main():
    global MUT
    if '--tsv' in sys.argv:
        return tsv()
    if '--mutants' in sys.argv:
        good = 0
        for f in CHECKS:
            MUT = f.__name__
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError, TypeError):
                caught = True
            good += caught
            print(f.__name__, 'caught' if caught else 'NOT CAUGHT')
        print('%d of %d caught' % (good, len(CHECKS)))
        return good != len(CHECKS)
    good = 0
    for f in CHECKS:
        ok, o = f()
        good += bool(ok)
        print(f.__name__, 'pass' if ok else 'FAIL')
        if '--selftest' not in sys.argv:
            for k, v in o.items():
                print('    ', k, v)
    print('%d of %d pass' % (good, len(CHECKS)))
    return good != len(CHECKS)


if __name__ == '__main__':
    sys.exit(main())
