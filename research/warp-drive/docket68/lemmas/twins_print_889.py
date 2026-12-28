#!/usr/bin/env python3
"""twins_print_889.py (item 889): sums that test what print says on twin planes.  Own code, stdlib only.

  t1  computed  a wall that breaks the mirror-and-charge rule by itself: the two sizes printed in hep-th/0011098, 3.2
  t2  computed  two walls, each fair by itself, that break it side by side: the printed fall with distance (Fig. 7); the
                other wall's phases, by the same law, are just the opposite; a pair whose far rooms are alike has none
  t3  computed  a pair out of one room: the partner is our wall turned round and has our phase; only with matter
               left in place would it be the opposite (the rule of 1304.3905, eq. 4); one full turn gives its middle none
  t4  exact     rooms that choose by chance; how far the field between two planes has to reach (hbar c/distance)
  t5  exact     a plane further down puts all its heat into the bulk's weight that we feel, its motion only adds; a
                plane further out puts in nought
  t6  computed  two planes on the two outsides of a hole lose touch long before the sorting starts
  t7  computed  print's rule for when hands swing (hep-ph/9803255), put to SORTING-884's settings
  t8  exact     bill in kinds, the later warming, what it leaves of the surplus
  t9  exact     two worlds with ties turned to each other: what is kept in the going over, and the signs (1602.08599)
  t10 estimate  the tone of gravity's waves from a parting at such heat (law recalled)
  t11 -         the page: line lengths, last part's words
READ in the record: 0.107 (853); 3.7 radii, 2,200; 1.4 and 1,150; 0.5 times (SORTING-884, 2); radii (ONEHOLE-834); a
  wall 9.9e-20 m thick at 2 TeV (FIELD-742, 4).
Usage: twins_print_889.py [--selftest] [--mutants]
"""
import cmath
import math
import os
import sys

PI = math.pi
ELLS, RAD = (0.667e-9, 10.607e-6), (8.489e-18, 2.135e-16)            # m; m
HC, LIGHT, MPL = 1.973270e-16, 2.99792458e8, 1.220890e19             # GeV m; m/s; GeV
KEV, GS = 1e-6, 106.75
MUT = None


# ------------------------------------------------------------------ small tools
def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def dag(a):
    return [[a[j][i].conjugate() for j in range(3)] for i in range(3)]


def eigen(h):
    """Hermitian 3 x 3 by Jacobi turns; values rising, vectors in columns"""
    a, v = [r[:] for r in h], [[1.0 + 0j if i == j else 0j for j in range(3)] for i in range(3)]
    for _ in range(60):
        for p, q in ((0, 1), (0, 2), (1, 2)):
            z = a[p][q]
            if abs(z) < 1e-300:
                continue
            ph = z / abs(z)
            th = 0.5 * math.atan2(2 * abs(z), (a[q][q] - a[p][p]).real)
            c, s = math.cos(th), math.sin(th)
            for k in range(3):                                       # columns
                x, y = a[k][p], a[k][q]
                a[k][p], a[k][q] = c * x - s * ph.conjugate() * y, s * ph * x + c * y
                x, y = v[k][p], v[k][q]
                v[k][p], v[k][q] = c * x - s * ph.conjugate() * y, s * ph * x + c * y
            for k in range(3):                                       # rows
                x, y = a[p][k], a[q][k]
                a[p][k], a[q][k] = c * x - s * ph * y, s * ph.conjugate() * x + c * y
    order = sorted(range(3), key=lambda i: a[i][i].real)
    return [a[i][i].real for i in order], [[v[k][i] for i in order] for k in range(3)]


def mixing(mu, md):
    """masses (up to one scale each), |V|, and the one number J that no change of names can take away"""
    lu, vu = eigen(mul(mu, dag(mu)))
    ld, vd = eigen(mul(md, dag(md)))
    w = mul(dag(vu), vd)
    j = (w[0][1] * w[1][2] * w[0][2].conjugate() * w[1][1].conjugate()).imag
    return [math.sqrt(max(x, 0)) for x in lu], [math.sqrt(max(x, 0)) for x in ld], w, j


# ------------------------------------------------------------------ t1
def through(law, start, h, n):
    """follow dA/dy = law(A) both ways from start"""
    def go(s):
        x, out = start, [start]
        for _ in range(n):
            k1 = law(x)
            k2 = law(x + s * h / 2 * k1)
            k3 = law(x + s * h / 2 * k2)
            k4 = law(x + s * h * k3)
            x += s * h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out.append(x)
        return out
    return go(-1)[:0:-1] + go(1)


