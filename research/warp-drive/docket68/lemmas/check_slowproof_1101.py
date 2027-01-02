#!/usr/bin/env python3.11
"""Second reading of SLOWPROOF-1101 (item 1101): own code.      --selftest (or nothing): the sums      --mutants: broken copies
Units inside: r = 1, light's pace = 1, B = 1 far off. w: turns of phase in a beat. Nothing is taken from the page's program except in k10, where that
program itself is what is tested (a copy, read as text).
k01 exact: still fields, 6 S (light on the plane), 2 S (four directions, a control), 1.5 S (light in the whole bulk)     k02 H^2 by pace
k03 all parts of a wave from one side, and of a ring; control: what gets in at high pace is 4 pi r^2     k04 a run with a clock, no waves
k05 the page's table of sums   k06 the source's distance   k07 when the plane's own share is nought at first order   k08 the strip won at the plane
k09 sizes, the glow   k10 the page's outward spans against 30 digits"""
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from math import pi, sqrt, log
K0 = dict(edge=2., power=1.5, pot=2., amp=3/4, pair=1., src=1.5, clock=1., far=1., moved=1., strip=1.5, glow=1., span=0.)
K = dict(K0); MEMO = {}
near = lambda a, b, t=.01: abs(a/b-1) <= t
dfac = lambda n: float(np.prod(np.arange(n, 0, -2.)))                       # n!!
trap = np.trapezoid
# ------------------------------------------------------------------------------------------------ waves, own way: run out from the edge, split far off
def came(w, L=1):
    """size of what comes in from far off, for 1 at the edge"""
    key = (w, L, K['pot'])
    if key in MEMO: return MEMO[key]
    from scipy.integrate import solve_ivp
    LL = L*(L+1)*K['pot']/2; e = 1e-4; f = lambda R: 1-R**-2.
    a = LL/(2-2j*w); b = (LL*(a-2)+6*a)/(4+2*(2-2j*w)); R = max(40., 30./w)
    s = solve_ivp(lambda R, y: [y[1], (LL*y[0]/R**2-(2*R**-3.-2j*w)*y[1])/f(R)], (1+e, R), np.array([1+a*e+b*e*e, a+2*b*e], complex), method='DOP853', rtol=1e-9, atol=1e-11)
    c, d = s.y[:, -1]; x = R+.5*log((R-1)/(R+1)); ph = np.exp(-1j*w*x); psi = ph*c; dps = f(R)*ph*d-1j*w*psi
    def far(sg):
        q = 2j*sg*w; c = [1+0j]
        for n in range(1, 13):
            t = c[n-1]*(n*(n-1)-LL); m = n-3
            if m >= 0: t -= c[m]*m*(m+1)+2*m*c[m]
            c.append(t/(q*n))
        p = np.exp(1j*sg*w*x); g = sum(y*R**-n for n, y in enumerate(c)); dg = sum(-n*y*R**(-n-1) for n, y in enumerate(c)); return p*g, f(R)*p*dg+1j*sg*w*p*g
    (o, do), (i, di) = far(1), far(-1); MEMO[key] = abs((psi*do-o*dps)/(i*do-o*di)); return MEMO[key]
gets = lambda w, L=1: 1/came(w, L)**2                                     # share let through
H2 = lambda w: (K['amp']/w**2)**2*gets(w)                                 # the even part: a flat standing wave (3/2w) R j1(wR) has incoming size 3/(4 w^2)
def curve():
    k = ('curve', K['pot'], K['amp'])
    if k not in MEMO:
        from scipy.interpolate import CubicSpline
        w = np.r_[.01, .03, .06, np.arange(.1, 1.3, .04), np.arange(1.3, 4.1, .2)]; MEMO[k] = CubicSpline(np.r_[0, w], np.r_[1, [H2(x) for x in w]])
    return lambda g: np.where(g < 4, MEMO[k](np.minimum(g, 4)), K['amp']**2/np.maximum(g, 1)**4)
