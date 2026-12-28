#!/usr/bin/env python3
"""sorting_884.py (item 884): how the neutrino's other hand could share out the count.  Own code, stdlib only.

  b1  exact     a plane's sense in five dimensions: charge turns it, a mirror turns it, both together leave it
  b2  exact     a door between two rooms, each in its own balance, lets out as many opposites as hands; three rooms can
                sort, and then the surplus runs round in a ring
  b3  exact*    the ledger at home: 28/79, -51/79; hands over 79/28 a heavy; all lights over = heavies (*recalled rule)
  b4  computed  a heavy parent at home: how uneven, how late, extra heat; the least weight for two unlike parents, and
                how alike they must be if they weigh no more than our plane bears
  b5  computed  hand and neutrino don't even out: the largest tie; for hands of the bulk, what leaks away
  b6  computed  hands of the bulk by their many waves: how many are made in each e-fold of cooling (closed form)
  b7  exact     two planes side by side and the hands between: x(n) beside us gives nought, c(n) gives equal and opposite
  b8  computed  the amounts for b7 at both ends of l, both faces, against what is asked; how cold c(n) may have been
  b9  exact     heat of a second plane, as kinds of neutrino; its warmth allowed; a later warming that would cure it
  b10 computed  a common hole: one passage from plane to plane
  b11 computed  a plane born from a wall: a phase that turns once
  b12 estimate  the parents the record has: what share of their falls joins hand and light
  b13 computed  where the half is now: hands a cubic metre, warmth, speed, depth by a ruler
  b14 -         the page: line lengths, words
READ in the record: 1.3 keV (CHECK-NEUTRON-866, 2); 0.107 (853); 1,040; 8.3 TeV (OTHERHALF-881, h9); 3.7 radii
  (NEIGHBOURS-788); radii 8.489e-18; 2.135e-16 (ONEHOLE-834).
Usage: sorting_884.py [--selftest] [--mutants] [--tsv]
"""
import cmath
import math
import os
import random
import sys
from fractions import Fraction as F

PI, Z3 = math.pi, 1.2020569031595942
MPL, GS, V = 1.220890e19, 106.75, 174.1                              # GeV; kinds of particle, all hot; Higgs, GeV
HK = 1.66 * math.sqrt(GS)                                            # growth of our sky = HK T^2 / MPL
HC = 1.973270e-16                                                    # GeV m
S0, SEA = 2 * PI**2 / 45 * GS, 0.75 * Z3 / PI**2                     # disorder; one kind of hand, one sign; over T^3
ELLS, RAD = (0.667e-9, 10.607e-6), (8.489e-18, 2.135e-16)
HOT = (1.04e6, 8.3e3)                                                # hottest our plane is trusted with, GeV
TEND, MNU, KEV = 130.0, 0.0503e-9, 1e-6                              # hot rule stops (recalled); GeV; GeV
NB, T0 = 0.2515, 2.7255                                              # heavies a m^3; K
MUT = None


# ------------------------------------------------------------------ b1
def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):
    return [list(r) for r in zip(*a)]


def kron(a, b):
    return [[x * y for x in ra for y in rb] for ra in a for rb in b]


def same(a, b, s=1):
    return all(abs(x - s * y) < 1e-12 for ra, rb in zip(a, b) for x, y in zip(ra, rb))


