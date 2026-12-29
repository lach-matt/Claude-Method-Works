#!/usr/bin/env python3
"""check_pairs_948.py: second reader of PAIRS-948 (item 948).  Own code, numpy and scipy only.
Reads check_pairs_in_948.npz (my own reduction of the public files, made by --build) and check_pairs_948.json
(made-up lists, by --run); pairs_948.json of the page, if it lies near.
  --selftest  --mutants  --words  --run PART  --build FOLDER_WITH_THE_PUBLIC_FILES
My shape of our own list: a free sheet G(chirp weight u = ln Mc, ratio q = m2/m1), 57 knots by 7 classes of q, pulled
to its neighbours; a pair isn't built from two single weights.
A copy is a G(u + ln R, q).  The amount a is judged after summing over all shapes (Laplace), not at the best shape
alone.  W = a/R."""
import sys, os, json, time, math, re, glob, warnings
import numpy as np, scipy.sparse as sp
from scipy.optimize import minimize
from scipy.interpolate import PchipInterpolator
from scipy.special import erf
from scipy.stats import chi2
warnings.filterwarnings('ignore'); HERE = os.path.dirname(os.path.abspath(__file__)); KS = [0, 1.3, 1, 1.5, 2, 2.5, 3,
    3.5, 4, 5.]
h, U0, NU = .05, -.30, 112; QE = np.array([0, .12, .25, .40, .55, .70, .85, 1.0000001]); NQ = 7; NE = 303
C, H0, OM = 299792.458, 67.9, .3065
# ------------------------------------------------------------------ my reduction of the public files (needs h5py)
def build(D):
    import h5py, csv
    zz = np.linspace(0, 12, 24001); E = np.sqrt(OM * (1 + zz)**3 + 1 - OM); dc = np.concatenate([[0],
        np.cumsum((1 / E[1:] + 1 / E[:-1]) / 2 * np.diff(zz))]) * C / H0; dl = dc * (1
            + zz); dvc = 4 * np.pi * dc**2 * C / H0 / E / 1e9; ddl = dc + (1 + zz) * C / H0 / E
    def cell(m1, m2):
        q = m2 / m1; mc = (m1 * m2)**.6 / (m1 + m2)**.2; i = np.floor((np.log(mc) - U0)
            / h).astype(int); j = np.clip(np.searchsorted(QE, q, 'right') - 1, 0,
                NQ - 1); return i * NQ + j, (i >= 0) & (i < NU), q
    m1d, m2d, d, p, ifar = [np.load(D + '/inj_%s.npy' % k) for k in ('m1d', 'm2d', 'dl', 'pini',
        'ifar')]; s1 = np.load(D + '/inj_snr_first.npy'); f = ifar > 4; n1 = len(s1); f[:n1] = np.where(ifar[:n1] ==
            0, s1 > 10, f[:n1])
    m1d, m2d, d, p = [x[f].astype(float) for x in (m1d, m2d, d, p)]; z = np.interp(d, dl,
        zz); c, ok, q = cell(m1d / (1 + z), m2d / (1 + z)); w = q / (1 + z) * np.interp(z, zz,
            dvc) / (m1d * m2d * np.interp(z, zz, ddl)) / p; V = np.array([np.bincount(c[ok], (w * (1 + z)**k)[ok],
                NU * NQ) for k in KS])
    ev = [e['event_name'] for e in csv.DictReader(open(D
        + '/ev/x/06_events/full_spectrum_events.csv'))]; A = {k: h5py.File(glob.glob(D + '/atlas/*_%s.h5' % k)[0],
            'r')['randdata'] for k in ('m1src', 'm2src', 'redshift', 'chieff')}; keys = list(A['m1src'].keys())
    # chirp weight, its width, ratio, its width, 1+z: as printed
    PR = {'GW170817_124104': (1.186, .001, .86, .08, .0098, 1), 'GW190814_211039': (6.11, .05, .112, .006, .053, 1),
        'GW200115_042309': (2.43, .06, .24, .10, .06, 1)}
    r = np.random.default_rng(1); N = 400000; a1, a2 = r.uniform(0, .99, (2, N)); c1, c2 = r.uniform(-1, 1, (2,
        N)); XE = np.linspace(-1, 1, 101); QG = np.array([.1, .2, .3, .45, .6, .75, .9,
            1.]); PT = [np.histogram((a1 * c1 + g * a2 * c2) / (1 + g), XE, density=True)[0] + 1e-3 for g in QG]
    gr = np.linspace(-.6, .8, 141); dg = gr[1] - gr[0]; ge = np.append(gr - dg / 2,
        gr[-1] + dg / 2); ro, co, va, mid, S, Sr, SM = [], [], [], [], [], [], []
    for i, n in enumerate(ev):
        ks = [x for x in keys if n in x] or [x for x in keys if n.split('_')[0] + '_post' in x]; x = None
        if ks: a, b, y, x = [np.asarray(A[k][ks[0]]) for k in ('m1src', 'm2src', 'redshift', 'chieff')]
        elif n in PR: g = PR[n]; q = np.clip(g[2] + g[3] * r.normal(size=1000), .05,
            1); mc = g[0] + g[1] * r.normal(size=1000); a = mc * (1 + q)**.2 / q**.6; b = q * a; y = np.full(1000, g[4])
        else: f = np.load(D
            + '/pe6/%s.npz' % n); a, b, y, x = f['mass_1_source'], f['mass_2_source'], f['redshift'], f['chi_eff']
        m1, m2 = np.maximum(a, b), np.minimum(a, b); c, ok, q = cell(m1,
            m2); w = q / np.median(m1 * m2) if n in PR else q / (m1 * m2) / (1
                + y)**2; cc = np.unique(c[ok]); iv = np.searchsorted(cc, c[ok]); va.append(np.array([np.bincount(iv,
                    (w * (1 + y)**k)[ok], len(cc)) for k in KS]) / len(a)); ro.append(np.full(len(cc),
                        i)); co.append(cc); mid.append([np.median(m1), np.median(m2), np.median(y)])
        if x is not None: pr = np.interp(x, (XE[1:] + XE[:-1]) / 2,
            PT[np.argmin(abs(QG - np.median(q)))]); S.append(np.histogram(x, ge,
                weights=1 / pr)[0] / len(x)); Sr.append(np.histogram(x, ge)[0] / len(x)); SM.append(np.median(m1))
    np.savez_compressed(os.path.join(HERE, 'check_pairs_in_948.npz'), V=V, ro=np.concatenate(ro).astype('i2'),
        co=np.concatenate(co).astype('i2'), va=np.concatenate(va, 1), name=np.array(ev), mid=np.array(mid),
            S=np.array(S).astype('f4'), Sr=np.array(Sr).astype('f4'), SM=np.array(SM), grid=gr); print('built',
                V.shape, len(ev))
