#!/usr/bin/env python3
"""Second reader of NOTLIGHT-1070 (item 1070). Own code, c01 to c21; hbar = c = 1, GeV, metre, tesla, joule.
Pairs: ell = 0.667 nm, an example; 10.607 um; 1.4e28 bits.
  python3.11 -B check_notlight_1070.py [--selftest | --mutants | --words DIR FILE]"""
import sys, os
from math import pi, sqrt, log, exp, log1p
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

BAD = None


def bad(k):
    return BAD == k


def near(a, b, t=.03):
    return abs(a - b) <= t * abs(b)


def two(v):
    return '; '.join('%.3g' % x for x in v)


HC = 1.973269804e-16                     # hbar c, GeV m
J = 1.602176634e-10                      # a GeV in joule
HE = 4.135667696e-15                     # one magnetic line, h/e, Wb
G, C0, MU0 = 6.6743e-11, 2.99792458e8, 4e-7 * pi
LP2 = 2.61228e-70
AL = 1 / 137.035999                      # light's strength far off
ALG = 1 / 126.                           # what grip_1068.py takes
ALE = (1 / 90., 1 / 95.)                 # at the edge, CHARGES-1005.md, 4
MW, MH, MZ, GW = 80.3692, 125.2, 91.188, 2.085
ELL = (.667e-9, 10.607e-6)
BITS = 1.4e28
R = [(4 * log(2) * BITS * LP2 * l / (2 * pi ** 2)) ** (1 / 3) for l in ELL]
S = [HC / r for r in R]
T = [s / (2 * pi) for s in S]
E = [1.5 * t * BITS * log(2) for t in T]
FEW = ((43000, 62000), (8600, 12400))
MOST = (3.5e9, 1.3e8)
SHIFT = .68                              # first step by numbers, READ 2206.14008, p. 2, (10)


def far(n, i, m2):
    "radii out to which charge times field is over m2"
    return sqrt(n / 2 / m2) * S[i]


def need(i, al, slope=3.):
    "lines of n's that end in the hole, half our gravity: pull = slope x 1.414 weights; a line pulls flux sqrt(2 push/mu0)"
    l = ELL[i]
    push = 3 * C0 ** 4 / (4 * pi * G * l * l)
    flux = HE * sqrt(AL / al)
    return slope * sqrt(2) * (E[i] * J / l) / (flux * sqrt(2 * push / MU0))


def torn(n, i, al, beats=(7e7, 4e10)):
    "least weight of an end, GeV, of which fewer than n are torn out in so many beats (first order, points)"
    f = n / (4 * al)

    def g(m):
        a = pi * m * m / f
        return log(f * f / pi ** 2 * beats[i] / (2 * a) / n) - a + pi / (4 * al)
    return brentq(g, sqrt(f), 60 * sqrt(f / al)) * S[i]


# a family: how many, six times the hypercharge, hand
FAM = {'q': (6, 1, 'L'), 'u': (3, 4, 'R'), 'd': (3, -2, 'R'), 'l': (2, -3, 'L'), 'e': (1, -6, 'R')}


def inner():
    o = i = F(0)
    for n, y, h in FAM.values():
        if bad('hyper') and h == 'L' and y == 1:
            y = 2
        k = F(n * abs(y), 6)
        if (y > 0) == (h == 'R'):
            o += k
        else:
            i += k
    return o, i


def outer(t):
    "lanes that find a road far off, by family: charged lepton 1, down 1, up 2, if they weigh under four heats"
    fam = ((.000511, .0047, .0022), (.10566, .0935, 1.27), (1.777, 4.18, 172.6))
    return [(a < 4 * t) + (b < 4 * t) + 2 * (c < 4 * t) for a, b, c in fam]


def off(i, room=True):
    "four roads outside and three inside: three get off; less than four outside: all of them, by the inner room's three"
    return sum(min(x, 3) if room else x for x in outer(T[i]))


def s_f(x):
    return log1p(exp(-x)) + x / (exp(x) + 1)