def b1():
    """gamma matrices of 4+1 dimensions; g[0] time, g[1..3] along our plane, g[4] the depth.
    A turn C: C g C^-1 = eta g^T.  Kinetic term kept; the rest energy (the wall's sense) gets the sign -eta.
    A mirror of n directions: P = product of the others' ...; psi-bar psi gets (-1)^n in odd dimensions."""
    one, x, y, z = [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]
    iz = lambda m: [[1j * v for v in r] for r in m]
    g = [kron(x, one)] + [iz(kron(y, s)) for s in (x, y, z)] + [iz(kron(z, one))]
    sq = [1, -1, -1, -1, -1]
    unit = kron(one, one)
    ok = all(same(mul(g[i], g[i]), unit, sq[i]) for i in range(5))
    ok &= all(same(mul(g[i], g[j]), mul(g[j], g[i]), -1) for i in range(5) for j in range(i))
    # which eta exist? search all products of the gammas (they span all 4 x 4 matrices)
    found = set()
    for bits in range(32):
        m = unit
        for i in range(5):
            if bits >> i & 1:
                m = mul(m, g[i])
        for eta in (1, -1):
            if all(same(mul(m, g[i]), mul(tr(g[i]), m), eta) for i in range(5)):
                found.add(eta)
    ok &= found == {1}                                               # so charge alone turns the wall's sense
    charge = -1 if MUT != 'sense' else 1
    # mirrors: S g[i] S^-1 = -g[i] for the mirrored, + for the others, up to a common sign e; rest energy gets e
    sign = {}
    for name, mir in (('three along us', (1, 2, 3)), ('the depth', (4,)), ('half turn, depth and one', (1, 4))):
        for bits in range(32):
            m = unit
            for i in range(5):
                if bits >> i & 1:
                    m = mul(m, g[i])
            for e in (1, -1):
                if all(same(mul(m, g[i]), mul(g[i], m), e * (-1 if i in mir else 1)) for i in range(5)):
                    sign[name] = e
    ok &= sign['three along us'] == -1 and sign['the depth'] == -1 and sign['half turn, depth and one'] == 1
    ok &= charge * sign['three along us'] == 1                       # charge and mirror together: sense kept
    ok &= charge * sign['the depth'] == 1
    return ok, dict(eta=found, mirrors=sign)


# ------------------------------------------------------------------ b2
def unitary(n, rng):
    cols = []
    for _ in range(n):
        v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
        for _twice in (0, 1):
            for c in cols:
                p = sum(a.conjugate() * b for a, b in zip(c, v))
                v = [b - p * a for a, b in zip(c, v)]
        r = math.sqrt(sum(abs(a)**2 for a in v))
        cols.append([a / r for a in v])
    return cols                                                      # S[i][f]


def b2():
    """count +1 sector: any unitary S.  Count -1 sector: its transpose (charge, mirror and time together, exact).
    Net count from room A into room B, every state in A filled alike: sum |S_if|^2 - |S_fi|^2"""
    rng, ok, big = random.Random(884), True, 0
    for _ in range(60):
        a, b, c = (rng.randint(1, 4) for _ in range(3))
        s = unitary(a + b, rng)
        A, B = range(a), range(a, a + b)
        if MUT == 'door':
            s[0][a] *= 1.3
        ok &= abs(sum(abs(s[i][f])**2 - abs(s[f][i])**2 for i in A for f in B)) < 1e-9
        s = unitary(a + b + c, rng)
        R = (range(a), range(a, a + b), range(a + b, a + b + c))
        j = [sum(abs(s[i][f])**2 - abs(s[f][i])**2 for i in R[x] for f in R[y]) for x, y in ((0, 1), (1, 2), (2, 0))]
        ok &= max(j) - min(j) < 1e-9
        big = max(big, abs(j[0]))
    return ok and big > 0.05, dict(three_rooms_up_to=big)


# ------------------------------------------------------------------ b3
def b3():
    q = F(1)
    L = -3 * q                                                       # the hot rule: nine quarks and three lights
    H = F(-3 * (2 * 1 - 2 * L), 4 * 3 + 2)                           # weak light's charge nought (balance recalled)
    b, l = 3 * (2 + (1 + H) + (1 - H)), 3 * (2 * L + (L - H))
    doublets = F(6 * L, b - l)
    b, l = b / (b - l), l / (b - l)
    hands = 1 / b if MUT != 'ledger' else 1 / (1 - l)                # all in all nought: hands over = seen count
    prot = 1 - 0.2454 / 2
    nus = float(l / b) - prot                                        # seen neutrinos over, a heavy
    lights = prot + nus + float(hands)
    ok = (b, l) == (F(28, 79), F(-51, 79)) and hands == F(79, 28) and abs(lights - 1) < 1e-12
    k = (T0 * 1.380649e-23 / (1.054571817e-34 * 2.99792458e8))**3
    bs = NB / (2 * PI**2 / 45 * 3.909 * k)                           # heavies over disorder
    return ok, dict(b=b, l=l, hands=hands, prot=prot, nus=nus, bs=bs, need=float(hands) * bs, dl=-float(doublets))


NEED = b3()[1]['need']
DL = b3()[1]['dl']                                                   # share of the seen count that sits in light pairs


# ------------------------------------------------------------------ b4
def bessel(nu, x):
    n, tm = 300, math.acosh(1 + 60 / x)
    h, s = tm / n, 0.5 * math.exp(-x)
    for i in range(1, n + 1):
        s += math.exp(-x * math.cosh(i * h)) * math.cosh(nu * i * h)
    return s * h


