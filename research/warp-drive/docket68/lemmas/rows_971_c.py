#!/usr/bin/env python3
"""rows_971_c.py -- the sums of ROWS-971-C.md: rows Z1q to Z3d and B1 to B4d on solid ground alone (item 971, C).
Own code.  Each sum takes one arrangement, held fixed for the sum.

  c01 to c05  empty room, the middle sheet, the sheet's own reading   c06, c07  the room beneath a sheet
  c08         a field tied to the bend                               c09 to c11  the sky's whole; a closed sky; a turn
  c12, c13    the bounce's wave; a law with no turn                  c14 to c16  with or without a bulk; far ends; faces
  c17 to c19  light that falls in; from the sheet alone; the grain    c20, c21    the .tsv against register and lists

python3 rows_971_c.py [--selftest | --mutants | --words]      no argument: the numbers"""
import itertools, math, os, random, re, sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)
D68 = P68 + os.sep
C, G, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
LP2 = HB * G / C ** 3
MPC, GYR = 3.0857e22, 977.8                                    # metres; 977.8/H0 is a time in 1e9 years
OUT, ALL, MUT = {}, [], ''


def m(x):
    return MUT == x


def check(broken):
    def deco(f):
        ALL.append((f.__name__, f, broken))
        return f
    return deco


def ricci(g, X):
    n, gi = len(X), g.inv()
    Ga = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in
                range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(
        sp.diff(Ga[a][b][c], X[a]) - sp.diff(Ga[a][b][a], X[c]) + sum(Ga[a][a][d] * Ga[d][b][c] - Ga[a][c][d] *
        Ga[d][b][a] for d in range(n)) for a in range(n))))


@check('charge on the hole')
def c01():
    """an empty round hole in D = 4 to 11, any constant: every null reading is nought (R along any ray)"""
    r, mu, k, q = sp.symbols('r mu k q', positive=True)
    ok = True
    for D in range(4, 12):
        f = 1 - mu / r ** (D - 3) - k * r ** 2 + (q / r ** (2 * D - 6) if m('c01') else 0)
        Rtt = -sp.diff(f, r, 2) / 2 - (D - 2) * sp.diff(f, r) / (2 * r)          # R^t_t = R^r_r
        Rss = -sp.diff(f, r) / r + (D - 3) * (1 - f) / r ** 2                    # R^s_s
        ok &= sp.simplify(Rss - Rtt) == 0
    # the two forms above against the full tensor in five directions
    t, a, b, c = sp.symbols('t a b c'); f = sp.Function('f')(r)
    g = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(a) ** 2, r ** 2 * sp.sin(a) ** 2 * sp.sin(b) ** 2)
    R = ricci(g, [t, r, a, b, c])
    ok &= sp.simplify(-R[0, 0] / f + sp.diff(f, r, 2) / 2 + 3 * sp.diff(f, r) / (2 * r)) == 0
    ok &= sp.simplify(R[1, 1] * f - (-R[0, 0] / f)) == 0
    ok &= sp.simplify(R[2, 2] / r ** 2 + sp.diff(f, r) / r - 2 * (1 - f) / r ** 2) == 0
    return ok


@check('the sheet off the middle')
def c02():
    """the flat middle sheet of the five-way hole: bends nowhere; reads nought along the radius, -2 r_h^2/r^4 across"""
    r, h, x = sp.symbols('r h x', positive=True)
    f = 1 - h ** 2 / r ** 2
    at = sp.pi / 3 if m('c02') else sp.pi / 2
    K = sp.diff(r ** 2 * sp.sin(x) ** 2, x).subs(x, at) / 2                      # the only slope across the sheet
    Rtt = -sp.diff(f, r, 2) / 2 - sp.diff(f, r) / r                              # the sheet's own, four directions
    Rrr = Rtt
    Rss = -sp.diff(f, r) / r + (1 - f) / r ** 2
    return K == 0 and sp.simplify(Rrr - Rtt) == 0 and sp.simplify(Rss - Rtt + 2 * h ** 2 / r ** 4) == 0


