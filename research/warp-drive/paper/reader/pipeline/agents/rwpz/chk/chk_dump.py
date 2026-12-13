"""WP-Z: which radius the float evaluator's weights use.  For each WPE dump (S/wpe/ev/wpe_s*_4_*.npz, read only), the
weights the dump carries, zb = Eo4[:,3]/(2 O2) and z = Ei4[:,3]/(2 O2), against the six-parameter family built with
(a) the seed radius R_s(u, v) of lem:tl5-seed and (b) the approximant's R(u, v, x), at the dump's own nodes (FLOAT)."""
import sys, os, json
import numpy as np
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, os.path.join(S_, 'rwpz', 'run', 'ref', 'mex', 'g0'))
import sources as SR
def nodes(n): return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
def gauss(n): return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
G0 = os.path.join(S_, 'rwpz', 'run', 'ref', 'mex', 'g0')
APP = {1: 'appC_R528_264_40_48.npz', 2: 'appC2_R528_264_40_48.npz'}
out = {}
for seed, ust, mu in ((1, -2.0, '1e-05'), (2, -2.0, '3e-05'), (1, -1.1, '1e-06'), (2, -1.1, '3e-06')):
    Z = np.load(os.path.join(S_, 'wpe', 'ev', 'wpe_s%d_4_%s_%s.npz' % (seed, ('%.1f' % ust), mu)))
    par = json.load(open(os.path.join(S_, 'g0', 'final3_s%d.json' % seed)))['%.2f' % ust]['par']
    k_i, k_o, e_i, e_o, l_v, l_u = par
    C = np.load(os.path.join(G0, APP[seed])); ch = SR.Chart(-10.0, -1.1, 0.5, 3.5)
    F, U, V, X = SR.approx_from_cheb({k: C[k] for k in C.files}, ch, nodes(48), nodes(37), gauss(15), 1)
    u = U[:, 0, 0]; iu = np.nonzero(u <= ust + 1e-9)[0]
    assert np.allclose(u[iu], Z['uu']) and np.allclose(V[0, :, 0], Z['vv'])
    Ur, Vr = U[iu], V[iu]
    Ra = F['R'].val[iu]
    Rs = SR.seed(Ur, Vr, X[iu], 1)['R'].val
    w = lambda R: (np.exp(k_i) * R ** (-e_i) * np.exp(-l_v * (Vr - 0.5)), np.exp(k_o) * R ** (-e_o) * np.exp(-l_u * (Ur + 10)))
    zs, zbs = w(Rs); za, zba = w(Ra)
    zd = (Z['Ei4'][:, 3] / (2 * Z['O2'])).reshape(Ur.shape); zbd = (Z['Eo4'][:, 3] / (2 * Z['O2'])).reshape(Ur.shape)
    rel = lambda a, b: float(np.max(np.abs(a / b - 1)))
    case = '%d%s' % (seed, 'A' if ust < -1.5 else 'S')
    out[case] = dict(nodes=int(Ur.size), dump_vs_seed_z=rel(zd, zs), dump_vs_seed_zb=rel(zbd, zbs),
                     dump_vs_approx_z=rel(zd, za), dump_vs_approx_zb=rel(zbd, zba),
                     R_over_Rs=[float((Ra / Rs).min()), float((Ra / Rs).max())],
                     Rs_x_spread=float(np.max(np.ptp(Rs, axis=2))), R_x_spread_rel=float(np.max(np.ptp(Ra, axis=2) / Ra.mean(axis=2))))
    print(case, json.dumps(out[case]), flush=True)
json.dump(out, open(os.path.join(S_, 'rwpz', 'chk', 'chk_dump.json'), 'w'), indent=1)
