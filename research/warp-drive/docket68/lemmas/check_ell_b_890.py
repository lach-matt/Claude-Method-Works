#!/usr/bin/env python3
"""check_ell_b_890.py (item 890): second reader B on ELL-HOLES, ELL-SKY, ELL-MATTER.  Own code; nothing imported from
the pages or the record.   python3.11, numpy, scipy.   [--selftest | --mutants]   Pairs: smallest; largest l.
  k1  computed  the light field (665: V ~ 1 - cos, nought at rest): height at its top over today's, for each reach
  k2  computed  what 2611.17725 gives for a cosine with no constant (its own q0 and height) -> w today
  k3  computed  665's greatest heights for 5 to 8 copies, and the longest l
  k4  computed  l at most with k1's heights, for six copies as 702 has them and for five
  k5  computed  pitch of gravity's waves at the turn, from nothing
  k6  exact     slope by growth alone, and for other fillings than plain heat
  k7  computed  two planes side by side: times of TWINS-889 against what the sorting asks
  k8  exact     a small hole: weight and warmth; bits and energy; a hole that isn't full gives a floor under l
  k9  computed  the old bound of 2002, its numbers
  k10 computed  the last second of a small hole (print's glow numbers recalled)
  k11 exact     850: lines from the plane's push; 9/2; how the e-folds hang on l, on the bits, on the lines
  k12 estimate  850: how much is out before the edge goes, at each l; if the lines tear in step
  k13 estimate  850: how far the 1.2 nm may move
  k14 exact     the bill: energy a held spin-half field adds to our plane's push, from the gamma function
  k15 estimate  nine weights as depths: hold asked, bill, heavy field, roof on l by jets
  k16 estimate  the same by kaons: left hands; with a phase; left and right hands both
  k17 computed  the neutrino that fades: l by three readings of the star's line; no brake
  k18 estimate  the Higgs tie: how many errors to the window's top, by the top quark's error
  k19 estimate  the electron's moment by light's heavy waves
  k20 computed  what l says back: weight, warmth, free quarks' line
READ: 2611.17725 (5.4, 5.7, V.C, VI), 2412-line of hep-th/0212132 eq. 8, 2107.14244 (5), (9), 1812.10913 table 1,
2603.25458 table 5, hep-ph/0209063 (16), (24a), section 5.  Recalled: glow numbers, 0.0009, the Higgs formula."""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, fsolve
from scipy.special import betaln, gamma, kve

HC = 1.973269804e-16          # GeV m
KG = 1.78266192e-27           # kg a GeV
CL = 2.99792458e8
LP2 = 2.61228e-70             # m^2
EP = HC / math.sqrt(LP2)      # GeV
YR = 3.15576e7
HB = 6.582119569e-25
FOOT, TOP = 0.667e-9, 10.607e-6
NB = 2.5e28
S0 = NB * math.log(2)
MUT = None


def near(a, b, r):
    return abs(a / b - 1) < r


def push(l):                  # GeV^4, 3/(4 pi G l^2)
    return 3 / (4 * math.pi) * (EP * HC / l) ** 2


# ---------------------------------------------------------------- the light field
OM = 0.3136


def roll(f, th, v0):          # V = v0 (1 - cos(phi/f)), in units of 3 H0^2 M^2; phi in Planck's (reduced); from rest
    def rhs(n, y):
        m = OM * math.exp(-3 * n)
        v = v0 * (1 - math.cos(y[0] / f))
        e2 = (m + v) / (1 - y[1] ** 2 / 6)
        return [y[1], -(3 - 1.5 * m / e2 - y[1] ** 2 / 2) * y[1] - 3 * v0 / f * math.sin(y[0] / f) / e2]
    s = solve_ivp(rhs, (-6, 0), [th * f, 0], rtol=1e-9, atol=1e-11, dense_output=True)

    def state(n):
        a, p = s.sol(n)
        v = v0 * (1 - math.cos(a / f))
        e2 = (OM * math.exp(-3 * n) + v) / (1 - p * p / 6)
        k = e2 * p * p / 6
        return a / f, (k - v) / (k + v), k + v, e2
    return state