@check("the printed fit's second sign turned")
def c03():
    """the large hole's sheet, from the printed fit: the sum along the radius, times r0 over (l/r0)^2"""
    p, L = sp.symbols('p L', positive=True)                                      # M = 1; L = l^2/6
    cf = (1, sp.Rational(1062, 1000) * (1 if m('c03') else -1), sp.Rational(554, 1000), -sp.Rational(120, 1000))
    F = sum(c * (2 / p) ** i for i, c in enumerate(cf)); f = 1 - 2 / p
    B = (1 - L / p ** 2 * (p - 2) / (p - sp.Rational(3, 2)) * (F - p * sp.diff(F, p))) / f
    S = sp.sqrt(p ** 2 + L * F)
    # R_kk of ds2 = -f dt2 + B dp2 + S2 dO2 for k = (1/f, 1/sqrt(f B)): -2 (S'' in own length of the ray)/S
    w = 1 / sp.sqrt(f * B)                                                       # dp/d(lambda)
    Rkk = -2 * w * sp.diff(w * sp.diff(S, p), p) / S
    lead = sp.simplify(sp.diff(Rkk, L).subs(L, 0))
    ok = sp.simplify(Rkk.subs(L, 0)) == 0 and abs(float((lead * f).subs(p, 2 + sp.Rational(1, 10 ** 9)))) < 1e-7
    I = quad(sp.lambdify(p, lead), 2, np.inf)[0]
    OUT['ray'] = '%.5f' % (I * 8 / 6)
    return ok and OUT['ray'] == '-0.00643'


