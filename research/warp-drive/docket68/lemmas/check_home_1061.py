#!/usr/bin/env python3
"""check_home_1061.py: the second reader's own sums on SAMESTATE-1061 (A) and TRUEMIRROR-1061 (B), and on M's 1065. Own code; amounts only.
exact: c04 c05 c07 c08 c09 c10 c13 c14   computed: c01 c02 c03 c11 c12 c15   estimate: c06   words and form: c16
python3.11 -B check_home_1061.py --selftest | --mutants | --lean | --words"""
import itertools, math, os, re, subprocess, sys, tempfile, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sympy as sp
from functools import lru_cache, reduce
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); LEAN = "/root/sci/bin/lean/lean"; PI = math.pi
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
G4, C, HB, MU0, EV = 6.6743e-11, 299792458.0, 1.054571817e-34, 4e-7 * PI, 1.602176634e-19
LP2, ELLS, BODY = HB * G4 / C**3, (0.667e-9, 10.607e-6), 2.5e28
near = lambda a, b, t=.02: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
read = lambda p: open(p, encoding="utf8").read()

# ---- 1, 2: an uneven hill with gravity in all eight directions, by a road that solves no second slope: theta' and the clocks' bend both come from one function W of the angle
F2 = .3
hill = lambda t: (1 - np.cos(t)) * (1 + .55 * np.sin(t) + .25 * np.cos(2 * t) + .2 * np.sin(3 * t))
def turn(floor, step=0.):
    """V = -floor + hill + step * (smooth 0 to 1 over the turn); V = W_t^2/(2 f^2) - 7 W^2/12; clocks' slope -W/6. Starts at rest with bend k = W/6 on the near side; returns W at the end of the turn"""
    V = lambda t: -floor + hill(t) + step * (t / (2 * PI))**2 * (3 - t / PI); w0 = math.sqrt(12 * floor / 7); h = 1e-3; V2 = 2 * (V(h) - V(0)) / h**2; f2 = F2 * F2
    a = (-7 / 6 * f2 * w0 + math.sqrt((7 / 6 * f2 * w0)**2 + 4 * V2 * f2)) / 2; e = 1e-4
    s = solve_ivp(lambda t, W: [F2 * math.sqrt(max(2 * V(t) + 7 / 6 * W[0]**2, 0))], (e, 2 * PI - 1e-6), [-w0 + a * e * e / 2], rtol=1e-11, atol=1e-13); return w0, s.y[0, -1], math.sqrt(12 * max(floor - step, 0) / 7)
def c01(m=0):
    """home after a full turn: whatever the hill between, the far bend is the near one; a hill that counts the turn parts them by the rule 21 (k1^2 - k2^2) = step"""
    out = []
    for step in (0., .05 * (1 - m)):
        fl = brentq(lambda v: (lambda r: r[1] - r[2])(turn(v, step)), step + 1e-3, 30, xtol=1e-12); w0, w1, _ = turn(fl, step); out.append((w0 / 6, w1 / 6))
    (a, b), (c, d) = out; return near(a, b, 1e-6) and abs(c - d) > 5e-3 and near(21 * (c * c - d * d), .05, 1e-4), "home %.6f; %.6f. Counted %.6f; %.6f" % (a, b, c, d)

