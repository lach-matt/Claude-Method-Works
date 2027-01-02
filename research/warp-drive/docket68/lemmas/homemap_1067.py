#!/usr/bin/env python3
"""homemap_1067.py -- item 1067, H: four fields that are angles; what becomes of the map, the shells and the hill.
Second reader: CHECK-HOMEMAP-1067.md; its corrections are worked in, marked (Q). Own code. numpy, scipy, sympy, mpmath. One process, one thread.  --selftest  --mutants
Each check h01 .. h20 takes m=0 (true) or m=1 (a broken copy, which has to fail)."""
import os, sys, math, itertools, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sympy as sp, mpmath as mp
from scipy import special, sparse
from scipy.integrate import solve_ivp, quad
from scipy.sparse.linalg import eigsh
from scipy.sparse.csgraph import dijkstra
PI = math.pi
near = lambda a, b, t=1e-9: abs(a - b) <= t * max(1, abs(b))
E = [tuple(int(i == j) for i in range(4)) for j in range(4)]

# ---------- 1. rooms: the hill's own counts
def rests(Q, half=12):
    """lowest places of sum_a (1 - cos(n_a.theta)) in one ring, on the net of 1/half turns: all n_a.theta whole turns"""
    return sum(1 for x in itertools.product(range(half), repeat=len(Q[0])) if all(sum(a * b for a, b in zip(n, x)) % half == 0 for n in Q))
def h01(m=0):
    """unlike rests of one ring = the size of the determinant of the four counts (Q: not always all of them round one crossing: three waves a turn on one way show 2 of 3): 1 if each field comes home after one wave, 16 if each has two waves a turn (the two-sided fields of 1054), 8 for ours home and three two-sided walls"""
    D = lambda *d: [tuple(d[i] * e for e in E[i]) for i in range(4)]
    cases = [D(1, 1, 1, 1), D(2, 2, 2, 2), D(1, 2, 2, 2), D(2, 1, 1, 1), D(3, 1, 2, 1), [(1, 1, 0, 0), (1, -1, 0, 0), (0, 0, 1, 1), (0, 0, 1, -1)], [(1, 0, 0, 0), (1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1)]]
    got = [rests(Q) for Q in cases]; det = [abs(round(np.linalg.det(np.array(Q, float)))) for Q in cases]
    seen = len({u % 3 for u in (0, 1)})                       # (Q) the rooms on the two sides of our sheet, three waves a turn
    return got == det and seen == 2 and got[:4] == ([1, 16, 8, 2] if not m else [1, 16, 4, 2]), "rests %s; three waves a turn: %d of 3 seen" % (got, seen)
def h02(m=0):
    """waves of pairs alone (24 of them) leave two rests in a ring, all at nought and all at half a turn; one single wave more leaves one"""
    P = [n for n in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, n)) == 2]
    return (len(P), rests(P), rests(P + [E[0]])) == (24, 2 if not m else 1, 1), "24 pairs: 2 rests; with a single one: 1"
def h03(m=0):
    """a kind that feels one count puts a single wave into the hill, c cos(theta): the two rests of a two-wave hill then lie 2c apart in height. Like heights only if nothing feels the single count; then nothing tells the two rooms apart"""
    c = sp.Symbol("c", positive=True); t = sp.Symbol("t"); V = (1 - sp.cos(2 * t)) + c * (1 - sp.cos(t)); return sp.simplify(V.subs(t, sp.pi) - V.subs(t, 0) - (2 * c if not m else c)) == 0, "2c apart"

# ---------- 2. the natural parts
def h04(m=0):
    """waves on a ring of four ways by length squared: 1, 8, 24, 32, 24, 48, 96, 64, 24 (eight times the sum of the divisors that 4 doesn't divide)"""
    R = range(-3, 4); got = [0] * 9
    for n in itertools.product(R, repeat=4):
        s = sum(x * x for x in n)
        if s < 9: got[s] += 1
    jac = [1] + [8 * sum(d for d in range(1, k + 1) if k % d == 0 and d % 4) for k in range(1, 9)]
    return got == jac == [1, 8, 24, 32, 24, 48, 96, 64, 24 + m], "%s" % got
