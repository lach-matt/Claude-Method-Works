#!/usr/bin/env python3
"""Second reader's own sums for RING-1073 (item 1073). No line taken from the page's program.
GeV, 1/GeV, m, T; hbar = c = 1. Pairs: ell = 0.667 nm, an example; 10.607 um.
  python3.11 -B check_ring_1073.py [--selftest | --mutants]"""
import sys
from fractions import Fraction as F
from math import pi, sqrt, log
import numpy as np

P = dict(flip=1, mw=80.369, step=.68, t2=.2874, mmu=.105658, me=.510999e-3, heat=(4.49, .1783), colours=3, thru=F(1, 2), eta=1.)
BASE = dict(P)
R = (7.0e-18, 1.76e-16)
HC = 1.97327e-16
GLOW = (8, 5)

# field, hand of the particle, hypercharge, parts of the weak pair (name, charge); all charges in parts of a positron's
SM = [('l', 'L', F(-1, 2), (('nu', F(0)), ('e', F(-1))), 1), ('eR', 'R', F(-1), (('e', F(-1)),), 1),
      ('q', 'L', F(1, 6), (('u', F(2, 3)), ('d', F(-1, 3))), 3), ('uR', 'R', F(2, 3), (('u', F(2, 3)),), 3),
      ('dR', 'R', F(-1, 3), (('d', F(-1, 3)),), 3)]


def way(hand, q, lines):
    "+1 runs out, -1 runs in: spin along the lines for plus, against for minus; right hand runs along its spin. 0: no lane"
    return 0 if q == 0 else (1 if q > 0 else -1) * (1 if hand == 'R' else -1) * lines * P['flip']


def opposite(hand, q):
    return ('L' if hand == 'R' else 'R'), -q


def inward(lines, near):
    d = {}
    for n, h, y, mem, c in SM:
        c = P['colours'] if c == 3 else c
        for k, q in mem:
            w = way(h, y if near else q, lines)
            if w:
                d[(n, k)] = w * abs(y if near else q) * c
    return d


def mixed(m, T):
    "share of the other hand, weighed by the bits that each grain of the file carries; all grains over their rest weight"
    x = m / T * np.exp(np.linspace(1e-9, log(60 * T / m), 400001))
    b = np.log1p(np.exp(-x)) + x / (np.exp(x) + 1)
    return float(np.trapezoid(b * (1 - np.sqrt(1 - (m / T / x) ** 2)) / 2, x) / np.trapezoid(b, x))