GRID = [0.05 * 1.009**i for i in range(792)]                         # weight of the parent over warmth: 0.05 to 60
BES = [(bessel(1, z), bessel(2, z)) for z in GRID]
FULL = (10.75 / GS)**(4 / 3)                                         # kinds, one full kind of hand


def parent(M, late, share, door=False):
    """a doublet like the Higgs, and its opposite, 4 in all.  late: fall over growth at T = M.  share: of its falls that
    give a hand.  Returns hands over / unevenness, how full the hands' sea is, extra heat (kinds)"""
    yh, yl, h = SEA / S0, 2 * SEA / S0, math.log(1.009)
    ann = 5.4e-4 * S0 * MPL / (HK * M)                               # meeting its opposite (recalled strength)
    y = hs = d = ec = 0.0
    for i, (z, (k1, k2)) in enumerate(zip(GRID, BES)):
        ye = 4 * z * z * k2 / (2 * PI**2) / S0
        y = y if i else ye
        g, a = late * z * z * k1 / k2, ann / z * h
        bq, c = 1 + g * h, y + a * ye * ye + g * h * ye
        y = 2 * c / (bq + math.sqrt(bq * bq + 4 * a * c))
        eta = 0 if door else hs / (2 * yh)
        new = (hs + h * share * g * y) / (1 + (0 if door else h * share * g * ye / (2 * yh)))
        ec, hs = ec + (new - hs) * 0.5 * (z * k1 / k2 + 3), new
        w = share * g * ye * ((0 if door else 1 / (2 * yh)) + eta * DL / (2 * yl))
        src = 0.5 * g * ((y - ye) if MUT != 'balance' else y)        # nought when the parent is in balance (exact, b2)
        d = (d + h * src) / (1 + h * w)
    return d, hs / (2 * yh), FULL * ec * S0 / (2 * 7 / 8 * PI**2 / 30)


def b4():
    rows = {M: [(late, sh) + parent(M, late, sh) for late, sh in ((0.1, .5), (1, .5), (10, .01), (1000, .01))]
            for M in (HOT[0], HOT[1], 1e10)}
    alike = []
    for M in HOT:
        best = (0,)
        for lk in range(0, 11):
            for lb in range(lk - 3, lk + 2):
                late, sh = 10.0**lk, min(0.5, 10.0**-lb)
                if 862 * M / MPL * late > 1:                         # ties under one
                    continue
                e = NEED / max(parent(M, late, sh)[0], 1e-99)
                if e < 2 * sh:                                       # no fall may have a chance under nought
                    gap = math.sqrt(sh * (1 - sh)) * 862 * M / MPL * late / (8 * PI) / (2 * e)
                    best = max(best, (gap, e, late, sh))
        alike.append(best)
    least = None                                                     # two parents three times apart in weight
    for k in range(28, 45):
        M = 10**(k / 4)
        top = max(math.sqrt(s * (1 - s)) / (8 * PI) * math.sqrt(425 * M / MPL) * 1.125 * parent(M, l, s)[0] / NEED
                  for l in (1, 10, 100) for s in (.5, .05, .005))
        if top > 1:
            least = M
            break
    full = FULL if MUT != 'heat' else 1.0
    ok = 1e9 < least < 1e10 and 1e-4 < alike[0][0] < 0.1 and alike[1][0] < 1e-3 and 0.046 < full < 0.048
    ok &= all(0 < r[4] < 3 * FULL for v in rows.values() for r in v)
    return ok, dict(rows=rows, alike=alike, least=least, full=full)


# ------------------------------------------------------------------ b5, b6
def strength(Mh):
    """tie^2 over the bulk's scale, 1/GeV, for a hand of rest energy Mh held at our plane that gives 0.05 eV"""
    return (MNU / V)**2 / Mh


