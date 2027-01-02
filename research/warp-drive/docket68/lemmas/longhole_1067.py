#!/usr/bin/env python3.11
"""A long hole with two ends: does it part? (item 1067).  --selftest, --mutants, or nothing: the numbers.
r0: the long hole's own radius, across. Five directions (the hole is far narrower than l). Light's pace = 1, G5 = 1.
Pairs of numbers: l = 0.667 nm, an example; 10.607 um. N = 1.4e28 bits. Clocks: beside the hole unless told.
q01 how fast it swells by itself      q02 a loose end's pace              q03 the ends are no seed
q04 loose ends: how long it must be   q05 in own radii; what is sure      q06 loose parts fall together again
q07 what a held end costs             q08 a pull draws any hole out       q09 what hands could hold it
q10 ties between its parts            q11 lines: what an end keeps        q12 two skies: any pace between the planes
q13 two skies: n's part doesn't stay  q14 the last instant                q15 lines at the last of the neck"""
import math as m, os, sys
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(k, "1")
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import j1, y1
pi, ln2 = m.pi, m.log(2)
G, c, hb, e = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
ELL, NB = (0.667e-9, 10.607e-6), 1.4e28
K0 = dict(mono=24., pull=0.5, nu=1.5, free=0., far=2., sign=1., stretch=0.5, push=6., tie=1.5, side=2*pi, warp=1., near=1., room=4., leak=3., sheet=3., rim=2., rough=0.)
K = dict(K0)
TC = {8: (189.6, .0058), 10: (127.9, .0052), 12: (123.5, .0048), 16: (148.2, .0045)}   # READ 2210.13501, Table III; seed 1 in 100
LP = 231/2                                                                        # READ 1006.5960: t/M = 231, r0 = 2 M
def near(a, b, t=.01): return abs(a/b-1) <= t
def hole(l, N=NB):
    G5 = G*l; r = (4*N*ln2*G5*hb/(c**3*2*pi**2))**(1/3); M = 3*pi/8*r*r*c*c/G5; return r, M, M*c*c
def bead(x): return m.sqrt(4*x/(3*pi))                                           # round hole as heavy as x r0 of the long one, over r0
def thread(l, x=7.171, n=1.075): return hole(l, n*NB)[0]/bead(x)                   # r0 of a long hole whose half of x r0 has room n N
# ---- q01: a heavy wave of gravity on a round hole of four directions, even all round (form recalled, tried three ways)
def V(r, k): return (1-1/r)*(k*k+1/r**3+(K['mono']/2*(.5-r)*k*k+6*r**3*(r-2)*k**4)/(1+r**3*k*k)**2)
def miss(Om, k):
    g = lambda r, y: [y[1]/(1-1/r), (V(r, k)+Om*Om)*y[0]/(1-1/r)]; q = m.sqrt(k*k+Om*Om); R = 1.5+10/q; h = 1e-6
    a = solve_ivp(g, (1+h, 2), [1, Om], rtol=1e-8, atol=1e-12).y[:, -1]; b = solve_ivp(g, (R, 2), [1, -q], rtol=1e-8, atol=1e-300).y[:, -1]
    return a[1]/a[0]-b[1]/b[0]
def rate(k, lo, hi): return brentq(miss, lo, hi, args=(k,), xtol=1e-7)
def q01():
    small = rate(.1, .045, .058); top = max((rate(k, .086, .097), k) for k in (.32, .35, .38)); end = rate(.85, .004, .02)
    law = .1/m.sqrt(2)*(1-3/m.sqrt(2)*.1); kc = .85+.05*end/(rate(.8, .015, .03)-end)*1.
    return near(top[0], .0923, .005) and near(small, .0524, .01) and near(small, law, .07) and .86 < kc < .89, \
        'grows by e in %.1f r0 at best, a swell every %.0f r0; quiet under %.1f r0; slow ones as print\'s: %.4f, %.4f' % (1/top[0], 2*pi/top[1], 2*pi/kc, small, law)
