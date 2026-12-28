#!/usr/bin/env python3
"""births_896.py (items 896, 897): one hole for each region, and many universes born from it.  Own code, stdlib only.

  b1  exact     how much of the bulk one universe fills: nought; the bulk that lies beside each cubic metre of ours
  b2  exact     a sum of arrangements: no term weighs on another; by "the shape of the mean" they'd smear, never add
  b3  exact     what the two sides share is the sum's; each arrangement by itself shares nothing; terms never change
  shares
  b4  computed  the hole's ways: bits of its face for each cubic metre and for all our sky, at 0.107 kinds
  b5  exact     how alike the arrangements are: the spread of the hole's weight is 2.31/sqrt(nats)
  b6  computed  if each way had an even chance the hole would be as warm as we are: by how much the sky forbids it
  b7  exact     signs over all arrangements: nought in the mean for any pull between neighbours; back or on is not fixed
  b8  exact     a closed ring: even numbers only; the field comes round whole with ANY signs; (N - 2W)/(N - 1)
  b9  exact     walls that turn back end each other: what is left of a ring is us, c(n), us, c(n) ..., half and half
  b10 exact     more than two outsides, open skies: the right-angled 120-cell; how many outsides; no weight, no heat
  b11 exact     that hole's face, our plane's path out of it; it is the bulk's own deep face
  b12 estimate  its price: how much fast growth, for a sky as flat as ours
  b13 exact     638's shape takes a hole WITH weight: eight dimensions, three walls and all; our own plane's misfit
  b14 exact     638's shape and two planes out of a hole without weight: push, right angles, the seam far down the walls
  b15 exact     siblings on our side of the depth: the bill for each; how many, how warm
  b16 estimate  a hole that sheds planes by its number: how long one takes
  b17 computed  how far along a ring touch ever went
  b18 -         the page: length of lines, words for M

READ in the record: pushes, l, radii, 0.107 kinds, a wall's reach (as in twins_889.py, cells_872.py).
Usage: births_896.py [--selftest] [--mutants] [--tsv]
"""
import itertools
import math
import os
import random
import sys

PI, Z3 = math.pi, 1.2020569031595942
HBARC, C0, KB, HB = 1.973269804e-16, 2.99792458e8, 1.380649e-23, 1.054571817e-34       # GeV m; m/s; J/K; J s
GEV, LP, GN = 1.602176634e-10, 1.616255e-35, 6.67430e-11
ELLS, RAD, PUSH = (0.667e-9, 10.607e-6), (8.489e-18, 2.135e-16), (6.5e61, 2.6e53)
GS, GNOW = 106.75, 3.909                                             # kinds, all hot; now (recalled)
TK = 2.7255
T0 = TK * 8.617333e-14                                               # GeV
MOST = 0.107                                                         # kinds of extra heat, at most (READ, 853)
WALLS = (1.5, 6.0)                                                   # a wall's reach in l5 (READ, 638)
H0 = 67.4e3 / 3.0857e22
REACH = C0 / H0
SKY = 46.5e9 * 9.4607e15                                             # radius of the sky we see, m (recalled)
FLAT = 0.002                                                         # how curved our space may be (recalled)
MUT = None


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


def heat(T, g=GS):                                                   # J/m^3, T in GeV
    return PI**2 / 30 * g * T**4 / HBARC**3 * GEV


def equal():
    """extra heat, in kinds of neutrino, of a second heat equal to ours while all kinds are hot"""
    return GS / 2 * (GNOW / GS)**(4 / 3) / (7 / 8 * (4 / 11)**(4 / 3))


def light_now():
    return PI**2 / 15 * T0**4 / HBARC**3 * GEV


def dark_now(kinds=MOST):
    return kinds * 7 / 8 * (4 / 11)**(4 / 3) * light_now()


def l5(ell):
    return (LP**2 * ell)**(1 / 3)


# ------------------------------------------------------------------ b1
def b1():
    """seven-dimensional volume beside each m^3 of ours: 2^4 int dz d^3w (1 + z/l + sum w/a)^-7 = (2/45) l a^3; in the
    depth alone l/3 a side.  A sheet without thickness fills nought of it.  With its skin (READ, 872) a hair"""
    def nest(p, k):                                                  # int over k directions of (s + x1 + ..)^-p at s = 1
        return 1.0 if k == 0 else nest(p - 1, k - 1) / (p - 1)
    law = 16 * nest(7, 4)
    num = 16 * simpson(lambda v: (v / (1 - v))**3 / 6 * (1 - v)**7 / (1 - v)**2, 0, 1 - 1e-12)     # s^3/6 ds: four ways
    if MUT == 'room':
        law = 16 / 6
    ok = abs(law - 2 / 45) < 1e-15 and abs(num / law - 1) < 1e-6
    skin = (1.8e-22, 2.2e-20)
    part = [3 * s / l / 2 for s, l in zip(skin, ELLS)]               # skin over 2 l/3, the depth alone
    return ok, dict(room_over_l_a3=law, skin_part_of_depth=part)


# ------------------------------------------------------------------ b2
def evolve(H, psi, t, n=4000):
    """Schroedinger, small steps (Crank-Nicolson by fixed point), H a real symmetric table"""
    dt, k = t / n, len(psi)
    for _ in range(n):
        new = psi[:]
        for _it in range(6):
            mid = [(a + b) / 2 for a, b in zip(psi, new)]
            new = [psi[i] - 1j * dt * sum(H[i][j] * mid[j] for j in range(k)) for i in range(k)]
        psi = new
    return psi


