#!/usr/bin/env python3
"""check_lit_804.py -- the second reader's own sums on LIT-804.md (item 804).

Computed here: the law for light's speed by depth (Ricci tensor by finite differences, own code), what counts as push,
a hole's own weight, the closed-bulk sum, the two-plane example in print (its equations 2.1, 2.2), two bare planes with
unlike sides, the shared-wave limit, the depth it reaches, the whole-charge rule in two spellings, two Planck constants.
Read (papers): speed limits -3e-15, +7e-16, 2e-15. Recalled: G, c, H0, rock's density, room for dark radiation 3.7e-6.
Assumed: Einstein's law in the bulk; one depth with AdS bend for the sizes.
  python3 check_lit_804.py            the numbers
  python3 check_lit_804.py --selftest one line per check
  python3 check_lit_804.py --mutants  each check with one thing spoilt; all must fail
"""
import math
import sys
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
EPS = mp.mpf(10) ** -12
L = (0.667e-9, 10.607e-6)          # the record's smallest and largest l, m
RH = (8.5e-18, 2.1e-16)            # the hole of the README's energy, m
C, G, H0 = 2.998e8, 6.674e-11, 2.2e-18
ODR = 3.7e-6                       # recalled: most dark radiation today, share of the whole


# ---------- curvature by finite differences, diagonal metric g(x) -> list ----------
def shift(x, i, d):
    y = list(x)
    y[i] += d
    return y