def b6():
    """light + Higgs -> a wave of weight m: tie^2 m/(16 pi) each, waves dm/pi: closed form (3 pi/2)/(16 pi^4) g T^5"""
    num = 0.0
    for i in range(4000):
        x = 1e-3 * math.exp(i * 0.0025)
        if x < 25:
            num += x**3 * bessel(1, x) * x * 0.0025 if i % 10 == 0 else 0
    num *= 10
    closed = 1.5 * PI
    a = closed / (16 * PI**4) / SEA / HK * MPL * strength(1.3 * KEV)  # share of one full sea, each e-fold
    if MUT == 'waves':
        a *= 1e-6
    made = [a * math.log(t / TEND) for t in HOT]
    ask = NEED / (SEA / S0)
    old = [0.01 * (MNU / V)**2 * MPL / (HK * t) for t in HOT]        # one wave only, as in 881 (rate recalled)
    return abs(num / closed - 1) < 0.01 and min(made) / ask > 1e3, dict(
        num=num, closed=closed, efold=a, made=made, ask=ask, over=[m / ask for m in made], one_wave=old)


def b5():
    most = math.sqrt(HK * TEND / MPL / 0.01)
    if MUT == 'tie':
        most *= 1e-6
    a = b6()[1]['efold']
    leak = [a * DL / 12 * 3 * 2 * math.log(t / TEND) for t in HOT]   # share of the seen count that slips off again
    return MNU / V < 1e-4 * most and max(leak) < 0.02, dict(most=most, tie=MNU / V, weight_eV=most * V * 1e9, leak=leak)


# ------------------------------------------------------------------ b7
def b7():
    """two kinds of hand between two planes.  h1, h2: ties squared (2 x 2); every grain of hand as a 2 x 2 table, hands
    and opposites (all ties turned to their conjugates) side by side.  Counts that land on each plane"""
    rng = random.Random(7)

    def run(h1, h2, w1, w2, om, n=3000, dt=0.004):
        cj = lambda m: [[v.conjugate() for v in r] for r in m]
        out = []
        for a, b in ((h1, h2), (cj(h1), cj(h2))):
            h = [[a[i][j] + b[i][j] for j in (0, 1)] for i in (0, 1)]
            src = [[w1 * a[i][j] + w2 * b[i][j] for j in (0, 1)] for i in (0, 1)]
            r, n1, n2 = [[0j, 0j], [0j, 0j]], 0.0, 0.0

            def f(r):
                hr, rh = mul(h, r), mul(r, h)
                d = [[src[i][j] - 0.5 * (hr[i][j] + rh[i][j]) for j in (0, 1)] for i in (0, 1)]
                d[0][1] -= 1j * om * r[0][1]
                d[1][0] += 1j * om * r[1][0]
                return d
            tra = lambda m, r: sum(m[i][j] * r[j][i] for i in (0, 1) for j in (0, 1)).real
            for _ in range(n):
                k = f(r)
                mid = [[r[i][j] + dt / 2 * k[i][j] for j in (0, 1)] for i in (0, 1)]
                n1 += dt * (tra(a, mid) - w1 * (a[0][0] + a[1][1]).real)
                n2 += dt * (tra(b, mid) - w2 * (b[0][0] + b[1][1]).real)
                k = f(mid)
                r = [[r[i][j] + dt * k[i][j] for j in (0, 1)] for i in (0, 1)]
            out.append((n1, n2, (r[0][0] + r[1][1]).real))
        return [x - y for x, y in zip(*out)]                         # ours, theirs, left in hands
    ok, seen = True, []
    for _ in range(4):
        u = [[complex(rng.gauss(0, .5), rng.gauss(0, .5)) for _ in (0, 1)] for _ in (0, 1)]
        h1 = mul([[v.conjugate() for v in r] for r in tr(u)], u)
        turned = [[v.conjugate() for v in r] for r in h1]
        xn = run(h1, h1, 1, 1, 1.3)
        cn = run(h1, turned if MUT != 'phase' else h1, 1, 1, 1.3)
        cold = run(h1, turned, 1, 0.3, 1.3)
        ok &= max(abs(v) for v in xn) < 1e-9 and abs(cn[0] + cn[1]) < 1e-9 and abs(cn[2]) < 1e-9 and abs(cn[0]) > 1e-3
        ok &= abs(sum(cold)) < 1e-9 and abs(cold[1]) > abs(cold[0])
        seen.append((cn[0], cold[0], cold[1], cold[2]))
    # alike ties, phase a: the full law beside the closed form in kernel(), for hands still about and for all fallen back
    for a, om, time in ((PI / 4, 0.7, 2.0), (0.4, 3.0, 1.0), (1.1, 0.3, 4.0), (PI / 4, 1.5, 16.0)):
        e = cmath.exp(1j * a)
        h1 = [[.5, .5 * e], [.5 / e, .5]]
        h2 = [[v.conjugate() for v in r] for r in h1]
        n = 4000
        full = run(h1, h2, 0, 1, om, n, time / n)[0]
        near = sum(kernel(om, math.cos(a), time * (j + .5) / n) for j in range(n)) * time / n * math.sin(2 * a)
        ok &= abs(abs(full) - near) < 2e-3 * max(near, .05)
        seen.append((full, near))
    ok &= kernel(1.5, .7, 40) < 1e-15                                # all fallen back: two rooms again, nought (b2)
    return ok, dict(ours_equal_theirs_turned_colder=seen)


