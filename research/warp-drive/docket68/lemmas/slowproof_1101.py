#!/usr/bin/env python3.11
"""A field brought up slowly on our plane leaves the room of the hole that rests on it (item 1101).   --selftest | --mutants | nothing: the numbers
Units inside: edge radius r = 1, light's pace = 1, field far off B = 1. w: turns of phase in a beat. Pairs: l = 0.667 nm, an example; 10.607 um.
u(r): ingoing wave of the plane's field (A_phi = psi sin^2), psi = u e^(-iwx), 1 at the edge.  G(w) = 1/H(w); H: field at the edge over the still one.
s01 exact algebra of the field   s02 exact algebra of the area law and of the sheet   s03 H^2 <= 2.1 at every pace (rounded outward)
s04 H^2 <= 1 + 2.25 w (rounded outward)   s05 never more than 3.1 eps for a field that only grows (rounded outward)
s06 the same numbers by another method, and print's low-pace formula   s07 a source at a finite distance   s08 gains by pace against the bounds
s09 both l   s10 a plane with a thickness, and with none   s11 fields that are not even   s12 what "slow" fits between"""
import os, sys
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(k, "1")
import numpy as np
from math import pi, sqrt, log, gamma
K0 = dict(pot=2., still=1., phi=1., rank=1., law=1.5, tail=1., far=1., src=1., nec=1., wall=8/3, ramp=1., strip=1., slope=2.25, cap=2.1)
K = dict(K0)
near = lambda a, b, t=.01: abs(a/b-1) <= t
# ---------------------------------------------------------------- intervals, every step rounded outward; last axis: powers of d, w = w0 + d
up = lambda x: np.nextafter(x, np.inf); dn = lambda x: np.nextafter(x, -np.inf)
class I:
    __slots__ = 'a', 'b'
    def __init__(s, a, b=None): s.a = np.asarray(a, float); s.b = s.a if b is None else np.asarray(b, float)
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(dn(s.a+o.a), up(s.b+o.b))
    __radd__ = __add__
    def __neg__(s): return I(-s.b, -s.a)
    def __sub__(s, o): return s+(-(o if isinstance(o, I) else I(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o); p = np.stack(np.broadcast_arrays(s.a*o.a, s.a*o.b, s.b*o.a, s.b*o.b)); return I(dn(p.min(0)), up(p.max(0)))
    __rmul__ = __mul__
    def inv(s): assert np.all(s.a*s.b > 0); return I(dn(1/s.b), up(1/s.a))
    def __truediv__(s, o): return s*(o if isinstance(o, I) else I(o)).inv()
    def mag(s): return np.maximum(abs(s.a), abs(s.b))
    def mig(s): return np.where(s.a*s.b <= 0, 0., np.minimum(abs(s.a), abs(s.b)))
    def sh(s): z = np.zeros_like(s.a); w = np.zeros_like(s.b); z[..., 1:] = s.a[..., :-1]; w[..., 1:] = s.b[..., :-1]; return I(z, w)          # times d, cut off
    def at(s, j): return I(s.a[..., j], s.b[..., j])
class C:
    __slots__ = 'r', 'i'
    def __init__(s, r, i=0.): s.r = r if isinstance(r, I) else I(r); s.i = i if isinstance(i, I) else I(i)
    def __add__(s, o): o = o if isinstance(o, C) else C(o); return C(s.r+o.r, s.i+o.i)
    __radd__ = __add__
    def __neg__(s): return C(-s.r, -s.i)
    def __sub__(s, o): return s+(-(o if isinstance(o, C) else C(o)))
    def __mul__(s, o): return C(s.r*o.r-s.i*o.i, s.r*o.i+s.i*o.r) if isinstance(o, C) else C(s.r*o, s.i*o)
    __rmul__ = __mul__
    def sh(s): return C(s.r.sh(), s.i.sh())
    def at(s, j): return C(s.r.at(j), s.i.at(j))
    def lo(s): return np.sqrt(np.maximum(dn(dn(s.r.mig()**2)+dn(s.i.mig()**2)), 0))*(1-1e-15)
    def mag(s): return np.sqrt(up(up(s.r.mag()**2)+up(s.i.mag()**2)))*(1+1e-15)
def size(c, eta): return (c.mag()*eta**np.arange(c.r.a.shape[-1])).sum(-1)*(1+1e-12)                # sum of |parts| eta^n: bounds |c| for |d| <= eta
def march(w0, N, eta, R0, turn=True, K_=46):
    """(r^3-r)u'' + (2-2 i w r^3)u' - 2 r u = 0 from the edge, u(1) = 1, as powers of d = w - w0 up to d^N. turn=False: i w -> w (the majorant)"""
    w0 = np.asarray(w0, float)[:, None]; n1 = N+1; p = K['pot']
    J = (lambda c: C(-c.i, c.r)) if turn else (lambda c: c)
    iw = lambda c: J(c*w0+c.sh())                                                                     # i w c
    one = np.zeros((len(w0), n1)); one[:, 0] = 1; zero = C(0*one, 0*one); W = (abs(w0[:, 0])+eta)*(1+1e-12)
    def rho(r0):
        a, b = r0, 2*r0+1; P = lambda r: r**3-r
        for _ in range(50): m = (a+b)/2; a, b = (a, m) if P(m) > 2*P(r0) else (m, b)
        return a-r0
    def over(s, k):                                                                                   # s / (k+1 - i w)
        out = []; d0 = C(float(k+1), -w0[:, 0]) if turn else C(float(k+1)-w0[:, 0]); n2 = d0.r*d0.r+d0.i*d0.i; q0 = C(d0.r/n2, (-d0.i)/n2); prev = None
        for j in range(n1): t = s.at(j); t = t if prev is None else t+J(prev); prev = t*q0; out.append(prev)
        st = lambda f: np.stack([f(o) for o in out], -1); return C(I(st(lambda o: o.r.a), st(lambda o: o.r.b)), I(st(lambda o: o.i.a), st(lambda o: o.i.b)))
    r0, u, d = 1., C(one, 0*one), None
    while r0 < R0-1e-9:
        h = .125 if r0 == 1 else min(.5*rho(r0), R0-r0); h = float(np.float32(h)); r = I(r0)
        if r0 == 1:
            a = [u]; g = lambda j: a[j] if 0 <= j < len(a) else zero
            for k in range(K_):                                                                      # 2(k+1)(k+1-iw) u_(k+1) = -(...)
                s = g(k)*(3.*k*(k-1)-p)+g(k-1)*(1.*(k-1)*(k-2)-p)+iw(g(k)*(3.*k)+g(k-1)*(3.*(k-1))+g(k-2)*(1.*(k-2)))*(-2.)
                a.append(-(over(s, k)*(I(1.)/(2.*(k+1)))))
            R, A, B = 1., 2+(1+W)/2+2*W, p/2+.5*p/2; n = len(a)-1; cond_ = lambda y: (A/((n+1)*y)+B/((n+1.)**2*y))/(1-1/(y*R))*(n+1)/(n+1-W.max())
        else:
            a = [u, d]; g = lambda j: a[j] if 0 <= j < len(a) else zero; p0 = r*r*r-r; p1 = r*r*3.-1.; p2 = r*3.; ip = p0.inv(); r2 = r*r; r3 = r2*r
            for k in range(K_-1):
                s = g(k+1)*(p1*(1.*(k+1)*k)+2.*(k+1))+g(k)*(p2*(1.*k*(k-1))-r*p)+g(k-1)*(1.*(k-1)*(k-2)-p)
                s = s+iw(g(k+1)*(r3*(k+1.))+g(k)*(r2*(3.*k))+g(k-1)*(r*(3.*(k-1)))+g(k-2)*(1.*(k-2)))*(-2.); a.append(-(s*(ip*(I(1.)/(1.*(k+2)*(k+1))))))
            R = r0-1; A = 2/r0+(1+W)/R+(1+W)/(r0+1)+2*W; B = (1/R+1/(r0+1))*p/2; n = len(a)-1; cond_ = lambda y: (A/((n+1)*y)+B/((n+1.)*n*y*y))/(1-1/(y*R))
        y = 1.2/R
        while np.any(cond_(y) > .99): y *= 1.05
        assert h*y < .75, (r0, h, h*y)
        M = np.max([size(c, eta)*(1/y)**j for j, c in enumerate(a)], 0)*(1+1e-9); q = h*y*(1+1e-12)
        t0 = M*q**(n+1)/(1-q)*(1+1e-9); t1 = M*y*((n+1)*q**n/(1-q)+q**(n+1)/(1-q)**2)*(1+1e-9); e = eta**-np.arange(n1)*(1+1e-12)
        U = zero; D = zero
        for j in range(n, -1, -1): U = U*h+a[j]
        for j in range(n, 0, -1): D = D*h+a[j]*(1.*j)
        b0, b1 = t0[:, None]*e, t1[:, None]*e; u, d, r0 = U+C(I(-b0, b0), I(-b0, b0)), D+C(I(-b1, b1), I(-b1, b1)), r0+h
    return r0, u, d, iw
def Gpart(r0, u, d, iw):
    """G = this + (8/3) int_r^oo u s^-5 ds"""
    r = I(r0); f = I(1.)-I(1.)/(r*r); v = d*f; j = iw(u); third = I(1.)/3.
    return u*(f*2.*third/(r*r))+j*(third*(-4.)/r)+iw(j)*(third*4.)+v*(third*2./r)+iw(v)*(third*(-2.))
HW, N_, ETA = .01, 12, .2
MEMO = {}
def boxes(top=.72):
    """for each small span of w: surest least of |G|: from the edge out to r = 14 (w < 0.1) or 10 rounded outward, the rest by a bound"""
    key = (top, K['pot'], K['tail'], K['far'])
    if key in MEMO: return MEMO[key]
    w = np.r_[0., np.arange(int(round(top/HW/2)))*2*HW+HW]; lo, w1, w2, rs = [], [], [], []       # the first is a box round nought, used for s04
    for R_, eta0, w0 in ((14., .05, w[w < .1]), (10., .1, w[w > .1])):
        r0, u, d, iw = march(w0, N_, eta0, R_); g = Gpart(r0, u, d, iw)
        if R_ == 14.: first = r0, u, d, g
        # parts past d^N: all coefficients of the power series in w are positive once i w -> w, good for w < 1
        m = np.minimum(w0+ETA, .93); rm, U, D, _ = march(m, 0, 1e-9, R_, turn=False); f = 1-1/rm**2
        big = (U.mag()[:, 0]*(2/3*f/rm**2+4*m/3/rm+4/3*m*m)+D.mag()[:, 0]*f*(2/3/rm+2/3*m))*(1+1e-9); eta = m-w0; rest = big*(HW/eta)**(N_+1)/(1-HW/eta)*1.001
        sub = np.linspace(-HW, HW, 129); dl = I(np.tile(sub[:-1], (len(w0), 1)), np.tile(sub[1:], (len(w0), 1))); V = C(np.zeros_like(dl.a), np.zeros_like(dl.a)); ex = lambda x: I(x.a[:, None], x.b[:, None])
        for j in range(N_, -1, -1): c_ = g.at(j); V = V*dl+C(ex(c_.r), ex(c_.i))
        l = V.lo()-rest[:, None]; a, b = w0[:, None]+sub[:-1]-1e-12, w0[:, None]+sub[1:]+1e-12
        t0 = K['tail']*(8/3)*(sqrt(2)/2)*(1/(4*r0**4)+1/(2*r0**2))*(1+1e-9)                           # |u| <= sqrt2 (1+r^2)/2
        with np.errstate(all='ignore'):
            z = 1-2/(np.maximum(a, 1e-9)*r0)**2; t = np.where(z > .2, K['far']/(a**2*r0**4*np.sqrt(np.where(z > .2, z, 1)))*(1+1e-9), np.inf)     # |u| bounded by the far wave
        lo.append(np.maximum(l-t0, np.where(np.isfinite(t), l/(1+t), 0))); w1.append(a); w2.append(b); rs.append(rest)
    MEMO[key] = (w, np.vstack(w1), np.vstack(w2), np.vstack(lo), *first[:3], np.concatenate(rs), first[3]); return MEMO[key]
def s03():
    w0, w1, w2, lo, r0, u, d, rest, g = boxes(); ok = lo[1:].min() > 0; h2 = 1/np.maximum(lo[1:], 1e-9)**2*(1+1e-12); top = w2[1:].max(); far = 9/16/(top-1e-9)**4
    i = np.unravel_index(h2.argmax(), h2.shape)
    return ok and h2.max() <= K['cap'] and far <= K['cap'], 'H^2 <= %.5f for w up to %.2f (worst near %.3f), and under 9/(16 w^4) = %.4f past it: never over %.2f. Widest left-out part %.0e' % (h2.max(), top, w1[1:][i], far, K['cap'], rest.max())
def s04():
    k = K['slope']; w0, w1, w2, lo, r0, u, d, rest, g = boxes(); a = lo[1:]**2*(1+k*np.maximum(w1[1:], 0)) >= 1; todo = w2[1:][~a]; w_ = todo.max() if len(todo) else 0.
    # near nought: G = 1 + sum_(n>0) c_n w^n + (8/3) int_R^oo (u - u0) r^-5,  |u/u0 - 1| <= e0 + e1 + 4 sqrt2 w (r-R)/f
    R = r0; f = 1-1/R**2; U0 = (1+R*R)/2; h = HW; pw = h**np.arange(N_+1)/h                          # everything over w
    re = max(0, -g.r.a[0, 1])+sum(g.r.mag()[0, 2:]*pw[2:])
    eta = (u.mag()[0, 1:]*pw[1:]).sum()/U0; w_x = f*((d.mag()[0, 1:]*pw[1:]).sum()/U0+(u.mag()[0, 1:]*pw[1:]).sum()*R/U0**2)
    T0 = .5*(1/(4*R**4)+1/(2*R*R)); T1 = .5*(1/(3*R**3)+1/R); m = re+K['tail']*8/3*((eta+w_x/f*R)*T0+4*sqrt(2)/f*T1)+rest[0]/h
    near0 = k-2*m+min(0, h*(m*m-2*m*k)) > 0                                                          # (1 - m w)^2 (1 + k w) >= 1 on (0, h]
    far = all(9/16/w**4 <= 1+k*w for w in (.72, .8, 1.))
    return bool(near0) and w_ <= h and far, 'H^2 <= 1 + %.2f w: by spans from w = %.4f on; below %.2f by |G| >= 1 - %.2f w' % (k, max(w_, 0), h, m)
def s05():
    w0, w1, w2, lo, *_ = boxes(); s = (np.minimum(1/np.maximum(lo[1:], 1e-9)**2, 9/16/np.maximum(w1[1:], .01)**4)*(w2-w1)[1:]).sum(); top = w2[1:].max(); k = (s+3/16/(top-1e-9)**3)/pi
    return 6*k <= 3.4, 'a field that only grows, at any pace, gives no more than %.3f eps (by the 9/(16 w^4) past w = %.2f)' % (6*k, top), 6*k
# ---------------------------------------------------------------- exact algebra
def s01():
    import sympy as sp
    r, w = sp.symbols('r w', positive=True); u, psi = sp.Function('u')(r), sp.Function('psi')(r); f = 1-1/r**2; L = lambda a: f*sp.diff(a, r); pot = sp.Rational(K['pot']).limit_denominator(100)*f/r**2; R = sp.Rational
    still = (r**2+R(K['still']).limit_denominator(100))/2; a = sp.simplify(sp.diff(L(still), r)-2*still/r**2) == 0 and still.subs(r, 1) == 1
    x = r+sp.log((r-1)/(r+1))/2; b = sp.simplify(f*sp.diff(x, r)-1) == 0
    ph = sp.exp(sp.I*w*x)*(1+sp.I*R(K['phi']).limit_denominator(100)/(w*r)); res = sp.simplify((L(L(ph))+(w**2-pot)*ph)*sp.exp(-sp.I*w*x)+4*sp.I/w*f/r**5) == 0
    upp = sp.solve(sp.diff(f*sp.diff(u, r), r)-2*sp.I*w*sp.diff(u, r)-2*u/r**2, sp.diff(u, r, 2))[0]
    G = u*(-R(4, 3)*w**2-4*sp.I*w/3/r+R(2, 3)*f/r**2)+f*sp.diff(u, r)*(-2*sp.I*w/3+R(2, 3)/r); c = sp.simplify(sp.diff(G, r).subs(sp.diff(u, r, 2), upp)-R(8, 3)*u/r**5) == 0
    p = (1+r**2)/2; g = sp.Function('g')(r); e = sp.simplify((L(L(p*g))+(w**2-2*f/r**2)*p*g)/p-(L(L(g))+2*L(p)/p*L(g)+w**2*g)) == 0
    u1 = (r**3-r**2/2-R(1, 2))/4; d = sp.simplify(sp.diff(f*sp.diff(u1, r), r)-2*u1/r**2-r) == 0
    o = [bool(q) for q in (a, b, res, c, e, d)]
    return all(o), 'still field (r^2+1)/2; x; the far wave\'s leftover -(4i/w) f/r^5; G doesn\'t hang on r; the friction form; first power of w: %s' % o
def s02():
    import sympy as sp
    v, k = sp.symbols('v kappa'); J, q, e = [sp.Function(n)(v) for n in ('J', 'q', 'e')]            # q: R(K,K); e: K_ij K^ij - theta^2
    th = sp.diff(J, v)/J; ray = k*th-(e+th**2)-q                                                     # slope of theta along a light ray
    a = sp.simplify((ray+th**2)*J-(k*sp.diff(J, v)-J*(q+e))) == 0
    m = sp.Matrix(3, 3, lambda i, j: sp.Symbol('m%d%d' % (min(i, j), max(i, j)))); D = sp.Symbol('D'); one = sp.Matrix(3, 3, lambda i, j: D if i == j == 2 else 0)
    Q = lambda M: sp.expand((M*M).trace()-sp.Rational(K['rank']).limit_denominator(9)*M.trace()**2); b = sp.expand(Q(m+one)-Q(m)).coeff(D, 2) == 0 and Q(one) == 0
    s, n, kk = sp.symbols('sigma n kk'); c = sp.expand((-s*(kk-sp.Rational(K['nec']).limit_denominator(9)*n**2)).subs(kk, 0)-s*n**2) == 0     # T(K,K) of the bare sheet, h(K,K) = g(K,K) - (n.K)^2
    # first law: E = 3 pi r^2/(8 G), area 2 pi^2 r^3, kappa = 1/r: dA/A = (8 pi G dE r)/(2 pi^2 r^3)
    r, Gn, dE = sp.symbols('r G dE', positive=True); E = 3*sp.pi*r**2/8/Gn; d = sp.simplify(8*sp.pi*Gn*dE*r/(2*sp.pi**2*r**3)-sp.Rational(K['law']).limit_denominator(100)*dE/E) == 0
    B, S, N = sp.symbols('B S N', positive=True); eps = 4*sp.pi/3*r**3*B**2/2/E; flow = sp.Rational(K['wall']).limit_denominator(100)*sp.pi*r**3*B**2*S/N
    f = sp.simplify(sp.Rational(3, 2)*flow/E/(eps*S/N)) == 6
    o = [bool(x) for x in (a, b, c, d, f)]; return all(o), 'J\'\' = kappa J\' - J(R_KK + K_ij K^ij - theta^2); a pure opening of the strip drops out of the square term; the sheet\'s push gives sigma (n.K)^2; dA/A = 3/2 dE/E; 6 eps S/N: %s' % o
# ---------------------------------------------------------------- the same by ordinary means
def wave(w, L=1, R=None):
    """ingoing size far off for 1 at the edge, by running u out and fitting the far waves (own, not the intervals)"""
    from scipy.integrate import solve_ivp
    LL = L*(L+1); R = R or max(40., 40/w); e = 1e-4; c1 = LL/(2-2j*w); c2 = (LL*c1+LL+6j*w*c1)/(8-4j*w)
    F = lambda r, y: [y[1], (LL*r*y[0]-(2-2j*w*r**3)*y[1])/(r**3-r)]
    s = solve_ivp(F, (1+e, R), [1+c1*e+c2*e*e, c1+2*c2*e], method='DOP853', rtol=1e-11, atol=1e-13).y[:, -1]; u, d = s; f = 1-1/R**2
    # far waves e^{-+ iwx}(1 + a1/r + ...): psi'' = (V - w^2) psi; sum the series in 1/r
    def far(sg):
        c_ = [1+0j]                                                                                  # u = sum c_k r^-k for u e^{sg iwx}; (f u')' + 2 sg i w u' - LL u/r^2 = 0
        for k in range(1, 30): c_.append(((k*(k-1)-LL)*c_[k-1]-(k*(k-3)*c_[k-3] if k > 3 else 0))/(2j*sg*w*k))
        j = np.arange(len(c_)); t = np.abs(np.array(c_)*R**-j.astype(float)); m = min(20, 1+next((q for q in range(1, 29) if t[q+1] > t[q] > 0), 20)); return sum(c_[k]*R**-float(k) for k in range(m)), sum(-k*c_[k]*R**-float(k+1) for k in range(m))
    (i0, i1), (o0, o1) = far(-1), far(1); z = np.exp(2j*w*(R+.5*log((R-1)/(R+1)))); M = np.array([[i0, o0*z], [i1, (o1+2j*w/f*o0)*z]]); A = np.linalg.solve(M, [u, d]); return abs(A[0]), abs(A[1])
def H2(w, L=1): return (gamma(2*L+2)/2**L/gamma(L+1)/2/w**(L+1)/wave(w, L)[0])**2/(4 if L == 1 else 1)
TAB = {}
def tab():
    if not TAB:
        from scipy.interpolate import CubicSpline
        w = np.r_[.004, .01, .02, np.arange(.04, 1.5, .03), np.arange(1.5, 4, .2)]; TAB['f'] = CubicSpline(np.r_[0, w], np.r_[1, [H2(x) for x in w]]); TAB['w'] = w
    return lambda g: np.where(g < 3.8, TAB['f'](np.minimum(g, 3.8)), 9/16/np.maximum(g, 1)**4)
def share(N, kind='even'):
    """N dA/(6 eps A): even climb (S = 1) or soft climb 3x^2 - 2x^3 (S = 6/5, S2 = 12)"""
    n = 200001; z = np.linspace(0, min(4000., 40+40*N), n); w = z/N; h = z/2
    with np.errstate(all='ignore'):
        F = np.where(h > 1e-2, np.sin(h)/h, 1-h*h/6) if kind == 'even' else np.where(z > .05, 12*(np.sin(h)/h-np.cos(h))/np.where(z > 0, z, 1)**2*1., 1-z*z/40)
    return np.trapezoid(tab()(w)*F**2, z)/pi
def s06():
    from scipy.integrate import solve_ivp
    w = np.array([.1, .3, .5, .54, .7]); a = np.array([H2(x) for x in w]); w0, w1, w2, lo, *_ = boxes(); b = []
    for x in w: b.append(max(1/lo[1:][tuple(k)]**2 for k in np.argwhere((w1[1:] <= x) & (w2[1:] >= x))))
    b = np.array(b); v = np.array([.05, .33, .57]); R, u, d, _ = march(v, 3, .1, 10.); inside = True
    for i, x in enumerate(v):                                                                       # the outward spans hold what an ordinary run gives
        e = 1e-4; c1 = 2/(2-2j*x); c2 = (2*c1+2+6j*x*c1)/(8-4j*x); F = lambda r, y: [y[1], (2*r*y[0]-(2-2j*x*r**3)*y[1])/(r**3-r)]
        q = solve_ivp(F, (1+e, R), [1+c1*e+c2*e*e, c1+2*c2*e], method='DOP853', rtol=1e-12, atol=1e-14).y[0, -1]; z = u.at(0); t = 1e-8*abs(q)
        inside &= z.r.a[i]-t <= q.real <= z.r.b[i]+t and z.i.a[i]-t <= q.imag <= z.i.b[i]+t and max(z.r.b[i]-z.r.a[i], z.i.b[i]-z.i.a[i]) < .01*abs(q)
    flux = [wave(x) for x in (.3, .7, 1.5)]; x = .01; n = j = 1; g = lambda q: gamma(q/(n+1))
    pr = 4*x**2*(2*x)**(2*j)/(n+1)**2*(g(j)*g(j+1)*gamma(j+2)/g(2*j+1)/gamma(2*j+2))**2; own = 1/wave(x)[0]**2
    ok = inside and np.all(a <= b) and np.all(b[:4]/a[:4] < 1.03) and all(near(p*p-q*q, 1, 1e-8) for p, q in flux) and near(own, pr, .002) and near(pr, 16/9*x**4, 1e-9)
    return bool(ok), 'H^2 at w = .1 .3 .5 .54 .7: '+' '.join('%.4f' % q for q in a)+', under the outward bounds '+' '.join('%.4f' % q for q in b)+'; the spans hold the ordinary run; what gets in at w = 0.01: %.5g, print\'s formula %.5g = (16/9) w^4' % (own, pr)
def s07():
    from scipy.integrate import solve_ivp
    out, ok = [], True
    for w in (.02, .2, .5, 1.5):
        R = 400.; F = lambda r, y: [y[1], (2*r*y[0]-(2+2j*w*r**3)*y[1])/(r**3-r)]                      # psi = y e^{+iwx}, outgoing
        s = solve_ivp(F, (R, 2.), [1+1j/w/R, -1j/w/R**2], method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True).sol
        for q in (2., 3., 10.): e = K['src']*-.5*log(1-1/q**2); m = abs(s(q)[0]/(1+1j/w/q)); ok &= m <= 1/(1-e)*(1+1e-6); out.append((m, 1/(1-e)))
    return ok, 'source at 2, 3, 10 r: field at the edge over that of a far source at most '+', '.join('%.4f (bound %.4f)' % (max(o[0] for o in out[i::3]), out[i][1]) for i in range(3))
def s08():
    row = []; ok = True; cap = s05()[2]/6
    for N in (.01, 1., 10., 100., 1000.):
        a, b = share(N), share(N, 'soft'); S, S2 = 1.2, 12.; B1 = min(K['cap']*1., cap*N); B2 = min(K['cap']*S, S+K['slope']*sqrt(S*S2)/N, cap*N); ok &= a <= B1*1.001 and b <= B2*1.001; row.append((N, a, B1, b, B2))
    g = {N: 4*a/N*K['ramp'] for N, a, *_ in row}                                                     # energy in over the field's weight; the record: 2.03 at once, 1.947 at 1 beat, 4/N
    ok &= near(g[.01], 2.03, .012) and near(g[1.], 1.947, .005) and near(g[1000.]*1000, 4, .005)
    return bool(ok), 'N dA/(6 eps A): '+' | '.join('N=%g even %.3f (<= %.3f) soft %.3f (<= %.3f)' % q for q in row), row
G4, c, hb, mu0 = 6.6743e-11, 299792458., 1.054571817e-34, 4e-7*pi
ELL, E, B = (0.667e-9, 10.607e-6), (1.05e19, 4.2e17), (2.9e23, 9.1e19); BMAX = (1.28e28, 8.0e23)
def hole(i): G5 = G4*ELL[i]; r = sqrt(8*G5*E[i]/(3*pi*c**4)); return r, r/c, 2*pi**2*r**3*c**3/(4*G5*hb)/log(2), 4*pi/3*r**3*B[i]**2/2/mu0/E[i]
def s09():
    o = [hole(i) for i in (0, 1)]; S, S2 = 1.2, 12.; C_ = lambda N: 6*min(K['cap']*S, S+K['slope']*sqrt(S*S2)/N); out = []
    for i in (0, 1): r, t, bits, eps = o[i]; em = eps*(BMAX[i]/B[i])**2; out.append((eps, em, C_(1e3)*eps/1e3, C_(1e3)*eps/1e3*bits, C_(1e3)*em/1e3, 3.2*eps, 3.2*em, 6*S*eps*bits*t, 6*S*em*bits*t))
    ok = near(out[0][0], 4.6e-18, .01) and near(out[1][0], 1.8e-19, .02) and near(out[0][1], 9e-9, .02)
    return ok, 'eps %.2g; %.2g, at the most %.2g; %.2g | soft climb, 1000 beats: room grows by at most %.2g; %.2g of itself, %.2g; %.2g bits (at the most the plane bears %.2g; %.2g), at any pace %.2g; %.2g (%.2g; %.2g) | under one bit from %.1g; %.1g s on (%.1g; %.1g s)' % sum(zip(*out), ())
def s10():
    """a strip of edge of width w (grown up), energy per area P(v) = q(v)/w in it: J'' = kappa J' - J q/w, J -> 1 late. What it has won: w (1 - J(early))"""
    D = .01; out = []
    for w in (1e3, 1., .1, .02, .0101):
        v = np.linspace(-14, 4, 36001); h = v[1]-v[0]; q = D*np.exp(-v**2/2/.05**2)/.05/sqrt(2*pi)/w; J, P = 1., 0.                                # backwards from late times
        for k in range(len(v)-1, 0, -1): a = P-J*q[k]; Jm, Pm = J-h/2*P, P-h/2*a; J, P = J-h*Pm, P-h*(Pm-Jm*(q[k]+q[k-1])/2)
        out.append(w*(1-J)/D*K['strip'])
    return all(.9 < x <= 1.0005 for x in out) and near(out[0], 1, 1e-3), 'room won per area over (kappa_5/kappa) x energy, strip 1e5 to 1.01 times as wide as what it wins: '+' '.join('%.4f' % x for x in out)
def s11():
    """fields that change from spot to spot: parts L = 2, 3. Slow end by print's low-pace formula"""
    out = []; ok = True
    for L in (1, 2, 3):
        g = lambda q: gamma(q/2); low = (2*L*g(L)*g(L+1)*gamma(L+2)/g(2*L+1)/gamma(2*L+2))**2/(4*L*L)*4**L*4/4*(gamma(2*L+2)/2**L/gamma(L+1)/2)**2/(4 if L == 1 else 1)
        w = np.arange(.06, 1.3+.55*(L-1), .03); v = np.array([H2(x, L) for x in w]); ok &= near(H2(.03, L), low, .02); out.append((L, sqrt(low), v.max()/low, w[v.argmax()]))
    return bool(ok) and near(out[0][1], 1, 1e-9) and all(1 < o[2] < 100 for o in out), 'part L: field at the edge over the still far one, most of H^2 over its slow end, at w: '+' | '.join('L=%d %.3f %.2f %.2f' % o for o in out)
def s12():
    """what is left out, in size. The still shape's 0.313 is the record's (PLANE-1089, p10)"""
    o = [hole(i) for i in (0, 1)]; slip = 9e-16/o[1][1]; a = .313*3*pi**2*3/(2*pi); x = np.linspace(0, 1, 100001); z = 3*x*x-2*x**3; q = 2*a*a*np.trapezoid((2*z*6*x*(1-x))**2, x)/7.2
    far = [sqrt(c**4/(8*pi*G4*b*b/2/mu0)) for b in B+BMAX]; em = [o[i][3]*(BMAX[i]/B[i])**2 for i in (0, 1)]; wide = [3.2*e*pi/2*o[i][0] for i, e in enumerate(em)]
    return near(slip, 1.5e9, .03) and near(a, 4.4, .01), 'beat %.2g; %.2g s. Slip-off at 10.607 um: by e in %.2g beats (record). Square terms over first ones, slow end: some %.0f eps (est.), %.0e; %.0e at the most. Strip won at the plane at most %.1g; %.1g m wide. The field\'s own gravity bends our plane from %.1g; %.1g m on (at the most %.1g; %.1g m)' % (o[0][1], o[1][1], slip, q, q*em[0], q*em[1], *wide, *far)
TESTS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12]
MUT = [('still field without its r0^2', 'still', 0., (s01,)), ('hill of the wave 3f/r^2', 'pot', 3., (s01, s03)), ('far wave 1 + i/(2wr)', 'phi', .5, (s01,)), ('square term with theta^2/3', 'rank', 1/3, (s02,)),
       ('sheet pushes along itself the other way', 'nec', -1., (s02,)), ('first law 2 dE/E', 'law', 2., (s02,)), ('edge takes in half', 'wall', 4/3, (s02,)), ('bound 2.05', 'cap', 2.05, (s03,)), ('slope 2.1', 'slope', 2.1, (s04,)),
       ('what lies past r = 10 counted 30 times', 'far', 30., (s03,)), ('tail near nought counted 3 times', 'tail', 3., (s04,)), ('source bound a tenth', 'src', .1, (s07,)), ('gain half as large', 'ramp', .5, (s08,)), ('strip wins double', 'strip', 2., (s10,))]
if __name__ == '__main__':
    import time
    if '--mutants' in sys.argv:
        n = 0
        for name, key, v, ts in MUT:
            K.update(K0); K[key] = v; bad = []
            for t in ts:
                try: good = t()[0]
                except AssertionError: good = False
                if not good: bad.append(t.__name__)
            n += bool(bad); print('caught' if bad else 'MISSED', name, bad, flush=True)
        K.update(K0); print('%d of %d broken copies caught' % (n, len(MUT))); sys.exit(n != len(MUT))
    bad = 0
    for t in TESTS: t0 = time.time(); o = t(); bad += not o[0]; print(t.__name__, 'ok ' if o[0] else 'BAD', o[1], '[%.1f s]' % (time.time()-t0), flush=True)
    print('all %d hold' % len(TESTS) if not bad else '%d BAD' % bad); sys.exit(bad)