def gamma(g, x):
    n = len(x)
    g0 = g(x)
    dg = []
    for i in range(n):
        up, dn = g(shift(x, i, EPS)), g(shift(x, i, -EPS))
        dg.append([(a - b) / (2 * EPS) for a, b in zip(up, dn)])
    G3 = [[[mp.mpf(0)] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                s = mp.mpf(0)
                if a == c:
                    s += dg[b][a]
                if a == b:
                    s += dg[c][a]
                if b == c:
                    s -= dg[a][b]
                G3[a][b][c] = s / (2 * g0[a])
    return G3


def ricci_mixed(g, x, i):
    """R^i_i (no sum)."""
    n = len(x)
    G0 = gamma(g, x)
    up = [gamma(g, shift(x, a, EPS)) for a in range(n)]
    dn = [gamma(g, shift(x, a, -EPS)) for a in range(n)]
    r = mp.mpf(0)
    for a in range(n):
        r += (up[a][a][i][i] - dn[a][a][i][i]) / (2 * EPS)
        r -= (up[i][a][i][a] - dn[i][a][i][a]) / (2 * EPS)
        for b in range(n):
            r += G0[a][a][b] * G0[b][i][i] - G0[a][i][b] * G0[b][i][a]
    return r / g(x)[i]


def box(g, f, x):
    n = len(x)

    def flux(y, i):
        gg = g(y)
        sq = mp.sqrt(abs(mp.fprod(gg)))
        return sq / gg[i] * (f(shift(y, i, EPS)) - f(shift(y, i, -EPS))) / (2 * EPS)
    s = sum((flux(shift(x, i, EPS), i) - flux(shift(x, i, -EPS), i)) / (2 * EPS) for i in range(n))
    return s / mp.sqrt(abs(mp.fprod(g(x))))


def bulk(D, k=0):
    """still bulk: -N^2 dt^2 + sum a_i^2 dx_i^2 (3-space of curvature k) + hidden; functions of the hidden places."""
    def fn(y, seed):
        return mp.fsum(mp.mpf((seed * (j + 2)) % 7 - 3) / 10 * y[j] + mp.mpf((seed + j) % 5 - 2) / 9 * y[j] ** 2
                       for j in range(len(y))) + mp.mpf(seed) / 20 * mp.sin(y[0] * y[-1])

    def g(x):
        y = x[4:]
        conf = (1 + mp.mpf(k) / 4 * (x[1] ** 2 + x[2] ** 2 + x[3] ** 2)) ** -2
        if k:
            A = [fn(y, 3)] * 3
        else:
            A = [fn(y, 3), fn(y, 5), fn(y, 6)]
        return [-mp.exp(2 * fn(y, 2))] + [conf * mp.exp(2 * a) for a in A] \
            + [mp.exp(2 * fn(y, 8 + j)) for j in range(D - 4)]

    def lnc(i):
        def f(x):
            y = x[4:]
            return fn(y, 2) - fn(y, 3 if k else (3, 5, 6)[i - 1])
        return f
    return g, lnc, (lambda x: mp.exp(-2 * fn(x[4:], 3)))


def l1(m):
    """R^i_i - R^t_t = box ln c_i (+ 2k/a^2): worst miss over D = 5, 6, 8 and all three directions."""
    worst = 0
    for D, k in ((5, 0), (6, 0), (8, 0), (5, 1), (8, 1)):
        g, lnc, ia2 = bulk(D, k)
        x = [mp.mpf(0), mp.mpf('.2'), mp.mpf('.1'), mp.mpf('.3')] + [mp.mpf(j + 3) / 10 for j in range(D - 4)]
        rt = ricci_mixed(g, x, 0)
        for i in ((1, 2, 3) if D < 8 else (1,)):
            left = ricci_mixed(g, x, i) - rt
            right = box(g, lnc(i), x) * (-1 if m else 1) + (2 * k * ia2(x) if k else 0)
            worst = max(worst, abs(left - right))
    return worst, worst < mp.mpf(10) ** -15


def rho_plus_p(legs, electric):
    """field with two legs, each 'x','y','z' (plane) or 'h' (hidden) ; electric: legs ('t', leg). Unit strength."""
    F = {}
    names = ['t', 'x', 'y', 'z', 'h', 'H']
    eta = {'t': -1, 'x': 1, 'y': 1, 'z': 1, 'h': 1, 'H': 1}
    a, b = ('t', legs[0]) if electric else legs
    F[(a, b)], F[(b, a)] = 1, -1
    f2 = sum(v * v * eta[p] * eta[q] for (p, q), v in F.items())

    def T(i):
        return sum(F.get((i, q), 0) ** 2 * eta[q] for q in names) - eta[i] * f2 / 4
    return tuple(T('t') + T(i) for i in 'xyz')


def l2(m):
    """which lines count: rho + p along x, y, z."""
    got = {'lines along z': rho_plus_p('xy', False), 'one leg off the plane': rho_plus_p('xh', False),
           'both legs hidden': rho_plus_p('hH', False), 'electric, into the depth': rho_plus_p('h', True)}
    want = {'lines along z': (1, 1, 0), 'one leg off the plane': (1, 0, 0),
            'both legs hidden': (0, 0, 0) if not m else (1, 1, 1), 'electric, into the depth': (1, 1, 1)}
    return got, got == want


def l3(m):
    """weight only (black plane), any D: box ln c = 0, yet c differs; the flux of ln c is (pull at the face) x area."""
    r, mu, l = sp.symbols('r mu l', positive=True)
    ok = True
    for D in (5, 8):
        h = r ** 2 / l ** 2 - mu / r ** (D - 3)
        S = sp.simplify(r ** (D - 2) * h * sp.diff(sp.log(h / r ** 2) / 2, r))
        rh = (mu * l ** 2) ** sp.Rational(1, D - 1)
        kA = sp.simplify(sp.diff(h, r).subs(r, rh) / (2 if not m else 1) * rh ** (D - 2))
        ok &= sp.simplify(sp.diff(S, r)) == 0 and sp.simplify(S - kA) == 0 and sp.simplify(sp.diff(h / r ** 2, r)) != 0
    return 'flux of ln c out of a face = kappa_s x area', bool(ok)


def printed_example(delta=1e-4, rm=0.3):
    """the two-plane example in print (l = kappa = 1, r+ = 1, w+ = -1): rho, p of the inner plane and the closed sum."""
    mu, Q2 = 3 * delta, 2 * delta
    h = lambda r: r * r - mu / r ** 2 + Q2 / r ** 4
    dh = lambda r: 2 * r + 2 * mu / r ** 3 - 4 * Q2 / r ** 5
    S = lambda r: r ** 3 * h(r) * (dh(r) / h(r) / 2 - 1 / r)
    sq = math.sqrt(h(rm))
    rho = -(3 / 2) * 2 * (2 / rm) * sq                 # kept side is r > rm; mirror
    p = ((3 / 2) * 2 * dh(rm) / h(rm) * sq - 2 * rho) / 3
    w = p / rho
    print_ok = abs(3 * (1 + w * rho ** 2 / 36) * rm ** 4 - mu) < 1e-12 \
        and abs(2 * (1 + (1 + 3 * w) * rho ** 2 / 72) * rm ** 6 - Q2) < 1e-12
    n = 20000
    db = sum(6 * Q2 / r ** 6 * r ** 3 for r in (rm + (i + .5) * (1 - rm) / n for i in range(n))) * (1 - rm) / n
    plane = (rho + p) * sq * rm ** 3 / 2
    return dict(rho=rho, p=p, w=w, print_ok=print_ok, S1=S(1.0), bulk=db, plane=plane, sum=db + plane,
                c_ratio=math.sqrt(h(rm)) / rm / math.sqrt(h(1.0)))


def l4(m):
    """its inner plane has rho < 0 and rho + p < 0; all rho + p in the closed still bulk add up to nought."""
    e, e2 = printed_example(), printed_example(0.3, 0.2)
    ok = e2['print_ok'] and e2['rho'] + e2['p'] < 0 and abs(e2['sum']) < 1e-6 * e2['bulk'] and \
        e['print_ok'] and abs(e['S1']) < 1e-12 and abs(e['sum']) < 1e-6 * e['bulk'] and \
        ((e['rho'] + e['p'] < 0) if not m else (e['rho'] + e['p'] > 0))
    return e, ok


def l5(m):
    """two bare planes, unlike sides (own l on each side), a black plane below: both bare, light unlike; who pays."""
    l1_, l2_, l3_, mu1, rA, rB, rC = 1.0, 1.3, 1.7, 1.0, 1.6, 2.4, 3.5

    def step(mu, l, tau, l_new, r):
        # match N at r, and the flux of ln c (bare plane): mu' tau' = mu tau
        N2, q = tau ** 2 * (r * r / l ** 2 - mu / r ** 2), mu * tau
        a, b, c = r * r / l_new ** 2, -q / r ** 2, -N2
        t = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
        return q / t, t

    mu2, t2 = step(mu1, l1_, 1.0, l2_, rA)
    mu3, t3 = step(mu2, l2_, t2, l3_, rB)
    f = lambda r, mu, l: r * r / l ** 2 - mu / r ** 2
    df = lambda r, mu, l: 2 * r / l ** 2 + 2 * mu / r ** 3

    def plane(r, a, b):
        (ma, la), (mb, lb) = a, b
        ja = (math.sqrt(f(r, mb, lb)) - math.sqrt(f(r, ma, la))) / r
        jn = df(r, mb, lb) / 2 / math.sqrt(f(r, mb, lb)) - df(r, ma, la) / 2 / math.sqrt(f(r, ma, la))
        rho = -3 * ja
        return rho, jn - ja                            # push outward; kappa^2 (rho + p)
    A, B = plane(rA, (mu1, l1_), (mu2, l2_)), plane(rB, (mu2, l2_), (mu3, l3_))
    cA = math.sqrt(f(rA, mu1, l1_)) / rA
    cB = t2 * math.sqrt(f(rB, mu2, l2_)) / rB
    # closed off by a mirror plane at rC
    end = -2 * (df(rC, mu3, l3_) / 2 / math.sqrt(f(rC, mu3, l3_)) - math.sqrt(f(rC, mu3, l3_)) / rC)
    ok = abs(A[1]) < 1e-12 and abs(B[1]) < 1e-12 and A[0] > 0 and B[0] > 0 and \
        (abs(cB / cA - 1) > 0.05 if not m else abs(cB / cA - 1) < 1e-9) and end < 0
    return dict(rho_plus_p=(A[1], B[1]), push=(A[0], B[0]), light_B_over_A=cB / cA, closing_plane=end), ok


def l6(m):
    """no weight, no charge below: constants and pushes unlike on the two sides, still one light for all planes."""
    mu = 0.0 if not m else 1e-3
    t, cs = 1.0, []
    for r, l, ln in ((1.6, 1.0, 1.3), (2.4, 1.3, 1.7), (3.0, 1.7, 0.9)):
        cs.append(t * math.sqrt(r * r / l ** 2 - mu / r ** 2) / r)
        t = t * math.sqrt(r * r / l ** 2 - mu / r ** 2) / math.sqrt(r * r / ln ** 2 - mu / r ** 2)
    return cs, max(cs) - min(cs) < 1e-12


def l7(m):
    """two metrics: long wave runs at the mean of the squares; short waves each at its own light speed."""
    kap, c2 = 0.25, 0.5

    def speeds(k, lam=1.0):
        a, b = k * k + lam, k * k * c2 * c2 + lam / kap
        d = math.sqrt((a - b) ** 2 + 4 * lam * lam / kap)
        return sorted(math.sqrt(w) / k for w in ((a + b - d) / 2, (a + b + d) / 2))
    v = math.sqrt((1 + c2 ** 2 * kap) / (1 + kap)) if not m else (1 + c2 * kap) / (1 + kap)
    long_, short = speeds(1e-3)[0], speeds(1e4)
    eps = [2e-15 / ((1 - .25) / 2), 3e-15 / ((1 - .25) / 2), 7e-16 / ((4 - 1) / 2)]
    ok = abs(long_ - v) < 1e-6 and abs(short[0] - c2) < 1e-6 and abs(short[1] - 1) < 1e-6 and \
        abs(eps[0] / 5.3e-15 - 1) < .02 and abs(eps[1] / 8e-15 - 1) < .02 and abs(eps[2] / 4.7e-16 - 1) < .02
    kgw = 2 * math.pi * 100 / C * 1.973e-7
    return dict(v_long=long_, short=short, shares=eps, light_field_mass_eV=kgw), ok


def depth_reached(limit, m=0):
    """light half ours at depth d, change by weight only, c^2 - 1 = -(3/4) e^{4(y-d)/l}, wave's share 2 e^{-2y/l}/l."""
    lo, hi = 0.1, 60.0
    f = lambda d: .5 * .75 * (math.exp(-2 * d) - math.exp(-4 * d)) - limit
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo * (1 if not m else 2)


def l8(m):
    d = [depth_reached(x, m) for x in (2e-15, 3e-15)]
    n, chk = 200000, []
    for x, lim in zip(d, (2e-15, 3e-15)):
        s = sum(math.exp(4 * (y - x)) * 2 * math.exp(-2 * y) for y in ((i + .5) * x / n for i in range(n))) * x / n
        chk.append(abs(.375 * s / lim - 1) < 1e-3)
    return dict(depth_in_l=d, metres=[[x * l for x in d] for l in L]), all(chk) and 16 < d[1] < d[0] < 16.7


def l9(m):
    """'Planck's constant half' and 'light's speed half' at a(n) are one universe in two sets of units."""
    F = sp.Rational
    A = dict(hb=F(1, 2), c=F(1), e=F(1, 2), en=F(1), g=F(1), G=F(1), M=F(1))
    B = dict(hb=F(1), c=F(1, 2), e=F(1, 2), en=F(1), g=F(1), G=F(1), M=F(1))
    lam, tau = F(1, 4), F(1, 8)                         # old units -> new units: length, time (mass kept)
    dim = dict(hb=lam ** 2 / tau, c=lam / tau, e=sp.sqrt(lam ** 3 / tau ** 2), en=sp.sqrt(lam ** 3 / tau ** 2),
               g=sp.sqrt(lam ** 3 / tau ** 2), G=lam ** 3 / tau ** 2, M=F(1))
    pure = lambda u: (u['e'] * u['en'] / (u['hb'] * u['c']), u['e'] ** 2 / (u['hb'] * u['c']),
                      u['G'] * u['M'] ** 2 / (u['hb'] * u['c']), 2 * u['e'] * u['g'] / (u['hb'] * u['c']) / 2)
    LP = lambda u: sp.sqrt(u['hb'] * u['G'] / u['c'] ** 3)
    a_b = lambda u: u['hb'] ** 2 / (u['M'] * u['e'] * u['en'])
    same = all(sp.simplify(B[k] * dim[k] - A[k]) == 0 for k in A)
    ratio = (LP(B) / LP(A), LP(B) / B['c'] / (LP(A) / A['c']))
    ok = same and pure(A) == pure(B) and ratio == ((4, 8) if not m else (4, 4)) and a_b(B) / a_b(A) == 4
    return dict(pure=pure(A), planck=[float(LP(A)), float(LP(B))], time=[float(LP(A)), float(LP(B) / B['c'])],
                between=ratio), bool(ok)


def l10(m):
    """light half as fast, the coulombs, Planck's constant and mu0 as here: pull charge half, line and rule whole."""
    hb, c, mu0, q = 1.0, 0.5, 4 * math.pi, 1.0          # units where e = g*2 = 1 at c = 1
    flux = 2 * math.pi * hb / q
    ec, gc = q * c * math.sqrt(mu0 / 4 / math.pi), flux * math.sqrt(4 * math.pi / mu0) / (4 * math.pi)
    e1, g1 = q, 2 * math.pi / (4 * math.pi)
    ok = abs(ec / e1 - .5) < 1e-12 and abs(gc / g1 - 1) < 1e-12 and \
        abs(2 * ec * gc - hb * c) < 1e-12 and abs(q * flux / (2 * math.pi * hb) - (1 if not m else .5)) < 1e-12
    return dict(pull_charge=ec / e1, line=gc / g1, whole=q * flux / (2 * math.pi * hb)), ok


def l11(m):
    """deeper in one bulk with light half as fast by the shared labels: 1/137 stays; e and g each fall by 0.707."""
    n, a = sp.symbols('n a', positive=True)
    root = n * a ** 3                                   # sqrt(-g4)
    eps0, inv_mu = root / (n ** 2 * a ** 2), root / a ** 4
    c = sp.sqrt(inv_mu / eps0)
    z2 = 1 / (inv_mu * eps0) if not m else 1 / eps0
    e2, g2 = 1 / eps0, inv_mu                           # pull measure, in units of ours
    ok = sp.simplify(c - n / a) == 0 and sp.simplify(z2 - 1) == 0 and sp.simplify(e2 - c) == 0 \
        and sp.simplify(g2 - c) == 0
    return 'c = n/a; impedance 1; e^2 and g^2 go as c; e^2/(hbar c) unchanged', bool(ok)


def l12(m):
    """two Planck constants: summed momentum not kept; the summed shift is; the same as one constant, other masses."""
    x, y, hA, hB, h, mA = sp.symbols('x y hA hB h mA', positive=True)
    V, Fn = sp.Function('V')(x - y), sp.Function('F')(x, y)
    P = lambda u: -sp.I * hA * sp.diff(u, x) - sp.I * hB * sp.diff(u, y)
    K = lambda u: -sp.I * sp.diff(u, x) - sp.I * sp.diff(u, y)
    cP = sp.simplify((V * P(Fn) - P(V * Fn)).doit())
    cK = sp.simplify((V * K(Fn) - K(V * Fn)).doit())
    want = sp.simplify((sp.I * (hA - hB) * sp.diff(V, x) * Fn).doit())
    mass = mA * (h / hA) ** (2 if not m else 1)
    ok = sp.simplify(cP - want) == 0 and cK == 0 and sp.simplify(hA ** 2 / (2 * mA) - h ** 2 / (2 * mass)) == 0
    return '[V,P] = i(hA-hB)V\'; [V,K] = 0; hA at mass m = h at mass m (h/hA)^2', bool(ok)


def l13(m):
    """one print's rule: hbar c, e, G, m kept, c half: Planck length x4, time x8, atoms x4, no pure number moves."""
    c, hb = .5, 2.0 if not m else 1.0
    lp = math.sqrt(hb / c ** 3)
    atom = hb ** 2                                      # hbar^2/(m e^2)
    board = math.sqrt(2 * .5 * .5 / c ** 4)             # e half, g ours, 2eg = 1 here
    ok = abs(lp - 4) < 1e-12 and abs(lp / c - 8) < 1e-12 and abs(atom / lp - 1) < 1e-12 and \
        abs(board - 2 ** 1.5) < 1e-12 and abs(board / c - 2 ** 2.5) < 1e-12
    return dict(print_=(lp, lp / c, atom), board=(board, board / c)), ok


def l14(m):
    b = math.sqrt(2 * 7e-16)
    c_across, c_along = 1 / math.sqrt(1 + b * b), 1.0
    return dict(b=b, across=c_across, along=c_along), abs(b / (3.7e-8 if not m else 2.6e-8) - 1) < .02


def sizes():
    out = {}
    out['at the hole, light by a far clock: at 2, 10, 1000 radii'] = \
        [1 - math.sqrt(1 - 1 / k ** 2) for k in (2, 10, 1e3)]
    out['the same at 0.1 nm (l small) and 1 um (l large)'] = [.5 * (RH[0] / 1e-10) ** 2, .5 * (RH[1] / 1e-6) ** 2]
    out['rock on our plane, one l deep'] = [4 * math.pi * G * 5.5e3 * l * l / C ** 2 for l in L]
    out['nuclear matter on our plane, one l deep'] = [4 * math.pi * G * 2.3e17 * l * l / C ** 2 for l in L]
    out['a field that moves as fast as dark energy may, one l deep'] = [.1 * (l * H0 / C) ** 2 for l in L]
    out['heat of the deep bulk, at 1, 10 and 17 l'] = [[.5 * ODR * (l * H0 / C) ** 2 * math.exp(4 * d)
                                                        for d in (1, 10, 17)] for l in L]
    dd = [.25 * math.log(.75 / (ODR * (l * H0 / C) ** 2)) for l in L]
    out['depth where that heat halves light: in l, in m'] = [(d, d * l) for d, l in zip(dd, L)]
    return out


def l15(m):
    s = sizes()
    d = s['depth where that heat halves light: in l, in m']
    r = s['rock on our plane, one l deep']
    ok = 38.5 < d[1][0] < 39.5 and 43 < d[0][0] < 44.5 and 1e-33 < r[1] < 1e-32 and \
        abs(s['at the hole, light by a far clock: at 2, 10, 1000 radii'][0] - (.134 if not m else .25)) < 1e-3
    return s, ok


CHECKS = [('L1 the law, any directions, unlike pushes, curved 3-space', l1), ('L2 which lines count', l2),
          ('L3 a hole\'s weight: box ln c = 0, light unlike', l3), ('L4 the printed two-plane example', l4),
          ('L5 two bare planes with unlike sides', l5), ('L6 unlike sides alone do nothing', l6),
          ('L7 the shared wave', l7), ('L8 how deep that limit reaches', l8), ('L9 hbar half = c half', l9),
          ('L10 c half keeps the line whole', l10), ('L11 depth keeps 1/137', l11), ('L12 two Planck constants', l12),
          ('L13 x4 and x8 against 2.83 and 5.66', l13), ('L14 field across, b', l14), ('L15 sizes', l15)]


def main():
    if '--selftest' in sys.argv:
        bad = 0
        for name, f in CHECKS:
            ok = bool(f(0)[1])
            bad += not ok
            print('PASS' if ok else 'FAIL', name)
        sys.exit(bool(bad))
    if '--mutants' in sys.argv:
        alive = 0
        for name, f in CHECKS:
            ok = bool(f(1)[1])
            alive += ok
            print('ALIVE' if ok else 'caught', name)
        sys.exit(bool(alive))
    for name, f in CHECKS:
        v = f(0)[0]
        print('--', name)
        if isinstance(v, dict):
            for k, w in v.items():
                print('    ', k, ':', w)
        else:
            print('    ', mp.nstr(v, 3) if isinstance(v, mp.mpf) else v)


if __name__ == '__main__':
    main()