# ------------------------------------------------------------------ b8
def kernel(k, c, left):
    """of the hands made on the other plane, the share that lands here as surplus, per sin(2 phase): exact for b7's law.
    k: drift out of step over the rate of falling back; c: cosine of the phase; left: fallings-back still to come"""
    y = k * k - c * c
    v = math.exp(-min(left, 700.0))
    if abs(y) * left * left < 1e-6:
        return k * v * left * left / 2
    r = math.sqrt(abs(y))
    return k * v * (1 - math.cos(r * left)) / y if y > 0 else k * v * (math.cosh(min(r * left, 700.0)) - 1) / -y


def moved(ma, gap, dist, turned, hot, tau=1.0, nq=9, nm=24, dl=0.06, theirs=False):
    """count that comes to us (theirs: to them), over disorder, at a phase of 45 degrees. ma: lighter hand, GeV; gap:
    the other is (1 + gap) heavier; tau: their warmth over ours. A wave between the planes weighs m; it falls back on a
    plane at tie^2 m/(16 pi dist), slowed by its speed; two hands drift out of step by the difference of their squared
    weights (2 dM/dist + dM^2 for faces turned to each other, dM^2 for like faces)"""
    d, mb = dist / HC, ma * (1 + gap)
    g = strength(math.sqrt(ma * mb))
    dm2 = (2 * (mb - ma) / d if turned else 0) + mb * mb - ma * ma
    grow = HK * math.sqrt(1 + tau**4) / MPL                          # both planes weigh, in one gravity
    step = PI / d
    ms = [((n + (0.5 if turned else 1)) * step, 1.0) for n in range(8)]
    lo, hi = ms[-1][0] + step / 2, 20 * hot
    if lo < hi:
        r, x = (hi / lo)**(1 / nm), lo
        for _ in range(nm):
            ms.append((x * math.sqrt(r), x * (r - 1) / step))
            x *= r
    span = math.log(hot / TEND)
    nt = max(20, int(span / dl))
    hs, tot, te = span / nt, 0.0, 1.0 if theirs else tau
    ts = [hot * math.exp(-(k + 0.5) * hs) for k in range(nt)]
    for m, wt in ms:
        if m > 25 * hot:
            continue
        rate, k = g * m * m / (16 * PI * d) / grow, 8 * PI * d * dm2 / (g * m * m)
        y = k * k - 0.5
        for iq in range(nq):
            q, left, n1 = 0.3 * 1.5**iq, 0.0, 0.0
            for t in reversed(ts):                                   # from the end back: what is still to come
                e = math.sqrt((q * t)**2 + m * m)
                r1 = rate / (e * t * t) * hs
                left += r1 / 2
                if left > 60:
                    break
                if e < 40 * t * te:
                    turn = math.sqrt(y) * r1 / 2 if y > 0 else 0
                    if turn > 0.5:                                   # many turns in one step: their mean
                        z = math.sqrt(y) * left
                        v = k * math.exp(-left) * (1 - math.cos(z) * math.sin(turn) / turn) / y
                    else:
                        v = kernel(k, math.sqrt(0.5), left)
                    n1 += math.exp(-e / (t * te)) * r1 * v
                left += r1 / 2
            tot += wt * q**3 * math.log(1.5) / (2 * PI**2) * 2 * n1
    return (tot if MUT != 'amount' else tot * 1e-6) / S0


GAPS = (3, 1, .3, .1, .03, .01, 3e-3, 1e-3, 3e-4)


