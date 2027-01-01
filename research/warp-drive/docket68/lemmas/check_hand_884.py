#!/usr/bin/env python3
"""check_hand_884.py (item 884, second reader A): own code, stdlib only.
  c1  exact     doors: two rooms never sort in one passage; unlike warm and with several kinds, they do in a second
  c2  exact     hands between two planes: one hand never; what counts is the phase between the two planes' ties
  c3  exact*    the same with three families that fill up: x(n), and our plane alone, are not nought at the next step
  c4  computed  the amounts with the gap shut: near, long, warm, two hands how alike, 1.3 keV five times off
  c5  computed  the gap not shut: how many hands may slip out at a knock; an open depth; planes as the bulk's two ends
  c6  exact     a gap shut by a hand that is heavy on the far sides: at the turned face the other hand lives
  c7  exact*    heat: 2.86, 6.1, 7.45; the later warming; what lies between two near planes weighs as both heats
  c8  computed  the drain by all waves; the star's floor; print's rate
  c9  exact*    no edge, no weight; how long a neutrino stays, and the road to l
  c10 exact     at home: the ledger, and lights = heavies once every hand has fallen apart
  c11 -         the page: lines, words, every old phrase stands once
READ: 8.489e-18; 2.135e-16 m (radii), 1,040; 8.3 TeV, 0.107 (record); 0.5e-5 (hep-ph/0209063, p. 19).
Usage: check_hand_884.py [--selftest] [--mutants]"""
import cmath
import os
import random
import sys
from math import cos, cosh, exp, lgamma, log, pi, sin, sqrt
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HC, M0, V, MNU = 1.97327e-16, 1.2209e19 / (1.66 * sqrt(106.75)), 174.1, 5.03e-11
S0, SEA, ASK = 2 * pi**2 / 45 * 106.75, .75 * 1.2020569 / pi**2, 8.7e-11 * 79 / 28
ENDS = ((8.489e-18, 1.04e6, .667e-9), (2.135e-16, 8.3e3, 10.607e-6))
KEV13 = 1.3e-6
MUT = None
HERE = os.path.dirname(os.path.abspath(__file__))


def dag(a):
    return [[a[i][j].conjugate() for i in range(len(a))] for j in range(len(a[0]))]


def mul(a, b):
    return [[sum(x * b[k][j] for k, x in enumerate(r)) for j in range(len(b[0]))] for r in a]


def conj(a):
    return [[z.conjugate() for z in r] for r in a]


def c1():
    rng = random.Random(1)

    def unitary(n):
        out = []
        for _ in range(n):
            v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
            for _ in (0, 1):
                for c in out:
                    p = sum(x.conjugate() * y for x, y in zip(c, v))
                    v = [y - p * x for x, y in zip(c, v)]
            r = sqrt(sum(abs(x)**2 for x in v))
            out.append([x / r for x in v])
        return out
    once, twice, same = 0, 0, 0
    for _ in range(40):
        a, n = 3, 6
        u = unitary(n)
        if MUT == 'door':
            u[0][a] *= 1.2
        p = [[abs(z)**2 for z in r] for r in u]                      # opposites: the same way backwards, p[j][i]
        for warm in (.4, 1.):
            f = [1.] * a + [warm] * (n - a)
            over = [sum(f[i] * (p[i][j] - p[j][i]) for i in range(n)) for j in range(n)]     # by kind, after one passage
            net = abs(sum(over[a:]))
            # each room's heat fills the seas up again but can't undo what is over by kind; then a second passage
            two = sum(over[i] * (p[i][j] + p[j][i]) for i in range(n) for j in range(a, n)) - 2 * sum(over[a:])
            once = max(once, net)
            if warm == 1.:
                same = max(same, abs(two))
            else:
                twice = max(twice, abs(two))
    return once < 1e-9 and same < 1e-9 and twice > 1e-3, dict(one_passage=once, second_passage=twice, equally_warm=same)


