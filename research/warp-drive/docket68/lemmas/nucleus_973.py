#!/usr/bin/env python3
"""Item 973, V: the middle where four fields cross, its whole number, what could sit round it, and shells (974).
Own code. --selftest  --mutants  --words  --data  --lean   (numpy, scipy; each under a minute)
Every check takes mut=True for a broken copy that has to fail."""
import sys, json, itertools, os, subprocess, tempfile, re
from math import pi, gamma, comb, sqrt, log, exp, factorial
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import solve_ivp, quad
import scipy.sparse as sp
import scipy.sparse.linalg as sla
if '--words' in sys.argv:                                   # in the record: the page has been corrected (WORDS-972.tsv)
    print('this mode held the page as first written; its words are now those of CHECK-CLOUD-972.md'); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, YR = 1.054571817e-34, 2.99792458e8, 3.15576e7
HBC = HB*C
EVJ = 1.602176634e-19
L1, L2 = 0.667e-9, 10.607e-6            # the record's pair for the depth's reach
S1, S2 = 6.5e61, 2.6e53                 # our plane's push, J/m^3 (LAW-729.md, 4)
M1, M2 = 1100e12*EVJ, 8.9e12*EVJ        # the heavy field at strength one (HEAVY-659.md, 3), J
T1, T2 = HBC/M1, HBC/M2                 # our plane's thickness

# ---------- tools
def sphere(n1=36, n2=36, n3=48):
    """points, three tangent slopes and weights on the skin of a ball in four directions"""
    x, w = np.polynomial.legendre.leggauss(n1); chi = (x+1)*pi/2; wc = w*pi/2
    y, v = np.polynomial.legendre.leggauss(n2); th = (y+1)*pi/2; wt = v*pi/2
    ph = np.arange(n3)*2*pi/n3+.01; wp = np.full(n3, 2*pi/n3)
    Ch, T, P = np.meshgrid(chi, th, ph, indexing='ij')
    W = wc[:, None, None]*wt[None, :, None]*wp[None, None, :]
    sc, cc, st, ct, sph, cph = np.sin(Ch), np.cos(Ch), np.sin(T), np.cos(T), np.sin(P), np.cos(P); o = 0*cc
    n = np.stack([cc, sc*ct, sc*st*cph, sc*st*sph], -1)
    d = [np.stack([-sc, cc*ct, cc*st*cph, cc*st*sph], -1), np.stack([o, -sc*st, sc*ct*cph, sc*ct*sph], -1),
         np.stack([o, o, -sc*st*sph, sc*st*cph], -1)]
    return n.reshape(-1, 4), [q.reshape(-1, 4) for q in d], W.ravel(), (sc**2*st).ravel()
SPH = sphere()
FINE = sphere(64, 64, 88)
def number(field, R, skin=None):
    """the whole number: how often the four fields' direction covers all directions, by a sum over a far skin"""
    n, d, W, _ = skin or SPH; f, J = field(R*n)
    M = np.stack([f]+[R*np.einsum('mai,mi->ma', J, x) for x in d], 1)
    return float(np.sum(W*np.linalg.det(M)/np.sum(f*f, 1)**2)/(2*pi**2))
def crooked(rng, least=.3):
    while True:
        N = rng.normal(size=(4, 4)); N /= np.linalg.norm(N, axis=1)[:, None]
        if abs(np.linalg.det(N)) > least: return N
def crossing(N, t, c, s):
    def F(z):
        y = (z@N.T-c)/t
        return s*np.tanh(y), (s/t/np.cosh(y)**2)[:, :, None]*N[None]
    return F

# ---------- 1. the middle
def v01(mut=False):
    "bare sheets: the top is where sheets of all four ways cross; with more than four sheets not all of them do"
    rng = np.random.default_rng(1); full = 0; some = 0; tot = 0
    for k in range(60):
        n = 4+k % 5; ways = 3 if mut else 4
        N = np.zeros((n, 4)); N[:, :ways] = rng.normal(size=(n, ways)); N /= np.linalg.norm(N, axis=1)[:, None]
        b = rng.uniform(.5, 1.5, n); c = rng.uniform(-1, 1, n); g = .1*rng.normal(size=4)*(np.arange(4) < ways)
        # least of g.z + sum b|n.z-c| : a linear programme in z and one height a sheet
        A = np.block([[N, -np.eye(n)], [-N, -np.eye(n)]]); h = np.concatenate([c, -c])
        r = linprog(np.concatenate([g, b]), A_ub=A, b_ub=h, bounds=[(None, None)]*4+[(0, None)]*n, method='highs')
        if r.status: continue
        on = np.abs(N@r.x[:4]-c) < 1e-7; tot += 1
        full += np.linalg.matrix_rank(N[on], tol=1e-6) == 4; some += on.sum() < n
    return full == tot and tot > 40 and some > 30, dict(bulks=tot, four_ways=full, some_pass_by=some)

def v02(mut=False):
    "thick sheets, unlike sides: the top lies off the crossing by thickness x artanh(slant), under one thickness here"
    s, t = .5, 1.0; y = np.linspace(-4, 4, 400001); W = t*np.log(np.cosh(y/t))+s*y
    off = y[W.argmin()]; say = -t*(np.tan(s) if mut else np.arctanh(s))
    return abs(off-say) < 1e-4, dict(off=off, say=say)

def v03(mut=False):
    "us on the slope (839): our crossing is a crossing, of the other number, and no top"
    # one way, two turns: slopes of W: -2, +? ; the stronger plane at 0, ours at 1
    z = np.linspace(-3, 4, 7001); ours = 1.0 if not mut else 0.0
    W = 1+2*np.abs(z)-.0*z+.5*(np.abs(z-1)-1)      # two outward pushes, 4 and 1
    top = z[W.argmin()]
    f = np.tanh(8*z)*-np.tanh(8*(z-1))             # one field that goes over and back
    turn = lambda p: np.sign(np.interp(p+.05, z, f)-np.interp(p-.05, z, f))
    return abs(top) < 1e-6 and abs(top-ours) > .5 and turn(0.) == -turn(1.), dict(top=top, turns=(turn(0.), turn(1.)))

def v04(mut=False):
    "room that gravity fills for sheets at any angles: (2/15) x reaches / |volume of the four normals|"
    rng = np.random.default_rng(4); worst = 0
    S = sphere(60, 60, 96); n, _, W, J = S
    for k in range(4):
        N = crooked(rng, .5); a = rng.uniform(.7, 1.4, 4)
        rho = (np.abs(n@N.T)/a).sum(1); room = float(np.sum(W*J/rho**4))/20
        say = 2/15*a.prod()/(1 if mut else abs(np.linalg.det(N))); worst = max(worst, abs(room/say-1))
    return worst < 2e-3, dict(worst=worst)

# ---------- 2. the whole number
def v05(mut=False):
    "crooked angles, any thickness: the sum is +1 or -1, the turns' signs times the hand of the four normals"
    rng = np.random.default_rng(5); worst = 0; got = []
    for k in range(8):
        N = crooked(rng); t = rng.uniform(.5, 1.3, 4); c = rng.uniform(-.3, .3, 4); s = rng.choice([-1., 1.], 4)
        w = number(crossing(N, t, c, s), 2.5, FINE); say = np.prod(s)*(1 if mut else np.sign(np.linalg.det(N)))
        worst = max(worst, abs(w-say)); got.append(round(w))
    return worst < 1e-3 and {1, -1} == set(got), dict(worst=worst, got=got)

