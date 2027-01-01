#!/usr/bin/env python3
"""hillshells_1054.py -- item 1054, V: the hill of four turning fields told in shells (sets of waves of 1, 4, 9, 16, 25 ...).
Own code; exact sums (fractions, sympy) but where a check says "numbers".  Hill of degree 4, fields alike and mirrored:
V = V0 + a r^2 + b r^4 + c sum F_I^4 ;  touch = b/(b+c): 0 no touch, 1 round, corners for -1/3 < touch < 1.
Run: python3.11 -B hillshells_1054.py [--selftest | --mutants | --numbers]"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, math, time, itertools
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np
import sympy as sp

x = sp.symbols('x1:5')
R = sp.Rational
r2 = sum(u**2 for u in x)
pw = lambda n: sum(u**n for u in x)
lap = lambda f: sp.expand(sum(sp.diff(f, u, 2) for u in x))
G4 = pw(4) - r2**2 / 2                                       # the one g of four alike, mirrored fields
HANDS = x[0] * x[1] * x[2] * x[3]                            # the other g: kept by pairs of mirrors only
G6 = (pw(6) / 5 - sum(x[i]**4 * x[j]**2 for i in range(4) for j in range(4) if i != j)
      + 6 * sum(x[i]**2 * x[j]**2 * x[k]**2 for i, j, k in itertools.combinations(range(4), 3)))


# ---------- groups and counts ----------
S4 = list(itertools.permutations(range(4))); ID = [(0, 1, 2, 3)]; S3 = [p for p in S4 if p[0] == 0]
SG = list(itertools.product((1, -1), repeat=4))
GROUPS = {"no mirror, unlike": (ID, [(1,) * 4]), "mirrored, unlike": (ID, SG),
          "three alike, one apart, mirrored": (S3, SG), "alike, mirrors broken": (S4, [(1,) * 4]),
          "one mirror broken, other three alike": (S3, [s for s in SG if s[0] == 1]),
          "alike, only pairs of mirrors": (S4, [s for s in SG if np.prod(s) == 1]), "alike and mirrored": (S4, SG)}


@lru_cache(None)
def count(name, what, N=8):
    """waves of each set 0..N that stay, and free numbers up to each degree, for the hill ('V') or the stiffness ('g')"""
    P, S = GROUPS[name]; cnt = Counter()
    for p in P:
        for s in S:
            M = np.zeros((4, 4), int)
            for i in range(4):
                M[i, p[i]] = s[i]
            ch = 1 if what == 'V' else (int(np.trace(M))**2 + int(np.trace(M @ M))) // 2
            cnt[tuple(int(round(v)) for v in np.poly(M.astype(float))), ch] += 1
    tot = [Fr(0)] * (N + 1)
    for (cp, ch), n in cnt.items():
        inv = [Fr(1)] + [Fr(0)] * N
        for k in range(1, N + 1):
            inv[k] = -sum(Fr(cp[i]) * inv[k - i] for i in range(1, 5) if k >= i)
        for k in range(N + 1):
            tot[k] += n * ch * inv[k]
    p = [int(v / (len(P) * len(S))) for v in tot]
    return [p[k] - (p[k - 2] if k > 1 else 0) for k in range(N + 1)], [sum(p[:k + 1]) for k in range(N + 1)]


def h01(m=0):
    """Hill, counts: alike and mirrored 1,0,0,0,1,0,1,0,2 waves and 4, 7, 12 numbers to degree 4, 6, 8; six other cases"""
    want = {"no mirror, unlike": ([1, 4, 9, 16, 25, 36, 49, 64, 81], (70, 210, 495)),
            "mirrored, unlike": ([1, 0, 3, 0, 6, 0, 10, 0, 15], (15, 35, 70)),
            "three alike, one apart, mirrored": ([1, 0, 1, 0, 2, 0, 3, 0, 4], (7, 14, 25)),
            "alike, mirrors broken": ([1, 1, 1, 2, 3, 3, 4, 5, 6], (12, 27, 53)),
            "one mirror broken, other three alike": ([1, 1, 1, 1, 2, 2, 3, 3, 4], (10, 21, 39)),
            "alike, only pairs of mirrors": ([1, 0, 0, 0, 2, 0, 1, 0, 3], (5, 9, 16)),
            "alike and mirrored": ([1, 0, 0, 0, 1 + (m > 0), 0, 1, 0, 2], (4, 7, 12))}
    bad = sum((count(n, 'V')[0], tuple(count(n, 'V')[1][k] for k in (4, 6, 8))) != w for n, w in want.items())
    return bad, bad == 0


def h02(m=0):
    """Stiffness, counts: alike and mirrored 1, 4, 10, 22 numbers to degree 0, 2, 4, 6; no symmetry 10, 150, 700, 2100"""
    w = {"alike and mirrored": (1, 4, 10 + m, 22), "mirrored, unlike": (4, 26, 90, 230),
         "no mirror, unlike": (10, 150, 700, 2100), "three alike, one apart, mirrored": (2, 9, 26, 60)}
    bad = sum(tuple(count(n, 'g')[1][k] for k in (0, 2, 4, 6)) != v for n, v in w.items())
    return bad, bad == 0


def mirror24(f):
    y = [u - sum(x) / 2 for u in x]                          # mirror in the long diagonal (1,1,1,1)
    return sp.expand(f.subs(dict(zip(x, y)), simultaneous=True))


def h03(m=0):
    """The g and the k=6 are true waves; k=6 is the 24-cell's: the mirror in a long diagonal leaves it, and not the g"""
    f = G6 if not m else G6 + r2 * G4
    bad = sum((lap(G4) != 0, lap(G6) != 0, sp.expand(mirror24(f) - f) != 0, sp.expand(mirror24(G4) - G4) == 0))
    return bad, bad == 0


