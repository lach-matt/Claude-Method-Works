"""WPP: the validation of P1-P4 and the M4 point functions against the evaluator (levelM_dz.py 38c26247, run as the dump copy
levelM_wpp.py) at COMB27's choice, quantity by quantity, and the costs.

Two modes per case:
  (E) the evaluator's own C_P^0 = CP0v and C_(P,0)^0 = CP00v as inputs: every quantity must reproduce the evaluator to its
      rounding (the Ball contains the evaluator's float, or the two agree to 1e-12 relative);
  (T) the text's C_P^0 = max(g_1 C_S^h, C_S^f), C_(P,0)^0 = max(g_1 C_(0,0)^h, C_(0,0)) with g_1 = 1 + 2 s_flat formed here
      from the evaluator's C_S^h, C_S^f, C_(0,0)^h, C_(0,0): the signed difference is the evaluator's G1X = 1 + 2 max(SBLIST).
Signed differences are (evaluator - WPP)/WPP at each point; 'sup' compares the evaluator's maximum over the points with the
largest upper end of the Balls (the product suprema), in decades.
The letters, couplings, k_1's, absorptions, first-order and recovery constants and the rate factors are the evaluator's
(FLOAT): this is a check of the assembly, not a bound."""
import sys, os, re, json, math, time
from fractions import Fraction as Fr
import numpy as np
import wpp as W
from wpp import Ball, P1, products, cMq, asb

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASES = {(1, '-2.0'): dict(name='(1, D_A)', mu='1e-05', sb='3e-4', x='0.2', theta='0.6875'),
         (2, '-2.0'): dict(name='(2, D_A)', mu='3e-05', sb='1e-4', x='0.25', theta='0.75'),
         (1, '-1.1'): dict(name='(1, D*)', mu='1e-06', sb='1e-3', x='0.65', theta='0.75'),
         (2, '-1.1'): dict(name='(2, D*)', mu='3e-06', sb='1e-4', x='0.45', theta='0.875')}


def case_of(fn):
    m = re.search(r'wppdump_s(\d+)_(-?[\d.]+)_mu', os.path.basename(fn))
    return (int(m.group(1)), m.group(2))


def load(fn):
    Z = np.load(fn)
    return {k: np.asarray(Z[k]) for k in Z.files}


def stat(f, b, tol=1e-12):
    """evaluator float f against the Ball b: containment, signed relative difference (f - mid)/|mid|, width, suprema"""
    f = np.broadcast_to(np.asarray(f, float), b.mid.shape).astype(float)
    mid, lo, up = b.mid, b.lower(), b.upper()
    den = np.where(np.abs(mid) > 0, np.abs(mid), np.where(np.abs(f) > 0, np.abs(f), 1.0))
    rel = (f - mid) / den
    inside = (f >= lo) & (f <= up)
    agree = inside | (np.abs(rel) <= tol)
    wid = np.where(np.abs(mid) > 0, (up - lo) / np.where(np.abs(mid) > 0, np.abs(mid), 1.0), up - lo)
    sf, su = float(np.max(f)), float(np.max(up))
    return dict(n=int(f.size), contained=float(inside.mean()), agree=float(agree.mean()), rel_min=float(rel.min()),
                rel_med=float(np.median(rel)), rel_max=float(rel.max()), width_max=float(wid.max()),
                sup_eval=sf, sup_wpp=su, sup_dec=(math.log10(sf / su) if sf > 0 and su > 0 else (0.0 if sf == su else None)),
                sup_in=bool(float(np.max(lo)) <= sf <= su))


def inputs_E(D, c):
    x = float(c['x'])
    R22, R22Q = float(D['R22']), float(D['R22Q'])
    I = dict(k1mu=D['k1mu'], xpsi=x * R22, xpsiq=x * R22Q, zfr=D['zfr'], C1=D['ent_C1'], krec=D['ent_krec'], C1r=D['ab_C1rx'],
             krecr=D['ab_krecr'], k2=D['k2'], C10=D['w0_C10m'], krec0=D['w0_krec0'], f0=D['f0'], f1=D['f1'], f2o=D['f2o'],
             f2i=D['f2i'], CP0=D['CP0v'], CP00=D['w0_CP00v'])
    return I


def inputs_T(D, c):
    I = inputs_E(D, c)
    del I['CP0'], I['CP00']
    I.update(CSh=D['CShm'], CSf=D['CSfm'], C00h=D['C00hm'], C00=D['C00xm'])
    return I


