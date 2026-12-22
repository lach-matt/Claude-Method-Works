"""WPE-K step 5: R-WPE's fixed per-cell test R2 (ratetest.RateTest.test, exact rate minimum, outward rounding, Collatz-Wielandt
certificate; interval Cholesky as the cross-check) for given rates on given covers.  FLOAT inputs (the stub).
usage: r2check.py CASE RATES.npz COVERS [SCALE] [chol]
  RATES.npz : ko, ao, ki, ai (the chosen pair's rates entering phi; hat = (1 - t) x those), e.g. r/r1ca_*.npz, r/cand_*.npz,
              or wpe:<var> for S/wpe/r1/phi_<case>_<var>.npz
  COVERS    : comma list of d<k> (the uniform depth-k cover of the evaluator's grid rectangles, as WPE's r1c.py), own (the
              leaves stored in RATES.npz by r1ca.py or r2cover.py, rebuilt from their binary64 boxes), pt<s> (the pointwise lambda
              on the stub itself on an s x s lattice per grid rectangle: no cells)
  SCALE     : the rates multiplied by SCALE (alpha_l, beta_l rounded down), e.g. 1.01
Prints, per cover: cells, max lam, cells failing, the 50/90/99 % quantiles and (with chol) the Cholesky agreement."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import ratetest
from ratetest import RateTest
from slabg import grid_cells, Cells


def rates_of(case, spec):
    if spec.startswith('wpe:'):
        return r1_rates(case, spec[4:]), None
    d = np.load(spec)
    return (np.asarray(d['ko'], float), np.asarray(d['ao'], float), np.asarray(d['ki'], float), np.asarray(d['ai'], float)), d


def uniform(T, uu, vv, depth):
    C, _ = grid_cells(T.dom, uu, vv); ids = list(range(len(C)))
    for _ in range(depth):
        nxt = []
        for i in ids:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        ids = nxt
    return C, ids


def own(T, d):
    C = Cells(T.dom); ids = []
    for (u0, u1, v0, v1), dp in zip(d['boxes'], d['depth']):
        i = C.add(float(u0), float(u1), float(v0), float(v1), int(dp))
        assert i is not None
        ids.append(i)
    return C, ids


def stub_points(case, Z, P, ko, ao, ki, ai, SUB, scale=1.0, blk=400):
    """the pointwise lambda on the stub itself (per-order multilinear interpolants, eq:tl5-hf-bn formed at the point, rates read
    at tau with the tilt, hat = (1 - t) x), on a SUB x SUB lattice per grid rectangle inside D^kappa (the strip column included).
    By lem. (cells imply points) every rate passing R2 on any cover has this lambda <= 1 everywhere.  FLOAT."""
    from ratetest import mbar
    import cand
    N = Z['C'].shape[0] - 1; kap = kapp = float(Z['KAP'][0]); t1, t2 = float(Z['t1']), float(Z['t2'])
    pu, pv = cand.lattice_pts(Z, SUB, kap, kapp)
    names = set(P.names()); lam = np.zeros(len(pu))
    bo = scale * (1 - t1) * pl_eval(ko, ao, pu + kapp * (pv - 0.5)); bi = scale * (1 - t2) * pl_eval(ki, ai, pv + kap * (pu + 10))
    A_ = bo + kap * bi; B_ = bi + kapp * bo
    for s0 in range(0, len(pu), blk):
        sl = slice(s0, min(len(pu), s0 + blk))
        A = interp_points(P, pu[sl], pv[sl])
        Mb = mbar(lambda nm: A[nm], N, names, MU_EXACT[case])
        Eo = np.concatenate([np.stack([A['Eo_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([A['Ei_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        D = A_[sl, None, None] * Eo + B_[sl, None, None] * Ei
        s = 1 / np.sqrt(D)
        lam[sl] = np.linalg.eigvalsh(s[..., :, None] * Mb * s[..., None, :])[..., -1].max(axis=1)
    return pu, pv, lam


def main(case, spec, covers, scale=1.0, chol=False):
    Z = load(case); N = Z['C'].shape[0] - 1; uu, vv = Z['uu'], Z['vv']; t1, t2 = float(Z['t1']), float(Z['t2'])
    (ko, ao, ki, ai), d = rates_of(case, spec)
    if d is not None and 'kap' in d.files:
        ratetest.set_kappa(Fr(float(d['kap'])).limit_denominator(10 ** 6), Fr(float(d['kapp'])).limit_denominator(10 ** 6))
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    out = {}
    for cv in covers:
        t0 = time.process_time()
        if cv.startswith('pt'):
            pu, pv, lam = stub_points(case, Z, P, ko, ao, ki, ai, int(cv[2:]), scale)
            k = int(np.argmax(lam))
            rec = dict(points=len(pu), max=float(lam.max()), over1=int(np.sum(lam > 1)), argmax=[float(pu[k]), float(pv[k])], cpu=time.process_time() - t0)
            out[cv] = rec
            print('%s %s x%g stub pointwise %-4s points %6d | max lam %.6f at (%.4f, %.4f), %d above 1 | cpu %.1f VmHWM %d' % (
                case, spec.split('/')[-1], scale, cv, len(pu), rec['max'], pu[k], pv[k], rec['over1'], rec['cpu'], hwm()), flush=True)
            continue
        C, ids = own(T, d) if cv == 'own' else uniform(T, uu, vv, int(cv[1:]))
        r = T.test(C, ids, scale=scale, chol=chol)
        lam = r['lam']
        rec = dict(cells=len(ids), max=float(lam.max()), fail=int(np.sum(lam > 1)), q=[float(q) for q in np.quantile(lam, [0.5, 0.9, 0.99])],
                   cpu=time.process_time() - t0)
        if chol:
            rec['chol_pass'] = int(np.sum(r['chol'])); rec['chol_disagree'] = int(np.sum(r['chol'] != (lam <= 1)))
        out[cv] = rec
        if cv == 'own':
            dep = np.array([C.depth[i] for i in ids]); rec['depth_hist'] = np.bincount(dep).tolist()
        print('%s %s x%g cover %-4s cells %6d | R2 max lam %.6f, %d fail | q50/90/99 %.4f %.4f %.4f%s | cpu %.1f VmHWM %d' % (
            case, spec.split('/')[-1], scale, cv, len(ids), rec['max'], rec['fail'], *rec['q'],
            (' | chol pass %d disagree %d' % (rec['chol_pass'], rec['chol_disagree'])) if chol else '', rec['cpu'], hwm()), flush=True)
    ratetest.set_kappa()
    tag = spec.split('/')[-1].replace('.npz', '').replace(':', '_')
    fn = '%s/out/r2_%s_%s_x%g.json' % (W, case, tag, scale)
    prev = json.load(open(fn)) if os.path.exists(fn) else {}       # several runs on one rates file and scale add their covers
    prev.update(out)
    json.dump(prev, open(fn, 'w'), indent=1)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0], a[1], a[2].split(','), float(a[3]) if len(a) > 3 and a[3] != 'chol' else 1.0, 'chol' in a)