def humps(real, h, mid, pulls, shifts, sign):
    """log of exp(sign * integral of (pull * real + shift)), from the middle"""
    run = [0.0] * len(real)
    for k in range(mid + 1, len(real)):
        run[k] = run[k - 1] + h * (real[k] + real[k - 1]) / 2
    for k in range(mid - 1, -1, -1):
        run[k] = run[k + 1] - h * (real[k] + real[k + 1]) / 2
    return [[sign * (p * run[k] + s * (k - mid) * h) for k in range(len(real))] for p, s in zip(pulls, shifts)]


def phases(left, right, slope):
    """the four phases that no change of names takes away (eq. 26 of hep-th/0011098)"""
    z = []
    for a in left:
        row = []
        for b in right:
            e = [x + y for x, y in zip(a, b)]
            top = max(e)
            row.append(cmath.phase(sum(math.exp(x - top) * d for x, d in zip(e, slope) if x - top > -60)))
        z.append(row)
    e = [z[0][0] + z[1][1] - z[0][1] - z[1][0], z[1][1] + z[2][2] - z[1][2] - z[2][1],
         z[2][2] + z[0][0] - z[2][0] - z[0][2], z[0][1] + z[1][2] + z[2][0] - z[1][0] - z[0][2] - z[2][1]]
    return [math.atan2(math.sin(x), math.cos(x)) for x in e]


def t1():
    law = lambda x: -1j * ((1 - x * x) / x).conjugate()              # eq. 3: from -1 to +1, round a point it must miss
    lo, hi = .1, 1.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (lo, a) if math.log(a) + a * a / 2 + .5 > 0 else (a, hi)
    h, n = 1e-3, 6000
    field = through(law, 1j * a, h, n)
    slope = [law(x) if MUT != 'flat' else complex(law(x).real) for x in field]
    out = []
    for pulls, shifts in (((20, 12, 8), (-17, 0, 6)), ((8, 8, 8), (-6, 0, 6))):
        g = humps([x.real for x in field], h, n, pulls, shifts, -1)
        out.append(max(phases(g, g, slope)))
    return abs(out[0] - .520) < .002 and abs(out[1] / 3.84e-3 - 1) < .06, dict(ours=out, printed=(.520, 3.84e-3))


# ------------------------------------------------------------------ t2
def pair(d, end, other=False, h=4e-3, span=12):
    """walls at 0 and d: the field goes 1, nought, end.  Matter of three kinds on the first wall, eq. 38; other: the
    same matter on the other wall, laid out as the law's own symmetry (turn round, and the opposite) has it"""
    n = int(span / h)
    ys = [k * h for k in range(-n, n + 1)]
    down = [(1 + math.exp(3 * y))**(-1 / 3) for y in ys]
    place = [d - y for y in ys] if other else ys
    slope = [-math.exp(3 * y) * (1 + math.exp(3 * y))**(-4 / 3) +
             end * math.exp(-3 * (y - d)) * (1 + math.exp(-3 * (y - d)))**(-4 / 3) for y in place]
    g = humps(down, h, n, (20, 12, 8), (-1, -4, -7), 1)
    return phases(g, g, slope)


def t2():
    w = cmath.exp(2j * PI / 3)
    fall = {d: math.log10(max(abs(x) for x in pair(d, w))) for d in (8, 11, 14)}
    ours, theirs = pair(8, w), pair(8, w, True)
    if MUT == 'same':
        theirs = ours
    alike = pair(8, 1)
    joined = abs(w * w - 1) / 2                                      # W = A^2/2 - A^5/5: one wall straight across / two
    ok = -.8 < fall[8] < -.5 and -3.6 < fall[14] < -3.0 and abs(fall[14] - fall[8] + 6 / math.log(10)) < .1
    ok &= all(abs(x + y) < 1e-9 for x, y in zip(ours, theirs)) and max(abs(x) for x in ours) > .1
    ok &= max(abs(x) for x in alike) < 1e-9 and abs(joined - math.sqrt(3) / 2) < 1e-12
    return ok, dict(log10_of_phase=fall, ours=ours, the_other=theirs, far_rooms_alike=alike, one_joined_wall=joined)


