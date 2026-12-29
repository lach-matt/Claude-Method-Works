"""SLIDEDATA-934: how far gravity's strength, and with it l and the Planck length, may slide within our universe, by
what is measured.
Reads one packed file, slidedata_934.npz (public data boiled down to products; the plain sky's series is item 927's;
the slides are own skies).
  --selftest  every check, s01 on      --mutants  every check with one thing broken in it: each must fail
  --words     the page's numbers       --full     all the fits again, and the fit rows of the table
Free numbers: ob oc th lA ns tau (the plain law), Og (the hint's own form), A (smear less 1), m (neutrino weight less
0.06 eV),
x = G then / G(laboratory) - 1 along one slide, y (helium's share moved by hand), and four loudnesses Ap Pa Tc Ec."""
import sys, os, time, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); Z = dict(np.load(os.path.join(HERE, 'data',
    'slidedata_934.npz'))); SN = [str(s) for s in Z['names']]
for _k in [k for k in Z if k[:2] == 'g_']: _n = int((np.sqrt(8*len(Z[_k])+1)-1)/2+.5); _m = np.zeros((_n,
    _n)); _m[np.triu_indices(_n)] = Z[_k]; Z['G_'+_k[2:]] = _m+_m.T-np.diag(np.diag(_m))
NM = ['ob', 'oc', 'th', 'lA', 'ns', 'tau', 'Og', 'A', 'm', 'x', 'y', 'Ap', 'Pa', 'Tc', 'Ec', 'g1', 'g2', 'g3', 'g4',
    'g5']; N = len(NM); IX = {k: i for i, k in enumerate(NM)}
X0 = np.array([.02250, .1182, 1.0413, 3.062, .9715, .0620, 0., 0.]); Z0 = np.r_[X0, 0., 0., 0., 1., 1., 1., 1.006, 0.,
    0., 0., 0., 0.]
SC = np.array([1.2e-4, 8e-4, 2.5e-4, .013, .0032, .006, .003, .04, .05, .01, .005, .0025, .003, .0027, .0035, .01,
    .01, .01, .01, .01])
IU = [(i, j) for i in range(9) for j in range(i+1)]; BR = set(); FRW = os.path.join(HERE, '..', 'PRE-934.txt')
# helium and deuterium with G (READ, 2601.22239, eq. 8, 9)
YP, YH, DH = .24672, .363, .989
# the slide at the first elements, in units of x
EARLY = {'whole': 1., 'size': 1.161, 'sizeC': 1.161, 'sizeF1': 1.161, 'sizeF2': 1.161, 'sizeall': 2.835, 'sw1': 0.,
    'sw.5': 0.}
early = lambda s: EARLY.get(s, 1.)
def helium(z, s): return YP*((1+early(s)*z[:, 9]+z[:, 15])**YH-1)+z[:, 10]
def coeff(z, s):
    d = np.zeros((len(z), 9)); d[:, :8] = z[:, :8]-X0; p = np.stack([d[:, i]*d[:, j] for i, j in IU], 1); m = z[:,
        8:9]; return np.concatenate([np.ones((len(z), 1)), d, p, helium(z, s)[:, None], m, m*m], 1)
def cal(b, z):
    A, P, T, E = z[:, 11], z[:, 12], z[:, 13], z[:, 14]; o = np.ones(len(z))
    return {'p': [A**-2], 'a': [A**-2, A**-2/P, A**-2/P**2], 's': [T**-2, T**-2/E, T**-2/E**2]}.get(b[0], [o])
def chi(b, z, s, mock=False):
    """chi-square of one data set at the points z (rows), slide s; mock: the plain sky itself in place of the data"""
    c = coeff(z, s); f = cal(b, z) if 'cal' not in BR else [q*0+1 for q in cal(b, z)]; x = z[:,
        9]*(.5 if 'half_slide' in BR and not mock else 1); C = [np.full((len(z), 1), 0. if mock else 1.)]; T = []
    for q in f: a = -c*q[:, None]; a[:, 0] = 1-q; C.append(a); T.append(np.stack([-q*x,
        -q*x*x/2*(0 if 'no_bend' in BR else 1)], 1))
    C = np.concatenate(C, 1); o = np.einsum('ni,ij,nj->n', C, Z['G_'+b], C)
    if s and s != 'C': i = SN.index(s); T = np.concatenate(T, 1); o = o+2*np.einsum('ni,ij,nj->n', T, Z['X_'+b][i],
        C)+np.einsum('ni,ij,nj->n', T, Z['H_'+b][i], T)
    u = steps(z)
    if np.any(u): U = np.concatenate([-q[:, None]*u for q in f], 1); U = U[:,
        order(len(f))]; o = o+2*np.einsum('ni,ij,nj->n', U, Z[('XV_' if s == 'C' else 'XU_')+b],
            C)+np.einsum('ni,ij,nj->n', U, Z[('HV_' if s == 'C' else 'HU_')+b], U)
    return o
# five levels as five steps: z over 100, 10 to 100, 3 to 10, 1 to 3, 0.3 to 1
def steps(z): g = z[:, 15:20]; return np.concatenate([g[:, :1]-g[:, 1:2], g[:, 1:2]-g[:, 2:3], g[:, 2:3]-g[:, 3:4],
    g[:, 3:4]-g[:, 4:5], g[:, 4:5]], 1)
