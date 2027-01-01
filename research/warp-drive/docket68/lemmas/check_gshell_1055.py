#!/usr/bin/env python3
"""Second reading of the pages on the g as link, exclusion, key and on cannots (items 1055 to 1057, 1060, 1062). Own code, c01 to c24.
   --selftest runs every check; --mutants runs a broken copy of each, which has to fail. No code of the pages is used;
   c16 and c17 read two of their tables, whose place is given with --pages (default: the folder r1054 above this one)."""
import os, sys, collections, itertools as it
for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[k] = '1'
from fractions import Fraction as F
from math import comb, log2
import numpy as np, sympy as sy, scipy.sparse as ss, scipy.sparse.linalg as sl
HERE = os.path.dirname(os.path.abspath(__file__)); PAGES = os.path.dirname(HERE)
if '--pages' in sys.argv: PAGES = sys.argv[sys.argv.index('--pages')+1]
ROOMS = list(it.product((1, -1), repeat=4)); SETS = [S for k in range(5) for S in it.combinations(range(4), k)]; FULL = (0, 1, 2, 3)
def chi(S, r): return int(np.prod([r[i] for i in S])) if S else 1
W = np.array([[chi(S, r) for r in ROOMS] for S in SETS]); rk = np.linalg.matrix_rank
def shorter(keep): return np.array([[int(tuple(r[i] for i in keep) == k) for r in ROOMS] for k in it.product((1, -1), repeat=len(keep))])
def told(M): n = rk(M); return [S for S, w in zip(SETS, W) if rk(np.vstack([M, w])) == n]

def c01(bad=False):
    "forget ONE way: eight of the sixteen sums are lost; all four shorter tables side by side: only the last is"
    one = [len(told(shorter(c))) for c in it.combinations(range(4), 3)]; t = told(np.vstack([shorter(c) for c in it.combinations(range(4), 3)]))
    return one == ([8]*4 if not bad else [15]*4) and [S for S in SETS if S not in t] == [FULL], dict(told_after_one=one, lost_by_all_four=4)
def c02(bad=False):
    "forget one ROOM: all sixteen sums are lost, the last no more than the others"
    k = [len(told(np.delete(np.eye(16), i, 0))) for i in range(16)]; return k == [0 if not bad else 15]*16, k[0]
def waves(a, x):
    "d and box g (round part taken off) over like distance; a: depth, x: three walls' ways; all by squares A = a^2, X = x^2"
    r = a+sum(x); return (F(3*a-sum(x), 4*r), (a*a+sum(v*v for v in x))/F(r*r)-F(1, 2)) if r else (F(0), F(0))
MID = {(a, j): (F(a), [F(1)]*j+[F(0)]*(3-j)) for a in (0, 1) for j in range(4)}
def c03(bad=False):
    "at their middles d and box g tell the eight regions apart; d alone, or box g alone, doesn't (walls alike, mirrored)"
    v = {k: waves(*m) for k, m in MID.items()}; both = len(set(v.values())); d = len({z[0] for z in v.values()}); g = len({z[1] for z in v.values()})
    return both == (8 if not bad else 7) and d < 8 and g < 8 and v[(0, 1)] == (F(-1, 4), F(1, 2)) and v[(1, 3)] == (F(0), F(-1, 4)), dict(both=both, d=d, g=g)
def c04(bad=False):
    "but not for a place anywhere in its region: one past three walls reads, in every wave below degree six, as the middle of past two"
    p, q = [F(1, 6), F(1, 6), F(2, 3)], [F(1, 2), F(1, 2), F(0)]
    s = lambda u, k: sum(v**k for v in u); e3 = lambda u: u[0]*u[1]*u[2]
    low = s(p, 1) == s(q, 1) and s(p, 2) == s(q, 2) and waves(F(0), p) == waves(F(0), q)
    return low and ((e3(p) != 0 and e3(q) == 0) if not bad else e3(p) == e3(q)), dict(squares=[str(v) for v in p], product=[str(e3(p)), str(e3(q))])
