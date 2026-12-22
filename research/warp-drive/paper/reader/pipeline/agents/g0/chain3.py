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
# best 2-piece and 3-piece chains over a coarse set of cuts (theta = 1), then dyadic and golden partitions
cand = list(range(4, len(ur) - 1, 4))
best2 = min(((CH.chain_eval(ar, ur, v, [0, c, len(ur) - 1], 1.0, cache)[0], c) for c in cand))
print('  best 2-piece chain (theta = 1): Mc = %.3g, cut u = %.3f' % (best2[0], ur[best2[1]]), flush=True)
w, rows = CH.chain_eval(ar, ur, v, [0, best2[1], len(ur) - 1], 1.0, cache)
for r in rows:
    print('     [%7.3f, %7.3f]: A_k = %.3f B_k = %.3f log10 F_k^2 = %.2f' % r[:5], flush=True)
c1 = best2[1]
cand3 = [c for c in cand if c > c1]
if cand3:
    best3 = min(((CH.chain_eval(ar, ur, v, [0, c1, c, len(ur) - 1], 1.0, cache)[0], c) for c in cand3))
    print('  best 3-piece chain extending it: Mc = %.3g, cuts u = %.3f, %.3f' % (best3[0], ur[c1], ur[best3[1]]), flush=True)
for name, ratio in (('dyadic 1/2', 0.5), ('golden 1/phi', 2 / (1 + np.sqrt(5)))):
    for n in (2, 3, 4):
        cuts = CL.geometric_cuts(ur, a_o, ratio, n)
        w, rows = CH.chain_eval(ar, ur, v, cuts, 1.0, cache)
        first = rows[0][5]
        print('  %s, %d pieces: Mc = %.3g; per-piece need / first piece\'s: %s' % (name, len(cuts) - 1, w, ' '.join('%.2g' % (r[5] / first) for r in rows)), flush=True)
