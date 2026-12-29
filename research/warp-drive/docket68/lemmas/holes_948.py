#!/usr/bin/env python3
"""holes_948.py -- item 948: small and old black holes as evidence of what lies around us (HOLES-948.md, .tsv,
Holes948.lean)
Own code.  The glow is solved here (g01).  The list of merged pairs, gw948.tsv, was read by program out of the tables
printed
in 2108.01045, 2111.03606, 2508.18082, 2605.27225 and 2612.23563 (348 events; GW170817 isn't in them).
Recalled: the shape of the wave detectors' noise, the wave's shape (2007), the fit for how loud a pair is by its lie.
Run: --selftest, --mutants (each check with one thing broken must fail), --words (the page's numbers), --lean, --show"""
import math, os, sys
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.special import hankel1, hankel2
from scipy.stats import chi2, poisson
HERE = os.path.dirname(os.path.abspath(__file__))
G, C, HB, KB, EV = 6.6743e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
GEV, YR, PC, SUN, AU = 1e9 * EV, 3.15576e7, 3.0856775814913673e16, 1.98841e30, 1.495978707e11
HC = HB * C / GEV                                                                  # GeV m
ELL = (0.667e-9, 10.607e-6)
README, WRITE = (8.5e-18, 2.1e-16), (0.2e-6, 0.2e-3)                               # rec: width, quickest write
# rec: extra heat allowed, a sky like ours
AGE, EXTRA, SKY = 13.8e9 * YR, 0.107, 7.45
# unseen matter here; on the whole, kg/m3
RHO, RDM = 0.4 * GEV / C**2 * 1e6, 2.25e-27
RSKY = 4.4e26
near = lambda a, b, t: abs(a - b) <= t * abs(b)

# ---------------------------------------------------------------------------------------------- the glow, solved
def lets(n, kind, l, w):
    """share of a wave that a hole's hill lets by; n=2 our small hole, n=1 a plain one; Runge-Kutta in the slowed
    length"""
    r, h, far = 1 + 1e-5, 0.01, (60.0 if n == 2 else 160.0)
    F = lambda r: 1 - r**-n
    def V(r):
        f, fp = 1 - r**-n, n * r**(-n - 1.0)
        if kind == 0: return f * (l * (l + 1) / r**2 + fp / r)
        if kind == 1: return f * l * (l + 1) / r**2
        if kind == 'B': return f * ((l * (l + 2) + .75) / r**2 + 2.25 / r**4)
        q = math.sqrt(f); return (l * q / r)**2 + f * l * (fp / (2 * q) / r - q / r**2)
    y, z = 1 + 0j * w, -1j * w
    D = lambda y, z, r: (z, (V(r) - w * w) * y, F(r))
    while r < far:
        a = D(y, z, r); b = D(y + h/2*a[0], z + h/2*a[1], r + h/2*a[2]); c = D(y + h/2*b[0], z + h/2*b[1], r + h/2*b[2])
        d = D(y + h*c[0], z + h*c[1], r + h*c[2])
        y, z, r = (v + h/6*(a[i] + 2*b[i] + 2*c[i] + d[i]) for i, v in enumerate((y, z, r)))
    x = r + math.log(r - 1) if n == 1 else r + .5 * math.log((r - 1) / (r + 1))
    nu, X, e = {0: l + .5, 1: l + .5, 'B': l + 1.0, 'h': l - .5}[kind], w * x, 1e-5
    g = lambda H, X: np.sqrt(np.pi * X / 2) * H(nu, X)
    h1, h2 = g(hankel1, X), g(hankel2, X)
    d1, d2 = ((g(H, X + e) - g(H, X - e)) / (2 * e) * w for H in (hankel1, hankel2))
    return 1 / np.abs((y * d1 - z * h1) / (h2 * d1 - d2 * h1))**2

W, _S = np.linspace(.03, 2.6, 66), {}
DEG = {0: (range(0, 5), lambda l: 2*l + 1), 1: (range(1, 6), lambda l: 2*l + 1), 'h': (range(1, 6), lambda l: 2*l),
       'B': (range(0, 5), lambda l: (l + 1)**2)}
def glow(n, kind, x=0.0):
    """power of one state of one kind, in hbar c^2/width^2; x: its rest energy over the hole's heat (waves above it
    only)"""
    if (n, kind) not in _S: _S[n, kind] = sum(DEG[kind][1](l) * lets(n, kind, l, W) for l in DEG[kind][0])
    T, sg = n / (4 * math.pi), 1 if kind == 'h' else -1
    lo = max(x * T, W[0])
    if lo >= W[-1]: return 0.0
    ww = np.linspace(lo, W[-1], 1200); y = np.interp(ww, W, _S[n, kind] * W / (np.exp(W / T) + sg))
    return float(np.trapezoid(y, ww) / (2 * math.pi))