def climb(kind, x): x = np.clip(x, 0, 1); return x if kind == 'even' else 3*x*x-2*x**3
# ------------------------------------------------------------------------------------------------ the sums
def k01():
    import sympy as sp
    R, r, B, G, S, N, mu = sp.symbols('R r B G S N mu', positive=True); th = sp.symbols('theta', positive=True); q = sp.Rational
    f5, f4 = 1-r**2/R**2, 1-r/R; d = sp.diff; ok = []
    p = B/2*(R**2+r**2); ok.append(sp.simplify(d(f5*d(p, R), R)-q(K['pot']).limit_denominator(9)*p/R**2) == 0)
    p4 = B/2*R**2; ok.append(sp.simplify(d(f4*d(p4, R), R)-2*p4/R**2) == 0)
    pb = B/2*R**2; ok.append(sp.simplify(d(R*f5*d(pb, R), R)/R-4*pb/R**2) == 0)          # bulk light, F even: on the 3-sphere
    V = B*(R-r**2/R); ok.append(sp.simplify(d(R**2*d(V, R), R)-2*V/f5) == 0 and sp.simplify(d(V, R).subs(R, r)-2*B) == 0)       # an even ELECTRIC field: twice at the edge too
    edge = q(K['edge']).limit_denominator(9)*B/2*r**2; ok.append(sp.simplify(p.subs(R, r)-edge) == 0)
    flux = lambda e: sp.integrate((e*sp.sin(th)**2)**2/(r**2*sp.sin(th)**2)*2*sp.pi*r**2*sp.sin(th), (th, 0, sp.pi))/mu*S/(N*r)       # over all beats
    M5, M4 = 3*sp.pi*r**2/8/G, r/2/G; E0 = 4*sp.pi/3*r**3*B**2/2/mu; pw = q(K['power']).limit_denominator(9)
    c5 = sp.simplify(pw*flux(edge)/M5/(E0/M5*S/N)); c4 = sp.simplify(2*flux(B/2*r**2)/M4/(E0/M4*S/N))
    bulk = (B/2*r**2)**2/r**2*sp.pi**2*r**3/mu*S/(N*r); cb = sp.simplify(pw*bulk/M5/(sp.pi**2/2*r**4*B**2/2/mu/M5*S/N))               # mean of x1^2+x2^2 on the sphere: 1/2
    ok += [c5 == 6, c4 == 2, cb == q(3, 2)]; return all(ok), 'dA/A over eps S/N: light on the plane %s; four directions %s; light in the whole bulk %s (eps: weight in the 4-ball)' % (c5, c4, cb)
def k02():
    w = np.r_[.02, .05, .1, .2, .3, .4, .5, .52, .53, .54, .55, .6, .7, .8, 1., 1.5]; h = np.array([H2(x) for x in w]); i = h.argmax(); p = np.polyfit(w[i-2:i+3], h[i-2:i+3], 3)
    z = np.roots(np.polyder(p)); z = [x.real for x in z if abs(x-w[i]) < .02][0]; top = np.polyval(p, z); g = np.linspace(0, 40, 400001); I = 6/pi*trap(curve()(g), g)
    ok = near(top, 2.09598, 1e-4) and top < 2.1 and np.all(h <= 1+2.25*w) and near(h[0], 1, .005) and near(I, 3.05, .003)
    return ok, 'H^2 tops out at %.5f, w = %.4f (page: 2.0958 at 0.54); 1 + 2.25 w holds at 16 paces; "at once" gives %.3f eps (page\'s bound 3.15)' % (top, z, I)