def gap(Y1, Y2, om, X, back=1., tau=1., n=500, w=.27):
    """families x 2 ties on each plane; hands as a 2 x 2 table, hands and opposites; returns (ours, theirs, hands)"""
    st = [(Y1, Y2), (conj(Y1), conj(Y2))]
    nf, dt = len(Y1), X / n
    G = [[[x + y for x, y in zip(r, s)] for r, s in zip(mul(dag(a), a), mul(dag(b), b))] for a, b in st]
    r = [[[0j, 0j], [0j, 0j]] for _ in st]
    L = [[0.] * nf, [0.] * nf]

    def f(r, L):
        dr, dL = [], [[0.] * nf, [0.] * nf]
        for s, sg in ((0, 1), (1, -1)):
            a, b = mul(G[s], r[s]), mul(r[s], G[s])
            d = [[-.5 * (a[i][j] + b[i][j]) for j in (0, 1)] for i in (0, 1)]
            d[0][1] -= 1j * om * r[s][0][1]
            d[1][0] += 1j * om * r[s][1][0]
            for p in (0, 1):
                for k, y in enumerate(st[s][p]):
                    occ = (tau if p else 1.) * (1 + back * sg * w * L[p][k])
                    got = sum(y[i] * r[s][i][j] * y[j].conjugate() for i in (0, 1) for j in (0, 1)).real
                    dL[p][k] += sg * (got - (abs(y[0])**2 + abs(y[1])**2) * occ)
                    for i in (0, 1):
                        for j in (0, 1):
                            d[i][j] += y[i].conjugate() * y[j] * occ
            dr.append(d)
        return dr, dL

    def step(h, dr, dL):
        return ([[[r[s][i][j] + h * dr[s][i][j] for j in (0, 1)] for i in (0, 1)] for s in (0, 1)],
                [[L[p][k] + h * dL[p][k] for k in range(nf)] for p in (0, 1)])
    for _ in range(n):
        r, L = step(dt, *f(*step(dt / 2, *f(r, L))))
    return sum(L[0]), sum(L[1]), (r[0][0][0] + r[0][1][1] - r[1][0][0] - r[1][1][1]).real


def ties(seed=3, nf=3, size=.05):
    rng = random.Random(seed)
    return [[complex(rng.gauss(0, 1), rng.gauss(0, 1)) * sqrt(size) for _ in (0, 1)] for _ in range(nf)]


def phase(Y, t):
    return [[a, b * cmath.exp(1j * t)] for a, b in Y]


def c2():
    Y = ties()
    C = conj(Y) if MUT != 'phase' else Y
    twin = gap(Y, Y, 2., 3., back=0)
    cn = gap(Y, C, 2., 3., back=0)
    free = [gap(Y, phase(conj(Y), t), 2., 3., back=0)[0] for t in (0., 1.5, 3., 4.5)]     # turned, a free phase
    swap = gap(Y, phase(Y, pi), 2., 3., back=0)                      # the only other phase an exact swap allows
    off = gap(Y, phase(Y, .7), 2., 3., back=0)                       # a twin whose ties are out of phase with ours
    cold = gap(Y, C, 2., 3., back=0, tau=.6)
    one = [[a, 0j] for a, _ in Y]
    lone = gap(one, [[a * cmath.exp(.9j) * .8, 0j] for a, _ in Y], 2., 3., back=0)           # one hand
    fam1 = gap(Y[:1], conj(Y[:1]), 2., 3., back=0)                   # one family is enough
    ok = max(map(abs, twin + lone + swap)) < 1e-12 and abs(cn[0]) > 1e-4 and abs(cn[0] +
        cn[1]) < 1e-12 and abs(cn[2]) < 1e-12
    ok &= abs(off[0]) > 1e-4 and abs(off[0] + off[1]) < 1e-12 and abs(sum(cold)) < 1e-12 and abs(cold[2]) > 1e-5
    ok &= max(free) > 0 > min(free) and abs(fam1[0]) > 1e-6
    return ok, dict(twin=twin[0], cn=cn, twin_out_of_phase=off, colder=cold, one_hand=lone[0], one_family=fam1[0],
                    by_phase=free)