LOW = [(1, 2, 0), ('h', 6, 0), ('h', 4, .511e-3), ('h', 4, .10566), ('h', 4, 1.777)]
QUARK = [('h', 12, m) for m in (2e-3, 5e-3, .095, 1.27, 4.18, 172.6)] + [(1, 16, 0), (1, 6, 80.4), (1, 3, 91.2), (0,
    1, 125.)]
_K = {}
def sky(T, s=1.0, n=2):
    """what all kinds of a sky like ours carry off at warmth T, GeV; s: the root of its gravity over ours (its rest
    energies
    read s times ours from here)"""
    k = (round(math.log(T), 2), s, n)
    if k not in _K:
        t = math.exp(k[0]); _K[k] = sum(g * glow(n, kd, m*s/t) for kd, g, m in LOW + (QUARK if t > .155*s else [(0, 3,
            .138)]))
    return _K[k]
# gravity's waves (rec: 1.48 plain ones)
bulk = lambda: 1.48 * glow(2, 'B')
weight = lambda r, ell: 3 * math.pi * C**2 * r * r / (8 * G * ell)
warm = lambda r: HC / (2 * math.pi * r)
rate = lambda ell: 16 * G * HB * ell / (3 * math.pi * C**2)                        # width^4 = rate x count x time left
def width(t, ell, count):
    """width with t seconds left; count(T, r): what all kinds in it carry off"""
    r4, ts = 0.0, np.concatenate([[0], np.geomspace(1e-14, 1, 260)]) * t
    for a, b in zip(ts[:-1], ts[1:]):
        r = max(r4**.25, 1e-23); r4 += rate(ell) * (b - a) * count(warm(r), r)
    return r4**.25
ours_n = lambda N: (lambda T, r: N * sky(T) + bulk())
def end(ell, N, t=1.0):
    r = width(t, ell, ours_n(N)); T = warm(r); p = sky(T)
    return dict(r=r, T=T, M=weight(r, ell), share=p / (N * p + bulk()), light=weight(r,
        ell) * C**2 * p / (N * p + bulk()))
def still(ell, N):
    r = 1e-13
    for _ in range(60): r = math.sqrt(r * (rate(ell) * AGE * (N * sky(warm(r)) + bulk()))**.25)
    return weight(r, ell), r, warm(r) * 1e6

# ---------------------------------------------------------------------------------------------- merged pairs
MPC = 1e6 * PC
_z = np.geomspace(1e-4, 3, 2400); _E = np.sqrt(.315 * (1 + _z)**3 + .685); _H = 67.4e3 / MPC
_D = cumulative_trapezoid(C / (_H * _E), _z, initial=0) + C / _H * _z[0]; _DV = 4 * math.pi * _D**2 * C / (_H * _E)
_f = np.geomspace(20, 2000, 900); _x = _f / 215.
_N = 1e-49 * (_x**-4.14 - 5 * _x**-2 + 111 * (1 - _x**2 + _x**4 / 2) / (1 + _x**2 / 2))
def loud(M):
    n, m = .25, math.pi * M * G * SUN / C**3
    fm, fr, s, fc = ((a*n*n + b*n + c) / m for a, b, c in ((.2974, .04481, .09556), (.59411, .089794, .19111),
                     (.50801, .077515, .022369), (.84845, .12828, .27299)))
    A = np.where(_f < fm, (_f/fm)**(-7/6), np.where(_f < fr, (_f/fm)**(-2/3),
        (fr/fm)**(-2/3)*(s*s/4)/((_f-fr)**2 + s*s/4)))
    A[_f > fc] = 0
    A = A * math.sqrt(5/24) / math.pi**(2/3) * (M * n**.6 * G * SUN / C**3)**(5/6) * fm**(-7/6) * C
    return 2 * math.sqrt(np.trapezoid(A * A / _N, _f))
_V = {}
def reach(mc, part=.75, grow=2.7):
    """room and time in which a pair of chirp weight mc is heard; pairs more frequent once as (1 + z)^grow, 0 for
    never"""
    k = (round(math.log(mc), 3), part, grow)
    if k not in _V:
        z, d = _z[::12], _D[::12]; w = np.array([10 * (1 + a) * b / (part * loud(mc * 4**.6 * (1 + a))) for a,
            b in zip(z, d)])
        y = np.clip(1 - w, 0, 1); p = .374222*y**2 + 2.04216*y**4 - 2.63948*y**8 + 1.223258*y**10
        _V[k] = float(np.trapezoid(_DV[::12] * (1 + z)**(grow - 1) * p, z))
    return _V[k]