_f = os.path.join(HERE, 'check_pairs_in_948.npz'); IN = np.load(_f) if os.path.exists(_f) else None
if IN is not None: EV = [sp.csr_matrix((v, (IN['ro'].astype(int), IN['co'].astype(int))), (NE,
    NU * NQ)) for v in IN['va']]; VV = IN['V']; MID = IN['mid']
UM = np.exp(U0 + h * (np.arange(NU) + .5))
# ------------------------------------------------------------------ the shape and the climb
kn = np.arange(0, NU + 2,
    2); NK = len(kn); _x = (np.arange(NU) + .5) / 2; _i = np.floor(_x).astype(int); _B = np.zeros((NU,
        NK)); _B[np.arange(NU), _i] = 1 - (_x - _i); _B[np.arange(NU),
            _i + 1] = _x - _i; BB = sp.kron(sp.csr_matrix(_B), sp.eye(NQ)).tocsr(); UK = U0 + h * kn
def move(M, n):
    """what the copy at R = exp(n h) hears, told by our own cells"""
    V = np.asarray(M).reshape(NU, NQ); o = np.zeros_like(V)
    if n <= 0: o[:NU + n] = V[-n:]
    else: o[n:] = V[:NU - n]
    return o.ravel()
def moveE(E, n): c = E.tocoo(); iu = c.col // NQ + n; ok = (iu >= 0) & (iu < NU); return sp.csr_matrix((c.data[ok],
    (c.row[ok], (iu * NQ + c.col % NQ)[ok])), E.shape)
class Sheet:
    def __init__(s, su=2., sq=1.5):
        a = np.diff(np.eye(NK), axis=0) / su; b = np.diff(np.eye(NQ), axis=0) / sq; s.P = np.kron(a.T @ a,
            np.eye(NQ)) + np.kron(np.eye(NK), b.T @ b) + np.eye(NK * NQ) / 36 / NK; s.lp = .5 * np.linalg.slogdet(s.P)[1]
    def val(s, t, E, V): f = BB @ t; g = np.exp(np.minimum(f, 60)); L = E @ g; return np.log(np.maximum(L,
        1e-300)).sum() - V @ g - .5 * t @ (s.P @ t)
    def slope(s, t, E, V): g = np.exp(BB @ t); return BB.T @ (g * (E.T @ (1 / (E @ g)) - V)) - s.P @ t
    def bend(s, t, E, V, safe=False):
        g = np.exp(BB @ t); L = E @ g; w = V if safe else V - E.T @ (1 / L); H = (BB.T @ sp.diags(g
            * w) @ BB).toarray() + s.P
        if not safe: J = (sp.diags(1 / L) @ E @ sp.diags(g) @ BB).toarray(); H = H + J.T @ J
        return H
    def first(s, E, V):
        r = minimize(lambda t: (-s.val(t, E, V), -s.slope(t, E, V)), np.full(NK * NQ, np.log(E.shape[0] / V.sum())),
            jac=True, method='L-BFGS-B', options=dict(maxiter=3000, maxcor=30)); return s.top(E, V, r.x)[1]
    def top(s, E, V, t, it=60):
        old = s.val(t, E, V)
        for _ in range(it):
            H = s.bend(t, E, V); g = s.slope(t, E, V)
            try: np.linalg.cholesky(H)
            except np.linalg.LinAlgError: H = s.bend(t, E, V, True)
            d = np.linalg.solve(H, g); x = 1.
            while True:
                new = s.val(t + x * d, E, V)
                if new >= old - 1e-12 or x < 1e-4: break
                x /= 2
            t = t + x * d
            if new - old < 1e-6: return new, t
            old = new
        return old, t
    def all_shapes(s, t, E, V, v): g, l = np.linalg.slogdet(s.bend(t, E,
        V)); return v - .5 * l + s.lp if g > 0 else -1e18
AG = np.array([0, .001, .002, .004, .007, .012, .02, .035, .055, .08, .11, .15, .2, .3, .45, .7])
def cutstart(t, c): T = t.copy().reshape(NK, NQ); i = np.searchsorted(UK,
    np.log(c)); T[UK > np.log(c)] = T[i - 1] - 1.5; return T.ravel()
def curve(F, E, V, Ec, Vc, n, A, t0, cuts=(None, 17.), only=None):
    """for each amount: ln of the chance summed over shapes, the same at the best shape alone, how many heard are
    theirs"""
    Es, Vs = moveE(Ec, n), move(Vc, n)
    if only is not None: ok = np.repeat((UM > only[0]) & (UM < only[1]),
        NQ).astype(float); Es = Es @ sp.diags(ok); Vs = Vs * ok
    best = np.full(len(A), -1e18); mp, nc = best.copy(), np.zeros(len(A))
    for c in cuts:
        t = t0 if c is None else cutstart(t0, c)
        for m in (range(len(A)) if c is None else [i for i in range(len(A) - 1, -1, -1) if A[i] > 0]):
            v, t = F.top(E + A[m] * Es, V + A[m] * Vs, t); z = F.all_shapes(t, E + A[m] * Es, V + A[m] * Vs,
                v); mp[m] = max(mp[m], v)
            if z > best[m]: best[m] = z; nc[m] = A[m] * (Vs @ np.exp(BB @ t))
    return best, mp, nc
def lim(A, v, cl=.95, most=None):
    """95 in 100, all amounts alike beforehand up to W = 1 (else a sky that owns the whole list creeps in; discs
    allow 0.26)"""
    ok = (v > -1e17) & (A <= (most or 9) * 1.0001); x = np.linspace(0, 1,
        6001)[1:]; a = A[ok][-1] * x**3; f = PchipInterpolator(np.cbrt(A[ok]),
            v[ok])(np.cbrt(a)); p = np.exp(f
                - f.max()) * x**2; c = np.cumsum(p) / p.sum(); m = f.argmax(); top = max(f[m],
                    v[0]); return a[np.searchsorted(c, cl)], (a[m] if f[m] > v[0] else 0.), 2 * (top - v[0])