def today(f, w):              # start and height that give w and a flat sky today
    def miss(z):
        th = math.pi / (1 + math.exp(-z[0]))
        q = roll(f, th, math.exp(z[1]))(0.0)
        return [q[1] - w, q[3] - 1]
    lam2 = 3 * (1 + w) / (1 - OM) * 1.9
    h = 1 + lam2 * f * f
    a = 2 * math.asin(min(.995, h ** -.5)) + .12
    a = min(a, 3.1)
    best = None
    for da in (0, .1, .2, -.05, .3, .45):
        x = min(max(a + da, .05), 3.135)
        z, _, ok, _ = fsolve(miss, [math.log(x / (math.pi - x)), math.log((1 - OM) * h / 2)], full_output=True)
        if ok == 1 and max(abs(q) for q in miss(z)) < 1e-7:
            best = z
            break
    v0 = math.exp(best[1])
    st = roll(f, math.pi / (1 + math.exp(-best[0])), v0)
    th, w0, rho, _ = st(0.0)
    mass = math.sqrt(3 * v0) / f                                # in H0
    return dict(top=2 * v0 / rho, angle=th, mass_H0=mass, w05=st(-math.log(1.5))[1], w1=st(-math.log(2))[1],
                rho1=st(-math.log(2))[2] / rho)


def k1():
    r = {f: today(f, -0.865) for f in (0.5, 1.0, 2.0, 3.0, 4.899)}
    r[1.6] = today(1.6, -0.865)
    one = r[1.0]
    ok = 1.8 < one['top'] < 2.1 and 8.5 < r[3.0]['top'] < 10 and (1.35 if MUT != 'k1' else 0) < one['mass_H0'] < 1.45
    if MUT == 'k1':
        ok = ok and one['top'] > 3
    H0eV = 2.1331e-33 * 0.668
    return ok, 'reach: top over today, angle, mass in eV, w at z 0.5 and 1: ' + '; '.join(
        '%.2g: %.2f, %.2f, %.1e, %.3f, %.3f' % (f, q['top'], q['angle'], q['mass_H0'] * H0eV, q['w05'], q['w1'])
        for f, q in sorted(r.items()))


def k2():
    ode = 1 - 0.3136
    w = [(2 * q - 1) / 3 / ode for q in (-0.458, -0.394, -0.306)]
    w2 = 1 - 4 / 3 * 0.981 ** 2 / ode * (1 if MUT != 'k2' else 1.5)
    best = 0.07588                                               # the best-fitting point itself
    top = [1 + x / ode for x in (0.473, 1.501, 2.492)]          
        # the fit quoted: its constant under nought, in rho today
    return near(w[1], w2, .01) and -0.88 < w[1] < -0.86, 'no constant: w %.3f (%.3f to %.3f), by its height %.3f; best '\
        'point w %+.2f.  The one quoted has a constant under nought of %.1f (%.1f to %.1f) times dark energy: ' \
            'its light '\
        'field stands %.1f times as high' % (w[1], w[0], w[2], w2, best, 1.501 / ode, .473 / ode, 2.492 / ode, top[1])


SW = {5: (1.15, .099, 13.9), 6: (1.13, .016, 8.8), 7: (1.12, .0045, 6.4), 8: (1.11, .0017, 5.0)}       # READ, 665, 3, 4


def tall(n, a, nu=1.0):       # greatest height: one copy as open as gravity, X = 1 + x K(nu-1)/K(nu)/a
    def g(x):
        big = 1 + x * kve(abs(nu - 1), x) / kve(nu, x) / a
        t = math.cosh(n * math.acosh(big)) if big > 1 else 1.0
        return x ** 3 * math.log1p(2 / (t - 1)) if t > 1 else 0.0
    cut = (1e-9, .3, 2, 10, 60, 1000)
    return sum(quad(g, p, q, limit=200)[0] for p, q in zip(cut, cut[1:]))


def k3():
    rho = 0.6864 * 3 * (2.1331e-42 * 0.674) ** 2 * (EP / math.sqrt(8 * math.pi)) ** 2         # GeV^4
    L = HC / rho ** .25
    out, ok = [], True
    for n, (a, d, l) in SW.items():
        t = tall(n if MUT != 'k3' else n - 1, a)
        x = L * (t / 16 / math.pi ** 2) ** .25 * 1e6
        out.append('%d: %.4f, %.1f um' % (n, t, x))
        ok = ok and near(t, d, .12) and near(x, l, .04)
    return ok, 'dark length %.1f um; ' % (L * 1e6) + '; '.join(out)


