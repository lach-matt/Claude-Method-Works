#!/usr/bin/env python3
"""CHECK-LOOPS-981: the second reader's own sums on arXiv 2612.10509v3 and on LOOPS-981.md. Moving frames, and numbers by
finite steps; nothing taken from loops_981.py. Eight times pi times G is one, as in the paper's (16) to (18).
Shape: ds^2 = -(dt - A dphi)^2 + K dr^2 + r^2 dphi^2 + dz^2, A = a r^2 q, q = e^(-al t/2), K = r0 (b1 + b2 q^2).
--selftest: c01 to c13; --mutants: each with one false input, which must fail; --words: form of the page."""
import math
import os
import random
import re
import sys
import mpmath as mp
import sympy as sp

t, r, a, al, r0, b1, b2 = sp.symbols("t r a alpha r0 b1 b2", positive=True)
q = sp.exp(-al * t / 2)
B = b1 + b2 * q ** 2
A, K = a * r ** 2 * q, r0 * B
N, OUT, _M = range(4), {}, {}
ETA = (-1, 1, 1, 1)
sm = sp.simplify


def frames():
    """Einstein's tensor in the frame of one who rests: e0 = d_t, e1 = d_r/sqrt K, e2 = (d_phi + A d_t)/r, e3 = d_z"""
    if _M: return _M["F"], _M["G"]
    V = sp.Matrix([[1, 0, 0, 0], [0, 1 / sp.sqrt(K), 0, 0], [A / r, 0, 1 / r, 0], [0, 0, 0, 1]])
    W = V.inv().T
    d = lambda p, f: V[p, 0] * sp.diff(f, t) + V[p, 1] * sp.diff(f, r)
    C = [[[sm(sum(W[c, m] * (d(p, V[s, m]) - d(s, V[p, m])) for m in N)) for c in N] for s in N] for p in N]
    low = lambda c, p, s: ETA[c] * C[p][s][c]
    G = [[[sm(ETA[c] * (low(c, p, s) - low(p, s, c) + low(s, c, p)) / 2) for s in N] for p in N] for c in N]

    def riem(c, s, m, n):
        x = d(m, G[c][n][s]) - d(n, G[c][m][s])
        return x + sum(G[c][m][e] * G[e][n][s] - G[c][n][e] * G[e][m][s] - C[m][n][e] * G[c][e][s] for e in N)
    Ric = sp.Matrix(4, 4, lambda s, n: sm(sum(riem(c, s, c, n) for c in N)))
    S = sm(sum(ETA[i] * Ric[i, i] for i in N))
    F = (Ric - sp.diag(*ETA) * S / 2).applyfunc(sm)
    _M["F"], _M["G"] = F, (W.T * F * W).applyfunc(sm)
    return _M["F"], _M["G"]


def num(v, frame=True):
    """the frame tensor in numbers; v = (t, r, a, al, r0, b1)"""
    if "f" not in _M: _M["f"] = sp.lambdify((t, r, a, al, r0, b1, b2), frames()[0].tolist(), "math")
    return _M["f"](*v, 1 - v[5])


