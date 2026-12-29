"""FIT-927: the one hint (the sky's G weaker than the laboratory's) fitted again with the smear of the rings free and
the lens map in.
Reads one packed file, fit_927.npz (public data and a second-order series of 46 own sky spectra; made by work/*.py).
  fit_927.py --selftest   every check, k01 to k20
  fit_927.py --mutants    every check again with one thing broken in it: each must fail
  fit_927.py --full       all the fits again, and FIT-927.tsv
Free numbers: ob oc th lA ns tau (the plain law), Og (G(sky)/G(lab) = 1/(1 - Og)), A (smear of the light's rings less
1, the map held to the
law), slot 8 = b (rings unlike in width by s: b = (100 s)^2), or m (neutrino weight less 0.06 eV); four loudnesses Ap
Pa Tc Ec."""
import sys, os, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); Z = dict(np.load(os.path.join(HERE, 'data', 'fit_927.npz')))
for _k in ('P1_z', 'P2_z', 'P3_z'): Z[_k] = Z[_k][:, :13]
PRE = '014f3dae4d75b0b7ab564bf28f6c6b94083c2be26716e833825ea9f6cc4e38cd'
NAMES = ['ob', 'oc', 'th', 'lA', 'ns', 'tau', 'Og', 'A', 'b', 'Ap', 'Pa', 'Tc', 'Ec']; NP = 13
X0 = np.array([.02250, .1182, 1.0413, 3.062, .9715, .0620, 0., 0., 0.]); Z0 = np.r_[X0, 1., 1., 1., 1.006]
SC = np.array([1.2e-4, 8e-4, 2.5e-4, .013, .0032, .006, .003, .04, .5, .0025, .003, .0027, .0035])
IU = [(i, j) for i in range(9) for j in range(i+1)]; LOW, HIGH, FULL, GRP = (1000, 601, 601), (1825, 1075,
    825), (2508, 1996, 1996), (1000, 600, 600)
BR = set()                                                        # what is broken now (only --mutants fills it)
# ---- the packed data
_s = Z['pl_s']; PLC = np.zeros((613,
    613)); PLC[np.triu_indices(613)] = Z['pl_c'].astype('f8'); PLC = PLC+PLC.T-np.diag(np.diag(
        PLC)); PLC = PLC*np.outer(_s, _s)
nS = Z['sp_n']; SPD = np.diag(1/Z['sp_s']**2); HART = (400-35-2)/(400-1)
PW = {'pl': {9: np.full(613, 2.)}, 'ac': {9: np.full(135, 2.), 10: np.repeat([0., 1, 2], 45)}, 'sp': {11: np.full(196,
    2.), 12: np.repeat([0., 1, 2], nS)}}
def paper_table():
    b = Z['ba_t']; C = np.zeros((13, 13)); C[0, 0] = b[0, 2]**2
    for i in range(1, 7): j = 2*i-1; C[j, j], C[j+1, j+1] = b[i, 2]**2, b[i, 4]**2; C[j, j+1] = C[j+1, j] = b[i,
        5]*b[i, 2]*b[i, 4]
    return np.r_[b[0, 1], b[1:, [1, 3]].ravel()], C
def psel(cut): h = Z['pl_hi']; return np.r_[h <= cut[0], h[:199] <= cut[1], h[:199] <= cut[2]]
def asel(cut): L = Z['ac_l'].reshape(3, 45); return np.concatenate([L[i] >= c for i, c in enumerate(cut)])
_inv, _tab = {}, {}
def inv(nm, C, m):
    k = (nm, m.tobytes())
    if k not in _inv: _inv[k] = np.linalg.inv(C[np.ix_(m, m)])
    return _inv[k]
# ---- the series: value, slopes g, bends h of every binned number
def table(k, var=None):
    key = (k, var, tuple(sorted(BR)))
    if key in _tab: return _tab[key]
    T = Z['T_'+k]; n = T.shape[1]; v = T[0].copy(); g = T[1:10].copy(); h = np.zeros((9, 9, n))
    for (i, j), t in zip(IU, T[10:]): h[i, j] = h[j, i] = t
    if var == 'm':
        M = Z['M_'+k]; g[8] = M[0]; h[8] = 0; h[:, 8] = 0; h[6, 8] = h[8, 6] = M[1]; h[7, 8] = h[8, 7] = M[2]; h[8,
            8] = M[3]
        if 'm_sign' in BR: g[8] *= -1
    if var == 'stiff' and 'stiff_is_soft' not in BR: g[6] = Z['S_'+k]
    if k == 'le' and var == 'half' and 'half_zero' not in BR: H = .5*Z['half']; g[7] += H[0]; h[:7, 7] += H[1:]; h[7,
        :7] += H[1:]
    if k == 'le' and var and var.startswith('patch'): g[8] += Z['patch'][int(var[5:])]
    if 'og_sign' in BR: g[6] *= -1
    if 'smear_half' in BR: g[7] *= .5
    if 'b_sign' in BR: g[8] *= -1
    if 'cross' in BR: h = h*0
    _tab[key] = v, g, h; return _tab[key]
