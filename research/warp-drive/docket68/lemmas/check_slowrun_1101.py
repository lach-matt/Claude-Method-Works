#!/usr/bin/env python3.11
"""Second reader's own sums on SLOWRUN-1101.md (item 1101).   --selftest | --mutants   (nothing: both; run with -B)
Own code; nothing is taken from the page's program. Units r = c = mu0 = 1 (a beat = r/c). Pairs: l = 0.667 nm; 10.607 um.
k01 run with a clock  k02 the most at any pace  k03 overshoot  k04 still shape, all five of Einstein's equations
k05 third kind  k06 pull on a hole moved off, two ways  k07 its sign for any field  k08 the record's hold, the same one
k09 push, warmth and the field that holds  k10 our plane's thickness  k11 how late the field may come  k12 a field in a layer
k13 the shear's room  k14 no strip loses room  k15 uneven fields  k16 the two pages and the old number in the record"""
import math, os, re, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
sys.dont_write_bytecode = True
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.integrate import solve_ivp, quad
from scipy.special import eval_jacobi
pi = math.pi; HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = HERE+os.sep
G, c, hb, qe, mu0 = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 4e-7*pi; lP = math.sqrt(G*hb/c**3)
K0 = dict(hill=2., tens=1., third=1., tide=1., net=.4, warm=1., wide=1., push=1., layer=1., six=6., part=-1., up=0, width=121); K = dict(K0)
near = lambda a, b, t=.01: abs(a/b-1) <= t
RAMP, SOFT = (lambda y: y), (lambda y: y*y*(3-2*y))
# ---------------------------------------------------------------- light on the plane round the hole
def radius(x):
    lo, hi = np.zeros_like(x)-80., np.log(np.maximum(x, 0)+5.)
    for _ in range(70): m = .5*(lo+hi); d = np.exp(m); up = 1+d+.5*(m-np.log(2+d)) < x; lo = np.where(up, m, lo); hi = np.where(up, hi, m)
    return 1+np.exp(lo), np.exp(lo)
def clock(N, s, R=30., h=.05, rest=80.):
    """a shell at R brings the field up; its current is set so that with no hole the field there would be s(t/N). Returns the edge's field / B r^2 and its
    sum of squares of the rate, times N"""
    X = R+.5*math.log((R-1)/(R+1)); end = N+rest+R; i0 = int((X+12)/h); n = i0+int((.5*end+5)/h); r, d = radius(X+(np.arange(n)-i0)*h); V = K['hill']*d*(r+1)/r**4
    a, b, q, g, out = np.zeros(n), np.zeros(n), 0., math.exp(-h/R), []
    for k in range(int(end/h)):
        m = .5*(b[2:]+b[:-2]); w = np.empty(n); w[1:-1] = 2*m-a[1:-1]-h*h*V[1:-1]*m; w[i0] += h*1.5*R*q; q = g*q+(1-g)*s(min(max((k+.5)*h/N, 0), 1)); w[0], w[-1] = b[1], b[-2]; a, b = b, w; out.append(w[2])
    e = np.array(out); return e, (np.diff(e)**2).sum()/h*N
def k01():
    page = {(3, 0): 1.127, (3, 1): 1.046, (10, 0): 1.160, (10, 1): 1.348, (100, 0): 1.017, (100, 1): 1.007}; me = {q: clock(q[0], (RAMP, SOFT)[q[1]])[1]/(1, 1.2)[q[1]] for q in page}
    return all(near(me[q], page[q], .004) for q in page), 'energy into the hole over the wall rule, ramp; smooth, N = 3, 10, 100: '+', '.join('%.3f' % x for x in me.values())
def reach(w):
    """edge field over its still value at pace w, squared"""
    def F(x, y): r = y[4]; f = 1-1/r**2; q = K['hill']*f/r**2-w*w; return [y[2], y[3], q*y[0], q*y[1], f]
    x0, xe = -9., max(60., 40/w); y = solve_ivp(F, (x0, xe), [math.cos(w*x0), -math.sin(w*x0), -w*math.sin(w*x0), -w*math.cos(w*x0), float(radius(np.array([x0]))[0][0])], rtol=1e-9, atol=1e-11, method='DOP853').y[:, -1]
    r, u, v = y[4], y[0]+1j*y[1], y[2]+1j*y[3]; p = np.exp(1j*w*xe); o = p*(1+1j/(w*r)); od = 1j*w*o-1j*p/(w*r*r)*(1-1/r**2); i, id_ = np.conj(o), np.conj(od)
    return (.75/w**2/abs((u*od-v*o)/(i*od-id_*o)))**2