def c05(bad=False):
    "like waves, walls alike and mirrored, depth mirrored: 1, 1, 2, 3 in degrees 0, 2, 4, 6; the square sums of degree two, four, six tell how many walls are left"
    t = sy.symbols('t'); c = sy.Poly(sy.series(1/((1-t**2)*(1-t**4)*(1-t**6)), t, 0, 8).removeO(), t).all_coeffs()[::-1]
    rng = np.random.default_rng(2); ok = True
    for _ in range(200):
        j = rng.integers(0, 4); x = np.array([int(v) for v in rng.integers(1, 9, 3)]); x[j:] = 0; x = rng.permutation(x)
        e = [1, sum(x), x[0]*x[1]+x[0]*x[2]+x[1]*x[2], x[0]*x[1]*x[2]]; ok &= max(k for k in range(4) if e[k]) == j
    return ok and c[::2] == ([1, 1, 2, 3] if not bad else [1, 1, 1, 3]), dict(count=[int(v) for v in c[::2]])
def c06(bad=False):
    "sides: a share along the cut g makes the rooms unlike, and the two sides of our plane as wholes stay alike; only the p across our plane parts them"
    side = {S: sum(chi(S, r)*(1 if r[3] > 0 else -1) for r in ROOMS) for S in SETS}; parts = [S for S in SETS if side[S]]
    twice = all(chi(FULL, r) == chi(FULL, (-r[0], r[1], r[2], -r[3])) for r in ROOMS); once = any(chi(FULL, r) != chi(FULL, r[:3]+(-r[3],)) for r in ROOMS)
    return parts == ([(3,)] if not bad else [(3,), FULL]) and twice and once, dict(parts_the_sides=parts)
def c07(bad=False):
    "gravity holds no wave cut along a sheet: the field X with X.slope F = F has div(w X) = -2 w in eight, so the sum closes as the page has it"
    z = sy.symbols('z1:5', positive=True); k = sy.symbols('k1:5', positive=True); c = sy.symbols('c1:4'); cs = list(c)+[(1-sum(a*b for a, b in zip(k, c)))/k[3]]
    f = 1+sum(a*b for a, b in zip(k, z)); w = f**-6; X = [a+b for a, b in zip(z, cs)]
    return sy.simplify(sum(x*sy.diff(f, v) for x, v in zip(X, z))-f) == 0 and sy.simplify(sum(sy.diff(w*x, v) for x, v in zip(X, z))/w+(2 if not bad else 4)) == 0, None
def gam():
    e, s, t, I = np.array([[0., 1], [-1, 0]]), np.array([[0., 1], [1, 0]]), np.diag([1., -1]), np.eye(2); k = lambda a, b, c: np.kron(np.kron(a, b), c)
    return [k(e, I, s), k(e, I, t), k(s, e, I), k(t, e, I), k(I, s, e), k(I, t, e), k(e, e, e)]
def null(M): u, s, v = np.linalg.svd(M); return v[np.sum(s > 1e-9):]
def split(N): r = lambda Z: rk(np.array([z.ravel() for z in Z]), 1e-8) if len(Z) else 0; return r([n+n.T for n in N]), r([n-n.T for n in N])
def scal(G, n): return [v.reshape(n, n) for v in null(np.vstack([np.kron(g.T, np.eye(n))+np.kron(np.eye(n), g.T) for g in G]))]
def c08(bad=False):
    "turning alone: the real half-turn thing of eight parts in seven ways has one rule, an even one; by the paper's own case B that means exclusion"
    L = gam(); s = split(scal([a@b for a, b in it.combinations(L, 2)], 8)); q = [np.kron(np.array([[0., 1], [-1, 0]]), np.eye(2)), np.kron(np.array([[0., 1], [1, 0]]), np.array([[0., 1], [-1, 0]]))]; q.append(q[0]@q[1])
    return s == ((1, 0) if not bad else (0, 1)) and split(scal(q, 4)) == (1, 3), dict(seven=s, three=split(scal(q, 4)))
