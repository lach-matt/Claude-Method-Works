#!/usr/bin/env python3.11
"""Second reader's own sums on PLANE-1089.md (item 1089).   nothing: the numbers | --selftest | --mutants
Pairs: l = 0.667 nm, an example; 10.607 um. kappa = 8 pi G5. Own code; the page's program isn't used.
k01 the hole  k02 field round it, twice the lines  k03 power over the edge, slow gain  k04 share at the edge when quick
k05 shape, own road  k06 stretch in numbers  k07 pulls  k08 glow  k09 what our plane sends in  k10 print's hole
k11 a bare hole's push off  k12 the changes fit the page"""
import math as m, os, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.integrate import solve_ivp
import plane_shape_1089 as own_shape
from plane_changes_1089 import CH
G, c, hb, e, mu0, ln2, pi = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 4e-7*m.pi, m.log(2), m.pi
ELL, N, FAR, KEPT = (0.667e-9, 10.607e-6), 1.4e28, (2.9e23, 9.1e19), ((1.4e23, 2.0e23), (4e19, 6e19))
K0 = dict(extra=1., wall=1., tens=3., drink=2., own=4., age=447., tilt=1., power=2., lab=3., slope=3., rows=0)
K = dict(K0)
near = lambda a, b, t=.02: abs(a/b-1) <= t
def H(i):
    l = ELL[i]; G5 = G*l; r = (4*N*ln2*G5*hb/(c**3*2*pi**2))**(1/3)
    return dict(l=l, G5=G5, r=r, E=3*pi*r*r*c**4/(8*G5), beat=r/c, kT=hb*c/(2*pi*r), sig=K['tens']*c**4/(4*pi*G*l*l))
def W(h, B): return B*B/2/mu0*4*pi/3*h['r']**3
def pair(f): return '%.3g; %.3g' % (f(0), f(1))
def k01():
    a, b = H(0), H(1); least = [(G*hb/c**3*x['l'])**(1/3) for x in (a, b)]
    four = [2*G*x['E']/c**4 for x in (a, b)]
    return near(a['r'], 7.0e-18) and near(b['r'], 1.77e-16) and near(a['E'], 1.05e19) and near(b['E'], 4.2e17) and near(least[0], 5.6e-27) and near(four[0], 1.7e-25, .03) and near(four[1], 6.9e-27), \
        'r %s m, E %s J; least length %.2g; %.2g m; radius of a hole in four directions as heavy: %.2g; %.2g m' % (pair(lambda i: H(i)['r']), pair(lambda i: H(i)['E']), *least, *four)
def k02():
    f = lambda r: 1-1/r**2; psi = lambda r: r*r+K['extra']; d = 1e-4; res = max(abs((f(r+d)*(psi(r+2*d)-psi(r))/2/d-f(r-d)*(psi(r)-psi(r-2*d))/2/d)/2/d-2*psi(r)/r**2) for r in (1.2, 2., 9.))
    return res < 1e-5 and psi(1) == 2, 'A_phi = B/2 (r^2+r0^2) sin^2 holds (%.0e left over): %g times B pi r0^2 through the edge' % (res, psi(1))
def k03():
    th = np.linspace(0, pi, 2001); P = np.trapezoid(np.sin(th)**2*2*pi*np.sin(th), th)/K['wall']      # int (B' r sin)^2 /(mu0 c) dA, over r^4 B'^2/(mu0 c)
    g = P/(2*pi/3); out = [(g*W(H(i), FAR[i]), 1/H(i)['kT']/ln2) for i in (0, 1)]                     # heat = g W beat/T
    one = [x*y*H(i)['beat'] for i, (x, y) in enumerate(out)]
    return near(P, 8*pi/3, 1e-4) and near(g, 4, 1e-4) and near(out[0][0]/1e3, .19) and near(one[0], 9e-15, .03) and near(one[1], 9e-15, .03) and near(out[0][1], 2.0e9) and near(out[1][1], 5.1e10), \
        'power %.4f r^4 B\'^2/(mu0 c); slow gain %.3f W a beat over the time: 1,000 beats %.2g; %.2g J; bits a joule %.2g; %.2g; one bit at %.1g; %.1g s' % (P, g, out[0][0]/1e3, out[1][0]/1e3, out[0][1], out[1][1], *one)