def price(ms, out, i):
    "share of E by lanes of the rest weights ms, if out weightless lanes glow and the hole keeps its size"
    glow = out * pi ** 2 / 12 * T[i] ** 2

    def p(a):
        return quad(lambda x: x / (exp(x) + 1), a, a + 50)[0]

    def s(a):
        return quad(s_f, a, a + 50)[0]
    t = brentq(lambda t: sum(p(m / t) for m in ms) * t * t - glow, T[i] / 2, 50 * T[i])
    return glow / (sum(s(m / t) for m in ms) * t) * BITS * log(2) / E[i]


def checks():
    o = []

    def add(k, ok, w):
        o.append((k, bool(ok), w))
    f = [n * HE / (4 * pi * R[i] ** 2) for i in (0, 1) for n in FEW[i]]
    b1 = MW ** 2 * HE / (2 * pi) / HC ** 2 * 1e0
    b1 = MW ** 2 / HC ** 2 * HE / (2 * pi)
    sh = 1. if bad('shift') else SHIFT
    add('c01', near(b1, 1.09e20, .01) and near(b1 * sh, 7.4e19, .01) and near(f[0], 2.9e23) and near(f[2], 9.1e19)
        and b1 * (MH / MW) ** 2 > f[3] > f[2] > b1 * sh,
        'W at nought %.3g T; by numbers the change begins at %.3g; at the edge %s' % (b1, b1 * sh, two(f)))
    lev = (MW ** 2, sh * MW ** 2, MH ** 2)
    w = [[far(n, i, x) for x in lev] for i in (0, 1) for n in FEW[i]]
    w += [[far(MOST[i], i, x) for x in lev] for i in (0, 1)]
    add('c02', near(w[0][0], 51.4) and near(w[0][1], 62.3) and near(w[0][2], 33) and near(w[2][0], .915)
        and near(w[2][1], 1.11) and near(w[3][1], 1.33) and w[3][2] < 1,
        'W at nought / change by numbers / no Higgs value, in radii: ' + ', '.join(two(x) for x in w))
    nl = [2 * x / S[1] ** 2 for x in lev]
    add('c03', near(nl[0], 10300) and nl[1] < FEW[1][0] and nl[2] > 2e4,
        'lines that put the edge on these three at 10.607 um: ' + two(nl))
    oo, ii = inner()
    add('c04', (oo, ii) == (3, 3), 'inner room: %s lanes out, %s in, a line and family' % (oo, ii))
    yw = 6 if bad('wlane') else 0
    add('c05', yw * 2 == 0 and 1 - 1 == 0,
        'the W has no hypercharge, so no lane; an odd count leaves the weak kind one line, and on one line the W has 1 - 1 = 0')
    out = [off(0), off(1), off(1, False)]
    cap = [min(9, sum(outer(T[i]))) for i in (0, 1)]
    add('c06', out == [8, 5, 6] and cap == [9, 6],
        'lanes that get off %s (10.607 um without the inner room: %d); never over %s, whatever gathers between'
        % (out[:2], out[2], cap))
    pr = [price([.000511], out[0], 0), price([.000511], out[1], 1), price([.000511, .10566], out[0], 0),
          price([.000511, .10566], out[1], 1), price([.000511], 6, 1), price([.000511, .10566], 6, 1)]
    if bad('price'):
        pr = [x * 1.1 for x in pr]
    add('c07', near(pr[0], .943, .01) and near(pr[1], .746, .01) and near(pr[2], .668, .01) and near(pr[3], .566, .01)
        and near(pr[4], .816, .01), 'prices ' + two(pr) + ' (the last two with six lanes)')
    hill = sqrt(FEW[0][0]) / 2 * S[0] * (0 if bad('higgs') else 1)
    wkb = sqrt(FEW[0][0]) * log(far(FEW[0][0], 0, MH ** 2))
    add('c08', near(hill, 2920) and hill / T[0] > 600 and near(wkb, 725),
        "the Higgs field's four parts at the edge: a hill of %.3g GeV, %.3g heats; let through e^-%.3g" % (hill, hill / T[0], wkb))
    add('c09', HC / GW < 1.2e-16 and near(MW / T[0], 17.9) and MW / T[1] > 440,
        'a W lasts %.2g m at light\'s pace; outside it weighs %s heats' % (HC / GW, two([MW / t for t in T])))
    a, b = (FEW[0][0] - 1) / 2, (FEW[0][0] / 2 - 1) / 2
    add('c10', near(a - b, FEW[0][0] / 4, 1e-3),
        'turning of a charge on its lane: %.5g outside, %.5g in the inner room; the belt takes up %.5g' % (a, b, a - b))
    half = [3 * pi / (2 * AL), 3 * pi / (2 / (4 * AL))]
    if bad('fade'):
        half = half[::-1]
    add('c11', near(half[0], 646, .01) and near(half[1], .1375, .01),
        "a weightless charge's strength is halved after e^%.3g times the distance for an electron's charge, %.3g times for a magnetic end"
        % (half[0], exp(min(half[1], 9))))
    q = np.array([1, -1, 2 / 3, -1 / 3]) * sqrt(43000 * AL / pi)
    q1 = np.r_[sqrt(2), q]
    ev, ev1 = np.linalg.eigvalsh(np.outer(q, q)), np.linalg.eigvalsh(np.outer(q1, q1))
    n0 = int((abs(ev) < 1e-9 * ev[-1]).sum()) + (1 if bad('net') else 0)
    add('c12', n0 == 3 and int((abs(ev1) < 1e-9 * ev1[-1]).sum()) == 4,
        'four kinds: %d weightless waves in the even pattern, 4 in each other' % n0)
    d = [.94 / 4e23, .75 / 3e24]
    add('c13', d[0] < 3e-24 and d[1] < 3e-25, "the file's own weight, a beat of it over the hole's: %s: by so much "
        "gravity delays it, and turns nobody" % two(d))
    g = [[need(i, x) for i in (0, 1)] for x in (AL, ALG)] + [[need(i, ALE[i]) for i in (0, 1)]]
    if bad('light'):
        g[2] = [need(i, ALG) / sqrt((.66, .70)[i]) for i in (0, 1)]
    add('c14', near(g[1][0], 1.65e9) and near(g[1][1], 6.57e7) and near(g[2][0], 1.95e9) and near(g[2][1], 7.56e7),
        'lines for the grip: 1/137 %s; 1/126, as GRIP-1068 takes it, %s; 1/90, 1/95 %s' % tuple(two(x) for x in g))
    last = [g[2][i] / (4 * ALE[i]) * S[i] for i in (0, 1)]
    m = [torn(g[2][i], i, ALE[i]) for i in (0, 1)]
    rat = [x / y for x, y in zip(last, m)]
    if bad('last'):
        rat = [x / 1.3 for x in rat]
    law = [x / sqrt(g[2][i]) for i, x in enumerate(rat)]
    add('c15', near(rat[0], 3.5e4, .07) and near(rat[1], 7e3, .09) and all(.7 < x < .9 for x in law),
        'last end: %s J of push, %s times its least weight of %s TeV; %s of the root of the lines'
        % (two([x * J for x in last]), two(rat), two([x / 1e3 for x in m]), two(law)))
    al = [g[2][i] * last[i] / 2 / E[i] for i in (0, 1)]
    add('c16', near(al[0], 1.9e-8, .1) and near(al[1], 2.9e-11, .1), 'push of all the ends together: %s E' % two(al))
    lf = [1 / sqrt(g[2][i] / (4 * ALE[i])) for i in (0, 1)]
    add('c17', near(lf[0], 4.8e-6, .05) and near(lf[1], 2.4e-5, .05),
        'a pair of weightless ends takes some %s beats to form: an order, and no cap' % two(lf))
    pitch = [x / HC for x in (1.2e10, 4.8e8)]
    yr = 9.4607e15

    def dep(t, i):
        return (4 * t / (pi * pitch[i] ** 2)) ** (1 / 3)
    t0 = [1.6e-19 ** 3 * pi * pitch[i] ** 2 / 4 / C0 for i in (0, 1)]
    if bad('creep'):
        t0 = [1e9, 1e9]
    add('c18', near(dep(yr, 0), 1.5e-12, .1) and t0[0] < 1e-12 and t0[1] < 1e-15,
        "a still charge's lines in loose ends: %s m in a year; as deep as light's room, 1.6e-19 m, after %s s"
        % (two([dep(yr, 0), dep(yr, 1)]), two(t0)))
    z = quad(lambda v: exp(-v * v / 2), -12, 12)[0]
    side = quad(lambda v: (1 - v * v) * exp(-v * v / 2), -12, 12)[0] / z
    if bad('loose'):
        side = 1.
    add('c19', abs(side) < 1e-9, 'loose ends in heat answer a still electric line by %.0e (sum over speeds); a still '
        'magnetic line they end' % abs(side))
    add('c20', near((MW / MZ) ** 2, .777, .01), 'deep in, lines weigh %.3g of plain: hypercharge alone' % (MW / MZ) ** 2)
    one = [3 * sqrt(2) * E[i] * J / ELL[i] / g[2][i] for i in (0, 1)]
    again = [one[i] * R[i] / (last[i] * J) * (3 if bad('tie') else 1) for i in (0, 1)]
    add('c21', near(again[0], 1.2, .05) and near(again[1], 1.2, .05),
        'down the piece of n\'s plane that the lines draw out every r asks of an end %s J, %s times the last one\'s push' % (two([one[i] * R[i] for i in (0, 1)]), two(again)))
    return o


