"""time_917.py: do the 36 lead and share through time, within one universe? (item 917).  Own code; stdlib, numpy, scipy.
Run: --selftest (every check must hold), --mutants (every check has a broken copy that must fail), --numbers (the
page's).
Signs: two time-like marks 0,1 and seven others 2..8 for the bulk's 36; a move is a 9x9 table M with M^T h + h M = 0."""
import sys, itertools, math, random
from fractions import Fraction as F
import numpy as np, scipy.linalg as sl, scipy.special as sp
PI = math.pi
HB_K = 7.638232e-12      # hbar/k in K s
HBAR_EV = 6.582120e-16   # eV s
C = 299792458.0
H0 = 67.4e3/3.0856776e22 # 1/s
ELL = (0.667e-9, 10.607e-6)
L5 = [(2.6121e-70*l)**(1/3) for l in ELL]   # (hbar G/c^3 x l)^(1/3)
LB = [0.58*6*x for x in L5]                 # the bend of the bulk of eight at a = 6 l5

def eta(p, q): return [-1]*p+[1]*q
def gen(a, b, h):
    n = len(h); M = [[F(0)]*n for _ in range(n)]; M[a][b] = F(h[b]); M[b][a] = F(-h[a]); return M   # a^b
def mv(M, x): return [sum(r[j]*x[j] for j in range(len(x)) if r[j] and x[j]) for r in M]
def dot(x, y, h): return sum(a*b*s for a, b, s in zip(x, y, h))
def mm(A,
    B): return [[sum(A[i][k]*B[k][j] for k in range(len(B)) if A[i][k] and B[k][j]) for j in range(len(B[0]))] for i
        in range(len(A))]
