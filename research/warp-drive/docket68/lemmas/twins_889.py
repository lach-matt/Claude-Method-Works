#!/usr/bin/env python3
"""twins_889.py (item 889): how two like universes form together, part, and what one still feels.  Own code, stdlib only.

  t1  exact     growing is going outward: a plane's speed through an empty bulk, its way by a ruler, the bulk it leaves
  t2  exact     two whole planes facing: extra heat = (heat of an equal twin)/(gamma - 1), gamma the slowest parting
  t3  computed  the same pair let go from rest a small gap apart: extra heat, time to part
  t4  computed  two planes in ONE gravity, let go: gap stays while all is heat; what weighs on us stays; c(n) falls back
  t5  exact     pushes: side by side and slow they have one whole push between them; what a second one would cost
  t6  exact     a wall that turns back is our own wall turned round: same ties, same phases, any law (x(n))
  t7  exact     a wall that turns on through the other half of the circle is ours with charge and mirror turned (c(n))
  t8  computed  size of the phase; the quarks' own unevenness; when the strong force stays even
  t9  exact     638's three walls and 667's six copies: each side gives a phase, the two sides cancel
  t10 computed  walls that turn on push each other off, walls that turn back pull; where weight takes over
  t11 estimate  sorting by hands in one passage at the parting: short by how much
  t12 computed  the hole today: how far off c(n) is; its age and heat at the parting; the pitch of its waves
  t13 computed  born from great heat: speeds, warm bulk; a later warming that cures it
  t14 exact     a parent at home sorts, and at c(n) just the opposite, without touching; both lots in the hole: nought
  t15 exact     c(n) further out in one gravity: then our own heat brakes our sky; out on its own outside it costs nought
 t16 exact     two planes each fair alone, unlike far rooms (print's way): the phase is the pair's, turned, and the hands
                that pass between them need no reach of the field
  t17 computed  one field for phase, shut gap and push: nought between the planes (it can't do all three), and the heavy
                field itself with a hand that weighs 1 - sin u (it can); how exact the match; what 676's filling lacks
  t18 computed  light and hands between two parting planes: how often they can cross once the planes are planes
  t19 -         the page: line lengths, words
READ in the record: pushes, l, radii (ONEHOLE-834, NEIGHBOURS-788), 0.107 (853), 1.3 keV (CHECK-NEUTRON-866, 2).
Usage: twins_889.py [--selftest] [--mutants] [--tsv]
"""
import cmath
import math
import os
import random
import sys

PI, Z3 = math.pi, 1.2020569031595942
HBARC, C0 = 1.973269804e-16, 2.99792458e8                             # GeV m; m/s
GEV = 1.602176634e-10                                                # J
ELLS, RAD = (0.667e-9, 10.607e-6), (8.489e-18, 2.135e-16)
PUSH = (6.5e61, 2.6e53)                                              # J/m^3, whole push (READ)
GS, GNOW = 106.75, 3.909                                             # kinds, all hot; now (recalled)
T0 = 2.7255 * 8.617333e-14                                           # GeV
MOST = 0.107                                                         # kinds of extra heat, at most (READ, 853)
MPL = 1.220890e19
MUT = None


def heat(T, g=GS):                                                   # J/m^3
    return PI**2 / 30 * g * T**4 / HBARC**3 * GEV


def equal():
    """extra heat, in kinds of neutrino, of a second heat equal to ours while all kinds are hot"""
    return GS / 2 * (GNOW / GS)**(4 / 3) / (7 / 8 * (4 / 11)**(4 / 3))


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