LIST = [l.split('\t') for l in open(os.path.join(HERE, 'gw948.tsv')).read().split('\n')[1:] if l]
MC = np.array([float(l[3]) for l in LIST]); M1 = np.array([float(l[4]) for l in LIST]); M2 = np.array([float(l[5])
    for l in LIST])
LO, HI, MID = 7.2, 9.6, 8.2
pile = lambda R: int(((MC >= LO / R) & (MC < HI / R)).sum())
# at most so many, 95 in 100, if n are seen
top = lambda n: chi2.ppf(.95, 2 * n + 2) / 2
def most(R, part=.75, all_theirs=True, grow=2.7):
    """the most a sky of gravity R may weigh in matter (ours 1) if it makes and pairs its holes as we do: every pair
    in the
    place where its pile would lie is given to it"""
    n = pile(R); return (top(n) if all_theirs else n) / (pile(1) * R * reach(MID / R, part, grow) / reach(MID, part,
        grow))
def both(R):
    """Q2: pairs as frequent once as ours were, or no more than now; the least and the most of the two, two detectors
    each"""
    v = [most(R, p, True, g) for g in (0, 2.7) for p in (.75, 1.)]; return min(v), max(v)
def heard(R, Wt, mc, base):
    """how many of a sort that we've heard base times at chirp mc a neighbour would have given"""
    return base * Wt * R * reach(mc / R) / reach(mc)

# ---------------------------------------------------------------------------------------------- the checks
def g01(m=0):
    a = [glow(1, 0), glow(1, 'h'), glow(1, 1)]; b = [glow(2, k) for k in (0, 'h', 1, 'B')]
    if m: a[1] *= 1.1
    return all(near(x, y, .01) for x, y in zip(a, (2.98e-4, 1.64e-4, 6.74e-5))) and near(b[3] / b[0], .40, .03), \
        'a state of a plain hole %.3g %.3g %.3g (known 2.98e-4, 1.64e-4, 6.74e-5); of ours: plain %.3g matter ' \
        '%.3g light %.3g, in the bulk %.3g (known: 0.40 of plain)' % (*a, *b)
def g02(m=0):
    a = bulk() / (bulk() + sky(1e4)); d = sky(1e4) / (4 * glow(2, 'h')); d4 = sky(1e4, 1., 1) / (4 * glow(1, 'h'))
    if m: a *= 2
    return near(a, .0059, .02) and near(sky(1e4), .261, .01) and 20 < d4 < 30, \
        'a sky like ours, hot: %.4f; gravity into the bulk %.2f in 100; one sky is worth %.0f pairs of hands ' \
        '(Dirac) in ours, %.0f in a plain hole' % (sky(1e4), 100 * a, d, d4)
def g03(m=0):
    t = {(i, N): end(e, N) for i, e in enumerate(ELL) for N in (1, 2, 8, 80, 1000)}
    if m: t[0, 1]['T'] *= 1.1
    return near(t[0, 1]['T'], 14.9, .02) and near(t[0, 1]['M'], 10.6, .03) and near(t[1, 1]['T'], 1.35,
        .02) and near(t[1, 1]['M'], .081, .03), \
        'last second (rec 15 GeV, 11 kg; 1.35 GeV, 0.08 kg): ' + '; '.join('%d,%d: %.3g GeV %.3g kg share %.3g light '
            '%.2g J' % (i, N, v['T'], v['M'], v['share'], v['light']) for (i, N), v in t.items())
def g04(m=0):
    e = ELL[0]; free = lambda N: (lambda T, r: N * sky(T))
    a, b, c = width(1, e, free(4)), width(1, 4 * e, free(1)), width(1, 2 * e, free(2)); d = width(1,
        e * (1.2 if m else 1), free(2)) / width(1, e, free(1))
    return near(a, b, 1e-9) and near(a, c, 1e-9) and near(d, 2**.25,
        .01), 'four skies at one l, or one at four times l: %.6g, %.6g m wide, the same curve; one sky more: %.3f ' \
            'of the warmth' % (a, b, 1 / d)