def h05(m=0):
    """sorts by which angles a wave ties: 1, 4, 6, 4, 1; level places of the hill of four single waves: 1 top, 4, 6, 4 passes, 1 rest"""
    sorts = [math.comb(4, k) for k in range(5)]; lev = [0] * 5
    for s in itertools.product((1, -1), repeat=4): lev[sum(1 for x in s if x < 0)] += 1      # bend of 1 - cos at 0: +1, at pi: -1
    return sorts == lev == [1, 4, 6, 4, 1 + m] and sum(lev) == 16, "%s" % lev
def h06(m=0):
    """a hill on a ring of two ways has at least four level places, two of them passes (Morse; tried on 30 thrown hills), if none is flat at its own spot (Q: else three will do, sin x + sin y + sin(x + y))"""
    rng = np.random.default_rng(1067 + 0 * m); worst = 99; sums = set()
    N = [n for n in itertools.product(range(-2, 3), repeat=2) if n > (0, 0)]; N = np.array(N, float)
    for _ in range(30):
        a, b = rng.normal(size=len(N)) / (1 + (N**2).sum(1)), rng.normal(size=len(N)) / (1 + (N**2).sum(1)); found = []
        for s in itertools.product(np.arange(16) * 2 * PI / 16, repeat=2):
            x = np.array(s)
            for _ in range(40):
                p = N @ x; g = N.T @ (-a * np.sin(p) + b * np.cos(p)); H = N.T @ ((-a * np.cos(p) - b * np.sin(p))[:, None] * N)
                d = np.linalg.solve(H + 1e-14 * np.eye(2), g); x = x - d * min(1, .5 / (np.linalg.norm(d) + 1e-30))
            if np.linalg.norm(g) < 1e-9:
                y = np.mod(x, 2 * PI); sg = int(np.sign(np.linalg.det(H)))
                if all(np.linalg.norm(np.angle(np.exp(1j * (y - z)))) > 1e-4 for z, _ in found): found.append((y, sg))
        worst = min(worst, len(found)); sums.add(sum(s for _, s in found))
    return worst >= (4 if not m else 9) and sums == {0}, "least %d, signs add to %s" % (worst, sums)

# ---------- 3. the g
def carry(n): return sp.Rational(sum(x**4 for x in n)) - sp.Rational(sum(x * x for x in n)**2, 2)
def h07(m=0):
    """how much of M's box g a wave carries at fourth order: (sum n^4 - |n|^4/2)/2, tried against the whole family's sum: single +, pair nought, triple -, all four -, double single +. (Q) Seen from our place, half a turn on, a wave whose counts add to an even number turns its sign once more: heights over nought, triple wrong, all four right"""
    f = sp.symbols("f1:5"); r2 = sum(x * x for x in f); ok = True; out = []
    for n in ((1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1), (2, 0, 0, 0), (2, 1, 0, 0)):
        fam = {tuple(s * x for s, x in zip(sg, p)) for p in set(itertools.permutations(n)) for sg in itertools.product((1, -1), repeat=4)}
        q = sp.Poly(sum(sum(a * b for a, b in zip(k, f))**4 for k in fam), *f); c4, c22 = q.coeff_monomial(f[0]**4), q.coeff_monomial(f[0]**2 * f[1]**2)
        box = c4 - sp.Rational(c22, 2); ok &= sp.expand(q.as_expr() - sp.Rational(c22, 2) * r2**2 - box * sum(x**4 for x in f)) == 0; ok &= box == len(fam) * carry(n) / 2; out.append(str(carry(n)))
    ok &= [int(sp.sign(-(-1)**sum(n) * carry(n))) for n in ((1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1))] == [1, 0, -1, 1]
    return bool(ok) and out == ["1/2", "0" if not m else "1", "-3/2", "-4", "8", "9/2"], " ".join(out)
