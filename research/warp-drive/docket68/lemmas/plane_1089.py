#!/usr/bin/env python3.11
"""Our hole, on our plane, in a field on our plane: room and shape (item 1089).   --selftest | --mutants | --full | nothing: the numbers
Units inside: edge radius r = 1, light's pace = 1, field far off B = 1. Pairs: l = 0.667 nm, an example; 10.607 um.
p01 the hole  p02 the field round it  p03 how much of a change gets to the edge  p04 the same in time, other method
p05 room gained by pace  p06 a known exact case: every strip of edge keeps its room  p07 the plane's push sends nothing across
p08 shape equations on that exact case  p09 shape of ours, broad part  p10 all parts  p11 pull of lines that end in it
p12 the most our plane bears  p13 glow  p14 room a joule"""
import os, sys
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(k, "1")
import numpy as np, sympy as sp
from math import pi, sqrt, log, gamma
from scipy.integrate import solve_ivp
from scipy.special import spherical_jn, spherical_yn
G, c, hb, qe, mu0 = 6.6743e-11, 299792458., 1.054571817e-34, 1.602176634e-19, 4e-7*pi
ELL, E, B, LINES = (0.667e-9, 10.607e-6), (1.05e19, 4.2e17), (2.9e23, 9.1e19), (43000, 8600)
K0 = dict(extra=1., wall=1., dirs=5, tl=1., need=8., tens=3., pol=2., echo=105.)
K = dict(K0)
near = lambda a, b, t=.01: abs(a/b-1) <= t
def hole(i):
    G5 = G*ELL[i]; r = sqrt(8*G5*E[i]/(3*pi*c**4)); kT = (K['dirs']-3)*hb*c/(4*pi*r)
    return r, kT, 2*pi**2*r**3*c**3/(4*G5*hb)/log(2), G5
def W(i): return B[i]**2/2/mu0*4*pi/3*hole(i)[0]**3                                # field's weight within the hole's width
def p01():
    o = [hole(i) for i in (0, 1)]
    ok = near(o[0][0], 7.0e-18) and near(o[1][0], 1.76e-16) and all(near(x[2], 1.41e28) for x in o) and all(near(x[2]*log(2), 2/3*E[i]/x[1]) for i, x in enumerate(o))
    return ok, 'r %.3g; %.3g m, r/l %.2g; %.2g, beat %.3g; %.3g s, %.3g; %.3g GeV warm, %.3g; %.3g bits' % sum(zip(*[(x[0], x[0]/ELL[i], x[0]/c, x[1]/qe/1e9, x[2]) for i, x in enumerate(o)]), ())
def p02():
    """still field, even far off, kept to the plane: A_phi = (r^2 + r0^2)/2 sin^2; lines through the edge: twice B pi r0^2"""
    r = sp.symbols('r', positive=True); f = 1-1/r**2; a = (r**2+sp.Rational(K['extra']))/2
    M, Q = sp.symbols('M Q'); g = 1-2*M/r+Q/r**2; res = lambda a: sp.simplify(sp.diff(g*sp.diff(a, r), r)-2*a/r**2)          # tidal-charge hole: r^2-Q holds, r^2 (0905.2730) doesn't
    return sp.simplify(sp.diff(f*sp.diff(a, r), r)-2*a/r**2) == 0 and a.subs(r, 1) == 1 and res(r**2-Q) == 0 and res(r**2) != 0, 'A_phi = (B/2)(r^2 + r0^2) sin^2 th, exact; twice as many lines through the edge as B pi r0^2'
def wave(w, L=1):
    """light's wave of kind L on the plane round the hole; ingoing size 1 at the edge. Gives |in|, |out| far off"""
    R = max(60., 50/w); LL = L*(L+1); e = 1e-6; c1 = 2*LL/(4-4j*w); a = 1+c1*e; b = -1j*w*a+2*e*c1
    def F(r, y): f = 1-1/r**2; a, b = y[0]+1j*y[1], y[2]+1j*y[3]; u, v = b/f, (f*LL/r**2-w*w)*a/f; return [u.real, u.imag, v.real, v.imag]
    s = solve_ivp(F, (1+e, R), [a.real, a.imag, b.real, b.imag], rtol=1e-9, atol=1e-12, method='DOP853').y[:, -1]
    a, b = s[0]+1j*s[1], s[2]+1j*s[3]; z = w*(R+.5*log((R-1)/(R+1))); h = lambda q, k: q*(spherical_jn(L, q)+k*1j*spherical_yn(L, q))
    H1, H2, D1, D2 = h(z, 1), h(z, -1), *(w*(h(z+1e-4, k)-h(z-1e-4, k))/2e-4 for k in (1, -1)); d = H1*D2-H2*D1
    return abs((H1*b-D1*a)/d), abs((a*D2-b*H2)/d)