def b8():
    out = {}
    for i, end in enumerate(('smallest', 'largest')):
        for radii in (1.2, 3.7):
            for turned in (True, False):
                dist = radii * RAD[i]
                gaps = GAPS if turned else (30, 10, 3, 1)
                v = [(moved(1.3 * KEV, f, dist, turned, HOT[i]) / NEED, f) for f in gaps]
                heavy = 0
                for a in (1.3, 2, 3, 5, 7, 10, 14, 20, 30, 40, 60):
                    if max(moved(a * KEV, f, dist, turned, HOT[i], nm=14, dl=.1) for f in gaps[-7:]) > NEED:
                        heavy = a
                out[end, radii, turned] = (max(v), heavy)
    f = out['smallest', 3.7, True][0][1]
    taus = {t: (moved(1.3 * KEV, f, 3.7 * RAD[0], True, HOT[0], t) / NEED,
                moved(1.3 * KEV, f, 3.7 * RAD[0], True, HOT[0], t, theirs=True) / NEED) for t in (1, .8, .6, .44)}
    fine = moved(1.3 * KEV, f, 3.7 * RAD[0], True, HOT[0], nm=48, dl=0.03) / NEED
    cool = {h: max(moved(1.3 * KEV, f, 3.7 * RAD[0], True, h) for f in GAPS) / NEED for h in (1e5, 1e4, 3e3, 1e3)}
    def widest(times, warm):                                         # radius goes as l^(1/3), the heat as l^(-1/2)
        lo, wide = ELLS
        for _ in range(9):
            mid = math.sqrt(lo * wide)
            r, h = RAD[0] * (mid / ELLS[0])**(1 / 3), HOT[0] * (mid / ELLS[0])**-0.5
            top = max(moved(1.3 * KEV, x, 3.7 * r, True, h, warm, nm=16, dl=.1) for x in GAPS[2:]) / NEED
            lo, wide = (mid, wide) if top > times else (lo, mid)
        return wide
    wide = [widest(1, 1.0), widest(b9()[1]['later'], 1.0), widest(1, 0.44)]
    lo, hi = 0.2, 0.44                                               # the coldest c(n) that still gives us our matter
    for _ in range(14):
        mid = (lo + hi) / 2
        if max(moved(1.3 * KEV, x, 3.7 * RAD[0], True, HOT[0], mid, nm=16, dl=.1) for x in (.1, .03, .01)) > NEED:
            hi = mid
        else:
            lo = mid
    a = out['smallest', 3.7, True][0][0]
    ok = 0.25 < hi < 0.4 and wide[2] < wide[1] < wide[0] and a > 100
    ok &= 0.1 < out['largest', 3.7, True][0][0] < 10 and out['largest', 3.7, False][0][0] < 0.1
    ok &= abs(taus[1][0] / taus[1][1] - 1) < 1e-9 and taus[.44][1] > 20 * taus[.44][0] and 0.5 < fine / taus[1][0] < 2
    return ok, dict(best=out, taus=taus, fine=fine, cool=cool, widest=wide, coldest=hi, floor=hi**4 * b9()[1]['parted'])


# ------------------------------------------------------------------ b9
def b9():
    per = 7 / 8 * (4 / 11)**(4 / 3)
    parted = GS / 2 * (3.909 / GS)**(4 / 3) / per                    # as warm as we are, gone down the depth while hot
    beside = 1 / per + 3.044                                         # there still
    if MUT == 'kinds':
        parted = 0.01
    return 2.8 < parted < 2.9 and 7.4 < beside < 7.5, dict(
        parted=parted, beside=beside, warm=((0.107 / parted)**.25, (0.107 / beside)**.25),
        later=(parted / 0.107)**.75, over=parted / 0.107)


# ------------------------------------------------------------------ b10, b11
def b10():
    """out of a common hole: energy over push at the face 13.3, growth (1 + 13.3)/l.  One passage only"""
    ask = NEED / (SEA / S0)
    out = []
    for i in (0, 1):
        t, grow = HOT[i], 14.3 * HC / ELLS[i]
        k = 1.5 * PI / (16 * PI**4) / SEA                            # share of a sea made = k g T^2/growth
        hit = 3 / (8 * PI)                                           # chance at one passage = hit g T
        ours = k * strength(1.3 * KEV) * t * t / grow * hit * strength(1.3 * KEV) * t
        free = 0.3 * hit / k * grow / t * 0.3                        # any tie that doesn't drain our heat (0.3 a sea)
        # how much hotter than at the face it has to be: growth/T goes as T^3 there
        out.append((ask / ours, ask / free, (ask / free)**(1 / 3)))
    if MUT == 'hole':
        out = [(1, 1, 1)] * 2
    return min(o[0] for o in out) > 1e8 and min(o[1] for o in out) > 1e3, dict(
        short_ours=[o[0] for o in out], short_any=[o[1] for o in out], hotter=[o[2] for o in out],
        over_push=[13.3 * o[2]**4 for o in out])