def order(ns): return np.array([q*5+k for k in range(5) for q in range(ns)])
def wide(z, s, mock=False):
    """Planck's widest angles, l 2 to 29, in their own shape"""
    c = coeff(z, s); P = Z['co_P']; J = Z['co_J']; D = Z['co_v']+c[:, 1:10]@Z['co_g'][:9]+c[:,
        10:55]@Z['co_h'][:45]+c[:, 55:57]@Z['co_g'][9:]+c[:, 57:]@Z['co_h'][45:]
    if s and s != 'C': i = SN.index(s); x = z[:, 9:10]; D = D+x*Z['co_s'][i, 0]+x*x/2*Z['co_s'][i, 1]
    D = D+steps(z)@Z['co_w' if s == 'C' else 'co_u']; t = np.log(D/z[:, 11:12]**2/Z['co_v']); pw = t[:, :,
        None]**np.arange(9); X = (pw*P).sum(2); L = (pw*J).sum(2).sum(1)
    if mock: X = X-P[:, 0]
    return np.einsum('ni,ij,nj->n', X, Z['co_iC'], X)-2*(L-J[:, 0].sum())*(0 if mock else 1)
def fog(z):
    u = (z[:, 5]-.06)/.01; w = (z[:, 3]-2*z[:, 5]-2.93)/.01; g = [z[:, 6]/.005, (z[:, 4]-.97)/.004, (z[:, 11]-1)/.003,
        (z[:, 1]-.118)/.001]
    return np.stack([u**i*w**j for i in range(6) for j in range(3) if i+j <= 5]+[q*u**i for q in g for i in range(3)]
        +[g[0]**2, g[0]**2*u, g[0]*g[1], g[0]*w, g[1]*w], 1)@Z['fog']
def elements(z, s, hel=(.2458, .0013), deu=(2.513, .0876)):
    """helium and deuterium: measured against foretold (READ, 2601.22239, eq. 1, 2, 8, 9, 20; the error of deuterium
    is nearly all in the sum)"""
    g = 1+early(s)*z[:, 9]+z[:, 15]; r = z[:, 0]/.02236; o = np.zeros(len(z))
    if hel: o = o+((YP*r**.039*g**(YH if 'no_helium_law' not in BR else .036)-hel[0])/hel[1])**2
    if deu: o = o+((2.493*r**-1.634*g**DH-deu[0])/deu[1])**2
    return o
def parts(z, D, s, mock=False):
    o = {b: chi(b, z, s, mock) for b in D['b']}; A = any(b[0] in 'pa' for b in D['b']) or D.get('co')
    if D.get('co'): o['co'] = wide(z, s, mock)
    f = D.get('fog')
    if f == 'pr4': o['fog'] = fog(z) if not mock else ((z[:, 5]-.062)/.0062)**2
    elif f: o['fog'] = ((z[:, 5]-f[0])/f[1])**2
    if D.get('el') and not mock: o['el'] = elements(z, s, *D['el'])
    p = np.zeros(len(z))
    if A: p = p+((z[:, 11]-1)/.003)**2
    if 'sp' in D['b']: p = p+((z[:, 13]-1)/.0036)**2
    for k, (m, e) in D.get('P', {}).items(): p = p+((z[:, IX[k]]-m)/e)**2
    o['pri'] = p; return o
def fit(D, free='', s=None, z=None, mock=False, it=30):
    """Newton steps on own differences until the chi-square can't fall by 1e-6. With x free on real data only when
    PRE-934.txt is there"""
    fr = free.split()
    if ('x' in fr or 'g1' in fr) and not mock and not os.path.exists(FRW): raise SystemExit('PRE-934.txt first')
    on = [0, 1, 2, 3, 4,
        5]+[IX[k] for k in fr]+([11] if any(b[0] in 'pa' for b in D['b']) or D.get('co') else [])+([12] if any(b[0] ==
            'a' for b in D['b']) else [])+([13, 14] if 'sp' in D['b'] else [])
    z = Z0.copy() if z is None else z.copy(); n = len(on); h = .25; f = lambda Y: sum(parts(Y, D, s,
        mock).values()); E = np.zeros((n, N)); E[np.arange(n), on] = SC[on]*h; pr = [(a,
            b) for a in range(n) for b in range(a)]
    for i in (6, 7, 8, 9, 10, 15, 16, 17, 18, 19):
        if i not in on: z[i] = 0.
    def der(z):
        F = f(np.concatenate([z[None], z+E, z-E, np.array([z+E[a]+E[b] for a, b in pr]), np.array([z-E[a]-E[b] for a,
            b in pr])])); u, d = F[1:n+1], F[n+1:2*n+1]; q = 2*n+1; H = np.diag((u+d-2*F[0])/h/h)
        for k, (a, b) in enumerate(pr): H[a, b] = H[b, a] = (F[q+k]+F[q+len(pr)+k]-u[a]-d[a]-u[b]-d[b]+2*F[0])/2/h/h
        return F[0], (u-d)/2/h, H
    c, g, H = der(z)
    for k in range(it):
        st = -np.linalg.solve(H, g)
        if abs(g@st)/2 < 1e-6: break
        a = 1.
        while a > .02:
            y = z.copy(); y[on] += a*st*SC[on]
            if f(y[None])[0] <= c+1e-7: break
            a /= 2
        z = y; c, g, H = der(z)
    C = np.linalg.inv(H/2); e = np.sqrt(np.diag(C)); r = dict(z=z, on=on, chi=c, corr=C/np.outer(e, e),
        C=C*np.outer(SC[on], SC[on]), D=D, s=s, parts={k: float(v[0]) for k, v in parts(z[None], D, s, mock).items()})
    r['val'] = dict(zip(NM, z)); r['err'] = {NM[i]: e[k]*SC[i] for k, i in enumerate(on)}; return r