# ---- 3: what a thin sheet does to a hole that isn't in its middle
def pull(off, b=0., X=300., D=5, tol=1e-9):
    """a sheet with lines b meets a round hole of radius 1 at height off; returns (force back on the hole in s r^(D-3) x ball's skin, height far off). D directions in all"""
    n = D - 3; A = lambda q: q**(n / 2) * (1 + (b * b / (2 * q * q) if b else 0)); dA = lambda q: n / 2 * q**(n / 2 - 1) * (1 + (b * b / (2 * q * q) if b else 0)) - (b * b * q**(n / 2 - 3) if b else 0); t0 = math.acos(off)
    F = lambda R: 1 - R**(3. - D)
    def vel(R, t, p): a = A((R * math.sin(t))**2); f = F(R); return p / (f * R * R * a) / math.sqrt(max(1 - p * p / (a * a * f * R * R), 1e-300))
    def rhs(R, y): t, p = y; v = vel(R, t, p); q = (R * math.sin(t))**2; return [v, dA(q) * 2 * R * R * math.sin(t) * math.cos(t) * math.sqrt(1 + F(R) * R * R * v * v)]
    q = math.sin(t0)**2; v0 = 2 * dA(q) * math.sin(t0) * math.cos(t0) / ((D - 3) * A(q)); e = 1e-7; s = solve_ivp(rhs, (1 + e, X), [t0 + v0 * e, (D - 3) * A(q) * v0 * e], rtol=tol, atol=tol * 1e-3)
    R, (t, p) = s.t[-1], s.y[:, -1]; z = R * math.cos(t); dz = math.cos(t) - R * math.sin(t) * vel(R, t, p); return dz * R**n, z + dz * R / n
def c02(m=0):
    """a sheet x off the middle pushes the hole off by (1/3) x (the tide's square summed along the sheet) x^3, and a layer does what a stack of sheets does, <(x + z)^3>: 4/15 in five directions, as A has it; 35/48 in all eight"""
    r = sp.Symbol("r", positive=True); ok = True; out = []
    for D in (5, 8):
        n = D - 3; E = [-sp.Rational(n, 2) / r**(D - 1)] * 2 + [1 / r**(D - 1)] * (D - 3); own = sp.integrate(r**n * sum(x * x for x in E), (r, 1, sp.oo)) / (3 + m); got = [pull(x, 0., 24. if D == 8 else 300., D, 1e-12) for x in (.05, .1)]; num = [-f / z**3 for f, z in got]
        ok &= sum(E) == 0 and own == {5: sp.Rational(4, 15), 8: sp.Rational(35, 48)}[D] and all(near(float(own), x, .01) for x in num); out.append("%d: %s, solved %.4f" % (D, own, num[0]))
    return ok, "; ".join(out)
def c03(m=0):
    """with a hold 3 A z0^2 x, thickness w, third power g w^3 and a steady pull c the hole finds a place of rest just if A g w^3 + c < 2 A (z0^2 - w^2)^(3/2). So A's rule w^2 (1 + 0.63 g^(2/3)) < 5S/4 is right, and the thickness's own push 3 w^2 x was left out of k26"""
    ok = True; z0 = 1.
    for w, g, c in ((0, 0, 1.9), (0, 0, 2.1), (.5, 1, 1.1), (.5, 1, 1.25), (.7, 2, .01), (.7, 2, .1), (.9, .1, .05), (.9, .1, .12)):
        x = np.linspace(-3, 3, 600001); f = x**3 + 3 * w * w * x + g * w**3 + c - 3 * z0**2 * x; rest = bool(((f[:-1] > 0) & (f[1:] <= 0)).any()); ok &= rest == (g * w**3 + c < (2 + m) * (z0**2 - w * w)**1.5)
    return ok, "eight layers by search, all as the rule"