def pred(k, x, var=None): v, g, h = table(k, var); d = np.asarray(x[:9])-X0; return v+d@g+.5*np.einsum('i,j,ijk->k',
    d, d, h)
def model(k, z, var):
    v0, g, h = table(k, var); d = z[:9]-X0; hd = np.einsum('j,ijk->ik', d,
        h); v = v0+d@g+.5*d@hd; n = len(v); J = np.zeros((NP, n)); H = np.zeros((NP, NP,
            n)); c = np.ones(n); pw = PW.get(k, {})
    for q, p in pw.items(): c = c*z[q]**-p
    J[:9] = (g+hd)*c; H[:9, :9] = h*c; m = v*c
    for q, p in pw.items():
        J[q] = -p/z[q]*m*(.5 if 'cal_slope' in BR else 1); H[q, q] = p*(p+1)/z[q]**2*m; H[:9,
            q] = J[:9]*(-p/z[q]); H[q, :9] = H[:9, q]
        for q2, p2 in pw.items():
            if q2 != q: H[q, q2] = p*p2/z[q]/z[q2]*m
    return m, J, H
def gauss(k, z, W, dat, var, m=None):
    v, J, H = model(k, z, var); r = dat-v
    if m is not None: r, J, H = r[m], J[:, m], H[:, :, m]
    w = W@r; return r@w, -2*J@w, 2*J@W@J.T-2*H@w
def commander(V):
    """Planck's widest angles, l 2 to 29, in their own shape (their published tables)"""
    cx, mu = Z['co_x'].astype('f8'), Z['co_mu']; o = np.zeros(len(V)); X = np.zeros((len(V), 28))
    for i in range(28):
        t = cx[0, i]; k = np.clip(np.searchsorted(t, V[:, i]), 1, 998)-1; h = t[k+1]-t[k]; a = (t[k+1]-V[:,
            i])/h; b = 1-a; g, y = cx[1, i], cx[2, i]
        X[:, i] = a*g[k]+b*g[k+1]+((a**3-a)*y[k]+(b**3-b)*y[k+1])*h*h/6-mu[i]; o += np.log((g[k+1]-g[k])/h-(3*a*a-1)/6
            *h*y[k]+(3*b*b-1)/6*h*y[k+1])
    return np.einsum('ij,jk,ik->i', X, Z['co_iC'], X)-2*o
COFF = commander(Z['co_ms'][None])[0]
def fogpoly(Y):
    """the fog as Planck PR4's widest polarised light gives it, read back from the chi-square column of the hint's
    own chains"""
    u = (Y[:, 5]-.06)/.01; w = (Y[:, 3]-2*Y[:, 5]-2.93)/.01; g = [Y[:, 6]/.005, (Y[:, 4]-.97)/.004, (Y[:, 9]-1)/.003,
        (Y[:, 1]-.118)/.001]
    return np.stack([u**i*w**j for i in range(6) for j in range(3) if i+j <= 5]+[q*u**i for q in g for i in range(3)]
        +[g[0]**2, g[0]**2*u, g[0]*g[1], g[0]*w, g[1]*w], 1)@Z['fog']
def num(f, z, ix, h=.3):
    P = [np.zeros(NP)]; e = lambda i, s: np.eye(NP)[i]*s*h*SC[i]; pr = [(i, j) for i in ix for j in ix if j < i]
    for i in ix: P += [e(i, 1), e(i, -1)]
    for i, j in pr: P += [e(i, 1)+e(j, 1), e(i, -1)+e(j, -1)]
    F = f(z+np.array(P)); f0 = F[0]; g = np.zeros(NP); H = np.zeros((NP, NP)); U = {i: (F[1+2*n], F[2+2*n]) for n,
        i in enumerate(ix)}; q = 1+2*len(ix)
    for i in ix: a, b = U[i]; g[i] = (a-b)/2/h/SC[i]; H[i, i] = (a+b-2*f0)/(h*SC[i])**2
    for n, (i, j) in enumerate(pr): H[i, j] = H[j,
        i] = (F[q+2*n]+F[q+2*n+1]-sum(U[i])-sum(U[j])+2*f0)/2/(h*h*SC[i]*SC[j])
    return f0, g, H