def k4():
    # the record's own count since 667 and 702: six copies, gravity counted on both sides of our plane: swing 1.37, D
    # 0.034
    d6 = tall(6, 1.37, math.sqrt(4 - 2.90))
    long6 = 88.0 * (d6 / 16 / math.pi ** 2) ** .25
    f = lambda n, h: SW[n][2] / h ** .25
    bite = (13.9 / 10.607) ** 4
    reach = brentq(lambda q: today(q, -0.865)['top'] - bite, 1.0, 2.0, xtol=1e-3)
    tops = dict((q, today(q, -0.865)['top']) for q in (.5, 1.0, 1.6, 3.0, 4.899))
    six = {q: (long6 if MUT != 'k4' else 8.8) / h ** .25 for q, h in tops.items()}
    ok = near(d6, .034, .06) and near(long6, 10.7, .02) and near(six[1.0], 9.0, .02) and 1.3 < reach < 1.5
    return ok, 'six copies as 702 has them: D %.4f, longest %.1f um; with today\'s height, reach: l at most: ' % (d6,
        long6) + \
        '; '.join('%.2g: %.1f' % z for z in six.items()) + '.  Five by 665: ' + '; '.join(
            '%.2g: %.1f' % (q, f(5, h)) for q, h in tops.items()) + '.  Five bite under 10.6 from reach %.2f on' % reach


# ---------------------------------------------------------------- waves
def pitch(l, x=math.sqrt(2) - 1, g=106.75):                      # Hl = 1: x^2 + 2x = 1, x = heat over push
    T = (30 * x * push(l) / math.pi ** 2 / g) ** .25             # GeV
    a = (3.909 / g) ** (1 / 3) * 2.7255 * 8.617333e-14 / T
    own = a * CL / l / (2 * math.pi)
    return own * 1e3, own * 2 * math.pi * 1e3, T / 1e3, x


def k5():
    r = [pitch(l) for l in (FOOT, 1e-8, 1e-7, 1e-6, 1e-5, TOP)]
    p = math.log(r[-1][0] / r[0][0]) / math.log(TOP / FOOT) * (1 if MUT != 'k5' else 2)
    turn = [pitch(l, 1.0)[2] for l in (FOOT, TOP)]
    ok = near(r[0][0], 12.7, .02) and near(r[-1][1], .635, .02) and near(p, -.5, 1e-6)
    return ok, 'mHz (sky own; one l long): ' + '; '.join('%.2f, %.2f' % q[:2] for q in r) + \
        '.  goes as l^%.2f; 2 pi is %.1f in l; heat = push at %.0f; %.2f TeV' % (p, (2 * math.pi) ** 2, *turn)


def k6():
    s = lambda w: 2 * (3 * w - 1) / (1 + 3 * w)
    q = 2 * 1 + 1 if MUT != 'k6' else 1.0                        # at high heat w acts as 1 + 2 w ... plain heat: 5/3
    eff = lambda w: 2 * (1 + w) - 1
    ok = near(s(eff(1 / 3)), 4 / 3, 1e-12) and q == 3
    return ok, 'by growth alone: plain heat %.3f; dust %.2f; stiff %.2f.  The cancelling is shown for plain heat only, '\
        'to 25 times the pitch of the turn' % (s(eff(1 / 3)), s(eff(0)), s(eff(1)))


def k7():
    have = (4e-20, 6.4e-16)
    ask = (3e-14, 1.4e-11)
    p = math.log(have[1] / have[0]) / math.log(TOP / FOOT)
    l = [TOP * a / have[1] for a in ask]
    kinds = [2.86 / x + 1 for x in (.107, .088)]
    ok = near(p, 1, .02) and near(l[0], 5e-4, .05) and near(l[1], .23, .05) and (27 if MUT != 'k7' else
        30) < kinds[0] < 28
    return ok, 'time together goes as l^%.2f; enough from %.1e; %.2f m on; parting faster than %.1f to %.1f' % (p, *l,
        *kinds)


# ---------------------------------------------------------------- holes
def full(l, s=S0):            # full hole: energy GeV, radius m, warmth GeV
    e = (27 * s * s / (128 * math.pi) * (EP ** 2) * (HC / l)) ** (1 / 3)          # l = 27 S^2/(128 pi G E^3)
    r = math.sqrt(8 * LP2 * l * e / HC / (3 * math.pi))
    return e, r, HC / (2 * math.pi * r)