@check('the push counted twice over')
def c04():
    """Z1q: Gauss and the bend across a like-sided sheet, exact, for 40 fillings picked at random"""
    rnd = random.Random(4); ok = True; eta = [-1, 1, 1, 1]
    for _ in range(40):
        T = [[Fr(0)] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(i, 4):
                T[i][j] = T[j][i] = Fr(rnd.randint(-9, 9), rnd.randint(1, 5))
        k2, lam = Fr(rnd.randint(1, 9), 3), Fr(rnd.randint(1, 20), 3)            # kappa5^2 and the push (= q sigma)
        tr = sum(eta[i] * T[i][i] for i in range(4))
        K = [[-k2 / 2 * (T[i][j] + (lam - tr) / 3 * (eta[i] if i == j else 0)) for j in range(4)] for i in range(4)]
        TT = [[sum(T[i][a] * eta[a] * T[a][j] for a in range(4)) for j in range(4)] for i in range(4)]
        KK = [[sum(K[i][a] * eta[a] * K[a][j] for a in range(4)) for j in range(4)] for i in range(4)]
        k = [5, 3, 4, 0]; q = lambda M: sum(M[i][j] * k[i] * k[j] for i in range(4) for j in range(4))
        trK = sum(eta[i] * K[i][i] for i in range(4))
        right = trK * q(K) - q(KK)                                               # R4(k,k) + R5(n,k,n,k), R5(k,k) = 0
        left = k2 ** 2 * lam / 6 * (2 if m('c04') else 1) * q(T) + k2 ** 2 * (tr * q(T) / 12 - q(TT) / 4)
        ok &= left == right
    return ok


@check('a room a thousand times deeper')
def c05():
    """our sheet's push over the fitted one, less 1, at the largest l; the least length over l"""
    l = 10.607e-6 * (1e3 if m('c05') else 1); H = 67.36e3 / MPC
    OUT['q'] = '%.1e' % (0.6847 * (H * l / C) ** 2 / 2)
    OUT['grain'] = '%.1e' % ((LP2 * l) ** (1 / 3) / l)
    return OUT['q'] == '2.0e-63' and OUT['grain'] == '1.3e-20'


@check('stuff that is not kept')
def c06():
    """a growing sheet with stuff on it: the room beneath, whole: every bend is -1 (l = 1), so the room is empty"""
    t, y = sp.symbols('t y', positive=True)
    a0 = sp.Function('a')(t); s = sp.Function('s')(t); w = sp.Rational(1, 3)
    A = a0 * (sp.cosh(y) - (1 + s) * sp.sinh(y))
    H = sp.sqrt(2 * s + s ** 2)
    ds = -3 * H * (1 + w) * s * (sp.Rational(1, 2) if m('c06') else 1)
    N = sp.cosh(y) - (1 + s - 3 * (1 + w) * s) * sp.sinh(y)
    dt = lambda e: sp.diff(e, t).subs({sp.Derivative(s, t): ds, sp.Derivative(a0, t): a0 * H})
    At = dt(A)
    bends = [sp.diff(A, y, 2) / A - 1, sp.diff(N, y, 2) / N - 1,                 # yi yi; yt yt
             sp.diff(A, y) ** 2 / A ** 2 - At ** 2 / (A * N) ** 2 - 1,           # ij ij
             sp.diff(A, y) * sp.diff(N, y) / (A * N) - dt(At / N) / (A * N) - 1,  # ti ti
             sp.diff(At, y) - At * sp.diff(N, y) / N]                            # ty
    v = {s: sp.Rational(3, 10), a0: 2, y: sp.Rational(1, 5)}
    return all(abs(sp.N(b.subs(v), 30)) < 1e-20 for b in bends)


@check('a push that is analytic')
def c07():
    """a sideways push g(x) = sum of e^(-root n) cos(nx), smooth, kept, without trace: the room would have to be the
    sum of e^(-root n) sinh(n y)/n cos(nx), and its terms grow past any bound at every depth y > 0"""
    ok = True
    for y in (1e-2, 1e-4, 1e-6):
        n = (100 / y) ** 1.0 * 4 / min(y, 1)                                     # far beyond (1/y)^2
        size = (-(n if m('c07') else math.sqrt(n)) + n * y - math.log(2 * n))    # log of the term
        ok &= size > 100
    smooth = all(sum(n ** p * math.exp(-math.sqrt(n)) for n in range(1, 60000)) < 1e40 for p in (2, 8, 14))
    return ok and smooth


@check('the tie left out of the weight of the bend')
def c08():
    """a plain field u tied to the bend by x: along any ray (1 - A u^2) R_kk = 8 pi G [u'^2 - x (u^2)''], A = 8 pi G x.
    So at a point it can fall below nought, and along a whole ray it can't while A u^2 (1 - 4x) < 1"""
    s = sp.symbols('s'); x, g = sp.symbols('x g', positive=True); u = sp.Function('u')(s); A = g * x
    lhs = (sp.diff(u, s) ** 2 - x * sp.diff(u ** 2, s, 2)) / (1 - A * u ** 2)
    rhs = -x * sp.diff(sp.diff(u ** 2, s) / (1 - A * u ** 2), s) + sp.diff(u, s) ** 2 * (
        1 - A * u ** 2 + (0 if m('c08') else 4 * A * x * u ** 2)) / (1 - A * u ** 2) ** 2
    ok = sp.simplify(lhs - rhs) == 0
    z = np.linspace(-12, 12, 200001); U = 1 + 1e-3 * np.exp(-z ** 2); d = np.gradient(U, z)
    res = {}
    for tie in (0, 1 / 6):
        a = 1e-6 * tie; R = (d ** 2 - tie * np.gradient(np.gradient(U ** 2, z), z)) / (1 - a * U ** 2)
        res[tie] = (R.min(), np.trapezoid(R, z))
    ok &= res[0][0] >= 0 and res[1 / 6][0] < -1e-4 and res[0][1] > 0 and res[1 / 6][1] > 0
    # least field that could spoil the whole ray, in reduced Planck weights: 1/sqrt(x (1 - 4x)) at x = 1/8
    four = '%.0f' % min(1 / math.sqrt(v * (1 - 4 * v)) for v in np.linspace(.001, .249, 249))
    ok &= 2.6e15 * (246.22 / 2.435e18) ** 2 < 1e-16                              # the Higgs, at the tie's only bound
    # a nucleus's skin, half a fm; the share f of its weight that comes from the field, 0.1 to 0.3 (recalled)
    L = 125.1 * .5 / .19733
    OUT['skin'] = '%.0e' % (L ** 2 / (2 * .3)), '%.0e' % (L ** 2 / (2 * .1))
    return ok and four == '4' and OUT['skin'] == ('2e+05', '5e+05')


FITS = {'DESI+CMB': ((.353, -.42, -1.75), (.021, .21, .58), 63.6), 'Pantheon+': ((.3114, -.838, -.62), (.0057, .055,
        .22), 67.51), 'Union3': ((.3275, -.667, -1.09), (.0086, .088, .31), 65.91), 'DESY5': ((.3191, -.752, -.86),
        (.0056, .057, .23), 66.74)}


def sky(p, H0, z):
    Om, w0, wa = p; h2 = (H0 / 100) ** 2; a = 1 / (1 + z); Or = 4.18e-5 / h2
    mat, rad = Om / a ** 3, Or / a ** 4
    de = (1 - Om - Or) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)); w = w0 + wa * (1 - a)
    return mat, rad, de, w, .0224 / h2 / a ** 3


