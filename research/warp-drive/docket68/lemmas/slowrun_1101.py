"""slowrun_1101: a field on the plane brought up over N beats, with a round hole of five directions on the plane, clock on (item 1101)
Own code. Units r = c = mu0 = 1 (beat = r/c), 8 pi G5 = 1 in the shape sums, so "1" = 16 pi G5 (B^2/2mu0) r/c^4.
  slowrun_1101.py --selftest [names]   --mutants [names]   --run A1|A2|A3|B1|B2|B3|B4|C   --tsv
s01 Einstein -> one wave law with the field as source (exact)   s02 the field's stress, part by part, is conserved
s03 still shape, all parts   s04 edge amplitude by frequency, against print   s05 clock against frequency   s06 the wall rule in joules
s07 energy ledger of a box round the hole   s08 the stretch in time, two codes   s09 each strip of the edge: room = what ran in
s10 the shear's own part   s11 the field's pull on a hole pushed off the plane   s12 the push-off in time   s13 uneven fields"""
import os, sys, json, math as m, time
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(_v, '1')
sys.dont_write_bytecode = True
import numpy as np
from math import factorial, pi
from scipy.linalg import expm
from scipy.integrate import solve_ivp, simpson
from scipy.interpolate import CubicSpline
from scipy.special import lambertw, eval_gegenbauer, eval_legendre
HERE = os.path.dirname(os.path.abspath(__file__)); STORE = os.path.join(HERE, 'store')
K0 = dict(extra=1., lam=0., wall=1., steps=1, mix=1., pi=-1, xd=1., Y=1., shear=1., tide=1., push=1., dtr=1, box=1., drag=1.)
K = dict(K0)
near = lambda a, b, t=.01: abs(a/b-1) <= t
GL = lambda n: np.polynomial.legendre.leggauss(n)
# ------------------------------------------------------------------ 1. shapes of the switching-on, s(x), 0 to 1
GX, GW = GL(160); GX = (GX+1)/2; GW = GW/2
def bump(y): return np.where((y > 2e-3) & (y < 1-2e-3), np.exp(-1/np.clip(y*(1-y), 1e-3, None)), 0.)
BN = (GW*bump(GX)).sum()
SH = dict(kink=lambda x: np.ones_like(x), smooth=lambda x: 6*x*(1-x), very=lambda x: bump(x)/BN)      # s'(x)
S1 = {k: (GW*q(GX)**2).sum() for k, q in SH.items()}                                                    # int s'^2 dx
def Sj(shape, x, j):
    """j-fold integral of s from 0"""
    x = np.atleast_1d(np.asarray(x, float)); up = np.clip(x, 0, 1); y = up[:, None]*GX[None, :]
    return np.where(x > 0, (np.clip(x[:, None]-y, 0, None)**j/factorial(j)*SH[shape](y)*GW[None, :]).sum(1)*up, 0.)
# ------------------------------------------------------------------ 2. light on the plane: A_phi = a(v,r) sin(th) d_th P_l
def ck(l, kmax, p):
    """incoming wave sum_k g_k(v) r^-k; g_k = sum_m c[k][m] x (m-fold integral of g_0), from 2 a_vr + (f a_r)_r = l(l+1) a/r^2"""
    lam = l*(l+1); c = [{0: 1.}]
    for k in range(1, kmax+1):
        d = {}
        for n, x in c[k-1].items(): d[n+1] = d.get(n+1, 0)+((k-1)*k-lam)*x/(2*k)
        if k-1-p >= 0:
            for n, x in c[k-1-p].items(): d[n+1 if K['steps'] else n+1+p] = d.get(n+1, 0)-(k-1-p)*k*x/(2*k)
        c.append({n: x for n, x in d.items() if x})
    return c
odd = lambda l: float(np.prod(np.arange(1, 2*l+2, 2)))                                                  # (2l+1)!!
def incident(shape, l, N, r0, v, r, p=2, kmax=8):
    """waves from far off that without a hole make a = s((v-r0)/N) r^(l+1) round the middle; a and da/dv"""
    x = (v-r0)/N; A = At = 0.; q = odd(l)/2
    for k, d in enumerate(ck(l, kmax, p)):
        for n, c in d.items():
            j = l+1+n; A = A+c*N**j*Sj(shape, x, j)/r**k; At = At+c*N**(j-1)*Sj(shape, x, j-1)/r**k
    return q*A, q*At
def still(l, r, p=2):
    """the still field round the hole that goes as r^(l+1) far off, and its slope (five directions: p = 2, a polynomial in 1/r^2)"""
    r = np.asarray(r, float)
    if p == 1: assert l == 1; return r**2, 2*r
    al, ga = -(l+1)/2, .5-l; be = ga-al; c = [1.]; n = 0
    while True:
        t = c[-1]*(al+n)*(be+n)/((ga+n)*(n+1)); n += 1
        if t == 0: break
        c.append(t)
    if l == 1: c[1] *= K['extra']
    return sum(q*r**(l+1-2*i) for i, q in enumerate(c)), sum(q*(l+1-2*i)*r**(l-2*i) for i, q in enumerate(c))
def grid(h, w, rin, R):
    """steps h r w/(r+w): fine at the edge, as wide as h w far off"""
    F = lambda q: np.log(q)+q/w
    x0 = F(rin); x = x0+h*np.arange(int(np.ceil((F(R)-x0)/h))+1); r = w*np.real(lambertw(np.exp(np.minimum(x, 600))/w))
    rx = r*w/(r+w); return r, rx, rx*(w/(r+w))**2
def slopes(r, rx, rxx, h, sig=.1):
    """fourth-order differences d/dr, d2/dr2 and a little sixth-order smoothing"""
    n = len(r); D1, D2, S = np.zeros((3, n, n))
    def w(off, d): V = np.array([[o**i/factorial(i) for o in off] for i in range(len(off))], float); b = np.zeros(len(off)); b[d] = 1; return np.linalg.solve(V, b)
    for i in range(n):
        o1 = np.arange(-2, 3) if 2 <= i < n-2 else np.arange(5)+(0 if i < 2 else n-5)-i
        o2 = np.arange(-2, 3) if 2 <= i < n-2 else np.arange(6)+(0 if i < 2 else n-6)-i
        D1[i, i+o1] = w(o1, 1)/h; D2[i, i+o2] = w(o2, 2)/h**2
        if 3 <= i < n-3: S[i, i-3:i+4] = np.array([1, -6, 15, -20, 15, -6, 1])*sig/64/h
    return D1/rx[:, None], D2/rx[:, None]**2-(rxx/rx**3)[:, None]*D1, S/rx[:, None]
def waves(r, Dr, Drr, S, p, W, s, q=0., ds=None):
    """step matrix for [u, u_t], Psi = s(r) u, of 2 Psi_vr + (f Psi_r)_r + (q/r)(Psi_v + f Psi_r) - W Psi = Q with the slices t = v - r"""
    n = len(r); H = r**-float(p); Hp = -p*H/r; f = 1-H; den = 1/(1+H); g, dg, ddg = s; e = dg/g
    A21 = f[:, None]*Drr+(2*f*e-Hp+q/r*f)[:, None]*Dr+np.diag(f*ddg/g-Hp*e+q/r*f*e-W)
    A22 = 2*K['mix']*H[:, None]*(Dr+np.diag(e))+np.diag(Hp+q/r*H)
    A = np.block([[S, np.eye(n)], [den[:, None]*A21, den[:, None]*A22+S]]); A[2*n-1] = 0; return A, den
def soft(r, p, c=4.): q = r*r+c; return q**(p/2), p*r*q**(p/2-1), p*q**(p/2-1)+p*(p-2)*r*r*q**(p/2-2)      # as r^p far off, flat inside: keeps the steps steady
def light_matrix(l, r, Dr, Drr, S, p):
    if l > 1: s = soft(r, l+1.); return waves(r, Dr, Drr, S, p, l*(l+1)/r**2, s)[0], s[0], s[1]
    g, dg = still(l, r, p); lam = l*(l+1)+K['lam']; H = r**-float(p); f = 1-H
    # the still field solves its own law, so f g'' + f' g' - l(l+1) g/r^2 = 0 is put in exactly
    n = len(r); Hp = -p*H/r; den = 1/(1+H); e = dg/g
    res = 0. if K['extra'] == 1. or l > 1 or p == 1 else (f*2+(-Hp)*dg-2*g/r**2)/g
    A21 = f[:, None]*Drr+(2*f*e-Hp)[:, None]*Dr+np.diag(res-(lam-l*(l+1))/r**2)
    A22 = 2*K['mix']*H[:, None]*(Dr+np.diag(e))+np.diag(Hp)
    A = np.block([[S, np.eye(n)], [den[:, None]*A21, den[:, None]*A22+S]]); A[2*n-1] = 0; return A, g, dg