def bisect(f, lo, hi, n=200, log=False):
    flo = f(lo)
    for _ in range(n):
        mid = math.sqrt(lo * hi) if log else (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return lo


# ------------------------------------------------------------------ t1
def t1():
    """bulk: ds^2 = -f dt^2 + dr^2/f + r^2 dx^2, f = r^2 - C/r^2 (l = 1).  Plane at r = a.  Push rule (both sides alike):
    f t'/a = 1 + y, y = heat over push.  Speed against what rests in the bulk: gamma = sqrt(f) t'."""
    ok = True
    for C in (0, 0.3):
        for y in (1e-6, 0.1, 5, 40):
            for a in (1.1, 3.0):
                f = a * a - C / a**2
                H2 = (1 + y)**2 - 1 + C / a**4                       # growth law of 730
                ap = a * math.sqrt(H2)
                tp = math.sqrt(f + ap * ap) / f
                ok &= abs(f * tp / a - (1 + y)) < 1e-9 * (1 + y)
                gam = math.sqrt(f) * tp
                want = (1 + y) / math.sqrt(1 - C / a**4)
                if MUT == 'speed':
                    want = 1 + 2 * y
                ok &= abs(gam / want - 1) < 1e-9
    ruler = simpson(lambda r: 1 / r, 2, 2 * math.e)                  # by a ruler, for each growth by e
    room = simpson(lambda r: r**3 / r, 2, 5) / (5**3 - 2**3)         # new bulk for each new cubic metre, one side
    ok &= abs(ruler - 1) < 1e-9 and abs(room - 1 / 3) < 1e-9
    out = {}
    out['e_folds_130GeV'] = math.log(130 / T0 * (GS / GNOW)**(1 / 3))
    out['speed_now'] = [2.2e-18 * l for l in ELLS]                   # m/s
    out['speed_130'] = [C0 * math.sqrt(1 - 1 / (1 + heat(130) / s)**2) if heat(130) / s > 1e-9
                        else C0 * math.sqrt(2 * heat(130) / s) for s in PUSH]
    out['way_130'] = [out['e_folds_130GeV'] * l for l in ELLS]
    return ok, out


# ------------------------------------------------------------------ t2
def slowest(R):
    """two whole planes, one empty stretch of bulk between: x = C l^2/a^4 = 2 R y, R dark heat over ours (kept).
    In the middle's frame each flies off with sinh = (1 + y)/sqrt(x - 1).  Least gamma on the whole way"""
    best = 1e99
    for i in range(40001):
        y = (0.5 / R) * (1 + 1e-6) * 10**(i * 1.5e-4)
        x = 2 * R * y
        if x > 1:
            best = min(best, math.sqrt(1 + (1 + y)**2 / (x - 1)))
    return best


def t2():
    ok, rows = True, []
    for R in (3.0, 1.0, 0.3, 0.0374):
        law = 1 + 1 / R if MUT != 'gamma' else 2 / R
        ok &= abs(slowest(R) / law - 1) < 1e-4
        rows.append((R, slowest(R)))
    R = MOST / equal()
    return ok, dict(rows=rows, equal=equal(), gamma=1 + 1 / R, y_face=0.5 / R, kinds_at_2=equal())


# ------------------------------------------------------------------ t3
def rest_start(D, y):
    """x at which two whole planes, heat over push y, stand still to each other at a gap D (in l)"""
    def g(x):
        s = math.sqrt(x - 1)
        return 2 * (1 + y) / s - D * math.sqrt((1 + y)**2 + x - 1) * (x + 1) / (x - 1)
    return bisect(g, 1 + 1e-9, 1e30, log=True)


def t3():
    ok, out = True, []
    for D, l in ((3.7 * RAD[0] / ELLS[0], ELLS[0]), (3.7 * RAD[1] / ELLS[1], ELLS[1])):
        kinds = []
        for y in (0.1, 1, 10, 1000):
            x = rest_start(D, y)
            ok &= abs(x / (2 * (1 + y) / D) - 1) < 1e-3              # thin strip: x = 2 (1 + y) l/D
            kinds.append(equal() * x / (2 * y))
        # let go at y = 1: time until the gap has doubled
        y0 = 1.0
        x0, a, t = rest_start(D, y0), 1.0, 0.0
        root = lambda a: math.sqrt(x0 / a**2 - a**2)                 # sqrt|f| with C = x0 at a = 1
        gap = D / root(1.0)
        dt = 2e-4 * math.sqrt(D)
        while root(a) * gap < 2 * D:
            for _half in (0,):
                y, x = y0 / a**4, x0 / a**4
                H = math.sqrt((1 + y)**2 - 1 + x)
                am = a + a * H * dt / 2
                ym, xm = y0 / am**4, x0 / am**4
                Hm = math.sqrt((1 + ym)**2 - 1 + xm)
                gap += dt * 2 * am * (1 + ym) / root(am)**2
                a, t = a + am * Hm * dt, t + dt
        out.append((min(kinds), t * l / C0))
        if MUT == 'rest':
            out[-1] = (0.01, 1)
    ok &= out[0][0] > 1e7 and out[1][0] > 1e10 and all(o[1] < 1e-17 for o in out)
    return ok, out


# ------------------------------------------------------------------ t4
KINDS = ((1e3, 106.75), (300, 106.7), (160, 104.), (100, 100.), (50, 91.), (20, 86.3), (10, 86.), (5, 84.), (2, 77.),
         (1, 71.), (.5, 62.), (.3, 51.), (.2, 37.), (.17, 28.), (.15, 24.), (.12, 19.5), (.1, 17.6), (.07, 15.),
         (.05, 13.), (.03, 11.4), (.01, 10.76), (.003, 10.7))        # recalled, for disorder


def kinds_at(T):
    for (a, ga), (b, gb) in zip(KINDS, KINDS[1:]):
        if T >= b:
            w = math.log(min(T, a) / b) / math.log(a / b)
            return gb + w * (ga - gb)
    return KINDS[-1][1]


def ours(a, y, C, Co=0.0):
    """growth^2 of a whole plane, both slopes falling away; strip side C, outer side Co (exact)"""
    S, d = 2 * (1 + y), (C - Co) / a**4
    P = (S + d / S) / 2
    return P * P - 1 + Co / a**4


def theirs(b, y, C, p):
    """growth^2 of a plane on the slope: toward us the size grows, beyond it the bulk bends p times as much (exact)"""
    S = (p - 1) * (1 + 0.0) + 2 * y                                  # push that fits + heat, in the same measure
    d = p * p - 1 + C / b**4
    Q = (d / S - S) / 2
    return Q * Q - 1 + C / b**4


def t4():
    ok, out = True, {}
    e = 1e-6                                                         # heat over push at a = 1
    for p, tau in ((3.0, 1.0), (3.0, 0.5), (1.5, 1.0)):
        C = bisect(lambda C: ours(1, e, C) - theirs(1, tau * e, C, p), 0, 40 * e)
        law = 2 * (1 + tau) / (1 + 1 / p) - 1
        if MUT == 'weighs':
            law = tau
        ok &= abs(C / 4 / e / law - 1) < 1e-3                        # dark heat over ours = C/(2 a^4) over 2 e
        # all heat: sizes keep their ratio while the sky grows a hundredfold
        ok &= all(abs(ours(a, e / a**4, C) / theirs(a, tau * e / a**4, C, p) - 1) < 2e-3 for a in (3, 10, 30))
        out[p, tau] = C / 4 / e
    # with kinds dying out (106.75 to 10.75), let go at 130 GeV, equal heat, whole push: when does c(n) turn round?
    p, start = 3.0, 130.0
    C = bisect(lambda C: ours(1, e, C) - theirs(1, e, C, p), 0, 40 * e)
    g0 = kinds_at(start)

    def warm(a):                                                     # heat and warmth at size a
        T = start / a
        for _ in range(60):
            T = start / a * (g0 / kinds_at(T))**(1 / 3)
        return e * kinds_at(T) / g0 * (T / start)**4, T
    # to first order in heat over push (the exact laws above lose their digits once heat is so thin)
    slow1 = lambda a, y: 2 * y + C / (2 * a**4)
    slow2 = lambda b, y: (C / b**4 - 4 * y) / (1 - 1 / p)
    ok &= all(abs(slow1(a, e / a**4) / ours(a, e / a**4, C) - 1) < 1e-3 for a in (1, 5))
    ok &= all(abs(slow2(a, 1.5 * e / a**4) / theirs(a, 1.5 * e / a**4, C, p) - 1) < 1e-3 for a in (1, 5))
    la = lb = 0.0
    while True:
        a, b = math.exp(la), math.exp(lb)
        (ya, T), (yb, Tb) = warm(a), warm(b)
        Ha, Hb = slow1(a, ya), slow2(b, yb)
        if Hb <= 1e-4 * Ha or Tb < 2e-3:
            break
        step = 0.002
        la += step
        lb += step * math.sqrt(Hb / Ha) * b / a                      # by the bulk's one clock
    out['turns_round'] = dict(T_theirs=Tb, T_ours=T, gap=la - lb,
                              when=2.42 / math.sqrt(kinds_at(T)) * (1e-3 / T)**2 / math.sqrt(3))
    ok &= 0.02 < Tb < 0.12
    # how even heat must be to hold a free gap of 3.7 radii within itself while the sky cools from 2 TeV to 130 GeV
    N = math.log(2000 / 130)
    out['push_a_third_to'] = [3 * 3.7 * r / l / N**2 for r, l in zip(RAD, ELLS)]
    return ok, out


# ------------------------------------------------------------------ t5
def t5():
    """slopes: a plane's push = slope lost on the one side + slope lost on the other (whole push = 2, l = 1).  At rest
    the strip has one slope s all through: seen from plane 1 it falls by s, from plane 2 it rises"""
    ok = True
    for s in (-0.5, 0, 0.3):
        one, two = 1 + s, 1 - s
        ok &= abs(one + two - (2 if MUT != 'pushes' else 4)) < 1e-12
    # half a push each, strip let go (it gets the bulk's own bend), at rest: they fall in after
    H2 = lambda a: ((1 + a**-4) / 2)**2 - 1
    t = simpson(lambda v: 2 * v / ((1 - v * v) * math.sqrt(max(H2(1 - v * v), 1e-300))) if v > 0 else 1.0, 0, 0.999,
        4000)
    ok &= 0.2 < t < 3
    return ok, dict(fall=[t * l / C0 for l in ELLS], push_over_heat=[s / heat(130) for s in PUSH])


# ------------------------------------------------------------------ t6, t7
def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c) if x and y) for c in bt] for r in a]