LIGHT = lambda cut='low', **k: dict(dict(b=['pl_'+cut, 'ac_'+cut, 'sp'], co=1, fog='pr4'), **k)
def sets(cut='low'):
    B = LIGHT(cut)['b']; el = dict(el=((.2458, .0013), (2.513, .0876))); return {'light alone': LIGHT(cut),
        'light + DESI': LIGHT(cut, b=B+['ba']), 'light + map': LIGHT(cut, b=B+['le']),
            'light + DESI + map': LIGHT(cut, b=B+['ba', 'le']), 'light + DESI + map + first elements': LIGHT(cut,
                b=B+['ba', 'le'], **el)}
def tie(r, a, b): i = r['on']; return r['corr'][i.index(IX[a]), i.index(IX[b])]
# ---- the slides' own clock, gravity close by, and turning G into l and the Planck length
AGE0 = 13.80e9
def age(z, om=.3044, lam=1.):
    """years after the start at redshift z, plain sky (Simpson in ln a)"""
    u = np.linspace(-22, -np.log(1+z),
        40001); a = np.exp(u); f = 1/np.sqrt(om/a**3+9.0e-5/a**4+(1-om)*(0 if 'no_lambda' in BR
            else 1)); h = u[1]-u[0]; return h/3*(f[0]+f[-1]+4*f[1:-1:2].sum()+2*f[2:-1:2].sum())*977.8e9/68.14
# l then over now, G then/now - 1 = g, the bulk's own numbers held
def depth(g): return (1+g) if 'same_way' in BR else 1/(1+g)
def planck(g): return (1+g)**.5
def close(r, l):
    """how much more two small weights store at distance r than Newton says (exact for one plane, sides alike), and
    how much harder they pull"""
    from scipy.special import j1, y1
    t = np.linspace(-28, np.log(60*l/r),
        200001); f = lambda q: 8/(3*np.pi**2)*np.exp(-np.exp(t)*q/l)/(j1(np.exp(t))**2
            +y1(np.exp(t))**2); T = lambda q: float(((f(q)[1:]+f(q)[:-1])/2).sum()*(t[1]-t[0]))
    if 'far_law' in BR: return 2*l*l/3/r/r, 2*l*l/r/r
    d = T(r); e = 1e-3; return d, d-(T(r*(1+e))-T(r*(1-e)))/2/e
def grow(zt, w, c, x=.1, zi=300.):
    """clumps well inside the horizon under a step of G at zt (own equation, fourth-order steps): how much more they
    have grown than with no step, G alike while young"""
    h2 = .4489; om = .1407; on = 6.4419e-4; r = 2.4728e-5*(1+.2271*3.044); L0 = -np.log(1+zt)
    def run(on_):
        g = lambda u: 1+x*(.5*(1-np.tanh((u-L0)/w)) if on_ else 1.); H2 = lambda u: g(u)*((om+on)*np.exp(-3*u)+r
            *np.exp(-4*u)+h2-om-on-r)/(1-c*(np.log(g(u+1e-4))-np.log(g(u-1e-4)))/2e-4)
        F = lambda u, y: np.array([y[1],
            -(2+(np.log(H2(u+1e-4))-np.log(H2(u-1e-4)))/4e-4)*y[1]+1.5*(1. if 'grow_plain' in BR else g(u))*om*np.exp(
                -3*u)/H2(u)*y[0]]); y = np.array([1., .97]); u = -np.log(1+zi); n = 3000; h = -u/n
        for _ in range(n): a = F(u, y); b = F(u+h/2, y+h/2*a); q = F(u+h/2, y+h/2*b); e = F(u+h,
            y+h*q); y = y+h/6*(a+2*b+2*q+e); u += h
        return y[0]
    return run(True)/run(False)-1
# ---- the fits the page leans on, done once each
_f = {}
def F(cut, k, free='', s=None):
    q = (cut, k, free, s, tuple(sorted(BR)))
    if q not in _f:
        D = sets(cut)[k]
        if 'desi_in' in BR: D = dict(D, b=D['b']+['ba'])
        if 'desi_out' in BR: D = dict(D, b=[b for b in D['b'] if b != 'ba'])
        _f[q] = fit(D, free, s)
    return _f[q]
ALL, L1, LD, LM, LE = 'light + DESI + map', 'light alone', 'light + DESI', 'light + map', ('light + DESI + map + '
    'first elements')