def g05(m=0):
    e, out = ELL[0], []
    for N in (1, 5):
        r1, r2 = width(1.0, e, ours_n(N)), width(1.001, e, ours_n(N)); pace = math.log(r2 / r1) / .001
        T = warm(r1) * GEV; M = weight(r1, e); p = M * HB * C**2 * pace / (2 * math.pi**2 * T * T) * (2 if m else 1)
        out.append(p / (N * sky(warm(r1)) + bulk()))
    return all(near(x, 1,
        .02) for x in out), 'count by weight, warmth and pace over the true one: %.4f, %.4f' % tuple(out)
def g06(m=0):
    s = lambda X: (sky(1.) + X) / (sky(.05) + X); un = [(sky(T) + sky(T,
        math.sqrt(.12))) / (2 * sky(T)) for T in (.03, .08, .12, .5)]
    a = [s(0), s(sky(1.)), s(9 * sky(1.))]
    if m: a[0] *= 1.2
    left = [1 / (rate(e) / (HC / (2 * math.pi * .155))**4 * (sky(.15) + bulk())) / 1.0 for e in ELL]
    return near(a[0], 4.9, .02) and un[1] > 2 and un[3] < 1.15, \
        'pace from 50 MeV to 1 GeV: ours x %.2f; with as many dark kinds beside x %.2f; nine times as many x ' \
        '%.2f; a sky of R 0.12 beside us at 30, 80, 120, 500 MeV: %.2f %.2f %.2f %.2f of a twin; 155 MeV is ' \
        'passed %.2g s; %.2g s before the end' % (*a, *un, *left)
def g07(m=0):
    def b(d):
        x = np.linspace(math.sqrt(max(1.0000001 - d*d, 1e-9)), 8,
            60001); u = 1 / (x*x + d*d); return np.min(x * (1 + u)**2 / (1 - u))
    a = [(b(d) / b(1e-4))**2 for d in (.5, .8, .99)]; x = np.linspace(1e-6, 1,
        10); u = 1 / (x*x + (1.0 if m else 1.21)); gone = np.min(np.where(u < 1, x * (1 + u)**2 / np.where(u < 1,
            1 - u, 1), 99))
    return near(a[0], .956, .01) and near(a[2], .811,
        .01) and gone < 1e-4, 'share of a sheet 0.5, 0.8, 0.99 off the middle: %.3f %.3f %.3f of a full one; past ' \
            'the edge none' % tuple(a)
def g08(m=0):
    e, out = ELL[0], []
    for k in (0, 1, 2):
        cnt = lambda T, r: 1.0 * (r / 1e-19)**(k if not m else 0)
        rs = [width(t, e, cnt) for t in (1., 1e4)]; out.append(math.log(rs[1] / rs[0]) / math.log(1e4))
    return all(near(x, y, .01) for x, y in zip(out, (1/4, 1/3,
        1/2))), 'warmth goes as time left to the minus %.3f (a fixed count), %.3f (skies strewn evenly along one ' \
            'way), %.3f (two ways); plain hole 0.333' % tuple(out)
def g09(m=0):
    t = [[still(e, N) for N in (1, 2, 80, 1e6)] for e in ELL]
    if m: t[0][0] = (3 * t[0][0][0],) + t[0][0][1:]
    n = [(f / a[0][0])**2 for f, a in zip((6e12, 4.8e10), t)]
    return near(t[0][0][0], 2.5e9, .03) and near(t[1][0][0], 1.75e7, .06) and near(t[0][0][2], 971, .01), \
        'least weight still here, g, and warmth, keV, for 1, 2, 80, 1e6 skies: ' + ' | '.join(', '.join(
            '%.2g %.3g' % (1e3 * a, c) for a, b,
                c in x) for x in t) + '; the window\'s foot is touched at %.1g; %.1g skies' % tuple(n)
def g10(m=0):
    a = EXTRA / SKY; f = [a / (1 + a) * N / (N - 1) * (10 if m else 1) for N in (2, 3, 1e6)]
    return near(f[0], .028, .02) and near(f[2], .0142,
        .02), 'holes that N like skies shared may have held of our heat at most, in 100: %.1f, %.1f, %.1f' % tuple(
            100 * x for x in f)
def g11(m=0):
    p = 2 * glow(1, 1); t = 4 * G**2 * (10 * SUN)**3 / (3 * p * HB * C**4) / YR; N = t / 12e9 * (1e3 if m else 1)
    return near(N, 1.08e60, .03), 'ten suns, 12e9 years old: under %.2g skies with a light of their own' % N
