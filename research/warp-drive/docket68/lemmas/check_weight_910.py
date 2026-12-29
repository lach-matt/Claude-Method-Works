#!/usr/bin/env python3
"""CHECK-WEIGHT-910: second reader's own sums on WEIGHT-910.md (item 910).  Own code; imports nothing of weight_910.py.
The plain sums, the rule's own proof and the grids were run before that script was opened; the boxes of k9 and k10
are its own.
One arrangement, held fixed for the sum: the hole of five directions, f = 1 - 1/R^2, lengths in its radius, one clock =
radius / light's speed.  --selftest: one line a check;  --mutants: each check broken once must fail."""
import os, sys, time, warnings
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from numpy import pi, log, sqrt
from scipy.linalg import eigh
warnings.filterwarnings("ignore")
MUT, L2, A0 = None, log(2), np.arccos(.6)
hb, c, kB, G, GeV = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 6.67430e-11, 1.602176634e-10
r, E, l5 = np.array([8.4895e-18, 2.13486e-16]), np.array([1.5406e19, 6.1264e17]), np.array([5.58533e-27, 1.40455e-25])
WR = np.array([2.7e-7, 2.8e-4])
T, G5 = hb*c/(2*pi*r), 3*pi*c**4*r**2/(8*E)
say = {}
bad = lambda k: MUT == k


def Rof(x):
    R = np.where(x > 1.5, np.maximum(x, 1.01), 1+2*np.exp(2*(x-1))); y = np.where(R > 1, log(np.maximum(R-1, 1e-300)), 0)
    y = np.where(x < -15, log(2)+2*(x-1), y)
    for _ in range(200):
        e = np.exp(y); R = 1+e; st = (R+.5*(y-log(R+1))-x)*(R+1)/R**2; y = y-np.clip(st, -1, 1)
        if np.max(abs(st)) < 1e-13: break
    e = np.exp(y); return 1+e, e


def grid(h, L, M):
    x = np.arange(-L+h, M, h); R, e = Rof(x); return x, R, e*(R+1)/R**2, sqrt(e*(R+1))


def V(kind, l, R, f):
    x, k = 1/R**2, l*(l+2)
    if kind == 'T': return f*x*(k+.75+2.25*x)
    if kind == 'V': return f*x*(k+.75-6.75*x)
    m = k-3; Q = 1296*x**3+12*(52*m-12)*x**2+36*(m-12)*m*x+16*m**3+60*m**2
    return f*x*Q/(16*(m+6*x)**2)


def chain(V_, h):
    n = len(V_); return np.diag(2/h**2+V_)-np.diag(np.ones(n-1)/h**2, 1)-np.diag(np.ones(n-1)/h**2, -1)


def state(V_, h, ix, hot=True):
    w, U = np.linalg.eigh(chain(V_, h)); w = sqrt(w); U = U[ix]; g = lambda d: (U*d)@U.T
    if not hot: return g(.5/w), 0*g(w), g(w/2), 0*g(w)
    a, b = 1/np.tanh(pi*w), 1/np.sinh(np.minimum(pi*w, 600)); return g(a/2/w), g(b/2/w), g(a*w/2), -g(b*w/2)


def bits(nu):
    nu = nu[nu > .5+1e-13]; return np.sum((nu+.5)*log(nu+.5)-(nu-.5)*log(nu-.5))/L2


def ent(X, P): return bits(sqrt(np.maximum(np.linalg.eigvals(X@P).real, .25)))


def pair(A, C, PA, PC):
    """two like sides A, A with ties C: (bits in common, upper mark of sharing proper)"""
    X, P = np.block([[A, C], [C.T, A]]), np.block([[PA, PC], [PC.T, PA]]); n = len(A); s = np.r_[np.ones(n), -np.ones(n)]
    nu = sqrt(np.maximum(np.linalg.eigvals(X@((P*s)*s[:, None])).real, 1e-300))
    return np.array([2*ent(A, PA)-ent(X, P), np.sum(np.maximum(0, -np.log2(2*nu)))])


def ang(j, m):
    d = pi/(m+1); th = d*np.arange(1, m+1); w, U = np.linalg.eigh(chain(j*(j+1)/np.sin(th)**2, d)); return th, w, U