_C = {}
def ours(k=2., su=2., sq=1.5):
    if (k, su, sq) not in _C: F = Sheet(su, sq); i = KS.index(k); _C[k, su, sq] = (F, F.first(EV[i], VV[i]))
    return _C[k, su, sq]
def mine(R, mode, A=AG, ks=(1.5, 2., 2.5), su=2., sq=1.5, only=None):
    """limit on W, best W, T, the curve; mode 'g': the copy grows as ours, else as (1+z)^mode"""
    n = round(math.log(R) / h); Z, N, P = [], [], []
    for k in ks: F, t0 = ours(k, su,
        sq); i = KS.index(k); j = i if mode == 'g' else KS.index(mode); z, p, c = curve(F, EV[i], VV[i], EV[j], VV[j],
            n, A, t0, only=only); Z.append(z); N.append(c); P.append(p)
    Z = np.array(Z); R = math.exp(n * h); z = np.logaddexp.reduce(Z, 0); q = lim(A, z,
        most=R); b = Z.argmax(0); return q[0] / R, q[1] / R, q[2], 2 * (z - z[0]), np.array(N)[b,
            range(len(A))], 2 * (np.max(P, 0) - np.max(P))
# ------------------------------------------------------------------ made-up lists: a drawn pair takes the blur of a
# real one near it
class Maker:
    def __init__(s, k, mode,
        g): s.i = KS.index(k); s.j = s.i if mode == 'g' else KS.index(mode); s.k, s.kc = k, KS[s.j]; s.E, s.Ec = EV[
            s.i], EV[s.j]; s.O = (sp.diags(1 / (s.E @ g)) @ s.E @ sp.diags(g)).toarray(); s.wt = (1 + MID[:,
                2])**(s.kc - s.k)
    def draw(s, g, a, n, rng):
        parts = [(g * VV[s.i], None)]; ro, co, v1, v2, e = [], [], [], [], 0
        if a > 0: l = (a * g * move(VV[s.j], n)).reshape(NU, NQ); q = np.zeros_like(l); q[max(0, -n):NU - max(0,
            n)] = l[max(0, n):NU - max(0, -n)]; parts.append((q.ravel(), s.wt))
        for lam, wt in parts:
            for x in np.repeat(np.arange(NU * NQ), rng.poisson(lam)):
                u, q = divmod(x, NQ); w = 5
                while True:
                    lo, hi = max(0, u - w), min(NU, u + w + 1); b = s.O[:,
                        lo * NQ + q:hi * NQ:NQ]; b = b if wt is None else b * wt[:, None]; S = b.sum()
                    if S > 1e-3 or w > 60: break
                    w += 5
                t, uu = divmod(rng.choice(b.size, p=b.ravel() / S), b.shape[1]); sl = slice(s.E.indptr[t],
                    s.E.indptr[t + 1]); ix = s.E.indices[sl]; iu = ix // NQ + u - uu - lo; ok = (iu >= 0) & (iu <
                        NU); m = s.E.data[sl][ok].max(); co.append((iu * NQ
                            + ix % NQ)[ok]); v1.append(s.E.data[sl][ok] / m); v2.append(s.Ec.data[sl][ok]
                                / m); ro.append(np.full(ok.sum(), e)); e += 1
        r, c = np.concatenate(ro), np.concatenate(co); return [sp.csr_matrix((np.concatenate(v), (r, c)), (e,
            NU * NQ)) for v in (v1, v2)]
def setup(R, mode, a, su, sq, k=2.):
    F, t0 = ours(k, su, sq); n = round(math.log(R) / h); mk = Maker(k, mode,
        np.exp(BB @ t0)); Es, Vs = moveE(EV[mk.j], n), move(VV[mk.j], n); t = t0
    if a > 0: t = max((F.top(EV[mk.i] + a * Es, VV[mk.i] + a * Vs, x) for x in (t0, cutstart(t0, 17.))),
        key=lambda q: q[0])[1]
    return F, t0, n, mk, np.exp(BB @ t)
def job(kind, R, mode, W, su=2., sq=1.5):
    """hump: how much better or worse the reading 'the hump is theirs' (amount 0.055 and more) is than no copy;
    amount: how far the best lies over the true amount; cover: my limit"""
    a = W * R; F, t0, n, mk, g = setup(R, mode, a, su, sq); A = dict(hump=np.array([0, .055, .08, .11, .15]),
        amount=np.unique([0, a / 3, a, 2.5 * a, .08]), cover=np.concatenate([[0], np.geomspace(.001, .6,
            10)]))[kind]; ia = int(np.argmin(abs(A - a)))
    def stat(E, Ec):
        b = curve(F, E, VV[mk.i], Ec, VV[mk.j], n, A,
            t0)[0]; return 2 * (b[1:].max() - b[0]) if kind == 'hump' else 2 * (b.max()
                - b[ia]) if kind == 'amount' else lim(A, b, most=R)[0] / R
    return stat, mk, g, a, n
JF = os.path.join(HERE, 'check_pairs_948.json'); load = lambda: json.load(open(JF)) if os.path.exists(JF) else {}
JOBS = [('hump', .301, 'g', .2658, 2., 1.5, 60), ('hump', .287, 0, .279, 2., 1.5, 60), ('hump', .301, 'g', .2658, 1.3,
    .8, 40), ('hump', .287, 0, .279, 1.3, .8, 40), ('hump', .301, 'g', 0., 2., 1.5, 60), ('hump', .287, 0, 0., 2.,
        1.5, 60)] \
    + [('amount', R, m, W, 2., 1.5, 40) for R, m, W in ((.301, 'g', .10), (.301, 'g', .15), (.301, 'g', .20), (.287,
        0, .12), (.287, 0, .19), (.287, 0, .28), (.5, 'g', .05), (.5, 'g', .08), (.5, 0, .10), (.5, 0, .19), (.2, 'g',
            .04), (.2, 0, .07), (.12, 'g', .012), (.12, 0, .028), (2., 'g', .13), (2., 0, .15))] \
    + [('cover', R, m, W, 2., 1.5, 24) for R, m, W in ((.5, 'g', .05), (.5, 'g', .15), (.5, 0, .1), (.2, 'g', .04),
        (.2, 0, .07), (.12, 'g', .02), (2., 'g', .15), (.301, 'g', .1), (.287, 0, .2))]