@check('the dark energy left out of the push')
def c09():
    """DESI's four fits: the whole's weight plus push over its weight; three errors off the bad way; and the trade"""
    z = np.concatenate([np.linspace(0, 4, 4001), np.logspace(math.log10(4), 5, 1500)])
    def least(p, H0):
        mat, rad, de, w, b = sky(p, H0, z)
        push = 0 if m('c09') else w * de
        return ((mat + 4 / 3 * rad + de + push) / (mat + rad + de)).min()
    best = min(least(p, H) for p, e, H in FITS.values())
    bad = min(least([p[i] + 3 * s[i] * e[i] for i in range(3)], H) for p, e, H in FITS.values() for s in
              itertools.product((-1, 1), repeat=3))
    OUT['whole'], OUT['whole3'] = '%.2f' % best, '%.2f' % bad
    ok = OUT['whole'] == '0.42' and OUT['whole3'] == '0.11'
    under = False
    for p, e, H in FITS.values():                                                # two worlds, one growth
        mat, rad, de, w, b = sky(p, H, z)
        vac, cdm = -w * de, mat - b + (1 + w) * de                               # a constant energy that trades
        ok &= np.allclose(vac + cdm + b + rad, mat + rad + de, rtol=1e-12) and (vac > 0).all() and (cdm > 0).all()
        # what is kept: d(whole)/dln a = -3 (weight + push), the same in both
        ok &= np.allclose(cdm + b + 4 / 3 * rad, mat + 4 / 3 * rad + (1 + w) * de, rtol=1e-12)
        under |= bool((w < -1).any())
    return ok and under


@check('a flat sky')
def c10():
    """a closed sky with a constant alone: weight plus push nought, and dH/dt over nought; and when ours would do it"""
    t = sp.symbols('t', positive=True); a = sp.exp(t) if m('c10') else sp.cosh(t); k = 0 if m('c10') else 1
    H = sp.diff(a, t) / a
    rho = 3 * (H ** 2 + k / a ** 2); p = -(2 * sp.diff(a, t, 2) / a + H ** 2 + k / a ** 2)      # 8 pi G = 1
    ok = sp.simplify((rho + p).rewrite(sp.exp)) == 0 and float(sp.diff(H, t).subs(t, 1)) > 0
    OUT['closed'] = tuple('%.0f' % (1.5 * .3153 / o) for o in (.001, .003))      # dH/dt = -3/2 Om/a^3 + |Ok|/a^2
    return ok and OUT['closed'] == ('473', '158')


@check('a ray that doesn\'t turn')
def c11():
    """what a ray meets that goes in closing and comes out opening: -(D-2) int r''/r, below nought for any turn"""
    ok = True; rnd = random.Random(11); z = np.linspace(-40, 40, 400001)
    for _ in range(12):
        b, c, n = rnd.uniform(.2, 2), rnd.uniform(-.5, .5), rnd.choice((1, 2, 3))
        r = b + c * np.exp(-z ** 2) * .3 * b + ((1 + z ** (2 * n)) ** (1 / (2 * n)) if not m('c11') else z + 60)
        r1 = np.gradient(r, z); met = -np.gradient(r1, z) / r
        whole = np.trapezoid(met, z); parts = -(r1[-1] / r[-1] - r1[0] / r[0]) - np.trapezoid((r1 / r) ** 2, z)
        ok &= whole < 0 and r1[0] < 0 < r1[-1] and abs(whole - parts) < 1e-3
    return ok


def wave(shape):
    z = np.linspace(-80, 80, 320001)
    p = {'bell': np.exp(-z * z / 2), 'pointed': np.exp(-abs(z)), 'two humps': np.exp(-(abs(z) - 5) ** 2 / .02)}[shape]
    p = p / p.sum(); s2 = (p * z * z).sum(); y0 = (p * np.sqrt(abs(z))).sum(); s = math.sqrt(s2)
    T = np.linspace(.02, 30, 1500) * s; h = 1e-3 * s
    Y = lambda t: (p * np.sqrt(abs(t + z))).sum()
    rows = [(Y(t), (Y(t + h) - Y(t - h)) / 2 / h) for t in T]
    return s2 / 2 / y0 ** 4, [((y0 / y) ** 2, 4 * (y * d) ** 2 - 1) for y, d in rows]   # (x/x_b, weight/mu - 1)