def checks():
    out = []

    def c(n, ok, t):
        out.append((n, bool(ok), t))
    far, near = {s: inward(s, False) for s in (1, -1)}, {s: inward(s, True) for s in (1, -1)}
    c('k01', far[1]['eR', 'e'] == -1 and far[-1]['l', 'e'] == -1 and far[1]['l', 'e'] == 1,
      'lines out: the field without weak charge runs in (right-handed electron, left-handed positron); lines in: the other')
    same = all(way(*opposite(h, q), s) == way(h, q, s) for s in (1, -1) for h in 'LR' for q in (F(-1), F(2, 3)))
    c('k02', same and far[1]['eR', 'e'] == -1, 'both signs of charge run in on either sense of line: the sense picks the hand and never the sign')
    c('k03', far[1]['eR', 'e'] == near[1]['eR', 'e'] == -1 and near[-1]['l', 'e'] == F(-1, 2) == near[-1]['l', 'nu'],
      'right-handed: N lanes outside, N within, same turning (N-1)/2; left-handed: N become N/2 and N/2')
    c('k04', far[1]['q', 'u'] == -2 and sum(near[1][k] for k in near[1] if k[0] == 'q') == -1 and far[1]['dR', 'd'] == -1 == near[1]['dR', 'd'],
      'so "no weak charge" holds for electrons, muons and down kinds; up kinds that run in on lines out DO have it: 2N come, N go on')
    bal = [sum(d.values()) for s in (1, -1) for d in (far[s], near[s])]
    tot = [-sum(v for v in d.values() if v < 0) for d in (far[1], near[1])]
    c('k05', bal == [0, 0, 0, 0] and tot == [4, 3], 'as many lanes in as out, outside (4 N a family) and within (3 N)')
    both = [P['thru'], 1 - P['thru']]
    c('k06', both[0] == both[1], 'lines that only run through: as many out as in, so half the lanes for either hand; no half is favoured')
    lan = [sqrt(g / 2) for g in GLOW]                      # bits that glow out for one that comes in, two kinds fed
    dear = sqrt(1 / float(P['thru']))
    c('k07', abs(.668 * dear - .945) < .002 and abs(.566 * dear - .80) < .002 and abs(.62 * dear - .88) < .005,
      'README on the out half alone: heat and energy x %.2f: %.2f; %.2f E (%.2f with the fewest lines at the largest ell); for each bit in %.1f; %.1f glow out, not %.1f; %.1f'
      % (dear, .668 * dear, .566 * dear, .62 * dear, lan[0] * dear, lan[1] * dear, *lan))
    ring = [sqrt(n * 1.0 / (2 * (r / HC) ** 2 * P['step'] * P['mw'] ** 2)) for r, n in ((R[0], 43000), (R[0], 62000), (R[1], 8600), (R[1], 12400))]
    none = [2 * (r / HC) ** 2 * P['step'] * P['mw'] ** 2 for r in R]
    c('k08', 61 < ring[0] < 63.5 and 74 < ring[1] < 76.5 and 1.1 < ring[2] < 1.13 and 1.3 < ring[3] < 1.35 and none[0] < 12 and 6800 < none[1] < 7200,
      'ring out to %.0f to %.0f r; %.2f to %.2f r; none under %.0f; %.0f lines' % (*ring, *none))
    N = 43000
    eta = [x * P['eta'] for x in (.016, .045)]
    sh = [sqrt(N / 2) * x for x in eta]
    c('k09', 2 < sh[0] < 2.6 and 6 < sh[1] < 7 and sh[1] < 34000 / 1000,
      'right-handed turning isn\'t nought on the way in an uneven ring: %.1f units, at most %.1f, and given back at the inner end; the ring is unsure by 34,000' % tuple(sh))
    k0 = sqrt(2 * pi)
    roof = [P['t2'] / 2 / k0 * m for m in (1, 2)]           # root mean square push of a zero-mean bump, in lane's widths
    odds = [1.15 / 128 / (2 * pi * .1) * 2.5 * 6 * x ** 2 for x in roof]
    c('k10', .05 < roof[0] < .065 and 5e-4 < odds[0] < 9e-4 and 2e-3 < odds[1] < 3.5e-3,
      'whatever the weights of Z and Higgs: lanes are pushed aside by at most %.3f of a width (hollows one by one), %.2f (two by two); odds to set the pattern swinging at most %.0e, %.0e' % (*roof, *odds))
    T = [P['heat'][i] * sqrt(GLOW[i] / 2) for i in (0, 1)]
    Te = [P['heat'][i] * sqrt(GLOW[i]) for i in (0, 1)]
    mu, el = [mixed(P['mmu'], t) for t in T], [mixed(P['me'], t) for t in Te]
    c('k11', 1.2e-3 < mu[0] < 1.6e-3 and .038 < mu[1] < .045 and 2e-6 < el[0] < 9e-6 and 1e-4 < el[1] < 2.2e-4,
      'other hand mixed in by rest weight, the slow ones counted: muons %.1e; %.1e, electrons alone %.0e; %.1e (page: 3.6e-5; 3.6e-2, 4e-10; 4e-7)' % (*mu, *el))
    allm = 4e-4 + 5e-5 + .5 * mu[0] * .6
    c('k12', 7e-4 < allm < 1e-3, 'all marks, lines out, electrons and muons, 0.667 nm: %.1e; with hollows two by two %.1e' % (allm, allm - 4e-4 + odds[1]))
    c('k13', abs(.5 * .6 + .5 * allm - .3) < .01, 'both halves of lines that only run through: up to %.1f marked' % (.5 * .6 + .5 * allm))
    return out


BREAK = dict(flip=-1, mw=100., step=1., t2=.5, mmu=.2, me=.002, heat=(9., .09), colours=2, thru=F(1, 3), eta=3.)


def mutants():
    n = 0
    for k, v in BREAK.items():
        P.update(BASE)
        P[k] = v
        bad = [x[0] for x in checks() if not x[1]]
        n += bool(bad)
        print(k, 'caught by ' + ', '.join(bad) if bad else 'NOT CAUGHT')
    P.update(BASE)
    print('%d of %d broken copies caught' % (n, len(BREAK)))
    return n == len(BREAK)


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(not mutants())
    r = checks()
    for a, ok, t in r:
        print(a, 'ok ' if ok else 'BAD', t)
    print('%d of %d' % (sum(x[1] for x in r), len(r)))
    sys.exit(not all(x[1] for x in r))