def kron(a, b):
    return [[x * y for x in ra for y in rb] for ra in a for rb in b]


def dag(a):
    return [[complex(v).conjugate() for v in r] for r in zip(*a)]


def conj(a):
    return [[complex(v).conjugate() for v in r] for r in a]


def add(*ms):
    return [[sum(v) for v in zip(*rs)] for rs in zip(*ms)]


def scale(s, a):
    return [[s * v for v in r] for r in a]


def same(a, b):
    return max(abs(x - y) for ra, rb in zip(a, b) for x, y in zip(ra, rb)) < 1e-9


ONE, SX, SY, SZ = [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]
AL = [kron(SX, s) for s in (SX, SY, SZ)]                             # alpha 1, 2, 3 (our directions)
AY = kron(SY, ONE)                                                   # alpha y (the depth)
BE = kron(SZ, ONE)                                                   # beta


def energy(field, p, n):
    """one-particle energy on n places along the depth (a ring), field[j] a table of rest energies between kinds"""
    k = len(field[0])
    ident = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    slope = [[0] * n for _ in range(n)]
    for j in range(n):
        slope[j][(j + 1) % n] += -0.5j
        slope[j][(j - 1) % n] += 0.5j
    here = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    out = kron(kron(slope, ident), AY)
    for i in range(3):
        out = add(out, scale(p[i], kron(kron(here, ident), AL[i])))
    rest = [[0] * (n * k) for _ in range(n * k)]
    for j in range(n):
        for a in range(k):
            for b in range(k):
                rest[j * k + a][j * k + b] = field[j][a][b]
    return add(out, kron(rest, BE))


def table(u, law):
    """rest energies between a seen kind held by the heavy field and two hands, as the field's angle u says"""
    m, h1, h2, a1, b1, a2, b2 = 1.0, 0.31, 0.47, 0.2, 0.33, 0.27, 0.11
    if law == 'half circle':                                         # part of a tie turns with the angle
        y1, y2 = a1 + 1j * b1 * math.cos(u), a2 - 1j * b2 * math.cos(u)
        held = m * math.sin(u)
    else:                                                            # one rest place: all goes round twice a circle
        y1, y2 = a1 + 1j * b1 * math.cos(2 * u), a2 + 1j * b2 * math.sin(2 * u)
        held = m * math.cos(2 * u)
    c = lambda z: complex(z).conjugate()
    return [[held, y1, y2], [c(y1), h1, 0], [c(y2), 0, h2]]