def radius(N, l): return (4 * N * math.log(2) * LP2 * l / (2 * PI**2))**(1 / 3)
def unit(l): r = radius(BODY, l); return math.sqrt(3 * C**4 / (4 * PI * G4 * l * l) * 2 * MU0 / 2) / (2 * PI * HB / EV / (4 * PI * r * r))       # lines for b = 1
def c06(m=0):
    """B's own layer at the far end is 6.4e-20 m thick: bare nothing holds the hole in it, even or not (z0 = 6.7e-22 m), so B's bound on its lean, 0.006, bounds nothing there. Lines do it: 30,300; a lean then costs lines, and no mirror. Near, 5.1e-22 m: bare it bears lopsidedness 2.3"""
    r = [radius(BODY, l) for l in ELLS]; S = [PI / 8 * a / l for a, l in zip(r, ELLS)]; z0 = [a * math.sqrt(1.25 * s) for a, s in zip(r, S)]; w = [PI / math.sqrt(12) * t for t in (5.09e-22, 6.42e-20)]
    b = math.sqrt((.8 * (w[1] / r[1])**2 - S[1]) / .4); N = b * unit(ELLS[1]); g = (((z0[0] / w[0])**2 - 1) / .63)**1.5; few = math.sqrt((.8 * (PI / math.sqrt(12) * 2.2e-20 / r[1])**2 - S[1]) / .4) * unit(ELLS[1])
    return w[1] > 80 * z0[1] and near(N, 30300 * (1 + m), .02) and near(few, 10400, .02) and near(g, 2.35, .03) and near(unit(ELLS[0]), 1.98e9, .01) and near(unit(ELLS[1]), 7.87e7, .01), "z0 %.1e; %.1e m; lines %.0f (record's plane %.0f); near g up to %.2f; b = 1 is %.2e; %.2e lines" % (*z0, N, few, g, unit(ELLS[0]), unit(ELLS[1]))

# ---- 4, 5: mirrors, turns and matter
s1, s2, s3, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2)
cliff = lambda k: [reduce(np.kron, [s3] * j + [a] + [I2] * (k - j - 1)) for j in range(k) for a in (s1, s2)] + [reduce(np.kron, [s3] * k)]
def weight(mirrors, pair, seed=1, m=0):
    """a weight (without fields) for 32 parts that each of the given mirrors leaves alone: charge kept (psi^+ X psi), or a pair of two things of opposite charge (psi^T X psi). Returns the smallest over the largest stretch, or 0, and checks every rule on the result"""
    H = cliff(5); al, be = H[:7], H[7:]; g = np.random.default_rng(seed); X = g.normal(size=(32, 32)) + 1j * g.normal(size=(32, 32)); U = [al[3 + a] @ be[a] for a in range(4)]; t = (lambda M: M.T) if pair else (lambda M: M.conj().T)
    X = X - X.T if pair else X + X.conj().T
    for _ in range(2):
        for a in al: X = (X - t(a) @ X @ a) / 2
        for k in mirrors: X = (X + (1 - 2 * m) * t(U[k]) @ X @ U[k]) / 2
    s = np.linalg.svd(X, compute_uv=False)
    if s.max() < 1e-9: return 0.
    assert all(np.allclose(t(a) @ X, -X @ a) for a in al) and all(np.allclose(t(U[k]) @ X @ U[k], X) for k in mirrors) and np.allclose(X, -X.T if pair else X.conj().T); return s.min() / s.max()
def c04(m=0):
    """quanta's count, closed but for uneven charges. If a weight exists that the mirrors leave alone, the measure can be built with it, and no sign and no count is left, by any shape. Charge kept: for one, two, three mirrors yes, for four no (B's q11). NEW: a pair weight, for matter without charge or for hands that come with a partner
    of opposite charge, is there for all four mirrors at once. So light and the strong force owe nothing; only hypercharge and the weak force, whose hands are uneven, are left open, and only if all four fields come home by mirrors"""
    kept = [weight(range(k), False) > .01 for k in range(5)]; pair = [weight(range(k), True, 1, m if k == 4 else 0) > .01 for k in range(5)]; any3 = all(weight(c, False) > .01 for n in (1, 2, 3) for c in itertools.combinations(range(4), n))
    return kept == [True] * 4 + [False] and pair == [True] * 5 and any3, "charge kept %s; pairs %s" % (kept, pair)