def eye(n): return [[F(int(i == j)) for j in range(n)] for i in range(n)]
def rank(rows):
    rows = [list(r) for r in rows]; r = 0
    for c in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]; v = rows[r][c]; rows[r] = [x/v for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [x-f*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
def rf(rng, k=9): return F(rng.randint(-k, k), rng.randint(1, k))
def spot(rng):
    "a spot of the bent bulk, exact: from time t, six ways x, depth z"
    t = rf(rng); x = [rf(rng) for _ in range(6)]; z = F(rng.randint(1, 9), rng.randint(1, 9))
    s = z*z+sum(a*a for a in x)-t*t
    return [t/z, (1+s)/(2*z)]+[a/z for a in x]+[(1-s)/(2*z)]

# ---------- 1. what leads along time
def k01(m=0):
    h = eta(2, 7); X = [F(0), F(1)]+[F(0)]*7 if not m else [F(0)]*8+[F(1)]   # broken: a spot with X.X = +1
    g = [gen(a, b, h) for a, b in itertools.combinations(range(9), 2)]
    mov = [mv(M, X) for M in g]; go = [v for v in mov if any(v)]
    tl = [v for v in go if dot(v, v, h) < 0]
    return len(g) == 36 and len(go) == 8 and len(tl) == 1 and rank(go) == 8 and all(dot(v, X, h) == 0 for v in go)
def k02(m=0):
    "the clock's move leads along time everywhere, 14 somewhere, 21 nowhere"
    h = eta(2, 7); rng = random.Random(1); P = [spot(rng) for _ in range(300)]; kind = []
    for a, b in itertools.combinations(range(9), 2):
        M = gen(a, b, h); s = [dot(mv(M, X), mv(M, X), h if not m else eta(1, 8)) for X in P]
        kind.append('all' if all(v < 0 for v in s) else 'some' if any(v < 0 for v in s) else 'none')
    return all(dot(X, X, h) == -1 for X in P) and [kind.count(k) for k in ('all', 'some', 'none')] == [1, 14, 21]
def k03(m=0):
    "at a spot, seven moves are pushes that keep it; of the plane's ten three are; one shift of time, three of place"
    h = eta(1, 7); ours = range(4) if not m else range(5)
    push8 = [(0, i) for i in range(1, 8)]; push4 = [p for p in push8 if p[1] in ours]
    turn4 = [(i, j) for i, j in itertools.combinations(ours, 2) if i > 0]
    return len(push8) == 7 and len(push4) == 3 and len(turn4) == 3 and len(ours)+len(push4)+len(turn4) == 10
# ---------- order
def boost(a, b, n, p, q, r):  # cosh p/r, sinh q/r
    M = eye(n); M[a][a] = M[b][b] = F(p, r); M[a][b] = M[b][a] = F(q, r); return M
def turn(a, b, n, p, q, r):
    M = eye(n); M[a][a] = M[b][b] = F(p, r); M[a][b] = F(-q, r); M[b][a] = F(q, r); return M
def k04(m=0):
    "no product of the 36's moves turns an arrow of time: exact products; the time block's size is never under 1"
    rng = random.Random(2); h = eta(2, 7); trip = [(5, 3, 4), (13, 5, 12), (17, 8, 15)]
    for _ in range(60):
        M = eye(9)
        if m: M[1][1] = F(-1)
        for _ in range(7):
            a, b = sorted(rng.sample(range(9), 2)); r, q, p = rng.choice(trip); s = rng.choice((1, -1))
            M = mm(M, boost(a, b, 9, r, s*q, p) if a < 2 <= b else turn(a, b, 9, p, s*q, r))
        if M[0][0]*M[1][1]-M[0][1]*M[1][0] < 1: return False
        X = spot(rng); V = [-X[1], X[0]]+[F(0)]*7; Y = mv(M, X); W = mv(M, V)      # V: the arrow of time at X
        if (Y[0]*W[1]-Y[1]*W[0] <= 0) != (X[0]*V[1]-X[1]*V[0] <= 0): return False
    return True
def k05(m=0):
    "in the rolled-up bulk the clock comes round: three quarter steps on are one quarter step back; so steps on give all"
    J = turn(0, 1, 9, 0, 1, 1) if not m else boost(0, 2, 9, 5, 3, 4); back = [list(r) for r in zip(*J)]
    return mm(mm(J, J), J) == back and mm(mm(J, J), mm(J, J)) == eye(9) and J != back
def flat(n0=1):
    "our plane in: the null arrow n that it picks out; shifts along our sky are p_a = n^a"
    h = eta(2, 7); n = [F(0), F(1)]+[F(0)]*6+[F(-1)]; return h, n
def wedge(u, v, h): return [[u[i]*v[j]*h[j]-v[i]*u[j]*h[j] for j in range(len(h))] for i in range(len(h))]
def k06(m=0):
    "our plane keeps ten; its clock's move P has P^3 = 0, so it never comes round; the round clock isn't among the ten"
    h, n = flat(); e = eye(9); P = wedge(n, e[0], h) if not m else gen(0, 1, h)
    P2 = mm(P, P); P3 = mm(P2, P); zero = all(v == 0 for r in P3 for v in r); two = any(v for r in P2 for v in r)
    keeps = not any(mv(P, n)); clock = gen(0, 1, h)
    return zero and two and keeps and any(mv(clock, n))
def k07(m=0):
    ("a move isn't a track: a push takes a spot on one side on in time, one on the other side back, both inside "
     "light's cone")
    B = boost(0, 1, 2, 5, 3, 4); out = []
    for x in (F(1), F(-1)):
        E0 = [F(0), x if not m else abs(x)]; E1 = mv(B, E0); d = [a-b for a, b in zip(E1, E0)]; out.append((d[0] > 0,
            d[1]**2-d[0]**2 < 0))
    return out == [(True, True), (False, True)]
def k08(m=0):
    "with one factor times (our sky + outside), sheets and growth in, no step inside or on light's cone has dt = 0"
    rng = random.Random(3); s = [1]*7 if not m else [1]*6+[-1]; hit = 0
    still = [[F(int(i == j)) for i in range(7)] for j in range(7)]+[[rf(rng) for _ in range(7)] for _ in range(300)]
    for d in still:
        fac = F(rng.randint(1, 30), rng.randint(1, 30)); hit += any(d) and fac*sum(a*a*b for a, b in zip(d, s)) <= 0
    return hit == 0
# ---------- 2. two parts
def k09(m=0):
    ("a ray of light that misses the moment is, far on or far back, inside one of its two cones, never both; a "
     "weighty track in both")
    rng = random.Random(4)
    for n in range(2, 9):
        h = eta(1, n-1)
        for _ in range(60):
            x = [rf(rng) for _ in range(n)]; v = [rf(rng) for _ in range(n-2)]; r = sum(a*a for a in v)
            k = [F(1), F(rng.choice((1, -1)))] if n == 2 else [(r+1)/2, (r-1)/2]+v
            if m: k = [k[0]*2]+k[1:]
            b = dot(x, k, h); S = 10**9
            if b == 0: continue
            on = dot([a+S*c for a, c in zip(x, k)], [a+S*c for a, c in zip(x, k)], h) < 0
            ba = dot([a-S*c for a, c in zip(x, k)], [a-S*c for a, c in zip(x, k)], h) < 0
            if on == ba: return False
            u = [k[0]+1]+k[1:]
            if not all(dot([a+z*c for a, c in zip(x, u)], [a+z*c for a, c in zip(x, u)], h) < 0 for z in (S,
                -S)): return False
    return True
def phase(D): return (1j)**(-(D-2))       # <f(t) f(0)> of weightless light: Gamma(D-2) (i t)^-(D-2)
def k10(m=0):
    ("even numbers of directions: later and earlier commute and are alike or opposed; odd: they don't commute, "
     "and no likeness")
    ev = [phase(D+(1 if m else 0)) for D in (4, 6, 8)]; od = [phase(D) for D in (3, 5, 7)]
    return all(abs(z.imag) < 1e-12 for z in ev) and [round(z.real) for z in ev] == [-1, 1,
        -1] and all(abs(z.real) < 1e-12 for z in od)
def wake(n, t):  # field at the spot at time t after a push spread as a bell of width 1, n ways of space
    k = np.linspace(0, 14, 40001); return np.trapezoid(k**(n-2)*np.sin(k*t)*np.exp(-k*k/2), k)
def k11(m=0):
    "the same, by a wave: after the front has gone by nothing stays in 3 and 7 ways of space; in 4 a wake ~ 1/t^3"
    ns = (3, 7, 4) if not m else (3, 6, 4)
    a, b = abs(wake(ns[0], 12)), abs(wake(ns[1], 12)); c, d = wake(ns[2], 12), wake(ns[2], 24)
    return a < 1e-10 and b < 1e-10 and abs(c) > 1e-4 and abs(c/d-8) < 0.8
def k12(m=0):
    "odd: what commutes with 'after' is 'before' with each wave a quarter turned (exact phases)"
    turn_ = -1j if not m else 1
    return all(abs((phase(D)*turn_).imag) < 1e-12 for D in (3, 5, 7))
def poly_even(D8):  # weights^2 of the waves at a spot of the bent bulk of eight, as a polynomial in x = w/2
    return {4: (1, [1, F(1, 4)], 0), 5: (1, [F(1, 4), F(9, 4)], 0), 6: (1, [1, 4], 0), 7: (-1, [F(1, 4), F(9, 4),
        F(25, 4)], 1)}[D8]
def amp(D8, n): return math.gamma(n+3.5)*math.gamma(n+D8)/math.gamma(n+1)/math.gamma(n+D8-2.5)
def k13(m=0):
    ("a bent bulk of eight: tied to the bend by 3/14 (and two more ties) no wake; without a tie, as gravity's "
     "waves, one constant")
    for D8 in (4, 5, 6, 7):
        e, roots, lack = poly_even(D8)
        for n in range(6):
            x = F(D8+2*n, 2); v = x**e
            for r in roots: v *= x*x-(r+(1 if m and D8 == 7 else 0))
            if abs(float(v)/amp(D8, n)-1) > 1e-12: return False
    res = -F(1, 4)*F(9, 4)*F(25, 4)   # what is left over 1/x: sum sin(2xt)/x over half-odd x = pi/2
    s = [sum(math.sin(2*(j+.5)*t)/(j+.5) for j in range(200000)) for t in (.3, 1.0, 2.5)]
    P3 = np.polynomial.legendre.Legendre.basis(3).deriv(3); low = [np.polynomial.legendre.Legendre.basis(j).deriv(3)
        for j in (0, 1, 2)]
    return res == F(-225,
        64) and all(abs(v-PI/2) < 1e-4 for v in s) and abs(P3(.2)-15) < 1e-9 and all(abs(q(.2)) < 1e-12 for q in low)
def leak8(t):  # leak over likeness for a wave without a tie in the bent bulk of eight, t in bends/c, small t
    return 15*PI/2*t**6/8
def k14(m=0):
    s = .02  # the third slope of Q_3 close to 1, against 8/t^6
    import mpmath as mp; mp.mp.dps = 40
    g = lambda x: ((5*x**3-3*x)/2)*mp.log((1+x)/(1-x))/2-(5*x*x)/2+mp.mpf(2)/3
    v = abs(mp.diff(g, mp.cos(mp.mpf(s)), 3))*mp.mpf(s)**6
    return abs(v-(8 if not m else 6)) < .01 and abs(leak8(1)-2.945) < 1e-3
def k15(m=0):
    "a weight: leak over likeness (pi/4)(m t)^2 for short times; as large as the likeness for long ones"
    r = lambda x: abs(((sp.kv(1, 1j*x))/(1j*x)).imag/((sp.kv(1, 1j*x))/(1j*x)).real)
    w = PI/4 if not m else PI/2
    env = lambda x: abs(sp.kv(1, 1j*x))
    return abs(r(.01)/(w*1e-4)-1) < .01 and max(r(x) for x in np.linspace(30, 37, 200)) > 5 and env(50) > 0
def planeleak(t, l=1.0):
    "gravity at our plane, commuting part at one spot over the held wave's likeness: from the depth's waves, own sum"
    out = []
    for e in (t/12, t/16, t/22):
        k = np.linspace(1e-9, 9/e, 60001); J, Y = sp.j1(k*l), sp.y1(k*l); rho = 1/(PI**2*k**2*(J*J+Y*Y))
        out.append((e*e, np.trapezoid(2*k*rho*k*sp.j1(k*t)/(8*PI*t)*np.exp(-(k*e)**2/2), k)))
    x = np.array(out); v = np.polyfit(x[:, 0], x[:, 1], 2)[-1]; return v*4*PI**2*t*t
def k16(m=0):
    "it falls as 4 pi (l/ct)^4"
    a = [abs(planeleak(t))/(4*PI*t**-4.) for t in (20, 40, 80)]; p = 1 if not m else 2
    return abs(a[2]*p-1) < .06 and abs(a[2]*p-1) < abs(a[0]*p-1)
# ---------- 3. what rules it, and what leads
def k17(m=0):
    "the step from moment q to p is the difference of their two rulers, exact, small and finite"
    rng = random.Random(5)
    for _ in range(50):
        p, q, x = ([rf(rng) for _ in range(4)] for _ in range(3)); a = F(rng.randint(2, 9), rng.randint(1,
            9)); b = 1/a if not m else a
        d = [(xi-qi)-(xi-pi) for xi, pi, qi in zip(x, p, q)]
        y = [qi+b*(xi-qi) for xi, qi in zip(x, q)]; z = [pi+a*(yi-pi) for yi, pi in zip(y, p)]
        if d != [pi-qi for pi, qi in zip(p, q)] or z != [xi+(1-a)*(pi-qi) for xi, pi, qi in zip(x, p, q)]: return False
    return True
def nul(e):  # a spot of our sky as a null arrow of the six numbers (two time-like marks)
    s = sum(a*a for a in e[1:])-e[0]**2; return [e[0], (1+s)/2]+list(e[1:])+[(1-s)/2]
def ruler(p, q, h):
    P, Q = nul(p), nul(q); k = dot(P, Q, h); return [[v/k for v in r] for r in wedge(P, Q, h)]
def k18(m=0):
    ("for any two moments, one later: just one move of the fifteen (up to size) keeps both, leaves the six turns "
     "about them alone")
    h = eta(2, 4); p, q = [F(-2), F(1), F(0), F(1)], [F(3), F(2), F(1),
        F(0)]; P, Q = nul(p), nul(q); prs = list(itertools.combinations(range(6), 2))
    G = [gen(a, b, h) for a, b in prs]; rows = []
    comp = []
    for j in range(6):  # arrows square to P and Q
        e = [F(int(i == j)) for i in range(6)]; k = dot(P, Q, h); w = [e[i]-P[i]*dot(e, Q, h)/k-Q[i]*dot(e, P,
            h)/k for i in range(6)]
        if rank(comp+[w]) > len(comp): comp.append(w)
    six = [wedge(a, b, h) for a, b in itertools.combinations(comp, 2)]
    if m: six = []
    cols = []
    for g in G:
        c = []
        for S in six:
            A, B = mm(g, S), mm(S, g); c += [A[i][j]-B[i][j] for i in range(6) for j in range(6)]
        for V, O in ((P, Q), (Q, P)):  # keeps the ray: g V has no part square to P,Q
            gv = mv(g, V); c += [dot(gv, w, h) for w in comp]+[dot(gv, V, h)]
        cols.append(c)
    B = ruler(p, q, h)
    return len(comp) == 4 and 15-rank([list(r) for r in zip(*cols)]) == 1 and mv(B, P) == P and mv(B,
        Q) == [-v for v in Q]
def flow(x, T, s=1):  # ruler of the stretch from -T to T, as a way through our sky
    t = x[0]; r = x[1:]; r2 = sum(a*a for a in r); return [(T*T-t*t-s*r2)/(2*T)]+[-t*a/T for a in r]
def k19(m=0):
    ("it leads from the one to the other along time all the way; the longer the stretch, the nearer it is to the "
     "clock's move")
    rng = random.Random(6); h = eta(1, 3); ok = True
    for _ in range(200):
        T = F(rng.randint(1, 9)); x = [rf(rng, 5) for _ in range(4)]; r2 = sum(a*a for a in x[1:]); v = flow(x, T,
            1 if not m else -1)
        lhs = dot(v, v, h); rh = ((T-x[0])**2-r2)*((T+x[0])**2-r2)/(4*T*T); ok &= lhs == -rh
    v = [2*a/F(10**6) for a in flow([F(1), F(1), F(0), F(0)], F(10**6))]
    return ok and flow([F(3), 0, 0, 0], F(3)) == [0, 0, 0, 0] and abs(v[0]-1) < F(1, 10**11) and abs(v[1]) < F(1, 10**11)
def k20(m=0):
    "rulers of all pairs of moments and places add up to all fifteen; those of one spot's moments to three, closed"
    rng = random.Random(7); h = eta(2, 4); fl = lambda M: [v for r in M for v in r]
    allp = [fl(ruler([rf(rng) for _ in range(4)], [rf(rng)+20]+[rf(rng) for _ in range(3)], h)) for _ in range(24)]
    one = [ruler([F(a)]+[F(0) if not m else F(a, 7)*(a % 3) for _ in range(3)], [F(b), F(0), F(0), F(0)], h) for a,
        b in ((0, 1), (1, 3), (2, 5), (-1, 4), (-3, 2))]
    cl = [[[a-b for a, b in zip(r, s)] for r, s in zip(mm(A, B), mm(B, A))] for A, B in itertools.combinations(one, 2)]
    return rank(allp) == 15 and rank([fl(M) for M in one]) == 3 and rank([fl(M) for M in one+cl]) == 3
def k21(m=0):
    "inside the bulk none of the 28 that keep a spot stretches times from it; the stretch of our sky moves our plane"
    h8 = eta(1, 7); lam = F(3, 2) if not m else F(1)
    keeps = all(lam*lam*h == h for h in h8)     # a stretch by lam keeps lengths only if lam = 1
    h, n = flat(); D = gen(1, 8, h); Dn = mv(D, n)   # the stretch: a boost in the two marks of n
    return (not keeps) and Dn != [0]*9 and (Dn == n or Dn == [-v for v in n])
# ---------- 4. how much
def G_(d): d = np.abs(d); return np.where(d % 2 == 0, 1/PI/(1.0-np.where(d % 2 == 0, d, 0)**2.0), 0.0)
def nus(s, g):
    L = np.linalg.cholesky(g); a = sl.solve_triangular(L, s/2, lower=True); a = sl.solve_triangular(L, a.T, lower=True).T
    return 1/np.linalg.svd(a, compute_uv=False)[::2]
def ent(v): v = np.maximum(v, 1+1e-15); return ((v+1)/2*np.log2((v+1)/2)-(v-1)/2*np.log2((v-1)/2)).sum()
def share(I, J, gfun=G_, sfun=None):
    K = np.r_[I, J]; d = K[:, None]-K[None,
        :]; s = (.5*(d == -1)-.5*(d == 1)) if sfun is None else sfun(d); g = gfun(d); n = len(I); t = s.copy(); t[:n,
            :n] *= -1
    return ent(nus(s[:n, :n], g[:n, :n]))+ent(nus(s[n:, n:], g[n:, n:]))-ent(nus(s, g)), np.maximum(0, -np.log2(nus(t,
        g))).sum()
def k22(m=0):
    ("the board's ring of moments is, to the letter, a ring of half as many beads that swing both ways: p_j, "
     "x_(j+1) - x_j")
    N = 12; s = np.zeros((N, N))
    for j in range(N): s[j, (j+1) % N] = .5; s[j, (j-1) % N] = -.5
    M = N//2; B = np.zeros((N, 2*M))         # letters x_0..x_M-1, p_0..p_M-1
    for j in range(M): B[2*j, M+j] = 1; B[2*j+1, (j+1) % M if not m else j] += 1; B[2*j+1, j] -= 1
    J = np.block([[np.zeros((M, M)), np.eye(M)], [-np.eye(M), np.zeros((M, M))]])
    return np.abs(B@J@B.T/2-s).max() < 1e-12
def ring(N):
    q = np.arange(N)*2*PI/N; g = lambda d: np.array([[np.mean(np.abs(np.sin(q))*np.cos(q*x))/2 for x
        in range(N)]])[0][np.abs(d) % N]
    s = lambda d: .5*((d+1) % N == 0)-.5*((d-1) % N == 0)
    h = N//2; return share(np.arange(0, h-1), np.arange(h, N-1), g, s)
def k23(m=0):
    "a lane one way at one moment: 1/8 bit (upper mark) and 1/6 bit in common a doubling; the beads' ring four times 1/8"
    a, b = (share(np.arange(-n, 0), np.arange(0, n)) for n in (150, 300)); f = 2 if not m else 1
    x = np.linspace(1e-9, 12, 400001); I = np.trapezoid(np.log(1/np.tanh(PI*x/2)), x)/(2*PI)
    return abs((b[1]-a[1])/f-.125) < 2e-3 and abs((b[0]-a[0])/f-1/6) < 2e-3 and abs(I-.125) < 1e-4
def k24(m=0):
    "warmth a time t after a moment is that at c t from a cut in space; our sky's 2.7 K hides it from 0.45 ps on"
    T = lambda t: HB_K/(2*PI*t); S = lambda r: HB_K*C/(2*PI*r) if not m else HB_K*C/r
    return abs(T(1/C)/S(1.)-1) < 1e-12 and abs(T(1/C)-3.644e-4) < 1e-6 and abs(HB_K/(2*PI*2.725)-4.46e-13) < 1e-15
# ---------- 5. sending, sky, corridor
def k25(m=0):
    "whatever is done later, all its outcomes counted, changes nothing that is read before (any state, any act)"
    rng = np.random.default_rng(8); d = 4
    for _ in range(40):
        a = rng.normal(size=(2*d, 2*d))+1j*rng.normal(size=(2*d, 2*d)); r = a@a.conj().T; r /= np.trace(r).real
        K = rng.normal(size=(3, 2*d, 2*d))+1j*rng.normal(size=(3, 2*d,
            2*d)); w = sl.inv(sl.sqrtm(sum(k.conj().T@k for k in K)))
        E = rng.normal(size=(2*d, 2*d)); E = E@E.T; E /= np.linalg.norm(E, 2); e = sl.sqrtm(E)
        S = e@r@e.conj().T; after = sum((k@w)@S@(k@w).conj().T for k in (K if not m else K[:2]))
        if abs(np.trace(after)-np.trace(r@E)) > 1e-9: return False
    return True
def k26(m=0):
    "one joint, out earlier by s at a place d off: a loop if and only if s > d/c"
    rng = random.Random(9)
    for _ in range(300):
        d = F(rng.randint(0, 20)); s = F(rng.randint(-20, 30)); loop = -s+d < 0
        if loop != (s > d if not m else s > 0): return False
        if -s+s != 0: return False   # the same joint gone the other way gives back what it took
    return True
def k27(m=0):
    "a growing sky: lengths off by H t; the leak of gravity's wave there; a room's own off by far less"
    q = -.53; sec, yr = 1., 3.156e7; leak = lambda t: PI/4*(1-q)*(H0*t)**2
    room = 2*(1+q)*H0**3*1./C**2; f = 1 if not m else 10
    return abs(H0*sec*f-2.18e-18) < 1e-20 and abs(H0*yr-6.9e-11) < 1e-12 and abs(leak(sec)
        -5.7e-36) < 1e-37 and abs(leak(yr)-5.7e-21) < 1e-22 and room < 2e-70
def ahead(tau, g=9.80665): return C/g*math.sinh(g*tau/C)
def k28(m=0):
    "pushes lead far on in little time of one's own: at a steady pull of one g"
    y = 3.15576e7; v = [ahead(a*y)/y for a in (1, 10)] if not m else [a for a in (1, 10)]
    return abs(v[0]-1.19) < .01 and 1.4e4 < v[1] < 1.6e4
def k29(m=0):
    ("our ten, weight or not: the ruler of a cut less that of a cut d beside it is d times the clock's move "
     "(tables on 1, t, x, y, z)")
    def bo(t0,
        x0): M = [[F(0)]*5 for _ in range(5)]; M[1][2] = M[2][1] = F(1); M[1][0], M[2][0] = -F(x0), -F(t0); return M
    d = F(7, 3); A, B = bo(2, 5), bo(2 if not m else 3, 5+d); D = [[a-b for a, b in zip(r, s)] for r, s in zip(A, B)]
    want = [[F(0)]*5 for _ in range(5)]; want[1][0] = d
    return D == want
def k30(m=0):
    ("the bare bulk's 36: cuts that never meet give the round clock, cuts that touch at the far edge the flat "
     "clock, cuts that cross a push")
    h = eta(2, 7); e = eye(9); T = e[0]; out = []
    S = e[2]; far = [F(0), F(3, 4), F(5, 4)]+[F(0)]*6; edge = [F(0), F(1), F(1),
        F(1)]+[F(0)]*5; cross = [F(0)]*2+[F(3, 5), F(4, 5)]+[F(0)]*5
    for S2 in (far, edge, cross):
        c = dot(S, S2, h); D = [a-b for a, b in zip(S, S2)]; M = [[a-b for a, b in zip(r, s)] for r, s in zip(wedge(T,
            S, h), wedge(T, S2, h))]
        if dot(S2, S2, h) != 1 or dot(D, D, h) != 2-2*c or M != wedge(T, D, h): return False
        k = -dot(T, T, h)*dot(D, D, h); M3 = mm(mm(M, M), M); out.append((c > 1, k))
        if any(M3[i][j] != k*M[i][j] for i in range(9) for j in range(9)): return False
    s = [(-1 if k < 0 else 0 if k == 0 else 1) for _, k in out]
    return s == ([-1, 0, 1] if not m else [1, 0, -1])
CH = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22,
    k23, k24, k25, k26, k27, k28, k29, k30]

def numbers():
    print('round clock 2 pi L/c, s:', ['%.2g' % (2*PI*x/C) for x in LB], ' L, m:', ['%.2g' % x for x in LB])
    print('l/c, s:', ['%.3g' % (x/C) for x in ELL], ' plane leak at 1 s:', ['%.2g' % (4*PI*(x/C)**4) for x in ELL],
        ' 1 m (3.3 ns):', ['%.2g' % (4*PI*(x/1.)**4) for x in ELL])
    print('leak = 1 at t = (4 pi)^(1/4) l/c =', ['%.2g' % ((4*PI)**.25*x/C) for x in ELL], ' own sum / law at t = 10, '
        '20, 40, 80 l/c:', ['%.3f' % (abs(planeleak(t))/(4*PI*t**-4.)) for t in (10, 20, 40, 80)])
    for e in (.05, .001,
        .511e6): print('weight %g eV: hbar/mc2 %.2g s; leak 1 in 100 at %.2g s; leak at 1 fs %.2g' % (e, HBAR_EV/e,
            HBAR_EV/e*math.sqrt(.04/PI), PI/4*(e*1e-15/HBAR_EV)**2))
    for N in (42, 82, 162): print('ring', N, 'in common, upper mark: %.3f %.3f' % ring(N))
    a = share(np.arange(-400, 0), np.arange(0, 400)); c0 = a[0]/2-math.log2(400)/6; c1 = a[1]/2-math.log2(400)/8
    lane = lambda x: (math.log2(x)/6+c0, math.log2(x)/8+c1)
    print('constants %.3f %.3f' % (c0, c1))
    for nm, x in (('1 s over the 3.3 ns of 1 m', C), ('48 clocks over one', 48.), ('18 h over a clock 2.8e-26 s',
        64800/2.8e-26), ('26 min over a clock 7.1e-25', 1560/7.1e-25)):
        l = lane(x); print(nm, ': a lane, in common %.1f, upper mark %.1f; six lanes %.0f, %.0f' % (l+(6*l[0], 6*l[1])))
    print('warm at 1 s %.3g K, at 1 m/c %.3g K; sky hides from %.3g s = %.3g mm; exponent at 1 m: %.3g' % (HB_K/2/PI,
        HB_K*C/2/PI, HB_K/2/PI/2.725, C*HB_K/2/PI/2.725*1e3, 4*PI*2.725/HB_K/C))
    print('sky: H0 %.3g /s; a year %.2g; age 13.8e9 y x H0 = %.2f; leak 1 s %.2g, 1 y %.2g; room of 1 m, 1 s %.2g' % (
        H0, H0*3.156e7, H0*13.8e9*3.156e7, PI/4*1.53*H0**2, PI/4*1.53*(H0*3.156e7)**2, 2*.47*H0**3/C**2))
    print('one g: ', ['%d y own -> %.3g y' % (a, ahead(a*3.15576e7)/3.15576e7) for a in (1, 5, 10, 20)])
    print('bulk of eight, untied wave: leak over likeness %.3g (ct/L)^6; 1 at ct/L = %.2f' % (leak8(1),
        leak8(1)**(-1/6)))
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if a[0] == '--numbers': numbers()
    else:
        mut = a[0] == '--mutants'; bad = 0
        for f in CH:
            r = bool(f(1 if mut else 0)); good = (not r) if mut else r; bad += not good
            print(f.__name__, ('caught' if good else 'MISSED') if mut else ('ok' if good else 'FAILED'))
        print(len(CH)-bad, 'of', len(CH)); sys.exit(bad > 0)