def angles(n):                                                       # one wall, u from -pi/2 to pi/2, n places
    return [math.asin(math.tanh((j - (n - 1) / 2) * 0.9)) for j in range(n)]


def t6():
    """turn by half a turn in the plane (depth, one of ours): U = alpha_y alpha_1, places reversed, p1 reversed.  For ANY
    field of rest energies: the wall run through backward has the same levels and the same states turned round"""
    rng, n, ok = random.Random(889), 5, True
    U4 = mul(AY, AL[0])
    if MUT == 'turn':
        U4 = AL[0]
    p, q = (0.3, -0.7, 0.4), (-0.3, -0.7, 0.4)
    any_field = []
    for _ in range(n):
        z = [[complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(3)] for _ in range(3)]
        any_field.append(add(z, dag(z)))
    for field in (any_field, [table(u, 'half circle') for u in angles(n)]):
        rev = [[1 if i + j == n - 1 else 0 for j in range(n)] for i in range(n)]
        U = kron(kron(rev, [[1, 0, 0], [0, 1, 0], [0, 0, 1]]), U4)
        ok &= same(mul(mul(U, energy(field, p, n)), dag(U)), energy(field[::-1], q, n))
    return ok, dict(places=n, kinds=3)


def t7():
    """charge: particles turned to opposites, energy -> -(V H(-p)* V+); with a mirror of one direction of ours.
    opposites in a field M are particles in M* seen in a mirror.  Then: which wall is M*?"""
    n, ok, k3 = 5, True, [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    find = None
    base = [[[1, 0], [0, 1]], SX, SY, SZ]
    for a in base:                                                   # V: V alpha* V+ = alpha, all four
        for b in base:
            v = kron(a, b)
            if all(same(mul(mul(v, conj(x)), dag(v)), x) for x in AL + [AY]):
                find = v
    ok &= find is not None and same(mul(mul(find, conj(BE)), dag(find)), BE)       # so the rest energy turns its sign
    W = None                                                         # mirror of direction 1
    for a in base:
        for b in base:
            v = kron(a, b)
            if same(mul(mul(v, AL[0]), dag(v)), scale(-1, AL[0])) and \
                    all(same(mul(mul(v, x), dag(v)), x) for x in (AL[1], AL[2], AY)):
                W = v
    ok &= W is not None and same(mul(mul(W, BE), dag(W)), scale(-1, BE))
    p, minus, q = (0.3, -0.7, 0.4), (-0.3, 0.7, -0.4), (-0.3, -0.7, 0.4)
    here = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    us = angles(n)
    field = [table(u, 'half circle') for u in us]
    big = kron(kron(here, k3), mul(W, find))
    opp = scale(-1, mul(mul(big, conj(energy(field, minus, n))), dag(big)))
    turned = [conj(f) for f in field]
    ok &= same(opp, energy(turned, q, n))                            # exact for any law
    # the next wall, turning ON: angle pi/2 to 3 pi/2.  Run through backward it must be M* if the law is fair
    on = [table(PI + u if MUT != 'on' else -u, 'half circle') for u in us]
    ok &= all(same(x, y) for x, y in zip(on[::-1], turned))          # c(n): charge and mirror turned, and turned round
    back = [table(-u, 'half circle') for u in us]                    # turning BACK: pi/2 to -pi/2
    ok &= all(same(x, y) for x, y in zip(back[::-1], field))         # x(n): ours turned round
    ok &= not all(same(x, y) for x, y in zip(back[::-1], turned))
    # one rest place for all (659, 1): the next wall is ours over again, never turned; and no hand is held
    s_us, s_on = [table(u, 'one') for u in us], [table(PI + u, 'one') for u in us]
    ok &= all(same(x, y) for x, y in zip(s_us, s_on))
    ok &= abs(table(-PI / 2, 'one')[0][0] - table(PI / 2, 'one')[0][0]) < 1e-12
    return ok, dict(fair='charge and mirror, with cos u -> -cos u')


# ------------------------------------------------------------------ t8
def det3(m):
    return sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in
        range(3))


def t8():
    """mean of cos u over the wall for kinds held at strength b (their weight in the bulk over the heavy field's)"""
    sech = lambda y: 1 / math.cosh(y)
    mean = lambda b: simpson(lambda y: sech(y)**(2 * b + 1), 0, 40) / simpson(lambda y: sech(y)**(2 * b), 0, 40)
    m1 = mean(1)
    ok = abs(m1 - PI / 4) < 1e-6
    # phase between two hands seen by a turned-back and a turned-on partner
    ya, yb = (0.2 + 0.33j * m1, 0.27 - 0.11j * m1), (0.14, 0.25)
    h = lambda ys: sum(complex(y[0]).conjugate() * y[1] for y in ys)
    ours12 = h((ya, yb))
    on12 = h([[complex(v).conjugate() for v in y] for y in (ya, yb)])
    ok &= abs((ours12 * complex(ours12).conjugate()).imag) < 1e-15 and abs((ours12 *
        complex(on12).conjugate()).imag) > 1e-3
    # quarks: measured mixings (recalled)
    s12, s23, s13, J = 0.2250, 0.0418, 0.00369, 3.1e-5
    top = s12 * s23 * s13 * math.sqrt(1 - s12**2) * math.sqrt(1 - s23**2) * (1 - s13**2)
    sin = J / top
    if MUT == 'quark':
        sin = 0.01
    ok &= 0.8 < sin < 1
    # the strong force's own angle: phase of the product of all quark weights
    rng, worst, plain = random.Random(3), 0, 0
    for _ in range(20):
        r = [[rng.gauss(0, 1) for _ in range(3)] for _ in range(3)]
        q = [[rng.gauss(0, 1) for _ in range(3)] for _ in range(3)]
        good = [[(r[i][j] + r[j][i]) + 1j * m1 * (q[i][j] - q[j][i]) for j in range(3)] for i in range(3)]
        bad = [[r[i][j] + 1j * m1 * q[i][j] for j in range(3)] for i in range(3)]
        worst = max(worst, abs(det3(good).imag) / abs(det3(good)))
        plain = max(plain, abs(cmath.phase(det3(bad))))
    ok &= worst < 1e-12 and plain > 0.5
    return ok, dict(mean=(mean(.5), m1, mean(2)), quark_sine=sin, quark_top=top)