def c05(m=0):
    """B's count by another road, Wu's classes on the nine-shape itself: a1 a2 a3 a4 (a1 + .. + a4)^5 is even on every closed shape whose ways and four lines together bear half-turn matter; with one line in six or three in eight it can be odd"""
    def mons(n): return [x for x in itertools.product(range(n + 1), repeat=4) if sum(x) == n]
    def add(o, k): o ^= {k}; return o
    def sq(i, x):
        o = set()
        for j in itertools.product(*[range(min(i, n) + 1) for n in x]):
            if sum(j) == i and all(math.comb(n, a) % 2 for n, a in zip(x, j)): add(o, tuple(n + a for n, a in zip(x, j)))
        return o
    def mul(P, Q):
        o = set()
        for p in P:
            for q in Q: add(o, tuple(a + b for a, b in zip(p, q)))
        return o
    u = lambda i: tuple(int(j == i) for j in range(4))
    def even(k):
        a = {u(i) for i in range(k)}; e2 = {tuple(x + y for x, y in zip(u(i), u(j))) for i in range(k) for j in range(i)}; M = [x for x in mons(k + 5) if not any(x[k:])]; ix = {x: i for i, x in enumerate(M)}; enc = lambda S: sum(1 << ix[x] for x in S); piv = {}
        def red(v):
            while v and v.bit_length() in piv: v ^= piv[v.bit_length()]
            return v
        for i, v in ((1, a), (2, e2 if not m else set())):
            for x in mons(k + 5 - i):
                if any(x[k:]): continue
                r = red(enc(sq(i, x) ^ mul({x}, v)))
                if r: piv[r.bit_length()] = r
        t = {tuple(int(i < k) for i in range(4))}
        for _ in range(5): t = mul(t, a)
        return red(enc(t)) == 0
    return [even(k) for k in (1, 3, 4)] == [False, False, True], "one line can be odd, three can, four never"
def c07(m=0):
    """A's example, the law from eleven directions in eight: its own term eps rho F F ties the angle to a filling. d(s *F + 2 c rho F) = 0 and dF = 0 across a plane: a four-index field that stands along our own four directions keeps its size f, and its partner through the hidden four steps by 2 c f for each turn. Nought only if f is"""
    w, c, f = sp.symbols("w c f"); rho, g = sp.Function("rho")(w), sp.Function("g")(w); sol = sp.dsolve(sp.diff(g + 2 * c * rho * f * (1 - m), w), g); G = sol.rhs; step = sp.simplify(G.subs(rho, sp.Symbol("r0") + 1) - G.subs(rho, sp.Symbol("r0")))
    return step == -2 * c * f, "step a turn %s" % step
def c08(m=0):
    """B's law: what ends the own field's reach is a charged field that fills the bulk, with energy (n - turn)^2, n its own count round the small way. With n kept it counts the turn, A's first breaker; with n one on it is home. So it has to go through nought once in the layer. Its count, if kept: (reach's weight over the plane's wave)^2 of the hill; for one
    keV against 388 TeV 7e-24, over A's bound of 2.9e-24"""
    n, t = sp.symbols("n t"); e = (n - t)**2; kept = sp.expand(e.subs(t, t + 1) - e); home = sp.expand(e.subs({t: t + 1, n: n + 1 - m}, simultaneous=True) - e); share = (1e3 / 388e12)**2; return kept != 0 and home == 0 and share > 2.9e-24 and near(share, 6.6e-24, .02), "kept: %s; home: 0; share %.1e" % (kept, share)
def c09(m=0):
    """gravity's half turn in (w, y): it is a turning (determinant +1); mirrors with two closed ways or none aren't. The loop's angle and the charge of going round y turn their sign, lines through (w, y) don't; a bend, a strength, a square don't. Hills of matter round the small way fall as 1/n^D: D = 6 with matter held on the two other sheets (B's), 8 if free"""
    J = sp.diag(-1, -1 + 2 * m); F = sp.Matrix([[0, 1], [-1, 0]]); P = sp.Matrix([0, 1]); up = lambda D, n: math.gamma(D / 2) / PI**(D / 2) / n**D
    return J.det() == 1 and J.T * F * J == F and J.T * P == -P and near(up(6, 2) / up(6, 1), 1 / 64, 1e-12) and near(up(8, 2) / up(8, 1), 1 / 256, 1e-12), "second wave 1 in 64 held, 1 in 256 free"