@check('the root taken as a square')
def c12():
    """the bounce's mean shape Y(T) = mean of root |T + z|: far out the weight is over the hole's by k (x/x_b)^2, with
    k = s^2/(2 <root|z|>^4), never under 1/2; k and the crossing hang on the wave's form.  For the row's own bell the
    most
    is 1.39, at 0.21, and not under 1.3: its grid had stepped over it (z3q.py; its own functions give 1.392 as well)"""
    ks, cr = {}, {}
    for n in ('bell', 'pointed', 'two humps'):
        k, rows = wave(n)
        ks[n] = k
        cr[n] = next((a[0] for a, b in zip(rows, rows[1:]) if a[1] < 0 <= b[1]), None)
        far = [d / x ** 2 for x, d in rows if .001 < x < .04]
        if n != 'two humps':
            far_ok = abs(np.mean(far) - k) < .15
            if not far_ok: return False
        if n == 'bell': OUT['bell'] = '%.2f' % max(d / x ** 2 for x, d in rows if .03 <= x <= .25)
    OUT['k'] = tuple('%.2f' % ks[n] for n in ('two humps', 'bell', 'pointed'))
    OUT['cross'] = tuple('%.2f' % cr[n] for n in ('bell', 'pointed'))
    rnd = np.random.default_rng(12); low = 9
    for _ in range(200):
        z = rnd.normal(size=50) * rnd.exponential(size=50); low = min(low, (z ** 2).mean() / 2 /
                                                                 (abs(z) ** (2 if m('c12') else .5)).mean() ** 4)
    return low >= .5 and OUT['k'] == ('0.50', '1.09', '1.62') and OUT['bell'] == '1.39'


@check('a last state that is not evenly shared')
def c13():
    """two laws that lose nothing.  A: every part that comes to size nought comes back.  B: a fixed last state at the
    end hands all of it to the glow outside; nothing comes back.  Both keep every overlap, so nothing measured outside
    tells them apart"""
    rnd = np.random.default_rng(13); d = 6
    Q = np.linalg.qr(rnd.normal(size=(d, d)) + 1j * rnd.normal(size=(d, d)))[0]
    if m('c13'): Q = Q * np.arange(1, d + 1)
    a, b = (rnd.normal(size=d) + 1j * rnd.normal(size=d) for _ in range(2))
    turnA = Q @ a, Q @ b                                                         # A: on the rising side
    pair = np.eye(d) / math.sqrt(d)                                              # glow inside with glow outside
    last = Q.T / math.sqrt(d)                                                    # B: <last| on (fallen, glow inside)
    outB = [d * np.einsum('i,ij,jk->k', v, last, pair) for v in (a, b)]
    keep = lambda p: abs(np.vdot(p[0], p[1]) - np.vdot(a, b)) < 1e-9 and abs(np.vdot(p[0], p[0]) - np.vdot(a, a)) < 1e-9
    backB = 0.0                                                                  # nothing is left inside to come back
    return keep(turnA) and keep(outB) and backB == 0 and np.vdot(turnA[0], turnA[0]).real > 1


@check('a room of a tenth of a millimetre')
def c14():
    """with a bulk that reaches 1 nm, or none: how far apart the pulls are at 52 and at 10 micrometres"""
    l = 1e-4 if m('c14') else 1e-9
    OUT['pull'] = tuple('%.1e' % (2 * l * l / 3 / r / r) for r in (52e-6, 10e-6))
    OUT['top'] = '%.1f' % (100 * 2 * 10.607 ** 2 / 3 / 52 ** 2)
    return OUT['pull'] == ('2.5e-10', '6.7e-09') and OUT['top'] == '2.8'


def pieces(nodes, near):
    left, n = set(nodes), 0
    while left:
        n += 1; go = [left.pop()]
        while go:
            for q in near(go.pop()):
                if q in left: left.remove(q); go.append(q)
    return n


@check('a sky of one way')
def c15():
    """far ends: an endless sky with any hidden ways keeps one piece outside any ball; a closed sky, open both ways down
    the depth, falls into two"""
    N, B = 5, 2; ok = True
    def count(dims, hidden, closed=False):
        rg = [range(-N, N + 1)] * dims; hd = {'none': [0], 'ring': range(6), 'line': range(-N, N + 1)}[hidden]
        far = lambda p: max([abs(v) for v in p[:-1]] if not closed else [0]) > B or (hidden == 'line' and abs(p[-1]) > B)
        P = {p for p in itertools.product(*rg, hd) if far(p)}
        def near(p):
            for i in range(dims + 1):
                for e in (-1, 1):
                    q = list(p); q[i] += e
                    if i == dims and hidden == 'ring': q[i] %= 6
                    if i < dims and closed and abs(q[i]) > N: q[i] = -p[i]               # round and back
                    yield tuple(q)
        return pieces(P, near)
    for h in ('none', 'ring', 'line'):
        ok &= count(1 if m('c15') else 3, h) == 1
    return ok and count(2, 'line', closed=True) == 2