# ------------------------------------------------------------------ t9
def t9():
    ok, rows = True, []
    for th in (0.0, 0.2, 0.9, PI / 3, 2.0):
        side = []
        for s in (1, -1):
            c = [s * math.cos(th + 2 * PI * k / 3) for k in range(3)]
            v = (c[0] - c[1]) * (c[1] - c[2]) * (c[2] - c[0])
            ok &= abs(abs(v) - 3 * math.sqrt(3) / 4 * abs(math.sin(3 * th))) < 1e-12
            side.append(v)
        rows.append(side[0])
        ok &= abs(side[0] + (side[1] if MUT != 'sides' else side[0] + 1)) < 1e-12
    return ok, dict(values=rows)


# ------------------------------------------------------------------ t10
def t10():
    """unit: a wall's thickness t.  Energy 1/2 u'^2 + 1/2 cos^2 u; one wall weighs 2"""
    gd = lambda y: 2 * math.atan(math.tanh(y / 2))
    s = lambda y: 1 / math.cosh(y)
    out = []
    for D in (8.0, 10.0):
        def dens(y, way):
            if way > 0:
                u, du = gd(y + D / 2) + gd(y - D / 2) + PI / 2, s(y + D / 2) + s(y - D / 2)
            else:
                u, du = gd(y + D / 2) - gd(y - D / 2) - PI / 2, s(y + D / 2) - s(y - D / 2)
            return 0.5 * du * du + 0.5 * math.cos(u)**2
        on, back = (2 * simpson(lambda y: dens(y, w), 0, 40, 8000) - 4 for w in (1, -1))
        out.append((on / (8 * math.exp(-D)), back / (8 * math.exp(-D))))
    want = 1 if MUT != 'force' else -1
    ok = all(abs(a / want - 1) < 0.05 and abs(b / want + 1) < 0.05 for a, b in out)
    t = HBARC / 2000                                                 # heavy field at 2 TeV
    far = [math.log(4 * l / t) for l in ELLS]                        # pull 4 s/t e^(-D/t) against the bulk's s/l
    return ok, dict(ratio=out, weight_beats_beyond_t=far, metres=[f * t for f in far])


# ------------------------------------------------------------------ t11
def k1(x):
    h = 0.02
    return h * (0.5 * math.exp(-x) + sum(math.exp(-x * math.cosh(i * h)) * math.cosh(i * h) for i in range(1, 500)
                                         if x * math.cosh(i * h) < 700))


HANDS = 79 / 28 * 8.7e-11                                            # surplus wanted, over disorder (884)
SEA = 0.75 * Z3 / PI**2                                              # one kind of hand, one sign, over T^3
S0 = 2 * PI**2 / 45 * GS


def t11():
    """hands of the bulk at their loosest, 1.3 keV: made on the one plane, caught on the other, one passage,
    phase best"""
    Mh, v, mnu = 1.3e-6, 174.1, 0.0503e-9
    g = (mnu / v)**2 / Mh                                            # tie squared over the bulk's scale, 1/GeV
    rate = sum(x**3 * k1(x) * 0.05 for x in [0.05 * i for i in range(1, 500)]) / (16 * PI**4)      # g T^5
    flux = 0.75 / PI**2 * (1 / 3) / (PI / 2) * 2
        # quanta of a full bulk sea on a plane's one side, T^4
    catch = rate / 2 / flux
        # in balance as many land as leave: chance = this g T
    out = []
    for i in (0, 1):
        y = t2()[1]['y_face']
        T = (y * PUSH[i] / heat(1))**0.25
        grow = (1 + y) * HBARC / ELLS[i]                             # GeV
        made = rate * g * T**5 / (SEA * T**3 * grow)
        got = made * catch * g * T
        if MUT == 'passage':
            got = 1
        out.append((HANDS * S0 / SEA / got, T, made))
    # heavies in the first heat (READ: 2 to 20 in 100 get over): two kinds must keep step over a way of l
    alike = [3 * o[1] / (m * m * l / HBARC) for o, m, l in zip(out, (2.5e6, 2e4), ELLS)]
    return min(o[0] for o in out) > 1e9, dict(short=[o[0] for o in out], T=[o[1] for o in out], catch=catch, alike=alike)