def q01b(): return near(miss(.0524, .1)+1, 1, .2) and near(.1/m.sqrt(2)*(1-K['nu']*m.sqrt(2)*.1), rate(.1, .045, .058), .07), 'pair'
def q02():
    """push T a unit of time, energy swept mu x: pace^2 = T/mu. Any number of directions: 1/(D-3) = 1/2 in five"""
    dt, E, P, t, x = 1e-3, 1e-9, 0., 0., 0.
    while x < 50: P += K['pull']*dt; v = min(1., P/max(E, 1e-9)) if E > 1e-6 else m.sqrt(.5); x += v*dt; E += v*dt; t += dt
    T = [(D, 1/m.sqrt(D-3)) for D in (5, 6, 7, 8)]
    return near(x/t, m.sqrt(.5), .01) and near(T[0][1], .7071, 1e-4), 'a loose end runs in at %.3f of light\'s pace (five directions); 6, 7, 8: %.3f, %.3f, %.3f' % ((x/t,)+tuple(v for _, v in T[1:]))
# ---- the thin-hole equations of many directions (READ 2005.14498; print's own), ends and all; nu = 1 there
# ---- units: pull pace 1, k_c = 1. Five directions, fitted to q01 and print's -1.5 k^2: nu = 1.5 k_c / 0.7071 = 1.858
def step(M, p, h, nu, f, far):
    a = np.concatenate(([M[0]], M, [M[-1]])); s = -1. if far else 1.; P = np.concatenate(([-p[0]], p, [s*p[-1]]))
    mf = .5*(a[1:]+a[:-1]); pf = .5*(P[1:]+P[:-1]); dm = (a[1:]-a[:-1])/h; F = (P[1:]-P[:-1])/h+mf-pf*pf/mf
    if nu != 1: v = (p-(a[2:]-a[:-2])/(2*h))/M; W = np.concatenate(([-v[0]], v, [s*v[-1]])); F = F+2*(nu-1)*mf*(W[1:]-W[:-1])/h
    g = dm-pf; return (g[1:]-g[:-1])/h, (F[1:]-F[:-1])/h+f
def run(L=None, nu=1., T=60., thr=0., seed=0., k=.5, pull=0., extra=6., floor=1e-4, h=.1, even=False):
    """half of it, a mirror in the middle. Gives rows t, least neck, its place, half's push, mass mean place, greatest swell"""
    if even: n = int(round(pi/k/h)); h = pi/k/n; z = (np.arange(n)+.5)*h; M = 1+seed*np.cos(k*z); p = -seed*k*np.sin(k*z); floor = 0.
    else:
        n = int(round((L/2+extra)/h)); z = (np.arange(n)+.5)*h; x = z-L/2
        M = np.exp(-.5*(np.logaddexp(0, 2*x)/2)**2)*(1+seed*np.cos(k*z))+floor
        p = np.gradient(M, h); p[0] = (M[1]-M[0])/(2*h)
    dt = .2*h*h/max(1, 2*nu-1); rec = []; ev = max(1, int(.2/dt))
    for i in range(int(T/dt)):
        f = 0.
        if pull: tail = np.cumsum((M-floor)[::-1])[::-1]*h; g = np.where((tail < .5) & (M > 3*floor), M, 0.); f = pull*g/max(g.sum()*h, 1e-30)
        a, b = step(M, p, h, nu, f, even); a, b = step(M+.5*dt*a, p+.5*dt*b, h, nu, f, even); M = M+dt*a; p = p+dt*b
        if not even and i % 5 == 0:                                                       # the faint thread behind an end is drawn thin without bound: refill it
            w = int(np.flatnonzero(M > 20*floor)[-1])+1; M[w:] = np.maximum(M[w:], .5*floor); p[w:] = np.clip(p[w:], -6*M[w:], 6*M[w:])
        if i % ev == 0:
            q = np.maximum(M-floor, 0); cum = np.cumsum(q)*h; tot = cum[-1]; j = n if even else max(1, int(np.searchsorted(cum, .9*tot)))
            kk = int(np.argmin(M[:j])); rec.append((i*dt, M[kk], z[kk], p.sum()*h+M[0], (q*z).sum()*h/tot, M.max(), tot))
            if not np.isfinite(tot) or M[kk] < thr: break
    return np.array(rec)