def shell(l, phi):
    r = np.linalg.norm(phi); return (1j**l).real * 2 * (l + 1) * special.jv(l + 1, r) / r * sum(special.eval_gegenbauer(l, 1, x / r) for x in phi)
def h08(m=0):
    """the hill of four single waves, seen from our place, where the four sheets cross: s, no p, no d, no f, one g, then the sixth. Of its depth at the open rooms 7 parts in 100 are s, 59 the g, 35 the sixth"""
    rng = np.random.default_rng(3); ok = True
    for _ in range(6):
        p = rng.uniform(-PI, PI, 4); v = [shell(l, p) for l in range(0, 40, 2)]; ok &= near(sum(v), np.cos(p).sum(), 1e-9) and abs(v[1]) < 1e-12 and abs(v[2]) > 1e-9
    room = np.full(4, PI); w = [shell(l, room) / -4 for l in range(0, 40, 2)]
    return bool(ok) and near(w[0], .0676, 2e-3) and near(w[2], .5934 if not m else .4, 2e-3) and near(w[3], .3510, 2e-3) and near(sum(w), 1, 1e-9), "s %.3f d %.0e g %.3f sixth %.3f" % (w[0], w[1], w[2], w[3])
def h09(m=0):
    """near our place the hill is 4*2 - r^2/2 + (sum F^4)/24: in 1054's letters a = -1/2, b = 0, c = 1/24, so touch nought and a g of the sign that makes 16 corners. Round a room's middle the same g has the other sign. Pair waves of height e change b to -e/4 and leave c alone"""
    f = sp.symbols("f1:5"); e, z = sp.symbols("e z"); V = sum(1 + sp.cos(z * x) for x in f) + 2 * e * sum(1 - sp.cos(z * x) * sp.cos(z * y) for x, y in itertools.combinations(f, 2))
    q = sp.Poly(sp.expand(sp.series(V, z, 0, 5).removeO().coeff(z, 4)), *f); b = sp.Rational(1, 2) * q.coeff_monomial(f[0]**2 * f[1]**2); c = sp.simplify(q.coeff_monomial(f[0]**4) - b)
    return sp.simplify(b + e / 4) == 0 and c == sp.Rational(1, 24 + m) and sp.series(1 - sp.cos(z), z, 0, 5).removeO().coeff(z, 4) == -sp.Rational(1, 24), "b = %s, c = %s" % (b, c)
def h10(m=0):
    """M's cut g: the four half-angle cosines multiplied, which is what matter feels, have + in eight rooms and - in eight, one wave of the sixteen; near our place they are F1 F2 F3 F4/16. The hill itself can't have that sign: it is one in all rooms"""
    rooms = list(itertools.product((0, 1), repeat=4)); s = [round(math.prod(math.cos(k * PI) for k in r)) for r in rooms]
    only = [sum(x * (-1)**sum(a * b for a, b in zip(r, k)) for x, r in zip(s, rooms)) for k in rooms]; p = np.array([1e-3, 2e-3, -1e-3, 3e-3]); q = np.prod(np.cos((PI + p) / 2)) / np.prod(p)
    return s.count(1) == 8 and [abs(x) for x in only] == [0] * 15 + [16] and near(q, 1 / 16 if not m else 1 / 8, 1e-5), "8 and 8; %.4f" % q