# ------------------------------------------------------------------ t12
def t12():
    R = MOST / equal()
    y = 0.5 / R
    age = simpson(lambda s: 1 / (4 * math.sqrt((1 + y * math.exp(s))**2 - 1 + 2 * R * y * math.exp(s))), 0, 30)
    dark = MOST * 7 / 8 * (4 / 11)**(4 / 3) * PI**2 / 15 * T0**4 / HBARC**3 * GEV                    # J/m^3 now
    out = dict(age=[age * l / C0 for l in ELLS], T=[(y * s / heat(1))**0.25 for s in PUSH])
    x = [2 * dark / s for s in PUSH]
    deep = [0.5 * math.acosh(1 / math.sqrt(v)) for v in x]
    if MUT == 'far':
        deep = [1, 1]
    out['to_the_face'] = [d * l for d, l in zip(deep, ELLS)]
    out['to_cn'] = [2 * d * l for d, l in zip(deep, ELLS)]
    out['deep'] = deep
    out['pitch'] = [1.65e-5 * T / 100 * (GS / 100)**(1 / 6) * math.sqrt(((1 + y)**2) / (2 * y)) for T in out['T']]
    out['patch'] = [C0 / f for f in out['pitch']]                    # as far as light had gone then, stretched to now
    out['skin'] = [s * l**4 / (HBARC * GEV) for s, l in zip(PUSH, ELLS)]
        # -ln(chance) of a closed skin, l wide
    heavy = [0.5**0.25 * (s / GEV * HBARC**3)**0.25 for s in PUSH]   # the heavy field's own weight at strength one
    out['heavy'] = heavy
    out['way'] = [math.log(T / T0 * (GS / GNOW)**(1 / 3)) for T in out['T']]
    ok = 5e-8 < out['to_cn'][0] < 7e-8 and 7e-4 < out['to_cn'][1] < 1e-3 and 3e-20 < out['age'][0] < 5e-20
    ok &= abs(heavy[0] / 1.1e6 - 1) < 0.05
    return ok, out


# ------------------------------------------------------------------ t13
def t13():
    F = lambda kinds: (kinds / MOST)**0.75                           # later warming, in disorder
    rows = [(g, equal() / (g - 1), F(equal() / (g - 1))) for g in (1.5, 2, 5, 10)]
    # a bulk as warm as the planes, five swings of gravity only, room D between: heat over one plane's
    five = 5 * (2 * PI**2 / (2 * PI)**4) * 24 * 1.0369277551433699
    per = five / (PI**2 / 30 * GS)                                   # times T D
    room = [MOST / equal() / per * HBARC / T for T in t12()[1]['T']]
    if MUT == 'warm':
        rows[1] = (2, 0.01, 1)
    ok = abs(rows[1][1] - equal()) < 1e-12 and 10 < rows[1][2] < 13
    return ok, dict(flung=rows, folds=math.log(rows[1][2]) / 3, room=room)


# ------------------------------------------------------------------ t14
def t14():
    """two heavy parents, two light kinds; how uneven the falls are goes with Im[(sum Y1* Y2)^2]"""
    rng, ok, big = random.Random(14), True, 0
    for _ in range(50):
        Y = [[complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(3)] for _ in range(2)]
        ev = lambda Y: (sum(a.conjugate() * b for a, b in zip(*Y))**2).imag / sum(abs(a)**2 for a in Y[0])
        here, there = ev(Y), ev(conj(Y) if MUT != 'law' else Y)
        ok &= abs(here + there) < 1e-12
        big = max(big, abs(here))
        seen, hands = here, -here                                    # what stays with us, what is thrown down
        ok &= abs((seen + hands)) < 1e-12 and abs(hands + -there) < 1e-12 and abs(seen + there) < 1e-12
    return ok and big > 0.1, dict(tries=50)


# ------------------------------------------------------------------ t15, t16
def t15():
    """the plane that lies further in: growth^2 against its own heat, the strip's weight kept (exact laws of t4)"""
    e, p = 1e-6, 3.0
    C = bisect(lambda C: ours(1, e, C) - theirs(1, e, C, p), 0, 40 * e)
    inner = (theirs(1, 1.01 * e, C, p) - theirs(1, 0.99 * e, C, p)) / (0.02 * e)
    outer = (ours(1, 1.01 * e, C) - ours(1, 0.99 * e, C)) / (0.02 * e)
    if MUT == 'brake':
        inner = outer
    # each on its own outside of one hole: our growth has no term of theirs, whatever their heat
    own = [ours(2.0, 3.0, 0.4) for _theirs in (0, 5, 50)]
    ok = abs(inner / -6 - 1) < 1e-3 and abs(outer / 2 - 1) < 1e-3 and len(set(own)) == 1
    return ok, dict(inner=inner, outer=outer, stops_when_heat_is_times=C / 4 / e)


def t16():
    """far rooms at phases a1, a2, the field nought between; a seen kind tied evenly to hand 1, by the field to hand 2"""
    ok, F, out = True, 0.7, []
    for tail in (0.0, 0.01, 0.2):
        for a1, a2 in ((0.3, 0.3 + 2 * PI / 3), (1.0, 1.0 - 2 * PI / 3), (0.5, 0.5)):
            one = F * cmath.exp(1j * a1) + tail * cmath.exp(1j * a2)
            two = F * cmath.exp(1j * a2) + tail * cmath.exp(1j * a1)
            alone1, alone2 = one * cmath.exp(-1j * a1), two * cmath.exp(-1j * a2)       # each by its own names
            ok &= abs(alone1 - alone2.conjugate()) < 1e-12           # the partner's phases: ours turned
            ok &= abs(alone1.imag - tail * math.sin(a2 - a1)) < 1e-12                   # gone with the tail
            pair = (one * two.conjugate()).imag                      # what sorts hands that pass between
            want = (F * F - tail * tail) * math.sin(a1 - a2)
            if MUT == 'pair':
                want = tail * math.sin(a1 - a2)
            ok &= abs(pair - want) < 1e-12
            out.append(pair)
    return ok, dict(pair=out[:3])