def g12(m=0):
    out = []
    for r, e, w in zip(README, ELL, WRITE):
        M = weight(r,
            e); p = sky(warm(r)); life = r**4 / (rate(e) * (p
                + bulk())); P = p * HB * C**2 / r**2; out.append((warm(r), M, life,
                    M * C**2 / w / P * (2 if m else 1), life / w))
    return near(out[0][3], 2.8e9, .05) and near(out[1][3], 3.1e8, .05) and near(out[0][2], 274, .03), \
        'README hole: ' + '; '.join('%.2g GeV, %.3g kg, bare life %.3g s; E in one write is %.2g times a plain '
                                    'hole\'s power; life over write %.2g' % x for x in out)
def g13(m=0):
    low = [4 * still(e,
        1)[0] for e in ELL]; lost = 1 - math.sqrt(1 - 1 / 16.) * (0.9 if m else 1); gap = [(k / RHO)**(1/3) / AU
            for k in low]
    return near(low[0], 1e10, .03) and near(low[1], 7e7, .06) and near(lost, .032, .03), \
        'holes on their sheet only: from %.2g; %.2g g, having lost %.1f in 100; %.2f; %.2f of the way to the Sun ' \
        'apart; %.2g; %.2g a year within 1,000 ' \
        'km' % (*(1e3 * x for x in low), 100 * lost, *gap, *(RHO / k * 2.3e5 * math.pi * 1e12 * YR for k in low))
def g14(m=0):
    Meq, B = 1e17 * SUN, 10.; out = {}
    for M in (6e12, 1e14, 1e20):
        out[M] = dict(lam=math.sqrt(M / Meq) / B, num=RDM * 4/3*math.pi*RSKY**3 / M, at30=math.sqrt(M / (30 * SUN)),
            seeds=math.sqrt(M / (1e5 * SUN)) * RDM * MPC**3 / (1e5 * SUN))
    if m: out[1e20]['at30'] *= 100
    return near(out[1e20]['at30'], 1.3e-6, .02) and near(out[1e14]['num'], 8e39, .02) and near(out[1e20]['seeds'],
        .0074, .1), \
        'births, print\'s law (share as weight^-1/2), all the unseen matter at M: ' + '; '.join('%.0e g: one birth in '
            '%.1g rooms, %.1g in our sky, %.2g of it at 30 suns, %.2g seeds of 1e5 suns in a cubic Mpc' % (1e3 * M,
                1 / v['lam'], v['num'], v['at30'], v['seeds']) for M, v in out.items())
RS = (2.3, 2, 1.5, .8, .7, .5, .4, .29, .25, .2, .15, .12)
def g15(m=0):
    v = {R: most(R) for R in RS}; soft = {R: (most(R, .5), most(R, 1.)) for R in (.5,
        .2)}; rg = (reach(1.219) / (4/3*math.pi))**(1/3) / MPC
    if m: v[.5] *= 3
    return len(MC) == 348 and pile(1) == 62 and near(v[.5], .158, .03) and near(v[.12], .022, .08) and 110 < rg < 160, \
        'the list: %d pairs, %d in our pile (chirp 7.2 to 9.6), a pair at 16.4 is heard %.1f times as often; two ' \
        'of 1.4 to %.0f Mpc; the most a sky may weigh: ' \
        '' % (len(MC), pile(1), reach(16.4) / reach(8.2), rg) + ', '.join('R %.2f: %.3f (%d ' \
        'seen)' % (R, x, pile(R)) for R, x in v.items()) + '; by weaker or better detectors R 0.5 %.2f-%.2f, 0.2 ' \
        '%.3f-%.3f' % (*soft[.5], *soft[.2])
def g16(m=0):
    D = math.log(HI / LO) * (5 if m else 1); Rs = np.geomspace(.1, .8,
        60); w = min(most(R) / D for R in Rs); c = w * math.log(8)
    w2 = min(most(R) / D for R in np.geomspace(.2, .8, 40)); return .08 < c < .16 and w2 * math.log(4) < .5, \
        'a crowd strewn evenly from 0.1 to 0.8 of our gravity may weigh %.2f in all; from 0.2 to 0.8: %.2f' % (c,
            w2 * math.log(4))
def g17(m=0):
    R = .29; Wt = most(R, all_theirs=False) * (3 if m else 1); a = heard(R, Wt, 1.25, 2); b = heard(R, Wt, 3.0, 4)
    s1 = [l[0] for l, x, y in zip(LIST, M1, M2) if 1.1/R < y < 2.2/R and x < 2.3/R]; seen = len(s1); s2 = [l[0] for l,
        x, y in zip(LIST, M1, M2) if 5.5/R < x < 10/R and 1.2/R < y < 2.2/R]
    p = float(poisson.cdf(seen + len(s2), a + b))
    return near(Wt, .212,
        .03) and 2 < a < 4 and 3 < b < 8 and .01 < p < .15, 'the pile at 28 as one neighbour: R 0.29, weight ' \
            '%.2f; it would have given %.1f pairs of two dead stars (seen: %s) and %.1f of a hole with one (seen: ' \
            '%s); so few or fewer by chance %.2f' % (Wt, a, ', '.join(s1), b, ', '.join(s2), p)