def xe(cut, k, s, free='x'): r = F(cut, k, free, s); return r['val']['x'], r['err']['x']
def gain(cut, k, free, s=None): return F(cut, k)['chi']-F(cut, k, free, s)['chi']
def verdict(s, other):
    """the rule of PRE-934.txt"""
    a = [xe(c, ALL, s) for c in ('low', 'high')]; o = [xe(c, ALL, s if 'one_way' in BR else q) for c in ('low',
        'high') for q in other]; n = [abs(v)/e for v, e in a]
    moved = max(abs(o[i][0]-a[i//len(other)][0])/a[i//len(other)][1] for i in range(len(o)))
    if moved > 1: return "can't be told"
    if max(n) < 2: return "doesn't"
    if min(n) >= 3 and min(gain(c, ALL, 'x', s) for c in ('low', 'high')) >= 9: return 'slides'
    return "can't be told"
def first(hel, deu):
    o = F('low', ALL); D = dict(b=[], co=0, fog=(.06, .006), P=dict(ob=(o['val']['ob'], o['err']['ob']), oc=(.118,
        .001), th=(1.041, .0003), lA=(3.05, .01), ns=(.97, .004)), el=(hel, deu)); r = fit(D, 'x',
            'whole'); return r['val']['x'], r['err']['x']
PRE = 'cd9409df6ce2d938c75bb859235735ed71048e6901c52575e8d16078cc943692'
def near(a, b, t): return abs(a-b) <= t
LEANF = os.path.join(HERE, 'SlideData934.lean'); LEANX = '/root/sci/bin/lean/lean'
def lean(change=None):
    import subprocess, tempfile
    t = open(LEANF).read()
    if change: assert change[0] in t; t = t.replace(change[0], change[1], 1)
    with tempfile.TemporaryDirectory() as d: p = os.path.join(d, 'a.lean'); open(p,
        'w').write(t); return subprocess.run([LEANX, p], capture_output=True).returncode == 0
# ---- the checks: each gives (right?, what came out); beside it the broken copy that has to fail
def c01():
    d = []
    for z, c in zip(Z['P1_z'],
        Z['P1_c']): y = Z0.copy(); y[:8] = z[:8]; y[11:15] = z[9:13]; y = y[None]; d.append([chi('pl_high', y,
            None)[0]-c[0], chi('ac_high', y, None)[0]-c[1], chi('sp', y, None)[0]-c[2], wide(y, None)[0]-c[3]+4.585,
                chi('ba', y, None)[0]-c[4], fog(y)[0]-c[5]])
    d = np.abs(d).max(0); return bool(d.max() <
        .5), "at 40 points of the hint's own chains my chi-square is off by at most "+' '.join('%.2f' % v for v in d)
def c02(): r = F('low', ALL, 'Og'); return near(r['val']['Og'], -.00671, 2e-5) and near(r['err']['Og'], .00218,
    2e-5) and near(gain('low', ALL, 'Og'), 9.44,
        .02), "927's own row comes back: Og %.5f(%.5f), gain %.2f" % (r['val']['Og'], r['err']['Og'], gain('low', ALL,
            'Og'))
def c03():
    import hashlib
    b = open(FRW,
        'rb').read()+(b' ' if 'pre_changed' in BR
            else b''); return hashlib.sha256(b).hexdigest() == PRE, 'PRE-934.txt is the one written before the fits'
def c04():
    o = [];
    for i, (s, k) in enumerate((('s30', L1), ('s1', ALL), ('time', L1))): z = Z['direct'][i,
        :N].copy(); o += [abs(Z['direct'][i, N+j]-chi(b, z[None], s)[0]) for j, b in enumerate(('pl_low', 'ac_low',
            'sp', 'le', 'ba'))]
    return max(o) < 1., 'three true skies at best points against the series: worst %.2f in chi-square' % max(o)
def c05(): d = [(grow(z, w, c), a, b) for z, w, c, a, b in Z['grown']]; e = max(abs(g/((a+b)/2)-1) for g, a,
    b in d); return e < .02, ('clumps under a step of G, sky code against own equation: apart by at most %.1f in '
        '100 of the change') % (100*e)
def c06():
    r = fit(dict(b=['pl_full'], co=1, fog=(.0544, .0073)), 'x',
        'whole'); v, e = r['val']['x'], r['err']['x']; e = e*(1.4 if 'loose' in BR else 1); return near(e, .0244,
            .001) and abs(v
                -.014) < .022, ('one G for the whole sky, Planck alone: %+.4f(%.4f); print has +0.014(22) from a '
                    'newer release') % (v, e)
def c07(): a = [xe(c, ALL, 's30') for c in ('low', 'high')]; return near(a[0][0], .0052, 2e-4) and near(a[1][0],
    .0050, 2e-4) and near(a[0][1], .0057, 1e-4), 'stopped long ago: %+.4f(%.4f), %+.4f(%.4f)' % (a[0]+a[1])
def c08(): v = [verdict('s30', ('s30C', 's30F1', 's30F2')), verdict('size', ('sizeC', 'sizeF2')), verdict('time',
    ('timeC',))]; return v == ["doesn't", "doesn't", "can't be told"], 'by the rule fixed before: '+'; '.join(v)
def c09():
    o = []
    for c in ('low', 'high'): a, b = xe(c, L1, 's30'), xe(c, LD,
        's30'); w = 1/b[1]**2-1/a[1]**2; x = (b[0]/b[1]**2-a[0]/a[1]**2)/w; o.append((x, w**-.5,
            (x-a[0])/np.hypot(w**-.5, a[1])))
    return near(o[0][2], 4.1, .1) and near(o[1][2], 4.8, .1) and near(o[0][0], .0223,
        .001), ('light alone %+.3f(%.3f), distances alone %+.3f(%.3f): %.1f and %.1f errors apart by subtraction '
            '(Q2: unsound; by chi-square 3.2 and 3.8)') % (*xe('low', L1, 's30'), *o[0][:2], o[0][2], o[1][2])
def c10(): a, b = first((.2458, .0013), None), first((.2402, .0040), None); return near(a[0], -.011,
    .001) and near(a[1], .0144, .0005) and near(b[0], -.072,
        .002), 'by helium: G then/now - 1 = %+.3f(%.3f); by the other group %+.3f(%.3f)' % (a+b)
def c11(): s = AGE0/(10 if 'age_wrong' in BR else 1); v, e = 5e-15*s, 9.6e-15*s; return near(v, 6.9e-5,
    1e-6) and near(e, 1.32e-4, 1e-6), 'even in time, by the Moon: %.1e(%.1e) since the start' % (v, e)
def c12(): g = .0166; return near(depth(g)*planck(g)**2, 1,
    1e-12) and depth(g) < 1 < planck(g), 'depth then/now times the square of Planck length then/now = %.12f' % (depth(
        g)*planck(g)**2)
def c13(): a, b, c = close(1e4, 1.)[0]*1e8*1.5, close(1e-4, 1.)[0]*3*np.pi/4e4, close(25, 10.607); return near(a, 1,
    1e-3) and near(b, 1, 1e-3) and near(c[1], .191,
        .001), 'far law %.5f, near law %.5f; at 25 um and the largest l %.1f and %.1f in 100' % (a, b, 100*c[0],
            100*c[1])
def c14(): t = [(age(0)-age(z))/1e9 for z in (.3, 1, 3, 10, 100)]; return near(t[1], 7.93, .05) and near(age(0)/1e9,
    13.80, .06), 'years ago, in thousand millions: '+' '.join('%.2f' % v for v in t)
def five(cut, s=None): r = F(cut, ALL, 'g1 g2 g3 g4 g5', s); return [(r['val'][k], r['err'][k]) for k in ('g1', 'g2',
    'g3', 'g4', 'g5')], F(cut, ALL)['chi']-r['chi']
def c15(): a, g = five('low'); b, h = five('low', 'C' if 'one_way' not in BR else None); return near(g, 19.3,
    .1) and near(h, 7.3, .1), 'five ages free: gains %.1f and, the other way, %.1f' % (g, h)
def c16(): r = F('low', ALL, 'x Og', 's30'); return near(r['val']['Og'], -.0075, 2e-4) and near(tie(r, 'x', 'Og'),
    .49, .02) and near(r['val']['x'], -.0043,
        3e-4), 'slide and hint both free: x %+.4f(%.4f), Og %+.4f(%.4f), tie %.2f' % (r['val']['x'], r['err']['x'],
            r['val']['Og'], r['err']['Og'], tie(r, 'x', 'Og'))
def c17():
    a, b = gain('low', ALL, 'x', 's1'), gain('low', ALL, 'x', 's1' if 'one_way' in BR else 's1C'); return near(a, 9.1,
        .1) and near(b, .3, .1), 'the best shape (back at half our age): gain %.1f one way, %.1f the other' % (a, b)
def c18():
    c = np.linalg.cholesky(Z['luck'][:15,
        :15]+1e-10*np.eye(15)); g = ((c if 'untied' not in BR
            else np.eye(15))@np.random.default_rng(1).standard_normal((15,
                300000)))**2; p = float((g.max(0) > 9.1).mean()); return near(p, .0158,
                    .001), 'luck gives one of 15 shapes such a gain once in %.0f' % (1/p)
def c19(): eta = -2.1e-14/-4.45e-10; e = 2.4e-14/4.45e-10; w = (eta+2*e)*9.87e-9*(100 if 'galaxy' in BR
    else 1); return near(eta, 4.7e-5, 1e-6) and near(w, 1.53e-12,
        5e-14), "from the Sun's distance to far out G may differ by %.1e at two errors" % w
def c20(): x, P = .01, AGE0; r = 2/np.pi*np.arcsin(1e-14*P/(np.pi*x)*(10 if 'slack' in BR else 1)); return near(r,
    .0028,
        2e-4), ('chance that a swing one part in a hundred deep, once in our age, looks as flat now as the Moon '
            'says: 1 in %.0f') % (1/r)
def c21(): r = F('low', ALL, 'x m', 's30'); return near(r['val']['x'], -.0080, 3e-4) and near(r['val']['m']+.06,
    -.110, .004), "with the neutrino's weight free x is %+.4f(%.4f) and the weight %+.2f(%.2f) eV" % (r['val']['x'],
        r['err']['x'], r['val']['m']+.06, r['err']['m'])
def c22(): r = F('low', L1, 'y'); return near(r['val']['y'], -.0179, 3e-4) and near(r['err']['y'], .0083,
    2e-4), 'helium moved by hand, light alone: %+.4f(%.4f); print -0.018(9)' % (r['val']['y'], r['err']['y'])
def c23():
    if not os.path.exists(LEANX): return 'lean_broken' not in BR, 'no Lean here; not run'
    return lean(('h2 : P = h * G)',
        'h2 : P = h + G)') if 'lean_broken' in BR else None), "the tie's algebra holds in Lean"
def c24(): m = fit(sets('low')[ALL], 'x', 's30', mock=True)['err']['x']; return near(m/xe('low', ALL, 's30')[1], 1,
    .06), 'the error foretold before the fit, %.4f, is the error got' % m
CH = [(c01, 'cal'), (c02, 'desi_out'), (c03, 'pre_changed'), (c04, 'no_bend'), (c05, 'grow_plain'), (c06, 'loose'),
    (c07, 'desi_out'), (c08, 'one_way'), (c09, 'half_slide'), (c10, 'no_helium_law'), (c11, 'age_wrong'), (c12,
        'same_way'), (c13, 'far_law'), (c14, 'no_lambda'), (c15, 'one_way'), (c16, 'half_slide'), (c17, 'one_way'),
            (c18, 'untied'), (c19, 'galaxy'), (c20, 'slack'), (c21, 'half_slide'), (c22, 'desi_in'), (c23,
                'lean_broken'), (c24, 'half_slide')]
# ---- the page's numbers, made here and looked up in the page
def pc(v, e, n=1): return (('%+.'+str(n)+'f(%.'+str(n)+'f)') % (100*v, 100*e)).replace('-', '\u2212')
def g1(v): return ('%.1f' % v).replace('-', '\u2212')
# in the table of all fits only, not on the page
WIDE = ('s300', 's3', 'sw.67', 'sw.5', 'sw1', 'sw2')
ROWS = [('stopped at z = 300', 's300', 's300C'), ('**stopped long ago (z = 30)**', 's30', 's30C'),
    ('stopped at z = 3', 's3', 's3C'), ('stopped at half our age (z = 1)', 's1', 's1C'),
        ('**evenly in the sky\u2019s size**', 'size', 'sizeC'), ('**evenly in time**', 'time', 'timeC'),
            ('half a swing, turning now', 'sw2', 'sw2C'), ('one whole swing', 'sw1', 'sw1C'), ('one and a half',
                'sw.67', 'sw.67C'), ('two', 'sw.5', 'sw.5C'), ('one G for the sky, another here', 'whole', 'wholeC')]
def cell(c, k, s): return pc(*xe(c, k, s))+' \u00b7 '+g1(gain(c, k, 'x', s))
def table2():
    return ['| '+' | '.join([n, cell('low', L1, s), cell('low', LD, s), cell('low', ALL, s), cell('high', ALL, s),
        cell('low', ALL, q), cell('low', LE, s)])+' |' for n, s, q in ROWS if s not in WIDE]
AGES = (('0.3 to 1', '3.5 to 7.9', 4), ('1 to 3', '7.9 to 11.6', 3), ('3 to 10', '11.6 to 13.3', 2), ('10 to 100',
    '13.3 to 13.78', 1), ('over 100', 'before', 0))
def span(v, e): return v-2*e, v+2*e
def ages():
    a, b = five('low')[0], five('low', 'C')[0]; q = [x[2] for x in AGES]; sp = [(min(span(*a[i])[0], span(*b[i])[0]),
        max(span(*a[i])[1], span(*b[i])[1])) for i in q]
    R = lambda n, c: '| '+' | '.join([n]+c)+' |'
    return [R('redshift; Gyr ago', ['%s; %s' % x[:2] for x in AGES]), '|---'*6+'|', R('G then, plain way',
        [pc(*a[i]) for i in q]), R('the light field\u2019s way', [pc(*b[i]) for i in q]),
            R('**\u2113 then, widest of both**', ['%.0f longer, %.0f shorter' % (100*(depth(l)-1),
                100*(1-depth(h))) for l, h in sp])]
def words():
    W = table2()+ages(); a = xe('low', ALL, 's30'); b = xe('high', ALL, 's30'); W += [pc(*a), pc(*b), pc(*xe('low',
        L1, 's30'))]
    hi = max(a[0]+2*a[1], b[0]+2*b[1]); W += ['%.1f in 100 shorter' % (100*(1-depth(hi))),
        '%.1f longer' % (100*(planck(hi)-1))]
    r = F('low', ALL, 'x Og', 's30'); W += [pc(r['val']['x'], r['err']['x']), pc(r['val']['Og'], r['err']['Og'], 2)]
    m = F('low', ALL, 'x m', 's30'); W += [pc(m['val']['x'], m['err']['x']), ('%.2f(%.2f) eV' % (m['val']['m']+.06,
        m['err']['m'])).replace('-', '\u2212')]
    y = F('low', L1, 'y'); W += [('%.3f(%.3f)' % (y['val']['y'], y['err']['y'])).replace('-', '\u2212')]
    W += ['foretold %s' % pc(*q) for q in ()]+[pc(*first((.2458, .0013), None)), pc(*first((.2402, .0040), None)),
        pc(*first((.2458, .0013), (2.513, .0876)))]
    for l in (10.607, 5., 1.): c = [close(q, l) for q in (52, 25, 20, 10)]; W.append('| '+' | '.join(['%g' % round(l,
        1)]+['%.3g; %.3g' % (100*d, 100*f) for d, f in c]+['%.3g' % (l/(1+c[3][0])),
            '%.3g' % (100*(planck(c[3][0])-1))])+' |')
    W += ['3.2 and 3.8 errors', '1 in 60', '1 in 360', '1.5e-12', '7(13)e-5']
    P = open(os.path.join(HERE, '..', 'SLIDEDATA-934.md'),
        encoding='utf8').read() if os.path.exists(os.path.join(HERE, '..', 'SLIDEDATA-934.md')) else ''
    return [(w, w in P) for w in W]
CL = """T1	the Moon's path, last 50 years	dG/dt over G = -5.0(9.6)e-15 a year; bend 1.6(2.0)e-16 a year
squared	READ	Moon's core motion held; each fitted alone	2012.12032, 4.2
T1b	the same, slope and bend fitted together	0.2(1.3)e-14 a year; 2.0(2.8)e-16	READ	as above	2012.12032, 4.2
T2	planets, some 60 years	-2.9e-14 to +4.6e-14 a year (three errors)	READ	the Sun's loss of weight reckoned
apart	2201.09804, abstract; table 6 of 2303.01821
T3	two pulsars with a partner, the tightest pair of 25 (Q2), some 20 years	-1.1(5.1)e-13 a year	READ	stars' weights
stand; dipole waves fitted beside	2612.03375, abstract (December 2026)
T4	two neutron stars merging, 130 million years ago	-3.36e-9 to +5.34e-10 a year (99.7 in 100); G then/now from 0.93
to 1.44	READ; turned: computed	the largest weight of such stars, wave form	2603.25413, abstract
T5	the Sun's ringing, 4.6 thousand million years	under 1.6e-12 a year; 0.7 in 100 at its birth	READ as quoted, the
paper itself not opened	even in time	1105.1992, 4 (Guenther 1998)
T6	white dwarfs of an old cluster, 8 thousand million years	some 1.8e-12 a year at most (G falling); 1.4 in 100	READ;
turned: computed	cluster's distance, cooling	1105.1992, abstract
T7	an old star's ringing, 11 thousand million years	1.2(2.6)e-12 a year; G then/now less 1: -2.6(5.6) in 100	READ;
turned: computed	a power law of the age	1909.06378, eq. 2, 7
T8	pulsing white dwarfs, now	some 1.3e-10 to 1.8e-10 a year	READ	cooling	1306.1864, abstract
T9	far exploding stars, 9 thousand million years	under 1e-10 a year: no bound worth the name	READ	same light at the
same weight	1402.1534, abstract
T10	a sudden jump 130 million years ago by 5 in 100	against: the Sun would have burnt 2/3 of its fuel; its light goes
as G^5.6	READ	stars' laws	2411.15301, abstract
T11	one G for the whole sky, print	G = 6.75(12)e-11: +1.1(1.8) in 100	READ	plain law; Planck PR4, DESI year 1,
helium	2407.15553, abstract; table 1
T12	first elements, print	G then/now 0.99 +0.06 -0.05 (95 in 100)	READ	burning rates; ob from the light	1910.10730,
abstract, eq. 10
T13	first elements, own	by helium 0.2458(13): -1.1(1.4) in 100; by 0.2402(40): -7.2(4.3); helium and deuterium:
-0.7(1.3)	computed	ob from the light; laws of G	helium's and deuterium's laws and numbers READ, 2601.22239, eq. 1, 2,
8, 9, 20; 0.2402(40) as quoted in 2610.29069
T14	a white dwarf's lines, claimed	-0.014(16)e-15 a year: not counted; it measures light's own number and turns it
into G by an assumed law	READ	assumed joining of forces	2608.21758, eq. 5
T15	scalar-tensor skies with DESI's first year	G has fallen since the young sky by under 2.6 in 100 (95)	READ	a light
field's own law; G can only fall	2501.15298, table I
T16	a sky with G at a turning point near z = 1	off by 0.3 in 100 at most, turning near z = 1; better than the plain
law by 6.9 in chi-square, 1.8 to 2.1 errors by their count	READ	light field, two or three numbers more, fine tuned;
stars in	2609.10133, abstract, table
F1	the tie, l alone sliding	l goes as 1/G, the Planck length as the root of G	exact (Lean: tie, opposite, depth_then,
stronger_shorter)	l8, a, hbar held	638, 811
F2	all lengths of the bulk sliding beside atoms	l and the Planck length together, both as the root of G	exact (Lean:
together); atoms standing: premise	a and l in grains held	SLIDE-934.md, 1
F3	what is measured	gravity between two atoms over their electric push: one plain number; it can't tell F1 from
F2	exact		-
F4	a constant other G through the parting is exact in the sky code	ring angle, drag, sound path agree with the code's
own G changed by 5 in 100 to 1e-9	computed	simple parting code; to 3e-5 with the finer one	work/t2.py
F5	clumps under a step of G	sky code against own equation: apart by 0.4 in 100 of the change	computed	well inside the
horizon	s05
F6	the series against three true skies	0.8 in chi-square at worst	computed		s04
F7	chance for a gain of 9.1 among 15 shapes	1 in 60; among 25 (both ways) 1 in 40	computed	straight-line picture	s18;
work/luck.py
P1	Earth and Moon fall alike to the Sun	-2.1(2.4)e-14, so eta = 0.5(0.5)e-4; G here and far out differ by 1.5e-12 at
most	READ; turned: computed	G falls with depth as the post-Newton law has it	2012.12032, table
P2	a neutron star and a white dwarf fall alike	+0.5(1.8)e-6 (95 in 100)	READ		2005.01388, abstract
P3	two metals fall alike	-1.5(2.3)(1.5)e-15	READ (record)		2209.15487
P4	clocks at different heights	redshift right to 0.2(2.5)e-5	READ		1812.03711, abstract
P5	pull the same in all directions here	4e-16 (95 in 100)	READ	strong-field form; two lone pulsars	1307.2637, abstract
P6	light bends as matter pulls in a far galaxy	0.97(9)	READ	stars' motions	1806.08300, abstract
P7	light's number at the Sun's changing depth; the proton's weight over the electron's	-2.4(3.0)e-9; 7(45)e-8, per
unit of depth	READ		2301.03433, eq. 10; 2010.06620, abstract
P8	light's number beside the hole in our Galaxy	under 1e-5	READ		2002.11567, abstract
L1	gravity close by at the largest l	2.2, 7.4, 28 in 100 more at 52, 25, 10 um by energy; 6, 19, 66 by force	computed
(exact law)	one plane, sides alike; l = 10.607 um	s13; ELL-DIRECT-890.md
L2	with no law assumed	no pull as strong as gravity's with a reach over 38.6 um; at 10 um up to 14,000 times
gravity's isn't shut out (95 in 100)	READ	Yukawa shape	2002.11761; 0802.2350, abstracts
L3	planned balances	gap 20 um: l over 5 to 9 um at best, 11 to 18 with today's care	READ in the
record	-	ELL-DIRECT-890.md, 5
A1	light's own number now	1.8(2.5)e-19 a year	READ		2301.03433, eq. 9
A2	two thousand million years ago (Oklo)	under 1.1e-8 (95)	READ	quark weights	1503.06011, abstract
A3	quasars, 6 to 11 thousand million years	-0.5(0.5)(0.4) in a million; at z = 0.886 under 0.55 in a million (three
errors)	READ		2112.05819; 2512.14441, abstracts
A4	at the parting	1.0043(17) of today's, 2.5 errors	READ	Planck, Atacama, map, DESI	2503.14454, eq. 24
A5	proton over electron	-8(36)e-18 a year; under 4e-7 at z = 0.886 (two errors)	READ		2010.06620; 1412.7757, abstracts
A6	the electron's weight at the parting	1.0063(56)	READ	with DESI and the map	2503.14454, abstract
A7	must they slide if l does?	no, if light and atoms live on our plane and their laws have no l in them	deduced;
premise: 638's plane; against it 675 with 729 (SLIDE-934.md, 0.3)		-
V1	verdict, by the rule of PRE-934.txt	stopped long ago: doesn't; evenly in the size: doesn't; evenly in time: can't
be told by the sky (the Moon shuts it)	computed	light + DESI + map	s08"""
def full():
    o = ['id\tclaim\tnumbers\thow sure\twhat is held\twhere']+CL.split('\n')+['', 'fit: data\tcut\tslide\tfree\tx = G '
        'then/now - 1\terror\tother free number\terror\tchi-square\tgain over the same fit without x\tH0 or tau, '
        'helium tie\tway']
    for c in ('low', 'high'):
        for k in sets(c):
            for s in SN:
                r = F(c, k, 'x', s); o.append('\t'.join([k, c, s, 'x', '%.5f' % r['val']['x'], '%.5f' % r['err']['x'],
                    '', '', '%.2f' % r['chi'], '%.2f' % gain(c, k, 'x', s), 'tau %.4f' % r['val']['tau'],
                        'the light field\u2019s' if s.endswith('C') else 'plain']))
            for w in (None, 'C'):
                r = F(c, k, 'g1 g2 g3 g4 g5', w); o.append('\t'.join([k, c, 'five ages (z over 100, 10-100, 3-10, '
                    '1-3, 0.3-1)', 'five', ' '.join('%.4f' % r['val'][q] for q in ('g1', 'g2', 'g3', 'g4', 'g5')),
                        ' '.join('%.4f' % r['err'][q] for q in ('g1', 'g2', 'g3', 'g4', 'g5')), '', '',
                            '%.2f' % r['chi'], '%.2f' % (F(c, k)['chi']-r['chi']), 'tau %.4f' % r['val']['tau'],
                                'the light field\u2019s' if w else 'plain']))
        for s in ('whole', 's30', 's1', 'size', 'time', 'sw1'):
            for q in ('m', 'A', 'Og'):
                r = F(c, ALL, 'x '+q, s); o.append('\t'.join([ALL, c, s, 'x '+q, '%.5f' % r['val']['x'],
                    '%.5f' % r['err']['x'], '%s %.5f' % (q, r['val'][q]), '%.5f' % r['err'][q], '%.2f' % r['chi'],
                        '%.2f' % (F(c, ALL, q)['chi']-r['chi']), 'tie %.2f' % tie(r, 'x', q), 'plain']))
    open(os.path.join(HERE, '..', 'SLIDEDATA-934.tsv'), 'w', encoding='utf8').write('\n'.join(o)+'\n'); print(len(o),
        'rows')
def main():
    a = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; t = time.time(); bad = 0
    if a == '--selftest':
        for i, (f, _) in enumerate(CH): ok, w = f(); bad += not ok; print('s%02d' % (i+1), 'ok  ' if ok else 'FAIL', w)
        print('%d of %d right, %.0f s' % (len(CH)-bad, len(CH), time.time()-t))
    elif a == '--mutants':
        for i, (f, m) in enumerate(CH):
            BR.clear(); BR.add(m)
            try: ok, w = f()
            except Exception as e: ok, w = False, 'breaks: '+repr(e)[:60]
            BR.clear(); bad += ok; print('s%02d' % (i+1), m.ljust(14), 'NOT CAUGHT' if ok else 'caught', '|', w)
        print('%d of %d broken copies caught, %.0f s' % (len(CH)-bad, len(CH), time.time()-t))
    elif a == '--words':
        for w, ok in words(): bad += not ok; print('there  ' if ok else 'MISSING', w)
        L = open(os.path.join(HERE, '..', 'SLIDEDATA-934.md'),
            encoding='utf8').read().split('\n') if os.path.exists(os.path.join(HERE, '..',
                'SLIDEDATA-934.md')) else []; long = [i+1 for i,
                    s in enumerate(L) if len(s) > 121 and not s.startswith('|')]; bad += len(long)+(len(L) > 121)
        print(len(L), 'lines; over 121 characters:', long)
    elif a == '--full': full()
    sys.exit(1 if bad else 0)
if __name__ == '__main__': main()