def at_edge(r):
    i0 = int(np.argmin(abs(r-1))); idx = np.arange(i0-3, i0+4); idx = idx-min(0, idx[0])
    return idx, np.array([np.prod([(1-r[j])/(r[i]-r[j]) for j in idx if j != i]) for i in idx])
def clock(N, shapes, l=1, h=.05, r0=10., hold=None, p=2, rin=.9, keep=False, offafter=None):
    """light with the clock on. Gives v at the edge, a and da/dv there (flat middle: s r^(l+1)); exact step in time"""
    hold = max(20., .5*N) if hold is None else hold
    last = N if offafter is None else 2*N+offafter; T = r0+last+hold; w = max(3., .5*N)
    r, rx, rxx = grid(h, w, rin, 1.4*T+20); Dr, Drr, S = slopes(r, rx, rxx, h); n = len(r); A, g, dg = light_matrix(l, r, Dr, Drr, S, p)
    nt = int(np.clip(T/max(.1, min(N, 50)/100.), 400, 4000)); dt = T/nt; P = expm(A*dt); U = []
    for sh in shapes:
        a, at = incident(sh, l, N, r0, r, r, p)
        if offafter is not None: b, bt = incident(sh, l, N, r0+N+offafter, r, r, p); a, at = a-b, at-bt
        U.append(np.concatenate([a/g, at/g]))
    U = np.array(U).T; idx, L = at_edge(r); g1 = float(still(l, 1., p)[0]) if l == 1 else 5.**((l+1)/2); out = np.zeros((nt+1, 2, len(shapes))); film = []
    for k in range(nt+1):
        out[k] = L@U[idx]*g1, L@U[n+idx]*g1
        if keep: film.append(U[:, 0].copy())
        if k < nt: U = P@U
    t = dt*np.arange(nt+1); ex = dict(r=r, g=g, dg=dg, Dr=Dr, film=np.array(film), t=t, n=n); return t+1, out, ex
# ------------------------------------------------------------------ 3. the same by frequency
def edge_amp(l, w, p=2, rtol=1e-11):
    """a at the edge over the flat middle's a/r^(l+1), for waves e^{-iwv}: series at the edge, outward integration, matched far off"""
    lam = l*(l+1)+K['lam']; sq = lambda n: np.array([m.comb(n, i) for i in range(n+1)], float); M = 40; b = np.zeros(M+1, complex); b[0] = 1
    A = sq(p+2).astype(complex); A[:3] -= sq(2); B = -2j*w*sq(p+2); B[:2] += p*sq(1); C = -lam*sq(p).astype(complex)
    for n in range(M):
        s = sum(A[i]*(n+2-i)*(n+1-i)*b[n+2-i] for i in range(2, len(A)) if n+2-i >= 0)
        s += sum(B[i]*(n+1-i)*b[n+1-i] for i in range(1, len(B)) if n+1-i >= 0)+sum(C[i]*b[n-i] for i in range(len(C)) if n-i >= 0)
        b[n+1] = -s/(A[1]*(n+1)*n+B[0]*(n+1))
    y = .05*min(1, 3/max(w, 1)); ys = y**np.arange(M+1); Y0 = [(b*ys).sum(), (b[1:]*np.arange(1, M+1)*ys[:-1]).sum()]; R = max(60/w**.5, 40/w, 40.)
    so = solve_ivp(lambda r, Y: [Y[1], (lam/r**2*Y[0]+(2j*w-p*r**(-p-1))*Y[1])/(1-r**-float(p))], (1+y, R), Y0, method='DOP853', rtol=rtol, atol=1e-30)
    a, da = so.y[:, -1]; c = [1.+0j]
    for k in range(1, 60): c.append((((k-1)*k-l*(l+1))*c[k-1]-((k-1-p)*k*c[k-1-p] if k-1-p >= 0 else 0))/(2*k)/(-1j*w))
    kk = np.arange(60)
    with np.errstate(all='ignore'): t = np.nan_to_num(np.array(c)*R**-kk.astype(float), nan=1e300, posinf=1e300, neginf=1e300)
    n = max(1, int(np.argmin(np.where(t == 0, 1e300, abs(t)))))
    I, dI = t[:n].sum(), (-kk*t/R)[:n].sum(); O = np.conj(I); dO = np.conj(dI)+2j*w/(1-R**-float(p))*O
    return odd(l)/2/((a*dO-da*O)/(I*dO-dI*O)*(-1j*w)**(l+1))
_T = {}
def through(p=2):
    """|edge|^2 over its still value, 4 in five directions (twice the lines) and 1 in four; spline in the frequency"""
    key = (p, K['lam'])
    if key not in _T:
        w = np.concatenate([np.geomspace(1e-5, .1, 50), np.linspace(.1, 4, 130)[1:]]); T = np.abs([edge_amp(1, x, p) for x in w])**2/(4 if p == 2 else 1)
        cs = CubicSpline(np.log(w), T); top = 9/4/(4 if p == 2 else 1)
        _T[key] = (lambda x: np.where(x > 4, top/np.maximum(x, 1e-9)**4, cs(np.log(np.clip(x, 1e-5, 4)))), w, T)
    return _T[key]
GX4, GW4 = GL(400); GX4 = (GX4+1)/2; GW4 = GW4/2
def power(shape, k): return np.sinc(k/2/pi)**2 if shape == 'kink' else np.abs(np.exp(1j*np.outer(k, GX4))@(SH[shape](GX4)*GW4))**2
def taken(shape, N, p=2, gap=None):
    """J = int (da/dv)^2 dv at the edge over B^2; the wall rule says S1/N (x 1/4 in four directions). gap: and off again, gap N later"""
    Q = through(p)[0]; E = max(600, 12*N) if shape == 'kink' else 600; n = int(E/2); ed = np.linspace(0, E, n+1); g, gw = GL(12); d = ed[1]
    k = (ed[:-1, None]+d*(g+1)/2).ravel(); W = np.tile(gw*d/2, n); P = power(shape, k)*(4*np.sin(k*(1+gap)/2)**2 if gap is not None else 1.)
    tail = -2/E/pi/N*(1 if gap is None else 2) if shape == 'kink' else 0.; I = (P*(Q(k/N)-1)*W).sum()/pi/N+tail
    return I+S1[shape]/N*(1 if gap is None else 2)
def at_once(p=2): w = np.linspace(1e-4, 4, 4001); return (simpson(through(p)[0](w), x=w)+9/16/3/4**3)/pi
# ------------------------------------------------------------------ 4. parts of the three-sphere that are even through the plane
PS, PW = GL(200); PS = (PS+1)*pi/2; PW = PW*pi/2; MU, MW = GL(30); MW = 2*pi*MW; SN = 1-MU**2; I2 = lambda x: (MW*x).sum()
def harm(L, l2):
    """slope kind. Value on the plane, norm, means over four great circles: (lines, across), (across, across), (across, off), (lines, off)"""
    if l2 == 0: Z = lambda q: eval_gegenbauer(L, 1, np.cos(q)); ang = 4*pi
    else: Z = lambda q: np.sin(q)**2*eval_gegenbauer(L-2, 3, np.cos(q)); ang = 4*pi/5
    s = float(Z(np.array([pi/2]))[0]); N = ang*(PW*np.sin(PS)**2*Z(PS)**2).sum(); off = (PW*Z(PS)).sum()/pi
    return s, N, (s*(1 if l2 == 0 else .25), s*(1 if l2 == 0 else -.5), off*(1 if l2 == 0 else -.5), off)