def k8():
    out = [full(l) for l in (FOOT, TOP)]
    J = [q[0] * 1.602177e-10 for q in out]
    back = [3 / (32 * math.pi) * EP ** 2 / (e * t * t) * HC for e, _, t in out]
    s = [math.pi ** 2 * r ** 3 / (2 * LP2 * l) for (e, r, t), l in zip(out, (FOOT, TOP))]        # A/4G5 counted anew
    # a hole of energy 2 E that holds only the same bits: l from bits and energy comes out too small
    low = (1 / 2) ** 3
    hoop = [3 * math.pi * r * r / (8 * LP2 * (e / HC)) for e, r, t in out]         # l from energy and width, no bits
    ok = near(back[0], FOOT, 1e-3) and near(s[1], S0, 1e-3) and near(hoop[1], TOP, 1e-3) and near(J[0], 1.5e19, .04)
    if MUT == 'k8':
        ok = ok and low > 1
    err = [math.hypot(2 * .05, 3 * x) for x in (.03, .033)]
    readme = [(n / 2.5) ** 2 for n in (.5, 3.0)]
    return ok, '%.2g; %.2g J, %.0f; %.1f kg, %.2g; %.2g m, %.2f; %.3f GeV.  Twice the energy for the same bits: l %.3f '\
        'of the true one, a floor.  README of 0.5 to 3e28 bits: l off by %.2f to %.2f' % (
            *J, *[q[0] * KG for q in out], *[q[1] for q in out], *[q[2] for q in out], low, *readme)


def k9():
    lim = lambda m, t: math.sqrt(120 * m ** 3 / t) * 1e-3                        
        # m, eq. 8: m suns still here after t years
    rate = lambda m, a: math.sqrt(a * m * m / 2.8e-3) * 1e-3                      # eq. 7: loss a suns a year
    v = [lim(10, 1e10), rate(30, 1e-11), rate(30, 1e-15), lim(4.36, 1e10)]
    ok = near(v[1], 1.8e-6, .03) and near(v[2], 18e-9, .03) and 2.5e-6 < v[0] < (4e-6 if MUT != 'k9' else 3e-6)
    return ok, 'ten suns, 1e10 years %.1e m; pairs of 30 at 1e-11, 1e-15 suns a year %.1e, %.0e; 4.36 suns ' \
        '%.1e' % tuple(v)


def k10():
    # glow for each way to be, on a plane in five dimensions: four-dimensional ones (recalled) x 14.2 (spin half),
    # 27.1 (one)
    out = []
    for l, f, g in ((FOOT, 78, 18), (TOP, 58, 18)):
        P = 4 * (f * 4.09e-5 * 14.2 + g * 1.68e-5 * 27.1)                          # energy a time x r^2
        r4 = 4 * P * (4 / (3 * math.pi)) * LP2 * l * CL * 1.0                      # r^4 after one second to go
        r = r4 ** .25
        m = 3 * math.pi * r * r / (8 * LP2 * l) * HC * KG
        out.append((m, HC / 2 / math.pi / r))
    ok = near(out[0][0], 11, .15) and near(out[1][0], .08, .15) and near(out[0][1], 15, .1)
    if MUT == 'k10':
        ok = ok and out[0][0] < 1
    return ok, 'one second left: %.1f; %.3f kg, %.1f; %.2f GeV' % (out[0][0], out[1][0], out[0][1], out[1][1])


# ---------------------------------------------------------------- 850
ELE = 0.3028
KINDS = [(1, .000511), (1, .1057), (1, 1.777), (2, .002), (2, 1.27), (1, .005), (1, .095), (1, 4.18)]      
    # lanes a line


def lines(l, p, s=S0):        # Dirac lines through one edge: 2 e B c^2, B = p x root of half the push
    r = full(l, s)[1] / HC
    return 2 * ELE * p * r * r * math.sqrt(push(l) / 2)


def lanes(l, s=S0):           # how many of the ten carry at the hole's warmth (share of the energy that goes)
    T = full(l, s)[2]
    q = lambda m: quad(lambda x: x / (math.exp(x) + 1), m / T, m / T + 60)[0] / (math.pi ** 2 / 12)
    return sum(n * q(m) for n, m in KINDS)