def k03():
    w = np.r_[.05, .2, .4, .5, .54, .58, .75, .9, 1.2, 1.5, 2., 3.]; C = lambda L: K['pair']*3/8*(2*L+1)
    one = np.array([H2(x) for x in w]); wave = np.array([sum(C(L)*gets(x, L) for L in range(1, int(2*x+4)))/x**4 for x in w]); s = wave[-1]*w[-1]**2/1.5*4*pi
    from scipy.interpolate import PchipInterpolator as P
    Wr = lambda L: (2*L+1)*(dfac(L)/dfac(L-1))**2/(L*(L+1))*2/3; ring = np.array([9/16/x**4*sum(Wr(L)*gets(x, L) for L in range(1, int(2*x+4), 2)) for x in w])
    Ir = 3.05+6/pi*(P(w, ring-one).integrate(.05, 3)+(ring-one)[-1]*3/2); I = 6/pi*(P(np.r_[0, w], np.r_[2, wave]).integrate(0, 3)+1.5/3); ok = near(Ir, 3.15, .01) and ring.max() < 2.1 and near(wave[0]/one[0], 2, .001) and near(s, 4*pi, .01) and near(wave.max(), 4.215, .002) and near(I, 8.35, .02)
    return ok, 'a wave from ONE side brings E = cB too: %.3f times the even part when slow, top %.3f, at once %.1f eps; a far ring, all parts: at once %.2f eps; control: hole takes in %.3f pi r^2 at w = 3 (rays: 4 pi)' % (wave[0]/one[0], wave.max(), I, Ir, s/pi)
def k04():
    """psi_tt = psi_xx - 2 f/R^2 psi, ring current of a shell at R0 such that the flat field at the middle is s(t/N). Sum of psi_t^2 at the edge"""
    R0, out = 10., []
    dx = .025; x = np.arange(-25, 110, dx); y = np.linspace(-40, 3, 40001); rr = 1+np.exp(y)                  # R from x
    xx = rr+.5*(y-np.log(rr+1)); rho = np.interp(x, xx, rr); big = x > 12
    for _ in range(4): rho[big] -= (rho[big]+.5*np.log((rho[big]-1)/(rho[big]+1))-x[big])*(1-rho[big]**-2)
    small = x < xx[0]+1; rho[small] = 1; V = K['pot']*(1-rho**-2)/rho**2; j = np.argmin(abs(rho-R0)); R1 = rho[j]; dt = .98*dx
    for N, kind in ((10., 'even'), (10., 'soft'), (40., 'soft')):
        T = 190.; n = int(T/dt); J = 0.; a = np.zeros_like(x); b = a.copy(); rec = np.zeros(n)
        for k in range(n):
            t = k*dt; c = np.empty_like(a); c[1:-1] = 2*b[1:-1]-a[1:-1]+(dt/dx)**2*(b[2:]-2*b[1:-1]+b[:-2])-dt*dt*V[1:-1]*b[1:-1]; c[j] += dt*dt*K['src']*R1*J/dx
            c[0] = b[1]+(dt-dx)/(dt+dx)*(c[1]-b[0]); c[-1] = b[-2]+(dt-dx)/(dt+dx)*(c[-2]-b[-1]); J += dt*(climb(kind, (t+dt/2)/N)-J)/R1; a, b = b, c; rec[k] = c[200]
        out.append(N*trap(np.gradient(rec, dt)**2, dx=dt)*K['clock']); last = rec[-1]
    g = (1+.4/R0**2)**2; want = [share(10., 'even')*g, share(10., 'soft')*g, share(40., 'soft')*g]; ok = all(near(a, b, .012) for a, b in zip(out, want)) and near(last, 1+.4/R0**2, .01)
    return ok, 'a run with a clock, shell at 10 r: N = 10 even %.3f, soft %.3f; N = 40 soft %.3f; by waves %.3f %.3f %.3f; field at the edge at the end %.4f' % (*out, *want, last)
def share(N, kind):
    z = np.linspace(1e-6, min(3000., 60+30*N), 150001); h = z/2; F = np.sin(h)/h if kind == 'even' else np.where(z > .05, 12*(np.sin(h)/h-np.cos(h))/z**2, 1-z*z/40)
    return trap(curve()(z/N)*F**2, z)/pi