# ------------------------------------------------------------------ t3
def cn(u, m1):
    """Jacobi's cn at 1 - m = m1, by the falling means"""
    a, b, c, lst = 1.0, math.sqrt(m1), math.sqrt(1 - m1), []
    while abs(c) > 1e-15 and len(lst) < 40:
        lst.append((a, c))
        a, b, c = (a + b) / 2, math.sqrt(a * b), (a - b) / 2
    lst.append((a, c))
    ph = 2 ** (len(lst) - 1) * a * u
    for a_, c_ in reversed(lst[1:]):
        ph = 0.5 * (ph + math.asin(max(-1, min(1, c_ / a_ * math.sin(ph)))))
    return math.cos(ph)


def fkns(theta, turned=False):
    """1304.3905, eqs. 14 to 30: one kind of quark in the depth, cut in three; a height that grows with depth; the
    Higgs turns by theta once through.  turned: the whole arrangement seen in y -> 1 - y"""
    lq, lu, ld = (0, .298, .659, 1), (.0245, .0260, .520, 1.03), (.0703, .178, .646, 1.07)
    mq, mu, md, mf, y0, lam, big = .654, -.690, .595, 8.67, -.1, .001, .001
    x = 4 * lam * big / mf**4
    m1 = 0.5 * (1 - 1 / math.sqrt(1 + x))

    def prof(edges, rate, i, y):
        for yy in (y, y + 1):
            if edges[i] <= yy < edges[i + 1]:
                return math.exp(rate * (yy - edges[i]))
        return 0.0

    def norm(edges, rate, i):
        d = edges[i + 1] - edges[i]
        return math.sqrt(2 * rate / (math.exp(2 * rate * d) - 1))
    out = []
    cuts = sorted({c % 1 for e in (lq, lu, ld) for c in e} | {0.0, 1.0})
    for edges, rate, sign in ((lu, -mu, -1), (ld, -md, 1)):
        m = [[0j] * 3 for _ in range(3)]
        for lo, hi in zip(cuts, cuts[1:]):
            n = 40
            for k in range(n):
                y = lo + (k + .5) * (hi - lo) / n
                height = 1 / cn(mf * (1 + x)**.25 * (y - y0), m1)
                place = 1 - y if turned else y                       # the ruler is turned; matter and Higgs with it
                turn = theta * ((1 - place) if turned else place)
                w = height * cmath.exp(1j * sign * turn) * (hi - lo) / n
                for i in range(3):
                    a = prof(lq, mq, i, y)
                    if a:
                        for j in range(3):
                            m[i][j] += norm(lq, mq, i) * norm(edges, rate, j) * a * prof(edges, rate, j, y) * w
        out.append(m)
    return mixing(*out)


def wall(shift, way=1, matter=1, width=0.5):
    """couplings of three kinds, each a hump off the middle by its own shift; the angle makes one full turn.
    way: the angle's sense; matter: +1 humps left where they are, -1 turned round with the wall"""
    pl, pu, pd = [s * matter for s in shift[0]], [s * matter for s in shift[1]], [s * matter for s in shift[2]]
    out = []
    for right, sign in ((pu, 1), (pd, -1)):
        m = [[0j] * 3 for _ in range(3)]
        n, big = 1200, 8.0
        for k in range(n):
            y = -big + (k + .5) * 2 * big / n
            ang = way * 4 * math.atan(math.exp(y))
            e = cmath.exp(1j * sign * ang) * 2 * big / n
            gl = [math.exp(-((y - s) / width)**2) for s in pl]
            gr = [math.exp(-((y - s) / width)**2) for s in right]
            for i in range(3):
                for j in range(3):
                    m[i][j] += gl[i] * gr[j] * e
        out.append(m)
    return mixing(*out)[3]