class Stress:
    """the field's push on the plane, a delta layer, put on the part (L, l2); A_phi = a sin^2 th"""
    def __init__(s, L, l2, r):
        s.L, s.r, s.f = L, r, 1-1/r**2; k2 = s.k2 = L*(L+2); b, s.N, s.c = harm(L, l2); S = b*eval_legendre(l2, MU)*np.ones_like(MU); q = b*(l2 == 2)
        s.sS, s.cS, s.xd = I2(SN*S), I2(MU**2*S), K['xd']*I2(-3*MU**2*SN*q)
        if k2: th, ph = -3*(2*MU**2-1)*q/k2+S/3, -3*MU**2*q/k2+S/3; s.a1, s.a2, s.b1 = I2(MU**2*(th+ph)), I2(SN*ph), I2(SN*(th+ph)); s.N2 = 2*(k2-3)/(3*k2)*s.N
    def parts(s, a, av, ar):
        """E_vv, E_vr, E_rr, E_v, E_r, P, Pi, trace and r^a d_a trace; av at fixed r, ar at fixed v"""
        r, f, N = s.r, s.f, s.N; q = 2*av*ar+f*ar**2; lag = q*s.sS/r**2+4*a**2*s.cS/r**4; d = r*N; k = max(s.k2, 1)
        return ((av**2*s.sS/r**2+f*lag/2)/d, (av*ar*s.sS/r**2-lag/2)/d, ar**2*s.sS/r**2/d, 2*a*av*s.xd/r**2/d/k, 2*a*ar*s.xd/r**2/d/k,
                (q*s.sS+8*a**2*s.cS/r**2-r**2*lag)/(3*r**2)/d, (4*a**2/r**2*s.a1+q*s.a2-(q*s.b1+4*a**2/r**2*s.a1)/2)/r**3/s.N2 if s.k2 else 0*r,
                -4*a**2*s.cS/(r**5*N), -4*s.cS/N*(2*a*(av+f*ar)/r**5-5*f*a**2/r**6))
    def source(s, a, av, ar):
        r, f = s.r, s.f; vv, vr, rr, ev, er, P, Pi, tr, dtr = s.parts(a, av, ar); c = law(s.k2, r)[0]
        return r**1.5*(c[0]*(vv+2*f*vr+f*f*rr)+c[1]*tr+c[2]*dtr+c[3]*(ev+f*er)+c[4]*P+c[5]*Pi)
def law(k2, r):
    """coefficients of the source (r^a r^b E_ab, trace, its slope, r^a E_a, P, Pi), the potential U, and of F (s01 proves all three)"""
    H = (k2-3)*r**2+6
    src = (-2*r**2*((k2-3)*r**2-18)/H**2, 2*(k2**2*r**4-9*k2*r**4+9*k2*r**2+18*r**4-117*r**2+90)/(3*H**2), -2*r**3/H*K['dtr'], 4*k2*r/H, 6*(r**2-1)/H, K['pi']*2*r**0/3)
    U = (4*k2**3*r**6-21*k2**2*r**6+9*k2**2*r**4+18*k2*r**6-162*k2*r**4+156*k2*r**2+27*r**6+405*r**4-504*r**2+324)/(4*r**4*H**2)
    back = ((2*k2**2*r**4-3*k2*r**4+9*k2*r**2-9*r**4-45*r**2+54)/(4*k2*r**2*H), 3*r/(2*k2), -3*r**4/(k2*H), 3*r**2*(r**2-1)/(k2*H)); return src, U, back
def vec(L):
    """turning kind, L odd: norm and its touch with T_(a th)"""
    C, C1 = (lambda x: eval_gegenbauer(L-2, 3, x)), (lambda x: 6*eval_gegenbauer(L-3, 4, x)); c, s = np.cos(PS), np.sin(PS); A = s*C(c); B = (3*s*s*c*C(c)-s**4*C1(c))/6; B0 = -C1(0.)/6
    return dict(N=(PW*s*s*(A*A+6*B*B/s**2)).sum()*4*pi/5, I=B0*I2(-3*MU**2*SN), m=L*(L+2)-3)
def ten(L):
    """third kind (no slope, no turning), L even: norm and its touch with the push along the plane"""
    C, C1, C2 = (lambda x: eval_gegenbauer(L-2, 3, x)), (lambda x: 6*eval_gegenbauer(L-3, 4, x) if L > 2 else 0*x), (lambda x: 48*eval_gegenbauer(L-4, 5, x) if L > 3 else 0*x); c, s = np.cos(PS), np.sin(PS); A = C(c); B = (3*s*c*A-s**3*C1(c))/6
    G = ((3*(c*c-s*s)*A-6*s*s*c*C1(c)+s**4*C2(c))/6+2*(3*c*c*A-s*s*c*C1(c))/6-A/2)/2; A0 = C(0.); G0 = (C2(0.)/6-A0)/2; P2 = (3*MU**2-1)/2
    th, ph = -A0/2*P2+G0*1.5*SN, -A0/2*P2-G0*1.5*SN
    return dict(N=(PW*(s*s*1.5*A*A+12*B*B+12*s*s*G*G)).sum()*4*pi/5, a1=I2(MU**2*(th+ph)), a2=I2(SN*ph), b1=I2(SN*(th+ph)))
def tau3(d, r, a, av, ar): q = 2*av*ar+(1-1/r**2)*ar**2; return (4*a**2/r**2*d['a1']+q*d['a2']-(q*d['b1']+4*a**2/r**2*d['a1'])/2)/(r**3*d['N'])
# ------------------------------------------------------------------ 5. the still shape
def cheb(n):
    x = np.cos(pi*np.arange(n+1)/n); c = np.hstack([2, np.ones(n-1), 2])*(-1.)**np.arange(n+1); X = np.tile(x, (n+1, 1)).T; dX = X-X.T
    D = np.outer(c, 1/c)/(dX+np.eye(n+1)); return 2*(D-np.diag(D.sum(1))), (x+1)/2
def still_part(L, l2, n=40):
    """Phi at the edge for a = (r^2+1)/2 (B = 1), y = 1/r in [0,1]; the edge's stretch is Phi/2"""
    D, y = cheb(n); yy = y.copy(); yy[-1] = 1e-6; r = 1/yy; a = (r*r+K['extra'])/2; b = Stress(L, l2, r).source(a, 0*r, r)/r**.5; U = law(L*(L+2), r)[1]*r**2
    th = -y[:, None]*D; I = np.eye(n+1); return np.linalg.solve((th+1.5*I)@((1-y*y)[:, None]*(th+2.5*I))-np.diag(U), b)[0]
def still_third(L, n=40):
    D, y = cheb(n); yy = y.copy(); yy[-1] = 1e-9; r = 1/yy; a = (r*r+K['extra'])/2; th = -y[:, None]*D; I = np.eye(n+1)
    return np.linalg.solve((th+3*I)@((1-y*y)[:, None]*(th+I))-L*(L+2)*I, -tau3(ten(L), r, a, 0*r, r)*r)
# ------------------------------------------------------------------ 6. the hole answers, clock on
def phis(Z):
    """phi_0 .. phi_3 of a matrix: exact steps with a source that is a parabola in time"""
    n = len(Z); s = max(0, int(np.ceil(np.log2(np.abs(Z).sum(1).max()/.5)))); Y = Z/2**s; T = np.eye(n); P = [T/factorial(q) for q in range(4)]
    for j in range(1, 13):
        T = T@Y; P = [P[q]+T/factorial(j+q) for q in range(4)]
    for _ in range(s): P = [P[0]@P[0]]+[(P[0]@P[q]+sum(P[j]/factorial(q-j) for j in range(1, q+1)))/2**q for q in range(1, 4)]
    return P