def k05():
    page = {(1., 'even'): .49, (10., 'even'): 1.16, (100., 'even'): 1.02, (1000., 'even'): 1.002, (1., 'soft'): .50, (10., 'soft'): 1.62, (100., 'soft'): 1.209, (1000., 'soft'): 1.200}
    own = {k: float(share(*k)) for k in page}; x = np.linspace(0, 1, 20001); S = trap((6*x*(1-x))**2, x); S2 = trap((6-12*x)**2, x)
    ok = all(near(own[k], page[k], .011) for k in page) and near(S, 1.2, 1e-4) and near(S2, 12, 1e-3) and all(own[k] <= 2.1*(1 if k[1] == 'even' else S) for k in page)
    return ok, 'the page\'s table: '+' '.join('%g%s %.3f' % (k[0], k[1][0], v) for k, v in own.items())
def k06():
    """outgoing wave over (1 + i/wR) e^(iwx): |ratio - 1| <= eta/(1 - eta): the kernel 4 int_1^oo s^-6 sqrt(1 + t^2 s^2)/(1 + t^2) ds is never over 1"""
    from scipy.integrate import solve_ivp
    s = np.linspace(1, 60, 600001); ker = max(4*trap(s**-6.*np.sqrt(1+(t*s)**2)/(1+t*t), s) for t in np.r_[0, np.geomspace(.01, 100, 30)]); out = []
    for w in (.02, .2, .54, 2.):
        R = 300.; y = solve_ivp(lambda r, y: [y[1], (2*y[0]/r**2-(2*r**-3.+2j*w)*y[1])/(1-r**-2.)], (R, 3.), np.array([1+1j/w/R, -1j/w/R**2]), method='DOP853', rtol=1e-10, atol=1e-12, t_eval=[10., 3.]).y[0]
        out.append([abs(y[i]/(1+1j/w/q)) for i, q in enumerate((10., 3.))])
    m10, m3 = np.max(out, 0); e = lambda q: -.5*log(1-1/q**2)*K['far']
    return ker <= 1 and m10 <= 1/(1-e(10.)) and m3 <= 1/(1-e(3.)), 'kernel at most %.3f; shell at 10 r: field %.4f of far (bound %.4f), squared %.4f; at 3 r %.4f (bound %.4f)' % (ker, m10, 1/(1-e(10.)), 1/(1-e(10.))**2, m3, 1/(1-e(3.)))
def k07():
    """T(K,K) is a square of what moves. 'Never negative and nought at rest' gives a first step of nought only for what moves by eps, not for what moves by sqrt(eps), as light does"""
    e = 1e-8; step = lambda how: ((e if how == 'eps' else sqrt(e))*1.7)**2/e                                   # T(K,K)/eps
    push = step('eps' if K['moved'] == 1 else 'root'); light = step('root'); other = step('root')
    return push < 1e-6 and light > 1 and other > 1, 'T(K,K)/eps at eps = 1e-8: bare push, or stuff moved by eps: %.0e; light, or stuff that answers B itself: %.1f. So "whatever our plane is made of" is too wide' % (push, light)
def k08():
    v = np.linspace(-12, 12, 24001); h = v[1]-v[0]; q = np.exp(-v**2/2)/sqrt(2*pi); b = np.zeros_like(v)
    for k in range(len(v)-1, 0, -1): m = b[k]-h/2*(b[k]-q[k]); b[k-1] = b[k]-h*(m-(q[k]+q[k-1])/2)                 # beta' = beta - q, beta -> 0 late
    won = trap(b, v); th = np.linspace(0, pi, 20001); peak = 1/(trap(np.sin(th)**3, th)/2); r = (7.0e-18, 1.77e-16); em = (9e-9, 1.4e-11); wide = [K['strip']*3.2*e*pi/2*a for e, a in zip(em, r)]
    return near(won, 1, 1e-3) and np.all(b > -1e-9) and near(peak, 1.5, 1e-4) and near(wide[0], 3.2e-25*peak, .02) and near(wide[1], 1.24e-26*peak, .02), 'strip that opens at a thin plane wins %.4f of kappa_5 E/kappa; widest round the waist %.2f times the mean: %.1e; %.1e m (page: 3e-25; 1e-26)' % (won, peak, *wide)