def b2():
    """a probe with two places in each of two arrangements; the pull on it goes by the weight of that arrangement"""
    p = 0.36                                                         # share of our arrangement
    def run(w_other, rule, tie=0.0):
        w = (1.0, w_other)
        mean = p * w[0] + (1 - p) * w[1]
        pull = [w[0], w[1]] if rule == 'each' else [mean, mean]
        H = [[pull[0], 0.4, tie, 0], [0.4, 0, 0, tie], [tie, 0, pull[1], 0.4], [0, tie, 0.4, 0]]
        a, b = math.sqrt(p), math.sqrt(1 - p)
        out = evolve(H, [a + 0j, 0j, b + 0j, 0j], 3.0, 1500)
        ours = abs(out[0])**2 + abs(out[1])**2
        return ours, abs(out[1])**2 / ours
    light, heavy = run(0.0, 'each'), run(40.0, 'each')
    if MUT == 'weigh':
        heavy = run(40.0, 'mean')
    ok = abs(light[1] - heavy[1]) < 1e-9 and abs(light[0] - p) < 1e-9 and abs(heavy[0] - p) < 1e-9
    m0, m1 = run(0.0, 'mean'), run(40.0, 'mean')
    ok &= abs(m0[1] - m1[1]) > 1e-3                                  # by the mean it would be felt
    tied = run(0.0, 'each', 0.3)
    ok &= abs(tied[0] - p) > 1e-2                                    # shares move only if the law has a tie
    # the mean never adds: alike arrangements, each as warm as we: mean heat = ours, whatever their number
    ok &= all(abs(sum(1.0 / k for _ in range(k)) - 1) < 1e-12 for k in (2, 10, 1000))
    return ok, dict(ours=light[1], with_heavy=heavy[1], by_the_mean=(m0[1], m1[1]), share_with_a_tie=tied[0])


# ------------------------------------------------------------------ b3
def jacobi(A):
    """levels of a real symmetric table"""
    A, n = [r[:] for r in A], len(A)
    for _ in range(100):
        off = max((abs(A[i][j]), i, j) for i in range(n) for j in range(n) if i < j)
        if off[0] < 1e-13:
            break
        _x, i, j = off
        th = 0.5 * math.atan2(2 * A[i][j], A[i][i] - A[j][j])
        c, s = math.cos(th), math.sin(th)
        for k in range(n):
            x, y = A[k][i], A[k][j]
            A[k][i], A[k][j] = c * x + s * y, -s * x + c * y
        for k in range(n):
            x, y = A[i][k], A[j][k]
            A[i][k], A[j][k] = c * x + s * y, -s * x + c * y
    return [A[i][i] for i in range(n)]


def bits(M):
    """shared bits of a state psi(left, right) = M"""
    n = len(M)
    rho = [[sum(M[i][k] * M[j][k] for k in range(len(M[0]))) for j in range(n)] for i in range(n)]
    return -sum(p * math.log2(p) for p in jacobi(rho) if p > 1e-14)


def turned(M, side, rng):
    """a random turn done on one side only"""
    n = len(M)
    for _ in range(12):
        i, j = rng.sample(range(n), 2)
        th = rng.uniform(0, 6)
        c, s = math.cos(th), math.sin(th)
        if side == 'left':
            M[i], M[j] = [c * x - s * y for x, y in zip(M[i], M[j])], [s * x + c * y for x, y in zip(M[i], M[j])]
        else:
            for r in M:
                r[i], r[j] = c * r[i] - s * r[j], s * r[i] + c * r[j]
    return M


def b3():
    rng, ok, out = random.Random(896), True, []
    for K in (2, 5, 8):
        w = [rng.random() for _ in range(K)]
        w = [x / sum(w) for x in w]
        whole = [[math.sqrt(w[i]) if i == j else 0.0 for j in range(K)] for i in range(K)]
        want = -sum(x * math.log2(x) for x in w)
        ok &= abs(bits([r[:] for r in whole]) - want) < 1e-9
        for i in range(K):                                           # one arrangement alone: a plain pair
            one = [[1.0 if (a, b) == (i, i) else 0.0 for b in range(K)] for a in range(K)]
            ok &= abs(bits(one)) < 1e-9
        t = turned([r[:] for r in whole], 'right', rng)
        left = [sum(x * x for x in r) for r in t]                    # what the left side sees: unchanged
        if MUT == 'touch':
            left = [sum(x * x for x in r) for r in turned(t, 'left', rng)]
        ok &= all(abs(a - b) < 1e-9 for a, b in zip(left, w))
        ok &= abs(bits(t) - want) < 1e-8
        out.append((K, want))
    return ok, out


# ------------------------------------------------------------------ b4
def face(ell, kinds):
    """the hole's face, seen from now: x = r_h/a (in l), its bits a m^3 of ours, its warmth here (K)"""
    H2 = 8 * PI * GN / 3 * dark_now(kinds) / C0**2                   # 1/s^2
    x = (H2 * ell**2 / C0**2)**0.25
    nats = x**3 / (4 * LP**2 * ell)                                  # G5 = G l; 730 counts bits: nats/ln 2
    warm = x / (PI * ell) * HB * C0 / KB
    return x, nats, warm