def answer(N, shape, modes, h=.06, r0=10., hold=None, rin=.9, nt=None, off=None):
    """modes: ('S', L, l2), ('V', L), ('T', L). Gives v, B-field at the edge a_h/B and its pace, and [u, u_v] of each part at the edge"""
    hold = max(30., 2*N) if hold is None else hold; T = r0+N+hold+(0 if off is None else N+off); r, rx, rxx = grid(h, max(3., .5*N), rin, 1.4*T+20); Dr, Drr, S = slopes(r, rx, rxx, h); n = len(r)
    nt = nt or int(np.clip(T/max(.1, min(N, 40)/80.), 300, 3000)); dt = T/nt; A, g, dg = light_matrix(1, r, Dr, Drr, S, 2); Ph = expm(A*dt/2)
    a, at = incident(shape, 1, N, r0, r, r)
    if off is not None: b, bt = incident(shape, 1, N, r0+N+off, r, r); a, at = a-b, at-bt
    U = np.concatenate([a/g, at/g])/2; G = {}; job = []; f = 1-1/r**2
    for M in modes:
        L = M[1]; k2 = L*(L+2); pw = {'S': 2.5, 'V': 5., 'T': 1.}[M[0]]; s = (r**pw, pw*r**(pw-1), pw*(pw-1)*r**(pw-2)) if M[0] != 'V' else soft(r, pw)
        if M[0] == 'S': P = Stress(L, M[2], r); W = law(k2, r)[1]; q = 0.; fn = P.source
        if M[0] == 'V': d = vec(L); W = d['m']/r**2; q = -3.; fn = lambda a, av, ar, d=d: 12/d['m']*d['I']/d['N']*a*av/r
        if M[0] == 'T': d = ten(L); W = k2/r**2; q = 3.; fn = lambda a, av, ar, d=d: -tau3(d, r, a, av, ar)
        if M[:2] not in G: Am, den = waves(r, Dr, Drr, S, 2, W, s, q); G[M[:2]] = phis(Am*dt)
        job.append((G[M[:2]], fn, den/s[0]))
    def src(U): b, p = U[:n], U[n:]; av = g*p; return [-c*fn(g*b, av, dg*b+g*(Dr@b)-av) for _, fn, c in job]
    idx, Le = at_edge(r); V = [np.zeros(2*n) for _ in modes]; out = np.zeros((nt+1, 2+2*len(modes))); Q0 = src(U)
    for k in range(nt+1):
        out[k, :2] = 2*Le@U[idx], 2*Le@U[n+idx]
        for j, v in enumerate(V): out[k, 2+2*j:4+2*j] = Le@v[idx], Le@v[n+idx]
        if k == nt: break
        Um = Ph@U; U = Ph@Um; Qm, Q1 = src(Um), src(U)
        for j, (P, _, _) in enumerate(job): a0, a1, a2 = Q0[j], -3*Q0[j]+4*Qm[j]-Q1[j], 4*(Q0[j]-2*Qm[j]+Q1[j]); V[j] = P[0]@V[j]+dt*(P[1][:, n:]@a0+P[2][:, n:]@a1+P[3][:, n:]@a2)
        Q0 = Q1
    return dt*np.arange(nt+1)+1, out, n
def edge(t, out, modes):
    """the edge itself, by its own light rays (never by where it seems to be): stretch z, lean xi, what runs in T, and the shear squared"""
    dt = t[1]-t[0]; a, av = out[:, 0], out[:, 1]; R = []
    for j, M in enumerate(modes):
        u, ud = out[:, 2+2*j], out[:, 3+2*j]; L = M[1]; k2 = L*(L+2)
        if M[0] == 'V': d = vec(L); Fv = ud*5**2.5+2/d['m']*2*a*av*d['I']/d['N']; R.append(dict(sh=d['m']*d['N']/2*Fv**2)); continue
        if M[0] == 'T': R.append(dict(z=u, sh=ten(L)['N']*ud**2)); continue
        P = Stress(L, M[2], np.array([1.])); T = av**2*P.sS/P.N; Y = np.zeros_like(T); e = m.exp(-dt); c1 = 1-e; c2 = (1-(1+dt)*e)/dt
        for i in range(len(T)-2, -1, -1): Y[i] = e*Y[i+1]+(T[i]*(c1-c2)+T[i+1]*c2)/(k2+3)
        Y = Y*K['Y']; xi = -1.5/k2*ud+3*T/(k2*(k2+3))+Y; R.append(dict(z=u/2+Y, xi=xi, T=T, Y=Y, c=P.c, N=P.N, k2=k2, sh=K['shear']*2/3*k2*(k2-3)*P.N*xi**2, u=u, ud=ud))
    return R
def second_code(N, shape, modes, dx=.05, r0=10., hold=30., read=-10.):
    """the same with the outside observer's clock t, the tortoise coordinate and leapfrog steps; own writing of the source"""
    T = r0+N+hold-read+1; x = np.arange(-(T/2+15), T+20, dx); ly = np.where(x < 2, 2*(x-1)+m.log(2), np.log(np.maximum(x-1, 1e-9)))
    for _ in range(60): y = np.exp(ly); ly = ly-(1+y+.5*(ly-np.log(2+y))-x)/(y+.5*(1-y/(2+y)))
    y = np.exp(ly); r = 1+y; f = y*(2+y)/r**2; dt = .8*dx; nt = int(T/dt); a, at = np.zeros((2, len(x))); i = x > r0-1
    a[i], at[i] = (q/2 for q in incident(shape, 1, N, r0, x[i], r[i])); lap = lambda q: np.concatenate([[0], (q[2:]-2*q[1:-1]+q[:-2])/dx**2, [0]])
    D = lambda q: np.concatenate([[0], (q[2:]-q[:-2])/2/dx, [0]]); P = [(Stress(M[1], M[2], r), law(M[1]*(M[1]+2), r)) for M in modes]; ir = int(round((read-x[0])/dx))
    def force(a, at):
        o = []; s = D(a); Q = s*s-at*at
        for p, (c, U, _) in P:
            fl = Q*p.sS/r**2+4*a*a*p.cS*f/r**4; d = r*p.N
            o.append(-r**1.5*(c[0]*f*(s*s*p.sS/r**2-fl/2)/d+c[1]*f*(-4*a*a*p.cS/r**5/p.N)+c[2]*f*(-4*p.cS/p.N)*(2*a*s/r**5-5*f*a*a/r**6)+c[3]*f*2*a*s*p.xd/r**2/d/p.k2
                     +c[4]*(Q*p.sS+8*a*a*p.cS*f/r**2-r**2*fl)/(3*r**2)/d+c[5]*(4*a*a*f/r**2*p.a1+Q*p.a2-(Q*p.b1+4*a*a*f/r**2*p.a1)/2)/r**3/p.N2))
        return o
    acc = lambda a: lap(a)-2*f*a/r**2; am = a-dt*at+dt*dt/2*acc(a); ph = [np.zeros(len(x)) for _ in P]; pm = [dt*dt/2*q for q in force(a, at)]; rec = []
    for k in range(nt):
        ap = 2*a-am+dt*dt*acc(a); Q = force(a, (ap-am)/2/dt); rec.append([k*dt+x[ir], 2*a[ir]]+[q[ir] for q in ph])
        for j, (_, (_, U, _)) in enumerate(P): new = 2*ph[j]-pm[j]+dt*dt*(lap(ph[j])-f*U*ph[j]+Q[j]); pm[j], ph[j] = ph[j], new
        am, a = a, ap
    return np.array(rec)
# ------------------------------------------------------------------ 7. the real numbers
G, c, hb, mu0, ln2 = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 4e-7*pi, m.log(2); ELL, BITS, FAR, KEPT = (0.667e-9, 10.607e-6), 1.4e28, (2.9e23, 9.1e19), ((1.4e23, 2.0e23), (4e19, 6e19))
def hole(i): l = ELL[i]; G5 = G*l; r = (4*BITS*ln2*G5*hb/(c**3*2*pi**2))**(1/3); return dict(l=l, G5=G5, r=r, E=3*pi*r*r*c**4/(8*G5), beat=r/c, kT=hb*c/(2*pi*r))
def wall(i, B=None): h = hole(i); return K['wall']*8*pi/3*h['r']**3*(B or FAR[i])**2/mu0                                # J, times int s'^2/N
def eps(i, B=None): h = hole(i); return 16*pi*h['G5']*(B or FAR[i])**2/2/mu0*h['r']/c**4                              # the unit of the stretch
def rates(i, B=0.):
    """per beat squared: the bulk's hold (r/l)^2, our plane's own push off (BEND-887.tsv: 7.76 times the hold at r/l = 1e-10 for the largest l,
       1.23e5 for the smallest, as 1/r^3), the field's pull (224/135 pi) eps"""
    h = hole(i); x = h['r']/h['l']; own = ((1.23e5, 7.76)[i])*(1e-10/x)**3*K['push']; return x*x, own*x*x, PULL()*eps(i, B) if B else 0.
def PULL(): return K['tide']*224/135/pi                                                                # = 8 x (224 pi/45)/(3 pi)/(8 pi)
def pull_sum():
    """force back on a hole at d off the plane, over B^2 r d/mu0: int over the plane of 2 B_r^2/r^4 (still field)"""
    y, w = GL(60); y = (y+1)/2; w = w/2; r = 1/y; a = (r*r+K['extra'])/2; return 2*4*pi/3*(w*(2*a/r**2)**2/r**4*r**2/y**2).sum()

def drift(i, B, N, zs=1., far=40.):
    """a hole at d off our plane, at rest, while the field comes up over N beats: z'' + (8/pi)(r/l) z' + (hold - own + pull s^2) z = 0, in units of
       the time t0 in which our plane's push alone would throw it out by e (or of the hold's own time). Gives t0, the largest |z|, z at the end"""
    hold, own, pull = rates(i, B); h = hole(i); base = hold-own; t0 = 1/abs(base)**.5; n = N/t0; dr = K['drag']*8/pi*h['r']/h['l']*t0
    s = lambda t: np.clip(t/n, 0, 1)**2*(3-2*np.clip(t/n, 0, 1)); so = solve_ivp(lambda t, Y: [Y[1], -dr*Y[1]-(base+pull*s(t)**2)*t0*t0*Y[0]], (0, far), [1., 0.], rtol=1e-9, atol=1e-9, max_step=max(n/20, .01) if n < 1 else .05, events=[lambda t, Y: abs(Y[0])-1e6])
    return t0, float(np.abs(so.y[0]).max()), float(so.y[0, -1])