# ------------------------------------------------------------------ t17, t18
def t17():
    """READ: a shut gap asks a hand of 10 to 15 TeV; 30 TeV on the far sides (CHECK-HAND-884, 1), gap 1.2 radii.
    A field nought between: to shut the hand in and still let it touch the planes it must jump within some 1/(hand's
    weight), so it weighs as much itself; to push the planes apart over the gap it must weigh under 1/gap"""
    asked = (1.2e4, 3e4)
    gap = [1.2 * r / HBARC for r in RAD]                             # 1/GeV
    light_enough = [1 / g for g in gap]                              # GeV, for the push
    push_left = [-a * g for a, g in zip(asked, gap)]                 # ln of the push if it is heavy enough to shut
    soft = [-a * g / 4 for a, g in zip(asked, gap)]                  # ln of a hand's height at a plane if it runs evenly
    # the heavy field's circle: rest places u = -pi/2 (far side of ours), pi/2 (between), 3 pi/2 (far side of c(n)'s)
    law = lambda u: 0.5 * (1 - math.sin(u)) if MUT != 'shut' else 0.5 * (1 + math.sin(u))
    far, between, far2 = law(-PI / 2), law(PI / 2), law(3 * PI / 2)
    ok = abs(far - 1) < 1e-12 and abs(far2 - 1) < 1e-12 and abs(between) < 1e-12
    ok &= all(abs(law(PI - u) - law(u)) < 1e-12 for u in (0.1, 0.7, 2.0))      # fair: up for down leaves it alone
    heavy = t12()[1]['heavy']                                        # weight on the far sides at strength one
    match = [1.3e-6 / h for h in heavy]                              # the plain part and the turning part must agree to
    strength = (asked[1] / heavy[1])**4                              # strength at which the largest l reaches 30 TeV
    ok &= max(push_left) < -100 and heavy[0] > asked[0] and heavy[1] < asked[1]
    return ok, dict(field_at_most_for_push=light_enough, ln_push=push_left, ln_hand_at_plane=soft, far_side=heavy,
                    match=match, strength_largest=strength, reach=[HBARC / h for h in heavy])


def t18():
    """light sent inward at size a_e lands at a_r (730's rule, checked with its 0.155 at 0.105).  Unit: face at
    1, l = 1"""
    def lands(R):
        y0 = 0.5 / R                                                 # heat over push at the face
        chi = lambda a: 0.5 * (math.atanh(a) - math.atan(a))         # integral of a^2/(1 - a^4)
        def g(a):                                                    # outgoing time since the birth
            def f(v):
                q = 1 / v**2 - v * v                                 # -f
                W = v * (1 + y0 / v**4)
                ap = math.sqrt(W * W + q)
                return 1 / (ap * (ap + W))                           # (1/ap)(ap - W)/q, no digits lost
            return simpson(f, 1e-6, a, 400)
        face = g(1.0)
        sent = bisect(lambda a: 2 * chi(a) - g(a) - face, 1e-4, 0.9)
        return sent, 1 / sent**4 * y0
    old, new = lands(0.105)[0], lands(MOST / equal())
    if MUT == 'cross':
        old = 0.5
    T = [(new[1] * s / heat(1))**0.25 for s in PUSH]
        # heat when the last ray that is caught inside leaves
    return abs(old / 0.155 - 1) < 0.03, dict(check_730=old, sent=new[0], heat=T,
                                             over_heavy=[a / b for a, b in zip(T, t12()[1]['heavy'])])


# ------------------------------------------------------------------ t19
def t19():
    here = os.path.dirname(os.path.abspath(__file__))
    page = os.path.join(here, '..', 'TWINS-889.md')
    if not os.path.exists(page):
        return MUT != 'page', 'no page yet'
    lines = open(page, encoding='utf-8').read().rstrip('\n').split('\n')
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith('|')]
    text = ' '.join(lines).split('**For M, in plain words**')[-1]
    words = len(text.split())
    if MUT == 'page':
        words = 999
    return not long and len(lines) <= 165 and words <= 205, dict(long=long, lines=len(lines), words=words)


ALL = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19]
MUTANTS = dict(speed=t1, gamma=t2, rest=t3, weighs=t4, pushes=t5, turn=t6, on=t7, quark=t8, sides=t9, force=t10,
               passage=t11, far=t12, warm=t13, law=t14, brake=t15, pair=t16, shut=t17, cross=t18, page=t19)