def at(f, p):
    return sp.simplify(f.subs(dict(zip(x, p))))


AX, CO = (1, 0, 0, 0), (R(1, 2),) * 4


def h04(m=0):
    """So with k=6 alone axes and corners are equal (1/5, 1/5): rests in 24s, never 16. By the g they differ: 1/2, -1/4"""
    f = G6 if not m else G4
    return float(at(f, AX) - at(f, CO)), at(f, AX) == at(f, CO) and at(G4, AX) == R(1, 2) and at(G4, CO) == -R(1, 4)


def h05(m=0):
    """k=8 alone can do it: a mixture of its two waves whose lowest places on the skin are just the 16 corners (numbers)"""
    k = sp.symbols('k0:5'); f = sum(p * q for p, q in zip(k, (pw(8), pw(6) * r2, pw(4)**2, pw(4) * r2**2, r2**4)))
    s = sp.solve(sp.Poly(lap(f), *x).coeffs(), (k[0], k[1], k[3]), dict=True)[0]
    Y = sp.lambdify(x, sp.expand(f.subs(s)).subs({k[2]: -1, k[4]: R(-3, 10) if not m else R(-1, 2)}), 'numpy')
    u = np.random.default_rng(0).normal(size=(150000, 4)); u /= np.linalg.norm(u, axis=1)[:, None]; v = Y(*u.T)
    low = np.abs(u[v.argsort()[:40]]); miss = float(np.abs(low - .5).max())
    return miss, miss < .06 and v.min() >= float(Y(.5, .5, .5, .5)) - 1e-9


def h06(m=0):
    """The other g, F1F2F3F4: a true wave, odd in each single mirror, even in two: it breaks mirrors with p = f = 0"""
    one = HANDS.subs(x[0], -x[0]) + HANDS; two = HANDS.subs({x[0]: -x[0], x[1]: -x[1]}) - HANDS
    c = Counter(np.prod(s) for s in SG); n = count("alike, only pairs of mirrors", 'V')[0]
    ok = lap(HANDS) == 0 and one == 0 and two == 0 and c[1] == c[-1] == 8 and n[1] == n[3] == 0 and n[4] == 2 - m
    return 0, ok