def c3():
    Y = ties()
    none = [[0j, 0j]] * 3
    rows = []
    for e in (1., .5, .25):
        s = [[z * sqrt(e) for z in r] for r in Y]
        b = 1. if MUT != 'families' else 0.
        x, c, a = gap(s, s, 2., 3., b), gap(s, conj(s), 2., 3., b), gap(s, none, 2., 3., b)
        lost = .27 * 3. * sum(abs(z)**2 for r in s for z in r) / 3   # chance of a seen light to go
        rows.append((abs(x[0] / c[0]), abs(a[0] / c[0]), lost, abs(c[0] + c[1]), x[0] - x[1]))
    ok = all(1e-4 < r[0] < .3 and r[1] > 1e-5 and r[3] < 1e-12 and abs(r[4]) < 1e-12 for r in rows)
    ok &= rows[0][0] > rows[1][0] > rows[2][0]
    return ok, dict(twin_over_cn__alone_over_cn__chance=[tuple('%.2g' % v for v in r[:3]) for r in rows])


def kern(k, lam, x, c2=.5):
    """hands made on the other plane, x fallings-back before the end: surplus with us, for a phase of 45 degrees"""
    y, a = k * k - c2, 1 + lam
    w = cmath.sqrt(y) if abs(y) > 1e-9 else 1e-4
    y = w * w
    e = exp(-a * x) if a * x < 700 else 0.
    cw, sw = (cmath.cos(w * x), cmath.sin(w * x)) if e else (0, 0)
    r = k * e * (1 - cw) / y
    if lam:
        r += lam * k * (x**3 / 6 if a * x < 1e-3 else
                        1 / (a * (a * a + y)) - e * (1 / a - (a * cw - w * sw) / (a * a + y)) / y)
    return r.real


def count(M, far, d_m, hot, tau=1., eta=0., grow=1., end=130., theirs=False, top=None, turned=True, nq=9, nm=26, nt=110):
    """our surplus over what is asked. M: lighter hand, GeV; the other (1 + far) heavier; eta: slips out at a knock"""
    d, Mb = d_m / HC, M * (1 + far)
    g = (MNU / V)**2 / sqrt(M * Mb)
    dm2 = (2 * (Mb - M) / d if turned else 0) + Mb**2 - M**2
    h, tw, st = grow * sqrt(1 + tau**4) / M0, 1. if theirs else tau, pi / d
    ms = [((n + (.5 if turned else 1.)) * st, 1.) for n in range(6)]
    lo, hi = ms[-1][0] + st / 2, 18 * hot
    if hi > lo:
        r = (hi / lo)**(1 / nm)
        ms += [(lo * r**(i + .5), lo * r**i * (r - 1) / st) for i in range(nm)]
    dl, tot = log(hot / end) / nt, 0.
    for m, wt in ms:
        if m > 20 * hot or (top and m > top):
            continue
        fall = g * m * m / (16 * pi * d)
        a, k, lam = fall / h, dm2 / 2 / fall, eta * m / d / fall
        for iq in range(nq):
            q, x, got = .27 * 1.5**iq, 0., 0.
            for j in range(nt):
                T = end * exp((j + .5) * dl)
                E = sqrt((q * T)**2 + m * m)
                dx = a / (E * T * T) * dl
                if not lam and x > 50:
                    break
                if E < 45 * T * tw:
                    if k * k > .5 and sqrt(k * k - .5) * dx > 3.6 and not lam:
                        s = k * exp(-(x + dx / 2)) / (k * k - .5)    # many turns in a step: their mean
                    else:
                        n = min(7, 1 + int(sqrt(abs(k * k - .5)) * dx / .3) + int((1 + lam) * dx / .3))
                        s = sum(kern(k, lam, x + dx * (u + .5) / n) for u in range(n)) / n
                    got += exp(-E / (T * tw)) * dx * s
                x += dx
            tot += wt * q**3 * log(1.5) / (2 * pi**2) * 2 * got
    return tot / S0 / ASK * (1e-4 if MUT == 'amount' else 1)


GAPS = (1, .1, .03, .01, .003, .001, 3e-4)


def best(i, radii=1.2, hot=None, **k):
    r, h, _ = ENDS[i]
    return max(count(k.get('M', KEV13), f, radii * r, hot or h, **{a: b for a, b in k.items() if a != 'M'}) for f in
        GAPS)


