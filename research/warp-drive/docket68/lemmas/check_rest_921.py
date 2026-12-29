#!/usr/bin/env python3
"""check_rest_921.py -- second reader's own sums on RESTLAW-921 and RESTBREAK-921 (item 921).
Own code, stdlib only. Each check has one broken copy (m = 1) that must fail.
  python3 check_rest_921.py            list with results
  python3 check_rest_921.py --selftest every check passes
  python3 check_rest_921.py --mutants  every broken copy is caught
  python3 check_rest_921.py --lean     CheckRest921.lean stands, nine broken copies of it are refused
  python3 check_rest_921.py --words    every old text of CHECK-REST-921.md, 9, stands exactly once
Signs: metric (- + + ...), R_AB = k (T_AB - g_AB T/(D-2)) + 2 L g_AB/(D-2), n = D - 1 ways of room, k the coupling."""
import re
import os, sys, time, random
from fractions import Fraction as F
import math
class J:
    __slots__=('v','g','h')
    def __init__(s,v,g,h): s.v=v; s.g=g; s.h=h
def con(c,n): return J(F(c),[F(0)]*n,[[F(0)]*n for _ in range(n)])
def var(i,x,n):
    j=con(x,n); j.g[i]=F(1); return j
def _c(a,n): return a if isinstance(a,J) else con(a,n)
def add(a,b):
    n=len((a if isinstance(a,J) else b).g); a=_c(a,n); b=_c(b,n)
    return J(a.v+b.v,[p+q for p,q in zip(a.g,b.g)],[[p+q for p,q in zip(r,s)] for r,s in zip(a.h,b.h)])
def mul(a,b):
    n=len((a if isinstance(a,J) else b).g); a=_c(a,n); b=_c(b,n)
    return J(a.v*b.v,[a.v*q+p*b.v for p,q in zip(a.g,b.g)],
      [[a.v*b.h[i][j]+b.v*a.h[i][j]+a.g[i]*b.g[j]+a.g[j]*b.g[i] for j in range(n)] for i in range(n)])
def inv(a):
    n=len(a.g); v=1/a.v
    return J(v,[-p*v*v for p in a.g],[[2*a.g[i]*a.g[j]*v**3-a.h[i][j]*v*v for j in range(n)] for i in range(n)])
def pw(a,k):
    if k<0: return pw(inv(a),-k)
    r=con(1,len(a.g))
    for _ in range(k): r=mul(r,a)
    return r
J.__add__=lambda a,b:add(a,b); J.__radd__=lambda a,b:add(a,b); J.__mul__=lambda a,b:mul(a,
    b); J.__rmul__=lambda a,b:mul(a,b)
J.__neg__=lambda a:mul(a,-1); J.__sub__=lambda a,b:add(a,mul(b,-1) if isinstance(b,
    J) else -b); J.__rsub__=lambda a,b:add(-a,b)
J.__truediv__=lambda a,b:mul(a,inv(b)) if isinstance(b,J) else mul(a,F(1)/b); J.__rtruediv__=lambda a,b:mul(inv(a),
    b); J.__pow__=pw
def minv(m):
    n=len(m); a=[list(r)+[F(i==j) for j in range(n)] for i,r in enumerate(m)]
    for c in range(n):
        p=next(r for r in range(c,n) if a[r][c]!=0); a[c],a[p]=a[p],a[c]; q=a[c][c]; a[c]=[z/q for z in a[c]]
        for r in range(n):
            if r!=c and a[r][c]!=0:
                q=a[r][c]; a[r]=[u-q*w for u,w in zip(a[r],a[c])]
    return [r[n:] for r in a]
def ricci(met,x):
    """met: list of jets -> matrix of jets/numbers. returns g, ginv, Ricci (lower) at x, exact"""
    n=len(x); X=[var(i,F(x[i]),n) for i in range(n)]; G=met(X); G=[[_c(e,n) for e in r] for r in G]
    g=[[e.v for e in r] for r in G]; gi=minv(g); R=range(n)
    d=[[[G[a][b].g[c] for c in R] for b in R] for a in R]           # d[a][b][c]=d_c g_ab
    # Gamma lower: L[e][a][b]
    L=[[[ (d[e][a][b]+d[e][b][a]-d[a][b][e])/2 for b in R] for a in R] for e in R]
    Gm=[[[sum(gi[c][e]*L[e][a][b] for e in R if gi[c][e]!=0) for b in R] for a in R] for c in R]
    # d_f Gamma^c_ab = g^ce (dL_eab,f) - g^cp d_f g_pq Gamma^q_ab
    def dL(e,a,b,f): return (G[e][a].h[b][f]+G[e][b].h[a][f]-G[a][b].h[e][f])/2
    def dGm(c,a,b,f):
        s=F(0)
        for e in R:
            if gi[c][e]!=0: s+=gi[c][e]*(dL(e,a,b,f)-sum(d[e][q][f]*Gm[q][a][b] for q in R if d[e][q][f]!=0))
        return s
    tr=[sum(Gm[c][c][a] for c in R) for a in R]
    Ric=[[F(0)]*n for _ in R]
    for a in R:
        for b in range(a,n):
            s=sum(dGm(c,a,b,c) for c in R)-sum(dGm(c,a,c,b) for c in R)
            s+=sum(tr[c]*Gm[c][a][b] for c in R)-sum(Gm[c][b][e]*Gm[e][a][c] for c in R for e in R)
            Ric[a][b]=Ric[b][a]=s
    return g,gi,Ric,X,G
