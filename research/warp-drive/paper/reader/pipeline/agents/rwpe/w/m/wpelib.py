"""WPE: shared float helpers for the node margins (FLOAT throughout; nothing here is a bound).
Reads the dump written by ev/levelM_wpe.py (WPE_DUMP=1): B4, Eo4, Ei4, O2, c, C[j][j'], mu, uu, vv, sh, RTS, ar0, pairs, ro_k/ri_k."""
import numpy as np, sys, os
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/g0'); sys.path.insert(0, S + '/rig')
VSTAR = 3.5
CASES = {'1A': (1, -2.0, 1e-05, 0.03), '2A': (2, -2.0, 3e-05, 0.01), '1S': (1, -1.1, 1e-06, 0.1), '2S': (2, -1.1, 3e-06, 0.03)}
NAME = {'1A': '(1, D_A)', '2A': '(2, D_A)', '1S': '(1, D*)', '2S': '(2, D*)'}


def load(case, suf='B0'):
    seed, ust, mu, t2 = CASES[case]
    fn = '%s/rwpe/w/ev/wpe_s%d_4_%s_%g.npz' % (S, seed, '%.1f' % ust, mu)
    Z = dict(np.load(fn))
    Z['fn'] = fn
    P = [tuple(p) for p in Z['pairs']]
    # the chosen pair: t2 as fixed, t1 = t1m (the pair with t1 != t2); fall back to (t2, t2)
    ks = [k for k, p in enumerate(P) if abs(p[1] - t2) < 1e-12 and abs(p[0] - p[1]) > 1e-12] or [k for k, p in enumerate(P) if abs(p[1] - t2) < 1e-12]
    k = ks[0]; t1, t2 = P[k]
    Z['t1'], Z['t2'] = t1, t2
    Z['a_o'], Z['a_i'] = Z['ro_%d' % k], Z['ri_%d' % k]               # the evaluator's RATES (enter phi)
    Z['b_o'], Z['b_i'] = (1 - t1) * Z['a_o'], (1 - t2) * Z['a_i']      # the rates that must be admissible for B_N (hyp. (b))
    return Z


def bulkN(Z, gam=1.0, cross=True):
    """B_N of eq:tl5-hf-bn from the dumped B4 and C (the evaluator's bulkN without its (1 - THETA) scaling); gam scales 𝔒"""
    B4, C, O2, c, mu = Z['B4'], Z['C'], Z['O2'], Z['c'], float(Z['mu'][0])
    N = C.shape[0] - 1; npts = len(O2)
    M = np.zeros((npts, 4 * (N + 1), 4 * (N + 1)))
    for j in range(N + 1):
        M[:, 4 * j:4 * j + 4, 4 * j:4 * j + 4] = B4
    pre = np.sqrt(c) * O2 ** 1.5
    O = np.zeros_like(M)
    for j in range(1, N + 1):
        for jj in range(j + 1):
            if jj < j and not cross:
                continue
            for sg in (0, 1):
                O[:, 4 * j + sg, 4 * jj:4 * jj + 4] += (pre * mu ** ((j - jj) / 2))[:, None] * C[j][jj]
    return M + gam * (O + O.transpose(0, 2, 1))


def EN(Z):
    N = Z['C'].shape[0] - 1
    return np.tile(Z['Eo4'], (1, N + 1)), np.tile(Z['Ei4'], (1, N + 1))


def lam(Bn, Do, Di, Ao, Ai, chunk=3000, vec=False):
    """lambda_max of D^-1/2 B_N D^-1/2, D = Ao Do + Ai Di, per point (Ao, Ai per point); and the Perron vector if vec"""
    n = Bn.shape[0]; out = np.zeros(n); V = np.zeros((n, Bn.shape[1])) if vec else None
    for s0 in range(0, n, chunk):
        sl = slice(s0, min(n, s0 + chunk))
        D = Ao[sl, None] * Do[sl] + Ai[sl, None] * Di[sl]
        s = 1 / np.sqrt(D)
        w, v = np.linalg.eigh(s[:, :, None] * Bn[sl] * s[:, None, :])
        out[sl] = w[:, -1]
        if vec:
            V[sl] = np.abs(v[:, :, -1]) * s
    return (out, V) if vec else out


def taus(Z, kap=None):
    kap = float(Z['KAP'][0]) if kap is None else kap
    uu, vv = Z['uu'], Z['vv']; U2, V2 = np.meshgrid(uu, vv, indexing='ij')
    t1 = U2 + kap * (V2 - 0.5); t2 = V2 + kap * (U2 + 10)
    inside = (t1 <= float(Z['ust'][0]) + 1e-12) & (t2 <= VSTAR + 1e-12)
    return t1, t2, inside


def per_point(Z, ao_uv, ai_uv):
    """broadcast (nu, nv) arrays to the points (u, v, x) in the evaluator's C order"""
    nu, nv, nx = [int(a) for a in Z['sh']]
    return np.repeat(ao_uv.reshape(-1), nx), np.repeat(ai_uv.reshape(-1), nx)
