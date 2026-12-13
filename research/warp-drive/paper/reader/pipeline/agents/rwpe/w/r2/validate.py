"""WPE R2 validation against the evaluator (FLOAT stub).  usage: validate.py CASE PARTS [RATES] [DMAX] [SUB] [SCALE]
 PARTS (comma list):
  v1   the recursion: couplings_up on the stub's node values = the evaluator's C (dumped), every point
  v2   node cells (degenerate cells at the D^kappa nodes): certified lam = the node lambda_max (eigh), per node; + interval Cholesky
  base the cell test on the grid cells (one per grid rectangle, clipped to D^kappa), leaf readings 'nodes' and 'intervals'
  cover the same, refined where lam > 1 up to depth DMAX
  pt   the stub's pointwise sup between the nodes: degenerate cells at SUB x SUB points per grid rectangle (the limit a cover
       approaches as its cells shrink)
 RATES: evaluator,R1tau (default both); any other name X reads r1/phi_<CASE>_X.npz (m/r1m.py's margin rates).  Memory: cells in blocks of 250 (RateTest.test); VmHWM printed per part.
Writes r2/validate_<CASE>_<PARTS>.json."""
import sys, json, time, numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/m')
from ratetest import *
from stub import provider, MU_EXACT, USTAR
from wpelib import bulkN, EN, lam as lam_eig, taus, per_point
case = sys.argv[1]; PARTS = sys.argv[2].split(',')
RATESEL = sys.argv[3].split(',') if len(sys.argv) > 3 else ['evaluator', 'R1tau']
DMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 4
SUB = int(sys.argv[5]) if len(sys.argv) > 5 else 4
SCALE = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0     # cover only: the rates raised by this factor
def hwm():
    return int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024
R = dict(case=case, parts=PARTS, rates=RATESEL, dmax=DMAX, sub=SUB, scale=SCALE)
T0 = time.process_time()
P, Z = provider(case)
N = Z['C'].shape[0] - 1; nu, nv, nx = [int(a) for a in Z['sh']]
th1, th2 = Fr(float(Z['t1'])), Fr(float(Z['t2']))
r1 = np.load('%s/rwpe/w/r1/phi_%s_t.npz' % (S, case))
kk = int(np.argmin(np.abs(r1['pairs'][:, 0] - Z['t1']) + np.abs(r1['pairs'][:, 1] - Z['t2'])))
RATES = {'evaluator': (Z['uu'], Z['a_o'], Z['vv'], Z['a_i']), 'R1tau': (Z['uu'], r1['tao_%d' % kk], Z['vv'], r1['tai_%d' % kk])}
for rn in RATESEL:                      # any other name X: the chosen pair's rates in r1/phi_<case>_X.npz (e.g. m4_1.01 from m/r1m.py)
    if rn not in RATES:
        rx = np.load('%s/rwpe/w/r1/phi_%s_%s.npz' % (S, case, rn)); RATES[rn] = (Z['uu'], rx['tao_%d' % kk], Z['vv'], rx['tai_%d' % kk])
if 'v1' in PARTS:
    names = set(P.names())
    Cx = couplings_up(lambda k: P.A[k].reshape(-1)[:, None], N, names)
    err = 0.0; neg = 0.0
    for j in range(N + 1):
        for jj in range(j + 1):
            a = Cx[j][jj][:, 0, :]; b = Z['C'][j][jj]
            err = max(err, float(np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-300) * (np.abs(b) > 0))))
            neg = min(neg, float(np.min(a - b)))
    R['V1'] = dict(max_rel=err, min_diff=neg); del Cx
    print('V1 recursion vs evaluator C: max rel %.2e, min (ours - theirs) %.2e  [VmHWM %d MB]' % (err, neg, hwm()), flush=True)