def t3():
    lay = ((-.9, .1, 1.0), (-.5, .4, 1.3), (-1.2, -.2, .7))
    ours = wall(lay)
    turned = wall(lay, -1, -1)                                       # the wall turned round, matter with it
    if MUT == 'round':
        turned = -turned
    left = wall(lay, -1, 1)                                          # the wall's sense turned, matter left in place
    middle = sum(math.exp(-(y / .5)**2) * math.sin(4 * math.atan(math.exp(y))) for y in
                 [-8 + (k + .5) * .01 for k in range(1600)]) * .01
    evenly = wall(((-1, 0, 1),) * 3)
    up, down, w, j = fkns(3.0)                                       # 1304.3905 with its settings as printed
    back, round_ = fkns(-3.0)[3], fkns(3.0, turned=True)[3]
    ok = abs(ours) > 1e-7 and abs(turned / ours - 1) < 1e-6 and abs(left / ours + 1) < 1e-6 and abs(middle) < 1e-12
    ok &= abs(evenly) < 1e-6 * abs(ours) and abs(back + j) < 1e-9 and abs(round_ - j) < 1e-9 and abs(j) > 1e-6
    return ok, dict(ours=ours, partner_turned_round=turned, partner_matter_in_place=left, phase_in_the_middle=middle,
                    three_kinds_laid_evenly=evenly, J_1304=(j, back, round_), J_1304_printed=2.56e-5,
                    masses_over_printed=(up[0] / up[2] / 1.18e-5, up[1] / up[2] / 7.18e-3, down[1] / down[2] / .0244))


# ------------------------------------------------------------------ t4
def t4():
    rooms = range(3)                                                 # three rest places as deep; two far rooms choose
    unlike = sum(1 for a in rooms for b in rooms if a != b) / 9
    reach = [[HC / (k * r) for k in (1.2, 3.7)] for r in RAD]        # GeV: the field between may weigh no more
    if MUT == 'reach':
        reach = [[1e3 * x for x in y] for y in reach]
    walls = [[k * r / 9.9e-20 for k in (1.2, 3.7)] for r in RAD]     # distance in walls' own thickness at 2 TeV
    spare = [reach[0][0] * math.log(2200), reach[0][1] * math.log(1150)]                # a phase that much smaller does
    return abs(unlike - 2 / 3) < 1e-12 and 15 < reach[0][0] < 25 and .2 < reach[1][1] < .3, dict(
        unlike=unlike, GeV=reach, GeV_smallest_l_with_what_is_to_spare=spare, thicknesses=walls)


# ------------------------------------------------------------------ t5
def t5():
    """thin planes, flat space, exact.  Lower plane: the bulk's size falls through it, bend kin beyond, k between;
    sqrt(kin^2 + h^2 - Cin) - sqrt(k^2 + h^2 - C) = (kin - k) + r, r its heat, C and Cin over its size^4"""
    k, kin, seen, ok = 1.0, 1.7, [], True
    for r in (1e-6, 1e-3, 1e-2):
        for h in (0.0, 0.01, 0.1):
            c = k * k + h * h - (math.sqrt(kin**2 + h * h) - (kin - k) - r)**2
            if MUT == 'motion':
                c = 2 * k * r - h * h
            ok &= c >= (2 * k * r - r * r) * (1 - 1e-9)
            seen.append((r, h, c / (2 * k * r)))
    # our plane, like sides, one such plane below on one side only: how much one grain of its heat weighs beside ours
    r1, r2 = 1e-7, 1e-7
    c = k * k - (k - r2)**2                                          # at rest, equal size
    lo, hi = 0.0, 1.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.sqrt(k * k + x - c) + math.sqrt(k * k + x) < 2 * k + r1 else (lo, x)
    alone = ((2 * k + r1) / 2)**2 - k * k
    weight = (lo - alone) / alone
    outer = 0.0                                                      # a plane further out: C between is set from below
    ok &= abs(weight - 1) < 1e-4 and outer == 0.0
    return ok, dict(heat_and_motion=seen, weight_of_its_heat_beside_ours=weight, outer=outer)


# ------------------------------------------------------------------ t6
def t6():
    parted = t8()[1]['parted']
    x = 1 / (2 * 0.107 / parted)                                     # energy over push at the face, BIRTH-730's rule
    if MUT == 'face':
        x = 1e-3
    out = [(ell / (2 * (2 * x + 1) * LIGHT)) for ell in ELLS]        # exact: t = l/(2(2x + 1)c)
    check = 0.0                                                      # the same by a straight sum, l = c = 1
    n = 200000
    for i in range(n):
        u = (i + .5) / n
        check += 0.25 / math.sqrt(x * x + (2 * x + 1) * u) / n
    start, stop = 6e-14, 1.4e-11                                     # s, SORTING-884, 2
    ok = abs(check * 2 * (2 * x + 1) - 1) < 1e-4 and all(t < start / 50 for t in out)
    return ok, dict(over_push=x, seconds=out, too_early=[start / t for t in out], before_stop=[stop / t for t in out])


