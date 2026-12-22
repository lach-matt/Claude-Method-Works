"""WPE step 3 (FLOAT, computed): the admissibility factor lambda_max(D^-1/2 B_N D^-1/2) of the evaluator's rates at its nodes.
Readings:  M0  the evaluator's own: (1 - t1) a_o(u), (1 - t2) a_i(v) at every node of its rectangle, no tilt;
           M1  the text's: the same node rates as PL functions read at tau1(p), tau2(p), at the nodes of D^kappa, with the tilt
               (a_o + kap a_i, a_i + kap' a_o) of eq:tl5-hf-admissible; M1n the same without the tilt;
           M2  tau-LP (rigio.lp_rates_tilt: the LP with the rates as PL functions of tau, no tilt in its constraints), read at tau
               with the tilt; M2n without; M3 the tau-LP whose constraints include the tilt (tlp below), read with the tilt.
Also: lambda with the couplings off (gam = 0) and scaled (gam), the monotonicity of the rates, where the max sits.
usage: margins.py CASE [CASE ...] (1A 2A 1S 2S); writes m/margins_<case>.json and m/rates_<case>.npz"""
import sys, json, time, numpy as np
from wpelib import *
import lemmaF as LF
import rigio


def tlp(arate, ts, uu, vv, ustar, vstar, kap, kapp, wu, wv):
    """the tau-LP with the tilt in its constraints: at each node p of D^kappa the point (A_o + kap A_i, A_i + kap' A_o), A_o =
    a_o(tau1(p)), A_i = a_i(tau2(p)), must lie above the inner polygon of the ray points (as lemmaF/rigio); linear in (a_o, a_i)"""
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    nt, nu, nv = arate.shape
    def weights(nodes, tau):
        k = int(np.clip(np.searchsorted(nodes, tau, side='right') - 1, 0, len(nodes) - 2))
        w = float(np.clip((tau - nodes[k]) / (nodes[k + 1] - nodes[k]), 0.0, 1.0))
        return [(k, 1 - w), (k + 1, w)]
    rows, cols, vals, rhs = [], [], [], []; r = 0
    for i in range(nu):
        for j in range(nv):
            t1 = uu[i] + kapp * (vv[j] - 0.5); t2 = vv[j] + kap * (uu[i] + 10)
            if t1 > ustar + 1e-12 or t2 > vstar + 1e-12:
                continue
            wo = weights(uu, t1); wi = weights(vv, t2)
            A = arate[:, i, j]; Bv = ts * A
            order = np.argsort(A); A, Bv = A[order], Bv[order]
            pts = [(A[0], Bv[0])]
            for a, b in zip(A[1:], Bv[1:]):
                if b < pts[-1][1] - 1e-15:
                    pts.append((a, b))
            # alpha' = A_o + kap A_i >= pts[0][0];  beta' = A_i + kapp A_o >= pts[-1][1]
            for (k, w) in wo: rows.append(r); cols.append(k); vals.append(-w)
            for (k, w) in wi: rows.append(r); cols.append(nu + k); vals.append(-kap * w)
            rhs.append(-pts[0][0]); r += 1
            for (k, w) in wi: rows.append(r); cols.append(nu + k); vals.append(-w)
            for (k, w) in wo: rows.append(r); cols.append(k); vals.append(-kapp * w)
            rhs.append(-pts[-1][1]); r += 1
            for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
                if a1 - a0 < 1e-14:
                    continue
                sl = (b1 - b0) / (a1 - a0)                 # sl alpha' - beta' <= -b0 + sl a0
                for (k, w) in wo: rows.append(r); cols.append(k); vals.append((sl - kapp) * w)
                for (k, w) in wi: rows.append(r); cols.append(nu + k); vals.append((sl * kap - 1) * w)
                rhs.append(-b0 + sl * a0); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nu + nv))
    res = linprog(np.concatenate([wu, wv]), A_ub=Aub, b_ub=np.array(rhs), bounds=[(0, None)] * (nu + nv), method='highs')
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nu], res.x[nu:]


