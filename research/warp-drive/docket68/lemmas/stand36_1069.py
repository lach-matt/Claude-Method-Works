#!/usr/bin/env python3
"""Own sums for STAND36-1069 (item 1069, helper A). Checks v01 to v24.
  --selftest : all checks;  --mutants : one broken copy of each, every one has to fail.
Needs numpy, scipy, sympy. One process, one thread. Nothing is read from the record here."""
import os, sys, itertools, math
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(k, "1")
import numpy as np
from scipy.linalg import expm
import sympy as sp

BROKEN = None                       # name of the check that is broken on purpose
def b(name, right, wrong): return wrong if BROKEN == name else right
CHECKS = []
def check(f): CHECKS.append(f); return f
rk = lambda M, t=1e-9: int(np.linalg.matrix_rank(np.array(M, float), tol=t))

# ---- helpers ------------------------------------------------------------------------------------
def gens(eta):
    N = len(eta); G = []
    for i, j in itertools.combinations(range(N), 2):
        E = np.zeros((N, N)); E[i, j] = 1; E[j, i] = -1; G.append(E @ eta)
    return G
def kept(G, normals):               # moves that leave a set of straight sheets where they are
    return len(G) - rk(np.array([np.concatenate([g @ v for v in normals]) for g in G]).T)
def so_gens(n, idx, time=None):     # turns (and pushes) among the directions idx of n
    out = []
    for i, j in itertools.combinations(idx, 2):
        A = np.zeros((n, n)); A[i, j] = 1; A[j, i] = (1 if time in (i, j) else -1); out.append(A)
    return out
def noughts(n, A):                  # parts of a symmetric n x n table that the turns A force to nought
    P = [(a, c) for a in range(n) for c in range(a, n)]; rows = []
    for g in A:
        M = []
        for (a, c) in P:
            h = np.zeros((n, n)); h[a, c] = h[c, a] = 1; M.append((g.T @ h + h @ g).flatten())
        rows.append(np.array(M).T)
    u, s, vt = np.linalg.svd(np.vstack(rows)); r = int((s > 1e-9).sum()); null = vt[r:]
    return sum(1 for k in range(len(P)) if np.abs(null[:, k]).max() < 1e-9), len(P)