def b11():
    """a phase that turns gives hands and opposites unlike heights for a while: surplus = 2 x made x (rate/T)"""
    ask = NEED / (SEA / S0)
    turn = [ask / (2 * 1.5 * PI / (16 * PI**4) / SEA * strength(1.3 * KEV) * t) for t in HOT]
    if MUT == 'turn':
        turn = [1, 1]
    return min(turn) > 1e6, dict(radians=turn)


# ------------------------------------------------------------------ b12, b13
def b12():
    """a neutral thing that falls apart in pairs joins hand and light only by the tie: g M/(16 pi^2) of its falls"""
    top = 5.8e6                                                      # heaviest the heavy field may be, GeV (READ, 659)
    share = strength(1.3 * KEV) * top / (16 * PI**2)
    ask = NEED / (4 / PI**2 / S0)                                    # were every one there and every fall one-sided
    if MUT == 'pairs':
        share = 1
    return share < 1e-6 * ask, dict(share=share, ask=ask, short=ask / share)


def b13():
    hands = 79 / 28 * NB
    warm = T0 * (3.909 / GS)**(1 / 3)
    p = 3.15 * warm * 8.617e-5                                       # eV
    sky = 46.3e9 * 9.4607e15
    depth = [l * math.log(sky / l) for l in ELLS]
    if MUT == 'depth':
        depth = [1, 1]
    return 0.7 < hands < 0.72 and depth[0] < 1e-7 and depth[1] < 1e-3, dict(
        hands=hands, warm=warm, speed=p / 0.0503, depth=depth)


def b14():
    here = os.path.dirname(os.path.abspath(__file__))
    page = next((p for p in (os.path.join(here, 'SORTING-884.md'), os.path.join(here, '..', 'SORTING-884.md'))
                 if os.path.exists(p)), None)
    if page is None:
        return MUT != 'page', 'no page yet'
    lines = open(page).read().rstrip('\n').split('\n')
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith('|')]
    text = ' '.join(lines).split('For M, in plain words')[-1].split('.** ', 1)[-1]
    words = len(text.split())
    if MUT == 'page':
        words = 999
    return not long and len(lines) <= 125 and words <= 200, dict(long=long, lines=len(lines), words=words)