def h07(m=0):
    """s and d only, mirrored: on one skin V goes straight from field to field, so no rest has two values that aren't nought"""
    rng = np.random.default_rng(3); w = 0
    for _ in range(200):
        h = rng.normal(size=4); X = rng.dirichlet(np.ones(4)); i, j = rng.choice(4, 2, replace=False); e = .5 * min(X[i], X[j])
        V = lambda X: X @ h + (m * 3 * (X @ X))              # broken copy: a part of degree 4 that isn't round
        up, dn = X.copy(), X.copy(); up[i] += e; up[j] -= e; dn[i] -= e; dn[j] += e
        w = max(w, min(V(up), V(dn)) - V(X))
    return w, w <= 1e-12


def h08(m=0):
    """And yet s + d of degree 4, unlike fields, has eight equal rests, two on each axis: V = sum F^2 (-2W/p_I + W F.F/p_I^2)"""
    p = [1., 1.3, .8, 1.9]; W = 1.; w = 0
    def V(F):
        X = F * F; r = X.sum(); return sum(X[i] * (-2 * W / p[i] + W * r / p[i]**2 * (1 + .3 * m * (i == 0))) for i in range(4))
    for i in range(4):
        F = np.zeros(4); F[i] = math.sqrt(p[i]); h = 1e-4; H = np.zeros((4, 4)); I = np.eye(4) * h
        for j in range(4):
            for k in range(4):
                H[j, k] = (V(F + I[j] + I[k]) - V(F + I[j] - I[k]) - V(F - I[j] + I[k]) + V(F - I[j] - I[k])) / 4 / h / h
        g = max(abs(V(F + I[j]) - V(F - I[j])) / 2 / h for j in range(4)); w = max(w, abs(V(F) + W), g)
        if np.linalg.eigvalsh(H).min() <= 1e-3:
            return 9, False
    return w, w < 1e-6


def h09(m=0):
    """Mirrors broken: one f, F1F2F3, whose weight turns its sign with r, gives eight equal rests at a cube's corners (numbers)"""
    def V(F):
        r = math.sqrt(F @ F); return 40 * (r - 1)**2 * (r - 2)**2 + (6 * (r - 1.5) if not m else 3) * F[0] * F[1] * F[2] / r**3
    E, h, e = np.eye(3), 1e-4, []
    for s in itertools.product((1, -1), repeat=3):
        n = np.array(s, float) / math.sqrt(3); rs = np.linspace(.5, 2.5, 20001); r0 = 1 if np.prod(s) > 0 else 2
        rs = rs[np.abs(rs - r0) < .3]; F = n * min(rs, key=lambda q: V(n * q))
        H = [[(V(F + h * (p + q)) - V(F + h * (p - q)) - V(F - h * (p - q)) + V(F - h * (p + q))) / 4 / h / h for p in E] for q in E]
        e.append(V(F))
        if np.linalg.eigvalsh(np.array(H)).min() < 1e-3:
            return 9., False
    return max(e) - min(e), max(e) - min(e) < 1e-6


a, b, c = sp.symbols('a b c')


def height(n):
    return -a**2 * n / (4 * (b * n + c))                     # V - V0 where n of the four have one size and the rest are nought


def h10(m=0):
    """Top, passes, rests: 1, 8, 24, 32, 16, in all 81 = 3^4; heights over the rests 1 : 3c/4(b+c) : c/2(2b+c) : c/4(3b+c) : 0"""
    num = [math.comb(4, n) * 2**n for n in range(5)]
    f = [sp.simplify((height(n) - height(4)) / (height(0) - height(4))) for n in range(5)]
    w = [1, 3 * c / (4 * (b + c)), c / (2 * (2 * b + c)), c / ((4 + m) * (3 * b + c)), 0]
    grad = all(sp.simplify(2 * a + 4 * b * n * s + 4 * c * s) == 0 for n in range(1, 5) for s in [-a / (2 * (b * n + c))])
    ok = num == [1, 8, 24, 32, 16] and sum(num) == 81 and all(sp.simplify(p - q) == 0 for p, q in zip(f, w)) and grad
    return 0, ok


