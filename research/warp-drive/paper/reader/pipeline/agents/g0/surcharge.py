"""the wave's surcharge on sub-rectangles of D* (computed): level 0 (V) and level 3 same-level (L3) rates by LP for the
D* approximant and for the seed on the same nodes, on [ua, ub] x [va, vb] sub-rectangles; weights from final_*.json."""
import sys, json, numpy as np
import sources as S, lemmaF as LF, drive0 as D0, lvl3, final as FN
src = sys.argv[1]
F, U, V, X = FN.build(src, -1.1)
geoA = LF.pointwise(F, U, V, X, N=2, full=True); cdA = lvl3.commutator_data(F, U, V, X, N=3)
Fs = S.seed(U, V, X, 3)
geoS = LF.pointwise(Fs, U, V, X, N=2, full=True)
u = U[:, 0, 0]; v = V[0, :, 0]
par = np.array(json.load(open('final_seedD.json'))['-1.10']['par'])
for (ua, ub, va, vb) in ((-4.0, -1.1, 0.55, 1.6), (-4.0, -1.1, 0.5, 3.5), (-10.0, -1.1, 0.5, 1.6), (-10.0, -1.1, 0.5, 2.5),
                         (-10.0, -1.1, 0.5, 3.5), (-10.0, -2.0, 0.5, 1.6), (-10.0, -2.0, 0.5, 3.5)):
    iu = np.nonzero((u >= ua - 1e-9) & (u <= ub + 1e-9))[0]; jv = np.nonzero((v >= va - 1e-9) & (v <= vb + 1e-9))[0]
    out = []
    for tag, geo_all, cd_all in (('approx', geoA, cdA), ('seed', geoS, None)):
        geo = FN.restrict(geo_all, iu, jv)
        Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
        Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
        zL, zLb = D0.weights(par, Ur, Vr, Rs)
        k_i, k_o, e_i, e_o, l_v, l_u = par
        B, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=False)
        ar = LF.ray_rates(B, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
        A0, B0 = LF.lp_rates(ar, D0.TS, u[iu], v[jv])[2:]
        r = [(A0 + B0) / np.log(10) + np.log10(2)]
        if cd_all is not None:
            cd = {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) else val) for k, val in cd_all.items()}
            B2, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=True)
            B2 = lvl3.add_comm(B2, geo, cd)
            ar = LF.ray_rates(B2, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
            A3, B3 = LF.lp_rates(ar, D0.TS, u[iu], v[jv])[2:]
            r.append((A3 + B3) / np.log(10) + np.log10(2))
        out.append(r)
    print('[%5.1f, %5.2f] x [%.2f, %.1f]: approx L0 %.2f, L3(same) %.2f | seed L0 %.2f | surcharge L0 %+.2f, L3 %+.2f' %
          (ua, ub, va, vb, out[0][0], out[0][1], out[1][0], out[0][0] - out[1][0], out[0][1] - out[1][0]), flush=True)