# ------------------------------------------------------------------ 8. Einstein's tensor of the round hole, changed a little, exact
def einstein():
    """for h_ab = F_ab S, h_ij = 2 r^2 F g_ij S, S a harmonic of the three-sphere (zonal; S'' put in by its law). p, q, s = F_vv, F_vr, F_rr.
       Each entry: {(function, n_v, n_r, n_y): rational coefficient}, y = cos chi"""
    import sympy as sp
    R = sp.QQ.frac_field(*sp.symbols('r y m k2')); rr, yy, mm, kk = R.gens; f = 1-1/rr**2; sg = [1/(1-yy**2), (1-yy**2)/(1-mm**2), (1-yy**2)*(1-mm**2)]; o, z = R.one, R.zero; Rg = range(5)
    g = [[z]*5 for _ in Rg]; gi = [[z]*5 for _ in Rg]; g[0][0] = -f; g[0][1] = g[1][0] = gi[0][1] = gi[1][0] = o; gi[1][1] = f
    for i in range(3): g[2+i][2+i] = rr**2*sg[i]; gi[2+i][2+i] = 1/(rr**2*sg[i])
    d = lambda q, i: z if i in (0, 4) else q.diff(R.gens[i-1])
    G = [[[sum((gi[a][e]*(d(g[e][b], c)+d(g[e][c], b)-d(g[b][c], e)) for e in Rg), z)/2 for c in Rg] for b in Rg] for a in Rg]
    def add(*t):
        out = {}
        for co, D in t:
            if co != z:
                for k, x in D.items(): out[k] = out.get(k, z)+co*x
        return {k: x for k, x in out.items() if x != z}
    def pd(D, i):
        out = {}
        def put(k, x): out[k] = out.get(k, z)+x
        for (n, a, b, c), x in D.items():
            put((n, a, b, c), d(x, i))
            if i == 0: put((n, a+1, b, c), x)
            if i == 1: put((n, a, b+1, c), x)
            if i == 2 and c == 0: put((n, a, b, 1), x)
            if i == 2 and c == 1: put((n, a, b, 1), x*3*yy/(1-yy**2)); put((n, a, b, 0), -x*kk/(1-yy**2))
        return {k: x for k, x in out.items() if x != z}
    h = [[{} for _ in Rg] for _ in Rg]; h[0][0] = {('p', 0, 0, 0): o}; h[0][1] = h[1][0] = {('q', 0, 0, 0): o}; h[1][1] = {('s', 0, 0, 0): o}
    for i in range(3): h[2+i][2+i] = {('F', 0, 0, 0): 2*rr**2*sg[i]}
    Dh = [[[add((o, pd(h[a][b], e)), *[(-G[n][a][e], h[n][b]) for n in Rg], *[(-G[n][b][e], h[a][n]) for n in Rg]) for e in Rg] for b in Rg] for a in Rg]
    dG = [[[add(*[(gi[e][a]/2, Dh[a][n][b]) for a in Rg], *[(gi[e][a]/2, Dh[a][b][n]) for a in Rg], *[(-gi[e][a]/2, Dh[b][n][a]) for a in Rg]) for n in Rg] for b in Rg] for e in Rg]
    tr = [add(*[(o, dG[e][b][e]) for e in Rg]) for b in Rg]; Ric = {}
    for b in Rg:
        for e in range(b, 5):
            t = [(o, pd(dG[a][b][e], a)) for a in Rg]+[q for a in Rg for n in Rg for q in ((G[a][n][a], dG[n][b][e]), (-G[n][b][a], dG[a][n][e]), (-G[n][e][a], dG[a][b][n]))]
            Ric[b, e] = add(*t, (-o, pd(tr[b], e)), *[(G[n][b][e], tr[n]) for n in Rg])
    Rs = add(*[(gi[a][b], Ric[min(a, b), max(a, b)]) for a in Rg for b in Rg]); return R, add, {k: add((o, D), (-g[k[0]][k[1]]/2, Rs)) for k, D in Ric.items()}, sg
# ------------------------------------------------------------------ 9. checks
def s01():
    R, add, E, sg = einstein(); r, y, mm, k2 = R.gens; o, z = R.one, R.zero; f = 1-1/r**2; cut = lambda D, c: {k[:3]: x for k, x in D.items() if k[3] == c}
    vv, vr, rr = [cut(E[q], 0) for q in ((0, 0), (0, 1), (1, 1))]; ev, er = [cut(E[q], 1) for q in ((0, 2), (1, 2))]; clean = all(not E[q] for q in ((0, 3), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)))
    # E_ij = r^2 (P S g_ij + Pi S_ij), S_ij = D_iD_jS/k2 + g_ij S/3: with y = cos chi, D_yD_yS/g_yy = S''(1-y^2) - y S' = 2y S' - k2 S, D_thD_thS/g = -y S'
    A, B = add((1/sg[0]/r**2, E[2, 2])), add((1/sg[1]/r**2, E[3, 3])); Pi = {k: x*k2/(3*y) for k, x in cut(add((o, A), (-o, B)), 1).items()}; P = add((o, cut(A, 0)), (R(2)/3, Pi))
    dv = lambda D: {(n, a+1, b): x for (n, a, b), x in D.items()}
    def dr(D, w=0):
        out = {}
        for (n, a, b), x in D.items(): out[n, a, b+1] = out.get((n, a, b+1), z)+x; out[n, a, b] = out.get((n, a, b), z)+x.diff(r)+w*x/r
        return out
    da = lambda D, w=0: add((o, dv(D)), (f, dr(D, w))); u = lambda n: {(n, 0, 0): o}; h = R(3)/2; H = k2-3+6/r**2; src, U, back = law(k2, r)
    Frr = add((o, u('p')), (2*f, u('q')), (f*f, u('s'))); Ph = add((2*o, u('F')), (3/H, Frr), (-6*r/H, da(u('F')))); W = add((o, vv), (2*f, vr), (f*f, rr)); T = add((2*o, vr), (f, rr)); e = add((o, ev), (f, er))
    left = add((2*o, dv(dr(Ph, h))), (o, dr({k: f*x for k, x in dr(Ph, h).items()}, h)), (-U, Ph)); right = add((src[0], W), (src[1], T), (src[2], da(T)), (src[3], e), (src[4], P), (src[5], Pi))
    F = add((back[0], Ph), (back[1], da(Ph, h)), (back[2], W), (back[3], T)); mono = add((r**0, {k: x for k, x in add((o, vv), (f, vr)).items()}))
    a, b = add((o, left), (-o, right)), add((o, F), (-o, u('F')))
    return not a and not b and clean, 'Phi = r^(3/2)[2F + 3(F^rr - 2r r^a d_a F)/H]: one wave law with six source terms, and F back from Phi, both exact for every L (%d; %d terms left over)' % (len(a), len(b))
def s02():
    w = .7; fr = lambda r: 1-1/r**2; so = solve_ivp(lambda r, Y: [Y[1], (2/r**2*Y[0]+(2j*w-2/r**3)*Y[1])/fr(r)], (1.2, 6), [1+.3j, .4-.2j], method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True); bad = 0.
    for L, l2 in ((2, 0), (2, 2), (4, 2), (6, 0)):
        for v0, r0 in ((.3, 1.7), (2., 3.1), (4.4, 5.)):
            def E(v, r):
                Y = so.sol(r); ph = np.exp(-1j*w*v); return Stress(L, l2, r).parts((Y[0]*ph).real, (-1j*w*Y[0]*ph).real, (Y[1]*ph).real)
            d = 1e-4; k2 = L*(L+2); e = E(v0, r0); Dv = [(x-y)/2/d for x, y in zip(E(v0+d, r0), E(v0-d, r0))]; q = lambda g: (g(r0+d)*(r0+d)**3-g(r0-d)*(r0-d)**3)/2/d/r0**3
            one = Dv[4]+q(lambda r: E(v0, r)[3]+fr(r)*E(v0, r)[4])+e[5]-2*(k2-3)/(3*k2)*e[6]
            two = Dv[1]+q(lambda r: E(v0, r)[0]+fr(r)*E(v0, r)[1])-k2/r0**2*e[3]; three = Dv[2]+q(lambda r: E(v0, r)[1]+fr(r)*E(v0, r)[2])+e[2]/r0**3-k2/r0**2*e[4]-3*e[5]/r0
            bad = max(bad, max(abs(one), abs(two), abs(three))/max(abs(np.array(e))))
    return bad < 1e-5, 'three laws of conservation, four parts, three places: worst leftover %.0e' % bad