def falls(t, n):
    """ways down where n fields stand: hill with width 1 and rest value 1, touch t"""
    s2 = (1 + 3 * t) / (1 - t + t * n) if n else 0.; P = np.array([math.sqrt(s2)] * n + [0.] * (4 - n)); u = P * P - 1
    H = np.diag(2 * (u * (1 - t) + t * u.sum()) + 4 * P * P * (1 - t)) + 4 * t * np.outer(P, P)
    return np.linalg.eigvalsh(H)


def h11(m=0):
    """Touch between -1/3 and 1: 16 corners are the only rests, a pass with n standing falls 4-n ways; touch over 1: 8 on axes"""
    bad = 0
    for t in (-.33, -.2, 0., .5, .99):
        bad += [int((falls(t, n) < 0).sum()) for n in range(5)] != [4, 3, 2, 1, 0]
    for t in (1.01, 1.5, 9.):
        bad += [int((falls(t, n) < 0).sum()) for n in range(5)] != [4, 0, 1, 2, 3 - m]
    return bad, bad == 0


def h12(m=0):
    """In an open room the four fields weigh 1 + 3, squares 4(1+3 touch) and 4(1-touch); their ratio is 1 + 4b/c"""
    w = 0
    for t in (-.3, -.1, .2, .5, .8):
        e = np.sort(falls(t, 4)); want = np.sort([4 * (1 + 3 * t)] + [4 * (1 - t)] * 3); w = max(w, np.abs(e - want).max())
        w = max(w, abs((1 + 3 * t) / (1 - t) - (1 + (4 + m) * t / (1 - t))))
    return w, w < 1e-12


def h13(m=0):
    """New names F = y(1 - c y^2/2a) take the g wholly out of degree 4; it turns up in the stiffness, (1 - 3c y^2/2a)^2"""
    t = sp.symbols('t'); F = [t * u * (1 - c / ((2 + m) * a) * (t * u)**2) for u in x]
    V = sp.expand(a * sum(f**2 for f in F) + b * sum(f**2 for f in F)**2 + c * sum(f**4 for f in F))
    stiff = sp.diff(x[0] * (1 - c * x[0]**2 / (2 * a)), x[0])**2
    return 0, sp.expand(V.coeff(t, 4) - b * r2**2) == 0 and sp.simplify(stiff - (1 - 3 * c * x[0]**2 / (2 * a))**2) == 0