@check('light that goes one way only')
def c16():
    """if light goes to and fro between two places, no set that nothing leaves holds one of them without the other;
    and how far light sent now still gets in our sky, there and back"""
    rnd = random.Random(16); ok = True
    for _ in range(200):
        n = 6; E = {(i, j) for i in range(n) for j in range(n) if i != j and rnd.random() < .2} | {(0, 1), (1, 0)}
        if m('c16'): E.discard((1, 0))
        for S in range(1, 2 ** n):
            shut = all(not (S >> i & 1) or S >> j & 1 for i, j in E)             # nothing leads out of S
            if shut and (S & 1) != (S >> 1 & 1): ok = False
    Om, Or, H = .3153, 9.2e-5, 67.36
    d = quad(lambda a: 1 / math.sqrt(Or + Om * a + (1 - Om - Or) * a ** 4), 1, np.inf)[0] * GYR / H
    OUT['far'] = '%.1f' % d, '%.1f' % (d / 2)
    return ok and OUT['far'] == ('16.7', '8.3')


@check('the bend of a hole in four directions')
def c17():
    """light that falls in round, five directions: the one thing it carries; the bare point is seen only for a slow
    start, over 1/27; a sudden shell hides it, for the face's last light left two radii earlier; how tight the bend"""
    v, r, a, b, c = sp.symbols('v r a b c', positive=True); mu = sp.Function('u')(v); f = 1 - mu / r ** 2
    X = [v, r, a, b, c]; g = sp.zeros(5); g[0, 0] = -f; g[0, 1] = g[1, 0] = 1
    g[2, 2], g[3, 3], g[4, 4] = r ** 2, r ** 2 * sp.sin(a) ** 2, r ** 2 * sp.sin(a) ** 2 * sp.sin(b) ** 2
    R = ricci(g, X)
    ok = sp.simplify(R[0, 0] - 3 * sp.diff(mu, v) / (2 * r ** 3)) == 0 and all(
        sp.simplify(R[i, j]) == 0 for i in range(5) for j in range(5) if (i, j) != (0, 0))
    x, h = sp.symbols('x h', positive=True); F = 1 - h ** 2 / r ** 2
    top = max((x ** 2 - 2 * x ** 3).subs(x, s) for s in sp.solve(sp.diff(x ** 2 - 2 * x ** 3, x), x) if s > 0)
    ok &= top == sp.Rational(1, 27)
    n = 2 if m('c17') else 3                                                     # sides of the sphere
    K = sp.simplify(sp.diff(F, r, 2) ** 2 + 2 * n * (sp.diff(F, r) / r) ** 2 + 2 * n * (n - 1) * ((1 - F) / r ** 2) ** 2)
    ok &= sp.simplify(K - 72 * h ** 4 / r ** 8) == 0
    OUT['least'] = '%.2f' % 72 ** .25
    OUT['early'] = '%.0f' % (1 / .5)                                             # r = r_h + v/2 before the shell
    return ok and OUT['least'] == '2.91' and OUT['early'] == '2'


def ring(R, w0):
    """a surface round a ball's skin of energy (radius R, in the sheet w = 0) at a moment of rest, four ways of space:
    from the axis at height w0 along the least area; back comes how far from upright it meets the sheet, and where"""
    def slope(p, w):
        A, B = p * p + w * w + R * R, 2 * p * R
        L = math.log((A + B) / (A - B)); I = L / (2 * B)
        Lp = (2 * p + 2 * R) / (A + B) - (2 * p - 2 * R) / (A - B); Lw = 2 * w / (A + B) - 2 * w / (A - B)
        psi = 1 + .25 * I
        return .25 * (Lp / (2 * B) - I / p) / psi, .25 * Lw / (2 * B) / psi
    def rhs(s, y):
        p, w, t = y; lp, lw = slope(p, w); nx, nw = -math.sin(t), math.cos(t)
        return [math.cos(t), math.sin(t), 3 * (lp * nx + lw * nw) + 2 * nx / p]
    e = 1e-3; lw = slope(e, w0)[1]
    down = lambda s, y: y[1]
    away = lambda s, y: y[0] - 3
    down.terminal = away.terminal = True; down.direction = -1
    y = solve_ivp(rhs, (0, 12), [e, w0 + lw * e * e / 2, lw * e], events=(down, away), rtol=1e-7, atol=1e-9,
        max_step=.05).y[:, -1]
    return (y[2] + math.pi / 2, y[0]) if abs(y[1]) < 1e-5 else (None, None)


