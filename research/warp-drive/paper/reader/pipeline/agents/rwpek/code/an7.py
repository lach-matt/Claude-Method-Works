"""WPE-K: the pointwise lambda between the nodes under R-WPE's four data models (S/rwpe/an6.py, copied and generalised to
rates with arbitrary knots).  FLOAT throughout.
usage: an7.py CASE SUB RATESPEC [MODELS] [TAG]
  RATESPEC: 'wpe:<var>' -> the chosen pair of S/wpe/r1/phi_<case>_<var>.npz (t = R1, ev = the evaluator's rates as in r1/,
            c1, c2 = R1c, m4_1.01 = R1m); 'ev' -> the evaluator's RATES from the dump; or a path to an npz with ko, ao, ki, ai
            (the rates that enter phi for the chosen pair; the hat rates are (1 - t) x those)
  MODELS: comma list of lin, geo, cubv, cub (default all four), as an6.py:
    lin  multilinear in (u, v) of the assembled inputs B4, Eo4, Ei4, sqrt(c) Om^3 and the couplings C[j][j'] (output level)
    geo  log-multilinear wherever a quantity keeps one sign over the grid at that x node, multilinear elsewhere
    cub  not-a-knot cubic spline in v and in u;  cubv  cubic spline in v, linear in u
Rates read as the text reads them: at tau, with the tilt, times (1 - theta).  Points: a SUB x SUB lattice per grid rectangle,
in D^kappa (tau <= bound + 1e-12), u <= the last u node (the D_A strip apart, as an6/WPE).  lambda = lambda_max(D^-1/2 B_N
D^-1/2), max over the x nodes.  Writes out/an7_<case>_<TAG>_sub<SUB>.json."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
from scipy.interpolate import CubicSpline


def get_rates(case, spec, Z):
    if spec == 'ev':
        return Z['uu'], Z['a_o'], Z['vv'], Z['a_i']
    if spec.startswith('wpe:'):
        return r1_rates(case, spec[4:])
    d = np.load(spec)
    return np.asarray(d['ko'], float), np.asarray(d['ao'], float), np.asarray(d['ki'], float), np.asarray(d['ai'], float)


def main(case, SUB, spec, DMS, tag, kap=None):
    Z = load(case); nu, nv, nx = [int(a) for a in Z['sh']]; N = Z['C'].shape[0] - 1; n4 = 4 * (N + 1)
    uu, vv = Z['uu'], Z['vv']; kap = float(Z['KAP'][0]) if kap is None else kap; ust = float(Z['ust'][0]); mu = float(Z['mu'][0])
    t1, t2 = float(Z['t1']), float(Z['t2'])
    ko, ao, ki, ai = get_rates(case, spec, Z)
    bo_n, bi_n = (1 - t1) * np.asarray(ao, float), (1 - t2) * np.asarray(ai, float)
    iu = np.triu_indices(4)
    pairs = [(j, jj) for j in range(1, N + 1) for jj in range(j + 1)]
    parts = [Z['B4'][:, iu[0], iu[1]], Z['Eo4'], Z['Ei4'], (np.sqrt(Z['c']) * Z['O2'] ** 1.5)[:, None]] + [Z['C'][j][jj] for (j, jj) in pairs]
    F = np.concatenate(parts, axis=1).reshape((nu, nv, nx, -1)); K = F.shape[-1]
    sgn = np.sign(F); geo_ok = (np.all(sgn > 0, axis=(0, 1)) | np.all(sgn < 0, axis=(0, 1)))

    def lin_axis(G, nodes, tg, axis):
        k = np.clip(np.searchsorted(nodes, tg, side='right') - 1, 0, len(nodes) - 2)
        w = np.clip((tg - nodes[k]) / (nodes[k + 1] - nodes[k]), 0, 1)
        A = np.take(G, k, axis=axis); B = np.take(G, k + 1, axis=axis)
        shp = [1] * G.ndim; shp[axis] = len(tg)
        return A + w.reshape(shp) * (B - A)

    def interp(G, nodes, tg, axis, kind):
        if kind == 'lin':
            return lin_axis(G, nodes, tg, axis)
        if kind == 'geo':
            L = lin_axis(G, nodes, tg, axis)
            with np.errstate(divide='ignore', invalid='ignore'):
                E = np.sign(np.take(G, [0], axis=axis)) * np.exp(lin_axis(np.log(np.abs(G)), nodes, tg, axis))
            return np.where(geo_ok, E, L)
        return CubicSpline(nodes, G, axis=axis)(tg)

    def assemble(Fp):
        n = Fp.shape[0]
        M = np.zeros((n, n4, n4))
        B = np.zeros((n, 4, 4)); B[:, iu[0], iu[1]] = Fp[:, :10]; B = B + np.triu(B, 1).transpose(0, 2, 1)
        for j in range(N + 1):
            M[:, 4 * j:4 * j + 4, 4 * j:4 * j + 4] = B
        Eo, Ei, pre = Fp[:, 10:14], Fp[:, 14:18], Fp[:, 18]
        O = np.zeros_like(M)
        for q, (j, jj) in enumerate(pairs):
            cv = Fp[:, 19 + 4 * q:23 + 4 * q]
            for sg in (0, 1):
                O[:, 4 * j + sg, 4 * jj:4 * jj + 4] += (pre * mu ** ((j - jj) / 2))[:, None] * cv
        return M + O + O.transpose(0, 2, 1), np.tile(Eo, (1, N + 1)), np.tile(Ei, (1, N + 1))

    def lattice(nodes, sub):
        return np.unique(np.concatenate([nodes[i] + (nodes[i + 1] - nodes[i]) * np.arange(sub) / sub for i in range(len(nodes) - 1)] + [nodes[-1:]]))
    us, vs = lattice(uu, SUB), lattice(vv, SUB)
    U, V = np.meshgrid(us, vs, indexing='ij')
    T1 = U + kap * (V - 0.5); T2 = V + kap * (U + 10)
    ins = (T1 <= ust + 1e-12) & (T2 <= 3.5 + 1e-12)
    onu = np.array([np.min(np.abs(uu - a)) < 1e-12 for a in us]); onv = np.array([np.min(np.abs(vv - b)) < 1e-12 for b in vs])
    node = onu[:, None] & onv[None, :]
    bo_tau = pl_eval(ko, bo_n, T1); bi_tau = pl_eval(ki, bi_n, T2)
    out = dict(case=case, sub=SUB, spec=spec, tag=tag, kap=kap, n_points=int(ins.sum()), n_nodes=int((ins & node).sum()), models={})
    T0 = time.process_time(); LAMS = {}
    for dm in DMS:
        LAM = np.full(U.shape, np.nan)
        for c0 in range(0, len(vs), 8):
            cs = slice(c0, min(len(vs), c0 + 8))
            Fv = interp(F, vv, vs[cs], 1, 'cub' if dm in ('cub', 'cubv') else dm)
            Fuv = interp(Fv, uu, us, 0, 'cub' if dm == 'cub' else ('lin' if dm == 'cubv' else dm))
            m = ins[:, cs]
            if not m.any():
                continue
            Fp = Fuv[m].reshape(-1, K)
            Bn, Do, Di = assemble(Fp)
            bo = bo_tau[:, cs][m]; bi = bi_tau[:, cs][m]
            Ao = np.repeat(bo + kap * bi, nx); Ai = np.repeat(bi + kap * bo, nx)
            D = Ao[:, None] * Do + Ai[:, None] * Di
            s = 1 / np.sqrt(D)
            w = np.linalg.eigvalsh(s[:, :, None] * Bn * s[:, None, :])[:, -1].reshape(-1, nx).max(axis=1)
            sub_ = LAM[:, cs]; sub_[m] = w; LAM[:, cs] = sub_
            del Fv, Fuv, Fp, Bn, Do, Di
        LAMS[dm] = LAM
        Lb = np.where(ins & ~node, LAM, -np.inf); Ln = np.where(ins & node, LAM, -np.inf)
        o = np.argsort(np.where(ins, LAM, -np.inf).ravel())[::-1][:5]
        top = [(round(float(us[a]), 4), round(float(vs[b]), 4), round(float(LAM[a, b]), 5)) for a, b in (np.unravel_index(q, U.shape) for q in o)]
        out['models'][dm] = dict(sup=float(np.max(np.where(ins, LAM, -np.inf))), sup_nodes=float(Ln.max()), sup_between=float(Lb.max()),
                                 n_over1=int(np.sum(ins & (LAM > 1))), n_over1_between=int(np.sum(ins & ~node & (LAM > 1))), top=top)
        print('%s %-12s sub %d %-5s sup %.5f nodes %.5f between %.5f  >1: %d  top %s' % (case, tag, SUB, dm, out['models'][dm]['sup'], Ln.max(), Lb.max(),
              out['models'][dm]['n_over1'], top[:3]), flush=True)
    out['cpu_s'] = time.process_time() - T0; out['VmHWM_MB'] = hwm()
    json.dump(out, open('%s/out/an7_%s_%s_sub%d.json' % (W, case, tag, SUB), 'w'), indent=1)
    print('%s %s points %d (nodes %d) cpu %.1f s VmHWM %d MB' % (case, tag, out['n_points'], out['n_nodes'], out['cpu_s'], out['VmHWM_MB']), flush=True)
    return out


if __name__ == '__main__':
    case, SUB, spec = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    DMS = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] else ['lin', 'geo', 'cubv', 'cub']
    tag = sys.argv[5] if len(sys.argv) > 5 else spec.replace('/', '_').replace(':', '_')
    main(case, SUB, spec, DMS, tag)