tag = lambda j: ':'.join(str(x) for x in j[:6])
def run(sec=50.):
    t0 = time.time(); D = load()
    for j in JOBS:
        r = D.setdefault(tag(j), dict(real=None, lists=[]))
        if len(r['lists']) >= j[6]: continue
        stat, mk, g, a, n = job(*j[:6]); i = mk.i
        if r['real'] is None: r['real'] = round(float(stat(EV[i], EV[mk.j])), 3)
        while len(r['lists']) < j[6] and time.time() - t0 < sec: r['lists'].append(round(float(stat(*mk.draw(g, a, n,
            np.random.default_rng([JOBS.index(j), len(r['lists'])])))), 4))
        json.dump(D, open(JF, 'w')); print(tag(j), len(r['lists']), 'real', r['real'],
            np.round(np.percentile(r['lists'] or [0], [5, 50, 95]), 2), flush=True)
        if time.time() - t0 > sec: return print('more to do')
    print('all done')
# ------------------------------------------------------------------ what takes long besides the lists
RS = [2.7, 2, 1.5, .82, .67, .5, .4, .35, .3, .29, .25, .2, .15, .12, .08, .05]
PAGE = dict(g=[.10, .13, .31, .07, .11, .08, .05, .03, .05, .06, .04, .04, .016, .009, .019, .025], n=[.13, .15, .43,
    .10, .15, .19, .12, .06, .52, .71, .08, .07, .05, .027, .05, .06])
def table(sec=50.):
    t0 = time.time(); D = load(); T = D.setdefault('table', {})
    for R in RS:
        for m in ('g', 0):
            k = '%g:%s' % (R, m)
            if k in T: continue
            if time.time() - t0 > sec - 8: json.dump(D, open(JF, 'w')); return print('more to do')
            q = mine(R, m); T[k] = [round(float(x), 4) for x in q[:3]]
    json.dump(D, open(JF, 'w')); print('all done')