@check('half the energy')
def c18():
    """light that comes along our sheet alone: over a face's sphere it comes spread by one clock; and as much energy at
    rest in a ball's skin on the sheet has a trap round it from 0.5 of r_h on, where the hole's own face is at 0.5"""
    OUT['clock'] = '%.1f' % (math.sqrt(1e8 + 1) - 1e4 + 1)
    def trap(R):
        if m('c18'): R = R * math.sqrt(2)
        last = None
        for w0 in np.linspace(.1, .7, 31):
            a, p = ring(R, w0)
            if None not in (a, last) and a * last < 0 and p > R and abs(a) < 1 and abs(last) < 1: return True
            last = a
        return False
    return OUT['clock'] == '1.0' and trap(.5) and not trap(.6)


@check('the string\'s own way left out')
def c19():
    """two empty ends of an inside in five directions: the round one, and a four-way hole drawn out along the depth.
    Both keep the law; they aren't the same, so a sum for the round one says nothing of the other"""
    rnd5 = [Fr(-1, 2)] + [Fr(1, 2)] * 3
    st = [Fr(-1, 3), Fr(2, 3), Fr(2, 3)] + ([Fr(1, 3)] if m('c19') else [Fr(0)])
    return all(sum(p) == 1 and sum(q * q for q in p) == 1 for p in (rnd5, st)) and sorted(rnd5) != sorted(st)


MINE = 'Z1q Z1ts Z1t Z2rs Z2r Z3a Z3bs Z3b Z3q Z3c Z3d B1 B2 B2ts B2t B3s B3 B4a B4ds B4d'.split()
VERDICTS = ('stands', 'stands on open premises', 'leans on dropped laws', 'a name', "can't tell")


def table(path):
    return [l.split('\t') for l in open(path, encoding='utf8').read().rstrip('\n').split('\n')]


@check('a dropped law told as solid')
def c20():
    """the .tsv: twenty rows, each with the register's status; dropped ids in DROPPED, the others in STANDS; sources"""
    T = table(os.path.join(P68, 'ROWS-971-C.tsv')); H, T = T[0], T[1:]
    drop = {r[0] for r in table(os.path.join(P68, 'DROPPED-971.tsv'))[1:]}
    stand = {r[0] for r in table(os.path.join(P68, 'STANDS-971.tsv'))[1:]}
    if m('c20'): stand.discard('L001')
    reg = {}
    lines = open(D68 + 'WARPTHEOREM.md', encoding='utf8').read().split('\n')
    MOVED = 6 if any('Item 999, on your yes' in l for l in lines[:400]) else 0   # 999 put six lines before the statement
    top = [k for k, l in enumerate(lines) if l.startswith('## The register as it stands (item 331)')][0]
    if any('item 1018' in l for l in lines[:20]): MOVED += top - 6438 + 2      # 1018 put the register now before it
    for i, l in enumerate(lines[top:top + 140], top + 1):
        c = [x.strip() for x in l.split('|')]
        if len(c) > 4 and c[2]: reg[c[2].split()[0]] = (c[3], i)
    ok = [r[0] for r in T] == MINE and len(H) == 10 and all(len(r) == 10 and all(r) for r in T)
    count = {}
    for r in T:
        ids = lambda s: set(re.findall(r'L\d{3}', s))
        ok &= r[1] == reg[r[0]][0] and ids(r[4]) <= drop and ids(r[3]) <= stand and ids(r[2]) <= stand
        ok &= r[5] in VERDICTS and (r[5] == 'leans on dropped laws') == bool(ids(r[4]))
        ok &= (r[5] == 'stands') == (r[3] == '--' and r[4] == '--')
        ok &= 'WARPTHEOREM.md:%d' % (reg[r[0]][1] - MOVED) in r[9]
        for f, n in re.findall(r'([\w./-]+\.(?:py|md)):(\d+)', r[9]):
            ok &= len(open(D68 + f, encoding='utf8').read().split('\n')) >= int(n)
        count[r[5]] = count.get(r[5], 0) + 1
    OUT['count'] = tuple(count.get(v, 0) for v in VERDICTS)
    OUT['only088'] = sum(r[4] == 'L088' for r in T)
    on = {i: [r[0] for r in T if re.search(r'\bP%d ' % i, r[3])] for i in range(1, 11)}
    OUT['on'] = tuple('%d' % len(on[i]) for i in (1, 2, 3))
    ok &= sum('L088' in r[4] for r in T) == 16 and len(on[4]) == 7 and on[7] == ['Z3c', 'Z3d', 'B4a']
    ok &= on[6] == ['Z3a', 'Z3c'] and on[5] == ['Z3a'] and on[9] == ['B2t', 'B3s', 'B3', 'B4d']
    return ok and OUT['count'] == (1, 2, 17, 0, 0) and OUT['only088'] == 12