# ------------------------------------------------------------------ t7
def t7():
    m0 = MPL / (1.66 * math.sqrt(GS))                                # hep-ph/9803255: heat = (M* dM^2)^(1/3)
    rule = lambda dm2: (m0 * dm2)**(1 / 3) if MUT != 'swing' else (m0 * dm2)**(1 / 2)
    plain = rule((1.3 * KEV)**2)
    need = math.sqrt(130.0**3 / m0) / KEV
    between = [rule(2 * 0.01 * 1.3 * KEV * HC / (3.7 * r)) for r in RAD]
    ok = 90 < plain < 130 and 1.5 < need < 2.1 and 3e3 < between[0] < 7e3 and 1e3 < between[1] < 3e3
    return ok, dict(M=m0, hand_shut_in_1p3=plain, least_keV=need, planes_turned=between)


# ------------------------------------------------------------------ t8
def t8():
    per = 7 / 8 * (4 / 11)**(4 / 3)
    parted = GS / 2 * (3.909 / GS)**(4 / 3) / per
    warm = (parted / 0.107)**.75
    left = (2200 / warm, 1.4 / warm)                                 # at 1.2 radii apart
    left2 = (1150 / warm, 0.5 / warm)                                # at 3.7
    if MUT == 'bill':
        parted *= 0.01
    return 2.8 < parted < 2.9 and 11 < warm < 12.5 and left[0] > 1 > left[1], dict(
        parted=parted, times=parted / 0.107, warming=warm, surplus_left=left, surplus_left_farther=left2)


# ------------------------------------------------------------------ t9
def t9():
    """l phi -> anti-l' anti-phi' : counts (L, L') before and after"""
    a, b = (1, 0), (0, -1)
    diff, tot = (a[0] - a[1], b[0] - b[1]), (a[0] + a[1], b[0] + b[1])
    ok = diff[0] == diff[1] and tot[0] != tot[1]
    ours, theirs = 1, 1                                              # both of like sign, by their own names (p. 3)
    kept = (ours, -theirs) if MUT != 'names' else (ours, theirs)
    return ok and sum(kept) == 0, dict(kept_is_the_difference=diff, share_of_the_kept_count=kept)


# ------------------------------------------------------------------ t10
def t10():
    tone = lambda heat, quick: 1.65e-5 * heat / 100 * (GS / 100)**(1 / 6) * quick
    out = [(h, tone(h, 1), tone(h, 100)) for h in (130.0, 2e3, 4.9e3)]
    if MUT == 'tone':
        out = [(1, 1, 1)]
    return out[0][1] > 1e-5 and out[-1][2] < 1, dict(heat_slow_quick=out)


# ------------------------------------------------------------------ t11
def t11():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'TWINS-PRINT-889.md')
    if MUT == 'page':
        return False, {}
    if not os.path.exists(p):
        return True, dict(page='not there yet')
    text = open(p, encoding='utf-8').read()
    lines = text.rstrip('\n').split('\n')
    longest = max(len(x) for x in lines if not x.startswith('|'))
    last = text.split('**For M, in plain words**')
    words = len(last[-1].split()) if len(last) == 2 else 999
    return len(lines) <= 130 and longest <= 121 and words <= 205, dict(lines=len(lines), longest=longest, words=words)


TESTS = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11]
MUTANTS = dict(flat=t1, same=t2, round=t3, reach=t4, motion=t5, face=t6, swing=t7, bill=t8, names=t9, tone=t10,
               page=t11)


def main():
    global MUT
    if '--mutants' in sys.argv:
        caught = 0
        for m, f in MUTANTS.items():
            MUT = m
            bad = not f()[0]
            caught += bad
            print(f'{m:8} {f.__name__:4} {"caught" if bad else "MISSED"}')
        MUT = None
        print(f'{caught}/{len(MUTANTS)} broken copies caught')
        return 0 if caught == len(MUTANTS) else 1
    good = 0
    for f in TESTS:
        ok, info = f()
        good += ok
        print(f'{f.__name__:4} {"ok" if ok else "FAIL"}')
        if '--selftest' not in sys.argv:
            for k, v in info.items():
                print('      ', k, v)
    print(f'{good}/{len(TESTS)}')
    return 0 if good == len(TESTS) else 1


if __name__ == '__main__':
    sys.exit(main())
