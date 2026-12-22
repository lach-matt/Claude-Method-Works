"""chains on the provisional D* approximant's level-3 rates (computed); same bookkeeping as chain.py"""
import numpy as np, sys, json
import sources as S, lemmaF as LF, drive0 as D0, lvl3, final as FN, chain as CH, closing as CL
src = sys.argv[1]; ustar = float(sys.argv[2]) if len(sys.argv) > 2 else -1.1; MU = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-4
F, U, V, X = FN.build(src, ustar)
geo = LF.pointwise(F, U, V, X, N=2, full=True); cd = lvl3.commutator_data(F, U, V, X, N=3)
Fs = S.seed(U, V, X, 2)
u = U[:, 0, 0]; v = V[0, :, 0]
iu = np.nonzero(u <= ustar + 1e-9)[0]; jv = np.arange(len(v))
geo = FN.restrict(geo, iu, jv); cd = {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) else val) for k, val in cd.items()}
Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
p = np.array(json.load(open('final_%s.json' % src.replace(':', '_').replace('/', '_')))['%.2f' % ustar]['par'])
zL, zLb = D0.weights(p, Ur, Vr, Rs)
k_i, k_o, e_i, e_o, l_v, l_u = p
B, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=True)
B = lvl3.add_comm(B, geo, cd)
dpi = cd['dpiT'] + 3 * np.sqrt(cd['piE2'])
a = np.array([0.5, 0.5, 0, 0, 0]); D2 = np.diag([0.5, 0.5, 1, 1, 0])
B = B + (2 * geo['O2'] * geo['nX'] * np.sqrt(MU) * FN.C1 * 2 * dpi)[:, None, None] * (0.5 * (np.outer(a, a) + D2))[None]
ar = LF.ray_rates(B, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
ur = u[iu]
a_o, a_i, A, Bv = LF.lp_rates(ar, D0.TS, ur, v)
sw = CL.single_and_weighted(ur, v, a_o, a_i)
print('%s u* = %.2f level 3: A = %.3f B = %.3f log10 F3^2 = %.2f; per unit g: M1 = %.3g, Mw = %.3g' % (src, ustar, A, Bv, np.log10(sw['F2']), sw['M1'], sw['Mw']), flush=True)
cache = {}
for theta in (1.0, 0.5):
    lo, hi = 1e-60, 1.0
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        if CH.greedy(ar, ur, v, mid, theta, cache) is not None:
            lo = mid
        else:
            hi = mid
    cuts = CH.greedy(ar, ur, v, lo, theta, cache)
    if cuts is None:
        print('  greedy: no chain closes even at x = 1e-60'); continue
    w, rows = CH.chain_eval(ar, ur, v, cuts, theta, cache)
    print('  greedy chain theta = %.2f: Mc = %.3g, %d pieces; cuts u = %s' % (theta, 1 / lo, len(cuts) - 1, ' '.join('%.3f' % ur[c] for c in cuts)), flush=True)
    for r in rows:
        print('     [%7.3f, %7.3f]: A_k = %.3f B_k = %.3f log10 F_k^2 = %.2f' % r[:5], flush=True)
for name, ratio in (('dyadic 1/2', 0.5), ('golden 1/phi', 2 / (1 + np.sqrt(5)))):
    for n in (2, 3, 4):
        cuts = CL.geometric_cuts(ur, a_o, ratio, n)
        w, rows = CH.chain_eval(ar, ur, v, cuts, 1.0, cache)
        first = rows[0][5]
        print('  %s, %d pieces: Mc = %.3g; per-piece need / first piece\'s: %s' % (name, len(cuts) - 1, w, ' '.join('%.2g' % (r[5] / first) for r in rows)), flush=True)