def c09(bad=False):
    "speeding up: the page's forms (unchanged by it: two even, 8 up 8 down) don't hold the plain rule; as the time part of an arrow one even and one odd rule are left, and the odd one has no floor"
    L = gam(); E = np.array([[0., 1], [-1, 0]]); al = [np.kron(E, a) for a in L]; n = 16; I = np.eye(n)
    S = scal(al, n); plain_in = min(np.linalg.norm(I-sum(np.sum(I*s)*s for s in S)), 9) < 1e-6
    # arrow: K_i = (a_i K + K a_i)/2 and (a_j K_i + K_i a_j)/2 = delta_ij K ; K unchanged by turns
    sand = lambda a: .5*(np.kron(a, I)+np.kron(I, a.T)); M = [sand(a) for a in al]; rows = []
    for i in range(7):
        for j in range(7): rows.append(M[j]@M[i]-(np.eye(n*n) if i == j else 0))
    A = sum(r.T@r for r in rows); w, V = np.linalg.eigh(A); K = [V[:, i].reshape(n, n) for i in range(n*n) if w[i] < 1e-8]; es = split(K)
    odd = [k-k.T for k in K if np.abs(k-k.T).max() > 1e-6][0]; p = np.array([.3, -.5, .2, .7, -.1, .4, .6]); H = 1j*odd@sum(x*a for x, a in zip(p, al)); ev = np.linalg.eigvalsh((H+H.conj().T)/2)
    sig = (int((ev > 1e-9).sum()), int((ev < -1e-9).sum()))
    return split(S) == (2, 0) and not plain_in and es == ((1, 1) if not bad else (2, 0)) and sig == (8, 8), dict(unchanged=split(S), arrow=es, odd_energies=sig)
def low(N, ways):
    d = s = 0
    while N: c = min(N, comb(d+ways-1, ways-1)); s += c*d; N -= c; d += 1
    return s
def c10(bad=False):
    "alike things: on a line degrees 1, 3, 6, 10; in the four hidden ways 1, 2, 3, 4: five alike ones do reach four (one uncut, four p's filled), and that wave is a true one, odd in every swap"
    v = sy.symbols('v0:20'); M = sy.Matrix(5, 5, lambda i, j: 1 if j == 0 else v[4*i+j-1]); D = sy.expand(M.det()); P = sy.Poly(D, *v)
    sw = sy.expand(D.subs({**{v[i]: v[4+i] for i in range(4)}, **{v[4+i]: v[i] for i in range(4)}}, simultaneous=True)+D) == 0
    return [low(n, 1) for n in (2, 3, 4, 5)] == [1, 3, 6, 10] and [low(n, 4) for n in (2, 3, 4, 5)] == ([1, 2, 3, 4] if not bad else [1, 3, 6, 10]) and P.total_degree() == 4 and P.is_homogeneous and sw and sum(sy.diff(D, x, 2) for x in v) == 0, None
def line(f, X=14, n=1401):
    x = np.linspace(-X, X, n); h = x[1]-x[0]; U = f(x); d = np.gradient(U, h); o = []
    for s in (1, -1): o.append(float(sl.eigsh(ss.diags([2/h**2+U**2-s*d, -np.ones(n-1)/h**2, -np.ones(n-1)/h**2], [0, 1, -1]).tocsc(), k=1, sigma=-.01, return_eigenvectors=False)[0]))
    return o
def c11(bad=False):
    "held without weight because the signs differ; a field that only touches nought holds too, but with weight and both hands alike (0.34 of a step-free one's 1)"
    a = line(np.tanh); b = line((lambda x: np.tanh(x)**2) if not bad else np.tanh); c = line(lambda x: 1+0*x)
    return abs(a[0]) < 1e-3 and a[1] > .99 and abs(b[0]-b[1]) < 1e-6 and .3 < b[0] < .4 and c[0] > 1, dict(turn=a, touches=b, flat=c)