def shape_of(D):
    keys = ['Lk%d' % a for a in range(1, 5)] + ['LR%d' % a for a in range(5)] + ['Q11_%d' % s for s in range(4)] + \
           ['f0', 'f1', 'f2o', 'f2i', 'CP0v', 'ent_C1', 'ent_krec', 'zfr', 'd_CP']
    return np.broadcast_shapes(*[np.shape(D[k]) for k in keys])


def build(D, c, mode='E'):
    sh = shape_of(D)
    bc = lambda a: np.array(np.broadcast_to(np.asarray(a, float), sh))
    Lk = [None] + [bc(D['Lk%d' % a]) for a in range(1, 5)]
    LR = [bc(D['LR%d' % a]) for a in range(5)]
    H = [bc(D['Q11_%d' % s]) for s in range(4)]
    t0 = time.process_time()
    p = P1(Lk, LR, H, c['sb'], c['mu'], float(c['theta']))
    t1 = time.process_time()
    I = inputs_E(D, c) if mode == 'E' else inputs_T(D, c)
    I = {k: bc(v) for k, v in I.items()}
    o = products(I, p)
    t2 = time.process_time()
    return p, o, dict(P1=t1 - t0, products=t2 - t1, n=int(np.prod(sh)))


def validate(fn):
    D = load(fn)
    c = CASES[case_of(fn)]
    errs = [k for k in D if k.startswith('ERR_')]
    out = dict(case=c['name'], dump=os.path.basename(fn), dump_errors=errs, shape=list(shape_of(D)))
    assert abs(float(D['mu']) - float(c['mu'])) <= 1e-12 * float(c['mu']) and abs(float(D['sb']) - float(c['sb'])) <= 1e-12 * float(c['sb'])
    assert abs(float(D['x']) - float(c['x'])) <= 1e-12
    gf = lambda k: (float(D[k]) if k in D and np.size(D[k]) == 1 else None)
    out['scalars'] = dict(R22=float(D['R22']), R22Q=float(D['R22Q']), G1X=gf('G1X'), g1_text=1 + 2 * float(c['sb']),
                          g1_eval_loop=gf('g1'), cMq1_eval=gf('cMq1'), cMq2_eval=gf('cMq2'), k2=[float(np.min(D['k2'])), float(np.max(D['k2']))],
                          k1mu=[float(np.min(D['k1mu'])), float(np.max(D['k1mu']))], thl=[float(t) for t in np.atleast_1d(D['thl'])])
    p, o, tE = build(D, c, 'E')
    R = {}
    # ---- P1, P2: counts, q, the g's, c^M q
    for key, mine in (('csm', 'cnat'), ('cD', 'cD'), ('cD7', 'cD7'), ('cB27', 'cB'), ('cR27', 'cO'), ('cV27', 'cV'), ('cO27', 'cd'),
                      ('cZ27', 'cZ')):
        for n in range(5):
            R['%s_%d (%s)' % (mine, n, key)] = stat(D['%s_%d' % (key, n)], p.C[mine][n])
    for n in range(5):
        if 'crm_%d' % n in D:
            R['crho_%d' % n] = stat(D['crm_%d' % n], p.crm[n])
    for j in range(5):
        for jj in range(j):
            R['q_%d%d' % (j, jj)] = stat(D['qq%d%d' % (j, jj)], p.q[j][jj])
    for n in range(5):
        R['aD_%d' % n] = stat(D['aD_%d' % n], p.aD[n])
        R['bD_%d' % n] = stat(D['bD_%d' % n], p.bD[n])
    s7, rm, q, C = p.s7, p.rm, p.q, p.C
    w7 = lambda cc: [sum((rm ** (j - jj) * q[j][jj] * s7[jj] * cc[jj] for jj in range(j + 1)), Ball(np.zeros(p.sh))) for j in range(5)]
    bK = dict(B=w7(C['cB']), R=w7([C['cO'][n] + 1.0 for n in range(5)]), V=w7(C['cV']), O=w7(C['cd']), Z=w7(C['cZ']))
    for k in 'BRVOZ':
        for n in range(5):
            R['bK27%s_%d' % (k, n)] = stat(D['bK27%s_%d' % (k, n)], bK[k][n])
    R['g_(J,s) (gx)'] = stat(D['gx'], p.gJs)
    mu_f = float(c['mu'])
    if 'gxr' in D:
        R['g^l_(rho,t) (mu^-1/2 gxr)'] = stat(mu_f ** -0.5 * D['gxr'], p.grt)
    th = '%g' % float(c['theta'])
    if 'gRq_' + th in D:
        R['g_(rho,q) (gRq_%s)' % th] = stat(D['gRq_' + th], p.grq)
    if 'THPl_' + th in D:
        R['g^l_(rho,q) (THPl_%s)' % th] = stat(D['THPl_' + th], p.grql)
        R['g_rho^l = min (conv_r)'] = stat(np.minimum(D['THPl_' + th], mu_f ** -0.5 * D['gxr']), p.grhol)
    R['cMq1'] = stat(D['cMq1'], p.M['cMq1'])
    R['cMq2'] = stat(D['cMq2'], p.M['cMq2'])
    # ---- P3, P4, M4 (mode E)
    KDold = np.sqrt(sum((D['aD_%d' % j] * D['d_CP'] + D['bD_%d' % j] * D['KK']) ** 2 for j in range(5)))
    EV = dict(kA=D['d_kA'], kB=D['kB'], fx=D['ab_fx'], CPv=D['d_CP'], CPr=D['d_CPr'], CPz=D['d_CP0'], CPp=D['d_CPp'], K=D['KK'],
              Kr=D['KKr'], K0=D['KK0'], Kp=D['KKp_'], KD=KDold, KDr=D['KDr'] * D['d_CPr'], KD0=D['KD0'], Kal=D['KDn_'],
              ao=D['e_ao'], ai=D['e_ai'], bro=(D['f0'] + D['f2o'] * D['KDr']) * D['d_CPr'],
              bri=(D['f1'] + D['f2i'] * D['KDr']) * D['d_CPr'], b0o=D['f0'] * D['d_CP0'] + D['f2o'] * D['KD0'],
              b0i=D['f1'] * D['d_CP0'] + D['f2i'] * D['KD0'])
    for k, f in EV.items():
        R['E:' + k] = stat(f, o[k])
    R['E:CP0 (CP0v)'] = stat(D['CP0v'], o['CP0'])
    out['KD_is_KDn'] = bool(np.array_equal(D['KD'], D['KDn_']))
    out['ao_check'] = float(np.max(np.abs(D['e_ao'] - (D['f0'] * D['d_CP'] + D['f2o'] * D['KDn_'])) / D['e_ao']))
    # ---- mode T: the text's C_P^0 and C_(P,0)^0 with g_1 = 1 + 2 s_flat
    pT, oT, tT = build(D, c, 'T')
    RT = {}
    for k, f in list(EV.items()) + [('CP0', D['CP0v']), ('CP00', D['w0_CP00v'])]:
        RT['T:' + k] = stat(f, oT[k])
    out['mode_E'] = R
    out['mode_T'] = RT
    # the P3 triples at the supremum (mode E and T), for the record
    trip = {}
    for nm in ('sP0', 'sPp', 'Pp', 'P'):
        trip[nm] = dict(E=[float(np.max(b.upper())) for b in o[nm]], T=[float(np.max(b.upper())) for b in oT[nm]])
    out['P3_sup'] = trip
    out['cpu'] = dict(E=tE, T=tT)
    # ---- the R22 part (x^psi = x R22 with R22 the max over (s_flat, theta) of the run): sized from the record's p22.rec
    out['R22_rec'] = r22_at(case_of(fn), c)
    # mode R: as E, but x^psi = x times the record's ratio at the chosen (s_flat, theta) in place of its maximum R22 over
    # the run's (s_flat, theta) (x^psi_q keeps x R22Q: its ratio per (s_flat, theta) is not recorded)
    rr = out['R22_rec'].get('ratio_at_choice')
    if rr is not None:
        sh = shape_of(D)
        bc = lambda a: np.array(np.broadcast_to(np.asarray(a, float), sh))
        I = {k: bc(v) for k, v in inputs_E(D, c).items()}
        I['xpsi'] = bc(float(c['x']) * rr)
        oR = products(I, p)
        out['mode_R'] = {'R:' + k: stat(EV[k], oR[k]) for k in ('kA', 'K', 'Kp', 'K0', 'KD', 'KD0', 'Kal', 'ao', 'ai', 'b0o', 'b0i')}
    out['fx_bound_dec'] = math.log10(1 / (1 - float(c['x']) * float(D['R22Q'])))
    return summarize(out)