if 'v2' in PARTS:
    Bn = bulkN(Z); Do, Di = EN(Z); kap = float(Z['KAP'][0]); t1g, t2g, ins = taus(Z)
    for rn in RATESEL:
        rt = RATES[rn]; Pr, _ = provider(case, rates=rt)
        T = RateTest(Pr, N, MU_EXACT[case], th1, th2, USTAR[case])
        C = Cells(T.dom); ids = []; ij = []
        for i in range(nu):
            for j in range(nv):
                k = C.add(float(Z['uu'][i]), float(Z['uu'][i]), float(Z['vv'][j]), float(Z['vv'][j]))
                if k is not None:
                    ids.append(k); ij.append((i, j))
        t = time.process_time(); r = T.test(C, ids, chol=True); ct = time.process_time() - t
        bo = (1 - Z['t1']) * np.asarray(rt[1]); bi = (1 - Z['t2']) * np.asarray(rt[3])
        Ao_t = np.interp(t1g, Z['uu'], bo); Ai_t = np.interp(t2g, Z['vv'], bi)
        Ao, Ai = per_point(Z, Ao_t + kap * Ai_t, Ai_t + kap * Ao_t)
        le = lam_eig(Bn, Do, Di, Ao, Ai).reshape(nu, nv, nx).max(axis=2)
        lc = np.array(r['lam']); lref = np.array([le[i, j] for (i, j) in ij]); d = (lc - lref) / lref
        R['V2_' + rn] = dict(n_nodes=len(ids), cert_max=float(lc.max()), eig_max=float(lref.max()), rel_min=float(d.min()), rel_max=float(d.max()),
                             chol_pass=int(np.sum(r['chol'])), cert_pass=int(np.sum(lc <= 1)), agree=int(np.sum((lc <= 1) == r['chol'])), cpu_s=ct)
        print('V2 %-9s node cells %d: certified max lam %.6f, eigh max %.6f, rel diff [%.1e, %.1e]; pass cert %d chol %d (agree %d); %.1f s  [VmHWM %d MB]' % (
            rn, len(ids), lc.max(), lref.max(), d.min(), d.max(), np.sum(lc <= 1), np.sum(r['chol']), R['V2_' + rn]['agree'], ct, hwm()), flush=True)
    del Bn, Do, Di