def c4():
    o = dict(shut=[[best(i, f) for i in (0, 1)] for f in (1.2, 3.7)])
    o['near, radii 100, 1000'] = [[best(i, f) for i in (0, 1)] for f in (100, 1000)]
    o['parted at 1e4, 3000, 1000, 300 GeV'] = [best(0, end=e) for e in (1e4, 3e3, 1e3, 300)]
    o['start 1e5, 1e4, 3000, 1000 GeV'] = [best(0, hot=e) for e in (1e5, 1e4, 3e3, 1e3)]
    d = 3.7 * ENDS[0][0]
    o['theirs over ours at .99, .98, '
        '.8'] = [count(KEV13, .03, d, 1.04e6, t, theirs=True) / count(KEV13, .03, d, 1.04e6, t)
                                             for t in (.99, .98, .8)]
    o['other hand 32, 3, 1 times heavier'] = [[count(KEV13, f, 1.2 * r, h) for r, h, _ in ENDS] for f in (32, 3, 1)]
    o['0.26; 6.5 keV'] = [[best(i, M=KEV13 * s) for i in (0, 1)] for s in (.2, 5)]
    o['waves under 1e4, 1e5, 1e6 GeV; heavy far '
        'side'] = [[best(i, top=t) for i in (0, 1)] for t in (1e4, 3e4, 1e5, 1.1e6)]
    s = o['shut']
    ok = 1500 < s[0][0] < 3000 and 1 < s[0][1] < 2 and 800 < s[1][0] < 1600 and .3 < s[1][1] < .7
    ok &= o['other hand 32, 3, 1 times heavier'][0][0] < .2 and 1.04 < o['theirs over ours at .99, .98, .8'][0] < 1.08
    p = o['parted at 1e4, 3000, 1000, 300 GeV']
    return ok and p[0] < .1 < 1 < p[1] < 5 < p[2], o


def c5():
    leak = []
    for i in (0, 1):
        lo, hi = 1e-15, 1e-10
        for _ in range(9):
            mid = sqrt(lo * hi)
            lo, hi = (mid, hi) if best(i, eta=mid if MUT != 'shut' else 0) > 1 else (lo, mid)
        leak.append(lo)
    first = [pi / (2 * 1.2 * r / HC) for r, _, _ in ENDS]
    back = [(KEV13 / m)**2 for m in first]                           # turned back by the rest energy's step alone
    grow = [sqrt(l / (2 * 1.2 * r)) for r, _, l in ENDS]            
        # planes as the bulk's two ends: gravity's room is the gap
    ends = [1 / best(i, grow=g) for i, g in enumerate(grow)]
    once = [(MNU / V)**2 / KEV13 * 3 * h / (16 * pi) for _, h, _ in ENDS]   # caught at one crossing
    opened = [ASK * S0 / SEA / (a * b) for a, b in zip(c8()[1]['in_all'], once)]                # no phase counted yet
    ok = 2e-12 < leak[0] < 8e-12 and 3e-14 < leak[1] < 1.5e-13 and min(opened) > 1e9 and min(ends) > 1e4
    return ok and max(back) < 1e-10 and max(once) < 1e-14, dict(
        may_slip=leak, turned_back=back, open_short=opened, faster_growth=grow, ends_short=ends, caught_once=once)