def share(w):
    R = 60/w if w < 1 else 60.; x0 = 1e-6; y0 = [1, 0, x0*4/(4*(1+4*w*w)), x0*4*2*w/(4*(1+4*w*w))*1]                            # edge wave exp(-iw r*); amplitude g: u = g exp(-iw r*)
    def F(r, y):
        f = 1-1/r**2; g, dg = y[0]+1j*y[1], y[2]+1j*y[3]; gg = (2/r**2*g+2j*w*dg-2/r**3*dg)/f; return [dg.real, dg.imag, gg.real, gg.imag]
    a = 1/(1-1j*w); s = solve_ivp(F, (1+x0, R), [1+a.real*x0, a.imag*x0, a.real, a.imag], rtol=1e-10, atol=1e-13, method='DOP853').y[:, -1]
    g, dg = s[0]+1j*s[1], s[2]+1j*s[3]; f = 1-1/R**2; u, du = g, (dg-1j*w*g/f)*f                                # slope by r*, phase left out
    z = w*(R+.5*m.log((R-1)/(R+1))); hin = lambda q: np.exp(-1j*q)*(1-1j/q); hout = lambda q: np.exp(1j*q)*(1+1j/q)
    d = 1e-4; D = lambda h: w*(h(z+d)-h(z-d))/2/d; det = hin(z)*D(hout)-hout(z)*D(hin); return .75/w**2/abs((u*D(hout)-hout(z)*du)/det)
def k04():
    s = [share(w) for w in (.05, .5, 2.)]
    return near(s[0], 1, .01) and near(s[1], 1.439, .01) and near(s[2], .187, .02), 'field at the edge over the still one: %.3f slow, %.3f at w r = 0.5, %.3f at 2' % tuple(s)
SHAPE = {}
def k05():
    """parts of the edge's shape by the averaged kernel; the broad one comes in as 1/R and is taken to R without end"""
    a, b = own_shape.K(2, 'xz', 35.), own_shape.K(2, 'xz', 50.); two = (50*b-35*a)/15; z = [own_shape.K(2, 'xy', R) for R in (35., 50.)]; waist = (50*z[1]-35*z[0])/15
    p = [own_shape.K(l, 'xz') for l in range(4, 42, 2)]; w4 = max(abs(own_shape.K(l, 'xy')) for l in (4, 6, 8)); tail = p[-1]*41**2*sum(1/(l+1)**2 for l in range(42, 100000, 2))
    s = two*K['slope']/3+sum(p)+tail; SHAPE['s'] = s
    return near(two, 2/9, .003) and abs(waist) < 5e-4 and w4 < 1e-6 and near(s, .315, .005), 'poles\' circle along our plane: broad part %.4f (2/9), all parts %.4f; waist %.0e, higher parts of it %.0e' % (two, s, waist, w4)
def stretch(h, B): return SHAPE.get('s', .315)*16*pi*h['G5']*B*B/2/mu0*h['r']/c**4
def k06():
    h = [H(0), H(1)]; top = [m.sqrt(2*mu0*x['sig']) for x in h]; a = [stretch(h[i], FAR[i]) for i in (0, 1)]; b = [stretch(h[i], top[i]) for i in (0, 1)]
    k = [[a[i]/stretch(h[i], B) for B in KEPT[i]] for i in (0, 1)]; ll = [(G*hb/c**3*x['l'])**(1/3)/(a[i]*x['r']) for i, x in enumerate(h)]
    return near(a[0], 2e-17, .03) and near(a[1], 8e-19, .03) and near(b[0], 4e-8, .05) and near(b[1], 6e-11, .06) and 2 < min(sum(k, [])) and max(sum(k, [])) < 5.3 and near(top[0], 1.28e28) and near(ll[0], 4e7, .05) and near(ll[1], 1e9, .05), \
        'longer by %.2g; %.2g; at the most our plane bears (%.3g; %.3g T) %.2g; %.2g; with a kept-up field %.1f to %.1f; %.1f to %.1f times less; %.1g; %.1g times under the least length' % (*a, *top, *b, *k[0][::-1], *k[1][::-1], *ll)
def k07():
    o = []
    for i in (0, 1):
        h = H(i); need = h['r']*c**4/(8*h['G5']); r0 = .587*h['r']; own = r0*c**4/(K['own']*h['G5']); B2 = 2*h['sig']
        net = 4*pi*h['r']**2*B2/need; thr = pi*h['r']**2*B2/need; d = [K['drink']*pi*r0*t*r0*B2/own for t in (130, 422, K['age'])]
        o.append((need, own, 1/net, 1/thr, d[0], d[0]*own/need, 1/d[0], 1/d[1], 1/d[2], d[2]))
    a, b = o
    return near(a[2], 2e6) and near(b[2], 1.25e9) and near(a[3], 7.9e6) and near(b[3], 5e9) and near(a[6], 1.04e5) and near(b[6], 6.6e7) and near(a[8], 3.0e4, .03) and near(b[8], 1.9e7, .03) and near(a[5], 1.13e-5) and near(a[1], 1.86e35) and near(b[1], 2.95e32), \
        'round asks %.3g; %.3g N, a long one\'s own pull %.3g; %.3g N. Too weak by: lines that end %.2g; %.2g, that run through %.2g; %.2g, drunk for 130 own beats %.3g; %.3g, for 422 to 447 %.3g to %.3g; %.3g to %.3g' % (a[0], b[0], a[1], b[1], a[2], b[2], a[3], b[3], a[6], b[6], a[8], a[7], b[8], b[7])