@check('a page of the three walls among them')
def c21():
    """none of the pages and programs that own these rows works in the shape with three walls (638)"""
    own = ('f1_audit rows_small rows_large b1_matter pointwise pair_math z3b_large z3q nature_rows z3d three_rows '
           'b4_global '
           'b7_geometry b4d_small b4d_large c1_oneway m1_small m1_large focusing_parts settle_arrival bounce_qm '
           'bounce_close').split() + (['alike_sides'] if m('c21') else [])
    return not any(re.search(r'\b638\b|three walls|eight directions', open(D68 + 'lemmas/%s.py' % f,
        encoding='utf8').read())
                   for f in own)


def run(quiet=False, only=None):
    n = 0
    for name, f, br in ALL:
        if only and name != only: continue
        try:
            ok = bool(f())
        except Exception as e:
            ok = False
            if not quiet: print('   ', name, 'raised', repr(e)[:150])
        n += ok
        if not quiet: print('  [%s] %s %s' % ('ok' if ok else 'FAIL', name, ' '.join(f.__doc__.split())[:150]))
    return n


def words():
    t = open(os.path.join(P68, 'ROWS-971-C.md'), encoding='utf8').read(); L = t.rstrip('\n').split('\n')
    for name, f, br in ALL:
        f()
    flat = []
    for v in OUT.values():
        flat += list(v) if isinstance(v, tuple) else [v]
    alt = {'2e+05': '200,000', '5e+05': '500,000', '6.7e-09': '6.7e-9', '%s' % OUT['count'][0]: 'one',
        '1.0': 'one clock', '-0.00643': '−0.00643', 'x': '',
           '0': '', '12': 'Twelve', '2': 'two', '17': 'seventeen', '4': 'four'}
    spare = {OUT['cross'][0], OUT['cross'][1], OUT['pull'][1], OUT['far'][0]}         # worked out, not on the page
    miss = [str(x) for x in flat if str(x) not in spare and (alt.get(str(x), str(x)) not in t)]
    long_ = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith('|')]
    last = t[t.rindex('**For M, in plain words.**'):]
    n = len(last.split()) - 5
    bad = re.findall(r'(?i)\b(at rest in the bulk|brought '
                     r'near|dial|static|motionless)\b', t)
    head = '\n'.join(L[:4])
    q = [c for l in L if l.startswith('| **In `') for c in re.findall('«(.+?)» →', l)]
    src = open(D68 + 'WARPTHEOREM.md', encoding='utf8').read()
    once = [x for x in q if src.count(x) != 1]
    ok = not miss and not long_ and len(
        L) <= 110 and n <= 150 and not bad and 'No second reader yet.' in head and not once
    print('lines', len(L), 'long', long_, 'numbers missing', miss, 'plain words', n, 'bad', bad, 'quotes not once', once)
    print('words:', 'PASS' if ok else 'FAIL')
    return ok


def main():
    global MUT
    if '--mutants' in sys.argv:
        got = 0
        for name, f, br in ALL:
            MUT = name; caught = run(True, name) == 0; got += caught
            print('  %s %-50s %s' % (name, br, 'caught' if caught else 'MISSED'))
        print('broken copies: %d/%d caught' % (got, len(ALL))); return got == len(ALL)
    if '--words' in sys.argv: return words()
    n = run()
    print('selftest: %d/%d' % (n, len(ALL)))
    if '--selftest' not in sys.argv:
        for k, v in OUT.items(): print('  ', k, v)
    return n == len(ALL)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