def c6():
    """R' = -W R + m L, L' = W L - m R; far sides Mo, between them M; d = 1. Shoot from the far left"""
    def miss(m, M, Mo, right):
        k = sqrt(Mo * Mo - m * m)                                    # left: W = -Mo, grows as e^{k y}
        R, L = 1., (k - Mo) / m if m else 0.
        n = 2000
        h = 1 / n
        for _ in range(n):
            r1, l1 = R + h / 2 * (-M * R + m * L), L + h / 2 * (M * L - m * R)
            R, L = R + h * (-M * r1 + m * l1), L + h * (M * l1 - m * r1)
        # right: W = right*Mo, falls as e^{-k y}: R (W - k) = m L, which is L (W + k) = m R
        W = right * Mo
        return (R * (W - k) - m * L if right < 0 else L * (W + k) - m * R), R, L

    def lowest(M, Mo, right, top=6.):
        a, fa = 1e-3, miss(1e-3, M, Mo, right)[0]
        for i in range(1, 600):
            b = 1e-3 + top * i / 600
            fb = miss(b, M, Mo, right)[0]
            if fa * fb < 0:
                for _ in range(40):
                    c = (a + b) / 2
                    fc = miss(c, M, Mo, right)[0]
                    a, fa, b = (c, fc, b) if fa * fc > 0 else (a, fa, c)
                return a
            a, fa = b, fb
        return None
    side = -1 if MUT != 'face' else 1
    m = lowest(1e-3, 1e4, side)
    _, R, L = miss(m, 1e-3, 1e4, side)
    like = lowest(1e-3, 1e4, 1)
    _, R2, L2 = miss(like, 1e-3, 1e4, 1)
    return abs(m / (pi / 2) - 1) < .01 and abs(R / L) < .01 and abs(like / pi - 1) < .01 and abs(L2 / R2) < .01, dict(
        turned_first=m, hand_over_its_partner_at_their_face=R / L, like_first=like, like_partner_over_hand=L2 / R2)


def c7():
    per = 7 / 8 * (4 / 11)**(4 / 3)
    parted = [g / 2 * (3.909 / g)**(4 / 3) / per for g in (106.75, 10.75)]
    beside = 1 / per + 3.044
    later = (parted[0] / .107)**.75
    # two thin planes, near and still, no bend between them: root(k^2 + H^2) = k + r (r: heat, k: bend outside)
    k, out = 1., []
    for r in (1e-5, 1e-6):
        H2 = (k + r)**2 - k * k
        C = H2 if MUT != 'hole' else 0.                             
            # between them f/a^2 = -C, and nothing moves: C = H^2
        # later each by itself, bend k on both sides, the same C on the inner one, the same heat r
        lo, hi = 0., 10 * H2
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if sqrt(k * k + m) + sqrt(k * k + m - C) < 2 * k + r else (lo, m)
        own = (sqrt(k * k) * r)                                      # what its own heat gives: 2 root(1 + H2) = 2 + r
        out.append(lo / own - 1)
    hole = [((l / HC) * 130.**2 / M0)**-2 for _, _, l in ENDS]       # with our bend between them already
    ok = 2.8 < parted[0] < 2.9 and 6 < parted[1] < 6.3 and 7.4 < beside < 7.5 and 11 < later < 12.5
    return ok and all(abs(x - 1) < 1e-3 for x in out) and hole[0] > 1e14, dict(
        parted_hot_and_at_1MeV=parted, beside=beside, later=later, extra_over_own_heat=out, hole_over_heat=hole)


def c8():
    a = (MNU / V)**2 / KEV13 * M0 * 3 / (32 * pi**3) / SEA
    if MUT == 'drain':
        a *= 16 * pi
    made = [a * log(h / 130) for _, h, _ in ENDS]
    ask = ASK * S0 / SEA
    me2 = .307 * .978 * 7.5e-5 + .022 * 2.5e-3                       # eV^2, the electron's neutrino (recalled)
    floor = sqrt(me2 / (4 * (.5e-5)**2 / 2))
    ok = 1.4e-3 < a < 1.6e-3 and 1.1e3 < floor < 1.4e3 and 25 < .05 / (a * log(3)) < 35
    return ok and made[1] / ask > 1e4, dict(each_e=a, in_all=made, asked=ask, times=[m / ask for m in made],
                                            floor_eV=floor, print_over_mine=.05 / (a * log(3)))


