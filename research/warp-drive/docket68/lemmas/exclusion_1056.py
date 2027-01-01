#!/usr/bin/env python3
"""Exclusion, and why matter sits where a field is nought (item 1056). Own code; p01 to p19.
   --selftest runs every check; --mutants runs a broken copy of each, which has to fail; --show prints the numbers."""
import sys, json, itertools, time
from math import pi, sqrt, exp, comb, factorial
import numpy as np, sympy as sy
import scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.integrate import quad
from scipy.optimize import brentq

HBC = 197.3269804e-15                                              # MeV m

def chain(Phi, h):
    """(d/dy + Phi) on a staggered chain: n + 1 places to n, so a held wave of one hand is an exact nought of it."""
    n = len(Phi)-1; m = .5*(Phi[1:]+Phi[:-1])
    return sp.diags([(-1/h+m/2)*np.ones(n), (1/h+m/2)*np.ones(n)], [0, 1], shape=(n, n+1)).tocsr()

# ---------- 1. principle, law, theorem
def p01(mut=False):
    "a half-turn field on a sheet: counted as whole-turn things its energy has no floor, as excluded ones it has; no relativity across is used"
    y = np.linspace(-6, 6, 121); h = y[1]-y[0]; A = chain(2*np.tanh(y), h).toarray(); n, m = A.shape; out = {}
    low = []
    for p in (-3., -1., 1., 3.):
        H = np.block([[p*np.eye(m), A.T], [A, -p*np.eye(n)]]); w, U = np.linalg.eigh(H); low.append(w)
        one = U@U.T; sign = U@np.diag(np.sign(w))@U.T
        if p == 1.: out = dict(anticommutator_off=float(np.abs(one-np.eye(n+m)).max()),
                                repaired_floor_off=float(abs(sign[30, 90])), steps_apart=60)
    w = np.sort(np.concatenate(low)); w = np.sort(np.abs(w)) if mut else w; odd = np.abs(w+w[::-1]).max()                          # p and -p together: a mirror
    free = lambda N: N*w[0]; held = lambda N: sum(np.sort(np.abs(w))[:N])                   # N quanta added
    a = [free(N) for N in (1, 10, 100)]; b = [held(N) for N in (1, 10, 100)]
    ok = odd < 1e-9 and a[2] < a[1] < a[0] < 0 and 0 < b[0] < b[1] < b[2]
    ok &= out['anticommutator_off'] < 1e-10 and out['repaired_floor_off'] > 1e-7
    return bool(ok), dict(out, whole_turn=a, half_turn=b, mirror_of_levels=float(odd))

def p02(mut=False):
    "a whole-turn field can't be excluded, sheets or none: what should vanish far apart is positive everywhere"
    y = np.linspace(-8, 8, 161); h = y[1]-y[0]; n = len(y); least = []
    for V in (1+0*y, 4*np.tanh(y)**2+.1, 1-.8*np.exp(-(y-2)**2)+.3*np.sin(3*y)):
        A = np.diag(2/h**2+V)-np.diag(np.ones(n-1)/h**2, 1)-np.diag(np.ones(n-1)/h**2, -1)
        w, U = np.linalg.eigh(A); K = U@np.diag(w**(-.5 if not mut else .5))@U.T; least.append(float(K.min()/K.max()))
    return all(x > 0 for x in least), dict(least_over_most=least)

def alphas():
    "seven real symmetric 16 x 16 that anticommute: the real half-turn field of seven ways and time"
    X, Z, E, I = np.array([[0, 1], [1, 0]]), np.diag([1, -1]), np.array([[0, 1], [-1, 0]]), np.eye(2)
    k = lambda *a: __import__('functools').reduce(np.kron, a)
    L = [k(E, I, X), k(E, I, Z), k(I, X, E), k(I, Z, E), k(X, E, I), k(Z, E, I), k(E, E, E)]  # real antisymmetric, 8 x 8
    for a, b in itertools.combinations(L, 2):
        assert np.abs(a@b+b@a).max() < 1e-12
    return L, [np.kron(E, a) for a in L]