# ---- counts --------------------------------------------------------------------------------------
@check
def v01():
    "with m further ways gravity has 10 + 4m + m(m+1)/2 parts: 15 with one (10, 4, 1), 36 with four (10, 16, 10)"
    f = lambda m: (10, 4*m, m*(m+1)//2); n = b('v01', 1, 2)
    return f(n) == (10, 4, 1) and sum(f(n)) == 15 and f(4) == (10, 16, 10) and sum(f(4)) == 36, [f(1), f(4)]
@check
def v02():
    "noughts kept by our own sky's turns and pushes: 22 of 36; by turns alone 18; beside a mass 13; with in and out alone 10, 9 of 15"
    L = so_gens(8, range(4), 0); R = so_gens(8, [1, 2, 3]); S = so_gens(8, b('v02', [2, 3], [1, 2, 3]))
    got = [noughts(8, L)[0], noughts(8, R)[0], noughts(8, S)[0],
           noughts(5, so_gens(5, range(4), 0))[0], noughts(5, so_gens(5, [1, 2, 3]))[0]]
    return got == [22, 18, 13, 10, 9], got
@check
def v03():
    "two mirrors a part: 28 of 36 need both their mirrors broken; one broken mirror turns on none"
    n = 8; off = list(itertools.combinations(range(n), 2)); broken = b('v03', {4}, {4, 5})
    return len(off) == 28 and not [p for p in off if set(p) <= broken], len(off)
@check
def v04():
    "moves left by 0 to 4 straight sheets, any slants and pushes: 36, 28, 21, 15, 10; in five directions 15, then 10"
    rng = np.random.default_rng(4); eta = np.diag([1.]*7 + [-1., -1.]); G = gens(eta); null = np.eye(9)[0] + np.eye(9)[7]
    ok = []
    for _ in range(5):
        V = []
        for k in range(b('v04', 4, 3)):
            v = np.zeros(9); v[1:5] = rng.normal(size=4); v += rng.normal() * null; V.append(v)
        ok.append([len(G)] + [kept(G, V[:k]) for k in range(1, len(V) + 1)])
    g5 = gens(np.diag([1.]*4 + [-1., -1.])); w = np.zeros(6); w[1] = 1; w += .7 * (np.eye(6)[0] + np.eye(6)[4])
    return all(o == [36, 28, 21, 15, 10] for o in ok) and len(g5) == 15 and kept(g5, [w]) == 10, ok[0]
@check
def v05():
    "four hidden ways, glued or not, gravity held, clocks not alike everywhere: what keeps the pace turns a three-way skin: 10 + 0, 1, 2, 3, 4 or 6, never 15, never over 16"
    iso = {1: [0], 2: [0, 1], 3: [0, 1, 3]}          # sizes of the turns about a spot in 1, 2, 3 ways
    dims = {0} | {o + s for o in (1, 2, 3) for s in iso[o]}
    got = sorted(10 + d for d in dims); want = [10, 11, 12, 13, 14, 16]
    return got == b('v05', want, [10, 11, 12, 13, 16]), got
@check
def v06():
    "14 is there: pace W(w), two ways a ball's skin, one a ring: four moves of the hidden shape keep the pace (Killing's equation)"
    w, th, ph, x = sp.symbols('w theta phi x'); a, c = sp.Function('a')(w), sp.Function('c')(w); X = [w, th, ph, x]
    g = sp.diag(1, a**2, a**2*sp.sin(th)**2, c**2)
    K = [(0, 0, 0, 1), (0, 0, 1, 0), (0, sp.sin(ph), sp.cos(ph)*sp.cot(th), 0),
         (0, sp.cos(ph), b('v06', -1, 1)*sp.sin(ph)*sp.cot(th), 0)]
    def lie(k): return [sp.simplify(sum(k[m]*sp.diff(g[i, j], X[m]) + g[m, j]*sp.diff(k[m], X[i]) + g[i, m]*sp.diff(k[m], X[j])
                                        for m in range(4))) for i in range(4) for j in range(i, 4)]
    return all(all(e == 0 for e in lie(k)) for k in K), 10 + len(K)
# ---- light's pace, sizes, holes -------------------------------------------------------------------
def ricci(g, X):
    n = len(X); gi = g.inv()
    G = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(n))/2
           for k in range(n)] for j in range(n)] for i in range(n)]
    return sp.Matrix(n, n, lambda j, k: sp.simplify(sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) +
           sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))))
@check
def v07():
    "a warm far end: ground with nothing in it, weight + push nought at every spot, and yet light's pace by shared marks falls"
    t, x, y, u, z = sp.symbols('t x y u z', positive=True); L, h = sp.symbols('L h', positive=True); D = 5
    f = 1 - (z/h)**b('v07', D - 1, D - 2); g = sp.diag(-f, 1, 1, 1, 1/f)*L**2/z**2
    R = ricci(g, [t, x, y, u, z]); empty = sp.simplify(R + (D - 1)/L**2*g) == sp.zeros(5)
    pace = [float(sp.sqrt(f).subs({z: s*h}).subs(h, 1)) for s in (sp.Rational(1, 10), sp.Rational(1, 2), sp.Rational(9, 10))]
    return bool(empty) and pace[0] > pace[1] > pace[2] and pace[2] < .6, [round(p, 3) for p in pace]
@check
def v08():
    "weight + push feeds the *spread* of the slope of ln(clock/ruler): R^x_x - R^t_t = div grad ln(N/a), two hidden ways"
    t, x, z, v = sp.symbols('t x z v'); N, a, c = [sp.Function(s)(z, v) for s in 'Nac']
    R = ricci(sp.diag(-N**2, a**2, 1, c**2), [t, x, z, v]); F = sp.log(N/a); s = N*a*c
    div = (sp.diff(s*sp.diff(F, z), z) + sp.diff(s/c**2*sp.diff(F, v), v))/s
    return sp.simplify(R[1, 1]/a**2 + b('v08', 1, -1)*R[0, 0]/N**2 - div) == 0, 'exact'