def g18(m=0):
    a = [(x * .5, y * .5) for x, y in ((23.3, 2.6), (24.1, 2.83))]; h = heard(.5, .158, 3.0,
        4) * (4 if m else 1); lo = max(1.1/2.6, 1.1/2.83); hi = min(2.2/2.6, 2.2/2.83)
    n20 = [int(((M1 > 17) & (M1 < 24) & (M2 > .8 * M1)).sum()), int(((M1 > 8.5) & (M1 < 12) & (M2 > .8 * M1)).sum())]
    return near(a[0][0], 11.65, .01) and near(a[1][1], 1.415,
        .01) and 1 < h < 3, 'by half our gravity the two odd pairs are %.1f with %.2f and %.1f with %.2f; R from ' \
            '%.2f to %.2f does it; expected %.1f at the most weight allowed; equal pairs near 20: %d, near 10: ' \
            '%d' % (*a[0], *a[1], lo, hi, h, *n20)
def g19(m=0):
    t = [(HC / (2 * math.pi * 1000.))**4 / (rate(e) * sky(1e3)) for e in ELL]; k = [weight(HC / (2 * math.pi * 1000.),
        e) for e in ELL]; d = [warm(x) for x in ((4e-18, 4.6e-18) if m else (2.4e-18, 2.8e-18))]
    return near(t[0], 4e-8, .1) and near(d[0], 13,
        .03), 'at 1 TeV a hole of ours has %.1g; %.1g s and %.2g; %.2g kg left; a sheet 2.4e-18; 2.8e-18 m off is ' \
            'let go at %.0f; %.0f GeV' % (*t, *k, *d)
def g20(m=0):
    v = {}
    for n, a, b in (('GW230627', 8.4, 5.79), ('GW241109', 7.3, 5.14)):
        x, e = .17, a * b / (a + b)**2; v[n] = (3 / (128 * e) * 19.5 * 400 * x**2.5 * (0 if m else 1),
            x**1.5 / (math.pi * (a + b) * G * SUN / C**3), 1.1 / b, 2.2 / a)
    a, b = 23.3, 2.6; odd = 16 / 13 * (b + 12 * a) * b**4 * 600 / (a + b)**5
    return odd < 2 and near(v['GW230627'][0], 9, .05) and near(v['GW241109'][1], 362,
        .02), 'were they dead stars (give 400): ' + '; '.join('%s %.1f radians by %.0f Hz, R from %.2f to %.2f' % (k,
            *t) for k, t in v.items()) + '; the give that shows of 23.3 with a soft 2.6: %.1f' % odd
def g21(m=0):
    gap = (2.4e-18, 2.8e-18); w = [width(1., e,
        ours_n(2)) * (9 if m else 1) for e in ELL]; t = [g**4 / (rate(e) * (2 * sky(warm(g)) + bulk())) for g,
            e in zip(gap, ELL)]
    return near(w[0], 2.49e-18, .02) and near(t[0], .86,
        .05), 'two skies in it, one second left: %.2g; %.2g m wide; c(n)\'s sheet (rec) is let go %.2g; %.1g s ' \
            'before the end' % (*w, *t)
CHECKS = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19, g20, g21]
def selftest(show=False):
    bad = 0
    for f in CHECKS:
        ok, t = f(); bad += not ok; print(('ok  ' if ok else 'BAD ') + f.__name__, t if show or not ok else '')
    print('%d checks, %d bad' % (len(CHECKS), bad)); return bad
def mutants():
    alive = [f.__name__ for f in CHECKS if f(1)[0]]; print('%d broken copies, caught %d' % (len(CHECKS),
        len(CHECKS) - len(alive)), alive); return len(alive)