def cv():
    """which shape of our own list tells left-out pairs better, ten parts; the page's shapes by its own script
    carried over to my cells"""
    d = [x for x in (HERE,) if os.path.exists(os.path.join(x, 'pairs_948.py'))][0]; sys.path.insert(0,
        d); import pairs_948 as P
    f = np.random.default_rng(3).permutation(303) % 10; l = P.real(); i = KS.index(2.); E, V = EV[i], VV[
        i]; us = U0 + h * (np.arange(NU * 4) + .5) / 4; R = {}
    def over(S):
        o = np.zeros(NU * NQ)
        for j in range(NQ):
            q = np.linspace(max(QE[j], .03), QE[j + 1], 13); q = (q[1:] + q[:-1]) / 2
            for y in q: a = us + .2 * np.log1p(y) - .6 * np.log(y); b = a + np.log(y); a, b = np.floor(a
                / .05).astype(int), np.floor(b / .05).astype(int); ok = (b >= 0) & (a < 116) & (b <= a); np.add.at(o,
                    np.arange(NU * 4)[ok] // 4 * NQ + j, S[a[ok], b[ok]] / y / 48)
        return o
    sc = lambda g, te: float(np.log(E[te] @ g * .1).sum() - .1 * (V @ g))
    for x in range(10):
        tr, te = np.flatnonzero(f != x), np.flatnonzero(f == x); F = Sheet(); R.setdefault('mine',
            []).append(sc(np.exp(BB @ F.first(E[tr], V * .9)), te)); m = np.isin(l.I, tr); mp = -np.ones(303,
                int); mp[tr] = np.arange(len(tr)); L = P.Lis(mp[l.I[m]], l.K[m], l.W[m], l.L1[m], l.L2[m], len(tr))
        for n, sh in (('free', P.Free(1.)), ('humps', P.Peaks())): B = P.Fit(L, sh, V=[P.IN['V'].reshape(116,
            116) * .9] + [P.IN[q].reshape(116, 116).astype(float) for q in ('VL1',
                'VL2')]); B.best(); p = B.p; lf = sh.f(p[:sh.n])[0]; g = over(np.where(P.UP, np.exp(np.clip(lf[:,
                    None] + lf[None] + p[sh.n] * B.q1 + p[sh.n + 1] * B.q2, -80, 60)),
                        0)); g *= len(tr) / (.9 * (V @ g)); R.setdefault(n, []).append(sc(g, te))
    # and my reach against its own, for pairs of like weights at six places
    m1, m2 = np.exp(P.X[P.J1]), np.exp(P.X[P.J2]); r = []
    for w in (1.4, 5., 10., 20., 35., 60.): S = np.where(P.UP,
        np.exp(-.5 * ((np.log(m1 / w) / .2)**2 + (np.log(m2 / w) / .2)**2)),
            0); r.append(float(over(S) @ VV[KS.index(3)] / (S * P.IN['V'].reshape(116, 116)).sum()))
    D = load(); D['cv'] = {k: round(sum(v), 1) for k, v in R.items()}; D['reach'] = [round(x / np.median(r),
        3) for x in r]; json.dump(D, open(JF, 'w')); print(D['cv'], D['reach'])
# ------------------------------------------------------------------ plain sums
def clocks(R, slip=0.):
    """their pair and their star, first by their own metre and clock, then by ours (an own length or time is 1/sqrt R
    of itself here)"""
    G, M, r = R, R**-1.5, R**-.5; wait = r**4 / (G * M)**3; life = 1 / G; return wait * R**(-.5 + slip), life * R**-.5
def often(R, p, wait, zs=(0., .5), life=.005, w0=.015, w1=100., zstar=None):
    """pairs merging for each pair born, by our year; waits spread as wait^-p; stars made as our gas falls (or all at
    once at zstar)"""
    z = np.linspace(0, 12,
        6001); y = 1 / ((1 + z) * np.sqrt(OM * (1 + z)**3 + 1
            - OM)); tH = 977.8 / H0; back = tH * np.concatenate([[0],
                np.cumsum((y[1:] + y[:-1]) / 2) * (z[1] - z[0])]); sf = (1 + z)**2.7 / (1 + ((1 + z) / 2.9)**5.6)
    if zstar: b = np.interp(zstar, z, back); return np.array([(b - np.interp(q, z, back))**-p for q in zs])
    u = np.geomspace(w0, w1, 6000); f = u**-p; f /= np.trapezoid(f,
        u); return np.array([np.trapezoid(f * np.interp(np.interp(q, z, back) + life * R**-1.5 + wait * u, back, sf,
            right=0.), u) for q in zs])
def seen_here(R, slip=0.):
    """a pair in the last seconds, by their gravity, metre and clock, carried over; against Einstein's law with our G
    at 1/R of the weight. (rate of climb, size of the wave)"""
    G, m, f = R, 1.2 * R**-1.5, 30.; own = 96 / 5 * math.pi**(8 / 3) * (G * m)**(5 / 3) * f**(11
        / 3); D = 1e6; wave = 4 * (G * m)**(5 / 3) * (math.pi * f)**(2 / 3) / (D
            * math.sqrt(R)); fh = f * math.sqrt(R); Mh = 1.2 * R**(-1. + slip); return own * R / (96 / 5
                * math.pi**(8 / 3) * Mh**(5 / 3) * fh**(11 / 3)), wave / (4 * Mh**(5 / 3) * (math.pi * fh)**(2 / 3) / D)
def upper(n): return chi2.ppf(.95, 2 * (n + 1)) / 2
def plain(R, mode, k=2.):
    """no shape at all: each heard pair stands for 1/reach pairs; its copy at 1/R is heard by the reach there. The
    tightest of all windows of weight, all pairs seen in it given to them"""
    F, t = ours(k); i = KS.index(k); j = i if mode == 'g' else KS.index(mode); g = np.exp(BB @ t); O = np.asarray((
        sp.diags(1 / (EV[i] @ g)) @ EV[i] @ sp.diags(g)).sum(0)).ravel(); n = round(math.log(R) / h); d = (O
            * move(VV[j], n) / np.maximum(VV[i], 1e-300)).reshape(NU, NQ); D = np.zeros_like(d); D[max(0,
                -n):NU - max(0, n)] = d[max(0, n):NU - max(0, -n)]; O = O.reshape(NU, NQ)
    return min(upper(O[a:a + w, q:].sum()) / D[a:a + w, q:].sum() for w in (4, 6,
        10) for a in range(NU - w) for q in (0, 4, 5) if D[a:a + w, q:].sum() > 0) / math.exp(n * h)
def spin(S, a, b):
    """middle and spread of the spin along the way round in two classes of weight, and how often alike ones differ so"""
    G = IN['grid']; dg = G[1] - G[0]; M = IN['SM']
    def f(l): return min((minimize(lambda t: -np.log(l @ (.5 * (erf((G + dg / 2 - t[0]) / math.sqrt(2)
        / math.exp(t[1])) - erf((G - dg / 2 - t[0]) / math.sqrt(2) / math.exp(t[1])))) + 1e-300).sum(), [m,
            math.log(s)], method='Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-4)) for m in (0, .1) for s in (.03,
                .15)), key=lambda r: r.fun)
    A, B = (M > a[0]) & (M < a[1]), (M > b[0]) & (M <
        b[1]); x, y, z = f(S[A]), f(S[B]), f(S[A | B]); return x.x[0], math.exp(x.x[1]), y.x[0], math.exp(y.x[
            1]), float(chi2.sf(2 * (z.fun - x.fun - y.fun), 2))
def crowd(lo, hi, mode, k=2.):
    F, t = ours(k); i = KS.index(k); j = i if mode == 'g' else KS.index(mode); ns = [n for n in range(-60,
        0) if lo - .001 <= math.exp(n * h) <= hi + .001][::2]; Es = sum(math.exp(n * h) * moveE(EV[j],
            n) for n in ns) / len(ns); Vs = sum(math.exp(n * h) * move(VV[j],
                n) for n in ns) / len(ns); A = np.array([0, .005, .01, .02, .03, .045, .07, .1, .15, .25]); o = []
    for W in A: v, t = F.top(EV[i] + W * Es, VV[i] + W * Vs, t); o.append(F.all_shapes(t, EV[i] + W * Es,
        VV[i] + W * Vs, v))
    return lim(A, np.array(o))[0]
def near_file(n):
    for d in ('', '..'):
        if os.path.exists(os.path.join(HERE, d, n)): return os.path.join(HERE, d, n)
# ------------------------------------------------------------------ checks; m = 1 is a broken copy that must fail
near = lambda a, b, t: abs(a - b) <= t * abs(b)
def k01(m=0):
    F, t = ours(); n = VV[KS.index(2.)] @ np.exp(BB @ t); r = load()['reach']; return len(set(IN[
        'name'])) == 303 and near(n, 303,
            .03) and max(r) * (1
                + m) / min(
                    r) < 1.15, ('303 pairs, %.0f heard expected; my reach over the page\'s, for pairs at 1.4, 5, '
                        '10, 20, 35, 60 Suns: %s') % (n, ', '.join('%.2f' % x for x in r))
def k02(m=0):
    o = [clocks(R, .5 * m) for R in (.05, .2, .5, 2.)]; ok = all(near(w * R, 1, 1e-9) and near(l * R**1.5, 1,
        1e-9) for (w, l), R in zip(o, (.05, .2, .5, 2.)))
    f = lambda R, p, w: often(R, p, w)[0] / often(1., p, 1.)[0]; a = [f(R, 1., 1 / R) for R in (.5, .2,
        .05)]; b = [f(.2, p, 5.) for p in (.5, 1.5)]; c = [f(.2, p, 5**.5) for p in (1., .5, 1.5)]
    return ok and .7 < min(a) < .8 and near(c[0], .94, .02) and near(c[1], .67, .04) and near(b[0], .45,
        .06), ('by our clock a pair of theirs waits 1/R as long, not 1/sqrt R, and a star lives R^-1.5; merging '
            'for each star %.2f, %.2f, %.2f (R 0.5, 0.2, 0.05); waits as power 1/2 or 3/2 at 0.2: %.2f, %.2f '
            '(with the slip %.2f, %.2f, %.2f)') % (*a, *b, *c)
def k03(m=0):
    v = [seen_here(R, .1 * m) for R in (.05, .29, .5, 2.)]; return all(near(x, 1,
        1e-9) for q in v for x
            in q), ('climb and size of the wave from their pair = those of a pair here at 1/R the weight, same '
                'distance: off by %.0e; what the near of l adds: (l over the pair)^2 = ' \
                '%.0e') % (max(abs(x - 1) for q in v for x in q), (1.06e-5 / 3e4)**2)
def k04(m=0):
    F, t = ours(); i = KS.index(2.); r = np.random.default_rng(0); t = t + .1 * r.normal(size=len(t)); E, V = EV[
        i] + .05 * moveE(EV[0], -25), VV[i] + .05 * move(VV[0], -25); g = F.slope(t, E,
            V) * (1 + .01 * m); H = F.bend(t, E, V); w = 0
    for x in r.choice(len(t), 8, False): d = np.zeros(len(t)); d[x] = 1e-4; w = max(w, abs((F.val(t + d, E,
        V) - F.val(t - d, E, V)) / 2e-4 - g[x]) / (1 + abs(g[x])), abs(((F.slope(t - d, E, V) - F.slope(t + d, E,
            V)) / 2e-4 - H[:, x])).max() / (1 + abs(H[x, x])))
    return w < 1e-4, 'slopes and bends against differences: off by %.0e' % w
def k05(m=0):
    F, t = ours(); g = np.exp(BB @ t); i = KS.index(2.); L = EV[i] @ g; s = [((moveE(EV[i],
        round(math.log(R) / h)) @ g) / L).sum() - move(VV[i], round(math.log(R) / h)) @ g for R in (.5, .35, .2, .12,
            2.)]; s = [x * (1 - 2 * m) for x in s]; return all(x < 0 for x
                in s), ('at the best free shape alone every copy only loses (slopes %s): such a fit hides a copy, '
                    'so I sum over all shapes') % ', '.join('%.0f' % x for x in s)
_L = {}
def quick(R, mode, only=None):
    k = (R, mode, only)
    if k not in _L: _L[k] = mine(R, mode, np.array([0, .002, .005, .01, .02, .04, .08, .16, .4]), (2.,), only=only)
    return _L[k]
def T_(): return load()['table']
def k06(m=0):
    T = T_(); a = [quick(R, 'g')[0] for R in (.5, .2)]; return near(a[0], T['0.5:g'][0], .25) and near(a[1],
        T['0.2:g'][0],
            .25) and .03 < T['0.5:g'][0] * (1 + 9
                * m) < .07, 'my most W, grown to not: ' + '; '.join('R %s %.3f to %.3f' % (R, T[R + ':g'][0],
                    T[R + ':0'][0]) for R in ('2', '0.5', '0.3', '0.2', '0.12'))
def ratio(): T = T_(); return {(R, w): T['%g:%s' % (R, 'g' if w == 'g' else 0)][0] / PAGE[w][i] for i,
    R in enumerate(RS) for w in 'gn'}
def k07(m=0):
    r = ratio(); o = {k: x for k, x in r.items() if k[0] not in (.3, .29)}; q = max(max(x,
        1 / x) for x in o.values()) * (1 + m); return q < 2.2 and r[.3,
            'g'] > 4, ('mine over the page\'s: %.2f to %.2f at 14 of 16 R; at R 0.3 and 0.29 grown %.1f, %.1f, '
                'not %.2f, %.2f') % (min(o.values()), max(o.values()), r[.3, 'g'], r[.29, 'g'], r[.3, 'n'], r[.29, 'n'])
def k08(m=0):
    v = {(R, w): plain(R, w) for R in (.5, .2, .12, 2.) for w in ('g', 0)}; return all(v[R,
        'g'] * (1 + 9 * m) < x for R, x in ((.5, .08), (.2, .05), (.12, .02), (2., .2))) and all(v[R, 0] < x for R,
            x in ((.5, .19), (.2, .10), (.12, .035), (2.,
                .2))), 'plain count, no shape: ' + '; '.join('R %s %.3f to %.3f' % (R, v[R, 'g'], v[R,
                    0]) for R in (2., .5, .2, .12))
def J(kind, R, mode, W, su=2., sq=1.5): r = load()[tag((kind, R, mode, W, su,
    sq))]; return r['real'], np.array(r['lists'])
def k09(m=0):
    o = [J('hump', *x) for x in ((.301, 'g', .2658), (.287, 0, .279), (.301, 'g', .2658, 1.3, .8), (.287, 0, .279,
        1.3, .8))]; n = [int((l <= r + 20 * m).sum()) for r,
            l in o]; return max(
                n) <= 1, ('the hump at 35 as theirs: ours T %.1f (grown), %.1f (not); lists in which it is so: '
                    'middle %.0f, %.0f; as low as ours %d of %d, %d of %d; with a stiffer sheet T %.1f, %.1f and '
                    '%d of %d, %d of ' \
                    '%d') % \
        (o[0][0], o[1][0], np.median(o[0][1]), np.median(o[1][1]), n[0], len(o[0][1]), n[1], len(o[1][1]), o[2][0],
          o[3][0], n[2], len(o[2][1]), n[3], len(o[3][1]))
def k10(m=0):
    o = [J('hump', .301, 'g', 0.), J('hump', .287, 0, 0.)]; n = [float((l >= r - 30 * m).mean()) for r,
        l in o]; return all(.1 < x < .9 for x
            in n), 'empty lists do as well for that reading as ours in %.0f and %.0f of 100 (grown, not)' % (100
                * n[0], 100 * n[1])
AM = [(.301, 'g', .10), (.301, 'g', .15), (.301, 'g', .20), (.287, 0, .12), (.287, 0, .19), (.287, 0, .28), (.5, 'g',
    .05), (.5, 'g', .08), (.5, 0, .10), (.5, 0, .19), (.2, 'g', .04), (.2, 0, .07), (.12, 'g', .012), (.12, 0, .028),
        (2., 'g', .13), (2., 0, .15)]
def k11(m=0):
    o = {x: J('amount', *x) for x in AM}; n = {x: int((l >= r * (1 - m)).sum()) for x, (r,
        l) in o.items()}; return n[.301, 'g', .2] <= 2 and n[.287, 0, .28] <= 2 and n[.5, 'g', .08] <= 2 and n[.5, 0,
            .19] <= 2, 'lists with that much as far off as ours, of 40: ' + '; '.join('R %s %s W %s %d' % (R,
                'grown' if w == 'g' else 'not', W, n[R, w, W]) for R, w, W in AM)
CO = [(.5, 'g', .05), (.5, 'g', .15), (.5, 0, .1), (.2, 'g', .04), (.2, 0, .07), (.12, 'g', .02), (2., 'g', .15),
    (.301, 'g', .1), (.287, 0, .2)]
def k12(m=0):
    n = [(int((J('cover', *x)[1] * (1 - .8 * m) >= x[2]).sum()), len(J('cover',
        *x)[1])) for x in CO]; a, b = sum(x for x, y in n), sum(y for x,
            y in n); return a / b > .92, ('my own limit lies over the true amount in %d of %d lists with a copy '
                'put in (%s)') % (a, b, ', '.join('%d' % x for x, y in n))
def k13(m=0):
    a, b, c = spin(IN['S'], (8, 13), (27, 43)), spin(IN['S' if not m else 'Sr'], (13, 24), (43, 80)), spin(IN['Sr'],
        (13, 24), (43,
            80)); return .002 < a[4] < .012 and b[4] > .3 and c[
                4] < .02, ('spins with the throws\' own guess taken out: 8 to 13 Suns %.3f; %.3f, 27 to 43 %.3f; '
                    '%.3f, alike once in %.0f; 13 to 24 %.3f; %.3f, 43 to 80 %.3f; %.3f, alike %.0f in 100 (left '
                    'in: %.3f; %.3f, once in %.0f)') % (*a[:4], 1 / a[4], *b[:4], 100 * b[4], *c[2:4], 1 / c[4])
def k14(m=0):
    a = [crowd(.1, .8, w) * (1 + 4 * m) for w in ('g', 0)]; return near(a[0], .033, .15) and near(a[1], .071,
        .15), 'strewn evenly from R 0.1 to 0.8, all together at most %.3f (grown), %.3f (not); page 0.04, ' \
            '0.11' % tuple(a)
def k15(m=0):
    a, b = quick(.3, 'g', (2.2, 19.) if not m else None), quick(.3,
        'g'); i = 6; return a[3][i] > 4 and b[3][
            i] < 0, ('only our pairs of 2.2 to 19 Suns in chirp weight copied: T %.1f at amount 0.08; the whole '
                'list copied, as a copy must be: %.1f') % (a[3][i], b[3][i])
def k16(m=0):
    f = near_file('pairs_948.json'); L = json.load(open(f))['lists']['copy'] if f else None
    if L is None: return not m, 'the page\'s own file is not here'
    u = lambda q: not (q[1] < 1 and q[0] - q[2] > (4. if not m else .5)); o = [(u(x['Ft']) or u(x['Pt']), x['R'],
        x['W']) for x in L if x['W'] >= .1]; h_ = [a for a, R, W in o if R == .5]; r = [a for a, R,
            W in o if R != .5]; return sum(h_) == 29 and len(
                h_) == 32, ('the page\'s limits on its own lists, W 0.1 to 1: at half our gravity %d of %d, '
                    'elsewhere %d of %d; its lists with a copy are all "grown"') % (sum(h_), len(h_), sum(r), len(r))
def k17(m=0):
    a = often(1., 1., 1.,
        zstar=9.3 if not m else 1.); g = math.log(a[1]
            / a[0]) / math.log(1.5); T = T_(
                ); return 1. < g < 1.5, ('stars made at z 9.3, as a cold hidden sky has it in print: pairs grow '
                    'as (1+z)^%.1f, between the two cases') % g
def k18(m=0):
    d = [.5 * math.log(1 / R) * (1 + m) for R in (.86, .5, .12, .05)]; n = [.04 / .04, .11 / .015]; return near(d[1],
        .35, .02) and near(d[2], 1.06,
            .01), ('R 0.86, 0.5, 0.12, 0.05 lie %.2f, %.2f, %.2f, %.2f l down the depth; skies with stars that '
                'fit: %.0f to %.0f (POP: 3 to 17)') % (*d, *n)
def k19(m=0):
    T = T_(); b = max((v[2], k) for k,
        v in T.items()); return b[0] + 9 * m < 3, 'no lead: my best T at the table\'s R is %.1f (R %s)' % b
def k20(m=0):
    c = load()['cv']; d = {k: c[k] - c['mine'] for k in c}; return all(abs(x) < 8 - 7.9 * m for x
        in d.values(
            )), ('left-out pairs, ten parts: ln of the chance under the page\'s free shape %+.1f, its humps '
                '%+.1f, against mine: none is better told') % (d['free'], d['humps'])
CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]
def selftest():
    bad = 0; t0 = time.time()
    for f in CHECKS: t = time.time(); ok, s = f(); bad += not ok; print('%s %s %4.1f s  %s' % ('ok ' if ok else 'BAD',
        f.__name__, time.time() - t, s), flush=True)
    print('%d checks, %d bad, %.0f s' % (len(CHECKS), bad, time.time() - t0)); return not bad
