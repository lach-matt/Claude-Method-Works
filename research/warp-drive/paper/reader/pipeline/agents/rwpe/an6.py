"""R-WPE check 6: the pointwise lambda between the nodes under several interpolation models of the evaluator's node data.
FLOAT throughout.  usage: an6.py CASE [SUB] [RATES] [DATAMODELS]   RATES: t (R1 tau-rates, default) or ev (the evaluator's rates)
Data models (applied to every input of B_N and E at each x node, tensor product in v then u):
  lin  multilinear in (u, v) of the assembled inputs B4, Eo4, Ei4, sqrt(c) Om^3 and the couplings C[j][j'] (output level;
       WPE's stub interpolates the per-order terms M, F, H and recomputes C by the recursion, so this is a different model)
  geo  log-multilinear wherever a quantity keeps one sign over the grid at that x node, multilinear elsewhere
  cub  not-a-knot cubic spline in v and in u (smooth through the nodes)
  cubv cubic spline in v, linear in u
Rate models:
  tau  the rates as PL functions of tau (as the text reads them), tilt (a_o + kap a_i, a_i + kap a_o), (1 - theta)
  M0   the node rates read on u and v (a_o(u), a_i(v)), no tilt: the evaluator's own reading
  uv   the same rates' node values b(tau(u_i, v_j)) interpolated multilinearly in (u, v): rates aligned with the data cells
lambda = lambda_max(D^-1/2 B_N D^-1/2), max over the x nodes; points in D^kappa (tau1 <= u* + 1e-12, tau2 <= 7/2 + 1e-12)
with u <= the last u node (the D_A strip is left out, as WPE reports it apart)."""
import sys, json, time, numpy as np
from scipy.interpolate import CubicSpline
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m')
from wpelib import load
case = sys.argv[1]; SUB = int(sys.argv[2]) if len(sys.argv) > 2 else 4; RSEL = sys.argv[3] if len(sys.argv) > 3 else 't'
Z = load(case); nu, nv, nx = [int(a) for a in Z['sh']]; N = Z['C'].shape[0] - 1; n4 = 4 * (N + 1)
uu, vv = Z['uu'], Z['vv']; kap = float(Z['KAP'][0]); ust = float(Z['ust'][0]); mu = float(Z['mu'][0])
t1, t2 = float(Z['t1']), float(Z['t2'])
if RSEL == 't':
    r1 = np.load('%s/rwpe/w/r1/phi_%s_t.npz' % (S, case))
    kk = int(np.argmin(np.abs(r1['pairs'][:, 0] - t1) + np.abs(r1['pairs'][:, 1] - t2)))
    tao, tai = r1['tao_%d' % kk], r1['tai_%d' % kk]
else:
    tao, tai = Z['a_o'], Z['a_i']
bo_n, bi_n = (1 - t1) * tao, (1 - t2) * tai
def hwm():
    return int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024
# features per (u, v, x) node
iu = np.triu_indices(4)
pairs = [(j, jj) for j in range(1, N + 1) for jj in range(j + 1)]
def feats():
    sh = (nu, nv, nx)
    parts = [Z['B4'][:, iu[0], iu[1]], Z['Eo4'], Z['Ei4'], (np.sqrt(Z['c']) * Z['O2'] ** 1.5)[:, None]]
    parts += [Z['C'][j][jj] for (j, jj) in pairs]
    return np.concatenate(parts, axis=1).reshape(sh + (-1,))
F = feats(); K = F.shape[-1]
sgn = np.sign(F)
geo_ok = (np.all(sgn > 0, axis=(0, 1)) | np.all(sgn < 0, axis=(0, 1)))          # (nx, K)
def lin_axis(G, nodes, tg, axis):
    k = np.clip(np.searchsorted(nodes, tg, side='right') - 1, 0, len(nodes) - 2)
    w = (tg - nodes[k]) / (nodes[k + 1] - nodes[k]); w = np.clip(w, 0, 1)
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
# rates at the lattice points
Ug, Vg = np.meshgrid(uu, vv, indexing='ij')
bo_tau = np.interp(T1, uu, bo_n); bi_tau = np.interp(T2, vv, bi_n)
bo_g = np.interp(Ug + kap * (Vg - 0.5), uu, bo_n); bi_g = np.interp(Vg + kap * (Ug + 10), vv, bi_n)
def uvinterp(G):
    return lin_axis(lin_axis(G, vv, vs, 1), uu, us, 0)