NU5 = lambda: K['nu']*.8762/m.sqrt(.5)
def q03():
    a = [run(L, 1., T=L/2-4, seed=-K['rough'])[:, 1].min() for L in (40, 80, 300)]; b = run(80, NU5(), T=36)[:, 1].min()
    return all(x > .74 for x in a) and b > .95, 'smooth ones with two loose ends, 46, 91, 342 r0 long, till the ends meet: neck never under %.2f, %.2f, %.2f of the whole; fit to five: %.2f' % (*a, b)
def length(d, nu, k):
    tb = run(even=True, nu=nu, seed=-d, k=k, thr=.1, T=200)[-1, 0]; lo, hi = 1.5*tb, 3.2*tb
    for _ in range(4):
        L = (lo+hi)/2; r = run(L, nu, T=L/2+5, thr=.1, seed=-d, k=k, pull=K['free'])
        lo, hi = (lo, L) if r[-1, 1] < .1 else (L, hi)
    return tb, (lo+hi)/2
def q04():
    a = [length(d, 1., .5) for d in (.1, .01, .001)]; b = [length(d, NU5(), .4) for d in (.1, .01)]
    f = [L/(2*t) for t, L in a+b]
    return all(1.02 < x < 1.25 for x in f) and near(a[2][0]-a[1][0], m.log(10)*4, .03), \
        'parts if its ends would meet later than %.2f to %.2f times the moment when an endless one parts' % (min(f), max(f))
def q05():
    sure = {L: K['far']*(t+L/2) for L, (t, _) in TC.items()}; lp = K['far']*(LP+5); est = [1.15*2*m.sqrt(.5)*t for t in (LP, 123.5, 148.2)]
    S = NB*ln2; d = 1/m.sqrt(S); tq = [t+10.83*m.log(.01/d) for t in (123.5, 148.2)]; sq = [2*(t+8) for t in tq]; eq = [1.15*m.sqrt(2)*t for t in tq]
    unit = 1/(.8762*m.sqrt(.5)); own = run(even=True, nu=NU5(), seed=-.01, k=.4, thr=.1, T=200)[-1, 0]*unit+(231-203)/2   # my measure: 1 in 100 of its radius; the last 14 as print has them
    mine = [1.15*m.sqrt(2)*t for t in (own, own+10.83*m.log(.01/d))]
    return near(mine[0], 112, .03) and near(mine[1], 598, .02) and near(lp, 241, .01) and near(sure[12], 259, .01) and near(est[0], 188, .01) and near(est[2], 241, .01) and 850 < sq[0] < 920 and 660 < eq[0] < 740, \
        'loose ends, laid even to 1 in 100: sure from %.0f to %.0f r0, likely from %.0f to %.0f; as even as quanta leave it: %.0f to %.0f, likely %.0f to %.0f; with 1 in 100 of its radius by my own fit: likely from %.0f, %.0f' % (lp, sure[16], est[0], est[2], *sq, *eq, *mine)
def q06():
    r = run(60., 1., T=75., seed=-.01, thr=0.); i = int(np.argmin(r[:, 1])); P = r[:, 3]*K['sign']; L = 250; t = 125; x = m.sqrt(.5)*t
    till = P[1:int(np.searchsorted(r[:, 0], 27.))]; one = abs(r[-1, 4]-m.sqrt(2/pi)) < .01 and abs(P[-1]) < .2                # one bell, still
    return r[i, 1] < .1 and (till < 0).all() and one and near(x/L, .354, .01), \
        'after it parted (neck %.3f at %.0f) all is one again at %.0f; each half\'s push is inward from the start. 250 r0 long: two great ends, %.2f of it each, some %.0f small ones, one hole after %.0f' \
        % (r[i, 1], r[i, 0], r[-1, 0], x/L, (L-2*x)/17.9, L*m.sqrt(.5))