def v06(mut=False):
    "no small change alters it; one that wipes a turn out does; a field that goes over and back gives nought"
    rng = np.random.default_rng(6); N = crooked(rng); t = np.full(4, .7); c = np.zeros(4); s = np.ones(4)
    base = crossing(N, t, c, s); K = rng.normal(size=(4, 4)); q = rng.normal(size=4)
    def bump(size, lift=0.):
        def F(z):
            f, J = base(z); e = size*np.sin(z@K.T+q)
            g = f+e+np.array([lift, 0, 0, 0]); return g, J+(size*np.cos(z@K.T+q))[:, :, None]*K[None]
        return F
    def back(z):
        y = z@N.T; f = np.tanh(y/.7); J = (1/.7/np.cosh(y/.7)**2)[:, :, None]*N[None]
        a, b = np.tanh((y[:, 0]+.8)/.5), np.tanh((y[:, 0]-.8)/.5)
        f[:, 0] = a-b-1; J[:, 0] = ((1-a*a)/.5-(1-b*b)/.5)[:, None]*N[0]; return f, J
    w0, w1, w2, w3 = number(base, 3.), number(bump(.15), 3.), number(bump(0, 3. if not mut else 0.), 3.), number(back,
        4.)
    return abs(abs(w0)-1) < 1e-3 and abs(w1-w0) < 2e-2 and abs(w2) < 2e-2 and abs(w3) < 2e-2, dict(w0=w0, bumped=w1,
        lifted=w2, back=w3)

def v07(mut=False):
    "a mirror, two makers' names swapped, one turn run back: each changes the sign; two of them together don't"
    rng = np.random.default_rng(7); ok = True
    for k in range(200):
        N = np.array(rng.integers(-5, 6, (4, 4)), dtype=object); d = round(np.linalg.det(N.astype(float)))
        if not d: continue
        i, j = rng.choice(4, 2, replace=False)
        m = N.copy(); m[:, i] = -m[:, i]; s = N.copy(); s[[i, j]] = s[[j, i]]; b = N.copy(); b[i] = -b[i]
        bb = b.copy(); bb[j] = -bb[j]
        D = lambda A: round(np.linalg.det(A.astype(float)))
        ok &= D(m) == -d and D(s) == -d and D(b) == -d and D(bb) == (d if not mut else -d)
    return bool(ok), {}

def v08(mut=False):
    "many crossings: neighbours have opposite signs, and all together give the product of the four net turns"
    rng = np.random.default_rng(8); ok = True; seen = set()
    for k in range(200):
        rows = []
        for a in range(4):
            m = rng.integers(1, 5); s = rng.choice([-1, 1]); rows.append([int(s*(-1)**i) for i in range(m)])
        tot = sum(np.prod(p) for p in itertools.product(*rows)); net = [sum(r) for r in rows]
        ok &= tot == np.prod(net) if not mut else tot == np.prod([abs(x) for x in net])
        ok &= all(r[i] == -r[i+1] for r in rows for i in range(len(r)-1)); seen.add(int(tot))
    return bool(ok) and seen == {-1, 0, 1}, dict(totals=sorted(seen))

def v09(mut=False):
    "hidden ways that close: fields told by a number come to nought in all (any random fields); angles needn't"
    rng = np.random.default_rng(9); M = 160; g = np.arange(M)*2*pi/M; X, Y = np.meshgrid(g, g, indexing='ij'); out = []
    for k in range(5):
        f = []
        for a in range(2):
            u = 0*X+rng.normal()*.2
            for p in range(-2, 3):
                for q in range(-2, 3): u = u+rng.normal()*np.cos(p*X+q*Y+rng.uniform(0, 6.28))
            f.append(u)
        th = np.arctan2(f[1], f[0]); wr = lambda d: (d+pi) % (2*pi)-pi
        a = wr(np.roll(th, -1, 0)-th); b = wr(np.roll(th, -1, 1)-th)
        w = np.rint((a+np.roll(b, -1, 0)-np.roll(a, -1, 1)-b)/(2*pi)); out.append((int(np.abs(w).sum()), int(w.sum())))
    A = np.array([[1, 0, 1, 0], [0, 1, 0, 0], [0, 1, 2, 0], [0, 0, 0, 1]])   # angles: turns of field a along way i
    deg = round(np.linalg.det(A)); many = all(x > 0 and x % 2 == 0 for x, _ in out)
    return many and all(y == (0 if not mut else 1) for _, y in out) and deg == 2, dict(crossings_and_sum=out, angles=deg)

def v10(mut=False):
    "fields that are angles (660: ours comes home): each full turn counts one, the whole is the product, sums on"
    rng = np.random.default_rng(10); worst = 0
    x, w = np.polynomial.hermite_e.hermegauss(12)
    for k in range(4):
        N = crooked(rng); turns = rng.choice([1, 2, -1], 4)
        # u_a climbs by 2 pi x turns, as an error function of width one; the sum of du1 du2 du3 du4 over the four ways
        G = np.stack(np.meshgrid(*[x]*4, indexing='ij'), -1).reshape(-1, 4); Wt = np.prod(np.stack(np.meshgrid(*[w]*4,
            indexing='ij'), -1).reshape(-1, 4), 1)
        z = G@np.linalg.inv(N).T; y = z@N.T                       # sum over z with the step's own volume
        dens = np.prod(turns)*np.exp(-.5*(y**2).sum(1))/(2*pi)**2*np.linalg.det(N)
        tot = float(np.sum(Wt*np.exp(.5*(G**2).sum(1))*dens)/abs(np.linalg.det(N)))
        say = np.prod(turns)*np.sign(np.linalg.det(N)) if not mut else np.sign(np.prod(turns)*np.linalg.det(N))
        worst = max(worst, abs(tot-say))
    return worst < 1e-6, dict(worst=worst)

# ---------- 3. a charge?
def betti(points, top):
    faces = {k: list(itertools.combinations(range(points), k+1)) for k in range(top+1)}
    rank = {0: 0, top+1: 0}
    for k in range(1, top+1):
        B = np.zeros((len(faces[k-1]), len(faces[k])))
        for j, f in enumerate(faces[k]):
            for i in range(k+1): B[faces[k-1].index(f[:i]+f[i+1:]), j] = (-1)**i
        rank[k] = np.linalg.matrix_rank(B)
    return [len(faces[k])-rank[k]-rank[k+1] for k in range(top+1)]
def v11(mut=False):
    "light's lines need a closed skin of two directions; round the middle the skin has three, and holds none"
    b4, b3 = betti(5, 3), betti(4, 2)
    return (b4 if not mut else b3)[2] == 0 and b4 == [1, 0, 0, 1] and b3 == [1, 0, 1], dict(four_ways=b4, three_ways=b3)