def predco(Y, var): v, g, h = table('co', var); d = Y[:, :9]-X0; return v+d@g+.5*np.einsum('ni,nj,ijk->nk', d, d, h)
def total(z, D):
    G = np.zeros(NP); H = np.zeros((NP, NP)); o = {}; var = D.get('var')
    def put(k, t): o[k] = t[0]; G[:] += t[1]; H[:] += t[2]
    if D.get('pl'): m = psel(D['pl']); put('pl', gauss('pl', z, inv('pl', PLC, m), Z['pl_d'], var, m))
    if D.get('ac'): m = asel(D['ac']); put('ac', gauss('ac', z, inv('ac', Z['ac_C'], m), Z['ac_d'], var, m))
    if D.get('sp'): put('sp', gauss('sp', z, SPD if D['sp'] == 'D' and 'indep_same' not in BR else Z['sp_N'],
        Z['sp_d'], var))
    if D.get('co'): put('co', num(lambda Y: commander(predco(Y, var)/Y[:, 9:10]**2)-COFF, z, [0, 1, 2, 3, 4, 5, 6, 8,
        9]))
    ba = D.get('ba')
    if ba is not None:
        if isinstance(ba, str): d, C = paper_table(); m = np.ones(13, bool); nm = 'bt'
        else: d, C, nm = Z['ba_d'], Z['ba_C'], 'ba'; m = np.ones(13, bool) if ba is True else ba
        put('ba', gauss('ba', z, inv(nm, C, m), d, var, m))
    le = D.get('le')
    if le is not None:
        a = np.ones(35, bool)
        if isinstance(le, str): put('le', gauss('l0', z, inv('l0', Z['le_C'], a)*HART, Z['le_d'], var))
        elif le is True: put('le', gauss('l0' if 'no_map_corr' in BR else 'le', z, inv('le', Z['le_C0'], a)*HART,
            Z['le_d'], var))
        else: m = np.zeros(35, bool); m[le] = 1; put('le', gauss('le', z, inv('le', Z['le_C0'], m), Z['le_d'], var, m))
    f = D.get('fog'); P = []
    if f == 'pr4' and 'fog_off' not in BR: put('fog', num(fogpoly, z, [1, 3, 4, 5, 6, 9]))
    elif f: P.append((5,)+((.09, .006) if 'fog_off' in BR else f))
    if (D.get('pl') or D.get('ac') or D.get('co')) and 'prior_out' not in BR: P.append((9, 1, .003))
    if D.get('sp') and 'prior_out' not in BR: P.append((11, 1, .0036))
    s = 0
    for i, m, e in P: s += ((z[i]-m)/e)**2; G[i] += 2*(z[i]-m)/e**2; H[i, i] += 2/e**2
    o['pri'] = s; return o, G, H
def fit(D, free='', fix={}, z=None, it=25):
    """Newton steps with exact slopes, done again until the chi-square can't fall by 1e-7. No fit with Og and a smear
    both free unless PRE-927.txt is there"""
    fr = free.split()
    if 'Og' in fr and len(fr) > 1 and not os.path.exists(os.path.join(HERE, '..',
        'PRE-927.txt')): raise SystemExit('PRE-927.txt first')
    if 'A_fixed' in BR: fr = [k for k in fr if k != 'A' or len(fr) == 1]
    on = [0, 1, 2, 3, 4,
        5]+[NAMES.index('b' if k == 'm' else k) for k in fr]+([9] if D.get('pl') or D.get('ac') or D.get('co')
            else [])+([10] if D.get('ac') else [])+([11, 12] if D.get('sp') else [])
    on = [i for i in on if NAMES[i] not in fix]; z = Z0.copy() if z is None else z.copy(); S = SC[on].copy()
    for i in (6, 7, 8):
        if i not in on: z[i] = 0.
    for k, v in fix.items(): z[NAMES.index(k)] = v
    o, G, H = total(z, D); c = sum(o.values())
    for _ in range(it):
        g = G[on]*S; s = -np.linalg.solve(H[np.ix_(on, on)]*np.outer(S, S), g)
        if abs(g@s)/2 < 1e-7: break
        a = 1.
        while True:
            y = z.copy(); y[on] += a*s*S; o2, G2, H2 = total(y, D); c2 = sum(o2.values())
            if c2 <= c+1e-6 or a < .02: break
            a /= 2
        z, o, G, H, c = y, o2, G2, H2, c2
    C = np.linalg.inv(H[np.ix_(on, on)]/2); e = np.sqrt(np.diag(C)); v, gd, hd = table('de',
        D.get('var')); d = z[:9]-X0; gg = np.zeros((NP, 7)); gg[:9] = gd+np.einsum('j,ijk->ik', d,
            hd); de = pred('de', z, D.get('var'))
    r = dict(z=z, on=on, C=C, chi=c, parts=o, corr=C/np.outer(e, e), D=D, free=free, de=de,
        dse=np.sqrt(np.einsum('ij,ik,kj->j', gg[on], C, gg[on])), H0=de[0], s8=de[1], Om=de[4])
    r['val'] = {NAMES[i]: z[i] for i in range(NP)}; r['err'] = dict(zip([NAMES[i] for i in on], e)); return r
def tie(r, a, b): i = r['on']; return r['corr'][i.index(NAMES.index(a)), i.index(NAMES.index(b))]
def SPA(cut, **k):
    if 'cuts' in BR: cut = HIGH if cut == LOW else LOW
    d = dict(pl=cut, ac=cut, sp='N', co=1, fog='pr4'); d.update(k)
    if 'drop_nothing' in BR and 'le' in d: d['ba'] = True
    if 'map_left_in' in BR: d['le'] = True
    return d