def q07():
    out = []
    for l in ELL:
        r0 = thread(l); F = r0*c**4/(4*G*l); t = 130*r0/c; out.append((r0, 14.34*r0, F, t, F*t*c/hole(l)[2], G*F/c**4))
    a, b = out
    return near(a[0], 4.11e-18) and near(a[2], 1.86e35, .02) and near(b[2], 2.9e32, .02) and near(a[5], 1.54e-9, .02) and near(b[5], 2.4e-12, .03) and near(a[4], b[4], 1e-6), \
        'own radius %.3g; %.3g m, 14.3 long: %.2g; %.2g m; hold %.2g; %.2g N for %.1g; %.1g s, a push of %.0f E/c; as a string G mu = %.1e; %.1e' % (a[0], b[0], a[1], b[1], a[2], b[2], a[3], b[3], a[4], a[5], b[5])
def q08():
    """room kept: r0^2 L even, so weight goes as sqrt(L), the pull it asks as 1/sqrt(L), own radii on the way as L^(3/2).
    Drawing a still thread of radius a out of a round hole r: its pull is a/4, its weight a/2, its room pi a^2 (G5 = 1); all room together may not shrink"""
    L = np.array([4., 8., 16., 32.]); M = np.sqrt(pi/(2*L))*L/2; ok = near(m.log(M[3]/M[0])/m.log(8), K['stretch'], 1e-9)
    Le = brentq(lambda x: m.sqrt(pi/(2*x))*x/2-3*pi/8, 1, 9); Fe = m.sqrt(pi/(2*Le))/4/(3*pi/8)
    grows = lambda F, a: (F-a/K['rim'])*2*pi+pi*a*a >= -1e-12                       # dS/dL with r = 1: hole's own heat 1/(2 pi r)
    x = brentq(lambda x: (x**1.5-1)*14.34/3-116, 1, 99)                            # ends at light's pace outrun the swells at first; then swells win
    a = np.linspace(.01, .99, 99); can = [x/4 for x in a if grows(x/4, x)]; F0 = min(can)
    return ok and near(Le, 3.53) and near(Fe, .1415, .005) and near(F0, .125, 1e-6) and near(x, 8.62, .01) and near(1/(4*pi*.5), 1/(2*pi), 1e-9), \
        'no pull under r/8 = %.3f E/r draws a thread out of a round hole; that thread is half as wide and just as warm. All of it drawn long asks at most %.3f E/r (from %.2f r on), and less the longer it is. Drawn at light\'s pace from 14.3 r0 on it has parted before it is %.1f times as long and %.1f as heavy' % (F0/(3*pi/8), Fe, Le, x, m.sqrt(x))
def q09():
    out = []
    for l in ELL:
        r, _, E = hole(l); r0 = thread(l); lines = K['push']*130*r0/l*2; F = r*c**4/(8*G*l); out.append((lines, F, G*F/c**4, F/(3e19 if l < 1e-8 else 2e15)))
    a, b = out
    return near(a[0], 9.6e-6, .02) and near(b[0], 1.5e-8, .05) and near(a[1], 1.59e35, .01) and near(a[2], 1.31e-9, .01) and near(b[2], 2.07e-12, .01) and near(a[1], .1061*hole(ELL[0])[2]/hole(ELL[0])[0], .01) and a[2] > 5.1e-10 > b[2], \
        'the most lines our plane bears pull with %.1e; %.1e of what an end asks. Drawing a round one out: %.2g; %.2g N, as strings G mu %.1e; %.1e (print leaves 5.1e-10), %.0e; %.0e times THREAD\'s' % (a[0], b[0], a[1], b[1], a[2], b[2], a[3], b[3])