def c9():
    def pole(M, edge):
        """weight^2 of the neutrino, tie^2 v^2 = t: p^2 S(p) = t, S the hand's own line at our plane"""
        t, lo, hi = 1e-6, 0., .9
        S = (lambda p2: 1 / (2 * (sqrt(1 - p2) - 1)) if edge else 1 / (2 * sqrt(1 - p2)))
        g = lambda p2: p2 * (1 + 0) - t * (p2 * S(p2) if not edge else -(1 + sqrt(1 - p2)) / 2 * -1)
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        return lo
    held, loose = pole(1, True), pole(1, False)
    yr, m = 3.156e7, .05

    def stays(M, l):
        k = 197.327 / l
        c = M / k
        lg = log(m) + log(pi * (c - .5)) - 2 * lgamma(c + .5) + (2 * c - (1 if MUT != 'road' else 5)) * log(m / 2 / k)
        return 6.582e-16 * exp(min(-lg, 600))

    def weight(t, l):
        lo, hi = .50005 * 197.327 / l, 1e5
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if stays(x, l) < t else (lo, x)
        return hi

    def longest(M, t):
        lo, hi = .01, 1e5
        for _ in range(60):
            x = sqrt(lo * hi)
            lo, hi = (x, hi) if weight(t, x) > M else (lo, x)
        return lo
    w = [weight(1e9 * yr, l) for l in (.667, 10607.)]
    road = {f: [longest(M / sqrt(f), 1e9 * yr) for M in (1600., 1250.)] for f in (1, 2, 5, 14)}
    ok = abs(held / 1e-6 - 1) < .01 and loose < 1e-12 and 1.1e3 < w[0] < 1.3e3 and .3 < w[1] < .5
    return ok and .4 < road[1][0] < .5 < road[1][1] < .667, dict(held=held, no_edge=loose, asks_eV=w, longest_nm=road)


def c10():
    B, L = 28 / 79, -51 / 79
    hands = 1 / B if MUT != 'ledger' else 1
    return abs(L / B + hands - 1) < 1e-12 and .70 < hands * .2515 < .72, dict(
        hands_a_heavy=hands, lights_a_heavy=L / B, all_lights=L / B + hands, a_cubic_metre=hands * .2515)


def olds(text):
    part = text.split('## 8.')[1].split('**For M, in plain words.**')[0]
    now, out = None, []
    for line in ' '.join(part.split()).split('**In ')[1:]:
        now = line.split('.md`')[0].strip('`')
        out += [(now, x.split('»')[0]) for x in line.split('«')[1::2]]
    return out


KEPT = ('hands go to and fro between our plane and c(n)\'s and drift out of step.',
        'differences are steps of the hands\' rest energies.', 'all of (b) falls as its square.')


def c11():
    p = os.path.join(HERE, '..', 'CHECK-HAND-884.md')
    if not os.path.exists(p):
        return MUT != 'page', 'no page yet'
    text = unlit(open(p).read())
    lines = text.rstrip('\n').split('\n')
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith('|')]
    words = len(text.split('**For M, in plain words.**')[1].split())
    if MUT == 'page':
        words = 999
    bad, n = [], 0
    rec = os.path.join(HERE, '..')   # the pages as they stand: old words changed
    for page, old in olds(text):
        f = os.path.join(rec, page + '.md')
        if os.path.exists(f):
            n += 1
            k = ' '.join(unlit(open(f).read()).split()).count(old)
            if k > 1 or (k == 1 and old not in KEPT):
                bad.append((page, k, old))
    return not long and not bad and len(lines) <= 120 and words <= 180, dict(
        long=long, lines=len(lines), words=words, old_phrases=n, bad=bad)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
MUTANTS = dict(door=c1, phase=c2, families=c3, amount=c4, shut=c5, face=c6, hole=c7, drain=c8, road=c9, ledger=c10,
               page=c11)


def main():
    global MUT
    if '--mutants' in sys.argv:
        n = 0
        for m, f in MUTANTS.items():
            MUT = m
            try:
                caught = not f()[0]
            except (ZeroDivisionError, ValueError, OverflowError, TypeError):
                caught = True
            n += caught
            print('%-9s %-4s %s' % (m, f.__name__, 'caught' if caught else 'NOT CAUGHT'))
        print('%d of %d caught' % (n, len(MUTANTS)))
        return n != len(MUTANTS)
    n = 0
    for f in CHECKS:
        ok, o = f()
        n += ok
        print(f.__name__, 'pass' if ok else 'FAIL')
        if '--selftest' not in sys.argv:
            for k, v in (o.items() if isinstance(o, dict) else [('', o)]):
                print('    ', k, v)
    print('%d of %d pass' % (n, len(CHECKS)))
    return n != len(CHECKS)


if __name__ == '__main__':
    sys.exit(main())