ALL = dict(ba=True, le=True); without = lambda D, *k: {a: b for a, b in D.items() if a not in k}
def og(D, free='Og A', **k): r = fit(D, free, **k); return r['val']['Og'], r['err']['Og'], r
def near(a, b, t): return abs(a-b) <= t
# ---- a chain on the second-order stand-in, all pieces in their own shape
def phi(d): return np.concatenate([np.ones((len(d), 1)), d, np.stack([d[:, i]*d[:, j]*(.5 if i == j else 1.) for i,
    j in IU], 1)], 1)
def make(D):
    P = []; var = D.get('var')
    def put(k, dat, W, m): v, g, h = table(k, var); T = np.concatenate([v[None], g, np.stack([h[i, j] for i,
        j in IU])]); P.append((T[:, m], dat[m], np.linalg.cholesky(W), {q: p[m] for q, p in PW.get(k, {}).items()}))
    m = psel(D['pl']); put('pl', Z['pl_d'], inv('pl', PLC, m), m); m = asel(D['ac']); put('ac', Z['ac_d'], inv('ac',
        Z['ac_C'], m), m); put('sp', Z['sp_d'], Z['sp_N'], np.ones(196, bool))
    if D.get('ba') is not None: m = np.ones(13, bool); put('ba', Z['ba_d'], inv('ba', Z['ba_C'], m), m)
    if D.get('le') is not None: m = np.ones(35, bool); put('le', Z['le_d'], inv('le', Z['le_C0'], m)*HART, m)
    v, g, h = table('co', var); Tc = np.concatenate([v[None], g, np.stack([h[i, j] for i, j in IU])])
    def f(Y):
        F = phi(Y[:, :9]-X0); c = ((Y[:, 9]-1)/.003)**2+((Y[:, 11]-1)/.0036)**2+fogpoly(Y)+commander(F@Tc/Y[:,
            9:10]**2)-COFF
        for T, dat, L, pw in P:
            v = F@T
            for q, p in pw.items(): v = v*Y[:, q:q+1]**-p
            y = (dat-v)@L; c = c+(y*y).sum(1)
        return c
    return f
def chain(D, free, nw=64, ns=2500, seed=5):
    r = fit(D,
        free); on = r['on']; rng = np.random.default_rng(seed); L = np.linalg.cholesky(r['C']); f = make(without(D,
            'ba') if 'chain_other' in BR else D); Y = np.tile(r['z'], (nw, 1)); Y[:, on] += rng.normal(size=(nw,
                len(on)))@L.T*1.1; c = f(Y); K = []
    for s in range(ns):
        X = Y.copy(); X[:, on] += rng.normal(size=(nw, len(on)))@L.T*2.2/np.sqrt(len(on)); ok = np.abs(X[:,
            5]-.06) < .024; d = f(X); a = ok & (np.log(rng.random(nw)) < (c-d)/2); Y[a] = X[a]; c[a] = d[a]
        if s > ns//5 and s % 4 == 0: K.append(Y.copy())
    K = np.array(K); W = K.var(0).mean(0)[on]; B = K.mean(0).var(0)[on]; return r, K.reshape(-1,
        NP), np.sqrt(1+B/W).max()-1
# ---- the checks
def k01():
    ("chi-square of Planck, Atacama, S. Pole, low l, DESI, fog at 40 public points with Og near -0.009: mine "
     "against the hint's own columns")
    d = [];
    for z, c in zip(Z['P1_z'], Z['P1_c']): o = total(z, SPA(HIGH, ba=True))[0]; d.append([o[k]-c[i] for i,
        k in enumerate(('pl', 'ac', 'sp', 'co', 'ba', 'fog'))])
    d = np.array(d); return np.abs(d).max() < .6 and np.abs(d.mean(0)).max() < .35, 'mean misfit %s, worst %.2f' % (
        d.mean(0).round(2), np.abs(d).max())
def k02():
    "the same with the lens map, 40 points, low cut"
    d = np.array([total(z, SPA(LOW, **ALL))[0]['le']-c[6] for z, c in zip(Z['P2_z'],
        Z['P2_c'])]); return np.abs(d).max() < .5, 'map: mean %.2f, worst %.2f' % (d.mean(), np.abs(d).max())
def k03():
    "the same with the smear free, 40 points of the southern group's chain (smear up to 1.2)"
    d = [];
    for z, c in zip(Z['P3_z'], Z['P3_c']): o = total(z, dict(pl=GRP, ac=(600, 600, 600), sp='N',
        co=1))[0]; d.append([o[k]-c[i] for i, k in enumerate(('pl', 'ac', 'sp', 'co'))])
    d = np.array(d); return np.abs(d[:, 2]).max() < .2 and np.abs(d[:,
        :2]).max() < 1.5, 'mean %s, spread %s' % (d.mean(0).round(2), d.std(0).round(2))
def k04():
    "pace, clumping and ruler at those points: series against the hint's own sky code"
    d = np.array([pred('de', z)[:3]/h-1 for z, h in zip(Z['P1_z'],
        Z['P1_H'])]); return np.abs(d).max() < 4e-4, 'worst, as a share: %.1e' % np.abs(d).max()
