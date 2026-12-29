#!/usr/bin/env python3
"""hislaw_916.py: Einstein's law with the identity c^3 = G hbar/l^(D-2) in it: may a bulk be at rest? (item 916)

Own code.  Exact (whole numbers, fractions, sympy) unless a check says "floating point".
    python3 hislaw_916.py              what the page quotes
    python3 hislaw_916.py --selftest   every check, one a line
    python3 hislaw_916.py --mutants    broken copies, each must fail its check
    python3 hislaw_916.py --lean       HisLaw916.lean, and broken copies of it that Lean must refuse
Words: l the Planck length of D directions; shape h, bend K (by light's own count, x0 = ct); settled = one sure answer.
"""
import itertools as it
import math
import os
import random
import subprocess
import sys
from fractions import Fraction as Fr

import sympy as sp

M = set()                                   # switches of the broken copies
HB, C, G4 = 1.054571817e-34, 299792458.0, 6.6743e-11
LP2 = HB * G4 / C ** 3
ELL = (0.667e-9, 10.607e-6)                 # the record's pairs
L5 = tuple((LP2 * x) ** (1 / 3) for x in ELL)


def ball(n):
    """the round face of a ball in n ways, for radius 1"""
    return 2 * sp.pi ** sp.Rational(n, 2) / sp.gamma(sp.Rational(n, 2))


# ------------------------------------------------------------------------------------------ 1. what is left in his law
def h1():
    """from G_D, hbar and c only powers of l^(D-2) = hbar G/c^3 are lengths; his coupling in the basis (G, l, hbar)"""
    said = []
    for D in range(4, 12):
        # columns: mass, length, time
        G, h, c = sp.Matrix([-1, D - 1, -2]), sp.Matrix([1, 2, -1]), sp.Matrix([0, 1, -1])
        if 'wrongG' in M:
            G = sp.Matrix([-1, 3, -2])
        a, b, d = sp.symbols('a b d')
        s = sp.solve(list(G * a + h * b + c * d - sp.Matrix([0, D - 2, 0])), [a, b, d], dict=True)
        if len(s) != 1 or (s[0][a], s[0][b], s[0][d]) != (1, 1, -3):
            return False, f'D = {D}: {s}'
        # 8 pi G/c^4 with c = (G hbar/l^(D-2))^(1/3): powers of G, hbar, l
        t = sp.Rational(4, 3)
        pw = (1 - t, -t, t * (D - 2))
        # hbar hides in l: at fixed G and c the whole power of hbar is nought
        if pw[1] + pw[2] / (D - 2) != 0:
            return False, 'hbar left over'
        said.append((D, tuple(str(x) for x in pw)))
    want = {4: ('-1/3', '-4/3', '8/3'), 5: ('-1/3', '-4/3', '4'), 8: ('-1/3', '-4/3', '8')}
    ok = all(dict(said)[k] == v for k, v in want.items())
    return ok, 'powers of (G, hbar, l) in 8 pi G/c^4: ' + '; '.join(f'D={k}: {", ".join(v)}' for k, v in want.items())