def ray(v, n=72):
    """the least that a ray meets, over all ways in the plane r, phi and out of it"""
    M, best = num(v), 1e99
    for i in range(n // 2 + 1):
        th = math.pi * i / n
        for j in range(n):
            p = 2 * math.pi * j / n; k = (1, math.cos(th) * math.cos(p), math.cos(th) * math.sin(p), math.sin(th))
            best = min(best, sum(M[x][y] * k[x] * k[y] for x in N for y in N))
    return best


def c01(m=0):
    """(17) is right; (16) and the first bracket of (18) lack one e^(-al t), so both are right at t = 0 only; T01 is
    not told"""
    G = frames()[1]; x = q ** 2; L = 3 * b1 + 2 * b2 * x; y = 1 if m else x
    ok = sm(G[0, 0] - a ** 2 * x * (12 * B - al ** 2 * r0 * b2 * r ** 2 * L * y) / (4 * r0 * B ** 2)) == 0
    ok &= sm(G[1, 1] - a ** 2 * x / 2 * (2 + al ** 2 * r0 * r ** 2 * B)) == 0
    ok &= sm(G[0, 2] - a * r ** 2 * q / (4 * r0 * B ** 2) * (a ** 2 * x * (al ** 2 * r0 * b2 * r ** 2 * L * y - 12 * B)
                                                             + al * r0 * sp.diff(B, t) * (2 * b1 + b2 * x))) == 0
    return bool(ok and sm(G[0, 1] + al * x * (b2 + a ** 2 * r ** 2 * L) / (2 * r * B)) == 0)


def c02(m=0):
    """the same by finite steps on the bare shape, in numbers with 50 places, at three spots"""
    mp.mp.dps = 50; rnd = random.Random(981); h = mp.mpf("1e-9")

    def met(X, p):
        aa, ll, rr, bb = p; Q = mp.exp(-ll * X[0] / 2); Aa = aa * X[1] ** 2 * Q
        return mp.matrix([[-1, 0, Aa, 0], [0, rr * (bb + (1 - bb) * Q ** 2), 0, 0], [Aa, 0, X[1] ** 2 - Aa ** 2, 0],
            [0, 0, 0, 1]])

    def gam(X, p):
        gi = met(X, p) ** -1; D = []
        for k in N:
            if k > 1: D.append(mp.zeros(4)); continue
            U, V = list(X), list(X); U[k] += h; V[k] -= h; D.append((met(U, p) - met(V, p)) / (2 * h))
        return [[[sum(gi[i, l] * (D[k][l, j] + D[j][l, k] - D[l][j,
            k]) for l in N) / 2 for k in N] for j in N] for i in N]
    for _ in range(3):
        p = [mp.mpf(rnd.uniform(.4, 1.5)) for _ in range(3)] + [mp.mpf(rnd.uniform(.1, .45))]
        X = [mp.mpf(rnd.uniform(.2, 2)), mp.mpf(rnd.uniform(.3, 3)), mp.mpf(0), mp.mpf(0)]
        G0, dG = gam(X, p), []
        for k in N:
            if k > 1: dG.append(None); continue
            U, V = list(X), list(X); U[k] += h; V[k] -= h; P, Q = gam(U, p), gam(V, p)
            dG.append([[[(P[i][j][l] - Q[i][j][l]) / (2 * h) for l in N] for j in N] for i in N])
        dd = lambda k, i, j, l: dG[k][i][j][l] if k < 2 else 0
        R = mp.matrix(4, 4)
        for j in N:
            for l in N:
                R[j, l] = sum(dd(i, i, j, l) - dd(l, i, j, i) + sum(G0[i][i][e] * G0[e][j][l] - G0[i][l][e] * G0[e][j][i]
                                                                  for e in N) for i in N)
        g = met(X, p); gi = g ** -1; S = sum(gi[i, j] * R[i, j] for i in N for j in N)
        sub = {t: sp.Float(str(X[0]), 40), r: sp.Float(str(X[1]), 40), a: sp.Float(str(p[0]), 40),
            al: sp.Float(str(p[1]), 40),
               r0: sp.Float(str(p[2]), 40), b1: sp.Float(str(p[3]), 40), b2: sp.Float(str(1 - p[3]), 40)}
        for i in N:
            for j in N:
                want = mp.mpf(str(frames()[1][i, j].subs(sub).evalf(30)))
                if abs(R[i, j] - g[i, j] * S / 2 * (1 + m * mp.mpf("1e-3")) - want) > 1e-10: return False
    return True


def c03(m=0):
    """beyond the edge around is time, yet t stays time as well; phi's own moments never lie across time, r's in a
    hole do"""
    g = sp.Matrix([[-1, 0, A, 0], [0, K, 0, 0], [A, 0, r ** 2 - A ** 2, 0], [0, 0, 0, 1]]); h = g.inv().applyfunc(sm)
    w = a * r * q; M = sp.Symbol("M", positive=True)
    ok = sm(g[2, 2] - r ** 2 * (1 - w ** 2)) == 0 and g[0, 0] == -1 and sm(h[2, 2] - (1 - 2 * m * w ** 2) / r ** 2) == 0
    ok = ok and sm(h[0, 0] + 1 - w ** 2) == 0
    fall = sp.Matrix([[-(1 - 2 * M / r), sp.sqrt(2 * M / r)], [sp.sqrt(2 * M / r), 1]]).inv()  # a hole, falling clocks
    return bool(ok and sm(fall[1, 1] - (1 - 2 * M / r)) == 0 and fall[1, 1].subs({r: M}) < 0)


def turn(T, R, aa, ll, n=4000):
    """one round against the matter's turn at the speed of light, step by step"""
    f = lambda T: R - aa * R * R * math.exp(-ll * T / 2); h = 2 * math.pi / n; s = T
    for _ in range(n):
        k1 = f(s); k2 = f(s + h * k1 / 2); k3 = f(s + h * k2 / 2); k4 = f(s + h * k3); s += h * (k1 + 2 * k2 + 2 * k3
            + k4) / 6
    return s - T


def c04(m=0):
    """eq. (8) is right (steps against formula), and its sign changes at the edge"""
    f = lambda T, R, aa, ll: 2 * math.pi * R + 2 / ll * math.log(1 - (1 + m) * aa * R * math.exp(-ll * T / 2) * (1
        - math.exp(-math.pi * ll * R)))
    P = [(0, .5, 1, .1), (.7, 1.3, 1, .3), (2, 1.1, 1, .1), (1, 2, .9, .05)]
    e = math.exp(.35)
    return all(abs(turn(*p) - f(*p)) < 1e-8 for p in P) and turn(.7, .99 * e, 1, 1.0) > 0 > turn(.7, 1.01 * e, 1, 1.0)


def c05(m=0):
    """no fading: the shape of Som and Raychaudhuri (1968) round a string; weak, null, strong and dominant condition
    all hold"""
    k, R = sp.symbols("k R", positive=True)  # k = r0: r = R/sqrt k, string's share 1/sqrt k, turn W = a/sqrt k
    s, W = 1 / sp.sqrt(k), a / sp.sqrt(k)
    same = sm(a * (R / sp.sqrt(k)) ** 2 - s * W * R ** 2) == 0 and sm((R / sp.sqrt(k)) ** 2 - s ** 2 * R ** 2) == 0
    F = sm(frames()[0].subs(al, 0).subs(b2, 1 - b1) * r0 / a ** 2)
    p = [F[i, i] for i in N]; dust, field = sp.diag(2, 0, 0, 0), sp.diag(1 + m, 1, 1, -1)
    ec = p[0] >= 0 and all(p[0] + x > 0 for x in p[1:]) and all(abs(x) <= p[0] for x in p[1:]) and sum(p) > 0
    return bool(same and F == dust + field and ec)


def c06(m=0):
    """no fading and no string (r0 = 1): every spot is like every other, so a loop runs through each, the axis too"""
    T, x, y = sp.symbols("T x y", real=True); X = (T, x, y); th = sp.Matrix([1, a * y, -a * x])
    g = -th * th.T + sp.diag(0, 1, 1)
    for k in ((a * y, 1, 0), (-(1 + m) * a * x, 0, 1), (1, 0, 0)):
        L = sp.Matrix(3, 3, lambda i, j: sum(k[c] * sp.diff(g[i, j], X[c]) + g[c, j] * sp.diff(k[c], X[i]) + g[i,
            c] * sp.diff(k[c], X[j])
                                             for c in range(3)))
        if sp.expand(L) != sp.zeros(3): return False
    return True


def gets_out(s, k, b, h=.02):
    """quickest way out from the axis, s = al t/2, sin u = r over the edge; ds = cos^2 u dl. Does it get to the edge?"""
    d = lambda s: k / math.sqrt(b * math.exp(2 * s) + 1 - b); u = 0.
    f = lambda u, s: (d(s) - math.sin(u) * math.cos(u), math.cos(u) ** 2)
    while True:
        p1, w1 = f(u, s); p2, w2 = f(u + h * p1 / 2, s + h * w1 / 2); p3, w3 = f(u + h * p2 / 2, s + h * w2 / 2)
        p4, w4 = f(u + h * p3,
            s + h * w3); u += h * (p1 + 2 * p2 + 2 * p3 + p4) / 6; s += h * (w1 + 2 * w2 + 2 * w3 + w4) / 6
        if u >= math.pi / 2: return True
        if d(s) <= .5 and u < math.pi / 4: return False


def last(aa, ll, rr, b):
    """al t of the last moment at which light from the axis still gets to the loops"""
    lo, hi = -15., 15.
    for _ in range(34):
        c = (lo + hi) / 2; lo, hi = (c, hi) if gets_out(c, 2 * aa / ll / math.sqrt(rr), b) else (lo, c)
    return 2 * lo


def c07(m=0):
    """the last moment hangs on r0: al t = 4.857 and -0.556 at r0 = 1/0.3 (the page's), 6.066 and +1.234 at r0 = 1;
    b1 = 0.3"""
    v = [last(1, .1, 1 / .3, .3), last(1, 1, 1 / .3, .3), last(1, .1, 1, .3), last(1, 1, 1, .3)]
    OUT["last"] = [round(x, 3) for x in v]
    # never from the axis, at any time, if al sqrt(r0 b2) >= 4 a
    k = lambda f: gets_out(-14., .5 * f * math.sqrt(.7), .3)
    return all(abs(x - y) < 2e-3 for x, y in zip(v, (4.857, -.556 + m, 6.066, 1.234))) and k(1.1) and not k(.999)


def c08(m=0):
    """near the axis some ray meets less than nought at every moment (exact), while one who rests there reads more
    than nought"""
    F = frames()[0]; lim = sp.limit(r * (F[0, 0] + F[1, 1] + 2 * F[0, 1]), r, 0)
    ok = sm(lim + al * b2 * q ** 2 / (sp.sqrt(r0) * B ** sp.Rational(3, 2)) * (1 - 2 * m)) == 0
    ok = ok and sm(sp.limit(F[0, 0], r, 0) - 3 * a ** 2 * q ** 2 / (r0 * B)) == 0
    # b2 = 0, only the turn fades: below nought for 2 < u < 4, u = al sqrt(r0) r, at each moment
    u = sp.Symbol("u", positive=True)
    S = sm((F[0, 0] + F[1, 1] + 2 * F[0, 1]).subs(b2, 0).subs(b1, 1).subs(r, u / (al * sp.sqrt(r0))) * r0 / (a * q) ** 2)
    return bool(ok and sm(S - (u - 2) * (u - 4) / 2) == 0)


def c09(m=0):
    """late, below nought well inside the edge too: a = 1, al = 0.1, r0 = 1/0.3, b1 = 0.3, al t = 10 (edge 148)"""
    v = lambda R: ray((100., R, 1., .1, 1 / .3, .3)); OUT["late"] = {R: float("%.2g" % v(R)) for R in (.03, 1, 10, 20,
        50, 140)}
    lo = v(.03) < 0 and v(1) > 0 and v(10) > 0 and all(v(R) < 0 for R in (20, 50, 100, 140))
    return lo and v(12 if not m else 20) > 0


def c10(m=0):
    """one reading of 'exclusively' holds: the weight at rest is < 0 only beyond the edge, always, just if al sqrt(r0
    b2) <= 2 a"""
    x = sp.Symbol("x", positive=True); w2 = 12 * (b1 + b2 * x) / (al ** 2 * r0 * b2 * (3 * b1 + 2 * b2 * x)) * a ** 2
    # nought there, r over the edge squared = w2
    ok = sm(frames()[1][0, 0].subs(r, sp.sqrt(w2.subs(x, q ** 2)) / (a * q))) == 0
    ok = ok and sm(sp.limit(w2, x, 0) - 4 * a ** 2 / (al ** 2 * r0 * b2)) == 0
    up = sp.factor(sp.diff(w2, x) * (3 * b1 + 2 * b2 * x) ** 2 * al ** 2 * r0 / a ** 2)
    # by (16) as printed, late: it stays put
    own = 2 / .1 * math.sqrt(3 / (.7 / .3 * 3)); edge = math.exp((10 if not m else 1) / 2)
    return bool(ok and sm(up - 12 * b1) == 0 and own < edge)


def c11(m=0):
    """a string heavier than nothing is there from the first: (1 - 1/sqrt K)/4G falls all the while, by just what
    flows outward"""
    mu = 2 * sp.pi * (1 - 1 / sp.sqrt(K))  # times 1/(8 pi G)
    F = frames()[0]; out = sp.limit(-2 * sp.pi * r * F[0, 1], r, 0)  # T^(0 1) = - T_(0 1)
    v = {a: 1, al: 1, r0: 4, b1: sp.Rational(3, 10), b2: sp.Rational(7, 10)}
    return bool(sm(sp.diff(mu, t) + out * (1 - 2 * m)) == 0 and out.subs(v).subs(t, 1) > 0 and mu.subs(v).subs(t,
        0) > sp.limit(mu.subs(v), t, sp.oo) > 0
                and mu.subs({**v, r0: 1}).subs(t, 0) == 0 > mu.subs({**v, r0: 1}).subs(t, 1))


def c12(m=0):
    """no round way at one distance is a free fall beyond half the edge, fading or not (exact); so the runner needs a
    rocket"""
    f, g = sp.symbols("f g", real=True); L = -(f - A * g) ** 2 + r ** 2 * g ** 2
    sol = sp.solve(sp.diff(L, r) / g, f)[0]; val = sm(L.subs(f, sol) / g ** 2)
    return sm(val - (r ** 2 - (1 + m) / (2 * a * q) ** 2)) == 0


def c13(m=0):
    """who carries no turn goes round the runner's way: dphi/dt = -A/(r^2 - A^2); so 'against the drag' is 'against
    the matter's turn'"""
    w = sp.Symbol("w"); no = sp.solve((r ** 2 - A ** 2) * w + A, w)[0]; curl = sp.diff(A, r) / r
    return bool(no.subs({a: 1, al: 1, t: 0, r: sp.Rational(1, 2)}) * (1 - 2 * m) < 0 < curl.subs({a: 1, al: 1, t: 0}))


SUMS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13]


def main(o):
    if o == "--words":
        L = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CHECK-LOOPS-981.md"),
            encoding="utf8").read().rstrip("\n")
        n = len(L.split("**For M, in plain words.**")[1].split()); L = L.split("\n")
        bad = [i + 1 for i, x in enumerate(L) if len(x) > 121 and x[:1] != "|"]
        page = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "LOOPS-981.md"),
            encoding="utf8").read()
        old = [o for x in L if x[:1] == "|" for o in re.findall("«([^»]*)» → ", x) if o != "old"]
        miss = [o for o in old if page.count(o) != 1]
        print("lines", len(L), "too long", bad, "last", n, "quotes", len(old), "not once", miss)
        return bool(bad or miss or len(L) > 50 or n > 90)
    good = 0
    for f in SUMS:
        ok = bool(f(1)) if o == "--mutants" else bool(f())
        ok = not ok if o == "--mutants" else ok; good += ok
        print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, f.__doc__ if o != "--mutants" else "false input "
            "caught" if ok else "NOT caught"))
    print(OUT); print("%s %d/%d" % (o[2:], good, len(SUMS))); return good != len(SUMS)


if __name__ == "__main__":
    sys.exit(int(main((sys.argv[1:] or ["--selftest"])[0])))