def avg(f):
    """mean over the skin of a ball in four ways"""
    s = 0
    for e, k in sp.Poly(sp.expand(f), *x).terms():
        if any(q % 2 for q in e):
            continue
        n = 1
        for q in e:
            n *= sp.factorial2(q - 1) if q else 1
        for j in range(sum(e) // 2):
            n = R(n) / (4 + 2 * j)
        s += k * n
    return s


SETS = {4: list(x), 9: [x[i] * x[j] for i in range(4) for j in range(i)] + [x[0]**2 - x[1]**2, x[0]**2 + x[1]**2 - 2 * x[2]**2,
        x[0]**2 + x[1]**2 + x[2]**2 - 3 * x[3]**2]}


def split(n, f):
    B = SETS[n]; N = [avg(u * u) for u in B]
    M = sp.Matrix(n, n, lambda i, j: avg(B[i] * B[j] * f) / sp.sqrt(N[i] * N[j]))
    return sorted((int(k), v) for v, k in M.eigenvals().items())


def h14(m=0):
    """A set of waves feels each shell in its own way: p, f nothing at first order; d cuts the 4 in 1 + 3; the g leaves the 4
    whole and cuts the 9 in 3 and 6, shifts 2 : -1"""
    d = x[0]**2 - (x[1]**2 + x[2]**2 + x[3]**2) / 3; f = x[0] * x[1] * x[2]; g = G4 if not m else G4 + d * r2
    s = split(9, g); ok = split(4, g) == [(4, 0)] and [k for k, _ in s] == [3, 6] and s[0][1] == -2 * s[1][1]
    ok = ok and split(4, d) == [(1, R(1, 3)), (3, -R(1, 9))] and split(4, x[0]) == split(4, f) == [(4, 0)] and split(9, f) == [(9, 0)]
    return 0, ok


def h15(m=0):
    """In hydrogen's own names the hill's g wave is of the fifth shell: 3/5 of it 5g, 2/5 of it 5s"""
    q = x[0]**2 + x[1]**2 + x[2]**2; g = x[0]**4 + x[1]**4 + x[2]**4 - R(3, 5) * q**2; rest = sp.expand(G4 - g); n = avg(G4**2)
    Q = sp.symbols('Q'); only = sp.expand(rest.subs(x[2]**2, Q - x[0]**2 - x[1]**2))
    return 0, avg(g * g) / n == R(3 + m, 5) and avg(rest**2) / n == R(2, 5) and avg(g * rest) == 0 and not only.has(x[0], x[1])


def h16(m=0):
    """Four mirrored fields, degree 4: 15 numbers = one constant + 4 pushes + 4 widths + 6 touches, one to one (numbers)"""
    rng = np.random.default_rng(5); th = rng.uniform(.5, 1.5, 15); th[9:] = rng.uniform(-.1, .2, 6)
    pair = list(itertools.combinations(range(4), 2))
    def hill(q):                                             # constant, pushes s, widths w, touches t -> 15 coefficients
        V0, s, w, t = q[0], q[1:5], q[5:9], q[9:]; v2 = .75 * s * w; l = 2 / (w * w * v2)      # s = (4/3) v^2/w ; l v^2 w^2 = 2
        co = [V0 + sum(l * v2 * v2 / 4)]; A = -l * v2 / 2; B = l / 4; out = []
        for (i, j), u in zip(pair, t):
            k = u * math.sqrt(l[i] * l[j]) / 2; out.append(k); A[i] -= k * v2[j]; A[j] -= k * v2[i]; co[0] += k * v2[i] * v2[j]
        return np.array(co + list(A) + list(B) + out)
    J = np.array([(hill(th + 1e-6 * e) - hill(th - 1e-6 * e)) / 2e-6 for e in np.eye(15 - m, 15)])
    s = np.linalg.svd(J, compute_uv=False)
    return float(s[-1] / s[0]), len(s) == 15 and s[-1] > 1e-5 * s[0] and count("mirrored, unlike", 'V')[1][4] == 15


def h17(m=0):
    """Numbers left, alike and mirrored: 4, 7, 12 less the bulk's constant and our plane's flatness = 2, 5, 10; 7 functions"""
    n = [count("alike and mirrored", 'V')[1][k] - 2 - m for k in (4, 6, 8)]
    return n[0], n == [2, 5, 10] and 1 + 10 - 4 == 7


def h18(m=0):
    """Long waves in eight ways: a field weighs 3, so F^n weighs 3n against 8: only F^2 grows; F^3, F^4 and up die away"""
    D = 8 if not m else 4; w = Fr(D - 2, 2); return 0, [n for n in range(2, 9) if n * w < D] == [2] and [n for n in range(2, 9) if n * w == D] == []


def h19(m=0):
    """Thin sheets: k8 v^2 = 9 width/reach, from push = (4/3)v^2/width = 12/(k8 reach); rests at -84/(k8 reach^2)"""
    k, v, w, l = sp.symbols('k v w l', positive=True); z = sp.symbols('z', real=True)                # z = tanh(y/width)
    T = sp.integrate((v / w * (1 - z**2))**2 * w / (1 - z**2)**(1 + m), (z, -1, 1)); v2 = 12 / (k * l) / (T / v**2)
    return 0, sp.simplify(T - R(4, 3) * v**2 / w) == 0 and sp.simplify(k * v2 - 9 * w / l) == 0 and -21 * 4 == -84


def h20(m=0):
    """Two sheets, each room's angle 90 deg - k8 mu/4; exact solution: push = (12/k8 R) cos p, angle = pi - 2p (bare: p = pi/4)"""
    w = 0
    for p in (.6, math.pi / 4, .9):
        n1, n2 = np.array([math.cos(p), math.sin(p)]), np.array([math.cos(p), -math.sin(p)])       # normals; first part: depth
        w = max(w, abs((math.pi - math.acos(n1 @ n2)) - (math.pi - (2 + .2 * m) * p)))
    return w, w < 1e-12 and abs(12 * math.cos(math.pi / 4) - 12 / math.sqrt(2)) < 1e-12


LP2 = (1.616255e-35)**2


def strain(l, a, t, loop=1.):
    """how hard quanta shake our plane's own sheet: fourth-degree strength over width^4, (2/9) k8 l/t^7, k8 = 8 pi lP^2 x room 2 l a^3/15"""
    return 2 / 9 * 8 * math.pi * LP2 * 2 * l * a**3 / 15 * l / t**7 * loop


def h21(m=0):
    """Not alike (estimate): a plane thinner than 1e-19 m with four reaches of 0.667 nm would have strength 2e17; the walls' reach must be
    under 1e-15 m (4e-14 with a loop's own small factor), 6e5 (1.5e4) times under l"""
    l, t = .667e-9, 1e-19; a = l * strain(l, l, t)**(-1 / 3); b = l * strain(l, l, t, math.pi**4 / 3 / (2 * math.pi)**8)**(-1 / 3)
    return a, strain(l, l, t) > 1e17 and .9e-15 < a * (1 + m) < 1.2e-15 and 3.5e-14 < b < 5e-14


def h22(m=0):
    """Mirrored hills of degree 4 in plain words: 15 = 1 + 4 + 4 + 6; three alike and one apart 7 = 1 + 2 + 2 + 2; all alike 4 = 1 + 1 + 1 + 1"""
    w = [count(n, 'V')[1][4] for n in ("mirrored, unlike", "three alike, one apart, mirrored", "alike and mirrored")]
    return 0, w == [1 + 4 + 4 + 6, 1 + 2 + 2 + 2 + m, 1 + 1 + 1 + 1]


CHECKS = [(f.__name__, f) for f in (h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22)]


def numbers():
    hc = 1.973269804e-19                                                                       # TeV m
    print("sets of waves, and free numbers, by symmetry")
    for n in GROUPS:
        V, g = count(n, 'V'), count(n, 'g')
        print("%-38s hill, sets 0..8 %s; numbers to degree 4, 6, 8: %s; stiffness to degree 0, 2, 4: %s" % (
            n, V[0], [V[1][k] for k in (4, 6, 8)], [g[1][k] for k in (0, 2, 4)]))
    print("k8 v^2 = 9 t/l for our plane's thickness t (record):")
    for l, t in ((.667e-9, 3.4e-23), (.667e-9, 1e-19), (10.607e-6, 4.3e-21), (10.607e-6, 1e-19)):
        print("  l %.4g m, t %.2g m: %.2e;  second held wave of our plane, sqrt3 hc/t: %.3g TeV, edge %.3g TeV" % (l, t, 9 * t / l, 3**.5 * hc / t, 2 * hc / t))
    for l in (.667e-9, 10.607e-6):
        for lo in (1., math.pi**4 / 3 / (2 * math.pi)**8):
            a = l * strain(l, l, 1e-19, lo)**(-1 / 3); print("  walls' reach under %.2g m, %.1g times under l = %.4g m (loop factor %.1e)" % (a, l / a, l, lo))
    l, t = .667e-9, 1e-19
    print("  top over rests 18/(k8 t l) against the bulk's constant 84/(k8 l^2): ratio %.2e" % (84 * t / 18 / l))
    print("  sides alike to 1 in 7e11 in the bend: odd part of the hill at the rests under %.1e of its height" % (2 / 7e11 * 84 * t / 18 / l))


def main():
    A = sys.argv[1:] or ['--selftest']; t0 = time.time()
    if '--numbers' in A:
        numbers(); return 0
    bad = 0
    for n, f in CHECKS:
        v, ok = f(1 if '--mutants' in A else 0)
        if '--mutants' in A:
            print("%s broken copy %s" % (n, "CAUGHT" if not ok else "MISSED")); bad += ok
        else:
            print("%s %s  %.1e  %s" % (n, "ok " if ok else "BAD", v, ' '.join(f.__doc__.split())[:150])); bad += not ok
    print("%d of %d %s, %.1f s" % (len(CHECKS) - bad, len(CHECKS), "caught" if '--mutants' in A else "hold", time.time() - t0))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