def summarize(Z, lamv, mask_uv, label):
    nu, nv, nx = [int(a) for a in Z['sh']]
    L = lamv.reshape(nu, nv, nx)
    Lm = np.where(mask_uv[:, :, None], L, -np.inf)
    k = int(np.argmax(Lm)); i, j, x = np.unravel_index(k, Lm.shape)
    luv = Lm.max(axis=2)
    top = np.sort(luv[mask_uv])[::-1]
    return dict(label=label, lam_max=float(Lm.max()), at_u=float(Z['uu'][i]), at_v=float(Z['vv'][j]), at_ix=int(x), iu=int(i), jv=int(j),
                n_nodes_uv=int(mask_uv.sum()), n_over_1=int((luv > 1).sum()), n_over_0999=int((luv > 0.999).sum()),
                n_over_099=int((luv > 0.99).sum()), top5=[float(a) for a in top[:5]],
                need_pct_for_1pc=float(100 * (1.01 * Lm.max() - 1)))


def main(case):
    t0 = time.process_time()
    Z = load(case); out = dict(case=case, name=NAME[case], fn=Z['fn'], t1=Z['t1'], t2=Z['t2'], sh=[int(a) for a in Z['sh']])
    kap = float(Z['KAP'][0]); ust = float(Z['ust'][0]); uu, vv = Z['uu'], Z['vv']
    Bn = bulkN(Z); Do, Di = EN(Z)
    # check the reconstruction against the evaluator's rays (ar0 = ray rates of B_N, max over x)
    ar = LF.ray_rates(Bn, Do, Di, Z['RTS']).reshape((len(Z['RTS']),) + tuple(int(a) for a in Z['sh'])).max(axis=3)
    out['recon_rel_err'] = float(np.max(np.abs(ar - Z['ar0']) / np.maximum(np.abs(Z['ar0']), 1e-300)))
    nu, nv, nx = out['sh']
    t1g, t2g, ins = taus(Z)
    allm = np.ones((nu, nv), bool)
    bo, bi = Z['b_o'], Z['b_i']
    out['rates'] = dict(a_o_min=float(Z['a_o'].min()), a_o_max=float(Z['a_o'].max()), a_i_min=float(Z['a_i'].min()), a_i_max=float(Z['a_i'].max()),
                        a_o_nondecr=bool(np.all(np.diff(bo) >= -1e-12 * bo.max())), a_i_nondecr=bool(np.all(np.diff(bi) >= -1e-12 * bi.max())),
                        a_o_worst_drop=float(np.min(np.diff(bo) / np.maximum(bo[:-1], 1e-300))), a_i_worst_drop=float(np.min(np.diff(bi) / np.maximum(bi[:-1], 1e-300))))
    R = {}
    # M0: the evaluator's reading
    Ao, Ai = per_point(Z, np.repeat(bo[:, None], nv, 1), np.repeat(bi[None, :], nu, 0))
    l0 = lam(Bn, Do, Di, Ao, Ai)
    R['M0_rect'] = summarize(Z, l0, allm, 'evaluator rates on (u, v), no tilt, rectangle nodes')
    R['M0_Dk'] = summarize(Z, l0, ins, 'evaluator rates on (u, v), no tilt, D^kappa nodes')
    # M1: read at tau
    Ao_t = np.interp(t1g, uu, bo); Ai_t = np.interp(t2g, vv, bi)
    Ao, Ai = per_point(Z, Ao_t + kap * Ai_t, Ai_t + kap * Ao_t)
    l1 = lam(Bn, Do, Di, Ao, Ai)
    R['M1'] = summarize(Z, l1, ins, 'evaluator node rates as PL functions read at tau, tilt, D^kappa nodes')
    Ao, Ai = per_point(Z, Ao_t, Ai_t)
    R['M1n'] = summarize(Z, lam(Bn, Do, Di, Ao, Ai), ins, 'the same without the tilt')
    # M2: tau-LP (rigio, no tilt in the LP)
    wu, wv = Z['wu'] / (1 - Z['t1']), Z['wv'] / (1 - Z['t2'])
    t = time.process_time(); co, ci = rigio.lp_rates_tilt(Z['ar0'], Z['RTS'], uu, vv, ust, VSTAR, kap, kap, wu, wv); out['cpu_lp_tau'] = time.process_time() - t
    Co, Ci = np.interp(t1g, uu, co), np.interp(t2g, vv, ci)
    Ao, Ai = per_point(Z, Co + kap * Ci, Ci + kap * Co)
    R['M2'] = summarize(Z, lam(Bn, Do, Di, Ao, Ai), ins, 'tau-LP rates (rigio), read at tau, tilt')
    Ao, Ai = per_point(Z, Co, Ci)
    l2n = lam(Bn, Do, Di, Ao, Ai)
    R['M2n'] = summarize(Z, l2n, ins, 'tau-LP rates (rigio), read at tau, no tilt')
    # M3: tau-LP with the tilt in its constraints (the text's condition at the nodes)
    t = time.process_time(); eo, ei = tlp(Z['ar0'], Z['RTS'], uu, vv, ust, VSTAR, kap, kap, wu, wv); out['cpu_lp_tilt'] = time.process_time() - t
    Eo_t, Ei_t = np.interp(t1g, uu, eo), np.interp(t2g, vv, ei)
    Ao, Ai = per_point(Z, Eo_t + kap * Ei_t, Ei_t + kap * Eo_t)
    l3, V3 = lam(Bn, Do, Di, Ao, Ai, vec=True)
    R['M3'] = summarize(Z, l3, ins, 'tau-LP with the tilt in the LP, read at tau, tilt')
    # objective values: int a_o du + int a_i dv (the LP objective, weights wu, wv) for each set of rates (as hat rates)
    out['objective'] = dict(evaluator=float(wu @ bo + wv @ bi), tauLP=float(wu @ co + wv @ ci), tauLP_tilt=float(wu @ eo + wv @ ei))
    out['Phi_end'] = dict(evaluator=[float(Z['wu'] @ Z['a_o']), float(Z['wv'] @ Z['a_i'])],
                          tauLP=[float(Z['wu'] @ (co / (1 - Z['t1']))), float(Z['wv'] @ (ci / (1 - Z['t2'])))],
                          tauLP_tilt=[float(Z['wu'] @ (eo / (1 - Z['t1']))), float(Z['wv'] @ (ei / (1 - Z['t2'])))])
    # where M3 binds: the Perron vector's levels and blocks at the argmax
    k = R['M3']['iu'] * nv * nx + R['M3']['jv'] * nx + R['M3']['at_ix']
    v = V3[k] / V3[k].max(); out['M3_perron_at_max'] = [float(a) for a in v]
    # couplings: off and scaled, for M0 (evaluator reading) and M3 (text reading, tau-LP with tilt)
    G = {}
    for gam in (0.0, 0.5, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0):
        Bg = bulkN(Z, gam)
        Ao, Ai = per_point(Z, np.repeat(bo[:, None], nv, 1), np.repeat(bi[None, :], nu, 0))
        a = lam(Bg, Do, Di, Ao, Ai).reshape(nu, nv, nx).max(axis=2)
        Ao, Ai = per_point(Z, Eo_t + kap * Ei_t, Ei_t + kap * Eo_t)
        b = lam(Bg, Do, Di, Ao, Ai).reshape(nu, nv, nx).max(axis=2)
        G['%g' % gam] = dict(M0=float(a.max()), M3=float(b[ins].max()))
    out['coupling_scale'] = G
    out['R'] = R
    out['cpu_s'] = time.process_time() - t0
    pn = lambda l_, m_: np.where(m_, l_.reshape(nu, nv, nx).max(axis=2), np.nan)     # per (u, v) node: max over x; NaN off D^kappa
    np.savez_compressed('%s/rwpe/w/m/rates_%s.npz' % (S, case), lam_M0=pn(l0, allm), lam_M1=pn(l1, ins), lam_M3=pn(l3, ins), uu=uu, vv=vv, b_o=bo, b_i=bi, a_o=Z['a_o'], a_i=Z['a_i'], t1=Z['t1'], t2=Z['t2'],
                        lp_o=co, lp_i=ci, tlp_o=eo, tlp_i=ei, ust=ust, kap=kap, wu=Z['wu'], wv=Z['wv'])
    json.dump(out, open('%s/rwpe/w/m/margins_%s.json' % (S, case), 'w'), indent=1)
    print(case, json.dumps({k_: (v_['lam_max'], v_['at_u'], v_['at_v'], v_['at_ix'], v_['n_over_1']) for k_, v_ in R.items()}), 'recon', out['recon_rel_err'],
          'rates', out['rates'], 'G', {k_: (round(v_['M0'], 4), round(v_['M3'], 4)) for k_, v_ in G.items()}, 'cpu %.1f' % out['cpu_s'], flush=True)


if __name__ == '__main__':
    for c in sys.argv[1:]:
        main(c)