def T(w): return .75/w**2/wave(w)[0]                                              # field at the edge over the still one; 1 when slow
def p03():
    t = {w: T(w) for w in (.01, .5, 2.)}; k = [wave(w) for w in (.1, 1.)]
    return near(t[.01], 1, .001) and near(t[.5], 1.439, .002) and all(near(a*a-b*b, 1, 1e-6) for a, b in k), 'share at the edge: slow 1.0005, w r = 0.5: %.3f, 2: %.3f; what goes in and out adds up to 1e-6' % (t[.5], t[2.])
def p04(s=2., dx=.02, Rm=90.):
    x = np.arange(-40, Rm, dx); z = np.linspace(-90, np.log(2*Rm), 400000); q = 1+np.exp(z); zz = np.interp(x, q+.5*(z-np.log(q+1)), z); r = 1+np.exp(zz)
    V = np.exp(zz)*(r+1)/r**2*2/r**2; h = lambda u: np.exp(-u*u/2/s/s); g = lambda t: np.where(x > 20, -(t+x)/s/s*h(t+x)-h(t+x)/np.maximum(x, 20), 0)
    dt = dx/2; a0, a1 = g(-60.), g(-60.+dt); tot = 0; k = int(15/dx)
    for _ in range(int(K['echo']/dt)):
        a2 = np.zeros_like(a1); a2[1:-1] = 2*a1[1:-1]-a0[1:-1]+.25*(a1[2:]-2*a1[1:-1]+a1[:-2])-dt*dt*V[1:-1]*a1[1:-1]; tot += (a2[k]-a1[k])**2/dt; a0, a1 = a1, a2
    w = np.linspace(.03, 7/s, 70); F = np.array([T(v) for v in w])**2*(4/3*w**4*s*sqrt(2*pi)*np.exp(-w*w*s*s/2))**2; v = np.trapezoid(F, w)/pi
    return near(tot, v, .002), 'a field pulse, energy over the edge: in time %.5f, by waves %.5f' % (tot, v)
TAB = {}
def gain(N):
    """energy over the edge, in W, for a field brought up evenly within N beats. Edge as a wall of 377 ohm: power (8pi/3) r^4 B'^2/(mu0 c)"""
    if not TAB: w = np.r_[np.linspace(.01, .2, 12), np.linspace(.25, 2, 30), np.linspace(2.2, 6, 12)]; TAB.update(w=np.r_[0, w], T=np.r_[1, [T(v) for v in w]])
    from scipy.interpolate import CubicSpline
    g = np.linspace(1e-6, 6, max(4000, 60*int(N))); return 4*K['wall']*np.trapezoid(CubicSpline(TAB['w'], TAB['T'])(g)**2*np.sinc(g*N/2/pi)**2, g)/pi
def p05():
    g = [gain(N) for N in (.001, 1, 10, 1000)]; out = []
    for i in (0, 1): r, kT, S, _ = hole(i); out.append([(x*W(i), x*W(i)/kT/log(2), x*W(i)/kT/log(2)/S) for x in g]+[4*W(i)/kT/log(2)*r/c])
    ok = near(g[3]*1000, 4, .005) and near(g[1], 1.947, .005) and near(g[0], 2.03, .01) and near(out[0][1][1], 1.9e11, .02) and near(out[1][3][1], 1.55e7, .01)
    return ok, 'at once, 1, 10, 1000 beats: '+' | '.join(', '.join('%.2g J = %.2g bits (%.1g)' % x for x in o[:4])+'; under one bit from %.1g s on' % o[4] for o in out)
