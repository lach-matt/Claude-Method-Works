"""which bulk terms carry the wave's surcharge (computed): LP rates with groups of terms of the bulk form removed,
on a sub-rectangle of D*, approximant; level 0 (V norms) with fixed weights."""
import sys, json, numpy as np
import sources as S, lemmaF as LF, drive0 as D0, final as FN
src = sys.argv[1]; ua, ub, va, vb = [float(s) for s in sys.argv[2:6]]
F, U, V, X = FN.build(src, -1.1)
geo_all = LF.pointwise(F, U, V, X, N=2, full=False)
Fs = S.seed(U, V, X, 2)
u = U[:, 0, 0]; v = V[0, :, 0]
iu = np.nonzero((u >= ua - 1e-9) & (u <= ub + 1e-9))[0]; jv = np.nonzero((v >= va - 1e-9) & (v <= vb + 1e-9))[0]
geo = FN.restrict(geo_all, iu, jv)
Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
par = np.array(json.load(open('final_seedD.json'))['-1.10']['par'])
zL, zLb = D0.weights(par, Ur, Vr, Rs); k_i, k_o, e_i, e_o, l_v, l_u = par
args = (zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel())
groups = {'none removed': [], 'principal (pi^X)': ['QP', 'q3', 'q4'], 'shear K of e0': ['lK1', 'k2', 'kc'],
          'acceleration': ['lA', 'lAc'], 'curvature m': ['mp', 'mm', 'm2', 'mc']}
print('pointwise maxima on the rectangle: |pi^X| %.3f, |a| %.3f, lK1 %.3f, k2 %.3f, m+ %.3f, HS %.3f' %
      (geo['piN'].max(), geo['aN'].max(), geo['lK1'].max(), geo['k2'].max(), geo['mp'].max(), geo['HS'].max()))
for name, keys in groups.items():
    g = dict(geo)
    for k in keys:
        g[k] = np.zeros_like(geo[k])
    B, Eo, Ei = LF.assemble(g, *args)
    ar = LF.ray_rates(B, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
    A, Bv = LF.lp_rates(ar, D0.TS, u[iu], v[jv])[2:]
    print('[%.1f,%.2f]x[%.2f,%.1f] %-20s A = %.2f B = %.2f log10 F0^2 = %.2f' % (ua, ub, va, vb, name, A, Bv, (A + Bv) / np.log(10) + np.log10(2)), flush=True)