def words():
    t = ' '.join(open(os.path.join(HERE, '..', 'HOLES-948.md')).read().split()); bad = 0; Q = []
    def q(txt, *vs): Q.append((txt, vs))
    e = {(i, N): end(x, N) for i, x in enumerate(ELL) for N in (1, 2, 8, 80, 1000)}; st = {(i, N): 1e3 * still(x,
        N)[0] for i, x in enumerate(ELL) for N in (1, 2, 8, 80, 1000)}
    sh = lambda N: 100 * e[0, N]['share']
    q('| comes into our sky, in 100 | 99 | 50 | 12.5 | 1.25 | 0.1 |', *[(sh(N), v, .01) for N, v in zip((1, 2, 8, 80,
        1000), (99, 50, 12.5, 1.25, .1))])
    q('| 15; 1.35 | 13; 1.1 | 8.9; 0.81 | 5.0; 0.47 | 2.7; 0.25 |', *[(e[i, N]['T'], v, .045) for (i, N),
        v in zip([(i, N) for N in (1, 2, 8, 80, 1000) for i in (0, 1)], (15, 1.35, 13, 1.1, 8.9, .81, 5, .47, 2.7,
            .25))])
    q('| 2.5e12; 1.7e10 | 3.5e12; 2.3e10 | 7e12; 4.4e10 | 2.2e13; 1.4e11 | 7e13; 5e11 |', *[(st[i, N], v, .11) for (i,
        N), v in zip([(i, N) for N in (1, 2, 8, 80, 1000) for i in (0, 1)], (2.5e12, 1.7e10, 3.5e12, 2.3e10, 7e12,
            4.4e10, 2.2e13, 1.4e11, 7e13, 5e11))])
    k = [weight(HC / (2 * math.pi * 1000.),
        x) for x in ELL]; tt = [(HC / (2 * math.pi * 1000.))**4 / (rate(x) * sky(1e3)) for x in ELL]
    q('has 4e-8; 3e-12 s left', (tt[0], 4e-8, .1), (tt[1], 3e-12, .15))
    q('worth 28 dark electrons', (sky(1e4) / (4 * glow(2, 'h')), 28, .02))
    w2 = [width(1., x, ours_n(2)) for x in ELL]; q('the hole is 2.5e-18; 2.8e-17 m wide', (w2[0], 2.5e-18, .02),
        (w2[1], 2.8e-17, .02))
    q('gets 0.6 in 100 if ours is alone', (100 * bulk() / (bulk() + sky(1e4)), .6, .02))
    q('one sky more is 16 in 100 less warmth', (100 * (1 - e[0, 2]['T'] / e[0, 1]['T']), 16, .04))
    left = [1 / (rate(x) / (HC / (2 * math.pi * .155))**4 * (sky(.15) + bulk())) for x in ELL]; q('13 years; 7 hours '
        'before the end', (left[0] / YR, 13, .04), (left[1] / 3600, 7, .05))
    q('jumps 4.9 times', (sky(1.) / sky(.05), 4.9, .01)); q('beside them 1.7', (2 * sky(1.) / (sky(1.) + sky(.05)),
        1.7, .03))
    q('goes at 13; 11 GeV', (warm(2.4e-18), 13, .01), (warm(2.8e-18), 11, .03))
    rr = [(x / (2.75 * 2 * G * 3 * SUN / C**2))**2 for x in ELL]; q('all down the depth over 7e-28; 2e-19 of our '
        'gravity', (rr[0], 7e-28, .08), (rr[1], 2e-19, .06))
    f = EXTRA / SKY; f = f / (1 + f); q('at most 2.8 in 100 of our heat if two skies, 1.4 if many', (200 * f, 2.8,
        .02), (100 * f, 1.4, .02))
    N = [RDM * 4/3 * math.pi * RSKY**3 / m for m in (1e14, 1e20)]; q('8e39 or 8e33 in our sky', (N[0], 8e39, .01),
        (N[1], 8e33, .01)); q('with 1e-6 of it at 30 Suns', (math.sqrt(1e20 / (30 * SUN)), 1e-6, .35))
    P = [weight(r, x) * C**2 / w / (sky(warm(r)) * HB * C**2 / r**2) for r, x, w in zip(README, ELL,
        WRITE)]; q("gives 3e9; 3e8 times a plain hole's power", (P[0], 3e9, .1), (P[1], 3e8, .05))
    q('62 of 348', (pile(1), 62, 0), (len(MC), 348, 0)); R9 = (2.3, 1.5, .8, .5, .4, .29, .2, .15, .12)
    q('| 2 | 5 | 17 | 26 | 43 | 100 | 35 | 13 | 4 |', *[(pile(R), v, 0) for R, v in zip(R9, (2, 5, 17, 26, 43, 100,
        35, 13, 4))])
    # Q2: the page's ranges are the second reader's; this code's own come within four tenths of them, both cases taken
    RG = ((.30, .40), (.29, .34), (.27, .31), (.15, .23), (.16, .30), (.26, .59), (.09, .25), (.05, .14), (.03, .08))
    q('| 0.30 to 0.40 | 0.29 to 0.34 | 0.27 to 0.31 | **0.15 to 0.23** | 0.16 to 0.30 | 0.26 to 0.59 | **0.09 to '
      '0.25** | 0.05 to 0.14 | **0.03 to 0.08** |',
      *[(x, v, .4) for R, vs in zip(R9, RG) for x, v in zip(both(R), vs)])
    D = math.log(HI / LO); a, b = [[min(most(R, .75, True, g) / D for R in np.geomspace(lo, .8,
        60)) * math.log(.8 / lo) for g in (0, 2.7)] for lo in (.1, .2)]      # within a factor of two of the page's
    q('weigh at most 0.12 to 0.35, from 0.2 to 0.8 0.4 to 1', (a[0], .35, .5), (a[1], .12, .5), (b[0], 1., .5),
        (b[1], .4, .5))
    q('11.7 with 1.30 and 12.1 with 1.42', (23.3 / 2, 11.7, .01), (2.6 / 2, 1.3, .001), (24.1 / 2, 12.1, .01),
        (2.83 / 2, 1.42, .01))
    W2 = most(.29, all_theirs=False); q('if W is 0.21', (W2, .21, .02)); n = heard(.29, W2, 1.25, 2) + heard(.29, W2,
        3.0, 4); q('bring 9 pairs with a dead star of some 5 Suns, 4 fit (1 in 20)', (n, 9, .03), (1 / poisson.cdf(4,
            n), 20, .1), (1.4 / .29, 5, .05))
    low = [4e3 * still(x, 1)[0] for x in ELL]; q('from 1e13; 7e10 g up to 1e23', (low[0], 1e13, .01), (low[1], 7e10,
        .04)); q('open 600; 6e4 times further down', (6e15 / low[0], 600, .02), (4e15 / low[1], 6e4, .03))
    q('9 radians ahead by 320 to 360 Hz', (3 / (128 * .2415) * 19.5 * 400 * .17**2.5, 9, .02),
        (.17**1.5 / (math.pi * 14.19 * G * SUN / C**3), 320, .01), (.17**1.5 / (math.pi * 12.44 * G * SUN / C**3),
            360, .02)); q('For R from 0.19 to 0.30', (1.1 / 5.79, .19, .01), (2.2 / 7.3, .30, .01))
    for txt, vs in Q:
        ok = t.count(txt) >= 1 and all(abs(a - b) <= c * abs(b) + 1e-12 for a, b, c in vs); bad += not ok
        if not ok: print('BAD', txt, t.count(txt), vs)
    print('%d places on the page, %d numbers, %d bad' % (len(Q), sum(len(v) for _, v in Q), bad)); return bad