def invariants(gens, n):
    "forms B with G^T B + B G = 0 for each G: how many even and how many odd under transposing"
    M = np.vstack([np.kron(g.T, np.eye(n))+np.kron(np.eye(n), g.T) for g in gens])
    u, s, v = np.linalg.svd(M.T@M); N = [x.reshape(n, n) for x in v[s < 1e-9]]
    r = lambda S: np.linalg.matrix_rank(np.array([b.ravel() for b in S]), tol=1e-8) if S else 0
    return r([b+b.T for b in N]), r([b-b.T for b in N]), N
def p03(mut=False):
    "seven ways: turns leave the real field of 8 parts one rule, an even one; with boosts (time part of an arrow) one even and one odd are left, and the odd one has no floor"
    L, al = alphas(); rot8 = [a@b/2 for a, b in itertools.combinations(L, 2)]
    E, I = np.array([[0., 1], [-1, 0]]), np.eye(2); X, Z = np.array([[0., 1], [1, 0]]), np.diag([1., -1])
    su2 = [np.kron(E, X)/2, np.kron(E, Z)/2, np.kron(I, E)/2]; su2 = [su2[0], su2[1], su2[0]@su2[1]-su2[1]@su2[0]]
    a = invariants(rot8, 8)[:2]; b = invariants(su2, 4)[:2]
    ok = all(np.allclose(x, x.T) for x in al) and all(np.allclose(x@y+y@x, 0) for x, y in itertools.combinations(al, 2))
    # a rule is the time part K of an arrow: K_i = (a_i K + K a_i)/2, and (a_j K_i + K_i a_j)/2 = delta_ij K  [second reader]
    half = [(np.kron(x, np.eye(16))+np.kron(np.eye(16), x.T))/2 for x in al]; M = np.zeros((256, 256))
    for i, x in enumerate(half):
        for j, y in enumerate(half): D = y@x-(np.eye(256) if i == j else 0); M += D.T@D
    w, U = np.linalg.eigh(M); N = [U[:, i].reshape(16, 16) for i in range(256) if w[i] < 1e-8]; r = lambda S: np.linalg.matrix_rank(np.array([z.ravel() for z in S]), tol=1e-8)
    s, o = r([z+z.T for z in N]), r([z-z.T for z in N]); odd = [z-z.T for z in N if np.abs(z-z.T).max() > 1e-8][0]
    w = np.linalg.eigvalsh(1j*odd@sum(c*x for c, x in zip((.3, -.5, .2, .7, -.1, .4, .6), al))); sig = (int((w > 1e-9).sum()), int((w < -1e-9).sum()))
    ok &= a == (1, 0) and b == (1, 3) and (s, o) == ((1, 1) if not mut else (2, 0)) and sig == (8, 8)
    return bool(ok), dict(seven_ways_even_odd=a,
        three_ways_even_odd=b, with_boosts=(s, o), signs=sig)

# ---------- 2. swap and mirror
def lap(f, v): return sy.expand(sum(sy.diff(f, x, 2) for x in v))
def p04(mut=False):
    "four mirrors make a g in three ways: four pairs; three alike and a pair; two alike beside a wall. And turned over whole, g is even"
    x = sy.symbols('x1:5'); a, b, c = x[:3]
    g1 = x[0]*x[1]*x[2]*x[3]; g2 = (a-b)*(b-c)*(a-c)*x[3]; g3 = a*b*(a*a-b*b); ok = True
    for g, V in ((g1, x), (g2, x), (g3, x[:2])): ok &= lap(g, V) == 0 and sy.Poly(g, *V).total_degree() == 4
    sw = lambda g, p, q: sy.expand(g.subs({p: q, q: p}, simultaneous=True)+g) == 0
    ok &= sw(g2, a, b) and sw(g2, a, c) and sw(g3, a, b) and all(sy.expand(g1.subs(v, -v)+g1) == 0 for v in x)
    whole = sy.expand(g1.subs({v: -v for v in x}, simultaneous=True)-g1) == 0                # two alike things in four ways
    # mirrors of the finite mirror groups, up to four ways
    irr = {1: [('A1', 1)], 2: [('A2', 3), ('B2', 4)]+[(f'I2({m})', m) for m in range(5, 13)],
           3: [('A3', 6), ('B3', 9), ('H3', 15)], 4: [('A4', 10), ('B4', 16), ('D4', 12), ('F4', 24), ('H4', 60)]}
    pool = [(r, n, m) for r in irr for n, m in irr[r]]; four = set()
    for k in range(1, 5):
        for c_ in itertools.combinations_with_replacement(pool, k):
            if sum(t[0] for t in c_) <= 4 and sum(t[2] for t in c_) == 4: four.add(tuple(sorted(t[1] for t in c_)))
    say = {('A1',)*4, ('A1', 'A2'), ('B2',)}
    return bool(ok and whole and four == (say if not mut else {('A1',)*4})), dict(four_mirrors=sorted(map(str, four)))