def c10(m=0):
    """B's first point against: its law has both rests equally high, so gravity's bend is one on both sides there and only the field's own weight differs. Two rests of unlike height, with gravity, give the unlike bends that the point needs: c01's second plane does, 0.166 against 0.158. And what such sides add to gravity's first extra pull beside their like twin's: 3a^2, exactly"""
    a, u = sp.symbols("a u"); more = sp.simplify(((u * (1 + a))**3 + (u * (1 - a))**3) / (2 * u) / u**2 - 1) == 3 * a**2; x = sp.Symbol("x"); V = (x**2 - 1)**2 * (1 + x / 3)**2 / 2; return more and V.subs(x, 1) == V.subs(x, -1) + m and sp.diff(V, x, 2).subs(x, 1) != sp.diff(V, x, 2).subs(x, -1), "heights alike, hill's bends 64/9, 16/9"

# ---- 6: M's 1065
def most(b, far=.5):
    """the most lean a that lines b bear: with the hole no more than half a radius from our plane; and at all, its edge kept under b = 1.414"""
    edge = min(math.sqrt(max(1 - b / 1.41421, 0)), .985); half = brentq(lambda o: pull(o, b)[1] - far, .05, .7, xtol=1e-4)
    return tuple(max(8 / PI * pull(o, b)[0] for o in np.linspace(.03, top, 24)) for top in (min(half, edge), edge))
@lru_cache(None)
def trade(): return tuple((b, *most(b)) for b in (.1, .25, .5, .6, .8, 1., 1.1))
def c11(m=0):
    """likeness against lines, solved: the lean that lines bear goes as 0.48 b^3 while b is small, and is 0.08, 0.14, 0.25, 0.36 at b = 0.5, 0.6, 0.8, 1 (half a radius off), 0.78 at the very most: so never a slope. Poles and field go along: 32,000; 260 TeV x sqrt(b), 7.9e27; 4.8e23 T x b"""
    T = trade(); d = {r[0]: r for r in T}; ok = near(d[.1][1], .48e-3, .03) and all(near(d[b][1], v * (1 + m), .05) for b, v in ((.5, .08), (.6, .14), (.8, .25), (1., .36))) and near(d[1.1][2], .78, .02) and max(r[2] for r in T) < 1
    pole = lambda b: (32000 * math.sqrt(b), 260 * math.sqrt(b)); ok &= near(pole(.6)[0], 25000, .02) and near(pole(1.41)[0], 38000, .02)
    return ok, " | ".join("b %.2f: %.1e; %.1e lines, a %.4f (%.2f), poles %.0f; %.0f TeV, %.1e; %.1e T, E left %.2f" % (b, b * unit(ELLS[0]), b * unit(ELLS[1]), h, e, *pole(b), 7.9e27 * b, 4.8e23 * b, b / 1.41) for b, h, e in T)