def cliff(n):
    X, Y, Z, I = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2); out = []
    for k in range(n//2):
        for P in (X, Y):
            m = np.eye(1)
            for j in range(n//2): m = np.kron(m, Z if j < k else P if j == k else I)
            out.append(m)
    return out
def v12(mut=False):
    "a wave of half a turn that feels all four fields: one is held at the middle, and its hand is the number's sign"
    G = cliff(8); g, Q = G[:4], G[4:]; hand = np.eye(16)
    for m in G: hand = hand@m
    rng = np.random.default_rng(12); ok = True; ref = None
    for k in range(12):
        M = crooked(rng)*rng.uniform(.6, 1.6, 4)[:, None]
        A = sum(-1j*M[a, i]*g[i]@Q[a] for a in range(4) for i in range(4))
        w, U = np.linalg.eigh(A); s = np.linalg.svd(M, compute_uv=False)
        h = float(np.real(U[:, 0].conj()@hand@U[:, 0])); h *= np.sign(np.linalg.det(M)) if not mut else 1
        ok &= abs(w[0]+s.sum()) < 1e-9 and w[1]-w[0] > .1; ref = h if ref is None else ref; ok &= abs(h-ref) < 1e-9
    return bool(ok) and abs(abs(ref)-1) < 1e-9, dict(states=16, held=1)

def two_ways(n1, n2, back=False, M=56, box=6.5):
    x = np.linspace(-box, box, M); h = x[1]-x[0]; X, Y = np.meshgrid(x, x, indexing='ij')
    y1, y2 = n1[0]*X+n1[1]*Y, n2[0]*X+n2[1]*Y; s = 1.6
    if back:
        a, b = np.tanh(y1+2.2), np.tanh(y1-2.2); f1 = s*(a-b-1); d1 = s*((1-a*a)-(1-b*b))
    else: f1 = s*np.tanh(y1); d1 = s/np.cosh(y1)**2
    f2 = s*np.tanh(y2); d2 = s/np.cosh(y2)**2
    G = cliff(4); g, Q = G[:2], G[2:]; hand = G[0]@G[1]@G[2]@G[3]
    w, U = np.linalg.eigh(hand)
    D = sp.diags([1., -2., 1.], [-1, 0, 1], shape=(M, M))/h**2; Lap = sp.kron(D, sp.eye(M))+sp.kron(sp.eye(M),
        D); out = []
    for sg in (-1, 1):
        P = U[:, np.abs(w-sg) < 1e-6]
        T = -Lap+sp.diags((f1**2+f2**2).ravel()); H = sp.kron(sp.eye(2), T)
        for d, n, q in ((d1, n1, 0), (d2, n2, 1)):
            for i in range(2): H = H+sp.kron(P.conj().T@(-1j*n[i]*g[i]@Q[q])@P, sp.diags(d.ravel()))
        out.append(np.sort(sla.eigsh(H.tocsc(), k=2, sigma=-.3, return_eigenvectors=False)))
    return out
def v13(mut=False):
    "the same on a grid for two thick fields that cross at 50 degrees: one, with its hand; over and back: one of each"
    a = np.radians(50); n1, n2 = np.array([1., 0]), np.array([np.cos(a), np.sin(a)])
    e = two_ways(n1, n2); f = two_ways(n1, -n2 if not mut else n2); b = two_ways(n1, n2, back=True)
    z = lambda q: [int(np.sum(x < .12)) for x in q]
    return z(e) != z(f) and sorted(z(e)) == [0, 1] and sorted(z(f)) == [0, 1] and z(b) == [1, 1], dict(plus=z(e),
        minus=z(f), back=z(b), next=float(min(e[0].max(), e[1].max())))

# ---------- 4. universes as electrons
def hill(r, Om, dOm): return r**3*dOm/Om**3
def v14(mut=False):
    "charge against gravity: the place where they balance is a hill, for straight and for round slopes, never a hollow"
    r = np.linspace(1e-3, 60, 40001); ok = True; best = {}
    for name, O, d in (('straight', 1+r, 1+0*r), ('round', np.sqrt(1+r*r), r/np.sqrt(1+r*r)),
                       ('own', (1+r)*np.exp(-r/(1+r)), (1+r)*np.exp(-r/(1+r))*r/(1+r)**2)):
        h = hill(r, O, d); ok &= bool(np.all(np.diff(h) > 0)); best[name] = float(h[-1])
        k = .3*h[-1]                                               # charge x charge over 8 pi^2 x weight
        dV = -4*d/O**5+4*k/(r**3*O**2) if not mut else 4*d/O**5-4*k/(r**3*O**2)
        up = np.where((dV[:-1] < 0) & (dV[1:] >= 0))[0]; down = np.where((dV[:-1] > 0) & (dV[1:] <= 0))[0]
        ok &= len(up) == 0 and len(down) == 1
    return ok, best

def ring(J, O, d, r):
    """the pull (over the weight's push far out) that lets a universe with spin J go round at r"""
    return O**2*(4*r**3*d/O**9+J*J)/np.sqrt(O**-8+(J/r)**2)/4
def v15(mut=False):
    "going round a ROUND middle: far out there is a steady ring, if the charge pulls 0.70 to 1 of what the weight pushes"
    r = np.geomspace(1e-2, 1e4, 12001); lo, hi, near = 9., 0., 9e9
    for kind in (0, 1, 2):
        O, d = ((1+r, 1+0*r), (np.sqrt(1+r*r), r/np.sqrt(1+r*r)), ((1+r)*np.exp(-r/(1+r)),
            np.exp(-r/(1+r))*r/(1+r)))[kind]
        lim = d[-1]**-2
        for J in np.geomspace(1e-9, 10, 160):
            q = ring(J, O, d, r)/lim; i = np.where(np.diff(q) < 0)[0]
            if len(i): lo = min(lo, q[i[-1]]); hi = max(hi, q[i[0]]); near = min(near, O[i[0]])
    # followed in time: a ring in the shape sqrt(1+r^2), J = 0.001, pushed 3 in 100 inward, over 40 swings
    J, r0 = 1e-3, 8.; o = lambda x: np.sqrt(1+x*x); k = float(ring(J, o(r0), r0/o(r0), r0))*(1 if not mut else 1.4)
    def f(t, y):
        x, p = y; W = o(x)**-4; E = np.sqrt(W*W+p*p+(J/x)**2)
        return [p/E, -(-4*W*W*x/(1+x*x)-J*J/x**3)/E-4*k/(x**3*(1+x*x))]
    q = solve_ivp(f, [0, 3000], [r0*.97, 0.], rtol=1e-9, atol=1e-13, max_step=5.).y[0]
    swings = int(np.sum(np.diff(np.sign(q-r0)) != 0)//2)
    far = 2/sqrt(3)*.75
    return .69 < lo < .71 and .99 < hi <= 1.001 and near > 3.5 and abs(q/r0
        -1).max() < .08 and swings > 5, dict(pull=(lo, hi), nearest_depth_factor=near, swings=swings,
            strays=float(abs(q/r0-1).max()), far_least=far)

def v16(mut=False):
    "a sheet with a charge of the many-index kind: weight and charge go by the same fourth power, so no depth is told"
    y = np.linspace(0, 30, 300001); O = 1+y; p = 5 if not mut else 4
    Cc = np.concatenate([[0], np.cumsum(.5*(O[1:]**-p+O[:-1]**-p)*np.diff(y))]); tail = Cc[-1]+O[-1]**-4/4-Cc
    ratio = tail*O**4
    return ratio.max()/ratio.min()-1 < 1e-3, dict(ratio=float(ratio[0]), spread=float(ratio.max()/ratio.min()-1))

def v17(mut=False):
    "the fields' own pull between two planes: 4 pushes x e^(-gap/thickness), toward if the field turns back, away if on"
    x = np.linspace(-30, 30, 60001); h = x[1]-x[0]; K = lambda q: 4*np.arctan(np.exp(x-q))
    E = lambda f: float(np.sum(.5*np.gradient(f, h)**2+1-np.cos(f))*h); one = E(K(0.)); d = 7.
    on, back = E(K(-d/2)+K(d/2))-2*one, E(K(-d/2)-K(d/2))-2*one; say = 4*one*exp(-d)*(1 if not mut else -1)
    gap = [t*log(l/t) for l, t in ((L1, T1), (L2, T2))]; tip = [sqrt(l*t)/(2*C) for l, t in ((L1, T1), (L2, T2))]
    return abs(on/say-1) < .02 and abs(back/say+1) < .02, dict(one=one, on=on/say, back=back/say, gap_m=gap,
        gaps_in_t=[g/t for g, t in zip(gap, (T1, T2))], tip_s=tip)

def widths():
    w = {}; V = 4e80; age = 13.8e9*YR; om = C/5e-5             # the softest hollow that hides from us (DEPTH-823.md, 1)
    for tag, S in (('small', S1), ('large', S2)):
        for room, v in (('metre', 1.), ('sky', V)):
            m = S*v/C**2; w[f'held {room} {tag}'] = sqrt(HB/(2*m*om)); w[f'free {room} {tag}'] = sqrt(HB*age/m)
    m = 8.5e-10*V/C**2; w['stuff alone, sky, free'] = sqrt(HB*age/m); w['stuff alone, sky, held'] = sqrt(HB/(2*m*om))
    w['weight as wide as l, eV'] = [HBC/l/EVJ for l in (L1, L2)]
    w['spot in thicknesses'] = [sqrt(HBC/(8*pi**2*S))/t**2*1. for S, t in ((S1, T1), (S2, T2))]
    # going round at ten reaches where the depth factor is ten: the turn of a whole sky, in whole steps of h-bar
    w['steps of turn'] = [S*1e-4*10*l*V/HBC for S, l in ((S1, L1), (S2, L2))]
    w['our own going round, over light'] = sqrt(2*7e-16)
    return w
def v18(mut=False):
    "how wide a universe's own cloud is: against its depth's reach, and how wide one spot of it trembles"
    w = widths(); f = 1 if not mut else 1e30
    g = [t*sqrt(1.)/(4*pi)/t for t in (T1, T2)]                # sqrt(strength)/(4 pi), strength one
    ok = w['held sky large']*f < 1e-80 and w['free metre large']*f < 1e-20*L2 and w['stuff alone, sky, free']*f < 1e-25
    return ok and all(abs(a/b-1) < .25 for a, b in zip(w['spot in thicknesses'], g)), w

# ---------- 5. shells
def v19(mut=False):
    ("two round middles that solve Einstein's law in eight ways to the letter: an arrow of five parts, and four "
     "bare fields")
    b = 1.3; rng = np.random.default_rng(19); out = []
    for kind in (0, 1):
        def Om(z): r = np.sqrt((z**2).sum()); return np.sqrt(1+r*r/b**2) if kind == 0 else (r+b)/b*np.exp(-r/(r+b))
        def met(X): return np.diag([-1.]+[1.]*7)/Om(X[4:])**2
        h = 2e-3
        def slope(f, X):
            out_ = np.zeros((8,)+f(X).shape)
            for c in range(4, 8):
                e = np.zeros(8); e[c] = h; out_[c] = (8*(f(X+e)-f(X-e))-(f(X+2*e)-f(X-2*e)))/(12*h)
            return out_
        def chris(X):
            dg = slope(met, X); low = .5*(np.einsum('bac->abc', dg)+np.einsum('cab->abc', dg)-dg)
            return np.einsum('ad,dbc->abc', np.linalg.inv(met(X)), low)
        def fields(z):
            r = np.sqrt(z@z); n = z/r
            if kind == 0: x = np.arctan(r/b); return sqrt(6)*np.append(np.sin(x)*n, np.cos(x)), 12*np.cos(2*x)/b**2
            x = r/(r+b); return sqrt(6)*np.append(x*n, 0.), 6*np.exp(-2*x)*(1+x)*(2-3*x)/b**2
        worst = 0
        for k in range(3):
            X = np.concatenate([np.zeros(4), rng.uniform(.3, 1.2, 4)]); G = chris(X); dG = slope(chris, X)
            R = np.einsum('aabc->bc', dG)-np.einsum('caba->bc', dG)+np.einsum('aad,dbc->bc', G,
                G)-np.einsum('acd,dba->bc', G, G)
            g = met(X); E = R-.5*np.einsum('ab,ab', np.linalg.inv(g), R)*g
            df = slope(lambda Y: fields(Y[4:])[0], X)[4:]; U = fields(X[4:])[1]*(1 if not mut else 1.05)
            T = np.zeros((8, 8)); T[4:, 4:] = df@df.T; T -= g*(.5*Om(X[4:])**2*np.sum(df**2)+U); worst = max(worst,
                np.abs(E-T).max())
        out.append(worst)
    return max(out) < 1e-5, dict(worst=out)

def Vround(r): return 3/(1+r*r)-15/(1+r*r)**2           # for the pace 1/sqrt(1 + r^2/b^2), b = 1 (CLOUD-972.md, 6 (d))
def humps(Ls=(0, 1, 2, 3), n=30):
    out = {}
    for L in Ls:
        ms = np.geomspace(.12, 7., n); e = []
        for m in ms:
            R = max(150., 45/m); s = L+1.5; r0 = 1e-2
            f = lambda r, y: [y[1], (Vround(r)+(L*(L+2)+.75)/r**2-m*m)*y[0]]
            c1 = (-12-m*m)/(4*(L+2))                                  # first correction at the middle
            y0 = [1+c1*r0**2, s/r0+(s+2)*c1*r0]
            q = solve_ivp(f, [r0, R], y0, rtol=1e-7, atol=1e-10, method='DOP853').y[:, -1]
            amp = sqrt(q[0]**2+(q[1]/m)**2)*r0**0
            c = r0**(-s)/amp; c0 = sqrt(pi*m/2)*(m/2)**(L+1)/gamma(L+2); e.append((c/c0)**2)
        out[L] = (ms, np.array(e))
    return out
HUMPS = None
def v20(mut=False):
    "gravity round that middle: one wave held, the first set; the sets of 4, 9, 16 are loose, crowd there and run off"
    global HUMPS
    if HUMPS is None: HUMPS = humps()
    r = np.linspace(.02, 30, 6001); O = np.sqrt(1+r*r); p = O**-3; h = r[1]-r[0]
    lap = np.gradient(np.gradient(p, h), h)+3/r*np.gradient(p, h); ok = np.abs(lap/p-Vround(r))[50:-50].max() < 5e-3
    room = quad(lambda s: s**3*(1+s*s)**-3, 0, np.inf)[0]; tops = {}
    for L in (1, 2, 3):
        m, e = HUMPS[L]; i = e.argmax(); half = m[e > e[i]/2]; tops[(L+1)**2] = (float(m[i]), float(e[i]),
            float((half[-1]-half[0])/m[i]))
    wide = all(t[2] > (.6 if not mut else 9.) for t in tops.values())
    # no wave with weight is held: far out each keeps its height (the hill falls as one over the distance squared)
    m, L = .7, 1; q = solve_ivp(lambda r, y: [y[1], (Vround(r)+(L*(L+2)+.75)/r**2-m*m)*y[0]], [1e-2, 400], [1., 250.],
        rtol=1e-8, dense_output=True)
    amp = [sqrt(q.sol(x)[0]**2+(q.sol(x)[1]/m)**2) for x in (100, 200, 400)]
    return ok and abs(room-.25) < 1e-9 and wide and HUMPS[0][1][0] > 100 and max(amp)/min(amp) < 1.01, dict(room=room
        *2*pi**2, sets=tops, first_grows=float(HUMPS[0][1][0]), far_height=[a/amp[0] for a in amp])

def harmonic(L, d=4):
    mons = [m for m in itertools.product(range(L+1),
        repeat=d) if sum(m) == L]; low = [m for m in itertools.product(range(max(L-1, 1)), repeat=d) if sum(m) == L-2]
    if L < 2: return mons, np.eye(len(mons))
    A = np.zeros((len(low), len(mons)))
    for j, m in enumerate(mons):
        for i in range(d):
            if m[i] > 1: q = list(m); q[i] -= 2; A[low.index(tuple(q)), j] += m[i]*(m[i]-1)
    u, s, vt = np.linalg.svd(A); return mons, vt[np.sum(s > 1e-9):].T
def v21(mut=False):
    "waves on the skin in four directions: 1, 4, 9, 16; hydrogen's law in d ways has the roundness of d + 1"
    four = [harmonic(L)[1].shape[1] for L in range(5)]; three = [harmonic(L, 3)[1].shape[1] for L in range(5)]
    atom3 = [sum(three[:n]) for n in range(1, 5)]; atom4 = [sum(four[:n]) for n in range(1, 5)]
    springs = [comb(n+3, 3) for n in range(4)]; lit = [(2*n+3)*factorial(n+2)//(factorial(n)*6) for n in range(4)]
    return four == [1, 4, 9, 16, 25] and atom3 == [1, 4, 9, 16] and (atom4 if not mut else atom3) == [1, 5, 14,
        30] == lit and springs == [1, 4, 10, 20], dict(skin=four, atom_in_three=atom3, atom_in_four=atom4,
            springs=springs)

def mono(al):
    if any(a % 2 for a in al): return 0.
    return 2*np.prod([gamma((a+1)/2) for a in al])/gamma((sum(al)+4)/2)
def split(L, kind, seed=2):
    """in how many levels, and how big, a set of (L+1)^2 falls when the middle has only this likeness"""
    mons, H = harmonic(L); rng = np.random.default_rng(seed); P = {}
    for m in itertools.product(range(0, 2*L+1), repeat=4):
        if sum(m) > 2*L or sum(m) % 2 or sum(m) == 0: continue
        if kind != 'crooked' and any(a % 2 for a in m): continue
        key = tuple(sorted(m)) if kind == 'four alike' else tuple(sorted(m[:3]))+m[3:] if kind == 'three alike' else m
        P.setdefault(key, [rng.normal(), []])[1].append(m)
    n = len(mons); G = np.array([[mono(tuple(a+b for a, b in zip(p,
        q))) for q in mons] for p in mons]); W = np.zeros((n, n))
    for c, ms in P.values():
        for m in ms: W += c*np.array([[mono(tuple(a+b+e for a, b, e in zip(p, q, m))) for q in mons] for p in mons])
    g = H.T@G@H; w = H.T@W@H; l = np.linalg.cholesky(g); li = np.linalg.inv(l); ev = np.linalg.eigvalsh(
        li@w@li.T); out = [1]
    for a, b in zip(ev[:-1], ev[1:]):
        if b-a < 1e-7*max(1, abs(ev).max()): out[-1] += 1
        else: out.append(1)
    return sorted(out)
SPL = {}
def v22(mut=False):
    ("a square middle splits the sets: 4 stays, 9 = 3 + 6, 16 = 4 + 4 + 8; our walls alike and our plane not; "
     "crooked: all")
    for k in ('four alike', 'three alike', 'none alike', 'crooked'):
        for L in (1, 2, 3):
            if (k, L) not in SPL: SPL[k, L] = split(L, k) if not (k == 'crooked' and L == 3) else [1]*16
    a = [SPL['four alike', L] for L in (1, 2, 3)]; b = [SPL['three alike', L] for L in (1, 2, 3)]
    return a == [[4], [3, 6], [4, 4, 8] if not mut else [16]] and b[0] == [1, 3] and sum(b[1]) == 9 and SPL['crooked',
        1] == [1]*4, {f'{k} {(L+1)**2}': v for (k, L), v in SPL.items()}

def v23(mut=False):
    "half-turn waves at a square crossing whose walls hold two levels each: sets of 1, 8, 24, 32, 16, as the places do"
    s = 1.7; x = np.linspace(-14, 14, 1601); h = x[1]-x[0]; lev = []
    for sg in (-1, 1):
        d = 2/h**2+s*s*np.tanh(x)**2+sg*s/np.cosh(x)**2
        ev = sla.eigsh(sp.diags([np.full(1600, -1/h**2), d, np.full(1600, -1/h**2)], [-1, 0, 1]).tocsc(), k=3,
            sigma=-.1, return_eigenvectors=False); lev += [e for e in np.sort(ev) if e < s*s-.05]
    lev = sorted(lev); c = {}
    for q in itertools.product(lev, repeat=4): k = round(sum(q)/(2*s-1)); c[k] = c.get(k, 0)+1
    places = [comb(4, k)*2**k for k in range(5)]; soft = [comb(N+3, 3) for N in range(4)]
    many = [sum(comb(4, k)*comb(N-k+3, 3) for k in range(5) if k <= N) for N in range(4)]
    truly = [k for k in range(1, 5) if k*(2*s-1) < s*s]
    return len(lev) == 3 and [c[k] for k in range(5)] == (places if not mut else [1, 4, 9, 16, 25]) and many == [1, 8,
        32, 88], dict(levels=[float(e) for e in lev], sets=[c[k] for k in sorted(c)], below_the_edge=truly,
            firmly_tied=many)

def v24(mut=False):
    "how likely is it that two such lists share two numbers? about evens"
    pool = sorted({2**a*3**b for a in range(6) for b in range(4) if 2**a*3**b <= 32}); A = {1, 8, 24, 32, 16}
    p = lambda k: sum(comb(5, j)*comb(len(pool)-5, k-j) for j in range(2, k+1))/comb(len(pool), k)
    one = p(4); n = len(pool); hit = 0; tot = 0
    for B in itertools.combinations(pool, 4):
        D = {2*b for b in B}; tot += 1; hit += len(A & set(B)) >= 2 or len(A & D) >= 2
    say = .51 if not mut else .05
    return abs(one-say) < .02 and len(A & {2, 8, 18, 32}) == 2 and len(A & {1, 4, 9, 16}) == 2, dict(pool=n,
        one_try=one, plain_or_doubled=hit/tot)

def v25(mut=False):
    "Janet's 120 and the counts of 872 beside them"
    rows = [2*n*n for n in (1, 2, 3, 4) for _ in (0, 1)]; kinds = {(k, p) for k in range(4) for p in (0, 1)}
    places = {}
    for q in itertools.product((0, 1, 2), repeat=4): t = (sum(a > 0 for a in q[:3]),
        int(q[3] > 0)); places[t] = places.get(t, 0)+1
    return rows == [2, 2, 8, 8, 18, 18, 32,
        32] and sum(rows) == 120 and len(places) == (8 if not mut
            else 9) and sum(places.values()) == 81, dict(rows=rows, kinds=len(kinds), sizes=sorted(places.values()))

def v26(mut=False):
    "a skin of a square middle, worked: where the first four sets lie on it, in one over the reach squared"
    lv = skin(); d = {k: v for k, v in lv.items()}
    return abs(d['spread9']) > (.05 if not mut else 50) and d['first'][0] < d['four'][0], d
def skin(R=1.0, Lmax=6, n=26):
    # one parity sector at a time, over the sixteenth of the skin where all four are plus
    x, w = np.polynomial.legendre.leggauss(n); a = (x+1)*pi/4; wa = w*pi/4
    E, X1, X2 = np.meshgrid(a, a, a, indexing='ij'); W = (wa[:, None, None]*wa[None, :, None]*wa[None, None,
        :]*np.cos(E)*np.sin(E)*16).ravel()
    z = np.stack([np.cos(E)*np.cos(X1), np.cos(E)*np.sin(X1), np.sin(E)*np.cos(X2), np.sin(E)*np.sin(X2)],
        -1).reshape(-1, 4)
    T, P = np.meshgrid(a, a, indexing='ij'); W2 = (wa[:, None]*wa[None, :]*np.sin(T)*8).ravel()
    s3 = np.stack([np.cos(T), np.sin(T)*np.cos(P), np.sin(T)*np.sin(P)], -1).reshape(-1, 3)
    V = 48/(1+R*z.sum(1))**2; res = {}
    def ev(m, q): return np.prod([q[:, i][:, None]**np.array([k[i] for k in m])[None] for i in range(4)], 0)
    def sector(par):
        B, B2, E0 = [], [[] for _ in range(4)], []
        for L in range(Lmax+1):
            mons, H = harmonic(L); keep = [j for j, m in enumerate(mons) if tuple(a % 2 for a in m) == par]
            if not keep: continue
            sub = [mons[j] for j in keep]; proj = H@H.T; u, s, _ = np.linalg.svd(proj[np.ix_(keep, keep)]); u = u[:,
                s > .5]
            if not u.shape[1]: continue
            B.append(ev(sub, z)@u); E0 += [L*(L+2)/R**2]*u.shape[1]
            for i in range(4): q = np.insert(s3, i, 0., axis=1); B2[i].append(ev(sub, q)@u)
        B = np.concatenate(B, 1); G = B.T@(W[:,
            None]*B); l = np.linalg.inv(np.linalg.cholesky(G)); B = B@l.T; K = l@(np.diag(E0)@G)@l.T
        H = .5*(K+K.T)+B.T@((W*V)[:, None]*B)
        for i in range(4): b = np.concatenate(B2[i], 1)@l.T; H -= 6/R*b.T@((W2/(1+R*s3.sum(1)))[:, None]*b)
        return np.linalg.eigvalsh(H)
    e0, e1, e2 = sector((0, 0, 0, 0)), sector((1, 0, 0, 0)), sector((1, 1, 0, 0)); e3 = sector((1, 1, 1, 0))
    three = [e for e in e0[1:4]]
    res = dict(first=[float(e0[0])], four=[float(e1[0])], six_of_nine=[float(e2[0])],
        three_of_nine=[float(x) for x in three], four_of_sixteen=[float(e3[0])],
            eight_and_four=[float(x) for x in e1[1:4]])
    res['spread9'] = float(three[0]-e2[0]); return res

# ---------- the drawing's numbers
def example():
    """one crooked crossing: four unit normals, in the cut (first two) and out of it"""
    al, be, q = np.radians([8, 55, 100, 142]), np.radians([235, 45, 150, 255]), .72; p = sqrt(1-q*q)
    N = np.stack([q*np.cos(al), q*np.sin(al), p*np.cos(be), p*np.sin(be)], 1)
    return N, np.array([.22, .30, .26, .35]), np.array([1., 1.3, .8, 1.6]), np.array([1., 1., 1., 1.])
def data(path=None):
    N, t, a, s = example(); src = 'nucleus_973.py, '
    g = np.round(np.linspace(-3, 3, 49), 3); X, Y = np.meshgrid(g, g); P = np.stack([X, Y], -1).reshape(-1, 2)
    y = P@N[:, :2].T; f = s*np.tanh(y/t); Om = 1+(np.abs(y)/a).sum(1)
    h = np.round(np.linspace(-2.8, 2.8, 15), 2); U, V = np.meshgrid(h, h); Q = np.stack([U, V], -1).reshape(-1, 2)
    e = np.tanh(Q@N[:, :2].T/t)@N[:, :2]; w = number(crossing(N, t, 0*t, s), 2.5, FINE)
    global HUMPS
    if HUMPS is None: HUMPS = humps()
    r = np.round(np.geomspace(.15, 60, 90), 4); O = np.sqrt(1+r*r); D = r/O
    c4 = np.array([4*quad(lambda x: 1/(x**3*(1+x*x)), q, np.inf)[0] for q in r]); J = 1e-3; k = float(ring(J,
        np.sqrt(65.), 8/np.sqrt(65.), 8.))
    R = lambda x, n=3: [round(float(v), n) for v in np.ravel(x)]
    sg = lambda L: '+' if L > 0 else '-'
    d = dict(item='973 and 974, V', note='No second reader yet. One crooked crossing as an example; lengths in one '
                                         'reach unless told.', layers=[
        dict(name='four turning fields', what='value of each field on the cut, -99 to 99; nought is where its sheet '
                                              'cuts the cut', x=R(g), y=R(g), rows='y first, then x',
                                                  fields={n: [int(round(99*v)) for v in f[:, i]] for i,
                                                      n in enumerate(('field 1 (our plane\'s)', 'field 2 (a wall\'s)',
                                                          'field 3 (a wall\'s)', 'field 4 (a wall\'s)'))},
                                                              source=src+'data, example',
                                                                  standing=('that it takes four makers: solid '
                                                                      '(961). Angles, thickness, pushes: a '
                                                                      'choice (an example)')),
        dict(name='outward strokes', what='sum of the four fields, each along its own normal; the part that lies in '
                                          'the cut', points=[[float(a1), float(b1), round(float(c1), 2),
                                              round(float(d1), 2)] for (a1, b1), (c1, d1) in zip(Q, e)],
                                                  unit='x, y, stroke x, stroke y', source=src+'data',
                                                      standing='solid, for the fields drawn'),
        dict(name='the whole number of this crossing', value=round(w, 4),
            hand_of_the_normals=round(float(np.linalg.det(N)), 3), source=src+'v05',
                standing='solid; its sign only beside another crossing of the same four makers'),
        dict(name='the cloud of gravity\'s held wave', what='density, 1 at the middle, thousandths', x=R(g), y=R(g),
            density=[int(round(1000*v)) for v in Om**-6], source=src+'data, v20',
                standing='open premise: hidden ways flat but for one factor; sheets with no thickness'),
        dict(name='signs of neighbouring crossings',
            one_number_fields=[[sg((-1)**(i+j)) for i in range(4)] for j in range(4)],
                angles_that_run_on=[['+']*4 for j in range(4)], source=src+'v08, v10',
                    standing='solid; which of the two is ours: open (L041, L078)'),
        dict(name='sheets of weaker universes round it', points=[], why='none is drawn: no steady place comes out '
            'round a crossing that is not round', source=src+'v14, v15', standing='solid for the shapes tried, given '
                'the plain law of charge'),
        dict(name='a universe with a charge, round a ROUND middle', what='energy against distance, over its weight; '
            'no spin, and a spin of 0.001', r=R(r, 4), no_spin=R(O**-4-.5*c4, 6),
                with_spin=R(np.sqrt(O**-8+(J/r)**2)-k*c4, 7), pull=[.5, round(k, 4)], ring_at=8.0,
                    source=src+'v14, v15',
                        standing='open premises: a round middle, a charge with a four-index field, its size'),
        dict(name='sets of waves round a ROUND middle', what='how much denser than in empty ways a wave stands at the '
            'middle, by its beat (one over the middle\'s core)', sets={str((L+1)**2): dict(beat=R(m), crowding=R(v,
                2)) for L, (m, v) in HUMPS.items()}, held='the first set alone, at beat nought',
                    source=src+'v19, v20',
                        standing=('open premise: the round shape of CLOUD-972.md, 6 (d), pace 1/sqrt(1 + '
                            'r^2/b^2); the counts 1, 4, 9, 16: solid')),
        dict(name='how the sets fall apart', sets={k_: {str((L+1)**2): split(L, k_) for L in (1,
            2)} for k_ in ('four alike', 'three alike', 'none alike')}, source=src+'v22', standing='solid'),
        dict(name='sets at a square crossing for half-turn waves', sets=[1, 8, 24, 32, 16], places=[1, 8, 24, 32, 16],
            source=src+'v23',
                standing='open premises: such waves feel all four fields; each wall holds just two levels'),
    ])
    txt = json.dumps(d, separators=(',', ':'))
    if path: open(path, 'w').write(txt)
    return d, len(txt)

def v27(mut=False):
    "the drawing's data: number is one, strokes point outward, under 300 KB"
    d, n = data(); L = d['layers']; pts = np.array(L[1]['points']); out = (pts[:, 0]*pts[:, 2]+pts[:, 1]*pts[:, 3])
    return abs(abs(L[2]['value'])-1) < 1e-3 and out.min() >= -1e-9 and n < (300000 if not mut
        else 1000), dict(bytes=n, number=L[2]['value'], hand=L[2]['hand_of_the_normals'],
            angles=sorted(round(float(np.degrees(np.arccos(abs(x))))) for x
                in (example()[0]@example()[0].T)[np.triu_indices(4, 1)]), least_outward=float(out.min()))

CHECKS = [v01, v02, v03, v04, v05, v06, v07, v08, v09, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21,
    v22, v23, v24, v25, v26, v27]

def selftest():
    bad = 0
    for f in CHECKS:
        ok, d = f(); bad += not ok; print('ok  ' if ok else 'FAIL', f.__name__, f.__doc__); print('      ',
            json.dumps(d, default=lambda x: float(x) if np.isscalar(x) else str(x))[:420])
    print(f'{len(CHECKS)-bad} of {len(CHECKS)} hold'); return bad
def mutants():
    left = 0
    for f in CHECKS:
        ok, _ = f(mut=True); left += bool(ok); print('caught' if not ok else 'MISSED', f.__name__)
    print(f'{len(CHECKS)-left} of {len(CHECKS)} broken copies caught'); return left

# ---------- the page's words and numbers
QUOTES = {'gr-qc_9702052': ['There are no stable orbits'], '1204.3077': ['magnetism is generated by rotations around '
    'the Higgs field vector', 'twice the minimum allowed'],
          'math-ph_0606062': ['are proportional to the four-dimensional hyperspherical harmonics'],
              'hep-th_0006251': ['is the generalization of the magnetic field of a monopole'],
          '1211.5349': ['there exists a zero mode localized to the domain-wall junction'],
              '1710.05834': ['speed of gravity']}
def words():
    raw = open(os.path.join(os.path.dirname(HERE), 'NUCLEUS-973.md')).read(); t = re.sub(r'\s+', ' ',
        raw.replace('\n> ', '\n')); L = raw.rstrip('\n').split('\n'); bad = 0
    D = {f.__name__: f() for f in CHECKS}; g = lambda n: D[n][1]; w = widths(); v = g('v17'); h = g('v20')['sets']
    e = lambda x, n=0: re.sub(r'e([+-])0*(\d)', lambda m: 'e'+('-' if m[1] == '-' else '')+m[2], f'{x:.{n}e}')
    say = [('eight crooked crossings: ±1 to 4e-5', g('v05')['worst'] < 4.1e-5 and len(g('v05')['got']) == 8),
        ('54 bulks at random', g('v01')['bulks'] == 54),
        (f"balance {e(v['gap_m'][0])}; {e(v['gap_m'][1])} m off, some 30 thicknesses",
            28 < v['gaps_in_t'][0] < v['gaps_in_t'][1] < 35),
        (f"tips in {e(v['tip_s'][0])}; {e(v['tip_s'][1])} s", True), ('from F = 3.8 down',
            abs(g('v15')['nearest_depth_factor']-3.8) < .05),
        ('pulls 0.70 to 1 times', abs(g('v15')['pull'][0]-.70) < .005 and g('v15')['pull'][1] > .999),
            (f"followed for {g('v15')['swings']} swings", True),
        ('under 4e-8 of light', w['our own going round, over light'] < 4e-8), (f"{e(w['free metre small'])}; "
            f"{e(w['free metre large'])} m", True),
        (f"{e(w['free sky small'])}; {e(w['free sky large'])} m; held as softly as our tests allow "
         f"{e(w['held sky small'])}; {e(w['held sky large'])} m", True),
        (f"{e(w['stuff alone, sky, free'])} m", True), ('0.08 of the plane',
            all(abs(x-.08) < .004 for x in w['spot in thicknesses'])),
        (f"something of {w['weight as wide as l, eV'][0]:.0f}; {w['weight as wide as l, eV'][1]:.3f} eV", True),
            ('one in 1e151 or more', min(w['steps of turn']) > 1e151),
        ('12, 5 and 3 times', [round(h[k][1]) for k in (4, 9, 16)] == [12, 5, 3]), ('beats of 1.3, 2.3 and 3.0 c/b',
            [round(h[k][0], 1) for k in (4, 9, 16)] == [1.3, 2.3, 3.0]),
        ('the 3 and the 6 lie 3.5 apart', abs(abs(g('v26')['spread9'])-3.5) < .05), ('4, 3 + 6, 4 + 4 + 8',
            D['v22'][0]), ('not 1 + 3, 1 + 2 + 3 + 3', SPL['three alike', 2] == [1, 2, 3, 3]),
        ('1, 8, 32, 88', g('v23')['firmly_tied'] == [1, 8, 32, 88]), ('1, 8, 24, 32, 16, just the places',
            g('v23')['sets'] == [1, 8, 24, 32, 16]), ('beyond the 1 and the 8', g('v23')['below_the_edge'] == [1]),
        ('1, 5, 14, 30', g('v21')['atom_in_four'] == [1, 5, 14, 30]), ('1, 4, 10, 20', g('v21')['springs'] == [1, 4,
            10, 20]), ('0.51, v24', abs(g('v24')['one_try']-.51) < .005),
        ('2, 2, 8, 8, 18, 18, 32, 32 = 120', sum(g('v25')['rows']) == 120), ('16 states, one held',
            g('v12')['states'] == 16), ('sheets at 67° to 89°',
                g('v27')['angles'][0] == 67 and g('v27')['angles'][-1] == 89),
        ('0.23 nm; 3.7 µm', abs(log(sqrt(2))*L1/.23e-9-1) < .02 and abs(log(sqrt(2))*L2/3.7e-6-1) < .02),
            ('51 KB, 10 items', abs(g('v27')['bytes']/1000-51) < .6 and len(data()[0]['layers']) == 10),
        ('27 broken copies', len(CHECKS) == 27), ('23 theorems; 15 refused',
            len(FALSE) == 15 and open(os.path.join(HERE, 'Nucleus973.lean')).read().count('\ntheorem') == 23)]
    for p, ok in say:
        good = re.sub(r'\s+', ' ', p) in t and ok; bad += not good; print('ok  ' if good else 'FAIL', p)
    thm = open(os.path.join(HERE, 'Nucleus973.lean')).read()
    for n in set(re.findall(r'`([a-z]+(?:_[a-z]+)+)`',
        raw)): good = 'theorem '+n+' ' in thm; bad += not good; print('ok  ' if good else 'FAIL', 'Lean', n)
    body = [l for l in L if not l.startswith('|') and l.strip()]; last = ' '.join(L[[i for i,
        l in enumerate(L) if l.startswith('**For M, in plain words.**')][0]:]).split()
    form = [('lines beside tables', len(body), 125), ('longest', max(len(l) for l in L if not l.startswith('|')),
        121), ('words for M', len(last), 150)]
    for n, x, m in form: bad += x > m; print('ok  ' if x <= m else 'FAIL', n, x, 'of', m)
    for x in ('No second reader yet.', '**The answer.**'): bad += x not in t
    for x in ('brought near', 'the dial', 'nobody has tested',
        'ℓ₈'): bad += x in t; print('ok   not said:' if x not in t else 'FAIL said:', x)
    lists = os.path.dirname(HERE) + os.sep
    if os.path.isdir(lists):
        gone = {l.split('\t')[0] for l in open(lists+'DROPPED-971.tsv')}; stand = {l.split('\t')[0] for l
            in open(lists+'STANDS-971.tsv')}
        dr = 'L012 L035 L041 L057 L078 L088 L102 L116 L146 L176 L177 L178 L187 L209 L215'.split(
            ); st = 'L001 L061 L200'.split(); named = set(re.findall(r'L\d{3}', raw))
        good = set(dr) <= gone and set(st) <= stand and named == set(dr+st); bad += not good; print('ok  ' if good
            else 'FAIL', 'laws named as the lists have them', sorted(named ^ set(dr+st)))
    rul = os.path.join(os.path.dirname(HERE), 'M-RULINGS-2026-10-03.md')
    if os.path.exists(rul):
        txt = open(rul).read()
        for a in re.findall(r'«([^»]*)» → ', raw):
            if a != 'old': good = txt.count(a) == 1; bad += not good; print('ok  ' if good else 'FAIL',
                'stands once:', a[:60])
    for f, qs in QUOTES.items():
        p = os.path.join(HERE, 'print', f, 'p.txt')
        if os.path.exists(p):
            x = re.sub(r'\s+', ' ', open(p).read())
            for q in qs: good = q in x; bad += not good; print('ok  ' if good else 'FAIL', 'READ', f, q[:60])
    print('all words hold' if not bad else f'{bad} FAIL'); return bad

LEAN = os.environ.get('LEAN', '/root/sci/bin/lean/lean')
FALSE = [('piles n + (n + 3) * (n + 3)', 'piles n + (n + 2) * (n + 3)'), ('= [1, 4, 9, 16] := by decide',
    '= [1, 4, 9, 15] := by decide'),
         ('shell3 n = n * n', 'shell3 n = n * n + n'), ('= [1, 5, 14, 30]', '= [1, 4, 9, 16]'), ('= [1, 4, 10, 20]',
             '= [1, 4, 9, 16]'),
         ('turns a l = last a l - a', 'turns a l = last a l + a'), ('turns a l = 2 ∨ turns a l = 0 ∨ turns a l = -2',
             'turns a l = 2 ∨ turns a l = -2'),
         ('sum (grid l m) = sum l * sum m', 'sum (grid l m) = sum l + sum m'), ('(-a) * b * c * d = -(a * b * c * d)',
             '(-a) * b * c * d = a * b * c * d'),
         ('x * (a + y) < y * (a + x)', 'y * (a + x) < x * (a + y)'),
             ('def sol5 : List Nat := [75, 149, 294, 568, 960]', 'def sol5 : List Nat := [75, 149, 294, 568, 0]'),
         ('t.val = 0 ∨ t.val = 15', 't.val = 0'), ('s.val = 0 ∨ s.val = 31', 's.val = 0'), ('= [1, 8, 24, 32, 16]',
             '= [1, 8, 18, 32, 16]'), ('= 120', '= 118')]
def lean():
    src = open(os.path.join(HERE, 'Nucleus973.lean')).read(); bad = 0
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'N.lean'); open(p, 'w').write(t); return subprocess.run([LEAN, p],
                capture_output=True, text=True)
    r = run(src); ok = r.returncode == 0 and 'sorry' not in r.stdout; print('Lean takes the file' if ok
        else r.stdout[:800], src.count('\ntheorem'), 'theorems'); bad += not ok
    i, j = src.index('theorem no_lines_from_four'), src.index('/-- On the skin of three'); short = src[
        :i]+'theorem skip : True := trivial\n'+src[j:]
    c = run(short).returncode == 0; print('the shortened file passes too' if c else 'SHORT FAILS'); bad += not c
    for a, b in FALSE:
        assert src.count(a) >= 1, a
        t = src.replace(a, b, 1)
        if 'sol5' not in a and 's.val' not in a: i, j = t.index('theorem no_lines_from_four'), t.index('/-- On the '
            'skin of three'); t = t[:i]+'theorem skip : True := trivial\n'+t[j:]
        q = run(t); ref = q.returncode != 0; bad += not ref; print('refused' if ref else 'TAKEN', b[:70])
    return bad

if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if '--selftest' in a: sys.exit(selftest() > 0)
    if '--mutants' in a: sys.exit(mutants() > 0)
    if '--data' in a: print(data(os.path.join(HERE, 'nucleus_973.json'))[1], 'bytes'); sys.exit(0)
    if '--lean' in a: sys.exit(lean() > 0)
    if '--words' in a: sys.exit(words() > 0)