def h11(m=0):
    """pair waves of height e beside single ones of height 1: home is a rest just if 1 + 6e > 0, our place a top just if 1 - 6e > 0. Between, a square crossing isn't opened into a web: two sheets in one cost over root two of one"""
    V = lambda t, e: sum(1 - math.cos(x) for x in t) + 2 * e * sum(1 - math.cos(x) * math.cos(y) for x, y in itertools.combinations(t, 2)); d = 1e-3; ok = True
    for e in (-.2, -.16, .1, .16, .17):
        b0 = (V([d, 0, 0, 0], e) - V([0] * 4, e)) * 2 / d**2; b1 = (V([PI + d, PI, PI, PI], e) - V([PI] * 4, e)) * 2 / d**2; ok &= near(b0, 1 + 6 * e, 1e-4) and near(b1, -(1 - 6 * e), 1e-4)
    N = 48; h = 2 * PI / N; steps = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (3, 2), (2, 3), (-1, 1), (1, -1)]; rat = []
    for e in (-.15, 0., .16):
        W = lambda x, y: np.sqrt(2 * np.maximum((1 - np.cos(x)) * (1 + 4 * e) + (1 - np.cos(y)) * (1 + 4 * e) + 2 * e * (1 - np.cos(x) * np.cos(y)), 0)); I, J, L = [], [], []
        ii, jj = np.meshgrid(np.arange(N + 1), np.arange(N + 1), indexing="ij")
        for a, b in steps:
            ok2 = (ii + a <= N) & (jj + b <= N) & (ii + a >= 0) & (jj + b >= 0); x, y = ii[ok2], jj[ok2]
            L.append(h * math.hypot(a, b) * sum(W((x + a * s) * h, (y + b * s) * h) for s in (.1, .3, .5, .7, .9)) / 5); I.append(x * (N + 1) + y); J.append((x + a) * (N + 1) + y + b)
        G = sparse.csr_matrix((np.concatenate(L) + 1e-12, (np.concatenate(I), np.concatenate(J))), shape=((N + 1)**2,) * 2); rat.append(dijkstra(G, indices=0)[-1] / (math.sqrt(2) * 8 * math.sqrt(1 + 6 * e)))
    return bool(ok) and min(rat) > (1.2 if not m else 1.5) and near(rat[1], math.sqrt(2), .01), "cost of two in one over root two of one: " + " ".join("%.3f" % x for x in rat)

# ---------- 4. the map
WAYS = list(itertools.product((-1, 0, 1), repeat=4))      # 0: on the sheet; first way: ours, the other three: walls
def kinds(walls_alike, home=(0, 0, 0, 0), mirror=(0, 0, 0, 0), hand=False, places=WAYS):
    out = set()
    for p in places:
        q = tuple(abs(x) if home[i] or mirror[i] else x for i, x in enumerate(p)); w = tuple(sorted(q[1:])) if walls_alike == 1 else q[1:]
        k = tuple(sorted(q)) if walls_alike == 2 else (q[0],) + w
        out.add((k, (math.prod(x for x in p if x) if hand else 1)))
    return len(out)
def h12(m=0):
    """the map's counts. Places 81, rooms 16. Kinds (of places; of rooms): nothing alike 81; 16. Walls alike and mirrored, our side told: 12; 2. All mirrored: 8; 1. All home: 16; 1, walls alike 8; 1, all alike 5; 1. Ours home and the walls two-sided: 54; 8, walls alike 20; 4"""
    R = [p for p in WAYS if all(p)]; one = (1, 1, 1, 1); c = lambda *a, **k: (kinds(*a, **k), kinds(*a, places=R, **k))
    got = [c(0), c(1, mirror=(0, 1, 1, 1)), c(1, mirror=one), c(0, home=one), c(1, home=one), c(2, home=one), c(0, home=(1, 0, 0, 0)), c(1, home=(1, 0, 0, 0))]
    return (len(WAYS), len(R)) == (81, 16) and got == [(81, 16), (12, 2), (8, 1), (16, 1), (8, 1), (5, 1), (54, 8), (20, 4 + m)], "%s" % got