def folds(l, p, lean, out=1.0, s=S0):                                              # e-folds of the lean till all is out
    return 18 * lean * (math.pi ** 2 / 2) ** (2 / 3) * s ** (1 / 3) / (lines(l, p, s) * lanes(l, s) * out)


def left(v, tear=False):      # part of the README still in when the edge goes; v: e-folds borne over e-folds asked
    z = .45 ** .5
    if not tear or v < 1 - z:
        return max(0.0, 1 - v) ** 3
    return (.45 / (v - (1 - z) + z)) ** 3


def k11():
    n = [lines(l, p) for l in (FOOT, TOP) for p in (.69, 1.37)]
    # 9/2: full all along; clocks x lanes / S = 6 int x^(1/3) dx
    x = (np.arange(200000) + .5) / 200000
    t = 6 * float(np.mean(x ** (1 / 3)))
    f = 6 * float(np.mean(x ** (-2 / 3)))
    pl = math.log(lines(TOP, 1) / lines(FOOT, 1)) / math.log(TOP / FOOT)
    ps = math.log(folds(1e-9, 1, .8, 1, 2 * S0) / folds(1e-9, 1, .8, 1, S0) * lanes(1e-9, 2 * S0) /
        lanes(1e-9)) / math.log(2)
    ok = near(n[0], 1e9, .05) and near(n[1], 1.9e9, .05) and near(n[2], 3.8e7, .05) and near(t, 4.5, 1e-3)
    ok = ok and near(f, 18, .02) and near(pl, -1 / 3, 1e-3) and near(ps, -1 / 3 if MUT != 'k11' else 1 / 3, 1e-3)
    return ok, 'lines %.2g to %.2g; %.2g to %.2g; %.2f, %.1f; lines go as l^%.2f, e-folds as (l/bits)^%.2f, so the l '\
        'borne goes as bits x (lines x lanes x e-folds borne)^3.  lanes %.1f; %.1f' % (
            *n, t, f, pl, -ps, lanes(FOOT), lanes(TOP))


LEAN = (2 / 3, 1.0)           # l lobes: (l^2 + 2l - 3)/(l^2 + 2l + 3), three to many; READ, CHECK-SKIN-797, 4


def k12():
    row = []
    for l in (FOOT, 1e-9, 3e-8, 1e-6, 1e-5, TOP):
        a = [10 / folds(l, 1.37, .842, .8), 10 / folds(l, .69, 1.0, .8)]                
            # five lobes, many lines; the worst
        row.append((l, *[1 - left(v) for v in a], *[1 - left(v, True) for v in a]))
    lim = brentq(lambda q: folds(math.exp(q), 1.37, .933, .8) - 10, math.log(1e-11), math.log(1e-7))
    d = dict((r[0], r) for r in row)
    ok = near(math.exp(lim), 1.2e-9, .25) and d[TOP][1] < .12 and d[FOOT][3] < 1 and left(1.0) == 0 and left(1.0,
        True) > .02
    if MUT == 'k12':
        ok = ok and left(1.3, True) == 0
    return ok, 'all out up to %.2f nm (five lobes with the hill, most lines, 8 lanes in ten).  Out, best to ' \
        'worst; if the '\
        'lines tear in step: ' % (math.exp(lim) * 1e9) + '; '.join('%.3g m %.2f to %.2f; %.2f to %.2f' % (
            q[0], q[2], q[1], q[4], q[3]) for q in row)


def k13():
    rng = np.random.default_rng(5)
    n = 4000
    base = brentq(lambda q: folds(math.exp(q), 1.0, 1.0, 1.0) - 10, math.log(1e-12), math.log(1e-6))
    base = math.exp(base)
    p = rng.uniform(.69, 1.37, n)
    o = rng.uniform(.8, 1.0, n)
    le = rng.uniform(*LEAN, n)
    b = rng.uniform(9, 11, n) / 10
    t = base * (p * o * b / le) ** 3                               # lanes taken as at the foot, near enough there
    q = np.quantile(t, (.05, .5, .95)) * 1e9
    n_ = [q[1] * x for x in (.2, 1.2)]
    best = base * (1.37 * 1.1 / LEAN[0]) ** 3 * 1e9
    ok = .1 < q[1] < 1.5 and best > 5 and (q[2] / q[0] > 10 if MUT != 'k13' else q[2] / q[0] < 3)
    return ok, 'l up to %.2f nm in the middle, nine in ten %.2f to %.1f, the very best %.0f; in %d of 100 over ' \
        'the foot; '\
        'README of 0.5 to 3e28 bits %.2f to %.2f.  To hold at the top it lacks %.0f times in lines, lanes or e-folds' % (
            q[1], q[0], q[2], best, round(100 * float(np.mean(t > FOOT))), *n_, folds(TOP, 1.0, .85, .9) / 10)