def k09():
    mu0, c, hb, G4 = 4e-7*pi, 299792458., 1.054571817e-34, 6.6743e-11; E, r, B, ell = (1.05e19, 4.2e17), (7.0e-18, 1.77e-16), (2.9e23, 9.1e19), (.667e-9, 10.607e-6); Nst = (4e5, 1e5); o = []
    for i in (0, 1):
        eps = 4*pi/3*r[i]**3*B[i]**2/2/mu0/E[i]; bits = 2*pi**2*r[i]**3*c**3/(4*G4*ell[i]*hb*log(2)); S = 1.2; best = 6*eps/Nst[i]*K['glow']
        o.append((eps, r[i]/c, 6*(S+2.25*sqrt(S*12)/1e3)*eps/1e3, 6*(S+2.25*sqrt(S*12)/1e3)*eps/1e3*bits, 6*eps/1e3, best))
    a = .313*3*pi**2*3/2/pi; x = np.linspace(0, 1, 20001); z = climb('soft', x); q = 2*a*a*trap((2*z*6*x*(1-x))**2, x)/7.2
    ok = near(o[0][0], 4.6e-18, .01) and near(o[1][0], 1.8e-19, .02) and near(o[0][2], 3.3e-20, .02) and near(o[1][2], 1.3e-21, .03) and near(o[0][3], 4.7e8, .03) and near(o[1][3], 1.9e7, .03)
    ok &= near(o[0][4], 2.8e-20, .03) and near(o[1][4], 1.1e-21, .03) and near(o[0][1], 2.3e-26, .02) and near(o[1][1], 5.9e-25, .01) and near(q, 8, .03) and near(o[0][5], 7e-23, .03) and near(o[1][5], 1.1e-23, .03)
    return ok, 'eps %.2g; %.2g  beat %.2g; %.2g s  soft, 1000 beats: %.2g; %.2g of the room, %.2g; %.2g bits  even: %.2g; %.2g (PLANE-1089: 2.8e-20; 1.1e-21)  field\'s and glow\'s share when they are alike (4e5; 1e5 beats): %.1g; %.1g of the room  square terms %.1f eps' % (*sum(zip(*o), ()), q)