def q10():
    f = minimize_scalar(lambda x: -x**K['tie']*m.sqrt(1-x), bounds=(.01, .999), method='bounded'); v = -f.fun; full = 7.171/v
    ends = lambda u: max(0., (4*u-1)/2)                                            # two ends with share u each, middle 1-2u, all stirred: pairs over the whole's room
    return near(v, m.sqrt(27/256), 1e-4) and near(full, 22.1) and ends(.25) == 0 and near(ends(.35)/.35, .571, .01), \
        'two halves get tied at %.3f of light\'s pace; halves of 7.2 r0 are full after %.0f; two ends with small ones between are tied to each other only if they hold over half: shares 0.35 each, %.2f of an end at most' % (v, full, ends(.35)/.35)
def q11():
    t = 116; out = []
    for l, b1, need in zip(ELL, (1.4e9, 5.4e7), (43000, 8600)):
        r = hole(l)[0]; r0 = thread(l); g = K['side']*r0*r0*t*.96/(4*pi*r*r)*b1; out.append((g, need/g))
    C = 1.; loose = 2*14.3/2*C; late = 2*105*C; lost = (231-203)/2/late
    return near(out[0][0], 2.7e10, .03) and near(out[1][0], 1.03e9, .05) and lost < .1 and loose < 40, \
        'each end has drunk %.1e; %.1e lines at b = 1 (so b = %.1e; %.1e is enough for the fewest). Field off: gone in some %.0f r0 while it is whole; once the neck is thin %.2f of them slip' % (out[0][0], out[1][0], out[0][1], out[1][1], loose, lost)
def m1(x):
    """lightest heavy wave of gravity between two planes, clocks at the far one x of ours; by our rulers, times l"""
    w = 1/x; f = lambda z: j1(z)*y1(z*w)-y1(z)*j1(z*w); z = pi/(w-1); g = np.linspace(.4*z, 1.4*z, 400); v = [f(a) for a in g]
    for i in range(399):
        if v[i]*v[i+1] < 0: return brentq(f, g[i], g[i+1])
def q12():
    rows = []; ok = True
    for x in (.999, .9, m.sqrt(.5), .5, .1, .01):
        n = quad(lambda y: m.exp(K['warp']*y), 0, -m.log(x))[0]; ok &= near(n, 1/x-1, 1e-8); z = m1(x); r0 = .8762/z; eff = (1-x*x)/2*r0*r0
        ok &= near(quad(lambda y: m.exp(-2*y), 0, -m.log(x))[0], (1-x*x)/2, 1e-8); rows.append((x, -m.log(x), r0, n/r0, r0*(1-x*x)/4, 4*r0, 4*r0*x))
    half = rows[2]; cost = [half[4]*l*l*c*c/(G*l)*c*c/hole(l)[2] for l in ELL]; kg = [half[4]*l*c*c/G for l in ELL]; small = [[q*thread(l)/l for q in (3.59, 7.17, 21)] for l in ELL]
    return ok and near(rows[0][3], 3.586, .002) and all(3.5 < r[3] < 4.0 for r in rows[:4]) and near(cost[0], 1.1e14, .1) and near(small[0][2], 1.3e-7, .03), \
        'pace there, way over l, widest own radius that parts over l, own radii on the way, planes\' hold over its pull here and there: %s. At half our gravity %.1e; %.1e kg, %.1e; %.1e E. As narrow as ours: clocks there within %.1e to %.1e; %.1e to %.1e of ours' \
        % ('; '.join('%.3g: %.3g, %.3g, %.2f, %.2f, %.2f' % (r[:4]+r[5:]) for r in rows), *kg, *cost, small[0][0], small[0][2], small[1][0], small[1][2])