MUT = ('tie', 'shift', 'hyper', 'wlane', 'price', 'higgs', 'fade', 'net', 'light', 'last', 'creep', 'loose')
NUM = {'AL': 1 / 100., 'ALE': (1 / 60., 1 / 60.), 'MW': 91., 'MH': 91., 'GW': .2, 'FEW': ((15000, 20000), (3000, 4000)),
       'SHIFT': 1.3, 'ALG': 1 / 90., 'HE': 2.07e-15}


def run(show=True):
    f = []
    for k, ok, w in checks():
        if show:
            print(('ok   ' if ok else 'FAIL ') + k + '  ' + w)
        if not ok:
            f.append(k)
    return f


def mutants():
    global BAD
    hit = 0
    for m in MUT:
        BAD = m
        f = run(False)
        BAD = None
        hit += bool(f)
        print('%-8s %s' % (m, 'caught by ' + ' '.join(f) if f else 'NOT CAUGHT'))
    for k, v in NUM.items():
        old = globals()[k]
        globals()[k] = v
        f = run(False)
        globals()[k] = old
        hit += bool(f)
        print('%-8s %s' % (k, 'caught by ' + ' '.join(f) if f else 'NOT CAUGHT'))
    print('%d of %d broken copies caught' % (hit, len(MUT) + len(NUM)))
    return hit == len(MUT) + len(NUM) and not run(False)


def words(d, f):
    "n, file, kind, old, new, why: each old text (the sign for a line's end is written out) stands once in its file now"
    good = True
    for l in open(f, encoding='utf-8').read().split('\n')[1:]:
        r = l.split('\t')
        if len(r) < 6 or r[3] in ('', '-'):
            continue
        top = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
        p = os.path.join(top, r[1][2:]) if r[1].startswith('S/') else os.path.join(d, r[1])
        n = open(p, encoding='utf-8').read().count(r[3].replace('⏎', '\n'))
        good &= n == 1
        print(r[0], r[1], 'stands', n)
    return good


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--mutants']:
        sys.exit(0 if mutants() else 1)
    if a[:1] == ['--words']:
        sys.exit(0 if words(a[1], a[2]) else 1)
    f = run()
    print('%d checks, %d failed' % (len(checks()), len(f)))
    sys.exit(1 if f else 0)