def r22_at(cs, c):
    fn = os.path.join(S, 'comb27', 'levelV_s%d_4_%s_vq_dDK_XSC.json' % cs)
    try:
        J = json.load(open(fn))
    except Exception as e_:
        return dict(err=repr(e_))
    U = list(J)[0]
    rec = J[U]['p22']['4']
    key = '%g|%g|%g' % (float(c['mu']), float(c['sb']), float(c['theta']))
    r = rec['rec'].get(key, {})
    R22 = rec['R22'].get('%g' % float(c['mu']))
    rats = {k: v['ratio'] for k, v in rec['rec'].items()}
    return dict(R22=R22, R22Q=rec['R22Q'].get('%g' % float(c['mu'])), ratio_at_choice=r.get('ratio'), key=key,
                argmax=max(rats, key=rats.get), x_psi_eval=float(c['x']) * R22, x_psi_at_choice=float(c['x']) * r.get('ratio', float('nan')))


def summarize(out):
    """worst lines per mode"""
    E = out['mode_E']
    worstE = max(E.items(), key=lambda kv: max(abs(kv[1]['rel_min']), abs(kv[1]['rel_max'])))
    nE = sum(1 for v in E.values() if v['agree'] < 1.0)
    out['summary_E'] = dict(quantities=len(E), all_agree=(nE == 0), not_agreeing=[k for k, v in E.items() if v['agree'] < 1.0],
                            worst=(worstE[0], worstE[1]['rel_min'], worstE[1]['rel_max']),
                            contained_all=[k for k, v in E.items() if v['contained'] == 1.0].__len__(),
                            max_width=max(v['width_max'] for v in E.values()),
                            sup_all_in=all(v['sup_in'] or abs(v['sup_dec'] or 0) < 1e-12 for v in E.values()))
    T = out['mode_T']
    out['summary_T'] = {k: dict(rel_min=v['rel_min'], rel_max=v['rel_max'], sup_dec=v['sup_dec']) for k, v in T.items()}
    return out