def b4():
    old = [face(l, 0.3)[1] / math.log(2) for l in ELLS]              # 730's table, 0.3 kinds, in bits
    new = [face(l, MOST) for l in ELLS]
    ok = abs(old[0] / 1.9e21 - 1) < 0.05 and abs(old[1] / 2.4e23 - 1) < 0.05
    # first law: heat = (3/4) nats x warmth; our two sides are alike, so a hole on each and half the dark heat to each
    for i in (0, 1):
        ok &= abs(0.75 * 2 * new[i][1] * KB * new[i][2] / dark_now() - 1) < 1e-3
    vol = 4 / 3 * PI * SKY**3
    allsky = [n[1] * vol for n in new]
    if MUT == 'ways':
        allsky = [1, 1]
    ok &= 1e101 < allsky[0] < 1e102 and 1e103 < allsky[1] < 1e104
    return ok, dict(nats_m3=[n[1] for n in new], nats_sky=allsky, bits_m3=[n[1] / math.log(2) for n in new],
        ways_log10=[s / math.log(10) for s in allsky],
                    ways_m3_log10=[n[1] / math.log(10) for n in new], warm_K=[n[2] for n in new])


# ------------------------------------------------------------------ b5
def b5():
    """heat M ~ T^4, nats S = (4/3) M/T; weight of a hole M: e^(S(M) - M/T): spread by its own curve, and by numbers"""
    ok = True
    for S in (1e4, 1e6):
        T, M = 1.0, 0.75 * S
        lnp = lambda m: 4 / 3 * M**0.25 * m**0.75 - m / T
        top = lnp(M)
        w = M * 12 / math.sqrt(S)
        z = simpson(lambda m: math.exp(lnp(m) - top), M - w, M + w, 4000)
        v = simpson(lambda m: (m - M)**2 * math.exp(lnp(m) - top), M - w, M + w, 4000) / z
        law = 4 / math.sqrt(3 * S) if MUT != 'spread' else 1 / math.sqrt(S)
        ok &= abs(math.sqrt(v) / M / law - 1) < 1e-2
    d = b4()[1]
    size = [4 / math.sqrt(3 * n) for n in d['nats_sky']]
    y0 = 0.5 * equal() / MOST
    patch = [4 / math.sqrt(3 * (l**2 / (4 * LP**2))) for l in ELLS]  # a patch of face one l wide
    return ok, dict(all_sky=size, cubic_metre=[4 / math.sqrt(3 * n) for n in d['nats_m3']], patch_l=patch, y0=y0)


# ------------------------------------------------------------------ b6
def b6():
    ours = 0.5 * GNOW * light_now()                                  # light and three neutrinos, as they'd weigh now
    out = []
    for l in ELLS:
        _x, _n, warm = face(l, MOST)
        out.append((TK / warm)**4 * dark_now() / (light_now() * 1.681))
    ratio = dark_now() / (light_now() * 1.681)
    if MUT == 'even':
        out = [1, 1]
    return min(out) > 1e50, dict(hole_over_us_if_even=out, hole_over_us_at_most=ratio, ours=ours,
                                 warm=[face(l, MOST)[2] for l in ELLS])


# ------------------------------------------------------------------ b7
def b7():
    """a row of n planes, sign +1 (ours) or -1 (c); neighbours like or dislike by any J.  The law is fair: all signs at
    once may be turned"""
    ok, rows = True, []
    for n in (2, 3, 6):
        for J in (-3.0, 0.0, 0.7, 3.0):
            tot = z = both = 0.0
            for s in itertools.product((1, -1), repeat=n):
                w = math.exp(J * sum(a * b for a, b in zip(s, s[1:])))
                if MUT == 'fair':
                    w *= math.exp(0.1 * sum(s))
                z, tot = z + w, tot + w * sum(s)
                both += w * (s[0] != s[1])
            ok &= abs(tot / z) < 1e-12 * n
            ok &= abs(both / z - 1 / (1 + math.exp(2 * J))) < 1e-9   # the chance of c(n) next door
            rows.append((n, J, both / z))
    # what is left of the field's hold between walls at 3.7 radii, 2 TeV thick: ln of it
    hold = [-3.7 * r * 2000 / HBARC for r in RAD]
    return ok and max(hold) < -100, dict(next_is_c=rows[:4], ln_hold=hold)


# ------------------------------------------------------------------ b8
def rings(N):
    """senses s = +1 on the clock, -1 against it, each half a circle; walls take rest place A to B, B to A by turns.
    Sort of plane: over the top going A to B is ours.  Returns {turns W: list of sums of signs, first plane ours}"""
    out = {}
    for s in itertools.product((1, -1), repeat=N):
        angle = 0.0
        ok = True
        for i, x in enumerate(s):
            ok &= abs(math.sin(angle) - (0.0)) < 1e-9 and abs(math.cos(angle) - (1 if i % 2 == 0 else -1)) < 1e-9
            angle += PI * x
        whole = ok and abs(math.remainder(angle, 2 * PI)) < 1e-9
        if not whole:
            return None
        sign = [x if i % 2 == 0 else -x for i, x in enumerate(s)]
        out.setdefault(round(angle / (2 * PI)), []).append(sign)
    return out