def lean():
    import subprocess, tempfile
    src = open(os.path.join(HERE, 'Holes948.lean')).read(); L = '/root/sci/bin/lean/lean'
    B = [('pace * (2 * r * r * M) = p * h', 'pace * (3 * r * r * M) = p * h'), ('(h : l * n = l\' * n\')',
        '(h : l * n\' = l\' * n)'), ('(hl : l ≠ 0) (ht', '(hl : l = l) (ht'),
         ('under ms T ≤ under ms T\' := by', 'under ms T\' ≤ under ms T := by'), ('(thin : r\' ≤ r)', '(thin : r ≤ '
             'r\')'), ('under kinds T\' + under planes r\' < under kinds T + under planes r', 'under kinds T\' + '
                 'under planes r\' < under kinds T + under planes r + 1'),
         ('= s * (2 * G * M)', '= s * s * (2 * G * M)'), ('(h : ∀ w ∈ ws, 0 ≤ w) (hs', '(h : ∀ w ∈ ws, w = w) (hs')]
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'T.lean'); open(f, 'w').write(t); return subprocess.run([L, f], capture_output=True,
                cwd=d).returncode == 0
    ok = run(src); n = sum(src.count(a) >= 1 and not run(src.replace(a, b)) for a, b in B); print('Lean: page\'s file '
        'passes: %s; broken copies refused %d of %d' % (ok, n, len(B))); return not (ok and n == len(B))
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; rc = 0
    if '--selftest' in a: rc += selftest()
    if '--show' in a: rc += selftest(True)
    if '--mutants' in a: rc += mutants()
    if '--words' in a: rc += words()
    if '--lean' in a: rc += lean()
    sys.exit(1 if rc else 0)