ROOMS = list(itertools.product((1, -1), repeat=4))
def c12(m=0):
    """sides as wholes. (1) Any layout on the sixteen rooms: here less there is sixteen times the share of our way's own sign. (2) An even layout (s, d, g): turning all four ways over changes the sides and keeps it, so every function of it, roots too, is alike. (3) No share of our sign, but d-parts with another way's p: squares and roots differ. (4) An f puts our sign on the rooms as a p does"""
    g = np.random.default_rng(4); diff = lambda V, f=lambda v: v: sum(s[0] * f(V(s)) for s in ROOMS); c = {A: g.normal() for A in itertools.product((0, 1), repeat=4)}; sg = lambda A, s: math.prod(x for a, x in zip(A, s) if a); ok = abs(diff(lambda s: sum(v * sg(A, s) for A, v in c.items())) - 16 * c[(1, 0, 0, 0)]) < 1e-9
    even = lambda s: -9 + sum(v * sg(A, s) for A, v in c.items() if sum(A) % 2 == m * 1); ok &= all(abs(diff(even, f)) < 1e-9 for f in (lambda v: v, lambda v: v * v, lambda v: math.sqrt(-v), lambda v: math.exp(v)))
    odd = lambda s: -9 + s[1] + s[0] * s[1]; ok &= diff(odd) == 0 and diff(odd, lambda v: v * v) != 0 and abs(diff(odd, lambda v: math.sqrt(-v))) > 1e-3
    fs = lambda s: 2 * s[0]**3 - sum(x * x for x in s) * s[0]; ok &= all(fs(s) == -2 * s[0] for s in ROOMS); return ok, "no p: squares differ by %d; roots by %.4f" % (diff(odd, lambda v: v * v), diff(odd, lambda v: math.sqrt(-v)))
def c13(m=0):
    """an f's half-space mean: the waves round our way, U_l: 4/3 for p, -8/15 for f, nought for s, d, g. So «no p» means: no part that goes as our way's sign, and a p or an f may make one"""
    x = sp.Symbol("x"); h = lambda l: sp.integrate(sp.sin((l + 1) * x) * sp.sin(x), (x, 0, sp.pi / 2)) - sp.integrate(sp.sin((l + 1) * x) * sp.sin(x), (x, sp.pi / 2, sp.pi)); return [h(l) for l in range(5)] == [0, sp.Rational(4, 3), 0, sp.Rational(-8, 15) * (1 - m), 0], "0, 4/3, 0, -8/15, 0"
def c14(m=0):
    """one thing over both positions. Gravity's wave along a way with any two bends over nought is held, without a cut, so an s: it asks no likeness, only that both sides fall off; its shares go as one over the bend. A piece of matter shared by two planes asks the two levels alike to some e^-(distance over its width)"""
    shares = []
    for a in (0, .5, .78):
        k1, k2 = 1 + a, 1 - a; I = [quad(lambda y: math.exp(-2 * k * y), 0, 200)[0] for k in (k1, k2)]; shares.append(I[1] / sum(I)); assert near(I[1] / sum(I), k1 / (k1 + k2), 1e-6)
    lesser = lambda d: (1 - d / math.hypot(d, 1)) / 2; return near(shares[2], .89, .01) and near(lesser(2), .0528, .01) and lesser(100) < 3e-5 + m * -1, "share of the weaker side %s; levels unlike by 2; 100 times the split: lesser share %.3f; %.1e" % (", ".join("%.2f" % s for s in shares), lesser(2), lesser(100))
def c15(m=0):
    """which set of givens asks least. Worlds as numbers (lean, thickness, lines, home or not; home makes the lean nought): like sides with enough lines lie inside «drawn back harder than all that draws off», and never the other way; home lies inside like sides"""
    W = [(a, t, n, h) for a in range(4) for t in range(3) for n in range(7) for h in (0, 1) if not (h and a)]; held = {w for w in W if w[0] + w[1] < w[2]}; like = {w for w in W if w[0] == 0 and w[1] < w[2]}; home = {w for w in W if w[3] and w[1] < w[2]}
    return home < like < held and (len(held) > len(W)) == bool(m), "of %d worlds: home %d, like %d, held %d" % (len(W), len(home), len(like), len(held))