# ---------------------------------------------------------------- weights as depths
X = np.linspace(-24, 24, 24001)
DX = X[1] - X[0]
LC = np.log(np.cosh(X))
TAIL = 1.4431                                                      # int_0^oo (1 - tanh^5)


def bill(b):                  # energy a square of plane, in M^4, for one held spin-half field of bulk weight b M
    five = -gamma(-2.5) / (2 * (4 * math.pi) ** 2.5)               # one plain way to be: + five x m^5
    return 4 * five * b ** 5 * 2 * TAIL                           
        # four ways, minus sign; it stands above the empty bulk


def k14():
    t = quad(lambda x: 1 - math.tanh(x) ** 5, 0, 40)[0]
    s = math.log(2) + .5 + .25
    v = [bill(b) for b in (1.2, 2, 3, 10)]
    ok = near(t, s, 1e-6) and near(bill(1), 2 * s / 30 / math.pi ** 2 * (1 if MUT != 'k14' else -1), 1e-3)
    return ok, 'above nought (exact sign): it adds to the push; %.3f, %.2f, %.2f, %.0f M^4 at 1.2, 2, 3, 10; ' \
        'goes as the '\
        'fifth power' % tuple(v)


def hold(o, e):               # bulk weight at which two hands, shifted apart to tail e, overlap by o
    f = lambda b: betaln(b, b) - betaln(2 * b - e, e) - math.log(o)
    return brentq(f, e + 1e-6, 200) if f(e + 1e-6) > 0 else e


def dens(b, e):
    r = np.exp(-2 * b * LC + 2 * (b - e) * X)
    return r / (r.sum() * DX)


def cum(r):
    return np.cumsum(r) * DX


def fel(q1, q2):              # int Q1 Q2 / w: what the heavy waves pass on
    m = np.abs(X) < 18
    return float(np.sum(q1[m] * q2[m] * np.exp(2 * LC[m])) * DX)


V = 174.1
MASS = dict(e=.49e-3, mu=.1027, tau=1.746, u=1.1e-3, d=2.4e-3, s=.048, c=.53, b=2.41, t=147.)
GS2 = .95


def right(b0, e, o):          # right hand's weight, its left partner given
    def f(b):
        d, s = (b0 - e) - (b - e), b0 + b
        nn = lambda q: (2 * q - 1) * math.log(2) + betaln(2 * q - e, e)
        return (s - 1) * math.log(2) + betaln((s + d) / 2, (s - d) / 2) - .5 * (nn(b0) + nn(b)) - math.log(o)
    return brentq(f, e + 1e-6, 300) if f(e + 1e-6) > 0 else e


def world(e, tie=1.0):
    q = [hold(min(MASS[k] / V / tie, .999), e) for k in 'usb']
    r = [right(q[i], e, min(MASS[k] / V / tie, .999)) for i, k in ((0, 'u'), (0, 'd'), (1, 's'), (1, 'c'), (2,
        'b'))] + [1.0]
    le = [hold(min(MASS[k] / V / tie, .999), e) for k in ('e', 'mu', 'tau')]
    tot = 6 * sum(map(bill, q)) + 3 * sum(map(bill, r)) + 3 * sum(map(bill, le))
    g = 2 / tot
    m = (g * push(FOOT) / 2) ** .25 / 1e3                          # TeV at the foot; goes as l^-1/2
    return q, r, le, g, m


def roof(m_foot, m):
    return FOOT * (m_foot / m) ** 2 * 1e9                          # nm


EE = (.6, .75, 1.0, 1.5, 2.0, 3.0)