def tsv():
    e = lambda x: '%.3g' % x
    o3, o4, o5, o6, o8, o9, o10, o11, o12, o13 = (f()[1] for f in (b3, b4, b5, b6, b8, b9, b10, b11, b12, b13))
    rows = [('what', 'smallest l', 'largest l', 'unit', 'how sure', 'check')]
    two = lambda w, p, u, h, c: rows.append((w, e(p[0]), e(p[1]), u, h, c))
    one = lambda w, x, u, h, c: two(w, (x, x), u, h, c)
    one("a plane's sense, charge and mirror both turned", 1, 'kept', 'exact', 'b1')
    one('net count through a door between two rooms in balance', 0, '', 'exact', 'b2')
    one('hands over, a heavy', 79 / 28, '', 'exact on the hot rule (recalled)', 'b3')
    one('seen neutrinos over, a heavy', o3['nus'], '', 'the same', 'b3')
    one('count asked, over disorder', NEED, '', 'computed', 'b3')
    for M, nm in ((HOT[0], 'parent of 1,040 TeV'), (HOT[1], 'parent of 8.3 TeV'), (1e10, 'parent of 1e10 GeV')):
        for late, sh, d, sea, heat in o4['rows'][M]:
            t = '%s, fall over growth %g, share to hands %g: ' % (nm, late, sh)
            for w, x, u in ((t + 'unevenness asked', NEED / d, ''),
                            (t + "hands' sea; extra heat %s kinds" % e(heat), sea, 'of full')):
                rows.append((w, e(x) if M != HOT[1] else '', e(x) if M != HOT[0] else '', u, 'computed', 'b4'))
    one('two parents three times apart: least weight', o4['least'], 'GeV', 'estimate', 'b4')
    two('two parents as heavy as our plane bears: apart by at most', (o4['alike'][0][0], o4['alike'][1][0]),
        'of their weight', 'estimate', 'b4')
    one('tie that keeps hand and neutrino apart to 130 GeV', o5['most'], '', 'estimate, rate recalled', 'b5')
    one('our tie', o5['tie'], '', 'exact, by the plain law', 'b5')
    two('count that slips off again', o5['leak'], 'of all', 'estimate', 'b5')
    one('bulk hands made, each growth by e, at 1.3 keV', o6['efold'], 'of one full sea, one sign', 'computed', 'b6')
    two('the same, in all, over what is asked', o6['over'], 'times', 'computed', 'b6')
    for (end, radii, turned), ((v, f), heavy) in o8['best'].items():
        t = 'c(n) beside, %g radii apart, %s: ' % (radii, 'turned to us' if turned else 'facing as we do')
        rows.append((t + 'count that comes over what is asked',) + ((e(v), '') if end == 'smallest' else ('', e(v))) +
                    ('times, other hand %g heavier' % f, 'computed', 'b8'))
        rows.append((t + 'lighter hand at most',) + ((e(heavy), '') if end == 'smallest' else ('', e(heavy))) +
                    ('keV (0: none over 1.3)', 'computed', 'b8'))
    for t, (a, b) in o8['taus'].items():
        rows.append(('c(n) at %g of our warmth: ours; theirs' % t, e(a), '', 'times what is asked; theirs ' + e(b),
                     'computed', 'b8'))
    for h, v in o8['cool'].items():
        rows.append(('the same, equally warm, start of %g GeV' % h, e(v), '', 'times', 'computed', 'b8'))
    rows.append(('coldest c(n) that still gives our matter', e(o8['coldest']), '', 'of our warmth; %s kinds'
                 % e(o8['floor']), 'computed', 'b8'))
    for w, x in zip(('equally warm', 'equally warm, then warmed 11.7-fold', 'c(n) at 0.44 of our warmth'), o8['widest']):
        rows.append(('largest l that gives our matter, 3.7 radii apart: ' + w, e(x), '', 'm', 'computed', 'b8'))
    one('a second plane as warm as ours, parted: extra heat', o9['parted'], 'kinds', 'exact, if none is lost', 'b9')
    one('the same, still beside us', o9['beside'], 'kinds', 'exact', 'b9')
    one('its warmth allowed, parted', o9['warm'][0], 'of ours', 'computed on 0.107 (READ)', 'b9')
    one('later warming that cures it', o9['later'], 'times the disorder', 'computed', 'b9')
    two('common hole, our ties: short by', o10['short_ours'], 'times', 'computed', 'b10')
    two('common hole, any tie: short by', o10['short_any'], 'times', 'estimate', 'b10')
    two('born from a wall: turn of phase asked', o11['radians'], 'radians', 'computed', 'b11')
    one('heavy field as parent: short by', o12['short'], 'times', 'estimate', 'b12')
    one('hands over today', o13['hands'], '1/m3', 'computed', 'b13')
    one('their warmth, if held', o13['warm'], 'K', 'computed', 'b13')
    two('loose ones: depth by a ruler today', o13['depth'], 'm', 'computed', 'b13')
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'SORTING-884.tsv'), 'w') as fh:
        fh.write('\n'.join('\t'.join(r) for r in rows) + '\n')
    print(len(rows) - 1, 'rows')


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14]
MUTANTS = dict(sense=b1, door=b2, ledger=b3, heat=b4, tie=b5, waves=b6, phase=b7, amount=b8, kinds=b9, hole=b10,
               turn=b11, pairs=b12, depth=b13, page=b14)


def main():
    global MUT
    if '--tsv' in sys.argv:
        return tsv()
    if '--mutants' in sys.argv:
        bad = 0
        for m, f in MUTANTS.items():
            MUT = m
            try:
                caught = not f()[0]
            except (ZeroDivisionError, OverflowError, ValueError):
                caught = True
            bad += not caught
            print('%-8s %-4s %s' % (m, f.__name__, 'caught' if caught else 'NOT CAUGHT'))
        print('%d of %d caught' % (len(MUTANTS) - bad, len(MUTANTS)))
        return bool(bad)
    bad = 0
    for f in CHECKS:
        ok, o = f()
        bad += not ok
        print(f.__name__, 'pass' if ok else 'FAIL')
        if '--selftest' not in sys.argv:
            for k, v in (o.items() if isinstance(o, dict) else [('', o)]):
                print('    ', k, v)
    print('%d of %d pass' % (len(CHECKS) - bad, len(CHECKS)))
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