def tsv():
    e = lambda v: '%.3g' % v
    rows = [('what', 'smallest l', 'largest l', 'unit', 'how sure', 'check')]
    add_ = lambda w, a, b, u, h, c: rows.append((w, e(a), e(b), u, h, c))
    two = lambda w, p, u, h, c: add_(w, p[0], p[1], u, h, c)
    one = lambda w, v, u, h, c: add_(w, v, v, u, h, c)
    o1, o2, o3, o4, o5, o8, o10, o11, o12, o13 = (f()[1] for f in (t1, t2, t3, t4, t5, t8, t10, t11, t12, t13))
    one('way outward for each growth by e, by a ruler', 1, 'l', 'exact', 't1')
    one('new bulk for each new cubic metre of sky, each side', 1 / 3, 'l', 'exact', 't1')
    two("our plane's speed through the bulk today", o1['speed_now'], 'm/s', 'computed', 't1')
    two('the same at 130 GeV', o1['speed_130'], 'm/s', 'computed', 't1')
    one('growths by e since 130 GeV', o1['e_folds_130GeV'], '', 'computed', 't1')
    two('way since 130 GeV, by a ruler', o1['way_130'], 'm', 'computed', 't1')
    one('extra heat of an equally warm twin in one gravity', o2['equal'], 'kinds', 'exact, kinds recalled', 't2')
    one('slowest parting of two whole planes, 0.107 kinds', o2['gamma'], 'gamma', 'exact', 't2')
    one('heat over push at the face, 0.107 kinds', o2['y_face'], '', 'exact', 't2')
    two('whole planes let go from rest 3.7 radii apart: extra heat, at '
        'least', [o[0] for o in o3], 'kinds', 'computed', 't3')
    two('the same: gap doubled after', [o[1] for o in o3], 's', 'computed', 't3')
    one('one gravity, c(n) of a whole push, equally warm: dark heat over ours', o4[3.0, 1.0], '', 'computed, exact '
        'law', 't4')
    one('the same in kinds', o4[3.0, 1.0] * equal(), 'kinds', 'computed', 't4')
    one('let go at 130 GeV: c(n) stops growing at a warmth of', o4['turns_round']['T_theirs'], 'GeV', 'estimate', 't4')
    one('the same: when', o4['turns_round']['when'], 's', 'estimate', 't4')
    one('the same: gap then', o4['turns_round']['gap'], 'l', 'estimate', 't4')
    two("a free gap of 3.7 radii keeps if heat's push is a third of its energy "
        "to", o4['push_a_third_to'], '', 'estimate', 't4')
    two('half a push each, let go: fallen in after', o5['fall'], 's', 'computed', 't5')
    one('one gravity, the plane further in: its growth^2 changes by, for each part of its own heat (ours: '
        '+2)', t15()[1]['inner'],
        '', 'exact', 't15')
    two('a whole push over the heat at 130 GeV', o5['push_over_heat'], '', 'computed', 't5')
    one('part of a tie that turns, mean over the wall, kind held as firmly as the heavy '
        'field', o8['mean'][1], '', 'exact', 't8')
    one("sine of the quarks' phase", o8['quark_sine'], '', 'computed, mixings recalled', 't8')
    two('weight beats the pull of a turned-back wall beyond', o10['metres'], 'm, at 2 TeV', 'computed', 't10')
    two('sorting by hands in one passage at the parting: short by', o11['short'], 'times', 'estimate', 't11')
    two('two kinds of heavies would have to weigh alike in the bulk to', o11['alike'], '', 'estimate', 't11')
    o17, o18 = t17()[1], t18()[1]
    two('a field nought between: weighs at most, to push over 1.2 '
        'radii', o17['field_at_most_for_push'], 'GeV', 'estimate', 't17')
    two('the same, heavy enough to shut the hand in: logarithm of the push left', o17['ln_push'], '', 'estimate', 't17')
    two("hand's weight on the far sides by the heavy field, strength one", o17['far_side'], 'GeV', 'computed', 't17')
    two('its plain and its turning part must agree to', o17['match'], '', 'computed', 't17')
    two('light that crosses while both are inside: sent before the size is', (o18['sent'],) * 2, 'of the '
        'face', 'computed', 't18')
    two('heat of the planes then', o18['heat'], 'GeV', 'computed', 't18')
    two('age at the parting (0.107 kinds)', o12['age'], 's', 'computed', 't12')
    two('heat at the parting', o12['T'], 'GeV', 'computed', 't12')
    two("the heavy field's own weight at strength one", o12['heavy'], 'GeV', 'computed', 't12')
    two('from our plane to the face today, by a ruler', o12['to_the_face'], 'm', 'computed', 't12')
    two("from our plane to c(n)'s, through the meeting place", o12['to_cn'], 'm', 'computed', 't12')
    two('growths by e since the parting', o12['way'], '', 'computed', 't12')
    two('pitch of waves as long as the sky then', o12['pitch'], 'Hz', 'estimate', 't12')
    two('a patch that light could even out then, stretched to today', o12['patch'], 'm', 'estimate', 't12')
    two('a closed skin as wide as l out of a cold bulk: minus the logarithm of its '
        'chance', o12['skin'], '', 'estimate', 't12')
    for g, k, f in o13['flung']:
        one('walls flung apart at gamma %g: extra heat' % g, k, 'kinds', 'exact', 't13')
        one('the same: later warming that cures it', f, 'times, in disorder', 'computed', 't13')
    two('a bulk as warm as the planes: room between at most', o13['room'], 'm', 'estimate', 't13')
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', 'TWINS-889.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join('\t'.join(r) for r in rows) + '\n')
    print(len(rows) - 1, 'rows')


def main():
    global MUT
    if '--mutants' in sys.argv:
        caught = 0
        for name, f in MUTANTS.items():
            MUT = name
            try:
                good = f()[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                good = False
            print('%-8s %-4s %s' % (name, f.__name__, 'MISSED' if good else 'caught'))
            caught += not good
        MUT = None
        print(caught, 'of', len(MUTANTS), 'caught')
        return 0 if caught == len(MUTANTS) else 1
    if '--tsv' in sys.argv:
        tsv()
        return 0
    bad = 0
    for f in ALL:
        ok, out = f()
        bad += not ok
        print('%-4s %s' % (f.__name__, 'ok' if ok else 'FAIL'), '' if '--selftest' in sys.argv else out)
    print(len(ALL) - bad, 'of', len(ALL))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