@check
def v09():
    "a bare hole of five directions has no law's part at all (all 15 nought); drawn twice as large it is as good a solution, of another amount"
    t, r, A, B, C = sp.symbols('t r A B C', positive=True); q = sp.symbols('q', positive=True)
    f = 1 - q/r**b('v09', 2, 1); S = sp.sin
    g = sp.diag(-f, 1/f, r**2, r**2*S(A)**2, r**2*S(A)**2*S(B)**2)
    return ricci(g, [t, r, A, B, C]) == sp.zeros(5), 'empty for every size q'
@check
def v10():
    "what passes still shows in the shape: time x in/out over the weight's own part is (D-2)/(D-3) x speed: 3/2 in five, 6/5 in eight"
    def ratio(D, v):
        gam = 1/math.sqrt(1 - v*v); uu = np.zeros(D); uu[0] = -gam; uu[1] = gam*v
        eta = np.diag([-1.] + [1.]*(D - 1)); h = np.outer(uu, uu) + eta/(D - b('v10', 2, 3)); return -h[0, 1]/h[0, 0]
    got = ratio(5, 1e-6)/1e-6, ratio(8, 1e-6)/1e-6
    return abs(got[0] - 1.5) < 1e-6 and abs(got[1] - 1.2) < 1e-6, got
@check
def v11():
    "lines that hold still: no energy goes over (4 time passages nought), the 3 push passages are on where lines slant, net nought; the pull sits at in/out x in/out"
    N = 400; ph = 2*np.pi*(np.arange(N) + .5)/N; net = np.zeros((4, 4)); big = 0
    for p in ph:                                     # a ring of lines that slant by 30 degrees into in/out
        s, c = b('v11', .5, 0.), None; c = math.sqrt(1 - s*s); n = np.array([s*math.cos(p), s*math.sin(p), 0, c])
        T = np.eye(4) - 2*np.outer(n, n); net += T/N; big = max(big, abs(T[0, 3]))
    return big > .8 and np.abs(net[:3, 3]).max() < 1e-12 and net[3, 3] < -.4, [round(big, 3), round(net[3, 3], 3)]
@check
def v12():
    "the four passages with in/out are one arrow for all who live on the plane: nought for one only if all four are nought"
    rng = np.random.default_rng(2)
    def boost(v, d):
        g = 1/math.sqrt(1 - v*v); d = d/np.linalg.norm(d); M = np.eye(4); M[0, 0] = g; M[0, 1:] = M[1:, 0] = -g*v*d
        M[1:, 1:] += (g - 1)*np.outer(d, d); return M
    push_only = np.array(b('v12', [0., 1, 0, 0], [0., 0, 0, 0])); B = boost(.5, rng.normal(size=3))
    return abs((B @ push_only)[0]) > 1e-3 and np.abs(B @ np.zeros(4)).max() == 0, float(round((B @ push_only)[0], 3))
@check
def v13():
    "a pull back of f times its weight stops a hole let go from us only if f > 1/x; it turns where clocks go (f x - 1)/(f - 1); half gravity: 1.414; f = 2: 0.535 l on"
    x = math.sqrt(.5); step = lambda f: (f*x - 1)/(f - 1)
    def run(f):                                      # energy left over as it goes on, by our clock, pace W from x down
        W = np.linspace(x, 1e-9, 200001); left = 1 - W - f*(x - W)
        k = np.argmax(left <= 0); return W[k] if (left <= 0).any() else None
    f0 = b('v13', 1.42, 1.40); on = math.log(x/step(2.))
    return run(f0) is not None and run(1.41) is None and abs(run(2.) - step(2.)) < 1e-4 and abs(on - .535) < 1e-3, [1/x, on]
# ---- neighbours -----------------------------------------------------------------------------------
@check
def v14():
    "every sheet pushes outward and a neighbour is still stronger, if our sides are unlike: ruler 1 + 2z above, 1 + z/2 below"
    up, dn = 2., b('v14', .5, -2.); ruler = lambda z: 1 + (up*z if z > 0 else dn*z); push = up - dn
    return push > 0 and ruler(-1) < 1 < ruler(1), [push, ruler(-1), ruler(1)]
@check
def v15():
    "like sides, pushes outward, any slants: all weaker (400 tries)"
    rng = np.random.default_rng(5); bad = 0
    for _ in range(400):
        n = rng.normal(size=(4, 4)); k = b('v15', 1, -1)*abs(rng.normal(size=4)); y = rng.normal(size=4)
        bad += 1 + (k*abs(n @ y)).sum() <= 1
    return bad == 0, bad