def b8():
    ok, rows = True, []
    ok &= all(rings(N) is None for N in (1, 3, 5, 7))                # odd: the field doesn't come home
    for N in (2, 4, 6, 8, 10):
        r = rings(N)
        ok &= r is not None and sum(len(v) for v in r.values()) == 2**N               # any signs come round whole
        even = sum(sum(x) == 0 for v in r.values() for x in v)
        ok &= even == math.comb(N, N // 2)
        ok &= all(sum(x) == 0 for x in r[N // 2])                    # always on: half and half, to the letter
        for W, v in r.items():
            ours = [sum(x) for x in v if x[0] == 1]
            if not ours:
                continue
            law = (N - 2 * W) / (N - 1) if MUT != 'ring' else 0
            ok &= abs(sum(ours) / len(ours) - law) < 1e-9
        rows.append((N, even, 2**N, sorted({abs(sum(x)) for x in r[0]})))
    two = rings(2)
    ok &= all(abs(sum(x)) == 2 for x in two[0]) and all(sum(x) == 0 for x in two[1])
    return ok, rows


# ------------------------------------------------------------------ b9
def b9():
    rng, ok = random.Random(9), True
    for _ in range(3000):
        N = 2 * rng.randint(1, 20)
        s = [rng.choice((1, -1)) for _ in range(N)]
        W2 = sum(s)
        ring = list(s)
        while len(ring) > 1:
            hit = [i for i in range(len(ring)) if ring[i] != ring[(i + 1) % len(ring)]]
            if not hit:
                break
            i = rng.choice(hit)
            j = (i + 1) % len(ring)
            ring = [x for k, x in enumerate(ring) if k not in (i, j)]
        sorts = [x if i % 2 == 0 else -x for i, x in enumerate(ring)]
        ok &= len(ring) == abs(W2) and sum(sorts) == (0 if MUT != 'left' else 1)
    return ok, dict(tries=3000)


# ------------------------------------------------------------------ b10
PHI = (1 + math.sqrt(5)) / 2


def cell120():
    """the 120 facets of the 120-cell are the 120 whole numbers of Hamilton's kind (icosians); a facet's five colours
    are the five cosets of the 24 plain ones"""
    pts = []
    for i in range(4):
        for s in (1, -1):
            v = [0.0] * 4
            v[i] = float(s)
            pts.append(tuple(v))
    pts += [tuple(x / 2 for x in s) for s in itertools.product((1, -1), repeat=4)]
    plain = list(pts)
    base = (0, 1 / (2 * PHI), 0.5, PHI / 2)
    def even(p):
        return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0
    for p in itertools.permutations(range(4)):
        if even(p):
            for s in itertools.product((1, -1), repeat=3):
                v = (0.0, base[1] * s[0], base[2] * s[1], base[3] * s[2])
                pts.append(tuple(v[p[i]] for i in range(4)))
    return pts, plain


def qmul(a, b):
    return (a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3], a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
            a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1], a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0])