# ---- words and form
def rows(): return [x.split("\t") for x in read(os.path.join(HERE, "..", "CHECK-HOME-1061.tsv")).rstrip("\n").split("\n")][1:]
def c16(m=0):
    """every old text stands once in its file, for the register's words with what the .tsv says of a second place; the page keeps its form"""
    bad = []; t = read(os.path.join(HERE, "..", "CHECK-HOME-1061.md")); own = [x for x in t.rstrip("\n").split("\n") if not x.startswith("|")]; bad += ["lines %d" % len(own)] * (len(own) > 120 - 110 * m) + ["long %d: %s" % (len(x), x[:40]) for x in own if len(x) > 121]
    for r in rows():
        if len(r) != 7: bad.append("cells %s" % r[0]); continue
        n, f, kind, old, new, why, became = r
        if kind not in ("page", "record", "register (M's yes)", "map", "no"): bad.append("kind " + n)
        if kind in ("page", "no") or not old or became.startswith("carried"): continue                  # since 1066 the old words are gone
        p = os.path.join(D68, f); k = read(p).count(old.replace("¦", "\t")) if os.path.exists(p) else -1; want = int(re.search(r"stands (\d+) times", why).group(1)) if "stands " in why and "times" in why else 1
        flat = lambda s: " ".join(s.replace("¦", "\t").split())
        if k != want and flat(new) in flat(read(p)): continue                                             # carried since
        if k != want: bad.append("%s %s: %d x %s" % (n, f, k, old[:50]))
    return not bad, "; ".join(bad) or "%d lines, %d rows, old texts found" % (len(own), len(rows()))

CHECKS = [v for n, v in sorted(globals().items()) if re.fullmatch(r"c\d\d", n)]
FALSE = [("lean + thick < lines := by", "lean + thick < thick := by"), ("¬ (lean = 0) :=", "lean = 0 :=".replace("lean = 0", "(lean = 0 ∧ lean ≠ 1)")), ("(even : ∀ s < 16, V (s ^^^ 15) = V s)", "(even : ∀ s < 16, V (s ^^^ 1) = V s)"), ("side (fun s => noP s * noP s) ≠ 0", "side (fun s => noP s * noP s) = 0"),
         ("∀ w < 8, ∃ a < 4, turned w a = true", "∀ w < 8, ∃ a < 1, turned w a = true"), ("(h : f ≠ 0)", "(h : f = 0)")]
def lean(text=None):
    p = os.path.join(HERE, "CheckHome1061.lean"); t = read(p) if text is None else text
    if text is not None: p = os.path.join(tempfile.gettempdir(), "broken_home_%d.lean" % os.getpid()); open(p, "w", encoding="utf8").write(t)
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55); ok = r.returncode == 0 and "error" not in r.stdout and not re.search(r"\bsorry\b|\baxiom\b", t)
    if text is None and not ok: print(r.stdout[:2500], r.stderr[:500])
    if text is not None: os.remove(p)
    return ok
def main(a):
    rc = 0; part = [x for x in a if re.fullmatch(r"c\d\d", x)]; run = [f for f in CHECKS if not part or f.__name__ in part]
    if "--selftest" in a or "--words" in a or not a:
        for f in run if "--words" not in a else (c16,):
            t = time.time()
            try: ok, msg = f()
            except Exception as e: ok, msg = False, "%s: %s" % (type(e).__name__, e)
            rc += not ok; print("%s %s %4.1f s  %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t, msg))
    if "--mutants" in a:
        n = 0
        for f in run:
            try: ok = f(1)[0]
            except Exception: ok = False
            n += not ok; rc += bool(ok); print("%s %s" % (f.__name__, "NOT caught" if ok else "caught"))
        print("%d broken copies caught of %d" % (n, len(run)))
    if "--lean" in a:
        ok = lean(); rc += not ok; print("Lean", "clean" if ok else "FAILS"); t = read(os.path.join(HERE, "CheckHome1061.lean"))
        for x, y in FALSE:
            if x not in t: rc += 1; print("not found:", x); continue
            ok = lean(t.replace(x, y)); rc += ok; print("NOT refused" if ok else "refused", y[:70])
    return rc
if __name__ == "__main__": sys.exit(1 if main(sys.argv[1:]) else 0)