def p06():
    L, t, D = sp.symbols('L t D', positive=True); det = L**((D-3)*sp.Rational(2)/(D-3))*L**-2   # th and D-4 more: L^(2/(D-3)) each; phi: L^-2
    b = sp.symbols('b', positive=True); n = (D-3)/(2*(D-2))
    return sp.simplify(det) == 1 and sp.simplify(n.subs(D, 5)-sp.Rational(1, 3)) == 0, 'print\'s hole, lines in all directions, any D: every strip of edge is as large as with no field'
def p07():
    h = sp.diag(-1, 1, 1, 1, 0); k = sp.Matrix([1, 1, 0, 0, 0]); push = -h; u = sp.Symbol('u')  # light ray along the plane; plane's own stress -s h_ab
    lam = sp.diag(-1, 1, 1, 1, 1)
    return (k.T*push*k)[0] == 0 and (k.T*lam*k)[0] == 0 and (k.T*sp.diag(u, 0, u, 0, 0)*k)[0] == u, 'plane\'s push and the bulk\'s bend send nothing over the edge (exact); only what moves does'
# ---- shape: metric -f(1+aY), (1+cY)/f, r^2(1+2kY) on the sphere; equations derived with a program (own/derive.py); 8 pi G5 = 1
def cheb(N):
    x = np.cos(pi*np.arange(N+1)/N); c_ = np.r_[2, np.ones(N-1), 2]*(-1)**np.arange(N+1); X = np.tile(x, (N+1, 1)).T; D = np.outer(c_, 1/c_)/(X-X.T+np.eye(N+1)); return D-np.diag(D.sum(1)), x
def solve(l, S, N=40, p=1, a0=None):
    """A = r^p a(1/r), K = r^p k(1/r). Gives K at the edge and how well the equation that was not used holds"""
    k2 = l*(l+2); D, x = cheb(N); y = np.maximum((x+1)/2, 1e-9); r = 1/y; n = N+1; I = np.eye(n); O = 0*I; R = p*I-np.diag(y)@(2*D); d = lambda v, M: np.diag(v)@M
    s = [S(q) for q in r]; s = {q: np.array([t[q] for t in s]) for q in 'trxT'}; w = r**(-1.*p); f = 1-y*y
    a, k, da, dk = np.hstack([I, O]), np.hstack([O, I]), np.hstack([R, O]), np.hstack([O, R]); C = -a-2*k; Cs = -2*K['tl']*r**2*s['T']*w
    M = [d(1.5*f, da)+d(6-3*y*y, dk)-k2/2*a+(6-2*k2)*k-3*C, -d(f, da+4*dk)+d(1-2*y*y, a)+d(2-y*y, C)]; b = [r**2*s['r']*w+3*Cs, 2*r*f*s['x']*w-(2-y*y)*Cs]
    if a0 is not None: e = np.zeros((1, 2*n)); e[0, N] = 1e3; M.append(e); b.append([1e3*a0])
    u = np.linalg.lstsq(np.vstack(M), np.concatenate(b), rcond=None)[0]; A, k_ = u[:n], u[n:]; Cv = C@u+Cs; d1 = R@k_
    return k_[0], np.abs(3*f*(R@d1-d1)-1.5*f*(R@Cv)+(12-9*y*y)*d1+(6-2*k2)*k_-(k2/2+3)*Cv-r**2*s['t']*w)[3:-3].max()
gl, wt = np.polynomial.legendre.leggauss(60); Sn = np.sqrt(1-gl*gl)
def fld(r): return (1+K['extra']/r**2)*gl, -Sn, 1-1/r**2                           # B_r, B_th over root f, f
def p08():
    """lines in all directions (print's exact metric, small field, kappa = 8 pi G u/3): K at the edge is kappa/2"""
    z = (gl+1)/2; s = 1-z; Y = z-s; N = 2*pi**2/3; I = lambda g: pi**2*(wt*g).sum()
    def S(r):
        f = 1-1/r**2; P = (z+f*s)/2; a, b, e = 2*(s-z)+2/3*Y, -2+2/3*Y, 2+2/3*Y
        return dict(t=I(-P*Y)/N, r=I((f*s-P)*Y)/N, x=I(-4*r*z*s)/(8*N), T=I((z-P)*a+(z+f*s-P)*b-P*e)/(80/3*N))
    k, res = solve(2, S, 24, 2, -1/12)
    return near(12*k, 1, 1e-6) and res < 1e-6, 'shape equations on the exact case: %.8f (1 wanted), unused equation holds to %.0e' % (12*k, res)