def box(h, L, M, m, s0, Rm, g, j, sky="hot"):
    """a plain wave, j turns about the depth: ours z > g/2, n's z < -g/2, farther than s0 from the face, inside Rm.
    Gives covariances up-up, up-(up beyond), up-down, up-(down beyond)"""
    if sky == "none": x = np.arange(1, int(M/h))*h; R, f, s, q = x, 1+0*x, x, 0
    else: x, R, f, s = grid(h, L, M); q = 2.25/R**2
    th, w, U = ang(j, m); Z = R[:, None]*np.cos(th)[None, :]; up = np.argwhere((R[:, None] < Rm)&(s[:,
        None] > s0)&(Z > g/2))
    ir = np.unique(up[:, 0]); at = {v: i for i, v in enumerate(ir)}; pr = np.array([at[v] for v in up[:,
        0]]); ii = np.ix_(pr, pr)
    B = [np.zeros((len(up),)*2) for _ in range(8)]
    for k in range(m):
        S = state(f/R**2*(w[k]-.25+q), h, ir, sky == "hot"); a, b = U[up[:, 1], k], U[m-1-up[:, 1], k]
        for t in range(4): B[t] += np.outer(a, a)*S[t][ii]; B[4+t] += np.outer(a, b)*S[t][ii]
    return B


def k1():
    "the hole's plain numbers: heat, bits, a wave's and a lane's share"
    N = 2*pi**2*r**3*c**3/(4*G5*hb)/L2
    S = lambda w: (lambda x, n: (x*n-log(-np.expm1(-x)))/L2)(2*pi*w, 1/np.expm1(2*pi*w))
    say['heat GeV; K; a bit GeV'] = (T/GeV, T/kB, T*L2/GeV); say['one wave'] = [round(S(w), 4) for w in (.01, .1, .3, 1)]
    # bits a clock: integral dw/2pi x 2pi/2pi
    w = np.linspace(1e-6, 12, 200001); lane = np.sum(S(w))*(w[1]-w[0])/1.
    lane = lane/(2*pi) if not bad('k1') else lane/pi
    say['a lane, bits a clock'] = lane
    return np.allclose(N, 2.5e28, rtol=1e-3) and np.allclose(T/GeV, [3.70, .147], rtol=3e-3) and abs(lane-1/12/L2) < 1e-3


def smooth_odds(kind, l, n=60, turn=1., Xm=2.5):
    """no clock put in: the lowest state on T = 0, grown step by step through the turned time Y under a law that hangs on
    X^2 + Y^2 alone; then its half X > 0 against exp(-turn x 2 pi x clock's energy)"""
    W = lambda rho: V(kind, l, *(lambda a: (a[0], a[1]*(a[0]+1)/a[0]**2))(Rof(log(rho))))/rho**2+30*(rho/1.8)**8
    h = 2*Xm/n; X = (np.arange(n)+.5)*h-Xm; K = lambda Y: chain(W(sqrt(X**2+Y**2)), h); w, U = eigh(K(-Xm))
    O, dY, I = (U*sqrt(w))@U.T, Xm/n, np.eye(n)
    for q in range(n):
        w, U = eigh(K(-Xm+(q+.5)*dY)); s = sqrt(w); t = np.tanh(s*dY); o = U.T@O@U
        O = U@((np.diag(s*t)+o)@np.linalg.inv(I+np.diag(t/s)@o))@U.T; O = (O+O.T)/2
    k = X > 0; A, P, x = (np.linalg.inv(O)/2)[np.ix_(k, k)], (O/2)[np.ix_(k, k)], X[k]; e = np.r_[x-h/2, x[-1]+h/2]/h**2
    H = np.diag(e[:-1]+e[1:]+x*W(x))-np.diag(e[1:-1], 1)-np.diag(e[1:-1], -1); s = sqrt(x); w, U = eigh((H*s)*s[:, None])
    w = sqrt(w); b = 2*pi*turn*w; q, p = np.diag(U.T@((A/s)/s[:, None])@U), np.diag(U.T@((P*s)*s[:, None])@U)
    return (np.sum(b*(p/w+w*q)/2)-np.sum(log(2*np.sinh(b/2))))/L2-ent(A, P)


def k2():
    "own road to the rule: the smooth state's half obeys the clock, 2 pi, for gravity's three laws; 1.1 x 2 pi doesn't"
    a = [smooth_odds(k, 2, turn=1.1 if bad('k2') else 1.) for k in 'TVS']; b = [smooth_odds(k, 2,
        turn=1.1) for k in 'TVS']
    say['odds, bits: three laws, l = 2; round 1.1 off'] = (np.round(a, 6), np.round(b, 4))
    return max(a) < 1e-4 and min(b) > 3e-3