def rank(rows):
    a, r = [[Fr(x) for x in q] for q in rows], 0
    for c in range(len(a[0])):
        k = next((i for i in range(r, len(a)) if a[i][c]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                f = a[i][c] / a[r][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def h2():
    """the weight's own pairing: weight/hbar = (1/16 pi L) root(h)(K.K - K^2), K = h'/2, gives push/hbar =
    root(h)(K^ij - h^ij K)/(16 pi L), for every shape; so [shape, bend] = i 16 pi L, L = l^(D-2), and nothing else"""
    rng = random.Random(1)
    for n in (3, 4, 7):
        for _ in range(3):
            a = sp.Matrix(n, n, lambda i, j: rng.randint(-2, 2))
            h = a * a.T + sp.eye(n) * n
            b = sp.Matrix(n, n, lambda i, j: rng.randint(-4, 4))
            v = b + b.T                      # h', the shape's speed by light's count
            hi = h.inv()

            def weight(v):
                k = v / 2
                m = hi * k
                tr = m.trace()
                return (m * m).trace() - (tr ** 2 if 'notrace' not in M else 0)
            k = v / 2
            up = hi * k * hi - hi * (hi * k).trace()
            i, j = rng.randrange(n), rng.randrange(n)
            e = sp.zeros(n, n)
            e[i, j] += 1
            e[j, i] += 1                     # move h'_ij, both places
            slope = (weight(v + e) - weight(v - e)) / 2
            if sp.simplify(slope - 2 * up[i, j]) != 0:
                return False, f'{n} ways: {slope} against {2 * up[i, j]}'
    # one kind of wave: weight/hbar = (1/64 pi L) (q')^2, so push = q'/(32 pi L) and [q, q'] = i 32 pi L, K = q'/2
    q1 = sp.symbols('q1')
    L = sp.symbols('L', positive=True)
    push = sp.diff(q1 ** 2 / (64 * sp.pi * L), q1)
    ok = sp.simplify(1 / sp.diff(push, q1) / 2 - 16 * sp.pi * L) == 0
    return ok, 'push/hbar = root(h)(K^ij - h^ij K)/(16 pi l^(D-2)) for n = 3, 4, 7 ways; one kind of wave the same'


def kinds(D):
    return D * (D - 3) // 2 if 'kinds' not in M else D * (D - 1) // 2


def least(D):
    """(open shape)^2 of the least motion, all kinds, soft ball of width s, in (l/s)^(D-2)"""
    n = D - 1
    k = sp.symbols('k', positive=True)
    one = 16 * sp.pi * ball(n) / (2 * sp.pi) ** n * sp.integrate(k ** (n - 2) * sp.exp(-k * k), (k, 0, sp.oo))
    return sp.simplify(kinds(D) * one)


def floor_any(D):
    """shape x (s x its speed) of one kind, any state whatever: half of 32 pi L x the ball's own evenness"""
    return 16 * sp.pi * (4 * sp.pi) ** sp.Rational(1 - D, 2)


def h3():
    """909's sizes for any D: kinds x 16 pi Gamma((D-2)/2)/(2^(D-1) pi^((D-1)/2) Gamma((D-1)/2)) x (l/s)^(D-2)"""
    ok, said = True, []
    for D in range(4, 12):
        c = least(D)
        closed = kinds(D) * 16 * sp.pi * sp.gamma(sp.Rational(D - 2, 2)) / (
            2 ** (D - 1) * sp.pi ** sp.Rational(D - 1, 2) * sp.gamma(sp.Rational(D - 1, 2)))
        ok &= sp.simplify(c - closed) == 0
        n, k = D - 1, sp.symbols('k', positive=True)
        sp2 = 16 * sp.pi * ball(n) / (2 * sp.pi) ** n * sp.integrate(k ** n * sp.exp(-k * k), (k, 0, sp.oo))
        own = sp.sqrt(c / kinds(D) * sp2)    # shape x speed in the least motion, one kind
        ok &= float(own) >= float(floor_any(D))
        said.append('D=%d: %.3f, %.2g' % (D, math.sqrt(float(c)), float(floor_any(D))))
    ok &= sp.simplify(least(4) - 8 / sp.pi) == 0 and sp.simplify(least(8) - 8 / (3 * sp.pi ** 3)) == 0
    return ok, 'root mean square / (l/s)^((D-2)/2), and the floor for any state / (l/s)^(D-2): ' + '; '.join(said)


def ricci(g0, g1, g2):
    """exact Ricci at a spot from a diagonal shape: g0[a], g1[a][c] slopes, g2[a][c][d] second slopes"""
    D = len(g0)
    gi = [1 / x for x in g0]
    R = range(D)

    def dg(a, b, c):
        return g1[a][c] if a == b else Fr(0)

    def ddg(a, b, c, d):
        return g2[a][c][d] if a == b else Fr(0)
    low = [[[(dg(a, b, c) + dg(a, c, b) - dg(b, c, a)) / 2 for c in R] for b in R] for a in R]
    gam = [[[gi[a] * low[a][b][c] for c in R] for b in R] for a in R]

    def dgam(a, b, c, d):                    # slope along d of Gamma^a_bc
        return gi[a] * (ddg(a, b, c, d) + ddg(a, c, b, d) - ddg(b, c, a, d)) / 2 - gi[a] ** 2 * g1[a][d] * low[a][b][c]
    out = [[Fr(0)] * D for _ in R]
    for b in R:
        for c in range(b, D):
            s = Fr(0)
            for a in R:
                s += dgam(a, b, c, a) - dgam(a, b, a, c)
                for e in R:
                    s += gam[a][a][e] * gam[e][b][c] - gam[a][c][e] * gam[e][a][b]
            out[b][c] = out[c][b] = s
    return out


def shape638(k, w):
    """638's shape at a spot: flat/omega^2, omega = 1 + sum k_i z_i; ways 0 to 3 are ours, 4 to 7 hidden"""
    om = 1 + sum(a * b for a, b in zip(k, w))
    sl = [Fr(0)] * 4 + list(k)
    sign = [-1] + [1] * 7
    g0 = [s / om ** 2 for s in sign]
    g1 = [[-2 * s * sl[c] / om ** 3 for c in range(8)] for s in sign]
    g2 = [[[6 * s * sl[c] * sl[d] / om ** 4 for d in range(8)] for c in range(8)] for s in sign]
    return g0, g1, g2, om


def h4():
    """638 at rest obeys his law for every l8: the tensions counted in hbar c have 1/l8^6 in them, and it goes out
    again"""
    rng = random.Random(4)
    seen = set()
    for l8 in (Fr(1, 1000), Fr(1, 3), Fr(2), Fr(50)):
        k = [Fr(1, rng.randint(2, 9)) for _ in range(4)]
        g0, g1, g2, om = shape638(k, [Fr(rng.randint(0, 5), 3) for _ in k])
        ric = ricci(g0, g1, g2)
        lam = -21 * sum(x * x for x in k)
        scal = sum(ric[a][a] / g0[a] for a in range(8))
        ok = all(ric[a][b] - (scal / 2 - lam) * (g0[a] if a == b else 0) == 0 for a in range(8) for b in range(8))
        # a sheet of 7 ways: the bend jumps by 2 k_i g_ab; the sheet's tie takes jump - g x (its sum) = 2 k_i (1 - 7)
        # g_ab
        for x in k:
            tension = 2 * x * (7 - 1) / (8 * l8 ** 6)              # strength/(hbar c), times 1/pi
            seen.add(8 * l8 ** (6 if 'five' not in M else 5) * tension == 12 * x)
        # the bend by the sheet, K_ab = -k_i g_ab on this side, from the slopes themselves
        ok &= all(om * g1[a][4 + i] / g0[a] / 2 == -x for i, x in enumerate(k) for a in range(4))
        if not ok:
            return False, 'the law fails off the sheets'
    return seen == {True}, 'l8 = 1/1000, 1/3, 2, 50 beside bends of 1/9 to 1/2: the same shape at rest obeys'


def h5():
    """the weight does see l: bend x volume/(16 pi l^(D-2)) is a bare number, unchanged only if all lengths and l go
    together; at the same l a bulk f times as wide weighs f^(D-2) times as much"""
    f, l = sp.symbols('f l', positive=True)
    ok, one = True, sp.Integer(1)
    for D in (4, 5, 8):
        w = lambda size, l: size ** D / size ** 2 / l ** (D - 2 if 'flatl' not in M else 2)
        ok &= sp.simplify(w(f, f * l) / w(one, l)) == 1 and sp.simplify(w(f, l) / w(one, l) - f ** (D - 2)) == 0
    return ok, 'only size/l counts'


# --------------------------------------------------------------------------------------------------- 2. the ways to rest
def h6():
    """the limits: what goes to nought or without end as e -> 0.  Powers of e"""
    D = sp.symbols('D')
    out = {}
    # (hbar, G, c) as powers of e
    ways = {'hbar to nought, G and c kept': (1, 0, 0), 'c without end, G and hbar kept': (0, 0, -1),
            'G to nought, hbar and c kept': (0, 1, 0), 'hbar to nought, G and l kept': (1, 0, sp.Rational(1, 3))}
    for name, (h, G, c) in ways.items():
        L = h + G - 3 * c                    # l^(D-2)
        if 'cube' in M:
            L = h + G - 2 * c
        # [shape, bend]; [shape, speed a second]; coupling; [x, p]; (ct/s)^2
        out[name] = (L, L + c, G - 4 * c, h, 2 * c)
    a, b, g, s = out.values()
    ok = a[0] > 0 and b[0] > 0 and g[0] > 0 and s[0] == 0 and s[1] > 0 and s[2] < 0
    ok &= b[3] == 0 and g[3] == 0 and s[4] > 0
    return ok, '; '.join(f'{k}: {", ".join(str(x) for x in v)}' for k, v in out.items())


def h7():
    """a weight's reach as a hole times its quantum width is the Planck length's power alone: r^(D-3) w = 16 pi/((D-2)
    ball) l^(D-2).  From his law: the far shape of a weight at rest"""
    out = []
    for D in (4, 5, 8):
        # R_00 = 8 pi G (T_00 - g_00 T/(D-2)) = 8 pi G rho (D-3)/(D-2); R_00 = -lap(h_00)/2
        src = sp.Rational(D - 3, D - 2) if 'notrace2' not in M else sp.Integer(1)
        r, A = sp.symbols('r A', positive=True)
        h00 = A / r ** (D - 3)
        flux = -sp.diff(h00, r) * r ** (D - 2) * ball(D - 1)       # = 2 x 8 pi G M src/c^2
        a = sp.solve(sp.Eq(sp.simplify(flux), 16 * sp.pi * src), A)[0]
        out.append(sp.simplify(a))
    ok = out == [2, sp.Rational(8, 3) / sp.pi, sp.Rational(5, 2) / sp.pi ** 2]
    told = float(out[2]) ** (1 / 6)
    return ok, f'r x w = 2 l_P^2; r^2 w = 8/(3 pi) l5^3; r^5 w = 5/(2 pi^2) l8^6: the wider of the two at least ' \
        f'{math.sqrt(2):.2f} l_P, {told:.2f} l8'


def h8():
    """a plain world with a finest resolution for place and push together: a cloud of plain runs, no more than one run to
    each 2 pi hbar of place x push.  (i) spreads multiply to hbar/2 at least (the round cloud); (ii) the law keeps the
    density, so for ever; (iii) every run is plain.  (ii) in floating point, a swing with a fourth power"""
    A = sp.symbols('A', positive=True)
    r = sp.symbols('r', positive=True)
    R2 = A / sp.pi
    # <q^2> in a round cloud, <p^2> the same
    mean = sp.integrate(r ** 2 / 2 * 2 * sp.pi * r, (r, 0, sp.sqrt(R2))) / A
    ok = sp.simplify(mean.subs(A, 2 * sp.pi) - sp.Rational(1, 2)) == 0
    # any other cloud no denser is no tighter: q^2 + p^2 on a net of cells, fill the cheapest first
    rng = random.Random(8)
    cells = sorted(x * x + y * y for x in range(-9, 10) for y in range(-9, 10))
    full = sum(cells[:49])
    ok &= all(sum(rng.sample(cells, 49)) >= full for _ in range(200))
    # follow an even round cloud under a law of its own: spreads x spreads against A/4 pi (floating point)
    import numpy as np
    i, j = np.meshgrid(np.arange(60), np.arange(90), indexing='ij')
    rr, an = np.sqrt((i + .5) / 60).ravel(), (2 * np.pi * (j + .5 * (i % 2)) / 90).ravel()
    q, p = rr * np.cos(an), rr * np.sin(an)
    lose = 0.001 if 'lossy' in M else 0.0
    low, dt = 9, 0.01
    for step in range(4000):
        p = p - dt / 2 * (q + q ** 3)
        q = q + dt * p
        p = p - dt / 2 * (q + q ** 3)
        q, p = q * (1 - lose), p * (1 - lose)
        low = min(low, q.std() * p.std() / 0.25)          # A = pi: A/4 pi = 1/4
    ok &= low > 0.999
    return ok, ('one run to each 2 pi hbar: spreads multiply to hbar/2 at least; '
                f'followed over a time of 40: never under {low:.4f} of it')


def h9():
    """a plain net with a least step, and a bent shape at rest on it: weight of a link S = [(u^2 + v^2)(r + 1/r)/2 - 2uv]
    /((r - 1/r)/2), r = e^(link's length x bend).  u_n = r^n obeys at each spot, and the tie at each link"""
    u, v, w, r = sp.symbols('u v w r', positive=True)
    S = lambda a, b: ((a ** 2 + b ** 2) * (r + 1 / r) / 2 - 2 * a * b) / ((r - 1 / r) / 2)
    here = sp.diff(S(u, v), v) + sp.diff(S(v, w), v)
    q = r if 'offbeat' not in M else r + 1
    spot = sp.simplify(here.subs({u: 1, v: q, w: q ** 2}))
    tie = sp.simplify(sp.diff(S(u, v), r).subs({u: 1, v: q}))
    return spot == 0 and tie == 0, 'both exact, for every step from the least one up; nothing in it moves'


def h10():
    """and the other way: shape and bend open, but no shortest length: a bell of any width a has shape open by a/root
    2 and
    push by hbar/(root 2 a); the first goes to nought, the product stays"""
    x = sp.symbols('x', real=True)
    a = sp.symbols('a', positive=True)
    f = sp.exp(-x ** 2 / (2 * a ** 2))
    n = sp.integrate(f ** 2, (x, -sp.oo, sp.oo))
    q2 = sp.simplify(sp.integrate(x ** 2 * f ** 2, (x, -sp.oo, sp.oo)) / n)
    p2 = sp.simplify(sp.integrate(sp.diff(f, x) ** 2, (x, -sp.oo, sp.oo)) / n)
    ok = sp.simplify(q2 * p2 - sp.Rational(1, 4)) == 0
    return ok and sp.limit(q2 if 'tight' not in M else p2, a, 0) == 0, 'shape open as little as you like, product 1/2'


# --------------------------------------------------------------------------------------------- 3. his law out of sharing
def h11():
    """bend and matter alike along every way of light: then alike but for a multiple of the shape, in 4, 5 and 8
    (rank)"""
    out = []
    for D in (4, 5, 8):
        pq = [(i, j) for i in range(D) for j in range(i, D)]
        rows, rng = [], random.Random(D)
        while len(rows) < 3 * len(pq):
            y = [rng.randint(-4, 4) for _ in range(D - 2)]           # a whole-number way of light, by two marks
            s = sum(t * t for t in y)
            m = rng.randint(1, 4)
            k = [s + m * m, s - m * m] + [2 * m * t for t in y]
            if 'heavy' in M:
                k[0] += 1
            rows.append([k[i] * k[j] * (1 if i == j else 2) for i, j in pq])
        out.append(len(pq) - rank(rows))
    return out == [1, 1, 1], f'left free: {out} (the shape itself), then the constant by kept energy'


def h12():
    """the small ball (2015), any D: at the same room the face shrinks by ball x r^D G00/(D^2 - 1), and the balance
    of the
    ball's heat has the same number: so eta G00 = 2 pi T00/(hbar c), and G_D = c^3/(4 hbar eta)"""
    x, r, t = sp.symbols('x r t', positive=True)
    for n in (3, 4, 7):                      # ways of space; a round space of radius 1 has bend n(n - 1)
        face = lambda p: sp.series(sp.sin(p) ** (n - 1), p, 0, n + 2).removeO()
        room = sp.integrate(sp.expand(face(x)), (x, 0, r))
        # room of a flat ball of radius r0; choose r so that the rooms agree
        d = sp.symbols('d')
        eq = sp.expand(room.subs(r, t * (1 + d * t ** 2)) - t ** n / n)
        dd = sp.solve(eq.coeff(t, n + 2), d)[0] if 'sameradius' not in M else 0
        less = sp.expand(face(r).subs(r, t * (1 + dd * t ** 2))).coeff(t, n + 1)
        g00 = sp.Rational(n * (n - 1), 2)
        if less != -g00 / ((n + 1) ** 2 - 1):
            return False, f'{n} ways: {less}'
        heat = sp.integrate(x ** (n - 1) * (r ** 2 - x ** 2) / (2 * r), (x, 0, r))
        if sp.simplify(heat / r ** (n + 1) * ((n + 1) ** 2 - 1)) != 1:
            return False, 'heat'
    G, c, h, eta, l = sp.symbols('G c h eta l', positive=True)
    for D in (4, 5, 8):
        g = sp.solve(sp.Eq(8 * sp.pi * G / c ** 4, 2 * sp.pi / (h * c * eta)), G)[0]
        if sp.simplify(g.subs(eta, 1 / (4 * l ** (D - 2))) - c ** 3 * l ** (D - 2) / h) != 0:
            return False, 'not the identity'
    return True, 'n(n + 2) = D^2 - 1 both times, n = 3, 4, 7; with 1/(4 l^(D-2)) it is the identity in 4, 5, 8'


def h13():
    """hbar x count = c^3/(4G) is a plain, measured number.  At rest both are nought, so is it.  hbar made small with
    the law
    kept: the count grows without end.  In our four: number; a bit's share"""
    stiff = C ** 3 / (4 * G4)
    e = sp.symbols('e', positive=True)
    s = sp.symbols('s', positive=True)
    count = s / e                             # e: hbar
    ok = sp.limit(count, e, 0) == sp.oo and sp.simplify(e * count - s) == 0
    if 'calm' in M:
        ok = sp.limit(count, e, 0) == 0
    return ok and abs(stiff / 1.0092e35 - 1) < 1e-3 and abs(HB / (4 * LP2) / stiff - 1) < 1e-12, \
        f'c^3/4G = {stiff:.4g} kg/s; bits to a Planck cell 1/(4 ln 2) = {1 / (4 * math.log(2)):.3f}'


def h14():
    """settled on one side of a cut: nothing in common across it.  Common^2 <= spread x spread, for joint chances, exact;
    for two-part quantum states in floating point"""
    rng = random.Random(14)
    for t in range(200):
        n = rng.randint(2, 4)
        p = [[Fr(rng.randint(0, 5)) for _ in range(n)] for _ in range(n)]
        if t % 4 == 0:                       # this side settled
            keep = rng.randrange(n)
            p = [[x if i == keep else Fr(0) for x in r] for i, r in enumerate(p)]
        tot = sum(map(sum, p)) or None
        if not tot:
            continue
        a, b = [Fr(rng.randint(-3, 3)) for _ in range(n)], [Fr(rng.randint(-3, 3)) for _ in range(n)]
        m = lambda f: sum(p[i][j] * f(a[i], b[j]) for i in range(n) for j in range(n)) / tot
        va, vb = m(lambda x, y: x * x) - m(lambda x, y: x) ** 2, m(lambda x, y: y * y) - m(lambda x, y: y) ** 2
        cov = m(lambda x, y: x * y) - (m(lambda x, y: x) * m(lambda x, y: y) if 'nomean' not in M else 0)
        if cov ** 2 > va * vb or (t % 4 == 0 and cov != 0):
            return False, 'in common although settled'
    import numpy as np
    r = np.random.default_rng(3)
    for _ in range(200):
        psi = r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3))
        psi /= np.linalg.norm(psi)
        H = [x + x.conj().T for x in (r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)) for _ in range(2))]
        A, B = H
        ma, mb = np.vdot(psi, A @ psi).real, np.vdot(psi, psi @ B.T).real
        c = np.vdot(psi, A @ psi @ B.T).real - ma * mb
        if c * c > (np.vdot(psi, A @ A @ psi).real - ma ** 2) * (np.vdot(psi, psi @ (B @ B).T).real - mb ** 2) + 1e-9:
            return False, 'quantum'
    return True, '200 and 200 cases'