def k02():
    w = np.linspace(.5, .57, 15); h = [reach(x) for x in w]; i = int(np.argmax(h)); return near(h[i], 2.096, 5e-4), 'most over the wall rule %.4f, at %.3f c/r; slow %.4f' % (h[i], w[i], reach(.03))
def k03():
    m = {(N, j): (lambda e: e.max()/e[-1])(clock(N, s)[0]) for N in (3, 10, 100) for j, s in enumerate((RAMP, SOFT))}
    return 1.25 < m[3, 0] < m[3, 1] < 1.30 and 1.08 < m[10, 0] < m[10, 1] < 1.13 and m[100, 1] < 1.003, 'the edge\'s FIELD at its most, over its end value: 3 beats %.3f; %.3f, 10 beats %.3f; %.3f, 100 beats %.3f; %.3f' % tuple(m.values())
# ---------------------------------------------------------------- the still shape
gx, gw = np.polynomial.legendre.leggauss(60); SB = np.sin((gx+1)*pi/4); CB = np.cos((gx+1)*pi/4)
def harm(L, m, z):
    """part (L, m) on our plane: z along the lines; with two slopes in z"""
    n = (L-m)//2; x = 1-2*z*z; J = lambda k: eval_jacobi(n-k, m+k, k, x)*math.prod(n+m+1+i for i in range(k))/2**k if n >= k else 0*z
    P, P1, P2 = J(0), J(1)*(-4*z), J(2)*16*z*z-4*J(1); a = z**m; b = m*z**(m-1) if m else 0*z; d = m*(m-1)*z**(m-2) if m > 1 else 0*z
    return a*P, b*P+a*P1, d*P+2*b*P1+a*P2