def prod2(X, n, both):
    x = np.linspace(-X, X, n); h = x[1]-x[0]; L = ss.diags([2*np.ones(n), -np.ones(n-1), -np.ones(n-1)], [0, 1, -1])/h**2; lap = ss.kron(L, ss.identity(n))+ss.kron(ss.identity(n), L)
    a, b = [m.ravel() for m in np.meshgrid(x, x, indexing='ij')]; t = np.tanh; dt = lambda u: 1/np.cosh(u)**2; s1, s2, s3 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
    if both: H = ss.kron(lap+ss.diags(t(a)**2+t(b)**2), np.eye(4))+ss.kron(ss.diags(dt(a)), -1j*np.kron(s1, np.eye(2))@np.kron(s3, s1))+ss.kron(ss.diags(dt(b)), -1j*np.kron(s2, np.eye(2))@np.kron(s3, s2))
    else: H = ss.kron(lap+ss.diags((t(a)*t(b))**2), np.eye(2))+ss.kron(ss.diags(dt(a)*t(b)), -1j*s1@s3)+ss.kron(ss.diags(t(a)*dt(b)), -1j*s2@s3)
    return float(sl.eigsh(H.tocsc(), k=1, sigma=-.02, return_eigenvectors=False)[0])
def c12(bad=False):
    "the product alone holds no half-turn thing at the crossing (two sheets for four): its lowest goes to nought as the box grows, near 1/size^2; two fields each by itself: nought at once"
    e = [prod2(X, n, bad) for X, n in ((6, 49), (9, 73), (12, 97))]; two = prod2(6, 49, True)
    return e[0] > e[1] > e[2] > .005 and 3 < e[0]/e[2] < 6 and abs(two) < .02, dict(product=e, two_fields=two)
def c13(bad=False):
    "the hand is the determinant of the four slopes and not the product's slope (the same sum without signs)"
    rng = np.random.default_rng(5); per = lambda S: sum(np.prod([S[i, p[i]] for i in range(4)]) for p in it.permutations(range(4))); dif = 0
    for _ in range(200):
        S = rng.normal(size=(4, 4)); T = S[[1, 0, 2, 3]]; assert abs(per(S)-per(T)) < 1e-9 and np.linalg.det(S)*np.linalg.det(T) < 0; dif += np.sign(per(S)) != np.sign(np.linalg.det(S))
    S[1] = S[0]; return (abs(np.linalg.det(S)) < 1e-9 and 0 < dif < 200) if not bad else dif == 0, dict(differ=int(dif), of=200)
def c14(bad=False):
    "35 rays of light fix 35 of 36 amounts, none idle; one free way fixes 7 of the 8 slopes of the size, two fix all"
    D = 8; E = np.eye(D); V = [E[0]+s*E[i] for i in range(1, D) for s in (1, -1)]+[np.sqrt(2)*E[0]+E[i]+E[j] for i in range(1, D) for j in range(i+1, D)]; iu = list(zip(*np.triu_indices(D)))
    A = np.array([[(2 if a != b else 1)*v[a]*v[b] for a, b in iu] for v in V]); ok = len(V) == 35 == rk(A) and all(rk(np.delete(A, i, 0)) == 34 for i in range(35)); h = null(A)[0]; h = h/h[0]
    ok &= all(abs(x-(0 if a != b else (1 if a == 0 else -1))) < 1e-9 for x, (a, b) in zip(h, iu)); rng = np.random.default_rng(3); B = rng.normal(size=(D, D)); g = B@np.diag([-1.]+[1]*7)@B.T; gi = np.linalg.inv(g); R = []
    for _ in range(2): u = rng.normal(size=D); R.append((np.eye(D)-np.outer(u, u@g)/(u@g@u))@(2*np.outer(u, u)-(u@g@u)*gi))
    r = (rk(R[0], 1e-8), rk(np.vstack(R), 1e-8)); return ok and r == ((7, 8) if not bad else (8, 8)), dict(free_ways=r)