def k3():
    "the one formula: 2 pi (U_face - U)/U' = 2 pi x sum of exp(-pull summed), for a wild history of the pull"
    u = np.linspace(0, 60, 600001); d = u[1]-u[0]; k = np.where(u < 4, 0, 1+.6*np.sin(u)*np.exp(-u/9))
    s = np.r_[0,
        np.cumsum((k[1:]+k[:-1])/2)]*d; U1 = np.exp(-s); left = np.r_[np.cumsum(((U1[1:]+U1[:-1])/2*d)[::-1])[::-1], 0]
    beta = left/U1; i = [0, 20000, 100000, 300000]
    # the page's formula, each spot by itself
    law = [np.sum(np.exp(-(s[j:]-s[j])))*d for j in i]
    # r^4 = 1 - 4 slow u: rule off by dr/du
    v = np.linspace(0, 40, 400001); slow = 1/200.
    z = np.r_[0,
        np.cumsum((1-4*slow*v[:-1]/10)**-.25)]*(v[1]-v[0]); e = np.exp(-z); miss = 1-np.sum((e[1:]+e[:-1])/2)*(v[1]-v[0])
    say['weight/2pi at 0, 2, 10, 30 clocks (opens at 4)'] = np.round(beta[i],
        4); say['slow: miss over dr/du'] = miss/(slow/10)
    return np.allclose(beta[i], law, rtol=1e-3) and abs(miss/(slow/10)-(2 if bad('k3') else 1)) < .05


def k4():
    "near and far: 1/sqrt(1+s^2); light's pace is off by 3/4 (r/d)^2, its square (the waves' law) by 3/2 (r/d)^2"
    near = [sqrt(1/(1-p)**2-1) for p in (1e-2, 1e-6)]
    x = lambda d: 1/(4*d*d); pace = lambda d: 1-(1-x(d))/(1+x(d))**2; law = lambda d: 1-((1-x(d))/(1+x(d))**2)**2
    say['near'] = near; say['at 12.215 r: pace off, law off'] = (pace(12.215),
        law(12.215)); say['pace 1 in 100 at'] = 8.636
    y = lambda R: R**2*sqrt(.02*(1-1/R**2)); say['beside the middle cut, R from the hole: 1 in 100 within'] = [(R,
        round(y(R), 2)) for R in (1.1, 1.5, 3)]
    want = .01 if not bad('k4') else .02
    return abs(near[0]-.1425) < 1e-3 and abs(law(12.215)-want) < 1e-4 and abs(pace(12.215)*1e4*2
        -100) < 1 and abs(pace(8.636)-.01) < 1e-5


def k5():
    "moves: a cut and a weight keep 22/22, 7/7; the hole with both planes keeps 4, and THREE of them (turns) keep the cut z=0"
    def so(p, q):
        n = p+q; eta = np.r_[-np.ones(p), np.ones(q)]; out = []
        for i in range(n):
            for j in range(i): M = np.zeros((n, n)); M[i, j], M[j, i] = eta[j], -eta[i]; out.append(M)
        return out
    def alone(alg, m): return len(alg)-np.linalg.matrix_rank(np.array([(a@m-m@a).ravel() for a in alg]).T)
    got = []
    for q in (7, 4):
        g = so(2, q); boost = [m for m in g if m[1, 2] or m[2, 1]][0]; clock = [m for m in g if m[0,
            1]][0]; got.append((alone(g, boost), alone(g, clock)))
    # flat five: letters t x y w z 1.  Moves that keep the hole's fall x = 0 (all t), then the planes, then the cut
    # {t=0, z=0}
    M5 = []
    for i in range(5): m = np.zeros((6, 6)); m[i, 5] = 1; M5.append(m)
    for i in range(5):
        for j in range(i): m = np.zeros((6, 6)); m[i, j], m[j, i] = 1, (1 if j == 0 else -1); M5.append(m)
    def left(alg, rows):
        _, s, Vt = np.linalg.svd(np.array([[a[i, k] for a in alg] for i, k in rows])); return [sum(v*a for v,
            a in zip(q, alg)) for q in Vt[np.sum(s > 1e-9):]]
    hole = left(M5, [(i, k) for i in (1, 2, 3, 4) for k in (0, 5)]); both = left(hole, [(4, k) for k in range(6)])
    keep = left(both, [(i, k) for i in (0, 4) for k in (1, 2, 3,
        5)]); com = max(abs(M5[0]@b-b@M5[0]).max() for b in hole)
    pushes = [b for b in keep if abs(b[0, 4]) > 1e-9]
    say['kept; hole; with planes; of these keep the cut; pushes across it'] = (got, len(hole), len(both), len(keep),
        len(pushes))
    return got == [(22, 22), (7, 7)] and (len(hole), len(both), len(keep), len(pushes)) == (7, 4,
        3 if not bad('k5') else 0, 0) and com < 1e-12