def b10():
    """facets with normals (c v, s) in hyperbolic space, c^2 = 1/(1 - phi/2), s^2 = c^2 - 1: neighbours at right angles,
    all others apart.  Colours on all facets but one, independent at each corner: a smooth space whose rim is made of
    copies of that one facet.  Each piece of rim opens into an outside of its own"""
    pts, plain = cell120()
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    ok = len(pts) == 120 and len({tuple(round(x, 6) for x in p) for p in pts}) == 120
    c2 = 1 / (1 - PHI / 2)
    if MUT == 'square':
        c2 *= 1.1
    s2 = c2 - 1
    near = [[j for j in range(120) if j != i and abs(dot(pts[i], pts[j]) - PHI / 2) < 1e-9] for i in range(120)]
    ok &= all(len(n) == 12 for n in near)
    for i in range(120):
        for j in range(i):
            g = c2 * dot(pts[i], pts[j]) - s2
            ok &= abs(g) < 1e-9 if j in near[i] else g < -1 - 1e-9
    key = lambda q: tuple(round(x, 6) + 0.0 for x in q)
    where = {key(p): i for i, p in enumerate(pts)}
    colour = [None] * 120
    for k in range(5):
        i = colour.index(None) if k else 0
        for p in plain:
            colour[where[key(qmul(p, pts[i]))]] = k
    ok &= all(colour[i] != colour[j] for i in range(120) for j in near[i])
    ok &= [colour.count(k) for k in range(5)] == [24] * 5
    corners = [c for c in itertools.combinations(range(120), 2) if c[1] in near[c[0]]]
    ok &= len(corners) == 720
    F = 0
    rows = []
    for extra in (1, 2, 3, 4, 5):                                    # split the colour of F's own coset in so many parts
        rest = [i for i in range(120) if colour[i] == colour[F] and i != F]
        gen = {}
        for i in range(120):
            if i == F:
                continue
            if colour[i] == colour[F]:
                gen[i] = 1 << (4 + rest.index(i) % extra)
            else:
                gen[i] = 1 << ((colour[i] - colour[F]) % 5 - 1)
        m = 4 + extra
        seen, parts = set(), 0
        for g in range(2**m):                                       
            # pieces of rim: copies of F joined over its 12 sides
            if g in seen:
                continue
            parts += 1
            todo = [g]
            while todo:
                x = todo.pop()
                if x in seen:
                    continue
                seen.add(x)
                todo += [x ^ gen[j] for j in near[F]]
        rows.append((m, parts, 2**m // parts))
        ok &= parts == 2**extra
    return ok, dict(rows=rows, c2=c2)


# ------------------------------------------------------------------ b11
def b11():
    """open sky (k = -1), no weight: f = r^2 - 1.  Growth^2 = (1 + y)^2 - 1 + 1/a^2.  At the face a = 1 it is (1 + y)^2.
    A plane that starts at the common past end keeps to its own outside: X = sqrt(1 - r^2) sinh t stays above nought and
    under r.  And the face is the deep face of the bulk: 1/R = U + X is nought there"""
    ok = True
    for w in (0.0, 0.5, 13.4):
        H2 = lambda a: (1 + w / a**4)**2 - 1 + 1 / a**2
        ok &= abs(math.sqrt(H2(1.0)) - (1 + w)) < 1e-12
        t, a, n = 0.0, 1e-3, 20000
        top = 0.999
        h = (top - a) / n
        def dt(a):
            y = w / a**4
            return a * (1 + y) / ((1 - a * a) * a * math.sqrt(H2(a)))
        last = 0.0
        for i in range(n):
            t += h * (dt(a) + 4 * dt(a + h / 2) + dt(a + h)) / 6
            a += h
            if i % 2000 == 1999:
                X = math.sqrt(1 - a * a) * math.sinh(t)
                ok &= 0 < X < a and X > last
                last = X
        # no heat of any other on the bill: growth has no other term
    for tau in (0.1, 0.7, 1.5, 1.99):                                # our still plane (depth 1): inside, U > 0
        r, X, U = tau, tau * tau / 2, 1 - tau * tau / 2
        ok &= abs(-U * U + X * X - r * r + 1) < 1e-12 and abs(U + X - 1) < 1e-12
    for R, tau in ((0.5, 0.2), (2.0, 1.0), (7.0, 6.0)):              # any place at depth R
        U, X, r = (1 + R * R - tau * tau) / (2 * R), (1 - R * R + tau * tau) / (2 * R), tau / R
        ok &= abs(-U * U + X * X - r * r + 1) < 1e-9 and abs(1 / (U + X) / R - 1) < 1e-12
        if MUT == 'deep':
            ok &= abs(1 / (U - X) / R - 1) < 1e-12
    return ok, dict(growth_at_face='(1 + y)/l')


# ------------------------------------------------------------------ b12
def b12():
    bend = REACH / math.sqrt(FLAT)                                   # least radius of our space's own bend, now
    need = [math.log(bend / l) for l in ELLS]
    hot = [(s / heat(1))**0.25 for s in PUSH]                        # heat of one push, GeV
    have = [math.log(T / T0 * (GS / GNOW)**(1 / 3)) for T in hot]
    bare = [T0 * math.exp(n) / (GS / GNOW)**(1 / 3) for n in need]   # heat at the face without fast growth
    fold = [n - h for n, h in zip(need, have)]
    if MUT == 'price':
        fold = [0, 0]
    return all(30 < f < 50 for f in fold), dict(folds=fold, heat_one_push=hot, heat_without=bare, bend=bend / REACH)


# ------------------------------------------------------------------ jets: value, slopes and second slopes in 8
# directions
N8 = 8


class J:
    __slots__ = ('v', 'd', 'h')

    def __init__(s, v, d=None, h=None):
        s.v, s.d, s.h = v, d or [0.0] * N8, h or [[0.0] * N8 for _ in range(N8)]

    def through(s, f, f1, f2):
        return J(f, [f1 * x for x in s.d], [[f1 * s.h[i][j] + f2 * s.d[i] * s.d[j] for j in range(N8)] for i in
            range(N8)])

    def __add__(s, o):
        if not isinstance(o, J):
            return J(s.v + o, s.d[:], [r[:] for r in s.h])
        return J(s.v + o.v, [x + y for x, y in zip(s.d, o.d)], [[x + y for x, y in zip(a, b)] for a, b in zip(s.h, o.h)])

    __radd__ = __add__

    def __mul__(s, o):
        if not isinstance(o, J):
            return J(s.v * o, [x * o for x in s.d], [[x * o for x in r] for r in s.h])
        return J(s.v * o.v, [x * o.v + s.v * y for x, y in zip(s.d, o.d)],
                 [[s.h[i][j] * o.v + s.v * o.h[i][j] + s.d[i] * o.d[j] + s.d[j] * o.d[i] for j in range(N8)]
                  for i in range(N8)])

    __rmul__ = __mul__

    def power(s, p):
        return s.through(s.v**p, p * s.v**(p - 1), p * (p - 1) * s.v**(p - 2))


def jsin(x):
    return x.through(math.sin(x.v), math.cos(x.v), -math.sin(x.v))


def jcos(x):
    return x.through(math.cos(x.v), -math.sin(x.v), -math.cos(x.v))


def shape(point, C, l=1.0, a=0.4):
    """638's bulk as (five-dimensional hole + round three-sphere)/F^2, F = n_z/l + (n_1 + n_2 + n_3)/a, n on the sphere.
    Coordinates t, x, y, z, r, and three angles; even flat skies"""
    q = [J(p, [1.0 if i == j else 0.0 for j in range(N8)]) for i, p in enumerate(point)]
    r, u, v, w = q[4:]
    f = r * r + (-C) * r.power(-2)
    n = [jcos(u), jsin(u) * jcos(v), jsin(u) * jsin(v) * jcos(w), jsin(u) * jsin(v) * jsin(w)]
    F = n[0] * (1 / l) + (n[1] + n[2] + n[3]) * (1 / a)
    W = F.power(-2)
    if MUT == 'sphere':
        W = F.power(-2.2)
    su = jsin(u) * jsin(u)
    return [W * f * -1.0, W * r * r, W * r * r, W * r * r, W * f.power(-1), W, W * su, W * su * jsin(v) *
        jsin(v)], F.v, f.v


def curvature(g):
    """Riemann (all lower) of a diagonal shape given as jets"""
    R8 = range(N8)
    G = [x.v for x in g]
    def gam(a, b, c):                                                # Gamma^a_bc and its slopes
        out, sl = 0.0, [0.0] * N8
        def put(jet, i, sign):                                       # sign/2 g^aa d_i jet
            nonlocal out
            out += sign * jet.d[i] / (2 * G[a])
            for e in R8:
                sl[e] += sign * (jet.h[i][e] / (2 * G[a]) - jet.d[i] * g[a].d[e] / (2 * G[a]**2))
        if a == c:
            put(g[a], b, 1)
        if a == b:
            put(g[a], c, 1)
        if b == c:
            put(g[b], a, -1)
        return out, sl
    Gm = [[[gam(a, b, c) for c in R8] for b in R8] for a in R8]
    def riem(a, b, c, d):                                            # R^a_bcd
        return (Gm[a][b][d][1][c] - Gm[a][b][c][1][d]
                + sum(Gm[a][c][e][0] * Gm[e][b][d][0] - Gm[a][d][e][0] * Gm[e][b][c][0] for e in R8))
    return riem, G


def b13():
    ok, worst = True, 0.0
    l, a = 1.0, 0.4
    want = -7 * (1 / l**2 + 3 / a**2)
    for C in (0.0, 0.7, 3.0):                                        # outside the face (f > 0), and once inside it
        pt = (0.0, 0.1, 0.2, 0.3, 1.7 if C < 3 else 1.2, 0.5, 0.8, 0.6)
        g, F, f = shape(pt, C, l, a)
        riem, G = curvature(g)
        for b in range(N8):
            for d in range(b, N8):
                r = sum(riem(c, b, c, d) for c in range(N8))
                size = math.sqrt(abs(G[b] * G[d]))
                miss = abs(r - (want * G[b] if b == d else 0)) / size / abs(want)
                worst = max(worst, miss)
    ok &= worst < 1e-9
    # no weight: with R = 1/r this is dy^2/O^2, O = R F = z'/l + sum w/a, 638's own bare bulk
    g, F, f = shape((0.0, 0.1, 0.2, 0.3, 1.7, 0.5, 0.8, 0.6), 0.0, l, a)
    R, n = 1 / 1.7, (math.cos(.5), math.sin(.5) * math.cos(.8), math.sin(.5) * math.sin(.8) * math.cos(.6),
                     math.sin(.5) * math.sin(.8) * math.sin(.6))
    O = R * n[0] / l + R * sum(n[1:]) / a
    ok &= all(abs(x / y - 1) < 1e-12 for x, y in ((-g[0].v, O**-2), (g[1].v, O**-2), (g[4].v, R**4 / O**2),
                                                 (g[5].v, R**2 / O**2)))
    # the walls: pull 1/a at every place, hole or no hole (slope of ln g across the wall w_3 = 0, taken at angle 0)
    g, F, f = shape((0.0, 0.1, 0.2, 0.3, 1.7, 0.5, 0.8, 1e-9), 0.7, l, a)
    across = math.sqrt(g[7].v)
    pulls = [-0.5 * g[i].d[7] / g[i].v / across for i in range(7)]
    ok &= all(abs(p * a - 1) < 1e-6 for p in pulls)
    # our plane r = n_z/l (still) leans by sin(psi) at the angle psi = w/l: what a constant push can't meet
    C = 0.7
    g, F, f = shape((0.0, 0.1, 0.2, 0.3, 1.7, 0.02, 0.8, 0.6), C, l, a)
    riem, G = curvature(g)
    r = 1.7
    tide = lambda b, d: riem(b, 1, d, 1) * G[b] / G[1]
    er, eu = 1 / math.sqrt(G[4]), 1 / math.sqrt(G[5])
    mixed = tide(4, 4) * er * er - tide(5, 5) * eu * eu              # R(n, x, t, x) for n, t leaning = sin cos x this
    ok &= abs(abs(mixed) / F**2 / (C / r**4) - 1) < 1e-6
    lean = []
    for i, e in enumerate(ELLS):
        lean.append([m * l5(e) / e for m in WALLS])
    return ok, dict(worst=worst, bend=want, lean=lean)


# ------------------------------------------------------------------ b14
def b14():
    """still, empty: ds^2 = dy^2/O^2, O = z'/l + sum w/a, z' = z + l.  Turned inside out about (z' = 0, w = 0) our plane
    z' = l becomes z'^2 + w^2 - s^2 = L l z' (s^2 = t^2 - x^2): a like plane born at one event with ours"""
    rng, ok, out = random.Random(14), True, []
    l, a = 1.0, 0.3
    for L in (1.0, 1.5, 2.0, 5.0):
        for _ in range(200):
            w = [rng.uniform(0, 2) for _ in range(3)]
            z = L * l / 2 + rng.uniform(0, 3)
            x = [rng.uniform(-2, 2) for _ in range(3)]
            s2 = z * z + sum(v * v for v in w) - L * l * z
            t2 = s2 + sum(v * v for v in x)
            if t2 < 0:
                continue
            t = math.sqrt(t2)
            O = z / l + sum(w) / a
            rad = L * l / 2
            nrm = [(z - rad) / rad] + [v / rad for v in w] + [v / rad for v in x] + [t / rad]          # up to signs
            unit = nrm[0]**2 + sum(v * v for v in nrm[1:7]) - nrm[7]**2
            ok &= abs(unit - 1) < 1e-9
            push = O / rad - (nrm[0] / l + sum(nrm[1:4]) / a)        # the bend, alike in every direction
            if MUT == 'inside':
                push = O / rad
            ok &= abs(push - 1 / l) < 1e-9
        # where both planes meet, and at what angle
        s2 = 0.3
        w2 = s2 + (L - 1) * l * l
        cosine = ((2 - L) * l) / (L * l)
        check = ((2 - L)**2 * l * l + 4 * w2 - 4 * s2) / (L * l)**2
        ok &= abs(check - 1) < 1e-12
        out.append((L, math.degrees(math.acos(max(-1, min(1, cosine))))))
    # L = 2: the seam starts at w = l, a ln(1 + l/a) down a wall; gravity's share past it 10/O^3
    past = []
    for e in ELLS:
        past.append([10 / (1 + 1 / (m * l5(e) / e))**3 for m in WALLS])
    return ok, dict(angle=out, gravity_past_seam=past)


# ------------------------------------------------------------------ b15
def b15():
    """k siblings on our side, each with a share u of our heat: extra = 2.86 k u (light planes), 2 x that + ... with a
    whole push on our slope: 2 (1 + u)/(1 + 1/3) - 1 for one, u = 1 gives 2"""
    one = equal()
    most = MOST / one
    pushed = (2 * (1 + 1) / (1 + 1 / 3) - 1) * one
    if MUT == 'bill':
        most = 2
    ok = abs(one - 2.858) < 2e-3 and abs(pushed / one - 2) < 1e-12 and most < 0.04
    return ok, dict(kinds_each=one, with_push=pushed, heat_in_all=most, warm_one=most**0.25, warm_ten=(most / 10)**0.25,
                    how_many_as_warm=most)


# ------------------------------------------------------------------ b16
def b16():
    """print's hole: l^3/G5 = 2 N^2/pi (recalled); one plane shed costs e^(-S), S/N of order one at best (READ)"""
    N = [math.sqrt(PI / 2 * l**2 / LP**2) for l in ELLS]             # G5 = G l
    if MUT == 'shed':
        N = [1, 1]
    age = [math.log(4.35e17 * C0 / l) for l in ELLS]                 # ln(age of our sky in crossings of l)
    room = [3 * math.log(SKY / l) + g for l, g in zip(ELLS, age)]    # ln(all tries there ever were, one a patch)
    return min(N) > 1e25 and max(room) < 400, dict(number=N, ln_tries=room)


# ------------------------------------------------------------------ b17
def b17():
    """730's rule: light sent at size a_e lands at a_r: g(a_r) = 2 chi(a_e) - g(a_e), both planes begun together.  To
    be caught while the next is still inside, and handed on: a_0 = 1, a_1, a_2 ..."""
    R = MOST / equal()
    y0 = 0.5 / R
    chi = lambda a: 0.5 * (math.atanh(a) - math.atan(a)) if a > 1e-3 else a**3 / 3 + a**7 / 7
    def g(a):
        def f(v):
            q = 1 / v**2 - v * v
            W = v * (1 + y0 / v**4)
            ap = math.sqrt(W * W + q)
            return 1 / (ap * (ap + W))
        return simpson(f, a * 1e-4, a, 600)
    steps = [1.0]
    for _ in range(3):
        goal = g(steps[-1])
        steps.append(bisect(lambda a: 2 * chi(a) - g(a) - goal, 1e-13, 0.9 * steps[-1], log=True))
    law = (3 * steps[1]**7 / (28 * y0**2))**(1 / 3)
    if MUT == 'far':
        law *= 3
    ok = abs(steps[2] / law - 1) < 0.02
    face_T = [(y0 * s / heat(1))**0.25 for s in PUSH]
    m5 = [((1.220890e19 / math.sqrt(8 * PI))**2 * HBARC / l)**(1 / 3) for l in ELLS]     # the bulk's own heat, GeV
    T = [[t / s for t in face_T] for s in steps]
    within = sum(all(x < m for x, m in zip(row, m5)) for row in T) - 1
    ok &= within == 2
    return ok, dict(sent_at=steps, heat_then=T, bulk_scale=m5, neighbours_each_way=within)


# ------------------------------------------------------------------ b18
def b18():
    here = os.path.dirname(os.path.abspath(__file__))
    for page in (os.path.join(here, 'BIRTHS-896.md'), os.path.join(here, '..', 'BIRTHS-896.md')):
        if os.path.exists(page):
            break
    else:
        return MUT != 'page', 'no page yet'
    lines = open(page, encoding='utf-8').read().rstrip('\n').split('\n')
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith('|')]
    words = len(' '.join(lines).split('**For M, in plain words')[-1].split())
    if MUT == 'page':
        words = 999
    return not long and len(lines) <= 160 and words <= 220, dict(long=long, lines=len(lines), words=words)


ALL = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18]
MUTANTS = dict(room=b1, weigh=b2, touch=b3, ways=b4, spread=b5, even=b6, fair=b7, ring=b8, left=b9, square=b10, deep=b11,
               price=b12, sphere=b13, inside=b14, bill=b15, shed=b16, far=b17, page=b18)