x, y_, z, w_ = V = sp.symbols('x y z w'); rho2 = x*x+y_*y_
monos = lambda d: [(a, b, d-a-b) for a in range(d+1) for b in range(d+1-a)]
integ = lambda a, b, e: 2*pi*gamma(a+1)*gamma(b+.5)*gamma(e+.5)/gamma(a+b+e+2)
def null(P, cs): return sp.Matrix([[sp.Poly(e, *cs).coeff_monomial(q) for q in cs] for p in P for e in sp.Poly(sp.expand(p), *V).coeffs()]).nullspace()
on = lambda e: np.broadcast_to(sp.lambdify((x, z), sp.expand(e).subs({y_: 0, w_: 0}), 'numpy')(Sn, gl), gl.shape).astype(float)
def scalar(l, N=40):
    """parts that are slopes of a function: changes of the waist, of a circle over the poles along the plane, of one off the plane"""
    ms = monos(l//2); cs = sp.symbols('c0:%d' % len(ms)); k2 = l*(l+2); G_ = np.array([[integ(a+A, b+B_, d+D) for A, B_, D in ms] for a, b, d in ms]); out = np.zeros(3); got = []
    P = sum(q*rho2**a*z**(2*b)*w_**(2*d) for q, (a, b, d) in zip(cs, ms))
    for n in null([sum(sp.diff(P, v, 2) for v in V)], cs):
        v = np.array([float(q) for q in n])
        for u in got: v = v-u*(u@G_@v)
        v = v/sqrt(v@G_@v); got.append(v); p = P.subs(dict(zip(cs, v))); Y = on(p); dY = gl*on(sp.diff(p, x))-Sn*on(sp.diff(p, z)); add = (k2/3-l)*Y
        a = gl**2*on(sp.diff(p, x, 2))+Sn**2*on(sp.diff(p, z, 2))-2*Sn*gl*on(sp.diff(p, x, z))+add; b = on(sp.diff(p, y_, 2))+add
        def S(r):
            Br, Bt, f = fld(r); I = lambda g: 2*pi*(wt*g).sum()/r; q = (Br**2+f*Bt**2)/2
            return dict(t=I(-q*Y), r=I((f*Bt**2-Br**2)/2*Y), x=I(-Br*Bt*r*dY)/k2, T=I((Br**2-f*Bt**2)/2*a+q*b)/(2/3*k2*(k2-3)))
        k, _ = solve(l, S, N); t = np.arange(4*l)*pi/(4*l); ev = lambda X, Z, W_: np.mean(sum(q*X**(2*a)*Z**(2*b)*W_**(2*d) for q, (a, b, d) in zip(v, ms)))
        out += k*np.array([ev(1., 0., 0.), ev(np.sin(t), np.cos(t), 0.), ev(np.sin(t), 0., np.cos(t))])
    return out
def Qn(n, X):
    import mpmath as mp; mp.mp.dps = 30; X = mp.mpf(X); return float(mp.legenq(n, 0, X, type=3).real) if X < 1e3 else float(mp.fac(n)**2*2**n/mp.fac(2*n+1)/X**(n+1))
def pure(l):
    """parts that are no slopes: amplitude at the edge = int Q_(l/2)(2 r^2-1) 2 t(r) r^3 dr. Gives waist, poles"""
    m0, m1 = monos(l//2), monos(l//2-1); cs = sp.symbols('c0:%d' % (3*len(m0)+4*len(m1))); i = iter(cs); pol = lambda ms: sum(next(i)*rho2**a*z**(2*b)*w_**(2*d) for a, b, d in ms)
    a, e, g = pol(m0), pol(m0), pol(m0); b, q, d, m = (pol(m1) for _ in range(4)); xx = (x, y_)
    H = sp.Matrix(4, 4, lambda r, s: (a*int(r == s)+b*xx[int(r)]*xx[int(s)]) if r < 2 and s < 2 else {(2, 2): e, (3, 3): g, (2, 3): m*z*w_, (3, 2): m*z*w_}.get((int(r), int(s)), 0) if min(r, s) > 1 else xx[int(min(r, s))]*(q*z if max(r, s) == 2 else d*w_))
    P = [H.trace()]+[sum(V[k]*H[k, j] for k in range(4)) for j in range(4)]+[sum(sp.diff(H[k, j], V[k]) for k in range(4)) for j in range(4)]+[sum(sp.diff(H[r, s], v, 2) for v in V) for r in range(4) for s in range(r, 4)]
    Hs = [H.subs(dict(zip(cs, n))).subs(y_, 0) for n in null([p for p in P if sp.expand(p) != 0], cs)]
    ip = lambda A, B_: sum(float(co)*integ(*(t/2 for t in mm)) for mm, co in sp.Poly(sp.expand(sum(A[r, s]*B_[r, s] for r in range(4) for s in range(4))), x, z, w_).terms())
    M = np.array([[ip(A, B_) for B_ in Hs] for A in Hs]); J, q1, q2 = [], [], []; ss, ww = np.polynomial.legendre.leggauss(40); ss = (ss+1)/2; yy = 1-ss**2; Qv = [Qn(l//2, 2/v**2-1) for v in yy]
    for A in Hs:
        hx, hz, hxz, hy = on(A[0, 0]), on(A[2, 2]), on(A[0, 2]), on(A[1, 1]); tt = gl**2*hx+Sn**2*hz-2*Sn*gl*hxz
        def t(r): Br, Bt, f = fld(r); return 2*pi*(wt*((Br**2-f*Bt**2)/2*tt+(Br**2+f*Bt**2)/2*hy)).sum()/r
        J.append(sum(ww[i]*ss[i]*Qv[i]*2*t(1/yy[i])/yy[i]**5 for i in range(40) if yy[i] > 1e-3)); q1.append(float(A[1, 1].subs({x: 1, z: 0, w_: 0}))/2); q2.append((wt/Sn*tt).sum()/pi/2)
    am = np.linalg.solve(M, J); return am@q1, am@q2
def p09():
    s = scalar(2); u = pure(2)
    return near(s[1], 2/9, .001) and abs(s[0]) < 2e-4 and near(s[2], -s[1], .002) and abs(u[0]) < 2e-4, 'broad part, in 8 pi G5 B^2 r/(mu0 c^4): waist %.5f, over the poles %.5f (2/9), off the plane %.5f; pure part %.0e' % (s[0], s[1], s[2], abs(u[0]))
SUM = {}
def p10(top=12, full=4):
    a = {l: scalar(l) for l in range(2, top+1, 2)}; u = {l: pure(l) for l in range(4, full+1, 2)}; A = a[top][1]*top**2; tail = A*sum(1/l**2 for l in range(top+2, 4000, 2)); s = sum(v[1] for v in a.values())+tail
    SUM['s'] = s; fac = [s*16*pi*hole(i)[3]*B[i]**2/2/mu0*hole(i)[0]/c**4 for i in (0, 1)]
    return near(s, .313, .01) and max(abs(v[0]) for v in a.values()) < 2e-4 and max(abs(q) for v in u.values() for q in v) < 2e-4, \
        'all parts: %s, rest %.3f, sum %.3f; the pure ones and the waist nought. Poles\' circle over waist at the record\'s fields %.2g; %.2g longer' % (', '.join('%.4f' % v[1] for v in a.values()), tail, s, *fac)
def sig(i): return K['tens']*c**4/(4*pi*hole(i)[3]*ELL[i])                          # our plane's own push, J/m^3
def p11():
    out = []
    for i in (0, 1):
        r, _, _, G5 = hole(i); need = r*c**4/(K['need']*G5); flux = LINES[i]*2*pi*hb/qe
        out.append((flux/(4*pi*r*r), need, flux*B[i]/mu0/need, 4*pi*r*r*2*mu0*sig(i)/mu0/need, 4*pi*r*r*sqrt(2*mu0*sig(i))*qe/(2*pi*hb), 2*3*130*2*.587*r/ELL[i]))
    ok = near(out[0][0], B[0]) and near(out[1][0], B[1]) and near(out[0][3], 48*hole(0)[0]/ELL[0], 1e-9) and near(out[0][3], 5.04e-7) and near(out[1][3], 8.0e-10) and near(out[0][5], 9.6e-6, .02) and near(out[1][5], 1.5e-8, .03) and max(out[0][2:4]+(out[0][5],)) < 1e-5
    return ok, 'pull asked %.2g; %.2g N. Lines give of it: fewest %.1g; %.1g, as many as the plane bears %.2g; %.2g (%.1e; %.1e lines), a long hole that has drunk them for 130 beats %.2g; %.2g' % sum(zip(*[o[1:] for o in out]), ())
def p12():
    m = [(sqrt(2*mu0*sig(i)), B[i]/sqrt(mu0*sig(i)), SUM.get('s', .313)*12*hole(i)[0]/ELL[i], 4*.508*sig(i)*4*pi/3*hole(i)[0]**3/E[i]*1.5) for i in (0, 1)]
    return near(m[0][0], 1.28e28) and near(m[1][0], 8.0e23) and near(m[0][2], 3.9e-8, .03) and near(m[1][3], 4.3e-11, .03), 'at the strongest the plane bears, %.2g; %.2g T (b at the record %.1e; %.1e): longer by %.1g; %.1g, room more by %.1g; %.1g even if brought up at once' % sum(zip(*m), ())
def p13():
    P = 0
    for L in range(1, 5): w = np.linspace(.05, 3., 40); P += K['pol']*(2*L+1)/(2*pi)*np.trapezoid([v/wave(v, L)[0]**2/np.expm1(2*pi*v) for v in w], w)
    out = []
    for i, kinds in ((0, 58), (1, 30)): r, kT, S, _ = hole(i); Pw = P*hb*c*c/r**2; N = sqrt(4*W(i)*c/(kinds*Pw*r)); out.append((Pw, N, N*r/c, E[i]/(2*kinds*Pw)))
    return near(P, 27.1*4*3.371e-5, .01), 'glow in light %.5f hb c^2/r^2 (print 27.1 x 1.348e-4), %.1g; %.1g W; with all kinds (est.) it takes more room than the field gives from %.1g; %.1g beats on, %.0e; %.0e s; gone in %.0f; %.0f s' % ((P,)+sum(zip(*out), ()))
def p14():
    o = [(1/hole(i)[1]/log(2), E[i]*(2**(2/3)-1)) for i in (0, 1)]
    return near(o[0][0], 2.01e9) and near(o[1][0], 5.07e10), 'room a joule that crosses the edge: %.2g; %.2g bits; twice the room asks %.2g; %.2g J' % (o[0][0], o[1][0], o[0][1], o[1][1])
TESTS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14]
MUT = [('field without its r0^2', 'extra', 0., (p02, p09)), ('edge as a wall half as stiff', 'wall', 2., (p05,)), ('warmth of a hole in four directions', 'dirs', 4, (p01, p14)),
       ('pull asked half as large', 'need', 16., (p11,)), ('our plane\'s push twice as large', 'tens', 6., (p12,)), ('echo of the far wall counted', 'echo', 130., (p04,)), ('field\'s slanting push left out of the shape', 'tl', 0., (p08, p09)), ('light with one way to swing', 'pol', 1., (p13,))]
if __name__ == '__main__':
    import time
    if '--mutants' in sys.argv:
        n = 0
        for name, key, v, ts in MUT:
            K.update(K0); K[key] = v; bad = [t.__name__ for t in ts if not t()[0]]; n += bool(bad); print('caught' if bad else 'MISSED', name, bad)
        K.update(K0); print('%d of %d broken copies caught' % (n, len(MUT))); sys.exit(n != len(MUT))
    bad = 0
    for t in TESTS:
        t0 = time.time(); ok, s = t(14, 6) if t is p10 and '--full' in sys.argv else t(); bad += not ok; print(t.__name__, 'ok ' if ok else 'BAD', s, '[%.0f s]' % (time.time()-t0), flush=True)
    print('all %d hold' % len(TESTS) if not bad else '%d BAD' % bad); sys.exit(bad)