def costs(fn, ncell=4000):
    """CPU seconds (process time) of the proved assembly: P1 and products over the case's points in both modes, and
    WPPProvider per cell (both ends and the corners) over closed-form inputs spanning the dump's ranges"""
    D = load(fn)
    c = CASES[case_of(fn)]
    out = dict(case=c['name'])
    for mode in ('E', 'T'):
        t0 = time.process_time(); p, o, t = build(D, c, mode); out['assembly_' + mode] = dict(t, total=time.process_time() - t0)
    n = out['assembly_E']['n']
    out['per_point_us'] = 1e6 * out['assembly_T']['total'] / n
    # the provider per cell: a base whose cell enclosures are the dump's values at random points widened by 1e-3 each way
    # (the x's by 1e-4), so the cell evaluation runs on the case's magnitudes; the base itself costs an array lookup
    from slabg import IV
    import wpp_tests as T
    rng = np.random.default_rng(3)
    idx = rng.integers(0, n, ncell)
    flat = lambda a: np.broadcast_to(np.asarray(a, float), shape_of(D)).reshape(-1)
    srcs = {('Lk%d' % a): flat(D['Lk%d' % a]) for a in range(1, 5)}
    srcs.update({('LR%d' % a): flat(D['LR%d' % a]) for a in range(5)})
    srcs.update({('H%d' % s_): flat(D['Q11_%d' % s_]) for s_ in range(4)})
    for k, v in inputs_T(D, c).items():
        srcs[k] = np.broadcast_to(np.asarray(v, float), shape_of(D)).reshape(-1)
    V = {k: v[idx].copy() for k, v in srcs.items()}

    class IdxBase:
        label = 'FLOAT'
        labels = {k: 'FLOAT' for k in V}
        def names(self): return sorted(V)
        def _w(self, k): return 1e-4 if k in ('xpsi', 'xpsiq') else 1e-3
        def cell(self, k, C, ids): v = V[k][ids]; return IV(v * (1 - self._w(k)), v * (1 + self._w(k)))
        def corners(self, k, C, ids):
            v = V[k][ids]; w = self._w(k)
            return np.stack([v * (1 - w), v, v, v * (1 + w)], axis=1)[:, :, None]
        def scalar(self, k): raise KeyError(k)
        def rates(self): return None, None, 'FLOAT'
    fp = IdxBase()
    Cc = None
    wp = W.WPPProvider(fp, c['sb'], c['mu'], float(c['theta']))
    # the cost per call against the batch size: t(n) = a + b n (SLAB-G calls the provider once per batch of cells)
    batch = {}
    for nb in (1, 8, 64, 512):
        reps = max(1, 64 // nb)
        wp._cache.clear()
        t0 = time.process_time()
        for r_ in range(reps):
            ids_ = np.arange(r_ * nb, (r_ + 1) * nb) % ncell
            wp._cache.clear(); wp.cell('ao', Cc, ids_); wp.corners('ao', Cc, ids_)
        batch[nb] = (time.process_time() - t0) / reps
    out['per_call_s_by_batch'] = batch
    ids = np.arange(ncell)
    wp._cache.clear()
    t0 = time.process_time(); iv = wp.cell('ao', Cc, ids); t1 = time.process_time()
    for k in ('ai', 'bro', 'bri', 'b0o', 'b0i'):
        wp.cell(k, Cc, ids)
    t2 = time.process_time()
    cr = wp.corners('ao', Cc, ids); t3 = time.process_time()
    assert np.all(iv.lo <= iv.hi)
    out['provider'] = dict(cells=ncell, cell_first_s=t1 - t0, cell_rest_cached_s=t2 - t1, corners_s=t3 - t2,
                           per_cell_us=1e6 * (t1 - t0) / ncell, per_cell_corners_us=1e6 * (t3 - t2) / ncell,
                           base_label=fp.label, label=wp.labels['ao'])
    out['store'] = store_costs(fp, c, ncell)
    return out


class _GrowCells:
    """stands in for SLAB-G's Cells in the per-cell-id store: append-only, len() = cells added so far"""
    kids = None

    def __init__(self):
        self.n = 0

    def __len__(self):
        return self.n


def store_costs(fp, c, ncell, sizes=(1, 4, 16, 64, 256)):
    """CPU seconds per fill of the per-cell-id store (the path SLAB-G's refinement takes: each refinement asks for its
    children, so each fill is one build of the counts and products for the new cells, both ends and the corners),
    lean (no g's: the default when only a_o, a_i and the b's are kept) and full; fitted as t = a + b n"""
    res = {}
    for tag, keep in (('lean', W.WPPProvider.KEEP), ('full', W.WPPProvider.KEEP + ('gJs', 'grhol'))):
        wl = W.WPPProvider(fp, c['sb'], c['mu'], float(c['theta']), keep=keep)
        C = _GrowCells(); pts = []
        for nb in sizes:
            reps = max(2, 32 // nb)
            for r_ in range(reps):
                if C.n + nb > ncell:
                    break
                ids = np.arange(C.n, C.n + nb); C.n += nb
                t0 = time.process_time(); wl.cell('ao', C, ids); wl.corners('ao', C, ids); pts.append((nb, time.process_time() - t0))
        n_ = np.array([p[0] for p in pts], float); t_ = np.array([p[1] for p in pts])
        b_, a_ = np.polyfit(n_, t_, 1)
        res[tag] = dict(lean=wl.lean, fills=len(pts), builds=wl.stats['builds'], a_fixed_s=float(a_), b_per_cell_ms=1e3 * float(b_),
                        mean_by_size={int(nb): float(np.mean(t_[n_ == nb])) for nb in sizes if np.any(n_ == nb)})
    return res


def records(cs):
    """the dump copy's record (levelV_*_WPP.json) against COMB27's (levelV_*_XSC.json): every numeric leaf"""
    a = os.path.join(S, 'wpp', 'ev', 'levelV_s%d_4_%s_vq_dDK_WPP.json' % cs)
    b = os.path.join(S, 'comb27', 'levelV_s%d_4_%s_vq_dDK_XSC.json' % cs)
    A, B = json.load(open(a)), json.load(open(b))
    diffs = []; nnum = [0]

    def walk(x, y, path):
        if isinstance(x, dict) and isinstance(y, dict):
            for k in set(x) | set(y):
                if k not in x or k not in y:
                    diffs.append((path + '/' + k, 'missing in ' + ('WPP' if k not in x else 'XSC'))); continue
                walk(x[k], y[k], path + '/' + k)
        elif isinstance(x, list) and isinstance(y, list):
            if len(x) != len(y):
                diffs.append((path, 'length %d vs %d' % (len(x), len(y)))); return
            for i, (u, v) in enumerate(zip(x, y)):
                walk(u, v, path + '[%d]' % i)
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            nnum[0] += 1
            if x != y and not (isinstance(x, float) and isinstance(y, float) and math.isnan(x) and math.isnan(y)):
                diffs.append((path, x, y))
        elif x != y:
            diffs.append((path, str(x)[:60], str(y)[:60]))
    walk(A, B, '')
    tim = [d for d in diffs if re.search(r'(time|_s$|sec|cpu|wall)', d[0], re.I)]
    return dict(numeric_leaves=nnum[0], differing=len(diffs), timing_like=len(tim), non_timing=[d for d in diffs if d not in tim][:30])


if __name__ == '__main__':
    if sys.argv[1] == 'records':
        print(json.dumps({'%s' % (cs,): records(cs) for cs in CASES if os.path.exists(os.path.join(S, 'wpp', 'ev', 'levelV_s%d_4_%s_vq_dDK_WPP.json' % cs))}, indent=1, default=str))
