import numpy as np, sys, time
import sources as S, evalapp as EA, lvl3, lemmaF as LF, drive0 as D0
fn = sys.argv[1] if len(sys.argv) > 1 else 'appD_R528_264_24_30.npz'
Z = np.load(fn); Cd = {k: Z[k] for k in Z.files}
ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
nt, ns, nx = int(sys.argv[2]) if len(sys.argv) > 2 else 64, 49, 21
res, geo, geos, (u, v, U, V, X) = EA.run(Cd, ch, nt=nt, ns=ns, nx=nx, label='D* ' + fn, iters=40)
np.savez('dstar_res_%s' % fn, **{t + '_' + k: val for t in res for k, val in res[t].items()}, u=u, v=v)
# residual by v-band
R = None
F, U2, V2, X2 = S.approx_from_cheb(Cd, ch, EA.nodes(nt), EA.nodes(ns), EA.gauss(nx), 3)
Rv = F['R'].val
rr = (geo['ricN'] * Rv.ravel() ** 4 / np.sqrt(72)).reshape(U.shape)
for (va, vb) in ((0.5, 1.6), (1.6, 2.5), (2.5, 3.5)):
    jv = (v >= va) & (v <= vb)
    print('residual |Ric|_F/sqrt(K0) on v in [%.1f, %.1f]: max %.2e, median %.2e' % (va, vb, rr[:, jv].max(), np.median(rr[:, jv])), flush=True)
# level-3 commutator data and rates with the commutator coupling
t0 = time.time()
cd = lvl3.commutator_data(F, U2, V2, X2, N=3)
print('commutator data %.0f s: max |pi^T| %.3f, max sum|pi^E|^2^(1/2) %.3f, max |nabla pi^T| %.3f, Krec range [%.2f, %.2f]'
      % (time.time() - t0, cd['piT'].max(), np.sqrt(cd['piE2']).max(), cd['dpiT'].max(), cd['Krec'].min(), cd['Krec'].max()), flush=True)
np.savez('dstar_cd_%s' % fn, **cd)
p = res['approx']['par']
Fs = S.seed(U, V, X, 2)
Rs = Fs['R'].val; Rsv = Fs['R'].deriv_value((0, 1, 0)); Rsu = Fs['R'].deriv_value((1, 0, 0))
zL, zLb = D0.weights(p, U, V, Rs)
k_i, k_o, e_i, e_o, l_v, l_u = p
B, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=True)
B3 = lvl3.add_comm(B, geo, cd)
ar = LF.ray_rates(B3, Eo, Ei, D0.TS).reshape((len(D0.TS),) + U.shape).max(axis=3)
a_o, a_i, A3, B3v = LF.lp_rates(ar, D0.TS, u, v)
print('level 3 (Sym2 + same-level commutators): A = %.3f B = %.3f log10 F3^2 = %.2f' % (A3, B3v, (A3 + B3v) / np.log(10) + np.log10(2)), flush=True)
np.savez('dstar_l3_%s' % fn, u=u, v=v, a_o=a_o, a_i=a_i, A=A3, B=B3v)