def k05():
    "exact slopes against plain differences"
    z = Z0+SC*np.random.default_rng(0).normal(size=NP)*.7; D = SPA(HIGH, **ALL); G = total(z,
        D)[1]; f = lambda y: sum(total(y,
            D)[0].values()); q = np.array([(f(z+np.eye(NP)[i]*.05*SC[i])-f(z-np.eye(NP)[i]*.05*SC[i]))/.1/SC[i] for i
                in range(NP)]); w = np.abs((q-G)*SC).max(); return w < .02, 'worst %.4f' % w
F6 = (.051, .006); RW = {'P': np.arange(10, 19), 'A': np.arange(0, 10), 'S': np.arange(19, 35)}
PLAIN = {'Planck, its map': (dict(pl=FULL, co=1, le=RW['P'], fog=F6), (.02238, .00014, .1198, .0011, .9657, .0040,
    3.042, .011, 67.41, .49, .8099, .0051)),
         'South Pole, its map': (dict(sp='N', le=RW['S'], fog=F6), (.02221, .00020, .1214, .0016, .951, .011, 3.054,
             .015, 66.66, .60, .8158, .0058)),
         'Atacama, its map': (dict(ac=(600, 600, 600), le=RW['A'], fog=F6), (.02257, .00016, .1226, .0017, .9682,
             .0069, 3.038, .012, 66.51, .64, .8171, .0055)),
         'all three, map': (dict(pl=GRP, ac=(600, 600, 600), sp='N', co=1, le=True, fog=F6), (.022398, .000095,
             .12028, .00094, .9679, .0033, 3.047, .010, 67.19, .38, .8137, .0037)),
         'all three, map, DESI': (dict(pl=GRP, ac=(600, 600, 600), sp='N', co=1, le=True, ba=True, fog=F6), (.022478,
             .000091, .11809, .00060, .9726, .0028, 3.0586, .0094, 68.10, .24, .8122, .0039))}
def plainrow(r): v, e = r['val'], r['err']; return [v['ob'], e['ob'], v['oc'], e['oc'], v['ns'], e['ns'], v['lA'],
    e['lA'], r['H0'], r['dse'][0], r['s8'], r['dse'][1]]
def k06():
    "the plain law, five sets of data, against print (2506.20707): 30 numbers and their errors"
    w = []; q = []
    for D, p in PLAIN.values(): m = plainrow(fit(D)); w += [abs(m[i]-p[i])/p[i+1] for i in range(0, 12,
        2)]; q += [m[i]/p[i]-1 for i in range(1, 12, 2)]
    return max(w) < .35 and np.abs(q).max() < .2, 'worst %.2f errors; errors off by at most %.0f in 100' % (max(w),
        100*np.abs(q).max())
HINT = (('low cut + DESI', LOW, dict(ba=True), -.0076, .0026), ('high cut + DESI', HIGH, dict(ba=True), -.0091,
    .0025), ('low cut + DESI + map', LOW, ALL, -.0066, .0022), ('light alone, low', LOW, {}, -.0058, .0039),
        ('light alone, high', HIGH, {}, -.0077, .0037))
def k07():
    "the hint as published, smear fixed: five numbers"
    w = [(og(SPA(c, **k), 'Og')[:2], v, e) for _, c, k, v, e in HINT]; return all(near(a[0], v,
        .12*e) and near(a[1]/e, 1, .06) for a, v, e in w), ' '.join('%.4f(%.4f)' % a for a, _, _ in w)
def k08():
    ("the smear alone against the southern group's chains (map strength free there): 1.108(32) with DESI, "
     "1.079(36) without")
    D = dict(pl=GRP, ac=(600, 600, 600), sp='N', co=1, fog=F6); a, b = fit(dict(D, ba=True), 'A'), fit(D,
        'A'); return near(a['val']['A'], .108, .012) and near(b['val']['A'], .079,
            .012), '%.3f(%.3f), %.3f(%.3f)' % (1+a['val']['A'], a['err']['A'], 1+b['val']['A'], b['err']['A'])
def test(cut):
    D = SPA(cut, **ALL); p, o, a, b = (fit(D, f) for f in ('', 'Og', 'A', 'Og A')); return p, o, a, b
def verdict(o, b):
    R = b['val']['Og']/o['val']['Og']; s = abs(b['val']['Og'])/b['err'][
        'Og']; return (R, s, 'goes' if R < 1/3 else 'half goes' if R < 2/3 else 'stays' if s >= 2
            else 'stays, too weak to count')