def shape_sum(top=60):
    tot = np.zeros(4); rows = []
    for L in range(2, top+1, 2):
        for l2 in (0, 2): tot = tot+still_part(L, l2, 50)/2*np.array(harm(L, l2)[2])
        rows.append(tot)
    R = np.array(rows); d = (R[-1]-R[-2])[0]*(top+1)**2; a = R[-1].copy(); a[0] += d*sum(1/(L+1)**2 for L in range(top+2, 20000, 2)); q = R[:, 2].copy()
    for _ in range(12): q = (q[1:]+q[:-1])/2
    a[2] = q[-1]; return R, a
def s03():
    R, a = shape_sum(); t = max(abs(still_third(L)[0]) for L in (2, 4, 6)); t1 = still_third(2)[20]
    return near(R[0][0], 8*(1+8*ln2)/75/pi, 1e-9) and near(a[0], .3148, .001) and near(a[2], -pi/16, 1e-8) and max(abs(R[:, 1]).max(), abs(R[:, 3]).max()) < 1e-10 and t < 1e-12, \
        'broad part %.7f = 8(1 + 8 ln 2)/(75 pi), all parts %.4f along; across to off %.7f = -pi/16 (broad part %.4f); waist %.0e, lines to off %.0e; third kind at the edge %.0e (outside %.3f)' % (R[0][0], a[0], a[2], R[0][2], abs(R[:, 1]).max(), abs(R[:, 3]).max(), t, t1)
def s04():
    lo5, lo4 = abs(edge_amp(1, 1e-3))**2, abs(edge_amp(1, 1e-4, 1))**2; hi = abs(edge_amp(1, 20.))**2*20**4;
    # share of a wave swallowed = |a_h|^2 (4/9) w^4 ; print: sigma = pi (2j+1) share / w^2 = 4 pi (2w)^2 3/(n+1)^2 [...]^2
    pr = [16/(n+1)**2*(m.gamma(1/(n+1))*m.gamma(2/(n+1))*m.gamma(3)/m.gamma(3/(n+1))/m.gamma(4))**2 for n in (0, 1)]; me = [4/9*lo4, 4/9*lo5]; w = np.linspace(.3, .7, 81); q = through()[0](w); i = int(np.argmax(q))
    return near(lo5, 4, 1e-4) and near(lo4, 1, 1e-3) and near(hi, 9/4, .01) and near(me[0], pr[0], .001) and near(me[1], pr[1], 1e-3) and 1.9 < q[i] < 2.2, \
        'edge^2 still %.5f (4), quick %.4f/w^4 (9/4); swallowed share of slow waves over w^4: %.5f, print %.5f (five); %.5f, print %.5f (four). Most: %.3f of the wall rule, at %.2f c/r' % (lo5, hi, me[1], pr[1], me[0], pr[0], q[i], w[i])
def s05(Ns=(1, 10, 100)):
    o = []; 
    for N in Ns:
        t, a, ex = clock(N, tuple(SH), h=.06); J = simpson(a[:, 1]**2, x=t, axis=0)/4; o.append([J[i]/taken(s, N)-1 for i, s in enumerate(SH)]+[a[-1, 0, 1]/2])
    t, a, _ = clock(30, ('smooth',), p=1); four = simpson(a[:, 1, 0]**2, x=t)/taken('smooth', 30, 1)-1; worst = max(abs(x) for q in o for x in q[:3])
    return worst < 2e-3 and abs(four) < 2e-3 and max(abs(q[3]-1) for q in o) < 3e-3, 'clock against frequency, N = %s, three shapes: worst %.1e; four directions, N = 30: %.1e; field at the edge at the end over its still value %s' % (Ns, worst, four, ', '.join('%.4f' % q[3] for q in o))
def s06():
    J = [at_once()]+[taken('kink', N) for N in (1, 10, 1000)]; E = [[wall(i)*j for j in J] for i in (0, 1)]
    return near(E[0][0], 98, .01) and near(E[0][1], 94, .01) and near(E[0][2], 22, .02) and near(E[0][3], .19, .02) and near(E[1][2], .035, .02), 'even ramp, at once, 1, 10, 1,000 beats: %s J; %s J (PLANE-1089: 98, 94, 22, 0.19)' % tuple(', '.join('%.3g' % x for x in e) for e in E)
def s07(N=10, R=3.):
    t, a, ex = clock(N, ('smooth',), h=.04, keep=True); r, g, dg, Dr, F = [ex[k] for k in ('r', 'g', 'dg', 'Dr', 'film')]; n = len(r); H = 1/r**2; f = 1-H; A = F[:, :n]*g; At = F[:, n:]*g; Ar = F[:, :n]*dg+(F[:, :n]@Dr.T)*g
    flux = H*At**2+f*Ar*At; e = (1+H)*At**2/2+f*Ar**2/2+K['box']*A**2/r**2; i = [CubicSpline(r, q, axis=1) for q in (flux, e)]; x, w = GL(40); x = 1+(x+1)*(R-1)/2; w = w*(R-1)/2
    inn = simpson(i[0](R), x=t); box = (i[1](x[None, :])[-1, 0]*w).sum(); edge_ = simpson(a[:, 1, 0]**2, x=t); return near(inn-box, edge_, 2e-3), 'through a ball of 3 r ran %.5f, left in the field there %.5f, so into the hole %.5f; at the edge %.5f' % (inn, box, inn-box, edge_)
S2 = [('S', 2, 0), ('S', 2, 2)]
def stretch(R): return sum(np.outer(x['z'], x['c']) for x in R if 'c' in x)
def s08():
    t, o, _ = answer(10, 'smooth', S2, hold=40.); R = edge(t, o, S2); z = stretch(R); rec = second_code(10, 'smooth', S2, dx=.07, hold=15.); v = np.linspace(14, 33, 60); w = [np.abs(CubicSpline(rec[:, 0], rec[:, 2+j])(v)-CubicSpline(t, R[j]['u'])(v)).max()/np.abs(R[j]['u']).max() for j in (0, 1)]
    return max(w) < 6e-4 and near(z[-1, 0], .222229, .003) and abs(z[-1, 1]) < 5e-4, 'N = 10: two codes part by %.0e; %.0e; the edge settles at %.4f along (still: 0.2222), waist %.0e; its most %.4f' % (*w, z[-1, 0], z[-1, 1], z[:, 0].max())
def s09():
    """room of each strip from the metric: 3 dz + k2 int xi, with xi traced back along the edge's own rays from F_vv, against int T_vv"""
    M = S2+[('S', 4, 2)]; t, o, _ = answer(10, 'smooth', M, h=.08, hold=40., nt=1200); R = edge(t, o, M); out = []; dt = t[1]-t[0]
    for x in R:
        k2 = x['k2']; C = CubicSpline(t, x['ud']); D = C.derivative()(t); T = CubicSpline(t, x['T']); F = x['u']/2+1.5/k2*x['ud']-3*x['T']/(k2*(k2+3)); Fv = (k2+3)/3*(x['u']-2*F)+2*CubicSpline(t, F).derivative()(t); S = CubicSpline(t, Fv); xi = np.zeros(len(t))
        gx, gw = GL(4); gx = (gx+1)*dt/2; gw = gw*dt/2
        for i in range(len(t)-2, -1, -1): xi[i] = m.exp(-dt)*xi[i+1]+.5*(gw*np.exp(-gx)*S(t[i]+gx)).sum()
        z = F+xi; room = 3*(z[-1]-z[0])+k2*simpson(xi, x=t); out.append((room, simpson(x['T'], x=t), np.abs(z-x['z']).max()/np.abs(x['z']).max()))
    # the even part: with h_vv = dm/r^2 the law reads E^r_v = (3/2) dm'/r^3, so room 3 dr = (3/2) dm = int T
    N0 = harm(0, 0)[1]; J = simpson(o[:, 1]**2, x=t); even = J*8*pi/3/N0
    return max(abs(q[0]-q[1]) for q in out) < 2e-3*max(abs(q[1]) for q in out) and max(q[2] for q in out) < 1e-3, 'room of the strips from the shape against what ran in: %s; the whole edge: %.5f of 16 pi G5 u r, 4/(3 pi) J = %.5f' % ('; '.join('%.5f, %.5f' % q[:2] for q in out), even, 4/3/pi*J)