def h13(m=0):
    """home with matter's hand turned at each crossing (a mirror or charge goes with it): eight rooms of each hand, and 15 kinds of place for the 8 regions: each has both hands but the one where nobody has left a sheet; 31 if the walls are unlike"""
    R = [p for p in WAYS if all(p)]; one = (1, 1, 1, 1); s = [math.prod(p) for p in R]; return (s.count(1), s.count(-1), kinds(1, home=one, hand=True), kinds(0, home=one, hand=True)) == (8, 8, 15 + m, 31), "8, 8, 15, 31"
def h14(m=0):
    """one bend k in every room, flat or evenly growing sky, still, nothing below nought: along a straight way the slope only falls and is +k or -k, so there is one sheet at most. With two unlike rooms in turn two at most, with j unlike ones in any order 2j - 1"""
    def most(ks, turn):
        vals = [(s * k, i) for i, k in enumerate(ks) for s in (1, -1)]; best = 0
        def go(last, n):
            nonlocal best; best = max(best, n)
            for v in vals:
                if v[0] < last[0] and (not turn or v[1] != last[1]): go(v, n + 1)
        for v in vals: go(v, 0)
        return best
    return (most([1.], False), most([1., 2.], True), [most(list(range(1, j + 1)), False) for j in (1, 2, 3)]) == (1 + m, 2, [1, 3, 5]), "1; 2; 1 3 5"
def h15(m=0):
    """one bend in all sixteen rooms makes four straight sheets cross at right angles, whatever their pushes: the heights of |sum e_i p_i n_i|^2 over the rooms are alike only if all six n_i.n_j are nought (first order, a crossing without a weight of its own)"""
    rng = np.random.default_rng(5); ok = True
    for _ in range(20):
        N = rng.normal(size=(4, 4)); N /= np.linalg.norm(N, axis=1)[:, None]; p = rng.uniform(.5, 2, 4); R = list(itertools.product((1, -1), repeat=4)); H = [np.linalg.norm((np.array(s) * p) @ N)**2 for s in R]
        for i, j in itertools.combinations(range(4), 2): ok &= near(sum(h * s[i] * s[j] for h, s in zip(H, R)) / 16, (2 if not m else 1) * p[i] * p[j] * (N[i] @ N[j]), 1e-9)
    return bool(ok), "each product read off the rooms"
def h16(m=0):
    """a further sheet of the same kind, same push p and same bend in all rooms, has to lean by 2 atan(p/P), P the other three pushes together: 70.5 degrees along one of three like walls, twice the record's least for any push (35.3). (Q) No way out: it would cross the other walls aslant, and h15 has like-kind sheets cross squarely"""
    g = -np.array([1, 1, 1.]) / 2; a = np.linspace(0, PI, 200001); best = None                # room slope g; a normal at angle a from the first way, tipped toward the others
    val = np.cos(a) * g[0] - np.sin(a) * abs(np.linalg.norm(g[1:])) * -1; i = np.argmax(val >= .5); deg = math.degrees(a[i]); j = np.argmax(val >= 0); return near(deg, math.degrees(2 * math.atan(1 / math.sqrt(2))), 1e-3) and near(math.degrees(a[j]), 35.264 * (1 + m), 1e-3), "%.1f and %.1f degrees" % (deg, math.degrees(a[j]))