@check
def v16():
    "half our gravity lies 0.347 l down: 2.7e7; 1.8e10 of the hole's radii; a wave as short as the hole fades before, by e^(-that)"
    l = (0.667e-9, 10.607e-6); r = (8.5e-18, 2.1e-16); d = [a*math.log(2)/2/c for a, c in zip(l, r)]
    return abs(d[0]/2.72e7 - 1) < .01 and abs(d[1]/1.75e10 - 1) < .01 and b('v16', d[0], 1.2) > 1e3, d
# ---- two things that are tied -----------------------------------------------------------------------
def J(m):
    j = np.zeros((2*m, 2*m))
    for i in range(m): j[2*i, 2*i+1] = 1; j[2*i+1, 2*i] = -1
    return j
def tied(s, m, A):
    P = np.eye(2*m)
    for i in A: P[2*i+1, 2*i+1] = -1
    return min(abs(np.linalg.eigvals(1j*J(m) @ P @ s @ P))) < 1 - 1e-9
@check
def v17():
    "each of the sixteen ties from every sure start (320 of 320), the twenty never (0 of 400); from starts five times as warm the same push ties none"
    rng = np.random.default_rng(1); j4 = J(4)
    def start(w):
        s = np.zeros((8, 8))
        for o in (0, 4):
            H = rng.normal(size=(4, 4)); S = expm(J(2) @ (H + H.T)*.3); s[o:o+4, o:o+4] = S @ S.T
        return w*s
    def run(pairs, w, n=20):
        k = 0
        for _ in range(n):
            s = start(w)
            for (p, q) in pairs:
                H = np.zeros((8, 8)); H[p, q] += 1; H[q, p] += 1; S = expm(j4 @ H*.2); k += tied(S @ s @ S.T, 4, [0, 1])
        return k
    cross = [(p, q) for p in range(4) for q in range(4, 8)]; own = [(p, q) for p in range(8) for q in range(p, 8) if (p < 4) == (q < 4)]
    got = run(cross, 1.), run(own, 1.), run(cross, b('v17', 5., 1.))
    return got == (320, 0, 0), got
@check
def v18():
    "moves of a charge that act on one another: lines of rank 2, 4, 8 join 3, 10, 36; in five directions never over rank 4, so never over ten"
    def joined(F): r = rk(F); return r*(r + 1)//2
    def lines(n, pairs):
        F = np.zeros((n, n))
        for p, q in pairs: F[p, q] = 1; F[q, p] = -1
        return F
    rng = np.random.default_rng(3); n5 = b('v18', 5, 6)
    top = max(joined((lambda A: A - A.T)(rng.normal(size=(n5, n5)))) for _ in range(50))
    got = [joined(lines(8, [(1, 2)])), joined(lines(8, [(0, 3), (1, 2)])), joined(lines(8, [(0, 3), (1, 2), (4, 5), (6, 7)])), top]
    return got == [3, 10, 36, 10], got
@check
def v19():
    "the two 36s can't be one set of moves: 16 of the table's come round, 22 of a bare bulk's (counted from the moves themselves)"
    def round_ones(G): return len(G) - rk(np.array([(g + g.T).flatten() for g in G]).T)
    def quads(pairs):
        out = []
        for i in range(8):
            for j in range(i, 8):
                H = np.zeros((8, 8)); H[i, j] += 1; H[j, i] += 1; out.append(pairs @ H)
        return out
    table = quads(J(4)); bulk = gens(np.diag([1.]*7 + b('v19', [-1., -1.], [1., -1.])))
    return (len(table), len(bulk), round_ones(table), round_ones(bulk)) == (36, 36, 16, 22), (round_ones(table), round_ones(bulk))