def slow_shear(top=40):
    """int sigma^2 over the edge / ((b^2)')^2 in the slow limit: slopes 6 (k2-3)/k2 z^2 N, turning 2/m tau^2 N, third kind nought"""
    a = [(6*(L*(L+2)-3)/(L*(L+2))*(still_part(L, q, 50)/2)**2*harm(L, q)[1]) for L in range(2, top+1, 2) for q in (0, 2)]; b = [2/vec(L)['m']*vec(L)['I']**2/vec(L)['N'] for L in range(3, top+1, 2)]; return a, b
def quad(shape):
    x = GX4; return 4*(GW4*Sj(shape, x, 0)**2*SH[shape](x)**2).sum()                     # int ((s^2)')^2 dx
def s10(N=100):
    M = S2+[('V', 3), ('T', 2)]; t, o, _ = answer(N, 'smooth', M); R = edge(t, o, M); a, b = slow_shear(4); Q = quad('smooth'); me = [simpson(x['sh'], x=t)*N for x in R]; want = [a[0]*Q, a[1]*Q, b[0]*Q]
    return all(near(x, y, .04) for x, y in zip(me, want)) and me[3] < .01*sum(me), 'N = %d: N x the shear\'s room, part by part: %s; from the still shape alone %s' % (N, ', '.join('%.4f' % (x/2/pi**2) for x in me), ', '.join('%.4f' % (x/2/pi**2) for x in want))
def s11():
    """tides of the round hole across the plane, from two neighbouring free paths worked out with the metric; then the pull"""
    bad = 0.
    for r in (1.5, 3.):                     # proper step d off the plane along a straight line of the slice; change of the plane's metric = -d^2 R_(anbn)
        d = 1e-2; q = solve_ivp(lambda s, Y: [Y[1], (1-1/Y[0]**2)*Y[0]*Y[3]**2+(1/Y[0]**3)/(1-1/Y[0]**2)*Y[1]**2, Y[3], -2*Y[1]*Y[3]/Y[0]], (0, d), [r, 0., 0., 1/r], rtol=1e-12, atol=1e-14).y[:, -1]
        gtt = ((1-1/q[0]**2)/(1-1/r**2)-1)/d**2; gth = (q[0]**2*np.cos(q[2])**2/r**2-1)/d**2; bad = max(bad, abs(gtt*r**4/1-1), abs(gth*r**4/-1-1))
    p = pull_sum(); five = 8*p/(3*pi)/(8*pi)
    return bad < 2e-3 and near(p, 224*pi/45, 1e-9) and near(five, PULL(), 1e-9), 'tides +1/r^4 on time, -1/r^4 round (to %.0e), so the pull is 2 B_r^2/r^4 on each bit of plane, never a push; in all %.5f = 224 pi/45 B^2 r d/mu0; (c/r)^2 x %.4f x 16 pi G5 u r/c^4' % (bad, p, PULL())
def s12():
    R = rates(1, FAR[1]); R0 = rates(0, FAR[0]); free = drift(1, 0., 1e3, far=8.); held = drift(1, FAR[1], 1e6); late = drift(1, FAR[1], 1e10); B0 = FAR[1]*((R[1]-R[0])/R[2])**.5
    return near(free[0], 1.5e9, .05) and held[1] < 1.01 and free[1] > 900 and late[1] > 10 and near(B0, 5.3e19, .03) and R0[0] > R0[1], 'largest l: push-off by e in %.3g beats; with %.1e T up in 1e6 beats it swings, at most %.3f of the start; up in 1e10 beats: %.2g times out. Least even field that holds a bare hole: %.3g T. Smallest l: hold %.2g, own push %.2g, field %.2g' % (free[0], FAR[1], held[1], late[1], B0, *R0)
def taken_l(l, e, Ns, shape='smooth'):
    """as taken(), for an uneven field, over the wall rule with the still value e at the edge"""
    w = np.geomspace(1e-5, 6, 130); Q = np.array([abs(edge_amp(l, x))**2/e**2 for x in w]); cs = CubicSpline(np.log(w), Q); g, gw = GL(12); ed = np.linspace(0, 600, 301); d = ed[1]; k = (ed[:-1, None]+d*(g+1)/2).ravel(); W = np.tile(gw*d/2, 300)
    return [1+(power(shape, k)*(np.where(k/N > 6, Q[-1]*(6*N/k)**(2*l+2), cs(np.log(np.clip(k/N, 1e-5, 6))))-1)*W).sum()/pi/S1[shape] for N in Ns]
def s13(N=10):
    o = []
    for l, e in ((2, 1.), (3, 8/15)):
        t, a, _ = clock(N, ('smooth',), l=l); o.append((l, float(still(l, 1.)[0]), N, simpson(a[:, 1, 0]**2, x=t)*N/S1['smooth']/e**2, *taken_l(l, e, (N, 100))))
    return all(near(q[1], e, 1e-12) and near(q[3], q[4], 1e-3) and near(q[5], 1, .01) for q, e in zip(o, (1., 8/15))), 'uneven fields: '+'; '.join('l = %d: at the edge %.4f of r^(l+1) far off; over the wall rule at N = %d by clock %.4f, by frequency %.4f, at N = 100 %.4f' % q for q in o)
T = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13]
def s05a(): return s05((100,))
def s05b(): return s05((10,))
MUT = [('field without its r0^2', 'extra', 0., s03), ('light\'s own law: 2.2 for 2', 'lam', .2, s04), ('wall half as stiff', 'wall', 2., s06), ('incoming wave, one sum too many', 'steps', 0, s05a), ('clock law without half its cross term', 'mix', .5, s05b),
       ('push along the plane with the wrong sign', 'pi', 1, s01), ('slant push half as large', 'xd', .5, s02), ('edge taken where it seems to be', 'Y', 0., s09), ('shear twice', 'shear', 2., s10), ('field pushes instead of pulls', 'tide', -1., s11),
       ('our plane\'s push three times', 'push', 3., s12), ('source without its slope', 'dtr', 0, s01), ('the same, in the run', 'dtr', 0, s08), ('box with the bending twice', 'box', 2., s07)]
# ------------------------------------------------------------------ 10. the runs, kept piece by piece in store/
NS = (1, 3, 10, 30, 100, 300, 1000, 3000)
def save(name, rows): os.makedirs(STORE, exist_ok=True); json.dump(rows, open(os.path.join(STORE, name+'.json'), 'w'), indent=0); [print(*r) for r in rows]
def rA1():
    o = [('at_once', 0, 'any', at_once())]
    for N in NS:
        for s in SH: J = taken(s, N); o.append(('taken_by_frequency', N, s, J, J*N/S1[s], wall(0)*J, wall(1)*J))
    for N in (1, 10, 100, 1000):
        for s in SH: o.append(('on_and_off', N, s, taken(s, N, gap=0.)*N/S1[s]/2, taken(s, N, gap=2.)*N/S1[s]/2))
    for N in (10, 100, 1000): o.append(('four_directions', N, 'smooth', taken('smooth', N, 1)*N/S1['smooth']))
    w = np.linspace(.3, .8, 251); q = through()[0](w); o.append(('most', float(w[np.argmax(q)]), 'five', float(q.max()))); q = through(1)[0](w); o.append(('most', float(w[np.argmax(q)]), 'four', float(q.max()))); save('A1', o)
def rA2(Ns=(1, 3, 10, 30)):
    o = []
    for N in Ns: t, a, ex = clock(N, tuple(SH), h=.06); o += [('taken_by_clock', N, s, float(simpson(a[:, 1, i]**2, x=t)/4*N/S1[s])) for i, s in enumerate(SH)]
    save('A2_%d' % Ns[0], o)
def rA3():
    o = []
    for N in (10, 1000):
        for h in (.12, .09, .06, .045): t, a, ex = clock(N, tuple(SH), h=h); o.append(('finer', N, h, ex['n'], *[float(simpson(a[:, 1, i]**2, x=t)/4*N/S1[s]/(taken(s, N)*N/S1[s])-1) for i, s in enumerate(SH)]))
    for s in SH:
        t, a, ex = clock(30, (s,), h=.06, offafter=60); o.append(('on_and_off_by_clock', 30, s, float(simpson(a[:, 1, 0]**2, x=t)/4*30/S1[s]/2), float(taken(s, 30, gap=2.)*30/S1[s]/2), float(a[-1, 0, 0]/2)))
    save('A3', o)