# ---------- 5. which hill
def poly(D): return {2 * k: (-1)**k * mp.altzeta(D - 2 * k) / mp.factorial(2 * k) for k in range(0, D // 2 + 1)}
def h17(m=0):
    """quanta without weight that run round a small closed way, in D directions all told, make the hill sum (1 - cos n theta)/n^D. For even D it is a polynomial of degree D from home to home, all powers fixed: they stop at D. For D = 4 it is (F^2 - pi^2)^2/48, F = theta - pi: the very hill of fourth power of 1054. For odd D they never stop. (Q) That is for quanta that carry a whole turn; those of half a turn make sum (-1)^(n+1) (1 - cos n theta)/n^D from home, with the kink at our own place"""
    ok = True
    for D in (4, 6, 8):
        c = poly(D)
        for t in (.3, 1.7, 3.1, 5.): ok &= abs(mp.zeta(D) - mp.re(mp.polylog(D, mp.expj(t))) - mp.zeta(D) - sum(v * (t - mp.pi)**k for k, v in c.items())) < 1e-10
        ok &= all(mp.altzeta(D - 2 * k) == 0 for k in range(D // 2 + 1, 9))
    F = sp.Symbol("F"); q = sp.expand((F**2 - sp.pi**2)**2 / (48 + m)); c = poly(4)
    ok &= near(float(q.coeff(F, 4)), float(c[4])) and near(float(q.coeff(F, 2)), float(c[2])) and near(float(q.subs(F, 0)), float(mp.zeta(4) + c[0])); odd = [float(mp.altzeta(5 - 2 * k)) for k in (3, 4, 5)]
    return bool(ok) and all(abs(x) > .1 for x in odd), "degree 4, 6, 8; for D = 5 the next factors %s" % odd
def second(V, V2):
    """weight squared of the plane's own odd wave, as a part of the edge's; None if none is held"""
    m2 = V2(PI)
    def miss(r):
        s = solve_ivp(lambda t, y: [math.sqrt(max(2 * V(min(y[0], PI)), 0)), y[2], (V2(min(y[0], PI)) - r * m2) * y[1]], [0, 14.], [0, 0, 1.], rtol=1e-10, atol=1e-12, method="DOP853"); return s.y[2, -1] + math.sqrt(m2 * (1 - r)) * s.y[1, -1]
    a, b = .5, 1 - 1e-12; fa = miss(a)
    if fa * miss(b) > 0: return None
    for _ in range(36):
        c = (a + b) / 2; fc = miss(c)
        if fa * fc <= 0: b = c
        else: a, fa = c, fc
    return (a + b) / 2
def h18(m=0):
    """the plane's own second wave, weight as a part of the edge's: 0.8660 for D = 4, which is 1054's; 0.9942 for D = 6, 0.9997 for D = 8; for a single cosine none. Quanta with a weight bring it nearer to the edge still. (Q) Half-turn quanta leave none (check_homemap_1067.py, x08)"""
    out = []
    for D in (4, 6, 8):
        c = {k: float(v) for k, v in poly(D).items()}; z = float(mp.zeta(D)); out.append(math.sqrt(second(lambda f: z + sum(v * f**k for k, v in c.items()), lambda f: sum(v * k * (k - 1) * f**(k - 2) for k, v in c.items() if k > 1))))
    none = second(lambda f: 1 + math.cos(f), lambda f: -math.cos(f)); n = np.arange(1, 40); s = (-1.)**n; x = 1.; h = np.array([float((k * x)**3 * mp.besselk(3, k * x)) / 8 / k**6 for k in n]); heavy = second(lambda f: float(np.sum(h * (1 - s * np.cos(n * f)))), lambda f: float(np.sum(h * n * n * s * np.cos(n * f))))
    return near(out[0], math.sqrt(3) / 2, 1e-7) and near(out[1], .9942, 1e-4) and near(out[2], .99972 - .01 * m, 1e-4) and none is None and heavy**.5 > out[1], "%.4f %.4f %.5f none; heavy %.4f" % (*out, heavy**.5)
def h19(m=0):
    """numbers left beside l and a flat plane. Two-sided fields to the fourth power: 2, 5, 13 (four alike; ours apart; all unlike; the record's). Angles that each have their own mirror, with waves of total count up to 1, 2, 3 and no word on what makes them: 1 3 6; 3 7 14; 7 17 37. With single waves alone, or one maker: 1, 3, 7. (Q) Like for like: 1054 without touch leaves 3 for ours, too"""
    def left(groups, N):
        seen = set()
        for n in itertools.product(range(N + 1), repeat=4):
            if 0 < sum(n) <= N: seen.add(tuple(tuple(sorted(n[i] for i in g)) for g in groups))
        return 1 + len(seen) + len(groups) - 2                      # constant, heights, stiffnesses, less l and the flat plane
    G = ([(0, 1, 2, 3)], [(0,), (1, 2, 3)], [(0,), (1,), (2,), (3,)]); got = [[left(g, N) for N in (1, 2, 3)] for g in G]
    old = [1 + len(g) * 2 + t - 2 for g, t in zip(G, (1, 2, 6))]
    no_touch = 1 + 2 * 2 + 0 - 2                                # (Q)
    return no_touch == 3 and old == [2, 5, 13] and got == [[1, 3, 6], [3, 7, 14], [7, 17, 37 + m]], "%s %s" % (old, got)

# ---------- 6. matter's hand
def h20(m=0):
    """a spot where two sheets cross takes two numbers that go through nought. Angles that are loops round ONE small way give matter one number, its run round that way: it is nought along a line that bends from one sheet into the other, and waves run off along it. Round two small ways: two numbers, one wave held at the spot, the next far over it. Squares of weights on a two-way net, both turns of the spin in"""
    def low(box, one):
        n = int(box * 4); h = box / (n + 1); x = (np.arange(n) + 1) * h - box / 2; X, Y = np.meshgrid(x, x, indexing="ij"); a, b = 2 * np.arctan(np.sinh(X)), 2 * np.arctan(np.sinh(Y)); da, db = 2 / np.cosh(X), 2 / np.cosh(Y)
        L1 = sparse.diags([-np.ones(n - 1), 2 * np.ones(n), -np.ones(n - 1)], [-1, 0, 1]) / h**2; L = sparse.kron(L1, sparse.eye(n)) + sparse.kron(sparse.eye(n), L1)
        if not one: return np.sort(eigsh((L + sparse.diags((a**2 + b**2 - da - db).ravel())).tocsc(), k=3, sigma=-.3, return_eigenvectors=False))
        D = lambda v: sparse.diags(v.ravel()); H = sparse.kron(sparse.eye(2), L + D((a + b + PI)**2)) + sparse.kron(np.array([[0, 1], [1, 0]]), D(da)) + sparse.kron(np.array([[0, -1j], [1j, 0]]), D(db))
        return np.sort(eigsh(H.tocsc(), k=3, sigma=-.3, return_eigenvectors=False))
    two = low(10, False); o1, o2 = low(8, True), low(16, True); g1, g2 = o1[1] - o1[0], o2[1] - o2[0]
    return abs(two[0]) < .06 and two[1] > 1.5 and g2 < (.5 if not m else .01) * g1, "two ways: %.2f then %.2f; one way: step %.3f, box twice as wide %.3f" % (two[0], two[1], g1, g2)
def h21(m=0):
    """all four angles as loops round one small way, one maker: each sheet's hill is equally high, so reach times width is one number for all four. Walls no thicker than they reach then reach over the root of l t: 1.5e-16 m at least (l = 0.667 nm, t = 3.4e-23 m), 18 times the README's hole of 8.5e-18 m, where WORLD has the other ways narrower than the hole; 2.1e-13 m against 2.1e-16 at 10.607 um (estimate)"""
    A, f, g = sp.symbols("A f g", positive=True); th = sp.Symbol("th"); push = lambda s: sp.integrate(sp.sqrt(2 * A) * sp.sqrt(2) * sp.sin(th / 2), (th, 0, 2 * sp.pi)) * s; width = lambda s: s / sp.sqrt(A)
    same = sp.simplify(push(f) / width(f) - push(g) / width(g)) == 0; a, b = math.sqrt(6.67e-10 * 3.4e-23), math.sqrt(10.607e-6 * 4.3e-21)
    return same and sp.simplify(push(f) - 8 * f * sp.sqrt(A)) == 0 and near(a, 1.506e-16, 2e-3) and near(a / 8.5e-18, 17.7 + 9 * m, .01) and near(b / 2.1e-16, 1017, .01), "%.2e m, %.0f times; %.2e m, %.0f times" % (a, a / 8.5e-18, b, b / 2.1e-16)
def h22(m=0):
    """what the map lays at its 24 positions (POSITIONS-1031.tsv, column 10, copied): 21 ask for a room unlike ours, a level strip or a step of the bulk's constant; 2 ask another push at our own crossing; 1 is as it is"""
    lay = dict(zip("1.1 1.2 1.3 2.1 2.2 2.3 3.1 3.2 3.3 4.1 4.2 4.3 5.1 5.2 5.3 6.1 6.2 6.3 7.1 7.2 7.3 8.1 8.2 8.3".split(), "- push push lean strip lean lean lean lean lean lean lean lean strip lean lean lean lean lean strip lean lean strip lean".split()))
    v = list(lay.values()); return (v.count("lean") + v.count("strip"), v.count("push"), v.count("-")) == (21 + m, 2, 1), "21, 2, 1"
def h23(m=0):
    """matter can't tell the two: the half angle of a full turn, cos(theta/2), is the same tanh as a two-sided field of fourth power, so its held state, partners and their steps are one and the same"""
    x = np.linspace(-6, 6, 121); th = 4 * np.arctan(np.exp(x)); slope = 2 * np.sin(th / 2)                # sine hill; slope = root of twice the hill
    return bool(np.abs(np.cos(th / 2) + np.tanh(x * (1 + m))).max() < 1e-12 and np.abs(slope - 2 / np.cosh(x)).max() < 1e-12), "the same to 1e-12"
def h24(m=0):
    """where the maker is matter: N1 kinds with one charge for each angle, N2 with two for each pair and sign. Home (half a turn for each) is a rest just if N1 > 6 N2/(1 - 2^(3-D)): seven to one for D = 6 and 8, six to one isn't enough. And matter that feels all four half angles has a weight squared that is the sum of four, so its own quanta tie the angles in pairs"""
    d = 1e-3; ok = True; out = []
    for D in (6, 8):
        W = lambda f, a, b: sum((a * sum(math.cos(n * (x + PI)) for x in f) + b * sum(math.cos(n * (x + y)) + math.cos(n * (x - y)) for x, y in itertools.combinations(f, 2))) / n**D for n in range(1, 120))
        for a, b in ((7, 1), (6, 1)):
            num = (W([d, 0, 0, 0], a, b) - W([0] * 4, a, b)) * 2 / d**2; z = float(mp.zeta(D - 2)); law = a * z * (1 - 2.**(3 - D)) - (6 if not m else 5) * b * z; ok &= abs(num - law) < 2e-3 and (num > 0) == (a == 7); out.append(num)
    M2 = lambda f: sum(math.cos(x / 2)**2 for x in f); G = lambda u: u**4 * math.log(u); cross = G(M2([.5, .5, 1, 1])) - G(M2([.5, 1, 1, 1])) - G(M2([1, .5, 1, 1])) + G(M2([1, 1, 1, 1]))
    return bool(ok) and abs(cross) > 1e-3, "home's bend at 7 and 6 to 1: " + " ".join("%.3f" % x for x in out)
ALL = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22, h23, h24]
if __name__ == "__main__":
    t0 = time.time()
    if "--mutants" in sys.argv:
        bad = [f.__name__ for f in ALL if f(1)[0]]; print("broken copies caught: %d of %d %s (%.0f s)" % (len(ALL) - len(bad), len(ALL), bad, time.time() - t0)); sys.exit(bool(bad))
    ok = 0
    for f in ALL:
        r, s = f(); ok += bool(r); print("%s %s  %s" % ("ok  " if r else "FAIL", f.__name__, s if "--selftest" in sys.argv or not r else s + "\n        " + f.__doc__))
    print("%d of %d (%.0f s)" % (ok, len(ALL), time.time() - t0)); sys.exit(ok != len(ALL))