def c15(bad=False):
    "the hill: R_AB = kappa(slopes + V g/3) in eight; kappa V = 3 x the value that comes four times or more; it is the least one only while no field changes in time"
    D, K, V = sy.symbols('D K V'); ok = sy.simplify(-(K/2+V)+((D-2)/2*K+D*V)/(D-2)-2*V/(D-2)) == 0
    z = sy.symbols('z0:8'); f = 1+z[4]**2/3+sy.exp(z[5])/5+z[6]*z[4]**2/7; X = {v: sy.Rational(i+1, 9) for i, v in enumerate(z)}        # bend of eta/f^2 by hand from its own tie
    et = [-1]+[1]*7; G = [[[0]*8 for _ in range(8)] for _ in range(8)]; l = [-sy.diff(f, v)/f for v in z]
    for a, b, c in it.product(range(8), repeat=3): G[a][b][c] = (l[c] if a == b else 0)+(l[b] if a == c else 0)-(et[a]*et[b]*l[a] if b == c else 0)
    Ric = lambda b, c: sum(sy.diff(G[a][b][c], z[a])-sy.diff(G[a][b][a], z[c]) for a in range(8))+sum(G[a][a][e]*G[e][b][c]-G[a][c][e]*G[e][b][a] for a in range(8) for e in range(8) if G[e][b][c] != 0 or G[e][b][a] != 0)
    lhs = (Ric(1, 1)*f**2).subs(X).evalf(30); rhs = (f*sum(sy.diff(f, v, 2) for v in z[4:])-7*sum(sy.diff(f, v)**2 for v in z[4:])).subs(X).evalf(30); ok &= abs(lhs-rhs) < 1e-20
    et = np.diag([-1.]+[1.]*7); S = np.zeros((8, 4)); S[0, 0], S[4, 1], S[5, 2], S[6, 3] = .9, 1., .7, .4; v = 1.2; val = np.sort(np.linalg.eigvals(et@(S@S.T+v*et/3)).real); four = [x for x in val if sum(abs(val-x) < 1e-9) >= 4]
    return ok and abs(3*four[0]-v) < 1e-9 and ((val[0] < four[0]-.1) if not bad else val[0] == four[0]), dict(in_time=[round(float(x), 3) for x in val])
def table(p): return [l.rstrip('\n').split('\t') for l in open(os.path.join(PAGES, p), encoding='utf-8')]
def c16(bad=False):
    "K's table by its own .tsv: 1, 6, 13, 44, 2; of the six three refuse the g itself and nothing else (18, 44, 59); ten rows by lot, marked blind"
    r = table('GKEY-1056.tsv')[1:]; c = collections.Counter(x[6] for x in r); own = [x[0] for x in r if x[6] == 'shuts out' and x[7] == 'g1']
    mine = dict(zip((13, 15, 23, 32, 40, 48, 59, 63, 65, 66), zip('NNNNBNNN?N', 'NNNBBBBN?N', 'NNNBBNNN?N'))); let = {'nothing': 'N', 'bears': 'B', 'shuts out': 'X', 'answers': 'A', "can't tell yet": '?'}; K = {int(x[0]): (let[x[6]], let[x[10]], let[x[12]]) for x in r}
    same = [sum(mine[i][j] == K[i][j] for i in mine) for j in range(3)]
    return [c[k] for k in ('answers', 'shuts out', 'bears', 'nothing', "can't tell yet")] == [1, 6, 13, 44, 2] and own == (['18', '44', '59'] if not bad else []) and same == [8, 7, 6], dict(g_s_p_alike_of_ten=same)