def k6():
    "half a turn: our plane onto n's, our sky mirrored; the magnetic lines' count turns against n's own way of reading, so it needs the poles or the clock turned"
    H = np.diag([1, -1, 1, 1, -1]); sky = round(np.linalg.det(H[1:4, 1:4])); whole = round(np.linalg.det(H[1:,
        1:])); rng = np.random.default_rng(1)
    B = lambda x: x/np.linalg.norm(x)**3
    F = lambda x: np.array([[0, B(x)[2], -B(x)[1]], [-B(x)[2], 0, B(x)[0]], [B(x)[1], -B(x)[0], 0]]); h = H[1:4,
        1:4]; ok = True
    for _ in range(5):
        # carried over it reads as the opposite pole
        x = rng.normal(size=3); ok &= np.allclose(h.T@F(h@x)@h, -F(x) if not bad('k6') else F(x))
    # what must stand at n's: the same two-form at the same angles (one tube of lines, in here and out there): carried
    # = -(wanted); a turned clock turns F once more
    say['our sky; the whole'] = (sky, whole)
    return ok and sky == -1 and whole == 1


def k7():
    "the planes' pull against the bare hole's law isn't held by 1.8e-8; 2.8e-11 for waves that reach out: it grows with the reach"
    out, a, h = [], A0, .02
    for Rm in (3, 6, 10, 30):
        x, R, f, _ = grid(h, 12, Rm+.5*log((Rm-1)/(Rm+1))); I0 = 2*a**3/3+(pi-2*a)*a*a
        K = chain(f/R**2*(2*a/I0-.25+2.25/R**2), h); B = np.diag(f/R*2*a*a/I0); n = len(x)
        out.append(1.5*eigh(B, K, eigvals_only=True, subset_by_index=[n-1, n-1])[0]*1.27278e-8)
    say['pull/law for waves kept inside 3, 6, 10, 30 r (smallest l)'] = [float('%.2g' % v) for v in out]
    lim = 1.77e-8*(1 if not bad('k7') else 1e3); return out[0] < 1.77e-8 < out[2] and out[3] > 4*lim


def k8():
    "gravity's five kinds across the face, 0.6 r off, to 2.5 r, hot sky"
    x, R, f, s = grid(.1, 40, 14); ix = np.where((s > .6)&(R < 2.5))[0]; tot = 0
    for l in range(2, 9):
        for k, d in (('T', 2*(l-1)*(l+3)), ('V', 2*l*(l+2)), ('S', (l+1)**2)):
            A, C, PA, PC = state(V(k, l, R, f), .1, ix); tot += d*pair(A, C, PA, PC)[0]
    say["gravity's five, bits"] = tot; return abs(tot/(.48 if not bad('k8') else .11)-1) < .06


def k9():
    "the page's box (s > 0.6, R < 2): ours with n's; own beyond; n's beyond; and, opposite points one (time kept), ours with n's"
    tot = np.zeros((4, 2))
    for j in range(4):
        A, C, PA, PC, Ad, Cd, PAd, PCd = box(.12, 16, 8, 25, .6, 2., 1.2, j); g = (-1)**j
        tot += (2*j+1)*np.array([pair(A, Ad, PA, PAd), pair(A, C, PA, PC), pair(A, Cd, PA, PCd), pair(A+g*Cd, Ad+g*C,
            PA+g*PCd, PAd+g*PC)])
    say["ours-n's; own beyond; n's beyond; sewn ours-n's (in common, proper)"] = tot.round(5).tolist()
    a, b, z, w = tot; k = 1 if not bad('k9') else 1000
    return .02 < a[0] < .035 and .02 < b[0] < .035 and 1e-4 < a[1] < 6e-4 and .013 < b[1] < .02 and z[1] < 1e-4 and w[
        1] > 30*k*a[1] and w[0] > 2*a[0]


