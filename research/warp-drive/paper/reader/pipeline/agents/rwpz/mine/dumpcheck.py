"""R-WP-Z: which radius WPE's dumps carry in their weights (FLOAT).  Independent of sources.seed and seedr: R_s(u, v) is
solved here by bisection on G(R) = 2R + log((R-1)/(R+1)) = v - 2u + log((u+1)/(u-1)) (eq:tl5-seed-radius, logged),
in numpy longdouble.  The dump's weights are zb = Eo4[:,3]/(2 O2), z = Ei4[:,3]/(2 O2) at its nodes (uu, vv, 15 x)."""
import sys, os, json
import numpy as np
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, os.path.join(S_, 'g0'))
import sources as SR   # only for the approximant's R (control)
def nodes(n): return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
def gauss(n): return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
def Rseed(u, v):
    u = np.asarray(u, np.longdouble); v = np.asarray(v, np.longdouble)
    H = v - 2 * u + np.log((u + 1) / (u - 1))
    lo = np.full(H.shape, 1 + np.longdouble(1e-15)); hi = np.full(H.shape, np.longdouble(80))
    for _ in range(200):
        mid = (lo + hi) / 2
        G = 2 * mid + np.log((mid - 1) / (mid + 1))
        lo = np.where(G < H, mid, lo); hi = np.where(G < H, hi, mid)
    return (lo + hi) / 2
out = {}
for seed, ust, mu in ((1, -2.0, '1e-05'), (2, -2.0, '3e-05'), (1, -1.1, '1e-06'), (2, -1.1, '3e-06')):
    Z = np.load(os.path.join(S_, 'wpe', 'ev', 'wpe_s%d_4_%.1f_%s.npz' % (seed, ust, mu)))
    k_i, k_o, e_i, e_o, l_v, l_u = json.load(open(os.path.join(S_, 'g0', 'final3_s%d.json' % seed)))['%.2f' % ust]['par']
    uu, vv = Z['uu'], Z['vv']; nx = Z['O2'].size // (len(uu) * len(vv))
    sh = (len(uu), len(vv), nx)
    U, V = np.meshgrid(uu, vv, indexing='ij')
    Rs = Rseed(U, V)
    zbs = (np.exp(np.longdouble(k_o)) * Rs ** (-np.longdouble(e_o)) * np.exp(-np.longdouble(l_u) * (U + 10)))[:, :, None]
    zs = (np.exp(np.longdouble(k_i)) * Rs ** (-np.longdouble(e_i)) * np.exp(-np.longdouble(l_v) * (V - np.longdouble(0.5))))[:, :, None]
    zbd = (Z['Eo4'][:, 3] / (2 * Z['O2'])).reshape(sh); zd = (Z['Ei4'][:, 3] / (2 * Z['O2'])).reshape(sh)
    # approximant (control)
    C = np.load(os.path.join(S_, 'g0', 'appC_R528_264_40_48.npz' if seed == 1 else 'appC2_R528_264_40_48.npz'))
    F, U3, V3, X3 = SR.approx_from_cheb({k: C[k] for k in C.files}, SR.Chart(-10.0, -1.1, 0.5, 3.5), nodes(48), nodes(37), gauss(15), 1)
    iu = np.nonzero(U3[:, 0, 0] <= ust + 1e-9)[0]
    assert np.allclose(U3[iu, 0, 0], uu) and np.allclose(V3[0, :, 0], vv)
    Ra = F['R'].val[iu]
    zba = np.exp(k_o) * Ra ** (-e_o) * np.exp(-l_u * (U3[iu] + 10)); za = np.exp(k_i) * Ra ** (-e_i) * np.exp(-l_v * (V3[iu] - 0.5))
    rel = lambda a, b: float(np.max(np.abs(np.asarray(a, float) / np.asarray(b, float) - 1)))
    case = '%d%s' % (seed, 'A' if ust < -1.5 else 'S')
    out[case] = dict(nodes=int(zbd.size), umax=float(uu.max()), Rs_min=float(Rs.min()),
                     dump_x_spread_zb=float(np.max(np.ptp(zbd, axis=2) / zbd.mean(axis=2))),
                     dump_x_spread_z=float(np.max(np.ptp(zd, axis=2) / zd.mean(axis=2))),
                     dump_vs_seed_zb=rel(zbd, zbs), dump_vs_seed_z=rel(zd, zs),
                     dump_vs_approx_zb=rel(zbd, zba), dump_vs_approx_z=rel(zd, za),
                     R_over_Rs=[float((Ra / Rs[:, :, None]).min()), float((Ra / Rs[:, :, None]).max())])
    print(case, json.dumps(out[case]), flush=True)
json.dump(out, open(os.path.join(S_, 'rwpz', 'mine', 'dumpcheck.json'), 'w'), indent=1)