RATES = dict(tau=(bo_tau, bi_tau), uv=(uvinterp(bo_g), uvinterp(bi_g)), M0=(np.interp(U, uu, bo_n), np.interp(V, vv, bi_n)))
TILT = dict(tau=kap, uv=kap, M0=0.0)          # M0: the node rates read on u and v, no tilt (the evaluator's own reading)
DMS = sys.argv[4].split(',') if len(sys.argv) > 4 else ['lin', 'geo', 'cubv', 'cub']
out = dict(case=case, sub=SUB, rates_sel=RSEL, n_points=int(ins.sum()), n_nodes=int((ins & node).sum()), geo_linear_features=int((~geo_ok).sum()), models={})
T0 = time.process_time()
for dm in DMS:
    LAM = np.full(U.shape, np.nan); dmin = np.inf
    for c0 in range(0, len(vs), 8):
        cs = slice(c0, min(len(vs), c0 + 8))
        Fv = interp(F, vv, vs[cs], 1, 'cub' if dm in ('cub', 'cubv') else dm)
        Fuv = interp(Fv, uu, us, 0, 'cub' if dm == 'cub' else ('lin' if dm == 'cubv' else dm))     # (nus, nc, nx, K)
        m = ins[:, cs]
        Fp = Fuv[m].reshape(-1, K)
        Bn, Do, Di = assemble(Fp)
        dmin = min(dmin, float(Do[:, 0].min()), float(Di[:, 1].min()))
        for rm in RATES:
            bo, bi = RATES[rm]; bo = bo[:, cs][m]; bi = bi[:, cs][m]
            tk = TILT[rm]; Ao = np.repeat(bo + tk * bi, nx); Ai = np.repeat(bi + tk * bo, nx)
            D = Ao[:, None] * Do + Ai[:, None] * Di
            s = 1 / np.sqrt(D)
            w = np.linalg.eigvalsh(s[:, :, None] * Bn * s[:, None, :])[:, -1].reshape(-1, nx).max(axis=1)
            key = (dm, rm)
            if key not in out['models']:
                out['models'][key] = np.full(U.shape, np.nan)
            L = out['models'][key]; sub_ = L[:, cs]; sub_[m] = w; L[:, cs] = sub_
        del Fv, Fuv, Fp, Bn, Do, Di
    out.setdefault('dmin', {})[dm] = dmin
res = {}
vk = vv  # tau2 knots
for (dm, rm), L in out['models'].items():
    Lb = np.where(ins & ~node, L, -np.inf); Ln = np.where(ins & node, L, -np.inf)
    o = np.argsort(np.where(ins, L, -np.inf).ravel())[::-1][:6]
    top = []
    for q in o:
        a, b = np.unravel_index(q, U.shape); u_, v_ = us[a], vs[b]
        jv = np.searchsorted(vv, v_, side='right') - 1; jv = min(jv, nv - 2)
        kinks = vk - kap * (u_ + 10)                     # v-positions of the tau2-knots on this u-line
        kin = kinks[(kinks > vv[jv] - 1e-12) & (kinks < vv[jv + 1] + 1e-12)]
        top.append(dict(u=round(float(u_), 4), v=round(float(v_), 4), lam=round(float(L[a, b]), 5), node=bool(node[a, b]), on_u_node=bool(onu[a]),
                        v_cell=[round(float(vv[jv]), 4), round(float(vv[jv + 1]), 4)], tau2_kinks_in_cell=[round(float(x), 4) for x in kin]))
    res['%s/%s' % (dm, rm)] = dict(sup=float(np.max(np.where(ins, L, -np.inf))), sup_nodes=float(Ln.max()), sup_between=float(Lb.max()),
                                   n_over1=int(np.sum(ins & (L > 1))), n_over1_between=int(np.sum(ins & ~node & (L > 1))), top=top)
    print('%s %-5s %-4s sup %.5f nodes %.5f between %.5f  >1: %d  top %s' % (case, dm, rm, res['%s/%s' % (dm, rm)]['sup'], Ln.max(), Lb.max(),
          res['%s/%s' % (dm, rm)]['n_over1'], [(t['u'], t['v'], t['lam']) for t in top[:3]]), flush=True)
out['models'] = res; out['cpu_s'] = time.process_time() - T0; out['VmHWM_MB'] = hwm()
json.dump(out, open('%s/rwpe/an6_%s_%s_sub%d.json' % (S, case, RSEL, SUB), 'w'), indent=1)
print('points %d (nodes %d), D diag min %s, geo->lin features %d, cpu %.1f s, VmHWM %d MB' % (out['n_points'], out['n_nodes'], out['dmin'], out['geo_linear_features'], out['cpu_s'], out['VmHWM_MB']))