def k09():
    "THE TEST: light + DESI + map, weaker G and smear both free, both cuts, and the verdict by the rule written before"
    s = []; ok = True
    for c, w in ((LOW, (-.00572, .00231, 1.0371, .0288, 9.44, 5.06, 11.14)), (HIGH, (-.00575, .00230, 1.0569, .0280,
        11.71, 9.77, 16.01))):
        p, o, a, b = test(c); R, sg, vd = verdict(o, b); m = (b['val']['Og'], b['err']['Og'], 1+b['val']['A'],
            b['err'].get('A', 0), p['chi']-o['chi'], p['chi']-a['chi'], p['chi']-b['chi']); ok &= all(near(x, y,
                t) for x, y, t in zip(m, w, (1e-4, 5e-5, 1e-3, 5e-4, .05, .05, .05))) and vd == 'stays'
        s.append('Og %.4f(%.4f) A %.3f(%.3f) share left %.2f at %.2f errors: %s' % (m[:4]+(R, sg, vd)))
    return ok, ' | '.join(s)
def k10():
    "the expectation written before is unchanged"
    t = open(os.path.join(HERE, '..', 'PRE-927.txt'),
        'rb').read()+(b' ' if 'pre_touched' in BR
            else b''); return hashlib.sha256(t).hexdigest() == PRE, 'sha256 '+PRE[:16]
def k11():
    "without the map the two can't be told apart: error 1.6 times as large, tie 0.8"
    a, b = og(SPA(LOW, ba=True), 'Og')[1], og(SPA(LOW, ba=True))[2]; return b['err']['Og']/a > 1.6 and tie(b, 'Og',
        'A') > .75, 'error %.4f to %.4f, tie %.2f' % (a, b['err']['Og'], tie(b, 'Og', 'A'))
def k12():
    "the other shape of blur (rings unlike in width): Og the same; the two shapes can't be told apart"
    a, _, r = og(SPA(HIGH, **ALL), 'Og b'); t = tie(fit(SPA(HIGH, **ALL), 'Og A b'), 'A', 'b'); return near(a, -.0059,
        3e-4) and .15 < r['val']['b'] < .45 and t < -.9, 'Og %.4f, b %.2f(%.2f), tie of the shapes %.2f' % (a,
            r['val']['b'], r['err']['b'], t)
def drops(cut):
    D = SPA(cut, **ALL); return [('without Planck above l 30', without(D, 'pl')), ('without Atacama', without(D,
        'ac')), ('without South Pole', without(D, 'sp')), ('without low l', without(D, 'co')), ('without fog data',
            without(D, 'fog')), ('without DESI', without(D, 'ba') if 'drop_nothing' not in BR else D)]
def k13():
    "each data set left out in turn: Og stays between -0.0075 and -0.003; without DESI it is under 1 error"
    v = {n: og(D)[:2] for n, D in drops(HIGH)}; d = v['without DESI']; return all(-.0075 < a < -.003 for a,
        _ in v.values()) and abs(d[0])/d[1] < 1.1 and d[1] > .0034, ' '.join('%s %.4f(%.4f)' % (n.replace('without ',
            '-'), a, e) for n, (a, e) in v.items())
def k14():
    "the fog: 0.051 deepens it, 0.074 takes it to 1.4 errors; with no fog data the plain law asks 0.095"
    f = lambda t: og(SPA(LOW, fog=t, **ALL))[:2]; a, b = f((.051, .006)), f((.074, .006)); t = fit(without(SPA(HIGH,
        **ALL), 'fog'))['val']['tau']; return near(a[0], -.0066, 2e-4) and near(b[0], -.0032, 2e-4) and near(t, .0946,
            .002), 'fog .051: %.4f(%.4f), .074: %.4f(%.4f), none: fog %.3f' % (a+b+(t,))
def k15():
    "the neutrino weight free uses up the hint: as good a gain, tie -0.94; at 0 eV 1.2 errors are left, at 0.10 eV 3.3"
    D = SPA(LOW, var='m', **ALL); p = fit(D)['chi']; m = fit(D, 'm'); b = fit(D, 'Og m'); z, h = og(D,
        fix={'b': -.06})[:2], og(D, fix={'b': .04})[:2]; return m['val']['b'] < -.1 and near(p-m['chi'], 9.15,
            .1) and tie(b, 'Og', 'b') < -.9 and near(z[0], -.0028, 3e-4) and near(h[0], -.0077,
                3e-4), 'm %.3f(%.3f) eV, gain %.1f; at 0: %.4f(%.4f); at 0.10: %.4f(%.4f)' % ((.06+m['val']['b'],
                    m['err']['b'], p-m['chi'])+z+h)
def k16():
    "the stiff form of the weaker pull (the one the Solar System allows): -0.0047(20)"
    a, e, _ = og(SPA(LOW, var='stiff', **ALL)); return near(a, -.0047, 2e-4) and near(e, .0020,
        1e-4), '%.4f(%.4f)' % (a, e)
def k17():
    ("blurs the map feels: patches of any size leave Og at -0.0053 to -0.0070; a lens-shaped blur felt by half "
     "takes half, and fits as well alone")
    v = [og(SPA(c, var='patch%d' % i, **ALL), 'Og b')[0] for i in range(6) for c in (LOW, HIGH)]; D = SPA(HIGH,
        var='half', **ALL); a, e, _ = og(D); p, o, s = fit(D)['chi'], fit(D, 'Og')['chi'], fit(D,
            'A')['chi']; return -.0071 < min(v) and max(v) < -.0052 and near(a, -.0030,
                3e-4) and s < o, ('patches %.4f to %.4f; half-felt %.4f(%.4f), gain of blur alone %.1f, of Og '
                    'alone %.1f') % (min(v), max(v), a, e, p-s, p-o)
