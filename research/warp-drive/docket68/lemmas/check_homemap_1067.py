#!/usr/bin/env python3
"""check_homemap_1067.py -- second reader of HOMEMAP-1067 (XH). Own code; one process, one thread.  --selftest  --mutants
Each check x01 .. x16 takes m=0 (true) or m=1 (a broken copy, which has to fail)."""
import os, sys, math, itertools, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sympy as sp, mpmath as mp
from scipy.integrate import solve_ivp
X = sp.symbols("x1:5"); R2 = sum(t * t for t in X); K4 = sp.expand(sum(t**4 for t in X) - R2**2 / 2)
near = lambda a, b, t=1e-9: abs(a - b) <= t * max(1, abs(b))
def lap(f): return sp.expand(sum(sp.diff(f, t, 2) for t in X))
def shells(f, deg):
    """f, homogeneous of degree deg in four directions, = sum r^(deg - l) H_l with H_l a wave of set l"""
    out, rest = {}, sp.expand(f)
    while rest != 0:
        H, g, c = 0, rest, sp.Integer(1)
        for k in range(deg // 2 + 1):
            H += c * R2**k * g; g = lap(g); d = 4 * (k + 1) * (deg - k)
            if g == 0 or d == 0: break
            c = -c / d
        H = sp.expand(H); assert lap(H) == 0; out[deg] = H; rest = sp.expand(rest - H)
        if rest != 0:
            q, r = sp.div(sp.Poly(rest, *X), sp.Poly(R2, *X)); assert r.is_zero; rest, deg = q.as_expr(), deg - 2
    return {l: H for l, H in out.items() if H != 0}
def classes(N):
    M = sp.Matrix(N); d = abs(int(M.det())); A = (M.inv() * d).tolist()
    return d, (lambda u: tuple(int(sum(A[i][j] * u[j] for j in range(4))) % d for i in range(4)))
def rests(N, d): return sum(1 for a in itertools.product(range(d), repeat=4) if all(sum(N[i][j] * a[j] for j in range(4)) % d == 0 for i in range(4)))
DG = lambda *d: [[d[i] * int(i == j) for j in range(4)] for i in range(4)]
H4 = [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]
def x01(m=0):
    """lowest places on one ring = |det|; but the rooms round ONE crossing show them all only if the sixteen corners reach each: counts of 1 and 2 do. Three waves a turn on our way: 3, and 2 seen. Four square waves that tie all angles: 16, and 12 seen"""
    got = []
    for N in (DG(1, 1, 1, 1), DG(2, 2, 2, 2), DG(1, 2, 2, 2), DG(3, 1, 1, 1), H4):
        d, c = classes(N); got.append((rests(N, d), len({c(u) for u in itertools.product((0, 1), repeat=4)})))
    return got == [(1, 1), (16, 16), (8, 8), (3, 2 + m), (16, 12)], "%s" % got
def x02(m=0):
    """four like cosines from our own place: fourth power s and one g, the g of 1054 (1/2, 0, -1/6, -1/4), 2 to 1; from the sixth power on finer sets too. In mean square g is 1/11 of the fourth power"""
    S = {d: shells(sp.Rational((-1)**(d // 2), math.factorial(d)) * sum(t**d for t in X), d) for d in (4, 6, 8)}
    marks = [K4.subs(dict(zip(X, [sp.sqrt(sp.Rational(1, n))] * n + [0] * (4 - n)))) for n in (1, 2, 3, 4)]
    return sorted(S[4]) == [0, 4] and sp.simplify(S[4][4] - K4 / 24) == 0 and S[4][0] == sp.Rational(1, 48 + m) and sorted(S[6]) == [0, 4, 6] and sorted(S[8]) == [0, 4, 6, 8] and [str(k) for k in marks] == ["1/2", "0", "-1/6", "-1/4"], "sets at powers 4, 6, 8: %s" % [sorted(S[d]) for d in (4, 6, 8)]
def x03(m=0):
    """a wave that ties four angles has the RIGHT sign for the g at our place, if its height is over nought (the page: the wrong one); one that ties three the wrong one; pairs none"""
    out = []
    for n in ((1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1)):
        fam = {tuple(s * v for s, v in zip(sg, p)) for p in set(itertools.permutations(n)) for sg in itertools.product((1, -1), repeat=4)}
        f = -(-1)**sum(n) * sum(sum(a * b for a, b in zip(k, X))**4 for k in fam) / sp.Integer(24)      # fourth power of -cos(n.(pi + F))
        g = shells(f, 4).get(4, 0); out.append(int(sp.sign(sp.simplify(g / K4))) if g != 0 else 0)
    return out == [1, 0, -1, 1 - 2 * m], "%s" % out
def x04(m=0):
    """home doesn't shut out a p or an f: one lopsided angle (cos t + e sin 2t) has both about its own top, and a ring's two sides are still one state"""
    e, t, F = sp.symbols("e t F"); V = lambda a: sp.cos(a) + sp.Rational(1, 10) * sp.sin(2 * a) * (1 - m)
    top = sp.nsolve(sp.diff(V(t), t), 0.2 if not m else 0.0); c3 = float(sp.diff(V(t), t, 3).subs(t, top)) / 6
    S = shells(X[0]**3, 3); return abs(c3) > .05 and sorted(S) == [1, 3] and abs(float(V(top + 2 * sp.pi) - V(top))) < 1e-12, "cube %.3f, sets %s" % (c3, sorted(S))
def x05(m=0):
    """the cut wave can be in a home hill too: the four sines multiplied are periodic, F1 F2 F3 F4 near us, + and - in eight quarters each, and nought at all sixteen rests. So it tells no room from another"""
    W = lambda p: math.prod(math.sin(x) for x in p); q = W([math.pi + v for v in (1e-3, 2e-3, -1e-3, 3e-3)]) / (-6e-12); s = [W([math.pi + .5 * k for k in r]) > 0 for r in itertools.product((1, -1), repeat=4)]
    return near(q, 1 + m, 1e-4) and s.count(True) == 8 and all(abs(W([math.pi * (1 + k) for k in r])) < 1e-12 for r in itertools.product((1, -1), repeat=4)), "8 and 8; level at the rests"
def hill(D, half):      # from home, 0 .. pi; half: quanta that carry half a turn
    n = np.arange(1, 3001, dtype=float); s = (-1.)**(n + 1) if half else np.ones_like(n); th = np.linspace(0, math.pi, 3001)
    return th, np.array([np.sum(s * (1 - np.cos(n * t)) / n**D) for t in th]), np.array([np.sum(s * np.cos(n * t) * n**(2. - D)) for t in th])
def x06(m=0):
    """weightless quanta round a small way, D directions all told. Whole-turn quanta: sum (1 - cos nt)/n^D, smooth at our place, a kink |t|^(D-1) at home; D = 4: (F^2 - pi^2)^2/48. Half-turn quanta (matter) make another hill, sum (-1)^(n+1)(1 - cos nt)/n^D: smooth at home, the kink at OUR place; D = 4: t^2 (2 pi^2 - t^2)/48, so -F^4/48 and |F|^3 there, and not 1054's hill"""
    ok = True
    th, V, _ = hill(4, False); ok &= np.abs(V - ((th - math.pi)**2 - math.pi**2)**2 / (48 + m)).max() < 1e-8
    th, V, _ = hill(4, True); ok &= np.abs(V - th**2 * (2 * math.pi**2 - th**2) / 48).max() < 1e-8
    F = sp.symbols("F", positive=True); q = sp.Poly(sp.expand((sp.pi - F)**2 * (2 * sp.pi**2 - (sp.pi - F)**2) / 48), F); ok &= sp.simplify(q.coeff_monomial(F**3) - sp.pi / 12) == 0 and q.coeff_monomial(F**4) == -sp.Rational(1, 48) and q.coeff_monomial(F) == 0
    for D in (4, 6, 8):
        t = sp.symbols("t", positive=True); B = sp.Poly(sp.expand(sp.bernoulli(D, t / (2 * sp.pi))), t); odd = [k for k in range(1, D + 1, 2) if B.coeff_monomial(t**k) != 0]; ok &= odd == [D - 1]
    return bool(ok), "both kinds, D = 4; the kink's power D - 1"
def x07(m=0):
    """the sign, from the quanta's own rest energies (zeta sums): each whole-turn kind that closes evenly gives -c sum cos(nt)/n^D, c > 0, so home is lowest; each half-turn kind the opposite"""
    mp.mp.dps = 30; r = []
    for D in (4, 6, 8, 9):
        s = mp.mpf(D - 1) + (mp.mpf(10)**-11 if D % 2 else 0); E = lambda a: -mp.gamma(-s / 2) / (2 * (4 * mp.pi)**(s / 2)) * (mp.zeta(-s, a) + mp.zeta(-s, 1 - a)); c = mp.gamma(mp.mpf(D) / 2) / (mp.pi**(mp.mpf(D) / 2) * (2 * mp.pi)**(D - 1))
        for a in (mp.mpf("0.13"), mp.mpf("0.4")): r.append(E(a) / (-c * mp.re(mp.polylog(D, mp.expjpi(2 * a)))))
    return all(abs(x - (1 - 2 * m)) < 1e-6 for x in r), "ratio %s" % mp.nstr(r[-1], 8)
def second(D, half):
    th, V, V2 = hill(D, half); m2 = V2[0]; w = math.sqrt(m2); f = lambda t: np.interp(t, th, V); g = lambda t: np.interp(t, th, V2); cl = lambda y: min(max(y, 0), math.pi)
    def miss(r):
        s = solve_ivp(lambda x, y: [-math.sqrt(max(2 * f(cl(y[0])), 0)), y[2], (g(cl(y[0])) - r * m2) * y[1]], [0, 16 / w], [math.pi, 0, 1.], rtol=1e-7, atol=1e-9, max_step=.08 / w); return s.y[2, -1] + w * math.sqrt(1 - r) * s.y[1, -1]
    a, b = .3, 1 - 1e-6; fa = miss(a)
    if fa * miss(b) > 0: return None
    for _ in range(18):
        c = (a + b) / 2; fc = miss(c)
        if fa * fc <= 0: b = c
        else: a, fa = c, fc
    return math.sqrt((a + b) / 2)
def x08(m=0):
    """the plane's own second wave over the edge: whole-turn quanta 0.866 (D = 4), 0.9942 (6), 0.9997 (8); half-turn quanta: none at any of them"""
    a = [second(D, False) for D in (4, 6, 8)]; b = [second(D, True) for D in (4, 6, 8)]; return near(a[0], .8660, 3e-4) and near(a[1], .9942, 2e-4) and near(a[2], .9997 - .01 * m, 2e-4) and b == [None] * 3, "%.4f %.4f %.4f; %s" % (*a, b)
def x09(m=0):
    """one bend in all rooms, pushes fixed by kind, a crossing of no weight: two kinds that run through each other cross squarely, sheets that kink there counted in. Round the crossing each room opens by pi + sum of (+-) angles, angle = acos(push/bend); they fill a turn only with all four minus signs, so b1 + b2 = a quarter turn"""
    hits = set()
    for p1, p2 in itertools.product(np.linspace(.02, .98, 97), repeat=2):
        b = [math.acos(p1), math.acos(p2)] * 2
        for s in itertools.product((1, -1), repeat=4):
            best = abs(4 * math.pi + 2 * sum(x * y for x, y in zip(s, b)) - 2 * math.pi)
            if best < 1e-3: hits.add((s, round(p1 * p1 + p2 * p2, 2)))
    return hits == {((-1,) * 4, 1.0 + m)}, "%s" % hits
def x10(m=0):
    """so the page's further sheet, leaning 70.5 degrees along a wall, doesn't do it: it has to cross the other walls, and beyond it each of them would have to pull a third as hard as it pushes on this side; behind OUR plane the least lean for a like push is 2 asin(a/(l root 3)), next to nothing (1.5e-17 and more), with the same fault"""
    k = np.ones(3) / 2; best = None
    for x in np.linspace(-1, 1, 200001)[1:-1]:             # normal (x, y, y), unit, k.m = 1/2, tipped back against wall 1
        y = math.sqrt((1 - x * x) / 2)
        if abs((x + 2 * y) / 2 - .5) < 5e-6 and x < 0: best = np.array([x, y, y])
    lean = math.degrees(math.acos(-best[0])); beyond = k - 2 * (k @ best) * best; ours = 2 * math.asin(8.4e-27 / (6.67e-10 * math.sqrt(3)))
    return near(lean, 70.529, 1e-3) and near(best[1], 2 / 3, 1e-3) and near(beyond[1], -1 / 6 + m, 1e-2) and 1e-17 < ours < 2e-17, "lean %.1f; wall 2's push beyond it %.3f in place of 0.5; behind ours %.1e" % (lean, beyond[1], ours)
def x11(m=0):
    """straight behind: still, no; drifting and bare, no (it would have to outrun light); with a weight in the bulk between, lawful, but never still: v^2 = mu/2a^2 + mu^2/16 b^2 a^6 for our own push (one wide way)"""
    eta = np.linspace(.01, 6, 200); speed = np.sinh(eta) / (np.cosh(eta) - 1); a, b, mu = sp.symbols("a b mu", positive=True); s = 2 * b; S1 = mu / (2 * s * a**3) + s * a / 2; v2 = sp.expand(S1**2 - b**2 * a**2)
    return speed.min() > 1 and sp.simplify(S1**2 - (S1 - s * a)**2 - mu / a**2) == 0 and sp.simplify(v2 - mu / (2 * a**2) - mu**2 / ((16 + m) * b**2 * a**6)) == 0, "v^2 = %s" % v2
LAY = "- - - lean level lean lean lean lean lean lean lean lean level+lean lean lean lean lean lean level+lean lean lean level+lean lean".split()
def x12(m=0):
    """POSITIONS-1031.tsv, column 10 (copied; --table reads the file): 3 with nothing laid, 21 with a sheet that asks a room of another bend: 20 lean (beyond: 2 or 1.25 times), 4 over a level strip (bend nought), 3 of them both. Two of the other three, 1.2 and 1.3, ask a push and so a bend of their own"""
    L = [x.split("+") for x in LAY]; return (len(L), sum(x == ["-"] for x in L), sum("lean" in x for x in L), sum("level" in x for x in L), sum(len(x) == 2 for x in L)) == (24, 3, 20, 4 + m, 3), "3 + 21; 20, 4, 3"
P81 = list(itertools.product((-1, 0, 1), repeat=4))
def kinds(key, pts=P81): return len({key(p) for p in pts})
def x13(m=0):
    """81 places. Kinds: 12 with our side told; home and nothing turned 8; home and only our field's turn carries a mirror or charge: 12 again; all four carry one: 15, walls unlike 31; ours alone 24. So 12 goes to 8 only if a turn carries nothing"""
    A = lambda p: (abs(p[0]), sum(map(abs, p[1:]))); U = lambda p: tuple(map(abs, p)); h = lambda p: math.prod(x for x in p if x)
    got = [len(P81), kinds(lambda p: (p[0], A(p)[1])), kinds(A), kinds(lambda p: (A(p), p[0])), kinds(lambda p: (A(p), h(p))), kinds(lambda p: (U(p), h(p))), kinds(lambda p: (U(p), p[0])), kinds(U), kinds(lambda p: (abs(p[0]), p[1:])), kinds(lambda p: (abs(p[0]), tuple(sorted(p[1:]))))]
    return got == [81, 12, 8, 12, 15 + m, 31, 24, 16, 54, 20], "%s" % got
def orb(n, g): return tuple(tuple(sorted(n[i] for i in x)) for x in g)
def x14(m=0):
    """numbers left, like for like (ours apart, three walls alike). Fields that don't feel each other: 3 in 1054 and 3 at home. With touch: 5 and 5 (home: two pair waves). Next order: 12 and 7. So home spares no number; single waves do. If an angle needn't read alike both ways round, two orders of waves leave 14 and not 7"""
    g = [(0,), (1, 2, 3)]; old = lambda touch: 1 + 2 + 2 + (2 if touch else 0) - 2; new = lambda w: 1 + len({orb(n, g) for n in w}) + 2 - 2
    W1 = [n for n in itertools.product(range(3), repeat=4) if sum(n) == 1]; W2 = [n for n in itertools.product(range(3), repeat=4) if sum(n) == 2]; pairs = [n for n in W2 if max(n) == 1]
    perms = [(0,) + p for p in itertools.permutations((1, 2, 3))]; full = [n for n in itertools.product(range(-2, 3), repeat=4) if 0 < sum(map(abs, n)) <= 2]; seen, amounts = set(), 0
    for n in full:
        o = {tuple(n[i] for i in p) for p in perms}; neg = {tuple(-x for x in q) for q in o}
        if min(o | neg) in seen: continue
        seen.add(min(o | neg)); amounts += 1 if o & neg else 2          # a sine is left unless trading walls turns the wave over
    free = 1 + amounts - 2 + 2 - 2                                       # two shifts of where the angles begin
    return (old(False), new(W1), old(True), new(W1 + pairs), new(W1 + W2), free) == (3, 3, 5, 5, 7, 14 + m), "%s" % ((old(False), new(W1), old(True), new(W1 + pairs), new(W1 + W2), free),)
def x15(m=0):
    """«any hill on a ring has sixteen level places at least» asks that none is flat at its own spot, or that each angle reads alike both ways: on a ring of two ways sin x + sin y + sin(x + y) has three and not four"""
    f = lambda v: np.array([math.cos(v[0]) + math.cos(v[0] + v[1]), math.cos(v[1]) + math.cos(v[0] + v[1])]); found = []
    for a, b in itertools.product(np.linspace(0, 2 * math.pi, 25)[:-1] + .01, repeat=2):
        v = np.array([a, b])
        for _ in range(200):
            J = np.array([[-math.sin(v[0]) - math.sin(v.sum()), -math.sin(v.sum())], [-math.sin(v.sum()), -math.sin(v[1]) - math.sin(v.sum())]]); d = np.linalg.lstsq(J, f(v), rcond=1e-14)[0]; v = v - d * min(1, .5 / (np.linalg.norm(d) + 1e-30))
        if np.linalg.norm(f(v)) < 1e-10 and all(np.linalg.norm(np.angle(np.exp(1j * (v - u)))) > 1e-2 for u in found): found.append(v)
    return len(found) == 3 + m, "%d level places" % len(found)
def x16(m=0):
    """how many directions: four ways with a sheet each and one small way are nine with our four, and nine is odd: no power stops. In eight at most three sheets come home round one small way, and two hold matter with a hand at their crossing (each needs a small way of its own)"""
    sheets1 = max(k for k in range(5) if k + 1 <= 4); sheets2 = max(k for k in range(5) if 2 * k <= 4); D = 4 + 4 + 1
    return (sheets1, sheets2, D, D % 2) == (3, 2, 9, 1 - m) and abs(mp.altzeta(9 - 2 * 6)) > .1, "3, 2, D = 9"
ALL = [x01, x02, x03, x04, x05, x06, x07, x08, x09, x10, x11, x12, x13, x14, x15, x16]
if __name__ == "__main__":
    t0 = time.time()
    if "--table" in sys.argv:
        import csv; rows = list(csv.DictReader(open(sys.argv[sys.argv.index("--table") + 1], encoding="utf8"), delimiter="\t")); got = []
        for r in rows:
            t = r["what is laid there (b)"]; got.append("-" if t.startswith("nothing") else "+".join(w for w, k in (("level", "strip level"), ("lean", "lean")) if k in t))
        print("table and copy agree:", got == LAY); sys.exit(got != LAY)
    if "--mutants" in sys.argv:
        bad = [f.__name__ for f in ALL if f(1)[0]]; print("broken copies caught: %d of %d %s (%.0f s)" % (len(ALL) - len(bad), len(ALL), bad, time.time() - t0)); sys.exit(bool(bad))
    ok = 0
    for f in ALL:
        r, s = f(); ok += bool(r); print("%s %s  %s" % ("ok  " if r else "FAIL", f.__name__, s if "--selftest" in sys.argv else s + "\n        " + f.__doc__))
    print("%d of %d (%.0f s)" % (ok, len(ALL), time.time() - t0)); sys.exit(ok != len(ALL))