def c17(bad=False):
    "B's sorting by its own .tsv: 153 told, 91 cannots, 11 of sign, 5 of them of the hidden ways' mirrors, 4 of reach"
    v = [x[3] for x in table('CANNOTS-1057.tsv') if x[0].endswith('sorted')]; n = [len(v), sum(not x.startswith('no cannot') for x in v), sum(x.startswith('sign') for x in v), sum('mirrors' in x for x in v), sum(x.startswith('reach') for x in v)]
    return n == ([153, 91, 11, 5, 4] if not bad else [153, 91, 11, 16, 4]), n
def ent(rho): w = np.linalg.eigvalsh(rho); w = w[w > 1e-12]; return float(-(w*np.log2(w)).sum())
def part(rho, keep, n=4):
    T = rho.reshape([2]*2*n); k = n
    for i in sorted(set(range(n))-set(keep), reverse=True): T = np.trace(T, axis1=i, axis2=i+k); k -= 1
    return T.reshape(2**len(keep), -1)
def c18(bad=False):
    "ties: the cut g as a wave ties nothing; the uncut wave and the g, half and half: each way one full bit with the other three; with a tenth of the g 0.08"
    o = np.ones(16)/4; g = W[-1]/4; S = lambda v: ent(part(np.outer(v, v), (0,))); a = S(g), S((o+g)/2**.5), S(np.sqrt(.99)*o+.1*g)
    return abs(a[0]) < 1e-9 and abs(a[1]-1) < 1e-9 and abs(a[2]-(.0808 if not bad else .8)) < 1e-3, a
def c19(bad=False):
    "odd under swap: one bit at the least by the count; d = 2: just one odd state; k positions ask k times the room, widths k^(1/3), energies k^(2/3)"
    rng = np.random.default_rng(6); lo = []
    for d in (2, 3, 4, 5):
        for _ in range(200): A = rng.normal(size=(d, d)); A = A-A.T; A /= np.linalg.norm(A); lo.append((ent(A@A.T), log2(d if d % 2 == 0 else d-1)))
    return min(x for x, _ in lo) > 1-1e-9 and all(x <= t+1e-9 for x, t in lo) and [round(k**(1/3), 2) for k in (2, 3, 4)] == [1.26, 1.44, 1.59] and [round(k**(2/3), 2) for k in (2, 3, 4)] == ([1.59, 2.08, 2.52] if not bad else [2, 3, 4]), None
def c20(bad=False):
    "the hill with one g has a floor only from -2 to 4 times its round part, 16 rooms over nought and 8 under; 15 halvings from 14.6 um to 0.667 nm; 28 + 7/8 x 90 = 106.75"
    rng = np.random.default_rng(7); U = rng.normal(size=(4000, 4)); U = np.vstack([U, np.eye(4), np.ones(4)]); U /= np.linalg.norm(U, axis=1)[:, None]; q = (U**4).sum(1)-.5; low_ = lambda c: (1+c*q).min()
    ok = low_(-1.99) > 0 > low_(-2.01) and low_(3.99) > 0 > low_(4.01) and abs(q[-1]+.25) < 1e-9 and abs(q[-2]-.5) < 1e-9; h = log2(14.6e-6/.667e-9)
    return ok and (14 < h < 15 if not bad else h > 15) and 28+F(7, 8)*90 == F(427, 4), dict(halvings=round(h, 2))
def c21(bad=False):
    "a turn of a field holds as many states as there are whole numbers from nought below the grip a: two for 1 < a <= 2; weight squared n(2a - n)"
    def held(a, X=25, n=5001):
        y = np.linspace(-X, X, n); h = y[1]-y[0]; U = a*np.tanh(y); d = np.gradient(U, h); w = np.sort(sl.eigsh(ss.diags([2/h**2+U**2-d, -np.ones(n-1)/h**2, -np.ones(n-1)/h**2], [0, 1, -1]).tocsc(), k=6, sigma=-.01, return_eigenvectors=False)); return [float(v) for v in w if v < a*a-.01]
    ok = True
    for a in (.8, 1.3, 1.9, 2.3, 3.4): g = held(a); s = [n*(2*a-n) for n in range(9) if n < (a if not bad else a+1)]; ok &= len(g) == len(s) and np.allclose(g, s, atol=5e-3)
    return ok, None