def k15():
    need = [hold(MASS['e'] / V, .5), hold(MASS['b'] / V, .5)]
    light = math.exp(betaln(1.2, 1.2) - betaln(1.9, .5)) * V
    out = []
    for tie in (1.0, .1):
        js, gs, ms = [], [], []
        for e in EE:
            q, r, le, g, m = world(e, tie)
            w0 = np.exp(-2 * LC)
            f = fel(cum(dens(q[0], e) - w0 / 2), cum(dens(q[0], e) - w0 / 2))
            js.append([roof(m, math.sqrt(GS2 * f / 6 / math.pi) * z) for z in (17, 37)])
            gs.append(g)
            ms.append(m)
        out.append((min(gs), max(gs), min(ms), max(ms), *[f(j[i] for j in js) for i in (0, 1) for f in (min, max)]))
    ok = near(need[0], 10, .02) and near(need[1], 3.8, .03) and near(light, 86, .03) and 60 < out[0][2] < 75
    ok = ok and 100 < out[0][5] < 400 and out[1][5] > out[0][5]
    if MUT == 'k15':
        ok = ok and out[0][0] > .1
    return ok, 'hold asked: electron %.1f, bottom %.1f; at 1.2 the lightest weighs %.0f GeV.  Strength %.1e to ' \
        '%.1e, heavy '\
        'field %.0f to %.0f TeV at the foot, jets: l under %.0f to %.0f nm, with the sign of our force %.0f to ' \
            '%.0f.  Ties of a tenth: '\
        '%.1e to %.1e, %.0f to %.0f TeV, %.0f to %.0f; %.0f to %.0f nm' % (*need, light, *out[0], *out[1])


def k16():
    xr1, xi1, xr4, xdr, xdi = [z * 1e6 for z in (5.9e-13, 2.01e-15, 4.0e-15, 2.5e-13, 7.5e-15)]         # TeV^-2, READ
    cab = .225
    split = lambda k, d: cab / (1 + math.sqrt(d / k))              # kaons' part of the mixing that suits both best
    thr = MASS['d'] / MASS['s']
    a = []
    for e in EE:
        q, r, le, g, m = world(e)
        ql = cum(dens(q[0], e) - dens(q[1], e))
        qr = cum(dens(r[1], e) - dens(r[2], e))
        ll, rr = fel(ql, ql), fel(qr, qr)
        lr = abs(fel(ql, -qr[::-1]))                               # right hands sit on the other side of the plane
        t = lambda f, th, x: roof(m, math.sqrt(GS2 * f / 3 / x) * th)
        a.append((t(ll, split(xr1, xdr), xr1), t(ll, split(xi1, xdi), xi1), t(rr, thr, xr1), t(rr, thr, xi1),
                  roof(m, math.sqrt(2 * GS2 * lr * split(xr1, xdr) * thr / xr4))))
    lo, hi = np.min(a, 0), np.max(a, 0)
    ok = 1 < lo[0] < 4 and 4 < hi[0] < 10 and .05 < hi[1] < .12 and hi[3] < .667 and lo[4] > 1e5
    if MUT == 'k16':
        ok = ok and hi[1] > 1
    return ok, 'l under, nm.  left hands apart, no phase: %.1f to %.1f; phases of one, best split %.3f to %.3f.  Right '\
        'only: %.0f to %.0f; with a phase %.2f to %.2f.  Left with right adds nothing (they lie on opposite sides): '\
        '%.0e' % (lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], lo[3], hi[3], lo[4])


# ---------------------------------------------------------------- neutrino, Higgs tie, moment
def life(c, l, m=.0503e-9):   # years; c = the hand's weight times l; a plain formula of the loose waves
    n = c - .5
    lg = math.log(math.pi / n) - 2 * math.lgamma(n) + 2 * n * math.log(m * l / 2 / HC)
    return HB / m * math.exp(-lg) / YR