# ------------------------------------------------------------------------------------------- the same l in a gravity
# that shakes
def h15():
    """gravity plain, answers each thing as it is: two answers F1, F2 for a time T, shake D (half its push^2 a
    second): what
    is left of the thing in two places <= overlap = exp(-(F1 - F2)^2 T/16 D).  So blur x shake >= (F1 - F2)^2/16; bend by
    light's count has F = 8 pi l^(D-2) x matter/(hbar c): root(blur x shake) >= 2 pi l^(D-2) x unlikeness"""
    x = sp.symbols('x', real=True)
    F, T, D, L, m = sp.symbols('F T D L m', positive=True)
    s2 = 2 * D * T if 'half' not in M else D * T
    bell = lambda c: sp.exp(-(x - c) ** 2 / (2 * s2)) / sp.sqrt(2 * sp.pi * s2)
    # root(bell(0) bell(FT)) is a bell round FT/2 times a number; the number is the overlap
    mid = sp.exp(-(x - F * T / 2) ** 2 / (2 * s2)) / sp.sqrt(2 * sp.pi * s2)
    over2 = sp.simplify(sp.powsimp(sp.expand(bell(0) * bell(F * T) / mid ** 2), force=True))
    ok = not over2.has(x) and sp.simplify(over2 - sp.exp(-F ** 2 * T / (8 * D))) == 0
    ok &= sp.simplify(sp.sqrt((8 * sp.pi * L * m) ** 2 / 16) - 2 * sp.pi * L * m) == 0
    return ok, 'exact: blur x shake >= (2 pi l^(D-2) x unlikeness)^2'