def c22(bad=False):
    "two sheets, turn and back: the joining weight falls as 4^a G(a+1/2)/(root pi G(a)) e^(-a gap), and not twice as steep"
    from math import gamma, pi, sqrt, exp
    o = []
    for a in (1., 2.):
        for D in (5., 7.):
            n = 8001; y = np.linspace(-22, 22+D, n); h = y[1]-y[0]; U = a*(np.tanh(y)-np.tanh(y-D)-1); m = .5*(U[1:]+U[:-1]); A = ss.diags([(-1/h+m/2), (1/h+m/2)], [0, 1], shape=(n-1, n)).tocsr()[:, :-1]
            w = float(np.min(np.abs(sl.eigsh(ss.bmat([[None, A], [A.T, None]]).tocsc(), k=2, sigma=1e-9, return_eigenvectors=False)))); o.append(w/(4**a*gamma(a+.5)/(sqrt(pi)*gamma(a))*exp(-a*D*(1 if not bad else 2))))
    return all(abs(x-1) < .01 for x in o), [round(x, 4) for x in o]
def c23(bad=False):
    "bits under the edge: four alike walls 5 patterns, 2.32; walls thinner than half our plane 2 patterns, 1 bit; second state 4.9 TeV at the least for 4e-20 m, 7.0 held firmly"
    P = lambda a, t: 1+(2*a-1 < a*a)+3*((2*1.0001-1)/t**2 < a*a if t < 1 else 2*a-1 < a*a); s = {P(a, 1) for a in np.linspace(1.01, 2, 30)}, {P(a, .49 if not bad else 1) for a in np.linspace(1.01, 2, 30)}
    e = 1.973269804e-7/4e-20/1e12; return s == ({5}, {2}) and abs(log2(5)-2.3219) < 1e-3 and abs(e-4.93) < .01 and abs(2**.5*e-6.98) < .01, dict(patterns=[sorted(map(int, x)) for x in s], TeV=(round(e, 2), round(2**.5*e, 2)))
def c24(bad=False):
    "the life and the price, redone: thickness 2.2e-20 m, plane's push 2.6e53 J/m^3, a = 1.5: 1e-26 s by shaking; a body's pairs 2.8e22 J, 4.6e4 README energies"
    hb, c = 1.054571817e-34, 2.99792458e8; hc = hb*c; E = 8.9e12*1.602176634e-19; t = hc/E; m = 2**.5*E; y = np.linspace(-18, 18, 7201); h = y[1]-y[0]; f0 = np.cosh(y)**-1.5; f0 /= np.sqrt((f0*f0).sum()*h)
    f1 = np.sinh(y)/np.cosh(y)**1.5; f1 /= np.sqrt((f1*f1).sum()*h); q = abs((f0*np.gradient(f1, h)).sum()*h); g2 = (m*q/t)**2*hc**2/(2.6e53*hc**3); life = hb*32*np.pi/(g2*m); J = 1.4e28*m
    return 5e-27 < life < 5e-26 and abs(J/2.8e22-1) < .03 and abs(J/6.1e17/4.6e4-1) < (.05 if not bad else 0), dict(life=life, joule=J, readmes=J/6.1e17)
ALL = [v for k, v in sorted(globals().items()) if k[0] == 'c' and k[1:].isdigit()]
if __name__ == '__main__':
    mut = '--mutants' in sys.argv; bad = 0
    for f in ALL:
        ok, info = f(mut); good = ok if not mut else not ok; bad += not good
        print(f.__name__, ('ok  ' if ok else 'WRONG ') if not mut else ('caught ' if not ok else 'SLIPPED THROUGH '), f.__doc__ if not mut else '', '' if mut or info is None else info)
    print(f'{len(ALL)} run, {bad} wrong' if not mut else f'{len(ALL)-bad} of {len(ALL)} broken copies caught'); sys.exit(bool(bad))