def k18():
    "how good independent errors are for the South Pole: alone 0.7 errors off, in the mix under 0.35"
    D, p = PLAIN['South Pole, its map']; a, b = plainrow(fit(D)), plainrow(fit(dict(D,
        sp='D'))); s = abs(a[8]-b[8])/p[9]; m = abs(og(SPA(LOW, **ALL))[0]-og(SPA(LOW, **dict(ALL,
            sp='D')))[
                0])/.0023; return .5 < s < 1.2 and .05 < m < .35, ('alone: pace off by %.2f errors; mix: Og by '
                    '%.2f') % (s, m)
def k19():
    "a chain on the second-order stand-in against the straight line, high cut + DESI + map"
    r, K, q = chain(SPA(HIGH, **ALL), 'Og A'); m, s = K[:, 6].mean(), K[:,
        6].std(); a, e = r['val']['Og'], r['err']['Og']; return q < .03 and near(m, a, .15*e) and near(s/e, 1,
            .08), 'straight %.5f(%.5f) chain %.5f(%.5f), A %.3f(%.3f), over nought %.4f, unsettled by %.3f' % (a, e,
                m, s, 1+K[:, 7].mean(), K[:, 7].std(), (K[:, 6] > 0).mean(), q)
PC = np.r_[.02254673614, .1177721367, 1.041270451, 3.089520140, .9737471464, .06512521276, 0, 0, 0, 1.015078939,
    1.001469441, 1.011556513, 1.007998811]
def k20():
    ("the hint's printed gain of 8.6 rests on a plain point whose loudness is 5 errors off; like against like it "
     "is 13.0 with the loudness rule on both sides, 4.4 with it on neither (Q2)")
    D = SPA(HIGH, ba=True); o = total(PC, D)[0]; g = fit(D)['chi']-fit(D, 'Og')['chi']; b = fit(D,
        'Og'); r = sum(v for k, v in o.items() if k != 'pri')-sum(v for k,
            v in b['parts'].items() if k != 'pri'); return o['pri'] > 30 and near(g, 12.97, .1) and near(r, 8.6,
                .4), 'loudness costs %.0f there; printed way %.1f, like against like %.1f' % (o['pri'], r, g)
CH = [(k01, 'og_sign'), (k02, 'no_map_corr'), (k03, 'smear_half'), (k04, 'cross'), (k05, 'cal_slope'), (k06,
    'fog_off'), (k07, 'cuts'), (k08, 'smear_half'), (k09, 'A_fixed'), (k10, 'pre_touched'), (k11, 'map_left_in'),
        (k12, 'b_sign'), (k13, 'drop_nothing'), (k14, 'fog_off'), (k15, 'm_sign'), (k16, 'stiff_is_soft'), (k17,
            'half_zero'), (k18, 'indep_same'), (k19, 'chain_other'), (k20, 'prior_out')]
def selftest():
    t = time.time(); n = 0
    for f, _ in CH: ok, s = f(); n += bool(ok); print('%s %s  %s\n      %s' % (f.__name__, 'ok  ' if ok else 'FAIL',
        f.__doc__, s), flush=True)
    print('%d of %d, %.0f s' % (n, len(CH), time.time()-t)); return n == len(CH)
def mutants():
    t = time.time(); n = 0
    for f, b in CH:
        BR.clear(); BR.add(b)
        try: ok, s = f()
        except Exception as x: ok, s = False, type(x).__name__
        BR.clear(); n += not ok; print('%s broken by %-14s %s  %s' % (f.__name__, b, 'NOT CAUGHT' if ok else 'caught',
            s[:120]), flush=True)
    print('%d of %d broken copies caught, %.0f s' % (n, len(CH), time.time()-t)); return n == len(CH)