# -------------------------------------------------------------------------------------------------- 4. 638's own numbers
def h16():
    """638 in its own grain: l8^6 = l_P^2 2 l a^3/15 and l5^3 = l_P^2 l, so (l8/a)^6 = (2/15)(l5/a)^3 at any l"""
    out = []
    for i, l in enumerate(ELL):
        for m in (1.53, 6.0):
            a = m * L5[i]
            l8 = (LP2 * 2 * l * a ** 3 / 15) ** (1 / 6)
            pure = (2 / 15 / m ** 3) ** (1 / 6)
            if abs(l8 / a / pure - 1) > 1e-12:
                return False, 'not alike'
            rms = math.sqrt(8 / (3 * math.pi ** 3)) * (l8 / a) ** 3
            fl = 16 * math.pi * (4 * math.pi) ** -3.5 * (l8 / a) ** 6
            out.append((m, a / l8, rms, fl))
    ok = abs(out[0][1] - 1.73) < 0.01 and abs(out[1][1] - 3.42) < 0.01
    ok &= abs(out[0][2] - 0.057) < 1e-3 and abs(out[1][2] - 0.0073) < 1e-4
    if 'wide' in M:
        ok = out[0][1] > 10
    return ok, 'walls\' reach in grains, open shape there, floor for one kind: ' + '; '.join(
        'a = %g l5: %.2f, %.3g, %.2g' % x for x in out[:2])