def k10():
    "up to the face and out to 3 r, with and without the hole: more in common in a hot sky, LESS sharing proper"
    o = {}
    for sky in ("none", "hot"):
        o[sky] = sum((2*j+1)*(lambda B: pair(B[0], B[4], B[2], B[6]))(box(.15, 14, 12, 24, .03, 3., 1.2, j,
            sky)) for j in range(4))
    q = o["hot"]/o["none"]; say["ours-n's: no hole; hole, hot sky; ratios"] = (o["none"].round(4), o["hot"].round(4),
        q.round(2))
    return 1.15 < q[0] < 1.5 and q[1] < (.95 if not bad('k10') else .5)


def k11():
    "opposite points one, time kept: the outside alone is whole (nought open); our half's open bits grow by half of the face's"
    def halves(L, j, h=.25, m=8):
        x, R, f, s = grid(h, L, 6); n = len(x); th, w, U = ang(j,
            m); u = np.arange(m//2); P = np.kron(np.eye(m//2)[::-1], np.eye(n)); g = (-1)**j; bare = sew = 0
        B = [np.zeros((n*m//2,)*2) for _ in range(4)]
        for k in range(m):
            S = state(f/R**2*(w[k]-.25+2.25/R**2), h, np.arange(n)); q = (-1)**k*g; bare += ent(S[0],
                S[2]); sew += ent(S[0]+q*S[1], S[2]+q*S[3])
            uu, ud = np.outer(U[u, k], U[u, k]), np.outer(U[u, k], U[m-1-u, k])
            B[0] += np.kron(uu, S[0])+g*np.kron(ud, S[1]); B[1] += np.kron(uu, S[2])+g*np.kron(ud, S[3])
        return np.array([bare, sew, ent(B[0], B[1])])
    out = [halves(10, j)-halves(8, j)*np.array([1, 0, 1]) for j in (0, 1)]
    say['growth of our half (sewn) over the whole face (bare); sewn whole outside'] = [(round(o[2]/o[0], 4),
        abs(round(o[1], 7))) for o in out]
    return all(abs(o[2]/o[0]-(.5 if not bad('k11') else 1)) < .01 and abs(o[1]) < 1e-5 for o in out)


def k12():
    "exact: with time kept the clock isn't a move of the sewn whole (it comes out turned), with time turned it is; the turns stay in both"
    B, J, Jt = np.array([[0, 1], [1, 0]]), np.diag([1, -1]), np.diag([-1,
        -1]); rng = np.random.default_rng(2); q = np.linalg.qr(rng.normal(size=(4, 4)))[0]
    a = np.array_equal(J@B, (-1 if not bad('k12') else 1)*B@J); return a and np.array_equal(Jt@B,
        B@Jt) and np.allclose(-np.eye(4)@q, q@-np.eye(4))


def k13():
    "estimates: the bath's own time, the life, the stray, the lanes, the patch"
    u = np.array([80,
        25])*pi**2/30*T**4/(hb*c)**3; own = sqrt(3*c*c/(8*pi*G*u)); fall = sqrt(3*pi*c*c/(32*G*u)); clk = r/c
    life = np.array([.29e-6, .29e-3])/clk; lanes = np.array([[1e9, 1.9e9], [3.8e7, 7.6e7]])*np.array([[16],
        [10]])*(WR/clk)[:, None]/12/L2/2.5e28
    say['bath: own time, s; fall, s; of a write'] = (own, fall, own/WR,
        fall/WR); say['miss; stray (one over root of nats; as a warm body); ticks'] = (
        1/(4*life), sqrt(1.5*T/E)[0], sqrt(2*T/E)[0], 2/sqrt(1.5*T/E)[0],
            2/sqrt(2*T/E)[0]); say['lanes, of N'] = lanes.round(2)
    say['hole in its own bath runs off e-fold, clocks; writes'] = (2*life,
        2*life/(WR/clk)); say['patch'] = 4*pi/3/(2*pi**2)
    k = 1 if not bad('k13') else 10
    return np.allclose(own/WR*k, [.146, .16], rtol=.02) and np.allclose(1/(4*life), [2.4e-20, 6.1e-22],
        rtol=.03) and .7 < lanes.min() < lanes.max() < 1.45


def k14():
    "sewn (time kept): each side alone keeps to the clock's rule nearly; what ours and n's have in common runs down as both clocks go on"
    def whole(X, Y, P):
        n = len(X); S = np.block([[X, Y], [Y.T, P]]); O = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n),
            np.zeros((n, n))]])
        w, U = eigh((S+S.T)/2); q = (U*sqrt(np.clip(w, 1e-14,
            None)))@U.T; return bits(np.linalg.eigvalsh(1j*(q@O@q))[n:])
    def run(L, M, m, s0, Rm, j, tt, h=.15):
        x, R, f, s = grid(h, L, M); th, w, U = ang(j, m); up = np.argwhere((R[:, None] < Rm)&(s[:, None] > s0)&(R[:,
            None]*np.cos(th)[None, :] > .6))
        ir = np.unique(up[:, 0]); at = {v: i for i, v in enumerate(ir)}; pr = np.array([at[v] for v in up[:,
            0]]); ii = np.ix_(pr, pr); g = (-1)**j
        A, PA, B, Q, Y, Ad, Pd, Yd = [np.zeros((len(up),)*2) for _ in range(8)]
        for k in range(m):
            e, W = eigh(chain(f/R**2*(w[k]-.25+2.25/R**2),
                h)); e = sqrt(e); W = W[ir]; a, b = .5/np.tanh(pi*e), .5/np.sinh(np.minimum(pi*e, 600))
            F = lambda d: ((W*d)@W.T)[ii]; c2, s2 = np.cos(2*e*tt), np.sin(2*e*tt); G_ = [F(a/e), F(a*e), F(b/e*c2),
                F(-b*e*c2), F(-b*s2)]
            uu, ud = np.outer(U[up[:, 1], k], U[up[:, 1], k]), g*np.outer(U[up[:, 1], k], U[m-1-up[:, 1], k])
            A += uu*G_[0]; PA += uu*G_[1]; B += uu*G_[0]+ud*G_[2]; Q += uu*G_[1]+ud*G_[3]; Y += ud*G_[4]
            Ad += g*ud*G_[0]+g*uu*G_[2]; Pd += g*ud*G_[1]+g*uu*G_[3]; Yd += g*uu*G_[4]
        w, U = eigh(A); q, qi = (U*sqrt(w))@U.T, (U/sqrt(w))@U.T; v, O = eigh(q@PA@q); nu = sqrt(np.maximum(v,
            .25+1e-9)); e = log((nu+.5)/(nu-.5))
        X1, X2 = qi@O, q@O; en = np.sum(e*(np.einsum('ij,ik,kj->j', X1, B, X1)*nu+np.einsum('ij,ik,kj->j', X2, Q,
            X2)/nu)/2-log(2*np.sinh(e/2)))/L2
        one = whole(B, Y, Q); T2 = lambda a, b: np.block([[a, b], [b.T, a]]); return np.array([en-one,
            2*one-whole(T2(B, Ad), np.block([[Y, Yd], [Yd, Y]]), T2(Q, Pd))])
    o = [sum((2*j+1)*run(16, 8, 20, *b, j, tt) for j in range(4)) for b, tt in (((.6, 2.), 0), ((.03, 3.), 0), ((.03,
        3.), 1), ((.03, 3.), 2), ((.03, 3.), 4))]
    say['sewn: (our side off the clock, in common with n) page box; then to 0.03 r, 3 r after 0, 1, 2, 4 clocks'] = np.round(o, 4).tolist()
    return max(v[0] for v in o) < (.02 if not bad('k14') else .001) and o[1][1] > 2*o[2][1] > 4*o[3][1] > 0


CH = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]
if __name__ == "__main__":
    mut = '--mutants' in sys.argv; miss = 0
    for f in CH:
        MUT, t = (f.__name__ if mut else None), time.time()
        try: ok = bool(f())
        except Exception as e: ok = False; print('  !', repr(e)) if not mut else None
        good = ok != mut; miss += not good
        print('ok ' if good else 'BAD', f.__name__, 'caught' if mut and good else '',
            f.__doc__.strip().split('\n')[0][:108], '%.1fs' % (time.time()-t), flush=True)
    if not mut and '--selftest' not in sys.argv:
        for k, v in say.items(): print(' ', k, '=', v)
    print(len(CH)-miss, 'of', len(CH), 'broken copies caught' if mut else 'hold'); sys.exit(1 if miss else 0)