def q13():
    """held by nothing: ends leave, or neighbours draw it off; five directions: t = d^2/(sqrt2 r)"""
    fall = lambda d, b: d*d/(m.sqrt(2)*b); row = fall(17.9, bead(17.9)); two = fall(7.171, bead(7.171))*K['near']
    sol = solve_ivp(lambda t, y: [y[1], -2*bead(7.171)**2/max(y[0], .05)**3], (0, 60), [7.171, 0], events=lambda t, y: y[0]-.1, rtol=1e-9); meet = sol.t_events[0][0]
    hold = [4*thread(l)/l for l in ELL]; out = []
    for l, w in zip(ELL, (1e-2, 2.)): b = thread(l)/c; out.append((row*b, w/(row*b), m.sqrt(2*l/hole(l)[0])))
    return near(two, meet, .01) and near(two, 20.8) and near(row, 82, .02) and near(hold[0], 2.5e-8, .02) and out[0][1] > 1e21, \
        'two halves side by side meet after %.0f r0; a bead in a row is drawn off within %.0f: %.1e; %.1e s, the write takes %.0e; %.0e times as long. Planes hold an end with %.1e; %.1e of its pull; their bend alone would take %.0e; %.0e beats' \
        % (two, row, out[0][0], out[1][0], out[0][1], out[1][1], *hold, out[0][2], out[1][2])
def q14():
    out = []
    for l in ELL:
        lp = (G*l*hb/c**3)**(1/3); r0 = thread(l); out.append((lp, hb*c/lp, lp/.005/c, hb*c/lp/hole(l)[2], r0/lp))
    S = 2*pi**2/K['room']/ln2
    return near(out[0][0], 5.58e-27) and near(out[0][1], 5.7, .02) and near(out[1][1], .225, .02) and near(S, 7.1, .01), \
        'least length %.2g; %.2g m; the last of the neck weighs %.2g; %.2g J, %.0e; %.0e E; known law speaks till %.0e; %.0e s before; room %.0f bits; r0 over least length %.1e; %.1e' \
        % (out[0][0], out[1][0], out[0][1], out[1][1], out[0][3], out[1][3], out[0][2], out[1][2], S, out[0][4], out[1][4])
def q15():
    """heat that lines leave in the neck as they slip, against what the neck loses by thinning: alike at r_n"""
    out = []
    for l, b1, few in zip(ELL, (1.4e9, 5.4e7), (43000, 8600)):
        r = hole(l)[0]; lp = (G*l*hb/c**3)**(1/3); P = few/(b1/(4*pi)); rn = lambda P: K['leak']*P*P*r/(4*pi*pi*l*100*.005)*r; out.append((rn(P)/lp, m.sqrt(lp/rn(1.))*b1/(4*pi)))
    return out[0][0] < 1e-5 and out[1][0] < 1e-5 and near(out[0][1], 8.0e7, .05), \
        'with the fewest lines they matter at %.0e; %.0e least lengths, so never; they matter before the last instant from some %.0e; %.0e lines on' % (out[0][0], out[1][0], out[0][1], out[1][1])
CH = [q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12, q13, q14, q15]
MUT = [('mono', 12., q01), ('pull', 1., q02), ('pull', 0.2, q02), ('rough', .02, q03), ('nu', 3., q01b), ('free', 1.5, q04), ('far', 1., q05), ('sign', -1., q06), ('stretch', 1., q08),
       ('rim', 4., q08), ('push', 60., q09), ('tie', 2.5, q10), ('side', 4*pi, q11), ('warp', 2., q12), ('warp', -1., q12), ('near', 2., q13), ('room', 1., q14), ('leak', 3e8, q15)]
if __name__ == '__main__':
    if '--mutants' in sys.argv:
        n = 0
        for k, v, f in MUT:
            K.update(K0); K[k] = v
            try: ok = f()[0]
            except Exception: ok = False
            n += not ok; print('caught' if not ok else 'MISSED', f.__name__, k, v, flush=True)
        print(n, 'of', len(MUT), 'broken copies caught'); sys.exit(n != len(MUT))
    bad = 0
    for f in CH: ok, s = f(); bad += not ok; print('ok  ' if ok else 'FAIL', f.__name__, s, flush=True)
    print(len(CH)-bad, 'of', len(CH), 'hold'); sys.exit(bad > 0)