def norm(L, m): return 2*pi*(pi if m else 2*pi)*np.sum(gw*pi/4*SB*CB*SB**(2*m)*eval_jacobi((L-m)//2, m, 0, 1-2*SB**2)**2)
def push(L, m):
    """the field's stress on the plane, B_r = X cos, B_th = -Y sin, X = 1+1/r^2, Y^2 = 1-1/r^2, taken apart: shares of X^2, Y^2, X"""
    k, z, s2 = L*(L+2), gx, 1-gx*gx; S, A, B = harm(L, m, z); N = norm(L, m); I = lambda q: 2*pi*np.sum(gw*q)/N; a, b = s2*B-z*A, -z*A; q = 2/3*k*(k-3)
    return [(I(z*z*S)/2, I(s2*S)/2, 0), (-I(z*z*S)/2, I(s2*S)/2, 0), (0, 0, K['tens']*I(-z*s2*A)/k), (I(z*z*S)/3, 0, 0), (I(z*z*(a+b)/2+k/3*z*z*S)/q, I(s2*(b-a)/2)/q, 0)]
def radial(L, n):
    """-f(1+H S)dt2 + (1+J S)dr2/f + r2(1+Q S)dO3: tt, rr, r-angle, angles (even), angles (slope) of Einstein's law, by own derivation (work/shape_derive.py);
    five equations for three functions, all asked for at once; still, regular at the edge, no growth far off but the field's own"""
    k = L*(L+2); x = .5*(1-np.cos(pi*(np.arange(3*n)+.5)/(3*n))); r = 1/x; o = 0*x; B = [Ch.Chebyshev.basis(j, domain=[0, 1]) for j in range(n)]; C = lambda v: v[:, None]
    T, T1, T2 = [np.array([b.deriv(d)(x) if d and j >= d else (b(x) if not d else o) for j, b in enumerate(B)]).T for d in (0, 1, 2)]; W = (C(r)*T, T-C(x)*T1, C(x**3)*T2)
    row = lambda h, j, q, den: np.hstack([sum(C(a)*u for a, u in zip(v, W)) for v in (h, j, q)])/C(den)
    M = [row((-k*r**3+k*r, 3*r**4-3*r**2, r**5-2*r**3+r), (o, 1-r**2, o), (o, 3*r**2-3, o), 2*r**5), row((o, o-3, r-r**3), (k*r, 3*r**2-2, o), (o, 3-6*r**2, 3*r-3*r**3), 2*r*(r*r-1)),
         row((r*r/2-1, (r-r**3)/2, o), (r*r-.5, o, o), (o, r-r**3, o), r*(r*r-1)), row((k*r, 3-3*r*r, o), (k*r+12*r, 3*r*r-3, o), (4*k*r-12*r, 12-18*r*r, 3*r-3*r**3), 6*r), row((o-.5, o, o), (o-.5, o, o), (o-.5, o, o), o+1)]
    f = 1-x*x; wt = (r, f*r, f, x, x); src = (f*x, x/f, o+1, r, r); g = ((1+x*x)**2, f, 1+x*x); M = np.vstack([C(w)*m for w, m in zip(wt, M)]); P = np.linalg.pinv(M, rcond=1e-13)
    def solve(p): b = np.hstack([wt[i]*src[i]*sum(p[i][j]*g[j] for j in range(3)) for i in range(5)]); u = P@b; return u[2*n:].sum(), np.abs(M@u-b).max()/np.abs(b).max()
    return solve
MEM = {}
def circles(L, n=34):
    """change of four circles: along the lines on our plane; the waist; across the lines and off our plane; over the field's poles and off our plane. And the shear"""
    key = (L, n, K['tens'])
    if key in MEM: return MEM[key]
    so, t, out, bad, sh = radial(L, n), (np.arange(200)+.5)*pi/100, np.zeros(4), 0, 0; k = L*(L+2)
    for m in range(0, L+1, 2):
        q, e = so(push(L, m)); bad = max(bad, e); a = harm(L, m, np.cos(t))[0].mean(); out += q/2*np.array([a, harm(L, m, np.zeros(1))[0][0], a*(-1)**(m//2), harm(L, m, np.ones(1))[0][0]*(m == 0)]); sh += (k-3)/k*(q/2)**2*norm(L, m)/2/pi**2
    MEM[key] = out, bad, sh; return MEM[key]
def k04(top=20):
    R = [circles(L) for L in range(2, top+1, 2)]; S = np.cumsum([x[0] for x in R], 0); bad = max(x[1] for x in R); q = S[:, 2]
    while len(q) > 1: q = (q[1:]+q[:-1])/2
    tail = R[-1][0][0]*(top+1)**2*sum(1/(L+1)**2 for L in range(top+2, 20001, 2)); along = S[-1, 0]+tail
    return bad < 1e-8 and near(S[0, 0], 8*(1+8*math.log(2))/75/pi, 1e-6) and near(q[0], -pi/16, 2e-4) and near(along, .3148, .01) and np.abs(S[:, [1, 3]]).max() < 1e-7, \
        'broad part %.6f; along the lines %.4f; ACROSS the lines and off our plane %.5f (-pi/16 = %.5f); waist and the circle over the field\'s poles off our plane %.0e; five equations met to %.0e' % (S[0, 0], along, q[0], -pi/16, np.abs(S[:, [1, 3]]).max(), bad)
def k05():
    """L = 2, the part that is no slope: its push on the plane is -(8/45)X^2 + (16/15)Y^2, its value at the edge int Q_1(2r^2-1) (push) r^2 dr"""
    Q = lambda y: y/2*math.log((y+1)/(y-1))-1 if y < 30 else sum(1/((2*k+3)*y**(2*k+2)) for k in range(12)); F = lambda t: Q(2/t**2-1)*(-8/45*(1+t*t)**2+K['third']*16/15*(1-t*t))/t**4
    a = quad(F, 1e-9, 1, limit=200, epsabs=1e-11)[0]; b = quad(lambda t: abs(F(t)), 1e-9, 1, limit=200)[0]; return abs(a) < 1e-6*b, 'third kind at the edge, L = 2: %.0e of what its parts come to (so nought)' % abs(a/b)
# ---------------------------------------------------------------- the pull
def sheet(th=None, z0=None, R=200.):
    """a plane with a push, bent by the hole: it meets the edge at the angle th, or passes at z0 clear of it. Offset far off, and the field's energy change / (B^2 r^3/mu0)"""
    def F(s, y):
        r, h, a, p, v = y; q = math.sqrt(1-1/r**2); b = r*math.cos(h); return [q*math.cos(a), math.sin(a)/r, -math.sin(a)*q*((1/r**3)/q**2+2/r)-2*math.cos(a)*math.tan(h)/r-q/r*math.sin(a), v/q, 2*q*p/b**2]
    e = 1e-4
    if th is not None: b = math.cos(th); y = [1+e*e/2, th-math.tan(th)*e*e/2, -math.tan(th)*e, 1+e*e/2/b**2, e*e/b**2]
    else: q = math.sqrt(1-1/z0**2); k = (q*((1/z0**3)/q**2+2/z0)+q/z0)/3; y = [z0+q*k*e*e/2, pi/2-e/z0, -pi/2+k*e, e*e, 2*e*q]
    ev = lambda s, y: y[0]-R; ev.terminal = True; r, h, a, p, v = solve_ivp(F, (e, 3*R), y, method='DOP853', rtol=1e-12, atol=1e-14, events=ev).y[:, -1]
    q = math.sqrt(1-1/r**2); b, z = r*math.cos(h), r*math.sin(h); dz = q*math.cos(a)*math.sin(h)+math.cos(h)*math.sin(a); db = q*math.cos(a)*math.cos(h)-math.sin(h)*math.sin(a)
    return z+b*dz/db, pi/3*b**4*(v/p-(1-1/b**2)*2*b/(b*b+1))
def k06():
    k = K['tide']*quad(lambda y: 2*(1+y*y)**2, 0, 1)[0]*4*pi/3; a = [sheet(th=t) for t in (.1, .2)]; b = [sheet(z0=z, R=800.) for z in (5., 5.2)]; far = (b[1][1]-b[0][1])/(b[1][0]-b[0][0])
    lo, hi = 1., 60.; G_ = lambda R, q: 1-1/R+2/3*(1-R**-3)+.2*(1-R**-5)-q*28/15; out = [__import__('scipy.optimize', fromlist=['brentq']).brentq(G_, lo, hi, args=(q,)) for q in (.5, .9)]
    return near(k, 224*pi/45, 1e-9) and near(out[0], 1.455, .01) and all(near(u/x**2, k/2, .006) for x, u in a) and near(far, 3*pi**2/4, .015), 'pull %.4f B^2 r d/mu0 = 224 pi/45 = (112/15) eps E d/r^2; by bent planes at d = %.2f; %.2f r: %.3f; %.3f (half of it %.3f); far off even, %.2f (3 pi^2/4 = %.2f); half of it comes from within %.2f r, nine tenths from within %.1f r' % (k, a[0][0], a[1][0], *[u/x**2 for x, u in a], k/2, far, 3*pi**2/4, *out)
def k07():
    g = np.random.default_rng(1); low = 9.
    for _ in range(2000):
        B, E = g.normal(size=3), g.normal(size=3)*g.integers(0, 2); T = lambda i, j: (B@B+E@E)/2*(i == j)-B[i]*B[j]-E[i]*E[j]; w = (B@B+E@E)/2-K['tide']*T(0, 0)+T(1, 1)+T(2, 2); low = min(low, w); ok = abs(w-2*(B[0]**2+E[0]**2)) < 1e-9
        if not ok: return False, 'not 2(B_r^2+E_r^2)'
    return low >= 0, 'weight, pulls and pushes against the tides come to 2(B_r^2 + E_r^2) for 2,000 fields by lot, moving ones too: never a push (first order in d)'
# ---------------------------------------------------------------- the record's hold
def hole(l, bits=1.4e28): r = (2*bits*math.log(2)*lP**2*l/pi**2)**(1/3); s = 3*c**4/(4*pi*G*l*l); return dict(l=l, r=r, s=s, E=3*pi*r*r*c**4/(8*G*l), kT=hb*c/(2*pi*r)*K['warm'], u=s*r**3, n=bits)
own = lambda h, w=None: K['push']*(2*lP*h['l']/h['r']**2 if w is None else .8*(w*K['wide']/h['r'])**2)        # READ: BEND-887/1020 (15 least lengths), 1042; in 4 pi sigma r d
bend = lambda h: pi/8*h['r']/h['l']; pull = lambda h, B: 112/45*B*B/2/mu0/h['s']; field = lambda h, x: math.sqrt(x*h['s']*45/112*2*mu0); pace2 = lambda h, x: 4*pi*h['u']*x/h['E']
quanta = lambda h, x: 15*pi/4*h['u']*x*x/h['kT'] if x > 0 else 0.; ask = lambda h: math.sqrt(math.log(.042*h['n'])*h['kT']/(15*pi/4*h['u']))
SM, LA = .667e-9, 10.607e-6
def k08():
    k = math.sqrt(224/45/(4*K['net'])); h, b = hole(LA), hole(LA, 2.5e28); two = (field(h, ask(h)), field(h, ask(h)+own(h)-bend(h))); big = (field(b, ask(b)), field(b, ask(b)+own(b)-bend(b))); s = hole(SM); sm = (field(s, ask(s)), field(s, ask(s)+own(s)))
    return near(k, 1.7638, 1e-4) and near(two[0], 9.1e19/k, .01) and near(two[1], 1.3e20/k, .02) and near(sm[0], 2.9e23/k, .01) and near(sm[1], 4.2e23/k, .01) and near(big[0], 4.3e19, .01) and near(big[1], 6.2e19, .01), \
        'net lines hold as an even field of 1/%.4f of theirs: the record\'s 0.9 to 1.3e20 T at the edge are %.3g to %.3g T far off for 1.4e28 bits; %.3g to %.3g for 2.5e28; small l %.3g to %.3g' % (k, *two, *big, *sm)
def k09():
    h = hole(LA); p = own(h)-bend(h); g = hole(LA, 1.4e28/2**1.5); half = field(g, own(g)+ask(g)-bend(g)); q = [quanta(h, pull(h, B)-p) for B in (5.5e19, 6e19, 7.45e19)]; s = hole(SM)
    return near(field(h, p), 5.36e19, .005) and q[0] < .5 and 3 < q[1] < 6 and near(q[2], math.log(.042*h['n']), .03) and near(1/math.sqrt(pace2(h, p)), 1.46e9, .01) and near(quanta(s, bend(s)-own(s)), 4936, .01) and near(half, 1.05e20, .01), \
        'push and pull even at %.3g T; the hollow there is 0, at 5.5e19 T %.1f, 6e19 %.1f, 7.45e19 %.0f quanta of the hole\'s warmth deep, and the write asks %.0f; slip by e in %.3g beats; at the small l the bend alone: %.0f quanta; once half the weight has glowed away it takes %.3g T' % (field(h, p), *q, math.log(.042*h['n']), 1/math.sqrt(pace2(h, p)), quanta(s, bend(s)-own(s)), half)
def k10():
    h, s = hole(LA), hole(SM); w = h['r']*math.sqrt(own(h)/.8); t = own(h, 4e-20)
    return near(w, 2.07e-20, .01) and near(field(h, t-bend(h)), 1.04e20, .01) and near(field(h, t+ask(h)), 1.16e20, .01) and field(s, own(s, 4e-20)) > 1e25, 'thickness behind 5.4e19 T: %.3g m; at 4e-20 m (the most that is left) %.3g, with warmth %.3g T, slip by e in %.2g beats; small l then %.2g T' % (w, field(h, t-bend(h)), field(h, t+ask(h)), 1/math.sqrt(pace2(h, t)), field(s, own(s, 4e-20)))
def k11():
    h = hole(LA); p = own(h); t0 = 1/math.sqrt(pace2(h, p)); d0 = math.sqrt(h['kT']/(4*pi*h['u']*p))
    def most(B, N, d, far=30.):
        x = pull(h, B)+bend(h); ev = lambda t, y: abs(y[0])-1; ev.terminal = True; s = solve_ivp(lambda t, y: [y[1], -8/pi*h['r']/h['l']*t0*y[1]+((p-x*SOFT(min(t*t0/N, 1))**2)*y[0]+4/15*y[0]**3)/p], (0, N/t0+far), [d, 0], rtol=1e-8, atol=1e-16, events=ev, max_step=.2); return np.abs(s.y[0]).max()
    g = [most(9.1e19, N, 1e-9)/1e-9 for N in (1e9, 3e9, 1e10)]; late = []
    for B in (7.45e19, 9.1e19):
        lo, hi = 1e9, 1e11
        for _ in range(14): m = math.sqrt(lo*hi); lo, hi = (m, hi) if most(B, m, d0) < .9 else (lo, m)
        late.append(lo)
    return near(g[0], 1.116, .01) and near(g[1], 2.02, .02) and near(g[2], 21.7, .03) and 5e9 < late[0] < late[1] < 1e10, 'first distance times %.3f, %.2f, %.1f for 1e9, 3e9, 1e10 beats; begun at its own warmth\'s %.1e r the hole is still caught at 7.45e19; 9.1e19 T if the field is up in %.2g; %.2g beats' % (*g, d0, *late)
def k12():
    k = 224*pi/45; F = lambda x: (lambda a, b: (b[1]-a[1])/(b[0]-a[0]))(*[sheet(z0=z, R=800.) for z in (x-.1, x+.1)]); wide = [2*F(z)/K['layer']/(k*2*sheet(z0=z, R=800.)[0]) for z in (5., 10.)]; w = [2*sheet(z0=z)[0] for z in (5., 10.)]
    return all(near(a*b, 135/448*pi, .03) for a, b in zip(wide, w)) and 4e-20/hole(LA)['r'] < 3e-4, 'a field spread evenly in a layer %.0f; %.0f r thick pulls %.3f; %.3f as hard (0.95 r over the thickness); our plane is under %.1e r thick, so nothing is lost; spread through the whole bulk: no pull' % (*w, *wide, 4e-20/hole(LA)['r'])
def k13():
    a = np.cumsum([K['six']*circles(L)[2] for L in (2, 4, 6)]); e = 9*pi/2; return near(a[0], .123464, 1e-4) and near(a[2], .129614, 1e-4) and near(.148*e*e, 29.6, .002) and near(2*4.45**2, 39.6, .01), 'shear\'s room, parts that are slopes, slow: %.6f, %.6f, %.6f e^2/N for L up to 2, 4, 6; the page\'s 0.148 e^2 = %.1f eps^2, where the proof has 19.8' % (*a, .148*e*e)
def k14():
    J = .161709; z = gx; even = J*2*pi*np.sum(gw*(1-z*z))/2/pi**2; two = K['part']*J*2*pi*np.sum(gw*(1-z*z))/2/pi**2        # part (2, 0): 4w^2-1 = -1 on our plane, norm 2 pi^2
    return near(even, .0686, .002) and near(two, -.06864, .002), 'light\'s energy over the edge is never negative, so no strip loses room; the page\'s -0.06864 is the PART L = 2 that is even on our plane: %.5f, the whole edge %.5f' % (two, even)
def k15():
    o = []
    for l in (2, 3):
        L = l+K['up']; s = solve_ivp(lambda r, y: [y[1]/(1-1/r**2), L*(L+1)*y[0]/r**2], (1+1e-8, 4000.), [1+L*(L+1)/2*1e-8, L*(L+1)*1e-8], rtol=1e-11, atol=1e-12, method='DOP853'); o.append(4000.**(l+1)/s.y[0, -1])
    return near(o[0], 1, .002) and near(o[1], 8/15, .002), 'uneven fields at the edge over r^(l+1) far off: %.4f; %.4f (1; 8/15)' % tuple(o)
def k16():
    rd = lambda p: open(p, encoding='utf8').read(); ok, say = True, []
    for name, most in (('CHECK-SLOWRUN-1101.md', 80), ('SLOWRUN-1101.md', 130)):
        t = rd(os.path.join(HERE, name)).rstrip('\n').split('\n'); long = [i+1 for i, x in enumerate(t) if len(x) > K['width'] and not x.startswith('|')]; ok &= not long and len(t) <= most; say.append('%s: %d lines, too long %s' % (name, len(t), long or 'none'))
    t = rd(os.path.join(HERE, 'SLOWRUN-1101.md')); ok &= t.count('(Q2)') >= 12; P = rd(D+'PLANE-1089.md'); a = P.count('flatter off the plane by the same share'), P.count('off our plane −0.31'); ok &= a[0]+a[1] in (0, 2)
    return ok, '; '.join(say)+'; marks %d; the old number stands in PLANE-1089 in %d + %d places' % (t.count('(Q2)'), *a)
T = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16]
MUT = [(k01, 'hill', 2.4), (k02, 'hill', 2.2), (k03, 'hill', 1.), (k04, 'tens', -1.), (k05, 'third', 1.1), (k06, 'tide', .5), (k07, 'tide', -1.), (k08, 'net', .5), (k09, 'warm', 4.), (k10, 'wide', 1.5), (k11, 'push', 1.5), (k12, 'layer', 2.), (k13, 'six', 3.), (k14, 'part', 1.), (k15, 'up', 1), (k16, 'width', 60)]
if __name__ == '__main__':
    av = sys.argv[1:] or ['--selftest', '--mutants']; bad = 0
    if '--selftest' in av:
        for t in T: ok, s = t(); bad += not ok; print(t.__name__, 'ok ' if ok else 'BAD', s, flush=True)
        print('%d of %d hold' % (len(T)-bad, len(T)))
    if '--mutants' in av:
        n = 0
        for t, k, v in MUT:
            K.update(K0); K[k] = v; ok, s = t(); n += not ok; print('caught' if not ok else 'MISSED', t.__name__, k, v, flush=True)      # a crash isn't caught: it stops the run
        K.update(K0); print('%d of %d broken copies caught' % (n, len(MUT))); bad += n != len(MUT)
    sys.exit(bad)