for rn in RATESEL:
    rt = RATES[rn]
    if 'base' in PARTS or 'cover' in PARTS:
        for leaf in (('nodes', 'intervals') if 'base' in PARTS else ('nodes',)):
            Pr, _ = provider(case, rates=rt, leaf=leaf)
            T = RateTest(Pr, N, MU_EXACT[case], th1, th2, USTAR[case])
            C, ext = grid_cells(T.dom, Z['uu'], Z['vv']); base = list(range(len(C)))
            t = time.process_time(); r0 = T.test(C, base); ct0 = time.process_time() - t
            beyond = [i for i in base if C.u1[i] > Z['uu'][-1] + 1e-12 or C.v1[i] > Z['vv'][-1] + 1e-12]
            inner = np.array([i not in set(beyond) for i in base])
            rec = dict(n_cells=len(base), base_max=float(r0['lam'].max()), base_max_on_grid=float(r0['lam'][inner].max()),
                       base_over1=int(np.sum(r0['lam'] > 1)), base_over_0990=int(np.sum(r0['lam'] > 1 / 1.01)), cells_beyond_grid=len(beyond),
                       beyond_max=float(r0['lam'][~inner].max()) if (~inner).any() else None, cpu_base_s=ct0,
                       base_quantiles=[float(q) for q in np.quantile(r0['lam'], [0.5, 0.9, 0.99, 1.0])])
            i0 = int(np.argmax(r0['lam'])); rec['base_argmax'] = [C.u0[i0], C.u1[i0], C.v0[i0], C.v1[i0]]
            msg = 'base %s %-9s cells %d: max lam %.5f (on the grid %.5f; %d > 1, %d > 1/1.01; %d cells beyond the last u node, max %s) at %s, %.1f s' % (
                rn, leaf, len(base), rec['base_max'], rec['base_max_on_grid'], rec['base_over1'], rec['base_over_0990'], len(beyond),
                ('%.5f' % rec['beyond_max']) if rec['beyond_max'] else '-', np.round(rec['base_argmax'], 4).tolist(), ct0)
            if leaf == 'nodes' and 'cover' in PARTS:
                t = time.process_time(); cv = T.cover(C, base, target=1.0, dmax=DMAX, maxcells=150000, scale=SCALE); ct = time.process_time() - t
                rec.update(leaves=len(cv['leaves']), leaves_max=float(cv['lam'].max()), leaves_over1=int(np.sum(cv['lam'] > 1)),
                           depth_stats=cv['depth_stats'], cpu_cover_s=ct, cells_made=len(C))
                bad = [(cv['leaves'][q], float(cv['lam'][q])) for q in np.argsort(cv['lam'])[::-1][:12] if cv['lam'][q] > 1]
                rec['worst_leaves'] = [[C.u0[i], C.u1[i], C.v0[i], C.v1[i], l, C.depth[i]] for i, l in bad]
                msg += '; cover (rates x %g) depth <= %d: %d leaves, max lam %.5f, %d fail, depth stats %s, %.1f s' % (SCALE, DMAX, rec['leaves'], rec['leaves_max'],
                                                                                                    rec['leaves_over1'], rec['depth_stats'], ct)
            R['V3_%s_%s' % (rn, leaf)] = rec
            print(msg + '  [VmHWM %d MB]' % hwm(), flush=True)
    if 'pt' in PARTS:
        Pr, _ = provider(case, rates=rt)
        T = RateTest(Pr, N, MU_EXACT[case], th1, th2, USTAR[case])
        C = Cells(T.dom); ids = []
        uu, vv = Z['uu'], Z['vv']
        us = np.unique(np.concatenate([uu[i] + (uu[i + 1] - uu[i]) * np.arange(SUB) / SUB for i in range(nu - 1)] + [uu[-1:]]))
        ust_f = float(USTAR[case])
        if ust_f > uu[-1] + 1e-12:              # the strip beyond the last u node (the stub continues the data constantly there)
            h = (uu[-1] - uu[-2]) / SUB; us = np.unique(np.concatenate([us, np.arange(uu[-1] + h, ust_f + 1e-12, h), [ust_f]]))
        vs = np.unique(np.concatenate([vv[j] + (vv[j + 1] - vv[j]) * np.arange(SUB) / SUB for j in range(nv - 1)] + [vv[-1:]]))
        for a in us:
            for b in vs:
                k = C.add(float(a), float(a), float(b), float(b))
                if k is not None:
                    ids.append(k)
        t = time.process_time(); r = T.test(C, ids); ct = time.process_time() - t
        lam_ = r['lam']; o = np.argsort(lam_)[::-1]
        onnode = np.array([(np.min(np.abs(uu - C.u0[i])) < 1e-12 and np.min(np.abs(vv - C.v0[i])) < 1e-12) for i in ids])
        strip = np.array([C.u0[i] > uu[-1] + 1e-12 for i in ids])
        rec = dict(n_points=len(ids), sup=float(lam_.max()), sup_nodes=float(lam_[onnode].max()), sup_between=float(lam_[~onnode & ~strip].max()),
                   n_strip=int(strip.sum()), sup_strip=float(lam_[strip].max()) if strip.any() else None,
                   over1=int(np.sum(lam_ > 1)), over1_between=int(np.sum((lam_ > 1) & ~onnode)), cpu_s=ct,
                   top=[[C.u0[ids[q]], C.v0[ids[q]], float(lam_[q]), bool(onnode[q])] for q in o[:12]])
        R['PT_%s' % rn] = rec
        print('pt %s SUB %d: %d points, sup lam %.5f (at nodes %.5f, between %.5f, strip beyond the last u node %s over %d points), %d > 1 (%d off the nodes), top %s, %.1f s  [VmHWM %d MB]' % (
            rn, SUB, len(ids), rec['sup'], rec['sup_nodes'], rec['sup_between'], ('%.5f' % rec['sup_strip']) if rec['sup_strip'] else '-', rec['n_strip'], rec['over1'], rec['over1_between'],
            [[round(x, 4) if isinstance(x, float) else x for x in t_] for t_ in rec['top'][:4]], ct, hwm()), flush=True)
R['cpu_s'] = time.process_time() - T0; R['VmHWM_MB'] = hwm()
json.dump(R, open('%s/rwpe/w/r2/validate_%s_%s_%s%s%s%s.json' % (S, case, '_'.join(PARTS), '_'.join(RATESEL), '_sub%d' % SUB if 'pt' in PARTS else '',
          '_d%d' % DMAX if 'cover' in PARTS else '', '' if SCALE == 1.0 else '_x%g' % SCALE), 'w'), indent=1)
print('cpu %.1f s, VmHWM %d MB' % (R['cpu_s'], R['VmHWM_MB']))
