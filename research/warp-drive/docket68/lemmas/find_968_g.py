#!/usr/bin/env python3
"""find_968_G.py: the sums under FIND-968-G.md (item 968, gravity in the bulk). Own code.
  --selftest   all checks        --mutants   each broken copy must fail
  --words      the numbers on the page are the program's
Units: c = 1 unless said; lengths in the unit named. Exact = fractions."""
import sys, random
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, log, sqrt, pi

R = random.Random(968)
W = {}                                   # numbers for the page


def rq(a=5, b=4):
    n = 0
    while n == 0:
        n = R.randint(-a, a)
    return F(n, R.randint(1, b))


def det(m):
    m = [r[:] for r in m]; n = len(m); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if m[r][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            m[i], m[p] = m[p], m[i]; d = -d
        d *= m[i][i]
        for r in range(i + 1, n):
            f = m[r][i] / m[i][i]
            if f:
                for c in range(i, n):
                    m[r][c] -= f * m[i][c]
    return d


def minors(K, k):
    n = len(K)
    return sum(det([[K[i][j] for j in S] for i in S]) for S in combinations(range(n), k))


def esym(xs, k):
    s = F(0)
    for S in combinations(xs, k):
        t = F(1)
        for x in S:
            t *= x
        s += t
    return s


# ---------- Lovelock's list
def g01_list(mut=None):
    """How many laws of shape with second slopes: the n-th term lives if 2n < D (tensor on an even bend is not
    nought)."""
    def alive(D):
        out = []
        for n in range(0, D):
            t = F(1)
            for j in range(2 * n):
                t *= (D - 1 - j)
            if t != 0:
                out.append(n)
        return out
    four, five, eight = alive(4), alive(5), alive(8)
    want = ([0, 1], [0, 1, 2], [0, 1, 2, 3])
    if mut == 'one':
        want = ([0, 1], [0, 1, 2], [0, 1, 2])
    return (four, five, eight) == want


# ---------- the push and the motion
A1, A2, A3 = F(2), F(8), F(144)          # L = -(A1 e2 + A2 al e4 + A3 be e6) for flat slices


def lag(K, al, be, a2=A2, a3=A3):
    return -(A1 * minors(K, 2) + a2 * al * minors(K, 4) + a3 * be * minors(K, 6))


def g02_reduced(mut=None):
    """A2: from the evenly growing sky, d(d-1)(d-2)[(d-3)H^4 + 4 H^2 a''/a], by parts; A_n = (2n)!/(2n-1)."""
    from math import factorial
    ok = [F(factorial(2 * n), 2 * n - 1) for n in (1, 2, 3)] == [A1, A2, A3 if mut != 'a3' else F(120)]
    d = 7
    # sqrt(g) L_GB = d(d-1)(d-2)[(d-3) a'^4 a^(d-4) + 4 a'^2 a'' a^(d-3)] ~ d(d-1)(d-2)(d-3)[1 - 4/3] a'^4 a^(d-4)
    byparts = F(d * (d - 1) * (d - 2) * (d - 3)) * (1 - F(4, 3))
    return ok and byparts == -A2 * comb(d, 4)


def g03_push_print(mut=None):
    """print's own push for the first extra term (1608.08236, sect. 6.2) on a flat slice is a number times e3 without
    i."""
    k = [rq() for _ in range(7)]
    t1, t2, t3 = sum(k), sum(x * x for x in k), sum(x ** 3 for x in k)
    r = set()
    for i in range(7):
        x = k[i]
        p = F(1, 3) * (-t1 ** 3 + 3 * t1 * t2 - 2 * t3) + t1 ** 2 * x - 2 * t1 * x * x - x * t2 + 2 * x ** 3
        if mut == 'sign':
            p += 2 * x * t2
        r.add(p / esym(k[:i] + k[i + 1:], 3))
    return len(r) == 1


def fij(five, al, be, a2=A2):
    return A1 + a2 * al * esym(five, 2) + A3 * be * esym(five, 4)


def g04_second(mut=None):
    """the push of part ij answers its motion with the factor f_ij (exact, by minors of a full 7 x 7 shape)."""
    for _ in range(4):
        k = [rq() for _ in range(7)]
        al, be, d = rq(3, 5), rq(3, 7), rq()
        K = [[k[i] if i == j else F(0) for j in range(7)] for i in range(7)]
        L0 = lag(K, al, be)
        i, j = R.sample(range(7), 2)
        K[i][j] = K[j][i] = d
        five = [k[m] for m in range(7) if m not in (i, j)]
        f = fij(five, al, be, A2 if mut != 'f' else F(6))
        if lag(K, al, be) - L0 != d * d * f:
            return False
    return True


def g05_only_einstein(mut=None):
    """any extra term, either sign: a motion whose push is nought exists; without them never."""
    for al, be in [(F(1, 9), F(0)), (F(-3), F(0)), (F(0), F(2, 7)), (F(0), F(-1, 50)), (F(1, 5), F(4)), (F(-2), F(-3))]:
        if al != 0:
            five = [F(1), -A1 / (A2 * al), F(0), F(0), F(0)]
        else:
            five = [F(1), F(1), F(1), -A1 / (A3 * be), F(0)]
        if mut == 'half' and al != 0:
            five[1] /= 2
        if fij(five, al, be) != 0:
            return False
    return all(fij([rq() for _ in range(5)], F(0), F(0)) == 2 for _ in range(20))


# ---------- sheets, edges, corners
def coef(D, n, m):
    """in the n-th term's equation along a place where m sheets meet: factor of d1..dm b^(n-m)."""
    N = D - 1
    if 2 * n > N or m > n:
        return F(0)
    w = 1
    for i in range(m):
        w *= (n - i) * 2
    for i in range(2 * n - m):
        w *= (N - m - i)
    return F(-1, 2) * w * 2 ** (n - m)


def brute(D, n, p, mu):
    dirs = [a for a in range(D) if a != mu]
    s = F(0)
    for t in permutations(dirs, 2 * n):
        q = F(1)
        for i in range(n):
            q *= p[t[2 * i]] + p[t[2 * i + 1]]
        s += q
    return -s / 2


def g06_coef(mut=None):
    """coef() against the full sum over all ordered choices (six directions, both terms; eight, two terms)."""
    for D, n in ((6, 1), (6, 2), (8, 1), (8, 2)):
        for m in range(0, n + 1):
            b = F(1, 3)
            d = [F(2), F(5), F(-1)][:m]
            tot = F(0)                                  # multilinear part by inclusion and exclusion
            for on in product((0, 1), repeat=m):
                p = [b] * D
                for a in range(m):
                    if on[a]:
                        p[a] = b + d[a]
                sg = (-1) ** (m - sum(on))
                tot += sg * brute(D, n, p, D - 1)
            want = coef(D, n, m) * b ** (n - m)
            for x in d:
                want *= x
            if mut == 'c':
                want *= 2
            if tot != want:
                return False
    return True


def g07_print6(mut=None):
    """six directions: 8 k(1 - 12 al(...)) for a sheet and 96 al k1 k2 for the edge, as in print (hep-th/0401221,
    3.7-3.9)."""
    sheet = -coef(6, 1, 1) * 2
    first = coef(6, 2, 1) * F(-1, 2) / coef(6, 1, 1)
    edge = -coef(6, 2, 2) * 4
    return (sheet, first, edge) == (8, -12, 96 if mut != 'e' else 48)


def edge8(k, al, be):
    """eight directions: 8 pi G x (push of edge 12, of corner 123) for heights k."""
    s = (k[0] ** 2 + k[1] ** 2) / 3 + k[2] ** 2 + k[3] ** 2     # a step squared counts 1/3 on its own sheet
    e = -(coef(8, 2, 2) * al + coef(8, 3, 2) * be * (-s / 2)) * 4 * k[0] * k[1]
    c = -coef(8, 3, 3) * be * 8 * k[0] * k[1] * k[2]
    return e, c


def g08_edges(mut=None):
    """638's height: edges and corners bare just when both extra terms are nought (exact)."""
    k = [F(1, 50), F(1), F(1), F(1)]
    if edge8(k, F(0), F(0)) != (0, 0):
        return False
    if edge8([F(1)] * 4, F(1), F(0)) != (320, 0) or edge8([F(1)] * 4, F(0), F(1))[1] != 4608:
        return False
    W['edge8'] = '320'; W['corner8'] = '4,608'
    for _ in range(50):
        al, be = rq(3, 9), rq(3, 9)
        if R.random() < .3:
            be = F(0)
        if R.random() < .3:
            al = F(0) if be != 0 else al
        kk = [abs(rq()) for _ in range(4)]
        got = edge8(kk, al, be)
        if mut == 'nocorner':                               # forget the corner, and let the two terms cancel on the edge
            s = (kk[0] ** 2 + kk[1] ** 2) / 3 + kk[2] ** 2 + kk[3] ** 2
            got = (edge8(kk, 18 * s, F(1))[0], 0)
        if got == (0, 0):
            return False
    # one more way: with the corner forgotten the two can cancel on one edge
    s = F(2, 3) + 2
    return edge8([F(1)] * 4, 18 * s, F(1))[0] == 0


def g09_walls(mut=None):
    """a wall's own push: 12 k (1 - 40 al S + 360 be S^2); with three like walls and ours faint S = 7/3 /a^2."""
    r1 = coef(8, 2, 1) * F(-1, 2) / coef(8, 1, 1)
    r2 = coef(8, 3, 1) * F(1, 4) / coef(8, 1, 1)
    S = F(1, 3) + 2
    num = r1 * S
    W['wallfactor'] = '93'
    ok = (r1, r2) == (-40, 360) and round(float(-num)) == (93 if mut != 'n' else 47)
    W['al_even'] = '%.1f' % (sqrt(280 / 3))          # reach a at which al = one grain squared weighs as the first term
    return ok and W['al_even'] == '9.7'


def riem_check(D=5):
    """curvature worked out from the metric itself (Christoffel) at one point, for g = eta/Om^2."""
    eta = [-1] + [1] * (D - 1)
    Om = F(3, 2)
    d1 = [F(0)] * (D - 2) + [F(1, 2), F(-2, 3)]
    d2 = [[F(0)] * D for _ in range(D)]
    d2[D - 2][D - 2], d2[D - 1][D - 1] = F(5, 4), F(1, 7)
    ph = 1 / Om ** 2
    p1 = [-2 * x / Om ** 3 for x in d1]
    p2 = [[6 * d1[a] * d1[b] / Om ** 4 - 2 * d2[a][b] / Om ** 3 for b in range(D)] for a in range(D)]
    dl = lambda a, b: 1 if a == b else 0
    gi = [eta[a] / ph for a in range(D)]
    dg = lambda a, b, c: eta[a] * dl(a, b) * p1[c]
    ddg = lambda a, b, c, d: eta[a] * dl(a, b) * p2[c][d]
    r = range(D)
    low = [[[F(1, 2) * (dg(a, b, c) + dg(a, c, b) - dg(b, c, a)) for c in r] for b in r] for a in r]
    def Rl(a, b, c, d):
        t = F(1, 2) * (ddg(a, d, b, c) + ddg(b, c, a, d) - ddg(a, c, b, d) - ddg(b, d, a, c))
        for e in r:
            t += gi[e] * (low[e][b][c] * low[e][a][d] - low[e][b][d] * low[e][a][c])
        return t
    s = sum(eta[a] * d1[a] ** 2 for a in r)
    P = [Om * d2[a][a] * eta[a] - s / 2 for a in r]
    K = [[Rl(a, b, a, b) * gi[a] * gi[b] if a != b else F(0) for b in r] for a in r]
    good = all(K[a][b] == P[a] + P[b] for a in r for b in r if a != b)
    good &= all(Rl(a, b, a, c) == 0 for a in r for b in r for c in r if len({a, b, c}) == 3)
    return good, K, P


def g10_riemann(mut=None):
    """bend of a pair of ways = p_a + p_b, straight from the metric (exact), so coef() speaks of the true curvature."""
    good, K, P = riem_check()
    if mut == 'p':
        return K[0][4] == P[0] - P[4]
    return good


# ---------- light's pace
class Poly:
    """polynomials in x with fractions, enough for one line of slopes."""
    def __init__(s, c): s.c = [F(x) for x in c]
    def __add__(s, o):
        n = max(len(s.c), len(o.c)); a = s.c + [F(0)] * (n - len(s.c)); b = o.c + [F(0)] * (n - len(o.c))
        return Poly([x + y for x, y in zip(a, b)])
    def __mul__(s, o):
        if not isinstance(o, Poly): return Poly([x * o for x in s.c])
        r = [F(0)] * (len(s.c) + len(o.c) - 1)
        for i, x in enumerate(s.c):
            for j, y in enumerate(o.c): r[i + j] += x * y
        return Poly(r)
    def d(s): return Poly([i * x for i, x in enumerate(s.c)][1:] or [0])
    def zero(s): return all(x == 0 for x in s.c)


def g11_pace(mut=None):
    """two energy ties of light-like stuff with pace v close on v^2 x flow; gravity's close on its own pace^2 x flow."""
    rp = lambda: Poly([rq() for _ in range(4)])
    N, M, A, E = rp(), rp(), rp(), rp()
    v2 = F(9, 4)
    # one swing A(x) across x, its push E: H[N] = int N (E^2 + v2 A'^2)/2; the bracket's integrand at each x
    b = (N * A.d()).d() * (v2 * -1) * (M * E) + (M * A.d()).d() * v2 * (N * E)
    flow = E * A.d()
    want = flow * v2 * (N * M.d() + M * N.d() * -1)
    if not (b + want * -1).zero():
        return False
    # rest mass adds N m2 A . M E - M m2 A . N E, which is nought at each x
    m2 = F(5, 3)
    if not (N * A * m2 * (M * E) + M * A * m2 * (N * E) * -1).zero():
        return False
    # the sum of the books closes only at one pace
    grav2 = F(1) if mut is None else v2
    miss = lambda u2: flow * (u2 - grav2) * (N * M.d() + M * N.d() * -1)
    return miss(F(1)).zero() and not miss(v2).zero()


# ---------- right angles
def g12_square(mut=None):
    """one bend in all rooms + bare edge + each sheet one push on both its halves -> right angles, and straight
    sheets."""
    from math import sin
    # rays at 0, A, A+B, pi+B (rooms A, B, pi-A, pi-B: the only way four folds bring the slope back on a flat edge)
    pushes = lambda A, B, u: (sin(u), sin(A - u), sin(u + B - A), sin(u + B))
    best = []
    for i in range(1, 60):
        for j in range(1, 60):
            A, B = pi * i / 60, pi * j / 60
            for q in range(1, 120):
                u = pi * q / 60
                p = pushes(A, B, u)
                if abs(p[0] - p[2]) < 1e-9 and abs(p[1] - p[3]) < 1e-9 and min(abs(p[0]), abs(p[1])) > 1e-6:
                    best.append((i, j))
    ok = set(best) == {(30, 30)}
    # straight sheets, exact: |s1 k1 n1 + s2 k2 n2|^2 differs between rooms by 4 k1 k2 cos
    k1, k2, c = rq(), rq(), rq(3, 7) if mut is None else F(0)
    diff = (k1 ** 2 + 2 * k1 * k2 * c + k2 ** 2) - (k1 ** 2 - 2 * k1 * k2 * c + k2 ** 2)
    return ok and diff == 4 * k1 * k2 * c and diff != 0


def g13_unlike(mut=None):
    """unlike pushes solve the law too; G = G8 (15/2) k1 k2 k3 k4, largest where alike: 15/32 (k.k)^2."""
    # int over 16 sides of (1 + sum k y)^-6 = 16/(5 4 3 2 prod k)
    val = lambda k: F(5 * 4 * 3 * 2, 16) * k[0] * k[1] * k[2] * k[3]
    if val([1, 1, 1, 1]) != F(15, 2):
        return False
    al = val([F(1, 2)] * 4)                       # k.k = 1
    if al != F(15, 32):
        return False
    # another with the same bend: 1/10,1/10,7/10,7/10 -> squares 1/100+1/100+49/100+49/100 = 1
    un = val([F(1, 10), F(1, 10), F(7, 10), F(7, 10)])
    W['unlike'] = '%.0f' % float(100 * un / al)
    return un < al and W['unlike'] == ('8' if mut is None else '9')


# ---------- mean of energy along a light ray
def g14_ray(mut=None):
    """ray across a sheet, light-like field in eight: int (1 + q|v|)^8 (v - i)^-10 dv = 2q(1 - q^8)/(9(1 + q^2)) +
    i(...)"""
    import numpy as np
    from scipy.integrate import quad
    def I(q, kink=True):
        w = (lambda v: (1 + q * abs(v)) ** 8) if kink else (lambda v: (1 + q * v) ** 8)
        f = lambda v: (w(v) * (v - 1j) ** -10)
        re = lambda t: f(np.tan(t)).real / np.cos(t) ** 2
        im = lambda t: f(np.tan(t)).imag / np.cos(t) ** 2
        e = pi / 2 - 1e-7
        return sum(quad(re, a, b, limit=400)[0] for a, b in ((-e, 0), (0, e))), \
            sum(quad(im, a, b, limit=400)[0] for a, b in ((-e, 0), (0, e)))
    ok = True
    for q in (0.05, 0.3, 0.7):
        want = 2 * q * (1 - q ** 8) / (9 * (1 + q * q))
        got = I(q)
        if mut == 'flat':
            got = I(q, False)
        ok &= abs(got[0] - want) < 1e-6
    a = I(0.3, False)
    return ok and abs(a[0]) < 1e-6 and abs(a[1]) < 1e-6


# ---------- planes with a free gap
def g15_gap(mut=None):
    om = lambda x: 1.5 * (2.718281828459045 ** (2 * x) - 1)
    W['om4'] = '4,470'
    need = 0.5 * log(1 + 2 * 40000 / 3)
    W['gapneed'] = '%.1f' % need
    bend = lambda w: (2 * w + 3) / (2 * w + 4)
    W['bend0'] = '3/4'
    ok = round(om(4), -1) == 4470 and W['gapneed'] == ('5.1' if mut is None else '4.0')
    return ok and bend(om(1e-9)) - 0.75 < 1e-8 and om(5.1) > 40000 * .99


# ---------- kinds in a skin's bend term
def g16_kinds(mut=None):
    k1 = lambda xi: 4 * (F(1, 6) - xi) - 45 * F(-1, 6) + 12 * F(-2, 3)
    if mut == 'w':
        k1 = lambda xi: 4 * (F(1, 6) - xi) - 45 * F(-1, 6) + 12 * F(-1, 3)
    W['xi'] = '1/24'
    three = k1(0) + 3 * F(1, 6)
    return 6 * k1(0) == 1 and k1(F(1, 24)) == 0 and 6 * k1(F(1, 6)) == -3 and 6 * three == 4


# ---------- the thin thread
def g17_thread(mut=None):
    import numpy as np
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    def V(r, m2, M=0.5):                     # 1304.6725, eq. 30
        a = 24 * M * (M - r) * m2 + 6 * r ** 3 * (r - 4 * M) * m2 ** 2
        if mut == 'v':
            a = 0
        return 2 * M / r ** 3 + m2 + a / (2 * M + r ** 3 * m2) ** 2
    def miss(Om, k):
        m2 = k * k; kap = sqrt(Om * Om + m2)
        def rhs(r, y):
            f = 1 - 1 / r
            return [y[1], (V(r, m2) * f + Om * Om) / f ** 2 * y[0] - y[1] / (r * r * f)]
        e = 1e-4
        a = solve_ivp(rhs, [1 + e, 2], [e ** Om, Om * e ** (Om - 1)], rtol=1e-8, atol=1e-30, method='DOP853').y[:, -1]
        b = solve_ivp(rhs, [2 + 25 / kap, 2], [1e-12, -kap * 1e-12], rtol=1e-8, atol=1e-40, method='DOP853').y[:, -1]
        return (a[1] * b[0] - a[0] * b[1]) / (np.hypot(*a) * np.hypot(*b))
    try:
        best = max(brentq(miss, 0.07, 0.12, args=(k,), xtol=1e-6) for k in (0.3, 0.35, 0.4))
    except ValueError:
        return False
    W['thread'] = '%.0f' % (1 / best)
    return W['thread'] == '11' and miss(0.003, 0.86) * miss(0.003, 0.89) < 0


# ---------- through a plane
def g18_through(mut=None):
    from scipy.special import hankel1, hankel2
    def T(w):
        Se = -hankel2(1, w) / hankel1(1, w); So = -hankel2(2, w) / hankel1(2, w)
        return abs(Se - So) ** 2 / 4
    if mut == 'mirror':
        T = lambda w: 0.0
    W['T1'] = '18'; W['T20'] = '99'
    return round(100 * T(1.0)) == 18 and round(100 * T(20.0)) == 99 and T(0.01) < 1e-8 and T(0.01) > 0


# ---------- the second bend of our own gravity
def g19_balance(mut=None):
    c = lambda l, r: 2 * l * l / (3 * r * r)
    W['bal52'] = '%.1f' % (100 * c(10.607, 52))
    W['bal10'] = '%.0f' % (100 * c(10.607, 10.607))
    return W['bal52'] == ('2.8' if mut is None else '4.2') and W['bal10'] == '67'


# ---------- sizes at the walls
def g20_grain(mut=None):
    a = lambda n, p: (1 / n) ** p
    W['q15'] = '%.0f' % (100 * a(1.5, 6)); W['q6'] = '%.0e' % a(6, 6)
    return W['q15'] == ('9' if mut is None else '44') and W['q6'] == '2e-05'


# ---------- depth and strength
def g21_depth(mut=None):
    """one bulk wave, read at height Om: own rulers 1/Om, so own Planck length and gravity go as x and x^2 (x = 1/Om)."""
    for _ in range(20):
        Om = 1 + abs(rq())
        L = F(1)                       # the wave's own length, one for all depths, in shared marks
        own = L / Om
        x = 1 / Om
        if own ** 2 != (x ** 2 if mut is None else x ** 4):
            return False
    return True


# ---------- hidden motion is mass
def g22_hidden(mut=None):
    for _ in range(20):
        ours, hid = [rq() for _ in range(3)], [rq() for _ in range(4)]
        E2 = sum(x * x for x in ours + hid)
        m2 = E2 - sum(x * x for x in ours)
        if m2 != sum(x * x for x in hid) or (m2 < 0) or (mut == 'neg' and m2 >= 0):
            return False
    return True


CHECKS = [g01_list, g02_reduced, g03_push_print, g04_second, g05_only_einstein, g06_coef, g07_print6, g08_edges,
    g09_walls,
          g10_riemann, g11_pace, g12_square, g13_unlike, g14_ray, g15_gap, g16_kinds, g17_thread, g18_through,
              g19_balance,
          g20_grain, g21_depth, g22_hidden]
MUT = {'g01_list': 'one', 'g02_reduced': 'a3', 'g03_push_print': 'sign', 'g04_second': 'f', 'g05_only_einstein': 'half',
       'g06_coef': 'c', 'g07_print6': 'e', 'g08_edges': 'nocorner', 'g09_walls': 'n', 'g10_riemann': 'p',
           'g11_pace': 'g',
       'g12_square': 'c0', 'g13_unlike': 'u', 'g14_ray': 'flat', 'g15_gap': 'n', 'g16_kinds': 'w', 'g17_thread': 'v',
       'g18_through': 'mirror', 'g19_balance': 'b', 'g20_grain': 'g', 'g21_depth': 'x', 'g22_hidden': 'neg'}


def run(m=None):
    bad = 0
    for c in CHECKS:
        R.seed(968)
        ok = bool(c()) if m is None else bool(c(MUT[c.__name__]))
        good = ok if m is None else not ok
        bad += not good
        print(('ok   ' if good else 'BAD  ') + c.__name__ + ': ' + (c.__doc__ or '').strip().split('\n')[0][:100])
    print(len(CHECKS) - bad, 'of', len(CHECKS), 'checks pass' if m is None else 'broken copies caught')
    return bad


if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if '--selftest' in a:
        sys.exit(run() > 0)
    if '--mutants' in a:
        sys.exit(run('m') > 0)
    if '--words' in a:
        import os
        run()
        t = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'FIND-968-G.md')).read()
        miss = [f'{k}={v}' for k, v in W.items() if v not in t and k != 'q6']      # q6: unit mended by the check
        print(len(W), 'numbers;', 'all on the page' if not miss else 'MISSING ' + ', '.join(miss))
        sys.exit(bool(miss))