def diag(l):
    n=len(l); return [[l[i] if i==j else 0 for j in range(n)] for i in range(n)]

# ---------- shapes -------------------------------------------------------------------------------------------------
def ball(X, idx, a2):
    """round ball of len(idx) ways, squared radius a2, by its flat map (rational)"""
    r2 = con(0, len(X))
    for i in idx: r2 = r2 + X[i]*X[i]
    return 4*a2*pw(1 + r2, -2)
def up(gi, T):
    n = len(gi); return sum(gi[a][b]*T[a][b] for a in range(n) for b in range(n))
def law_holds(met, x, T, k, L):
    """T: function(g, gi, X) -> lower T_AB; True if his law holds exactly at x"""
    g, gi, R, X, G = ricci(met, x); n = len(x); t = T(g, gi, X); tr = up(gi, t)
    return all(R[a][b] == k*(t[a][b] - g[a][b]*tr/(n-2)) + 2*L*g[a][b]/(n-2) for a in range(n) for b in range(n))
def rk(f, y, t, h):
    a = f(t, y); b = f(t+h/2, [p+h/2*q for p, q in zip(y, a)]); c = f(t+h/2, [p+h/2*q for p, q in zip(y, b)])
    d = f(t+h, [p+h*q for p, q in zip(y, c)])
    return [p + h/6*(u+2*v+2*w+z) for p, u, v, w, z in zip(y, a, b, c, d)]
near = lambda a, b, e=1e-3: abs(a-b) <= e*abs(b)
PI = math.pi

# ---------- 1. no rest for ever ------------------------------------------------------------------------------------
def c01(m):
    "the longest track: nudging its middle by sin(pi s/L) in all n ways makes it longer once L > pi sqrt(n/c)"
    ok = True
    for n, c in ((3, .7), (7, 2.3)):
        Lc = PI*math.sqrt(n/c)*(1 if not m else .8)
        for L, sign in ((Lc*1.01, 1), (Lc*.99, -1)):
            N = 4000; h = L/N
            s = sum((c*math.sin(PI*(i+.5)/N)**2 - n*(PI/L)**2*math.cos(PI*(i+.5)/N)**2)*h for i in range(N))
            ok &= (s > 0) == (sign > 0)
    return ok
def c02(m):
    "from a moment of rest free falls cross by (pi/2) sqrt(n/c): theta' = -theta^2/n - c run to its end"
    n, c = 7, 1.9; th, t, h = 0., 0., 1e-4
    while th > -1e3: th = rk(lambda s, y: [-y[0]**2/n - c], [th], t, h)[0]; t += h
    return near(t, (PI/2)*math.sqrt(n/c)*(1 if not m else 2), 1e-2)
def _light_out(n, area, pull, rmax=60., h=2e-3):
    """clock N(r) in a round room dr^2 + s^2 dOmega, slope of slopes of N = pull * N; light's time out by the middle's
    clock, and the list (reach, least pull met so far)"""
    y = [1., 0.]; r = 1e-6; T = 0.; low = 9e9; out = []
    def f(r, y): return [y[1], pull(r)*y[0] - (n-1)*area(r)*y[1]]
    y = [1 + pull(0)*r*r/(2*n), pull(0)*r/n]
    while r < rmax and y[0] < 1e12:
        y2 = rk(f, y, r, h); T += h*.5*(1/y[0] + 1/y2[0]); y = y2; r += h; low = min(low, pull(r)); out.append((T, low))
    return out
def _runs(rnd):
    for n in (3, 5, 7):
        for _ in range(2):
            a, b, w = rnd.uniform(.5, 2), rnd.uniform(0, 1), rnd.uniform(.3, 3)
            for K in (0., .9*a/n, 4*a/n):                       # flat room; saddle rooms, the last one too steep
                for p in (lambda r: a*(1+b*math.sin(w*r)**2), lambda r: a/(1+r*r)): yield n, a, K, p
def c03(m):
    ("light's reach d by the clock of one at rest: least pull within d <= n pi^2/(4 d^2) (own, local form), "
     "wherever moving")
    "tracks are drawn as well; tried at random, flat and saddle rooms; where the moving ones aren't, it does break"
    worst = 0.; broke = 0.; used = 0
    for n, a, K, p in _runs(random.Random(5)):
        k = math.sqrt(K); area = (lambda r: k/math.tanh(k*r)) if K else (lambda r: 1/r)
        y = [1 + p(0)*1e-12, p(0)*1e-6/n]; r = 1e-6; T = 0.; low = 9e9; h = 4e-3; good = True; loc = 0.
        f = lambda r, y: [y[1], p(r)*y[0] - (n-1)*area(r)*y[1]]
        while r < 25 and y[0] < 1e12:
            z = rk(f, y, r, h); T += h*.5*(1/y[0] + 1/z[0]); y = z; r += h; low = min(low, p(r)); g = area(r)*y[1]/y[0]
            # weight + push, both ways, not below nought
            good &= (n-1)*(g - K) > -1e-6 and p(r) - (n-1)*K - g > -1e-6
            x = low*T*T/(n*PI*PI/4)
            if good: worst = max(worst, x)
            else: broke = max(broke, x)
        used += good
    return used >= 8 and worst <= (1 if not m else .3) and broke > 1