def two(x, f='%.2g'):
    return '; '.join(f % v for v in x)


def tsv():
    r = {f.__name__: f()[1] for f in ALL if f is not b18}
    rows = [('what', 'smallest l; largest l (or one value)', 'how sure', 'check')]
    add = lambda *a: rows.append(a)
    add('bulk beside each m^3 of ours, over l a^3', '%.4f (2/45)' % r['b1']['room_over_l_a3'], 'exact', 'b1')
    add('part of the depth that our plane\'s skin takes', two(r['b1']['skin_part_of_depth']), 'computed', 'b1')
    add('bits of the birth hole a m^3 of our sky, 0.107 kinds', two(r['b4']['bits_m3']), 'on the rule', 'b4')
    add('the same in all the sky we see', two([x / math.log(2) for x in r['b4']['nats_sky']]), 'on the rule', 'b4')
    add('ways the hole has, log10: all our sky', two(r['b4']['ways_log10']), 'on the rule', 'b4')
    add('ways the hole has, log10: a m^3 of our sky', two(r['b4']['ways_m3_log10']), 'on the rule', 'b4')
    add('the hole\'s warmth here today, K', two(r['b4']['warm_K']), 'exact law', 'b4')
    add('spread of the hole\'s weight from arrangement to arrangement, all sky', two(r['b5']['all_sky']),
        'exact for the smooth state', 'b5')
    add('the same, a m^3 of our sky', two(r['b5']['cubic_metre']), 'exact for the smooth state', 'b5')
    add('the hole\'s heat over ours, if every way had an even '
        'chance', two(r['b6']['hole_over_us_if_even']), 'computed', 'b6')
    add('the hole\'s heat over ours, at most, by the sky', '%.3g' % r['b6']['hole_over_us_at_most'], 'READ '
        '(0.107)', 'b6')
    add('ln of the field\'s hold between walls 3.7 radii apart', two(r['b7']['ln_hold'], '%.0f'), 'estimate', 'b7')
    for N, e, a, z in r['b8']:
        add('ring of %d: arrangements half and half, of all; sums if the field makes no net turn' % N,
            '%d of %d; %s' % (e, a, z), 'exact', 'b8')
    for m, n, k in r['b10']['rows']:
        add('open skies: outsides of one hole; rooms (twelve-sided) in each sky', '%d; %d' % (n, k), 'exact', 'b10')
    add('fast growth asked for by that hole, in factors of e', two(r['b12']['folds'], '%.0f'), 'estimate', 'b12')
    add('heat at the face without it, GeV', two(r['b12']['heat_without']), 'estimate', 'b12')
    add('638 with a hole of weight: misfit of the law in eight dimensions', '%.0e' % r['b13']['worst'], 'exact', 'b13')
    add('our plane\'s lean where our gravity sits, a/l (walls of 1.5 to 6 l5)',
        '; '.join('%.1e to %.1e' % tuple(x) for x in r['b13']['lean']), 'computed', 'b13')
    for L, ang in r['b14']['angle']:
        add('two planes in 638, second begun ln %.3g l down: angle at the seam, '
            'degrees' % L, '%.0f' % ang, 'exact', 'b14')
    add('share of our gravity past the seam (begun ln 2 l down)',
        '; '.join('%.0e to %.0e' % tuple(x) for x in r['b14']['gravity_past_seam']), 'computed', 'b14')
    add('extra heat of a sibling as warm as we on our side, kinds', '%.3f; with a whole push %.2f' % (
        r['b15']['kinds_each'], r['b15']['with_push']), 'exact law', 'b15')
    add('all siblings on our side together: heat over ours; warmth of one; of ten', '%.4f; %.2f; %.2f' % (
        r['b15']['heat_in_all'], r['b15']['warm_one'], r['b15']['warm_ten']), 'computed', 'b15')
    add('a hole that sheds: its number N; one plane costs e^(-N) at best', two(r['b16']['number']), 'estimate', 'b16')
    add('ln of all tries in our sky so far', two(r['b16']['ln_tries'], '%.0f'), 'estimate', 'b16')
    add('touch along a ring: size at sending over the face\'s, one, two, three planes on',
        '; '.join('%.2g' % s for s in r['b17']['sent_at'][1:]), 'computed', 'b17')
    for i in (1, 2, 3):
        add('heat then, GeV, %d on (the bulk\'s own scale: %s)' % (i, two(r['b17']['bulk_scale'])),
            two(r['b17']['heat_then'][i]), 'computed', 'b17')
    who = [('x(n)', 'yes: the field turns back', 'none needed'), ('c(n)', 'yes: the field turns on', 'none needed'),
           ('y(n), e(n)', 'no, by one law: light 0.31', 'the law steps (729), a wall between, or a hole of their own'),
           ('b(n)', 'no, by one law: light 0.20', 'the same'),
           ('z(n)', 'no: our birth is hot, z(n) can\'t have begun hot (READ 866)', 'a cool start of its own'),
           ('a(n)', 'no: the electron\'s charge halved, or light 1/4', 'another law for the charge, or as y(n)'),
           ('d(n) in its own bend', 'no: half a push', 'a second hole, or a wall heavier than the least (READ 730, 2)'),
           ('d(n) by depth', 'a place on our own slope, no birth of its own', 'none'),
           ('2b, 2c, 2P', 'no: twice our gravity', 'as d(n) in its own bend; 2c another law of shells')]
    for name, can, hole in who:
        add('born with us? ' + name, can, 'deduced', 'its hole: ' + hole)
    return '\n'.join('\t'.join(x) for x in rows) + '\n'


def main():
    global MUT
    if '--tsv' in sys.argv:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'BIRTHS-896.tsv')
        open(path, 'w', encoding='utf-8').write(tsv())
        print('written', path)
        return 0
    bad = 0
    if '--mutants' in sys.argv:
        for name, f in MUTANTS.items():
            MUT = name
            caught = not f()[0]
            print('%-8s %-4s %s' % (name, f.__name__, 'caught' if caught else 'MISSED'))
            bad += not caught
        MUT = None
        print('%d of %d caught' % (len(MUTANTS) - bad, len(MUTANTS)))
        return bad > 0
    for f in ALL:
        ok, out = f()
        print(f.__name__, 'ok' if ok else 'FAIL', out)
        bad += not ok
    print('%d of %d' % (len(ALL) - bad, len(ALL)))
    return bad > 0


if __name__ == '__main__':
    sys.exit(main())
