"""level-3 cross-level surcharge as a function of mu (computed): rates with the cross-level term scaled by sqrt(mu);
the cost in G is mu^{-3/2} (Sobolev for nabla^2 h from the mu^3-weighted top level).  Minimises
log10 F3^2(mu) + 1.5 log10(1/mu).  usage: mu_scan.py SOURCE ustar..."""
import sys, json, numpy as np
import sources as S, lemmaF as LF, drive0 as D0, lvl3, final as FN, gconst
src = sys.argv[1]; ustars = [float(s) for s in sys.argv[2:]]
res = json.load(open('final_%s.json' % src.replace(':', '_').replace('/', '_')))
built = None
out = {}
for ust in ustars:
    if src == 'seedD' or built is None:
        F, U, V, X = FN.build(src, ust if src == 'seedD' else -1.1)
        geo_all = LF.pointwise(F, U, V, X, N=2, full=True); cd_all = lvl3.commutator_data(F, U, V, X, N=3)
        Fs = S.seed(U, V, X, 2); built = True
    u = U[:, 0, 0]; v = V[0, :, 0]
    iu = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v))
    geo = FN.restrict(geo_all, iu, jv)
    cd = {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) else val) for k, val in cd_all.items()}
    Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
    Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
    p = np.array(res['%.2f' % ust]['par'])
    zL, zLb = D0.weights(p, Ur, Vr, Rs)
    k_i, k_o, e_i, e_o, l_v, l_u = p
    B0, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=True)
    B1 = lvl3.add_comm(B0, geo, cd)
    dpi = cd['dpiT'] + 3 * np.sqrt(cd['piE2'])
    a = np.array([0.5, 0.5, 0, 0, 0]); D2 = np.diag([0.5, 0.5, 1, 1, 0]); form = 0.5 * (np.outer(a, a) + D2)
    base = (2 * geo['O2'] * geo['nX'] * FN.C1 * 2 * dpi)[:, None, None] * form[None]
    G0 = res['%.2f' % ust]['G']['G']      # G at mu = 0.01 (C_S has no mu in gconst: the mu^{-3/2} is applied here)
    rows = []
    for mu in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 0.0):
        Bm = B1 + np.sqrt(mu) * base
        ar = LF.ray_rates(Bm, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
        a_o, a_i, A, Bv = LF.lp_rates(ar, D0.TS, u[iu], v)
        lf = (A + Bv) / np.log(10) + np.log10(2)
        cost = lf + (1.5 * np.log10(1 / mu) if mu > 0 else np.nan)
        sh = Ur.shape
        O2 = geo['O2'].reshape(sh).min(axis=2); cc = geo['c'].reshape(sh)[:, :, 0]
        Rmin = F['R'].val[np.ix_(iu, jv)].min(axis=2)
        Krec = cd['Krec'].reshape(sh).max(axis=2); lamM = cd['lamM'].reshape(sh).min(axis=2)
        gg = gconst.gq(u[iu], v, O2, cc, Rmin, Krec, lamM, zLb[:, :, 0], a_o, a_i)
        fac = mu ** -1.5 if mu > 0 else 1.0
        M1 = 4 * gg['F2'] * gg['G'] * fac; Mw = 4 * np.sqrt(2) * gg['cNL'] * gg['SFNL'] * fac
        rows.append((mu, A, Bv, lf, cost, np.log10(gg['F2'] * gg['G'] * fac), np.log10(M1), np.log10(Mw)))
        if mu > 0:
            np.savez('mu_%s_%.2f_%g.npz' % (src.replace(':', '_').replace('/', '_'), ust, mu), u=u[iu], v=v, a_o=a_o, a_i=a_i)
    pos = [r for r in rows if r[0] > 0]
    b1 = min(pos, key=lambda r: r[5]); bw = min(pos, key=lambda r: r[7]); r0 = rows[-1]
    out['%.2f' % ust] = dict(rows=rows, best_F3sqG=b1, best_Mw=bw, same_level=r0)
    print('[%s] u* = %.2f: ' % (src, ust) + '; '.join('mu=%g: F3^2 %.2f F3^2G %.2f M1 %.2f Mw %.2f' % (r[0], r[3], r[5], r[6], r[7]) for r in rows) +
          ' || best: log10 F3^2 G = %.2f (mu %g, log10 F3^2 = %.2f), log10 M1 = %.2f; log10 Mw = %.2f (mu %g); same-level only: F3^2 %.2f F3^2G %.2f M1 %.2f Mw %.2f'
          % (b1[5], b1[0], b1[3], b1[6], bw[7], bw[0], r0[3], r0[5], r0[6], r0[7]), flush=True)
json.dump(out, open('mu_%s__%s.json' % (src.replace(':', '_').replace('/', '_'), '_'.join(sys.argv[2:])), 'w'), indent=1, default=float)