def c04(m):
    ("bent bulk by its constant alone meets the bound exactly: n = 7, pull 7/l^2, light out in (pi/2) l; flat "
     "three ways 2.47")
    d = _light_out(7, lambda r: 1/math.tanh(r), lambda r: 7., 25.)[-1][0]
    e = _light_out(3, lambda r: 1/r, lambda r: 1. if not m else 2., 60.)[-1][0]
    return near(d, PI/2) and near(d, (PI/2)*math.sqrt(7/7.)) and near(e, PI*PI/4)
def c05(m):
    ("a floor under the pull at rest is NOT enough: room opening as exp(k r^2) keeps light in, and rests; there a "
     "moving one")
    "is pushed apart (null condition broken, without bound)"
    n, k, c = 3, 2., 1.
    area = (lambda r: 2*k*r + 1/r) if not m else (lambda r: 1/r)
    o = _light_out(n, area, lambda r: c, 40., 2e-3); o2 = o[len(o)//2][0]
    open_ = o[-1][0] > 1.8*o2                     # light's time keeps growing without end (as r^(1-p))
    null = c - (n-1)*(4*k*k*25 + 2*k*3) - 0.1     # R_uu + R_rr at r = 5: pull - (n-1) s''/s - N''/N
    return open_ and null < 0
def c06(m):
    "closed whole: sum clock x pull = 0 (Fourier ring, own numbers): a clock that varies needs both signs of pull"
    N = 4000; s = 0; lo = 9; hi = -9
    for i in range(N):
        x = 2*PI*i/N; c = 1 + .3*math.cos(x) + .1*math.sin(3*x); cc = -.3*math.cos(x) - .9*math.sin(3*x)
        p = cc/c; s += (c if not m else 1)*p; lo = min(lo, p); hi = max(hi, p)
    return abs(s/N) < 1e-9 and lo < 0 < hi
def c07(m):
    ("how long a whole lasts that holds only what draws: matter as in our sky 1.1e11 yr; the bare bulk "
     "pi/sqrt(1/l^2+3/a^2)")
    H = 14.51e9; c = 1.5*.315                    # pull 4 pi G rho = 1.5 Om H^2
    yr = PI*math.sqrt(3/c)*H; reach = yr/2
    l, a = 1., 1.5; bulk = PI*math.sqrt(7/(7*(1/l**2 + 3/a**2)))
    turn = 2*PI/math.sqrt(1/l**2 + 3/a**2)       # 918's round
    return near(yr, 1.15e11, .02) and near(reach, 5.7e10, .02) and near(bulk*(2 if not m else 1), turn, 1e-9)

# ---------- 2. the wholes ------------------------------------------------------------------------------------------
def c08(m):
    "MISSING ON BOTH LISTS: flat sky x ball of four, a weightless field wound once round it, no constant, no wall:"
    "his law exact in eight at any size, energy even and above nought, pull nought, nothing along our sky"
    ok = True
    for a2, k in ((F(9, 4), F(1)), (F(5), F(2, 3))):
        f2 = (3 if not m else 2)/k               # the field's strength against gravity: k f^2 = 3
        met = lambda X: diag([con(-1, 8)] + [con(1, 8)]*3 + [ball(X, range(4, 8), a2)]*4)
        def T(g, gi, X):
            dd = [[g[i][j]/a2 if i > 3 and i == j else F(0) for j in range(8)] for i in range(8)]   # d phi . d phi
            s = up(gi, dd); return [[f2*(dd[i][j] - g[i][j]*s/2) for j in range(8)] for i in range(8)]
        ok &= law_holds(met, [0, 0, 0, 0, F(1, 3), F(-1, 2), F(2, 5), F(1, 7)], T, k, 0)
        # pull = 0; weight + push(sky) = 0
        rho = f2*4/a2/2; ok &= rho > 0 and 5*rho + 3*(-rho) + 4*(f2/a2 - rho) == 0
    return ok
def c09(m):
    "the same in four: a round sky of any size, field wound round it (k f^2 = 2), no constant"
    k, a2 = F(1), F(7, 3); f2 = F(2 if not m else 1)
    met = lambda X: diag([con(-1, 4)] + [ball(X, range(1, 4), a2)]*3)
    def T(g, gi, X):
        dd = [[g[i][j]/a2 if i and i == j else F(0) for j in range(4)] for i in range(4)]
        s = up(gi, dd); return [[f2*(dd[i][j] - g[i][j]*s/2) for j in range(4)] for i in range(4)]
    return law_holds(met, [0, F(1, 3), F(1, 5), F(-2, 3)], T, k, 0)
def c10(m):
    "round room of 1917 in four and eight, matter w: 1/a^2 = k(1+w)rho/(n-1), constant k(n-2+nw)rho/2"
    ok = True
    for n, w in ((3, F(0)), (3, F(1, 3)), (7, F(0)), (7, F(1, 7)), (3, F(-2, 3)), (7, F(-6, 7))):
        k, rho = F(2), F(3, 5); a2 = (n-1)/(k*(1+w)*rho); L = k*(n-2+n*w)*rho/2*(1 if not m else 2)
        met = lambda X: diag([con(-1, n+1)] + [ball(X, range(1, n+1), a2)]*n)
        T = lambda g, gi, X: [[(rho if i == 0 else w*rho*g[i][i]) if i == j else F(0) for j in range(n+1)] for i
            in range(n+1)]
        ok &= law_holds(met, [0] + [F(1, i+2) for i in range(n)], T, k, L)
        if w == F(1-n, n): ok &= -n*(n-1)/(2*L) == a2     # its radius is the constant's own length
    return ok
def c11(m):
    "dust and a constant in eight: ball of two x ball of five (own radii) rests; only one even bend will do"
    k, rho = F(1), F(1, 2); L = 5*k*rho/2; a2, b2 = 1/(k*rho), (4 if not m else 3)/(k*rho)
    met = lambda X: diag([con(-1, 8)] + [ball(X, (1, 2), a2)]*2 + [ball(X, range(3, 8), b2)]*5)
    T = lambda g, gi, X: [[rho if i == j == 0 else F(0) for j in range(8)] for i in range(8)]
    return law_holds(met, [0, F(1, 2), F(1, 3), F(1, 5), F(1, 4), 0, F(2, 3), 1], T, k, L)
def c12(m):
    "magnetism wrapped on two ways, with a constant (flat rest) and without (bent rest, 5 times as wide): D = 4, 8"
    ok = True
    for D in (4, 8):
        k, B2 = F(1), F(3, 7)
        def T(g, gi, X): return [[(B2/2 if i >= D-2 else -B2/2)*g[i][j] for j in range(D)] for i in range(D)]
        a2 = 1/(k*B2); L = k*B2/2*(1 if not m else 3)
        met = lambda X: diag([con(-1, D)] + [con(1, D)]*(D-3) + [ball(X, (D-2, D-1), a2)]*2)
        ok &= law_holds(met, [0]*(D-2) + [F(1, 3), F(2, 7)], T, k, L)
        b2 = F(D-2, D-3)/(k*B2); W2 = F(D-3)*(D-2)/(k*B2)
        met = lambda X: diag([-1*W2*pw(X[1], -2)] + [W2*pw(X[1], -2)]*(D-3) + [ball(X, (D-2, D-1), b2)]*2)
        ok &= law_holds(met, [0, F(3, 2)] + [0]*(D-4) + [F(1, 3), F(2, 7)], T, k, 0)
        ok &= W2/b2 == (D-3)**2
    return ok
def c13(m):
    ("1987, eight: flat even sky, field lines on two outside ways, no constant, no wall; the field is at every "
     "place, thins out")
    D, k, C = 8, F(1), F(3); p = D-3
    # ds2 = r^2(-dt2 + dx_(6-1)) + dr2/f + f dphi2, f = C(r^-p - r^-2p), F = q dr dphi / r^(D-2)
    q2 = C*(D-2)*(D-3)/(2*k) *2/2
    f = lambda r: C*(pw(r, -p) - pw(r, -2*p))
    met = lambda X: diag([-1*X[6]*X[6]] + [X[6]*X[6]]*5 + [inv(f(X[6])), f(X[6])])
    def T(g, gi, X):
        e = q2*X[6].v**(-2*(D-2))*(1 if not m else 2)
        return [[(e if i > 5 else -e)*g[i][j] for j in range(D)] for i in range(D)]
    return law_holds(met, [0]*6 + [F(4, 3), 0], T, k, 0)
def c14(m):
    "charged dust in eight, spread along our sky: rests in his law, weighs along our sky, its pull goes off outside"
    D, k = 8, F(1); n = 7; e1 = 5
    # H of the four outside ways, H = h^5 so that all powers are whole: g_tt = -h^-10, rulers h^2
    h = lambda X: 1 + F(1, 3)*pw(1 + X[4]*X[4] + X[5]*X[5] + X[6]*X[6] + X[7]*X[7], -1)
    met = lambda X: diag([-1*pw(h(X), -10)] + [pw(h(X), 2)]*7)
    x = [0, 0, 0, 0, F(1, 2), F(1, 3), F(-1, 5), F(2, 3)]
    g, gi, R, X, G = ricci(met, x); H = pw(h(X), 5); al = F(n-1, n-2)       # A_t = sqrt(al/k)/H
    iH = inv(H); E = [iH.g[i] for i in range(8)]                              # F_it
    c2 = al/k
    def FF(i, j):                                                          # F_iP F_j^P
        s = gi[0][0]*E[i]*E[j]
        if i == j == 0: s = sum(gi[a][a]*E[a]**2 for a in range(8))
        elif i == 0 or j == 0: s = 0
        return c2*s
    F2 = sum(gi[a][a]*FF(a, a) for a in range(8)); Tm = [[FF(i, j) - g[i][j]*F2/4 for j in range(8)] for i in range(8)]
    tr = up(gi, Tm); S = [[(R[i][j] - k*(Tm[i][j] - g[i][j]*tr/6)) for j in range(8)] for i in range(8)]
    # what is left must be dust: k rho (u u + g/6)
    kr = S[1][1]/g[1][1]*6; ok = kr > 0 and all(S[i][j] == kr*((g[0][0]**2/(-g[0][0]) if i == j == 0 else 0) + g[i][j]/6)
                                                for i in range(8) for j in range(8))
    along = R[0][0]/(-g[0][0]) + R[1][1]/g[1][1]
    return ok and along >= kr and (kr != 0 if not m else kr == 0)
def c15(m):
    ("Goedel's whole in eight: matter evenly in a flat sky, a clock by which nothing changes; it turns, and the "
     "turning pays")
    k, rho = F(1), F(1)
    def met(X):
        M = [[0]*8 for _ in range(8)]; u = X[4]
        M[0][0] = con(-1, 8); M[0][5] = M[5][0] = -1*u; M[5][5] = F(-1, 2)*u*u; M[4][4] = pw(u, -2)
        for i in (1, 2, 3, 6, 7): M[i][i] = con(1, 8)
        return M
    T = lambda g, gi, X: [[rho*g[0][i]*g[0][j] for j in range(8)] for i in range(8)]
    x = [0, 1, 2, 3, F(5, 3), 2, 1, 1]; ok = law_holds(met, x, T, k, F(-1, 2))
    g, gi, R, X, G = ricci(met, x); f12 = F(1)                              # B = u dy, dB = du dy
    h_yy = g[5][5] - g[0][5]**2/g[0][0]; ff = 2*f12**2/(g[4][4]*h_yy)      # F_ij F^ij on room
    return ok and k*rho == ff/4*(1 if not m else 2)

# ---------- 3. the sum with turning, any clock, ruler, turn --------------------------------------------------------
def c16(m):
    ("own sum: k(weight + push along our sky) = turning^2/4 + slope of (clock ruler^3 d ln(clock/ruler)), any "
     "shape, exact")
    n = 7; r = random.Random(3); q = lambda: F(r.randint(1, 5), r.randint(6, 11))
    c = [q() for _ in range(12)]
    N = lambda X: 1 + c[0]*X[4] + c[1]*X[5]*X[5]; A = lambda X: 2 + c[2]*X[5] + c[3]*X[4]*X[5]; Bz = lambda X: 1 + c[
        4]*X[4]*X[4]
    b4 = lambda X: c[5]*X[5]*X[5] + c[6]*X[4]; b5 = lambda X: c[7]*X[4]*X[4]*X[5]       # turn one-form
    def met(X):
        M = [[0]*6 for _ in range(6)]; n2 = N(X)*N(X)
        M[0][0] = -1*n2; M[0][4] = M[4][0] = -1*n2*b4(X); M[0][5] = M[5][0] = -1*n2*b5(X)
        M[4][4] = Bz(X)*Bz(X) - n2*b4(X)*b4(X); M[5][5] = con(1,
            6) - n2*b5(X)*b5(X); M[4][5] = M[5][4] = -1*n2*b4(X)*b5(X)
        for i in (1, 2, 3): M[i][i] = A(X)*A(X)
        return M
    x = [0, 0, 0, 0, F(1, 2), F(1, 3)]; g, gi, R, X, G = ricci(met, x)
    n_, a_, z_ = N(X), A(X), Bz(X); lhs = R[0][0]/n_.v**2 + R[1][1]/a_.v**2
    w = [n_.g[i]/n_.v - a_.g[i]/a_.v for i in range(6)]                    # slope of ln(clock/ruler)
    def dw(i): return n_.h[i][i]/n_.v - (n_.g[i]/n_.v)**2 - a_.h[i][i]/a_.v + (a_.g[i]/a_.v)**2
    # room of two outside ways: B^2 dX4^2 + dX5^2
    lw = lambda i: n_.g[i]/n_.v + 3*a_.g[i]/a_.v
    div = (dw(4) + (lw(4) - z_.g[4]/z_.v)*w[4])/z_.v**2 + dw(5) + (lw(5) + z_.g[5]/z_.v)*w[5]
    f = b5(X).g[4] - b4(X).g[5]; turn = n_.v**2*2*f*f/z_.v**2
    return lhs == div + turn/4*(1 if not m else 0)

# ---------- 4. the bulk's sums ------------------------------------------------------------------------------------
def c17(m):
    ("one depth, moment of rest: u = ruler^(n/2) tears at (l/n) ln(1 + 2 push/matter) (exact for any amount; the "
     "page drops 1)")
    ok = True
    for n, d in ((4, .3), (7, .05), (4, 2.)):
        q = n/2.; y = [1., -q*(1+d)]; t = 0.; h = 2e-4
        while y[0] > 0: y = rk(lambda s, z: [z[1], q*q*z[0]], y, t, h); t += h
        ok &= near(t, math.log((1 if not m else 0) + 2/d)/n, 3e-3)
    return ok
def c18(m):
    ("whatever more lies down the depth, weight not below nought, the tear comes no later; only a sheet below "
     "nought saves it")
    rnd = random.Random(2); n, d = 4, .1; q = 2.; lim = math.log(1+2/d)/n; ok = True
    for tr in range(6):
        ys, s = rnd.uniform(.1, .6), rnd.uniform(0, 1.5)*(1 if not m else -6); e = rnd.uniform(0, 1)
        y = [1., -q*(1+d)]; t = 0.; h = 5e-4; done = False
        while y[0] > 0 and t < 5:
            y = rk(lambda r, z: [z[1], (q*q - e*(r > .3))*z[0]], y, t, h); t += h
            if t > ys and not done: y[1] -= s*y[0]; done = True
        ok &= t <= lim + 2*h
    return ok
def c19(m):
    "bare shape with our plane and three walls, W = 1 + y/l + (z1+z2+z3)/a, exact in eight; G4 = 15 G8/(2 a^3 l)"
    l, a = F(2), F(3); kk = 1/l**2 + 3/a**2
    met = lambda X: diag([e*pw(1 + X[4]/l + (X[5]+X[6]+X[7])/a, -2) for e in (-1, 1, 1, 1, 1, 1, 1, 1)])
    g, gi, R, X, G = ricci(met, [0, 0, 0, 0, F(1, 2), F(1, 3), F(2, 3), 1])
    ok = all(R[i][j] == -7*kk*g[i][j] for i in range(8) for j in range(8))
    # sum over the four outside ways, both sides of each: 16 * int W^-6 = 16 l a^3/(5*4*3*2)
    I = 16*l*a**3/(5*4*3*(2 if not m else 1)); return ok and 1/I == F(15, 2)/(a**3*l)
def c20(m):
    ("sum clock x extra weight = 0: own road. The sum clock x (bend - bare energy) is flat (first order nought) "
     "under ANY small")
    "change of sky ruler, depth ruler: checked spot by spot in the bulk and at each sheet (exact)"
    l, a = F(2), F(3); inv_ = [1/l, 1/a, 1/a, 1/a]; X = [F(1, 2), F(1, 3), F(2, 3), F(1)]
    q = 4                                                                  # outside ways
    # S = sum e^(n+3A+2B)[ |d(n+3A)|^2 - |dn|^2 - 3|dA|^2 + 6 dB.d(n+3A) + 6|dB|^2 ] - 2 L e^(n+3A+4B) - sheets
    # at n = A = B = -ln W; dn = -W_i/W, slope of slopes +W_i W_i/W^2
    def bulk(W, at):
        kk = sum(v*v for v in inv_); L = -21*kk; g2 = kk/W**2              # |d ln W|^2
        # weight e^(6u), u = -ln W, every field slope = du; |du|^2 = g2, lap u = g2
        lap = g2; div = lambda co: co*(lap + 6*g2)                         # div(e^{6u} co du)/e^{6u}
        T = (16 - 1 - 3 + 24 + 6)*g2
        # A: dT/dA = 3T ; dT/d(dA) = 2*4*3 du - 6 du + 18 du
        EA = 3*T - div(24 - 6 + 18) - 2*L*3/W**2
        # B: dT/dB = (q-2) T ; dT/d(dB) = 6*4 du + 12 du
        EB = 2*T - div(24 + 12) - 2*L*4/W**2
        return EA, EB
    ok = all(bulk(1 + sum(p*v for p, v in zip(X, inv_))*s, 0) == (0, 0) for s in (1, 2))
    # at a sheet with outward slope v: -2*(field push at 0+) = 2 k sigma d(e^(n+3A+3B)); 2 k sigma = 24 v  (k s = 12 v
    # = 2(n-1) v)
    for v in inv_:
        ks = (12 if not m else 11)*v
        ok &= -2*(24 - 6 + 18)*(-v) == 2*ks*3 and -2*(24 + 12)*(-v) == 2*ks*3
    return ok
def c21(m):
    "with pace: 6 H^2 sum W^-6 = 2 k8 rho, so H^2 = k4 rho/3 with k4 = 15 k8/(2 a^3 l): our sky's own growth law"
    l, a, k8, rho = F(2), F(3), F(5), F(1, 7); I = 2*l*a**3/15; k4 = k8/I
    H2 = 2*k8*rho/((6 if not m else 9)*I); return H2 == k4*rho/3
def c22(m):
    "in five for any amount: H^2 = k4 rho(1 + rho/2s)/3 + M/r^4; rest needs M below nought (the tear); amounts for ours"
    k4 = 8*PI*6.6743e-11/2.99792458e8**4; rho = .315*8.533e-10*(67.4/67.74)**0*0.9995
    out = []
    for l in (6.5e-10, 9.8e-6):
        s = 6/(k4*l*l); d = rho/s; M = -k4*rho*(1+rho/(2*s))/3; out.append((d, math.log(1+2/d)/4, M < 0))
    return near(out[0][0], 4e-72, .1) and near(out[1][0], 9e-64,
        .1) and round(out[0][1]) == 41 and round(out[1][1]) in ((36, 37) if not m else (40,)) and out[0][2]

# ---------- 5. flat rooms with lumps and waves --------------------------------------------------------------------
def c23(m):
    ("a wave alone in a flat room at rest: bend = -2 (slope)^2, never above nought; so rings can't hold even one "
     "wave at rest")
    met = lambda X: diag([con(-1, 4), pw(1 + F(1, 3)*X[3] + X[3]*X[3], 2), pw(1 + F(1, 3)*X[3] + X[3]*X[3], -2),
        con(1, 4)])
    ok = True
    for z in (F(1, 5), F(-1, 7), F(2, 3)):
        g, gi, R, X, G = ricci(met, [0, 0, 0, z]); b = 1 + z/3 + z*z; s = (F(1, 3) + 2*z)/b
        ok &= up(gi, R) == -2*s*s*(1 if not m else -1)
    return ok
def c24(m):
    ("lumps stretched all ways alike, 3 and 7 ways: ruler^((n+2)/2) x bend is a pure slope of slopes, so it sums "
     "to nought")
    ok = True
    for n in (3, 7):
        # ruler^(n-2) = p^2: take p = v^(n-2), ruler = v^2
        v = lambda X: 1 + sum((F(1, i+3)*X[i]*X[i] for i in range(1, n+1)), con(0, n+1)) + F(1, 4)*X[1]*X[2]
        met = lambda X: diag([con(-1, n+1)] + [pw(v(X), 4)]*n)
        x = [0] + [F(1, i+2) for i in range(n)]; g, gi, R, X, G = ricci(met, x); bend = up(gi, R)
        p = pw(v(X), n-2); lap = sum(p.h[i][i] for i in range(1, n+1))
        ok &= v(X).v**(n+2)*bend == -F(4*(n-1), n-2)*lap*(1 if not m else 2)
    return ok
def c25(m):
    "even in all but one way: room ends within pi sqrt(2(n-1)/(n k e)); run for n = 3, 7"
    ok = True
    for n in (3, 7):
        ke = .8; w2 = n*ke/(2*(n-1)); y = [1e-9, 1.]; t = 0.; h = 1e-3
        while y[0] > 0: y = rk(lambda s, z: [z[1], -w2*z[0]], y, t, h); t += h
        ok &= near(t, PI*math.sqrt(2*(n-1)/(n*ke))*(1 if not m else .5), 2e-3)
    return ok

# ---------- 6. ours as measured; the edge ------------------------------------------------------------------------
def c26(m):
    "bend asked for rest at any size: least of Om/x + OL x^2 = 0.77; 257 and 8.1 times; for ever 0.47, 158; 1.00 now"
    Om, OL = .315, .685; v = min(Om/x + OL*x*x for x in [i/1e4 for i in range(1000,
        30000)]); k = .0030 if not m else .0037
    return near(v, .7713, 1e-3) and round(v/k) == 257 and near(v/.095, 8.1, .01) and round(1.5*Om/k) in (157, 158)
def c27(m):
    "round by the most allowed, constant gone: turns after 4.4e13 years"
    t = PI/2*.315/.003**(1.5 if not m else 1)*14.51e9; return near(t, 4.4e13, .02)
def c28(m):
    "even change of the round room: rate^2 = (n-2+nw)/a^2, own run of the law; walls (w=-(n-1)/n) swing at 1/a; any n"
    ok = True
    for n, w in ((3, 0.), (3, 1/3), (7, 0.), (7, 1/7), (3, -2/3), (7, -6/7)):
        k = 1.; rho = (n-1)/(1+w); L = k*(n-2+n*w)*rho/2                   # a0 = 1
        acc = lambda a: a*(-(n-2+n*w)*k*rho*a**(-n*(1+w)) + 2*L)/(n*(n-1))
        e = 1e-5; r2 = (acc(1+e) - acc(1-e))/(2*e); ok &= near(r2, (n-2+n*w)*(1 if not m else 1.1), 1e-4)
        if w < 0: ok &= near(r2, -1 if not m else 1, 1e-4)
    return ok
def c29(m):
    "e-fold 2.1e10 yr, doubling 1.5e10, least swing 2.6e-62, some 141 steps, 3e12 yr; in no state over 6e12"
    a = 14.51e9/math.sqrt(1.5*.315); met_ = a*9.4607e15; d = 1.616255e-35/(met_*math.sqrt(3*PI)); st = math.log(1/d)
    return near(a, 2.11e10, .01) and near(a*math.log(2), 1.46e10, .01) and near(d, 2.6e-62,
        .02) and 141 <= st*(1 if not m else 2) <= 143 and near(st*a, 3e12, .02)
def c30(m):
    "dark energy over matter: rest asks 1/2, ours 2.17; dust round room, 638-like net: constant's share"
    n = 3; need = (n-2)/2; return need == .5 and near(.685/.315, 2.17 if not m else 1, .01)
def c31(m):
    "a flat even sky with a constant BELOW nought may have one moment of rest though it holds matter, but never lies so"
    rho, L = 1., -1.; H2 = lambda a: (rho*a**-3 + L)/3; dH = -rho/2
    return abs(H2(1.)) < 1e-12 and (dH < 0 if not m else dH > 0)
def c32(m):
    ("the wound shape after a shake: sky t^p, ball t^q, 3p+4q = 1, 3p^2+4q^2 = 1 obeys his law with the same "
     "field: it drifts")
    "as a power of time; no e-fold, no knife's edge, no swing back"
    q = (4 + math.sqrt(72*(1 if not m else .5)))/28; p = (1 - 4*q)/3; a2 = 2.
    def tp(X, e):                                               # t^e at t = 1, as a jet
        j = con(1,
            8); j.v = 1.; j.g = [0.]*8; j.h = [[0.]*8 for _ in range(8)]; j.g[0] = e; j.h[0][0] = e*(e-1); return j
    met = lambda X: diag([con(-1, 8)] + [tp(X, 2*p)]*3 + [ball(X, range(4, 8), F(2))*tp(X, 2*q)]*4)
    g, gi, R, X, G = ricci(met, [1, 0, 0, 0, F(1, 3), F(-1, 2), F(2, 5), F(1, 7)])
    want = [[(3*g[i][j]/a2 if i > 3 else 0) for j in range(8)] for i in range(8)]       # k f^2 = 3, field unmoved
    return max(abs(float(R[i][j] - want[i][j])) for i in range(8) for j in range(8)) < 1e-9
def c33(m):
    ("neither our sky's ruler changes nor anything turns, and yet matter fills the sky: what weighs here runs as "
     "light in the")
    ("outside ways (686), and those grow as t^(2/5); his law exact in eight. So 'the sky grows or shrinks, or the "
     "whole turns' leaves one out")
    e = .8 if not m else 1.                                       # ruler squared t^e of the four outside ways
    def tp(X):
        j = con(1,
            8); j.v = 1.; j.g = [0.]*8; j.h = [[0.]*8 for _ in range(8)]; j.g[0] = e; j.h[0][0] = e*(e-1); return j
    met = lambda X: diag([con(-1, 8)] + [con(1, 8)]*3 + [tp(X)]*4)
    g, gi, R, X, G = ricci(met, [1] + [0]*7); rho = float(R[0][0])   # k T_AB = R_AB if weight = summed pushes
    want = [rho, 0, 0, 0] + [rho/4]*4
    return rho > 0 and max(abs(float(R[i][j]) - (want[i] if i == j else 0)) for i in range(8) for j in range(8)) < 1e-9
def words():
    """the word changes: every old one is gone from its page, or stands once"""
    here = os.path.dirname(os.path.abspath(__file__)); bad = n = 0
    for line in open(os.path.join(here, "..", "CHECK-REST-921.md"), encoding="utf-8"):
        m = re.match(r"\| (?:\*\*In )?`([^`]+)`(?::\*\*)?[^|]* \| (.*) \|$", line.rstrip("\n"))
        if not m or not os.path.exists(os.path.join(here, "..", m[1])): continue
        text = " ".join(open(os.path.join(here, "..", m[1]), encoding="utf-8").read().split())
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", m[2]):
            old = " ".join(old.replace("¦", "|").replace("⏎", " ").split()); n += 1
            if text.count(old) > 1: bad += 1; print("  ", m[1], text.count(old), "times:", old[:90])
    print("%d changes, %d bad" % (n, bad)); return 1 if bad else 0


def lean():
    import subprocess, os, tempfile
    here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 'CheckRest921.lean')).read()
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'a.lean'); open(p, 'w').write(t)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True,
                text=True); return r.returncode == 0 and 'sorry' not in r.stdout
    broken = [('(pull : 0 < c)', '(pull : 0 ≤ c)'), ('(runs : 0 < clock)', '(runs : 0 ≤ clock)'), ('(2 * s - m * s)',
        '(s - m * s)'),
              ('⟨4, -20, 0,', '⟨4, -19, 0,'), ('(e : ∀ x, 0 ≤ energy x)', '(e : ∀ x, -1 ≤ energy x)'),
              ('(more : ∀ k, 0 ≤ d k)', '(more : ∀ k, -1 ≤ d k)'), ('(ring : ∀ x, before x x)', '(ring : ∀ x y, '
                  'before x y → before y x)'),
              ('(b : 0 < w2)', '(b : 0 ≤ w2)'), ('(hq : 0 ≤ q)', '(hq : -1 ≤ q)')]
    ok = run(src); print('lean file', 'stands' if ok else 'FAILS')
    for a, b in broken:
        assert src.count(a) == 1, a
        r = run(src.replace(a, b)); print('broken copy', repr(b), 'NOT refused' if r else 'refused'); ok &= not r
    return ok
CH = [(k, v) for k, v in sorted(globals().items()) if k[0] == 'c' and k[1:].isdigit()]
def main():
    a = sys.argv[1:]
    if '--lean' in a: sys.exit(not lean())
    if '--words' in a: sys.exit(not words())
    t0 = time.time(); bad = 0
    for k, f in CH:
        if '--mutants' in a:
            try: r = f(1)
            except Exception as e: r = True; print(k, "raised", e)
            good = not r; word = 'caught' if good else 'NOT CAUGHT'
        else: good = bool(f(0)); word = 'ok' if good else 'FAILS'
        bad += not good; print(k, word, (f.__doc__ or '')[:112])
    print(len(CH), 'mutants' if '--mutants' in a else 'checks', 'bad:', bad,
        'time %.1f s' % (time.time()-t0)); sys.exit(bool(bad))
if __name__ == '__main__': main()