def p05(mut=False):
    "N alike on a line: the lowest excluded wave has degree N(N-1)/2 (1, 3, 6, 10: never 4); beside a wall N^2 (1, 4, 9)"
    ok = True; deg = []; wall = []
    for N in (2, 3, 4):
        x = sy.symbols(f'x1:{N+1}'); P = sy.prod([x[i]-x[j] for i in range(N) for j in range(i+1, N)])
        # exp(-r^2/2) P solves -lap/2 + r^2/2 with E = degree + N/2 if P is a true wave
        d = sy.Poly(sy.expand(P), *x).total_degree(); ok &= lap(P, x) == 0 and sy.Rational(N*N, 2) == d+sy.Rational(N, 2); deg.append(d)
    for N in (1, 2, 3):
        x = sy.symbols(f'x1:{N+1}'); P = sy.prod(x)*sy.prod([x[i]**2-x[j]**2 for i in range(N) for j in range(i+1, N)])
        d = sy.Poly(sy.expand(P), *x).total_degree(); ok &= lap(P, x) == 0; wall.append(d)
        ok &= sum(2*k+1+sy.Rational(1, 2) for k in range(N)) == d+sy.Rational(N, 2)
    never = all(N*(N-1)//2 != 4 for N in range(50))
    return bool(ok and never and wall == ([1, 4, 9] if not mut else [1, 3, 6])), dict(line=deg, wall=wall)

def p06(mut=False):
    "only the slope is felt: a wall where the wave is nought is pushed by slope^2/2; the trade of hard and excluded things goes by slope^2"
    L, n = 1.7, 3; E = lambda l: n*n*pi*pi/(2*l*l); push = -(E(L+1e-5)-E(L-1e-5))/2e-5; slope2 = (2/L)*(n*pi/L)**2
    ok = abs(push-slope2/2) < 1e-6*push
    out = {}
    for c in (1e3, 1e4):                                          # two hard things on a ring: k tan(kL/2) = c/2
        k = brentq(lambda k: k*np.sin(k*L/2)-c/2*np.cos(k*L/2), .5*pi/L, pi/L*(1-1e-12)); dE = k*k-(pi/L)**2
        say = -(2/c)*(2 if not mut else 1)*(2/L)*(pi/L)**2; out[c] = float(dE/say); ok &= abs(dE/say-1) < 20/(c*L)
    return bool(ok), dict(push_over_slope2=push/slope2, trade=out)

# ---------- 3. why matter is there
def held(Phi, h_, y):
    "the wave exp(-integral h Phi), and whether it has an end on both sides"
    h = y[1]-y[0]; W = np.concatenate([[0], np.cumsum(.5*(Phi[1:]+Phi[:-1])*h)])*h_; W -= W.min(); f = np.exp(-W)
    return f, bool(f[0] < 1e-3 and f[-1] < 1e-3)
def p07(mut=False):
    "densest just where the field is nought and rises; but the unlike signs hold, not the nought: four cases"
    y = np.linspace(-14, 14, 28001); t = np.tanh; r = {}
    f, a = held(t(y)*(1 if not mut else -1), 1.5, y); r['plain'] = (a, float(y[f.argmax()]))
    f, b = held(t(y)+.5, 1.5, y); r['off'] = (b, float(y[f.argmax()]))
    f, c = held(t(y)**2, 1.5, y); r['touches'] = (c, None)                    # nought there, and one sign
    f, d = held(t(y)+1.5, 1.5, y); r['no nought'] = (d, None)
    P = t(y+4)+t(y-4)-t(y); f, e = held(P, 1.5, y)
    top = y[1:-1][(f[1:-1] > f[:-2]) & (f[1:-1] > f[2:])]; zero = y[:-1][(P[:-1] < 0) & (P[1:] >= 0)]; r['three'] = (e, [round(float(q), 2) for q in top])
    f, _ = held(y*1., 2.3, y); wid = sqrt(2*np.sum(f*f*y*y)/np.sum(f*f))
    ok = a and b and not c and not d and e and abs(r['plain'][1]) < 2e-3 and abs(r['off'][1]+np.arctanh(.5)) < 2e-3
    ok &= len(top) == len(zero) == 2 and np.abs(top-zero).max() < 3e-3 and abs(wid-1/sqrt(2.3)) < 1e-6
    return bool(ok), r

def low(V, h, k=3):
    n = len(V); return np.sort(sla.eigsh(sp.diags([np.full(n-1, -1/h**2), 2/h**2+V, np.full(n-1, -1/h**2)], [-1, 0, 1]).tocsc(),
        k=k, sigma=-.2, return_eigenvectors=False))
def p08(mut=False):
    "a half-turn thing's own turn pays its least motion, a whole-turn thing's can't: weights squared 0, 2, 4 against 1, 3, 5 of one step"
    y = np.linspace(-9, 9, 3601); h = y[1]-y[0]; s = 1.3
    half = low(s*s*y*y-s, h)/s; other = low(s*s*y*y+s, h)/s; whole = low(s*s*y*y, h)/s
    a = 3.; t = np.tanh(y); hw = low(a*a*t*t-a/np.cosh(y)**2, h, 2)[0]; ww = low(a*a*t*t, h, 2)[0]
    lam = (-1+sqrt(1+4*a*a))/2
    ok = np.allclose(half, [0, 2, 4], atol=2e-3) and np.allclose(other, [2, 4, 6], atol=2e-3)
    ok &= np.allclose(whole, [1, 3, 5] if not mut else [0, 2, 4], atol=2e-3) and abs(hw) < 1e-3 and abs(ww-(a*a-lam*lam)) < 1e-3
    return bool(ok), dict(half=half.tolist(), other_hand=other.tolist(), whole=whole.tolist(), bent=(float(hw), float(ww)))

def cliff(n):
    X, Y, Z, I = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2); out = []
    for k in range(n//2):
        for P in (X, Y):
            m = np.eye(1)
            for j in range(n//2): m = np.kron(m, Z if j < k else P if j == k else I)
            out.append(m)
    return out
def perm(M): return sum(np.prod([M[i, p[i]] for i in range(4)]) for p in itertools.permutations(range(4)))
def p09(mut=False):
    "sixteen = four places, each full or empty; one held. Its hand is the slopes' determinant, which two alike slopes kill; g's own slope is the same sum without signs"
    G = cliff(8); g, Q = G[:4], G[4:]; a = [(g[i]-1j*Q[i])/2 for i in range(4)]; d = [x.conj().T for x in a]; ok = True
    for i in range(4):
        for j in range(4):
            ok &= np.allclose(a[i]@d[j]+d[j]@a[i], np.eye(16)*(i == j)) and np.allclose(a[i]@a[j]+a[j]@a[i], 0)
    N = sum(d[i]@a[i] for i in range(4)); w = np.round(np.linalg.eigvalsh(N)).astype(int); count = [int((w == k).sum()) for k in range(5)]
    hand = np.eye(16)
    for m in G: hand = hand@m
    rng = np.random.default_rng(3); ref = None; apart = 0
    for k in range(40):
        M = rng.normal(size=(4, 4))
        def h(M):
            A = sum(-1j*M[x, i]*g[i]@Q[x] for x in range(4) for i in range(4)); w, U = np.linalg.eigh(A)
            return float(np.real(U[:, 0].conj()@hand@U[:, 0])), w
        q, w = h(M); q *= np.sign(np.linalg.det(M)); ref = q if ref is None else ref; ok &= abs(q-ref) < 1e-8
        ok &= abs(w[0]+np.linalg.svd(M, compute_uv=False).sum()) < 1e-9
        S = M[[1, 0, 2, 3]]; ok &= abs(perm(S)-perm(M)) < 1e-9 and abs(np.linalg.det(S)+np.linalg.det(M)) < 1e-9 and h(S)[0]*h(M)[0] < 0
        T = M.copy(); T[1] = T[0]; ok &= abs(np.linalg.det(T)) < 1e-12 and abs(perm(T)) > 1e-9 and abs(h(T)[1][1]-h(T)[1][0]) < 1e-9
        apart += np.sign(perm(M)) != np.sign(np.linalg.det(M))
    return bool(ok and count == ([1, 4, 6, 4, 1] if not mut else [1, 3, 8, 3, 1]) and apart > 5), dict(sets=count, signs_differ=f'{apart} of 40')

def p10(mut=False):
    "the product of the four does nothing to held matter at first go; it joins it only to the partner stepped up once in each way: w^4/4"
    x, w = np.polynomial.hermite.hermgauss(20); wd = .7
    f0 = np.ones_like(x); f1 = sqrt(2)*x; r = wd*(x if not mut else x+.3); n = 1/sqrt(pi)
    one = n*np.sum(w*f0*r*f0); up = n*np.sum(w*f1*r*f0); two = n*np.sum(w*sqrt(.5)*(2*x*x-1)*r*f0)
    first, join = one**4, up**4; say = wd**4/4
    return bool(abs(first) < 1e-14 and abs(two) < 1e-14 and abs(join-say) < 1e-12), dict(first=float(first), joined=float(join), say=say)

def cross(L, h, spin):
    n = int(round(2*L/h))-1; x = np.linspace(-L+h, L-h, n); X, Y = np.meshgrid(x, x, indexing='ij')
    D = sp.diags([1., -2., 1.], [-1, 0, 1], shape=(n, n))/h**2; T = -(sp.kron(D, sp.eye(n))+sp.kron(sp.eye(n), D))+sp.diags((X*X*Y*Y).ravel())
    if spin:
        Z, P = np.diag([1., -1]), np.array([[0., 1], [1, 0]])
        T = sp.kron(sp.eye(2), T)+sp.kron(Z, sp.diags(X.ravel()))+sp.kron(P, sp.diags(Y.ravel()))
    return float(sla.eigsh(T.tocsc(), k=1, sigma=-.05, return_eigenvectors=False)[0])
def p11(mut=False):
    "a field that is the PRODUCT (two ways, xy): whole-turn things are held at the crossing, with weight; half-turn ones run off along the sheets"
    Ls = (3, 4.5, 6, 8); a = [cross(L, .1, False) for L in Ls[:3]]; b = [cross(L, .1, not mut) for L in Ls]
    fall = [x*L*L for x, L in zip(b, Ls)]
    ok = abs(a[2]-a[1]) < 2e-3 and 1.09 < a[2] < 1.12 and b[0] > 1.6*b[1] and b[1] > 1.4*b[2] and b[2] > 1.4*b[3] > 0
    return bool(ok), dict(whole_turn=a, half_turn=b, times_box2=fall)

# ---------- 4. the field that comes home
def p12(mut=False):
    "a field that turns once round (sine law): feeling its sine matter isn't held; feeling the cosine of half of it, it is, with a hand"
    y = np.linspace(-20, 20, 40001); h = y[1]-y[0]; th = 4*np.arctan(np.exp(y)); ok = np.abs(.5*np.gradient(th, h)**2-(1-np.cos(th)))[5:-5].max() < 1e-5
    a = 2.; ok &= np.abs(np.cos(th/2)+np.tanh(y)).max() < 1e-9
    f, sine = held(np.sin(th), a, y); g, half = held(-np.cos(th/2 if not mut else th), a, y)
    ok &= not sine and half and np.abs(g-1/np.cosh(y)**a).max() < 1e-5 and abs(f[0]-f[-1]) < 1e-6 and f[0]/f.max() > .01
    far = [float(f[0]/f.max()), float(g[0]/g.max())]
    q = np.linspace(0, 2*pi, 7); ok &= np.allclose(1-np.cos(q+2*pi), 1-np.cos(q)) and np.allclose(np.cos((q+2*pi)/2), -np.cos(q/2))
    return bool(ok), dict(sine_far=far[0], half_far=far[1], energy=float(np.sum(.5*np.gradient(th, h)**2+1-np.cos(th))*h))

def p13(mut=False):
    "counted: if matter's law comes home with the field, as many of either hand: net nought. If it comes home turned, an odd number of kinds always leaves one"
    rng = np.random.default_rng(5); net = lambda A, B: int((np.linalg.eigvalsh(B) > 0).sum()-(np.linalg.eigvalsh(A) > 0).sum()); same = []; turned = []
    for k in range(200):
        n = int(rng.integers(1, 6)); M = rng.normal(size=(n, n)); M = M+M.T; same.append(net(M, M)); turned.append((n, net(M, -M)))
    ok = all(s == 0 for s in same) and all(t % 2 == n % 2 and (n % 2 == 0 or t != 0) for n, t in turned)
    run = [int(np.sign(np.cos(pi*j))) for j in range(5)]; hands = [(run[j+1]-run[j])//2 for j in range(4)]; ok &= hands == ([-1, 1, -1, 1] if not mut else [-1]*4)
    return bool(ok), dict(run_on_hands=hands, odd_kinds_least=min(abs(t) for n, t in turned if n % 2))

def p14(mut=False):
    "two kinds that change names on the way round: unmixed one of each hand without weight; any mixing by the sine gives both weight"
    y = np.linspace(-9, 9, 361); h = y[1]-y[0]; a = 2.; out = []
    for e in (0., .1, .2, 1.):
        c, s = -a*np.tanh(y), (e if not mut else 0)*a/np.cosh(y); m = .5*(s[1:]+s[:-1])
        R = sp.diags([m/2, m/2], [0, 1], shape=(len(y)-1, len(y))).tocsr()
        # one kind climbs, the other falls; the falling one is put on the chain the other way so that each held wave is exact
        A = chain(-c, h); B = -chain(-c, h).T                      # (d + tanh), and (d - tanh) on the partner chain
        I = sp.diags(s); K = sp.diags(m)
        Dm = sp.bmat([[A, K], [I, B]]).toarray(); out.append(float(np.linalg.svd(Dm, compute_uv=False)[-1]))
    ok = out[0] < 1e-6 and out[1] > .02 and out[1] < out[2] < out[3]
    return bool(ok), dict(least_weight=out, mixing=(0, .1, .2, 1))

def p15(mut=False):
    "the sheets themselves: one still turn has one energy; two alike never lie still in one place, and come nearer only for a price"
    y = np.linspace(-25, 25, 50001); h = y[1]-y[0]; K = lambda q: 4*np.arctan(np.exp(y-q)); E = lambda f: float(np.sum(.5*np.gradient(f, h)**2+1-np.cos(f))*h)
    one = E(K(0)); gap = [float(E(K(-d/2)+(1 if not mut else -1)*K(d/2))/one) for d in (8, 6, 4, 2, 0)]
    # any way from 0 to 4 pi costs at least the sum of |root(2V)|, twice one, and only parted without end reaches it
    least = quad(lambda f: 2*abs(np.sin(f/2)), 0, 4*pi, points=[2*pi])[0]/one
    ok = abs(one-8) < 1e-4 and all(b > a for a, b in zip(gap, gap[1:])) and gap[0] > 2 and abs(least-2) < 1e-6
    return bool(ok), dict(one=one, two_over_one=gap, floor=float(least))

def p19(mut=False):
    "one field's sign is a name for matter of 16 parts; for matter that feels four (32 parts) it takes a mirror with it; and there is no room for a fifth"
    def whole(n): return cliff(n)+[__import__('functools').reduce(np.matmul, cliff(n))*(1j)**(n//2)]
    ok = True; out = {}
    for n, fields in ((8, 1), (10, 4)):
        G = whole(n); ok &= all(np.allclose(x@x, np.eye(len(x))) and np.allclose(x, x.conj().T) for x in G) and all(np.allclose(x@y+y@x, 0) for x, y in itertools.combinations(G, 2))
        d = len(G[0]); use = 7+fields; P = np.eye(d)
        for g in G[:use]: P = P@g
        def renames(flip):                                        # a U that turns just the named ones and keeps the rest
            M = np.vstack([np.kron(np.eye(d), (-1 if k in flip else 1)*G[k])-np.kron(G[k].T, np.eye(d)) for k in range(use)]) if d <= 16 else None
            if d <= 16: return np.linalg.svd(M.conj().T@M, compute_uv=False)[-1] < 1e-9
            rng = np.random.default_rng(1); X = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))  # mean over the group: nought if there is none
            for k in range(use): X = (X+(-1 if k in flip else 1)*G[k]@X@G[k])/2
            return np.abs(X).max() > 1e-9
        one, two = renames({7}), renames({0, 7}); out[d] = dict(one_field=bool(one), field_and_mirror=bool(two), room_left=len(G)-use)
    ok &= out[16]['one_field'] and not out[32]['one_field'] and out[32]['field_and_mirror'] and out[32]['room_left'] == 0
    return bool(ok if not mut else ok and out[32]['one_field']), out

# ---------- 5. amounts
def p16(mut=False):
    "the count of kinds in the glow has exclusion in it: 28 + 7/8 x 90 = 106.75; without it 118"
    b = quad(lambda x: x**3/np.expm1(x), 0, 60)[0]; f = quad(lambda x: x**3/(np.exp(x)+1), 0, 60)[0]; s = f/b
    half = 90; whole = 28; g = whole+s*half
    return bool(abs(s-7/8) < 1e-9 and abs(g-(106.75 if not mut else 118)) < 1e-6), dict(ratio=s, kinds=g, without=whole+half)

def p17(mut=False):
    "what it would look like: partners' weights squared in even steps, 1, 8, 32, 88 states, left as many as right; the first over 7 TeV if matter is under 4e-20 m wide"
    c = [0]*4
    for q in itertools.product(range(4), repeat=4):
        for s in itertools.product((0, 1), repeat=4):
            k = sum(q)+sum(s)
            if k < 4: c[k] += 1
    hand = [0]*4
    for q in itertools.product(range(4), repeat=4):
        for s in itertools.product((0, 1), repeat=4):
            k = sum(q)+sum(s)
            if k < 4: hand[k] += (-1)**sum(s)
    w = 4e-20; first = sqrt(2)*HBC/w*1e-6
    return bool(c == [1, 8, 32, 88] and hand == ([1, 0, 0, 0] if not mut else [1, 8, 0, 0]) and abs(first-6.98) < .02), dict(states=c, left_less_right=hand, first_TeV=first,
        next_TeV=[first*sqrt(k) for k in (2, 3)])

def p18(mut=False):
    "two alike things in the four hidden ways: the waves between them that exclusion leaves are the odd sets, 4 and 16; the 1, 9 and 25 (g) are out"
    x = sy.symbols('x1:5'); ok = True; sets = [(L+1)**2 for L in range(5)]
    for L, P in ((0, sy.Integer(1)), (1, x[0]), (2, x[0]*x[1]), (3, x[0]*x[1]*x[2]), (4, x[0]*x[1]*x[2]*x[3])):
        turned = P.subs({v: -v for v in x}, simultaneous=True) if L else P; ok &= sy.expand(turned-(-1)**L*P) == 0
    left = [s for L, s in enumerate(sets) if L % 2]; return bool(ok and left == ([4, 16] if not mut else [1, 9, 25])), dict(left=left, sets=sets)

ALL = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19]
if __name__ == '__main__':
    t0 = time.time(); mode = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; bad = 0
    only = sys.argv[2:] 
    for f in ALL:
        if only and f.__name__ not in only: continue
        t = time.time(); ok, d = f(mode == '--mutants'); good = ok if mode != '--mutants' else not ok; bad += not good
        print(f.__name__, ('ok' if good else 'FAIL') if mode != '--mutants' else ('caught' if good else 'SLIPPED'), f'{time.time()-t:.1f}s', f.__doc__)
        if mode == '--show': print('    ', json.dumps(d, default=str))
    print(f'{len(ALL) if not only else len(only)} run, {bad} wrong, {time.time()-t0:.0f} s'); sys.exit(bad > 0)