def full():
    t = time.time(); T = [
        'data\tfree\tOg\terror\terrors_off_0\tsmear_A\terror\tb_or_m\terror\ttie_Og_A\tfog'
        '\terror\tH0\tclumping\tchi2\tgain_over_plain\tPlanck\tAtacama\tSouth_Pole\tlow_l\tDESI\tmap\tfog_chi2'
        '\tloudness']; f4 = lambda x, n=4: '-' if x is None else '%.*f' % (n, x)
    def row(nm, D, frees, fix={}):
        p = None
        for f in frees:
            r = fit(D, f,
                fix=fix); p = r['chi'] if p is None else p; v, e, o = r['val'], r['err'], r[
                    'parts']; g = lambda k, d, off=0.: (f4(v[k]+off, d)+'\t'+f4(e[k],
                        d)) if k in e else '-\t-'; m = D.get('var') == 'm'
            T.append('\t'.join([nm, f or 'plain law', g('Og', 5), f4(v['Og']/e['Og'], 2) if 'Og' in e else '-', g('A',
                4, 1.), g('b', 3, .06 if m else 0.), f4(tie(r, 'Og', 'A'), 2) if 'Og' in e and 'A' in e else '-',
                    g('tau', 4), f4(r['H0'], 2), f4(r['s8']), f4(r['chi'], 2), f4(p-r['chi'], 2)]+[f4(o.get(k),
                        2) for k in ('pl', 'ac', 'sp', 'co', 'ba', 'le', 'fog', 'pri')])); print(T[-1].replace('\t',
                            ' ')[:150])
    Y = ('', 'Og', 'A', 'Og A'); W = ('', 'Og', 'Og A')
    for n, (D, _) in PLAIN.items(): row('check on print: '+n+', fog 0.051(6)', D, ('',))
    row('check on print: South Pole, its map, independent errors', dict(PLAIN['South Pole, its map'][0], sp='D'), ('',))
    for n, D in (('Planck', dict(pl=FULL, co=1, fog=F6)), ('Atacama', dict(ac=(600, 600, 600), fog=F6)),
        ('South Pole', dict(sp='N', fog=F6)), ('all three', dict(pl=GRP, ac=(600, 600, 600), sp='N', co=1, fog=F6)),
            ('all three + DESI', dict(pl=GRP, ac=(600, 600, 600), sp='N', co=1, ba=True,
                fog=F6))): row('check on print, smear alone: '+n+', no map, fog 0.051(6)', D, ('', 'A'))
    for lab, c in (('low cut', LOW), ('high cut', HIGH)):
        for s, k in ((', light alone', {}), (' + DESI', dict(ba=True)), (' + map', dict(le=True)), (' + map + DESI '
            '[THE TEST]', ALL)): row(lab+s, SPA(c, **k), Y)
        D = SPA(c, **ALL); row(lab+' + map + DESI, other shape b', D, ('', 'b', 'Og b', 'A b', 'Og A b'))
        for n, E in drops(c): row(lab+' + map + DESI, '+n, E, W)
        for n, k in (('Atacama', 'A'), ('Planck', 'P'), ('South Pole',
            'S')): row(lab+' + map + DESI, map of '+n+' only', dict(D, le=RW[k]), W)
        for i, n in enumerate(('BGS', 'LRG1', 'LRG2', 'LRG3+ELG1', 'ELG2', 'QSO', 'Lya')): m = np.ones(13,
            bool); m[[0] if i == 0 else [2*i-1, 2*i]] = 0; row(lab+' + map + DESI, DESI without '+n, dict(D, ba=m), W)
        for q in ((.060, .006), (.0544, .0073), (.051, .006), (.074,
            .006)): row(lab+' + map + DESI, fog %.4f(%.4f)' % q, dict(D, fog=q), W)
        row(lab+' + map + DESI, South Pole errors independent', dict(D, sp='D'), W); row(lab+' + map + DESI, DESI as '
            'rounded in the paper', dict(D, ba='t'), W); row(lab+' + map + DESI, map with its simple table', dict(D,
                le='m'), W)
        row(lab+' + map + DESI, stiff form of the weaker pull', dict(D, var='stiff'), Y); row(lab+' + map + DESI, m = '
            'neutrino weight in eV', dict(D, var='m'), ('', 'm', 'Og m', 'Og A m'))
        for m0 in (0., .10): row(lab+' + map + DESI, neutrino weight %.2f eV' % m0, dict(D, var='m'), Y, {'b': m0-.06})
        row(lab+' + map + DESI, lens-shaped blur felt by the map by half', dict(D, var='half'), Y)
        for i, L in enumerate(Z['patch_L']): row(lab+' + map + DESI, blur b in patches of %.1f degrees, felt by the '
                                                     'map' % (180/L), dict(D, var='patch%d' % i), ('', 'b', 'Og b'))
    open(os.path.join(HERE, '..', 'FIT-927.tsv'), 'w').write('\n'.join(T)+'\n'); print(len(T)-1,
        'fits, %.0f s' % (time.time()-t))
    for n, D, f in (('low + DESI', SPA(LOW, ba=True), 'Og'), ('high + DESI', SPA(HIGH, ba=True), 'Og'), ('low + map + '
        'DESI', SPA(LOW, **ALL), 'Og A'), ('high + map + DESI', SPA(HIGH, **ALL), 'Og A')):
        r, K, q = chain(D, f, ns=3000); print('chain', n,
            'Og straight %.5f(%.5f) chain %.5f(%.5f), over nought %.4f' % (r['val']['Og'], r['err']['Og'], K[:,
                6].mean(), K[:, 6].std(), (K[:, 6] > 0).mean()), ('A %.4f(%.4f)' % (1+K[:, 7].mean(), K[:,
                    7].std())) if 'A' in f else '', 'unsettled by %.3f' % q, '%.0f s' % (time.time()-t), flush=True)
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if '--selftest' in a: sys.exit(not selftest())
    if '--mutants' in a: sys.exit(not mutants())
    if '--full' in a: full()