ALL = S2+[('V', 3), ('T', 2)]
def rB(N, shape='smooth', h=.06, modes=ALL, tag='', **kw):
    t, o, n = answer(N, shape, modes, h=h, **kw); R = edge(t, o, modes); z = stretch(R); J = float(simpson(o[:, 1]**2, x=t)); end = 11+N; at = lambda q: [float(np.interp(end+q, t, z[:, j])/.2222288) for j in (0,)][0]
    sh = [float(simpson(x['sh'], x=t)*N/2/pi**2/quad(shape)) for x in R]
    return [('stretch'+tag, N, shape, h, n, float(z[:, 0].max()/.2222288), at(0), at(5), at(10), at(20), float(z[-1, 0]/.2222288), float(z[-1, 1]), float(np.abs(z[:, 1]).max())), ('shear'+tag, N, shape, h, *sh), ('room'+tag, N, shape, h, 4/3/pi*J, J*N/S1[shape])]
def rB1(): save('B1', rB(1, h=.08)+rB(3, h=.08))
def rB1b(): save('B1b', rB(10)+rB(10, h=.08))
def rB2(): save('B2', sum([rB(N) for N in (30, 100, 300)], []))
def rB3(): save('B3', rB(1000)+rB(100, 'kink')+rB(100, 'very'))
def rB3b(): save('B3b', rB(10, 'kink', h=.08)+rB(10, 'very', h=.08))
def rB4():
    M = [('S', L, q) for L in (2, 4, 6, 8) for q in (0, 2)]; t, o, n = answer(30, 'smooth', M); R = edge(t, o, M); out = []
    for k in (1, 2, 3, 4):
        z = stretch(R[:2*k]); w = sum(still_part(L, q, 50)/2*np.array(harm(L, q)[2]) for _, L, q in M[:2*k]); out.append(('parts_up_to', 30, 2*k, *[float(x) for x in z[-1]], *[float(x) for x in w]))
    save('B4', out)
def rB5():
    o = []; v = np.linspace(14, 33, 60); ref = None
    for h in (.09, .06, .045): t, a, n = answer(10, 'smooth', S2, h=h, hold=30.); u = np.array([CubicSpline(t, x['u'])(v) for x in edge(t, a, S2)]); ref = u; o.append(('first_code', h, n, *[float(u[j][i]) for j in (0, 1) for i in (20, 40)]))
    for dx in (.14, .1, .07): rec = second_code(10, 'smooth', S2, dx=dx, hold=15.); w = np.array([CubicSpline(rec[:, 0], rec[:, 2+j])(v) for j in (0, 1)]); o.append(('second_code', dx, '', *[float(w[j][i]) for j in (0, 1) for i in (20, 40)], float(np.abs(w-ref).max()/np.abs(ref).max())))
    save('B5', o)
def rB6():
    o = []; R, a = shape_sum(); sl, tu = slow_shear(80); o.append(('still_shape', 'L=2', *R[0].tolist())); o.append(('still_shape', 'all', *a.tolist()))
    for k in (1, 2, 3, 4, 10, 20, 40): o.append(('slow_shear_up_to', 2*k, float(sum(sl[:2*k])/2/pi**2), float(sum(tu[:k])/2/pi**2)))
    for s in SH: o.append(('quad', s, S1[s], quad(s)))
    save('B6', o)
def rB7(): save('B7', rB(10, h=.08, tag='_on_and_off', hold=40., off=20.))
def rC():
    o = []
    for i, B in ((1, 0.), (1, 4e19), (1, 5e19), (1, 5.5e19), (1, 6e19), (1, 9.1e19), (0, 0.), (0, 1.4e23), (0, 2.9e23)): hd, ow, pu = rates(i, B); o.append(('rates', ELL[i], B, hd, ow, pu, hd-ow+pu, 1/abs(hd-ow+pu)**.5))
    for B in (6e19, 9.1e19):
        for N in (1e3, 1e6, 1e8, 1e9, 3e9, 1e10): q = drift(1, B, N); o.append(('drift', ELL[1], B, N, q[1], q[2]))
    o.append(('least_even_field_T', ELL[1], FAR[1]*((rates(1, 1.)[1]-rates(1, 1.)[0])/rates(1, FAR[1])[2])**.5)); save('C', o)
RUN = dict(A1=rA1, A2=rA2, A2b=lambda: rA2((100, 300, 1000, 3000)), A3=rA3, B1=rB1, B1b=rB1b, B2=rB2, B3=rB3, B3b=rB3b, B4=rB4, B5=rB5, B6=rB6, B7=rB7, C=rC)
def tsv():
    """all stored pieces in one table; numbers as they came"""
    head = dict(at_once='-\t-\tJ', taken_by_frequency='N\tshape\tJ\tover_wall_rule\tjoule_small_l\tjoule_large_l', on_and_off='N\tshape\tover_wall_rule_gap0\tover_wall_rule_gap2N', four_directions='N\tshape\tover_wall_rule', most='w_r/c\tdirections\tover_wall_rule',
        taken_by_clock='N\tshape\tover_wall_rule', finer='N\th\tpoints\tkink\tsmooth\tvery', on_and_off_by_clock='N\tshape\tclock\tfrequency\tfield_left', stretch='N\tshape\th\tpoints\tmost\tat_end\t5_later\t10_later\t20_later\tlast\twaist_last\twaist_most',
        shear='N\tshape\th\tL2_l0\tL2_l2\tturning_L3\tthird_L2', room='N\tshape\th\tshare\tover_wall_rule', parts_up_to='N\tL\trun_lines_across\trun_across_across\trun_across_off\trun_lines_off\tstill_x4', first_code='h\tpoints\tu0_t20\tu0_t40\tu2_t20\tu2_t40', second_code='dx\t-\tu0_t20\tu0_t40\tu2_t20\tu2_t40\tparts_by',
        still_shape='parts\tlines_across\tacross_across\tacross_off\tlines_off', slow_shear_up_to='L\tslopes\tturning', quad='shape\tint_s1_sq\tint_(s^2)1_sq', rates='l_m\tB_T\thold\town_push\tfield_pull\tnet\tbeats', drift='l_m\tB_T\tN\tmost_z\tz_end', least_even_field_T='l_m\tT')
    L = ['# slowrun_1101: units and words as in SLOWRUN-1101.md; over_wall_rule: energy into the hole over (8 pi/3) r^4 int B\'^2 dt/(mu0 c); stretch: over its still value 0.2222288 (broad part); shear: N x room / int((s^2)\')^2, in (16 pi G5 u r/c^4)^2; room: share, in 16 pi G5 u r/c^4']; seen = set()
    for f in sorted(os.listdir(STORE)):
        for r in json.load(open(os.path.join(STORE, f))):
            k = r[0]; b = k.replace('_on_and_off', '') if k.split('_')[0] in ('stretch', 'shear', 'room') else k
            if k not in seen: L.append('#piece\twhat\t'+head[b]); seen.add(k)
            L.append('\t'.join([f[:-5], k]+['%.6g' % x if isinstance(x, float) else str(x) for x in r[1:]]))
    open(os.path.join(HERE, 'SLOWRUN-1101.tsv'), 'w').write('\n'.join(L)+'\n'); print(len(L), 'lines')
if __name__ == '__main__':
    av = sys.argv[1:]; pick = [x for x in av if not x.startswith('--')]
    if '--tsv' in av: tsv(); sys.exit(0)
    if '--run' in av: [RUN[x]() for x in pick]; sys.exit(0)
    if '--selftest' in av:
        bad = 0
        for t in T:
            if pick and t.__name__ not in pick: continue
            t0 = time.time(); ok, s = t(); bad += not ok; print(t.__name__, 'ok ' if ok else 'BAD', s, '[%.1f s]' % (time.time()-t0), flush=True)
        print('all hold' if not bad else '%d BAD' % bad); sys.exit(bad)
    if '--mutants' in av:
        n = 0; L = [x for x in MUT if not pick or x[1] in pick]
        for name, k, v, t in L:
            K.update(K0); K[k] = v
            try: ok, e = t()[0], ''
            except Exception as x: ok, e = True, 'fell over: %r' % x                               # a crash is not a catch
            n += not ok; print('MISSED' if ok else 'caught', name, '(%s)' % t.__name__, e, flush=True)
        print('%d of %d broken copies caught' % (n, len(L))); sys.exit(n != len(L))