# ---- shells, places -----------------------------------------------------------------------------------
@check
def v20():
    "gravity's 36 by the four hidden ways' turns: 11 s, 16 p, 9 d; of all pairs of these only d with d holds a g, just one (25)"
    def dec(spins):                                  # parts as pairs of half-whole spins (j1, j2), by weights
        from collections import Counter
        W = Counter()
        for (p, q), m in spins.items():
            for a in range(p + 1):
                for c in range(q + 1): W[(p - 2*a, q - 2*c)] += m
        return W
    def count(W, p, q): return W[(p, q)] - W[(p + 2, q)] - W[(p, q + 2)] + W[(p + 2, q + 2)]
    one = {'s': {(0, 0): 1}, 'p': {(1, 1): 1}, 'd': {(2, 2): 1}}
    vec = dec({(0, 0): 4, (1, 1): 1}); sym = {}
    ks = list(vec.elements())
    from collections import Counter
    S = Counter((ks[i][0] + ks[j][0], ks[i][1] + ks[j][1]) for i in range(8) for j in range(i, 8))
    got = count(S, 0, 0), 4*count(S, 1, 1), 9*count(S, 2, 2)
    def prod(u, v):
        A, B = dec(one[u]), dec(one[v]); W = Counter()
        for k, m in A.items():
            for l, n in B.items(): W[(k[0] + l[0], k[1] + l[1])] += m*n
        return count(W, 4, 4)
    g = {u + v: prod(u, v) for u, v in ('ss', 'sp', 'sd', 'pp', 'pd', 'dd')}
    return got == (11, 16, 9) and g == b('v20', dict(ss=0, sp=0, sd=0, pp=0, pd=0, dd=1), dict(ss=0, sp=0, sd=0, pp=1, pd=0, dd=1)), (got, g)
@check
def v21():
    "the box g is the squares of the three plain d's added up: = sum z^4 - r^4/4; the cut g is one askew d times another; two d's turned odd are 36 again, by chance"
    z = sp.symbols('z1:5'); r2 = sum(a**2 for a in z); E = [[1, -1, 0, 0], [1, 1, -2, 0], [1, 1, 1, -3]]
    q = [sum(c*a**2 for c, a in zip(e, z))/sp.sqrt(sum(c*c for c in e)) for e in E]
    return sp.expand(sum(k**2 for k in q) - sum(a**4 for a in z) + r2**2/b('v21', 4, 2)) == 0 and 9*8//2 == 36, 'exact'
@check
def v22():
    "the chart's 36: 16, 10, 10; 25 of them places whose kind outruns the shell, 10 real (3d), 1 helium's"
    row = {1: [1, 18], 2: [1, 2] + list(range(13, 19)), 3: [1, 2] + list(range(13, 19))}
    gaps = [18 - len(v) for v in row.values()]; shut = (6 - 1) + 10 + 10
    return gaps == [16, 10, 10] and shut == b('v22', 25, 26) and shut + 10 + 1 == 36, (gaps, shut)
@check
def v23():
    "one count, n^2 - h^2, for an atom's places (0), light's (1) and gravity's (2) waves on a closed sky"
    return all(sum(2*j + 1 for j in range(h, n)) == n*n - b('v23', h*h, h) for h in (0, 1, 2) for n in range(3, 12)), 'n to 11'
@check
def v24():
    "room for a body at n, out of the record's 2.9 a second of growth: a bend of 9e-17 per m2 along n's four, 1e18 times our sky's growth"
    c = 2.998e8; H0 = 2.2e-18; g = b('v24', 2.9, 2.9e-9)
    return abs((g/c)**2/9.36e-17 - 1) < .01 and g/H0 > 1e18, ((g/c)**2, g/H0)

def run(quiet=False):
    bad = []
    for f in CHECKS:
        try: ok, got = f()
        except Exception as e: ok, got = False, repr(e)[:80]
        if not quiet: print(('ok  ' if ok else 'FAIL'), f.__name__, f.__doc__, '|', got)
        if not ok: bad.append(f.__name__)
    return bad
if __name__ == '__main__':
    if '--mutants' in sys.argv:
        names = [f.__name__ for f in CHECKS]; caught = 0
        for f in CHECKS:
            BROKEN = f.__name__
            try: ok, _ = f()
            except Exception: ok = False
            caught += (not ok); print(f.__name__, 'caught' if not ok else 'NOT CAUGHT')
        print(f'{caught} of {len(names)} broken copies caught'); sys.exit(caught != len(names))
    bad = run(); print(f'{len(CHECKS) - len(bad)} of {len(CHECKS)} pass'); sys.exit(bool(bad))