def k08():
    fe, ph = 8.185e-5*4*14.2, 3.371e-5*4*27.1; kinds = (39*fe/ph+9, 25*fe/ph+9); o = []                         # READ hep-ph/0309054, Tables 2, 3; four-direction glows from memory
    for i, k in ((0, 58.), (1, 30.)):
        h = H(i); P = k*ph*hb*c/h['r']                                                                          # a beat
        o.append([m.sqrt(4*W(h, B)/P)**(2/K['power']) for B in (FAR[i], m.sqrt(2*mu0*h['sig']))]+[h['beat']])
    return near(kinds[0], 58, .03) and 25 < 30 < kinds[1] and near(o[0][0], 4.4e5, .05) and near(o[1][0], 1.2e5, .05) and near(o[0][1]*o[0][2], 5e-16, .1) and near(o[1][1]*o[1][2], 6e-16, .1), \
        'kinds by count %.0f; at most %.0f. Glow beats the field after %.2g; %.2g beats, at the strongest field after %.1g; %.1g s' % (*kinds, o[0][0], o[1][0], o[0][1]*o[0][2], o[1][1]*o[1][2])
def k09():
    """our plane's push -s h on a light ray: nought along our plane; s (n.k)^2 if the ray leans out of it. The bend: nought for every ray"""
    def T(a): k = np.array([1, m.cos(a), 0, 0, m.sin(a)]); g = np.diag([-1., 1, 1, 1, 1]); n = np.array([0, 0, 0, 0, 1.]); h = g-np.outer(n, n); return -k@h@k, k@g@k
    return abs(T(0)[0]) < 1e-15 and near(T(.3*K['tilt'])[0], m.sin(.3)**2, 1e-9) and abs(T(.3)[1]) < 1e-15, 'along our plane %.0e, leaning by 0.3: +%.4f of its push (adds room); bend %.0e' % (T(0)[0], T(.3)[0], T(.3)[1])
def k10():
    """print's hole, eq. 2.5: L^(2/(n-3)) on all but the circle round the lines, L^-2 there. Edge strips; circles in five directions"""
    L = 1.3; A = [L**((n-3)/2*2/(n-K['lab']))*L**-1 for n in (4, 5, 6, 8)]; five = (L**.5, L**.5, L**-1)
    return all(near(a, 1, 1e-12) for a in A) and five[0] == five[1] > 1 > five[2], 'strips of edge, n = 4, 5, 6, 8: %s; in five the two ways across the field\'s plane both widen (%.2f, %.2f), the waist narrows (%.2f): pancaked' % (' '.join('%.6f' % a for a in A), *five)
def k11():
    h = H(1); R = 7.76*(1e-10/(h['r']/h['l']))**3; s = (-8/pi+m.sqrt((8/pi)**2+4*(R-1)))/2; t = h['l']/c/s      # 7.76 at r/l = 1e-10: BEND-887.tsv; drag 8/pi: BEND-887.md, 3
    return near(t, 9e-16, .03) and near(t/h['beat'], 1.5e9, .03), 'own part over hold %.0f at 10.607 um, off by e in %.2g s = %.2g beats; slow begins at %.1g s' % (R, t, t/h['beat'], 10*h['beat'])
def k12():
    t = open(os.path.join(HERE, '..', 'PLANE-1089.md'), encoding='utf8').read()
    bad = [n for n, a, b in CH if t.count(b) != 1 or (a not in b and a in t)]
    long = [i for i, x in enumerate(t.split('\n'), 1) if len(x) > 121+K['rows'] and not x.startswith('|')]
    return not bad and not long, '%d changes, each new text once in the page%s; lines over 121: %s' % (
        len(CH), '' if not bad else ' BAD %s' % bad, long or 'none')
T = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12]
MUT = [('field without its r0^2', 'extra', 0., k02), ('edge twice as stiff', 'wall', 2., k03), ('broad part half as large', 'slope', 1.5, k05), ('our plane\'s push twice as large', 'tens', 6., k06),
       ('lines drunk half as fast', 'drink', 1., k07), ('own pull half as large', 'own', 8., k07), ('most even hole parts at 130', 'age', 130., k07), ('glow as the first power', 'power', 1., k08),
       ('ray leans less', 'tilt', .5, k09), ('print\'s power wrong', 'lab', 2., k10), ('shorter lines asked', 'rows', -8, k12)]
if __name__ == '__main__':
    if '--mutants' in sys.argv:
        n = 0
        for name, k, v, t in MUT: K.update(K0); K[k] = v; ok = t()[0]; n += not ok; print('MISSED' if ok else 'caught', name)
        print('%d of %d broken copies caught' % (n, len(MUT))); sys.exit(n != len(MUT))
    bad = 0
    for t in T: ok, s = t(); bad += not ok; print(t.__name__, 'ok ' if ok else 'BAD', s, flush=True)
    print('all %d hold' % len(T) if not bad else '%d BAD' % bad); sys.exit(bad)