def k10():
    """the page's program as text: its spans for G, cut off at r = 10, against a power-series run with 30 digits"""
    import mpmath as mp
    mp.mp.dps = 30; here = os.path.dirname(os.path.abspath(__file__)); p = next(q for q in (os.path.join(here, 'slowproof_1101.py'), os.path.join(here, '..', 'slowproof', 'slowproof_1101.py'), os.path.join(here, 'copy_slowproof_1101.py')) if os.path.exists(q))
    g = {'__name__': 'x'}; exec(compile(open(p).read(), 'page', 'exec'), g); w0 = np.array([.09+.02, .53, .71]); r0, u, d, iw = g['march'](w0, 12, .1, 10.); G = g['Gpart'](r0, u, d, iw); hold, wide = True, 0.
    def own(w):
        w = mp.mpf(w); i2w = mp.mpc(0, 2*w); a = [mp.mpc(1)]; get = lambda j: a[j] if 0 <= j < len(a) else mp.mpc(0); n = 90
        for k in range(n): a.append(-((3*k*(k-1)-2)*get(k)+((k-1)*(k-2)-2)*get(k-1)-i2w*(3*k*get(k)+3*(k-1)*get(k-1)+(k-2)*get(k-2)))/((k+1)*(2*k+2-i2w)))
        h = mp.mpf('.25'); U = mp.polyval(a[::-1], h); D = mp.polyval([j*a[j] for j in range(n, 0, -1)], h); s = 1+h; end = mp.mpf(r0)
        while s < end:
            h = min((s-1)*mp.mpf('.4'), end-s); a = [U, D]; p0, p1, p2 = s**3-s, 3*s*s-1, 3*s
            for k in range(n-1):
                t = (k+1)*k*p1*get(k+1)+k*(k-1)*p2*get(k)+(k-1)*(k-2)*get(k-1)+2*(k+1)*get(k+1)-i2w*(s**3*(k+1)*get(k+1)+3*s*s*k*get(k)+3*s*(k-1)*get(k-1)+(k-2)*get(k-2))-2*s*get(k)-2*get(k-1); a.append(-t/(p0*(k+1)*(k+2)))
            U = mp.polyval(a[::-1], h); D = mp.polyval([j*a[j] for j in range(len(a)-1, 0, -1)], h); s += h
        f = 1-1/end**2; return U*(2*f/3/end**2-4j*w/3/end-4*w*w/3)+f*D*(2/(3*end)-2j*w/3)
    for m, w in enumerate(w0):
        for dd in (-.01, 0., .01):
            v = own(mp.mpf(float(w))+mp.mpf(dd)); pw = dd**np.arange(13); lo = hi = None; ends = []
            for part in (G.r, G.i): A, Bb = part.a[m]*pw, part.b[m]*pw; ends.append((np.minimum(A, Bb).sum()-3e-8*abs(dd)/.01-1e-13, np.maximum(A, Bb).sum()+3e-8*abs(dd)/.01+1e-13))
            off = K['span']; hold &= ends[0][0] <= float(v.real)+off <= ends[0][1] and ends[1][0] <= float(v.imag) <= ends[1][1]; wide = max(wide, ends[0][1]-ends[0][0])
    return bool(hold), 'nine values of G (cut at r = 10) lie in the page\'s spans, widest %.0e' % wide
TESTS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10]
MUT = [('field at the edge not doubled', 'edge', 1., (k01,)), ('room as E^2', 'power', 2., (k01,)), ('hill 3 f/r^2', 'pot', 3., (k01, k02)), ('far size 9/8', 'amp', 9/8, (k02,)), ('only half of a wave\'s parts', 'pair', .5, (k03,)),
       ('shell current a third less', 'src', 1., (k04,)), ('clock sum doubled', 'clock', 2., (k04,)), ('distance bound a tenth', 'far', .1, (k06,)), ('push moved by sqrt(eps)', 'moved', 0., (k07,)),
       ('strip as wide as the mean', 'strip', 1., (k08,)), ('glow left out', 'glow', .5, (k09,)), ('a span missed by 1e-6', 'span', 1e-6, (k10,))]
if __name__ == '__main__':
    import time
    t00 = time.time()
    if '--mutants' in sys.argv:
        n = 0
        for name, key, v, ts in MUT:
            K.update(K0); K[key] = v; bad = []
            for t in ts:
                try: good = t()[0]
                except Exception: good = False
                if not good: bad.append(t.__name__)
            n += bool(bad); print('caught' if bad else 'MISSED', name, bad, flush=True)
        K.update(K0); print('%d of %d broken copies caught [%.0f s]' % (n, len(MUT), time.time()-t00)); sys.exit(n != len(MUT))
    bad = 0
    for t in TESTS: t0 = time.time(); o = t(); bad += not o[0]; print(t.__name__, 'ok ' if o[0] else 'BAD', o[1], '[%.1f s]' % (time.time()-t0), flush=True)
    print(('all %d hold' % len(TESTS) if not bad else '%d BAD' % bad)+' [%.0f s]' % (time.time()-t00)); sys.exit(bad)