def mutants():
    t0 = time.time(); miss = []
    for f in CHECKS:
        try: ok = f(1)[0]
        except Exception: ok = False
        if ok: miss.append(f.__name__)
    print('%d broken copies, %d caught%s, %.0f s' % (len(CHECKS), len(CHECKS) - len(miss),
        ' NOT: ' + ', '.join(miss) if miss else '', time.time() - t0)); return not miss
# ------------------------------------------------------------------ the page: lengths, words, quotes, numbers
def words():
    t = open(os.path.join(os.path.dirname(HERE), 'CHECK-PAIRS-948.md'),
        encoding='utf8').read(); L = t.rstrip('\n').split('\n'); f = re.sub(r'\s+', ' ',
            t); bad = ['line %d: %d signs' % (i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and x[0:1] != '|']
    if len(L) > 130: bad.append('%d lines' % len(L))
    n = len(t[t.index('**For M, in plain words.**'):].split()) - 5
    if n > 130: bad.append('last paragraph %d words' % n)
    bad += ['word: ' + w for w in ('at rest', 'the dial', 'brought near', 'motionless', 'nobody has tested',
        'device') if w in t.lower()]
    row = lambda a: [float(c.strip().strip('*')) for c in next(x for x in L if x.startswith('| '
        + a)).strip('|').split('|')[1:]]; T = T_()
    for a, m in (('mine, grown', 'g'), ('mine, not', 0)):
        for R, x in zip(RS, row(a)):
            y = T['%g:%s' % (R, m)][0]
            if abs(x - y) > (.0051 if x > .035 else .00051): bad.append('%s R %s: %s, %.4f' % (a, R, x, y))
    for a, w in (('page, grown', 'g'), ('page, not',
        'n')): bad += [] if row(a) == PAGE[w] else ['the page\'s own row ' + a]
    num = lambda k: [float(x) for x in re.findall(r'-?\d+\.?\d*',
        k()[1])]; k8, k9, k10_, k12_, k14_, k15_, k20_ = map(num, (k08, k09, k10, k12, k14, k15,
            k20)); s1, s2 = spin(IN['S'], (8, 13), (27, 43)), spin(IN['S'], (13, 24), (43, 80)); r = [x for k,
                x in ratio().items() if k[0] not in (.3, .29)]; rc = load()['reach']; o1 = often(1., 1.,
                    1.); g1 = lambda R: math.log(o1[1] / o1[0]) / math.log(1.5) - (lambda a: math.log(a[1] / a[0])
                        / math.log(1.5))(often(R, 1., 1 / R))
    nl = sum(len(v['lists']) for v in load().values() if isinstance(v, dict) and 'lists' in v)
    want = [('within a factor of 2, at 14 of its 16', max(max(r), 1 / min(r)), 1.95, .02), ('0.08 to 1.5 ℓ',
        .5 * math.log(1 / .86), .08, .07), ('−4.4 for its free chain', k20_[-2], -4.4, .02), ('+4.0 for its humps',
            k20_[-1], 4.0, .02), ('1,176', nl, 1176, 0), ('0.05 to 0.13 at ½', k8[5], .13, .03),
                ('0.04 to 0.09 at a fifth', k8[8], .09, .03), ('0.011 to 0.028 at 0.12', k8[10], .011, .05),
                    ('0.13 to 0.16 at 2', k8[2], .16, .03),
            ('is 0.99 to 1.00', min(rc), .99, .006), ('206 lists of 216', k12_[0], 206, 0), ('94 of 96', num(k16)[-2],
                94, 0), ('29 of 32', num(k16)[-4], 29, 0), ('mine there in 65 of', sum((J('cover',
                    *x)[1] >= x[2]).sum() for x in CO if x[0] == .5), 65, 0), ('chance may do that, 1 in 5',
                        1 - sum(math.comb(32, i) * .05**i * .95**(32 - i) for i in range(3)), .2, .1),
                            ('my best T at the table\'s R is 1.4', max(v[2] for v in T.values()), 1.4, .02),
                                ('0.033 grown, 0.071 not', k14_[2], .033, .02), ('T −2.4; **0 of 60', k9[1], -2.4,
                                    .03), ('T −6.4; **0 of 60', k9[2], -6.4, .01), ('43 in 100 just there', k10_[0],
                                        43, .03),
            ('T +4.5 and −7.0', k9[9], 4.5, .02), ('cut 6.3, whole −2.4', k15_[-3], 6.3, .02), ('0.119; 0.170', s2[1],
                .170, .01), ('0.124; 0.156', s2[3], .156, .01), ('94 in 100', s2[4], .94, .01), ('0.064; 0.029',
                    s1[1], .029, .02), ('0.031; 0.065', s1[3], .065, .02), ('once in 180', 1 / s1[4], 180, .05),
            ('0.94 of ours at ½', often(.5, 1., 2.)[0] / o1[0], .94, .01), ('0.87 at 0.2', often(.2, 1.,
                5.)[0] / o1[0], .87, .01), ('0.78 at 0.05', often(.05, 1., 20.)[0] / o1[0], .78, .01),
                    ('0.07 to 0.40 in the power', g1(.05), .40, .02), ('by 6 to 28 in 100', o1[0] / often(.05, 1.,
                        20.)[0] - 1, .28, .02), ('(1+z)^1.2', num(k17)[-1], 1.2, .01), ('(ℓ over the pair)², 1e-19',
                            (1.06e-5 / 3e4)**2, 1e-19, .3), ('0.15 to 0.2, grown or not', 0, 0, 0)]
    for w, x, y, tol in want:
        if w not in f: bad.append('not on the page: ' + w)
        if abs(float(x) - y) > tol * abs(y) + 1e-9: bad.append('%s: %s' % (w, x))
    rows = re.findall(r'\| \*\*In `([^`]+)`:\*\* \|(.*)\|',
        t); c = 0; D = [os.path.dirname(HERE) + '/']
    for p, r_ in rows:
        q = [x for x in [near_file(p) if p.lower().startswith('pairs') else None] + [d + p for d in D] if x
            and os.path.exists(x)]
        if p.startswith('M-RULINGS') or p.endswith(('.html', '.py')): continue
        flat = lambda s: re.sub(r'[\s\\"`()]+', '', s.replace('\n> ', '\n').replace('¦', '|').replace('lemmas/', ''))
        for a, b in re.findall(r'«([^«»]*)» → «([^«»]*)»', r_):      # carried 2026-12-29: the new words stand
            c += 1
            if not q or flat(b) not in flat(open(q[0], encoding='utf8').read()): bad.append('%s: %s' % (p, a[:60]))
    print(
        '%d lines, last paragraph %d words, %d rows with %d old texts, %d numbers held against the sums; %d amiss' % (
            len(L), n, len(rows), c, len(want) + 64, len(bad)))
    for b in bad: print('  ', b)
    return not bad
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; ok = True
    if a[0] == '--build': build(a[1]); sys.exit()
    if a[0] == '--run': dict(lists=run, table=table, cv=cv)[a[1] if len(a) > 1 else 'lists'](); sys.exit()
    if '--selftest' in a: ok &= selftest()
    if '--mutants' in a: ok &= mutants()
    if '--words' in a: ok &= words()
    sys.exit(0 if ok else 1)