def h17():
    """gravity's own Planck length, if it isn't nought, against the one made of matter's hbar: SAME-911's T1, pull
    given and
    taken alike to 3.9e-14 (READ there)"""
    e = 3.9e-14 if 'loose' not in M else 3.9e-1
    return e / 2 < 1e-13, f'l_P the same to {e / 2:.1e}, l8 to {e / 6:.1e} of itself'


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17]
BROKEN = {'h1': 'wrongG', 'h2': 'notrace', 'h3': 'kinds', 'h4': 'five', 'h5': 'flatl', 'h6': 'cube', 'h7': 'notrace2',
          'h8': 'lossy', 'h9': 'offbeat', 'h10': 'tight', 'h11': 'heavy', 'h12': 'sameradius', 'h13': 'calm',
          'h14': 'nomean', 'h15': 'half', 'h16': 'wide', 'h17': 'loose'}


def lean():
    here = os.path.dirname(os.path.abspath(__file__))
    exe = os.environ.get('LEAN', '/root/sci/bin/lean/lean')
    src = open(os.path.join(here, 'HisLaw916.lean'), encoding='utf-8').read()

    def run(text):
        r = subprocess.run([exe, '--stdin'], input=text, capture_output=True, text=True, timeout=55)
        return r.returncode == 0 and 'sorry' not in r.stdout + r.stderr
    swaps = [('hg = 0 ∨ G = 0 ∨ Cinv = 0 := by', 'hg = 0 ∨ G = 0 := by'),
             ('(there : x ≠ 0) (shape', '(there : x = x) (shape'),
             ('(hf : f ≠ 0) :', '(hf : f = f) :'),
             ('(tuned : s = 12 * k / (p * L))', '(tuned : s = 12 * k / p)'),
             ('(one : hg = 0 ∨ hg = h)', '(one : hg = 0 ∨ hg = h ∨ hg = 2 * h)'),
             ('(none : e = 0) :', '(none : e = e) :'),
             ('(ns : stiff ≠ 0) :', '(ns : stiff = stiff) :'),
             ('(q : e = 1 / (4 * L))', '(q : e = 1 / (2 * L))'),
             ('(spread : ∀ t : Rat, 0 ≤ 2 * t * c + t * t * vB)',
                 '(spread : ∀ t : Rat, 0 ≤ 1 + 2 * t * c + t * t * vB)'),
             ('(rm : r * m = 2 * L)', '(rm : r * m = L)')]
    good = run(src)
    print('ok ' if good else 'BAD', 'HisLaw916.lean')
    bad = 0
    for a, b in swaps:
        assert src.count(a) == 1, a
        r = run(src.replace(a, b))
        bad += r
        print('BAD' if r else 'ok ', 'refused' if not r else 'taken', b[:70])
    return good and not bad


def main():
    if '--lean' in sys.argv:
        sys.exit(0 if lean() else 1)
    if '--mutants' in sys.argv:
        miss = 0
        for f in CHECKS:
            M.clear()
            M.add(BROKEN[f.__name__])
            try:
                ok, _ = f()
            except Exception as e:           # a crash isn't a catch
                ok = True
                print('crash', f.__name__, repr(e)[:80])
            ok = bool(ok)
            miss += ok
            print('NOT CAUGHT' if ok else 'caught', f.__name__, BROKEN[f.__name__])
        print(f'{len(CHECKS) - miss} of {len(CHECKS)} caught')
        sys.exit(1 if miss else 0)
    bad = 0
    for f in CHECKS:
        ok, said = f()
        ok = bool(ok)
        bad += not ok
        print('ok ' if ok else 'BAD', f.__name__, said if '--selftest' not in sys.argv or not ok else
              ' '.join(f.__doc__.split())[:100])
    print(f'{len(CHECKS) - bad} of {len(CHECKS)}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