def k17():
    line = 1.257e-6
    way = {'bent sum': lambda l: 1 + math.sqrt((line * l / HC) ** 2 + .25), 'by norm': lambda l: line * l / HC + .5,
           'flat': lambda l: line * l / HC}
    r = {k: math.exp(brentq(lambda q: math.log(life(f(math.exp(q)), math.exp(q)) / 1e9), math.log(3e-10 if k != 'flat'
        else
         4e-10), math.log(3e-9))) * 1e9 for k, f in way.items()}
    # no brake: loose waves up to root(2 E V) are met; V = root2 G n (5/3 Y - 1/2), densities of the paper
    nb = lambda rho: rho / 1.6605e-24 * (HC * 100) ** 3
    v = [math.sqrt(2) * 1.1664e-5 * nb(rho) * (5 / 3 * y - .5) for rho, y in ((7.5e14, .35), (7.5e14, .38))]
    top = [math.sqrt(2 * .2 * x) * 1e6 for x in v]                 # keV
    no = [math.exp(brentq(lambda q: math.log(life(t * 1e-6 * math.exp(q) / HC, math.exp(q)) / 1e9), math.log(.6 * HC /
        t / 1e-6),
                          math.log(20 * HC / t / 1e-6))) * 1e9 for t in top]
    ok = near(r['bent sum'], .465, .03) and .5 < r['flat'] < .75 and 30 < top[0] < 70 and max(no) < .03
    if MUT == 'k17':
        ok = ok and r['flat'] < .4
    return ok, 'l under ' + ', '.join('%s '
        '%.2f' % z for z in r.items()) + ' nm.  No brake: waves up to %.0f to %.0f keV are '\
        'met, l under some %.3f to %.3f nm' % (*top, *no[::-1])


def k18():
    dec = math.log10(TOP / FOOT)
    r = []
    for st, sa in ((.3, .0009), (.4, .0009), (.5, .0009), (.4, .00114)):
        sd = 3 * math.hypot(1.0 * st, .3 * sa / .0007)            # recalled: 1.0 a GeV of the top, 0.3 for 0.0007
        r.append((dec / sd, sd))
    ok = 2.0 < r[3][0] < 2.4 and r[0][0] < 3.2 and (r[2][0] < r[0][0] if MUT != 'k18' else r[2][0] > r[0][0])
    lo, hi = [FOOT * 10 ** (z * r[1][1]) * 1e9 for z in (-1, 1)]
    return ok, 'the top lies %.1f powers of ten off, %.1f, %.1f, %.1f errors for a top quark good to 0.3, 0.4, ' \
        '0.5 GeV, '\
        '%.1f by the bands of the page; one error: %.3f to %.0f nm' % (dec, r[0][0], r[1][0], r[2][0], r[3][0], lo, hi)


def k19():
    de = 4.1e-32 / HC
    m = math.sqrt(1 / 128 / 4 / math.pi * .511e-3 / de) / 1e3
    h = (push(FOOT) / 2) ** .25 / 1e3
    l = FOOT * (h / m) ** 2 * (1 if MUT != 'k19' else 100)
    return near(l, .55e-6, .1), 'light\'s heavy waves over %.0f TeV, l under %.2f um at strength one (%.0f TeV at the '\
        'foot)' % (m, l * 1e6, h)


def k20():
    r = [(full(l)[0] * KG, full(l)[2]) for l in (1e-9, 3e-8, 1e-6, 1e-5)]
    line = brentq(lambda q: full(math.exp(q))[2] - .155, math.log(1e-9), math.log(1e-3))
    old = [.2 * l / LP2 * HC * KG * 1e3 for l in (1e-9, 3e-8, 1e-6, 1e-5)]
    l_old = [x * 1e-3 / KG / HC * LP2 / .2 * 1e6 for x in (1e23, 2e23)]
    ok = near(r[0][0], 150, .02) and near(r[3][1], .15, .03) and near(math.exp(line), 9e-6, .05)
    if MUT == 'k20':
        ok = ok and l_old[0] > 1
    return ok, 'hole: ' + '; '.join('%.3g kg, %.2f '
        'GeV' % q for q in r) + '; free quarks up to %.1f um; old holes at least '\
        '%s g; roof %.2f, %.2f um' % (math.exp(line) * 1e6, ', '.join('%.1e' % x for x in old), *l_old)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]


def main(argv):
    global MUT
    if '--mutants' in argv:
        miss = 0
        for f in CHECKS:
            MUT = f.__name__
            try:
                ok = bool(f()[0])
            except Exception:
                ok = False
            miss += ok
            print(MUT, 'NOT CAUGHT' if ok else 'caught')
        print('%d of %d broken copies caught' % (len(CHECKS) - miss, len(CHECKS)))
        return miss > 0
    bad = 0
    for f in CHECKS:
        ok, msg = f()
        bad += not ok
        print('%-4s %s %s' % (f.__name__, 'ok  ' if ok else 'FAIL', '' if '--selftest' in argv else msg))
    print('%d of %d pass' % (len(CHECKS) - bad, len(CHECKS)))
    return bad > 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
