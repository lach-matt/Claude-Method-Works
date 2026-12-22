"""WP-Z item 3 (FLOAT): G0's level-0 objective L0 = (A + B)/ln 10 + log10 2 (final3.py's, the LP of lemmaF.lp_rates over
the ray rates at D0.TS, max over x, full=False) at the six parameters of final3_s{1,2}.json, for u* = -2.00 (case A) and
-1.10 (case S), with
  seed   the (u, v) weights on the seed radius R_s (final3's own; WP-Z's choice),
  approx WP-CPL's x-dependent weights on the approximant's R, with the true divergence (the remark's formula + b d_x zb),
  approxr the same weights with the remark's formula alone (what lemmaF would compute if handed them).
'seed' must reproduce final3's stored L0."""
import sys, os, json, time
import numpy as np
G0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0'
CODE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpz/run/code'
sys.path.insert(0, G0)
import sources as S, lemmaF as LF, drive0 as D0, evalapp as EA, final as FN
NT, NS, NX = 48, 37, 15
APP = {1: 'appC_R528_264_40_48.npz', 2: 'appC2_R528_264_40_48.npz'}
out = {}
for seed in (1, 2):
    t0 = time.process_time()
    Z = np.load(os.path.join(CODE, 'g0', APP[seed])); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
    F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(NT), EA.nodes(NS), EA.gauss(NX), 3)
    geo_all = LF.pointwise(F, U, V, X, N=2, full=True)
    Fs = S.seed(U, V, X, 2)
    J = json.load(open(os.path.join(G0, 'final3_s%d.json' % seed)))
    u = U[:, 0, 0]; v = V[0, :, 0]
    Ra = F['R'].val; Rau = F['R'].deriv_value((1, 0, 0)); Rav = F['R'].deriv_value((0, 1, 0)); Rax = F['R'].deriv_value((0, 0, 1))
    bb = (1 - X ** 2) * F['s'].val
    for ust in (-2.0, -1.1):
        key = '%.2f' % ust
        iu = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v))
        geo = FN.restrict(geo_all, iu, jv)
        Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
        p = np.array(J[key]['par']); k_i, k_o, e_i, e_o, l_v, l_u = p
        Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
        sl = np.ix_(iu, jv)
        row = dict(par=list(p), L0_final3=J[key]['L0'])
        for w in ('seed', 'approx', 'approxr'):
            if w == 'seed':
                R, Rv, Ru, Rx = Rs, Rsv, Rsu, 0.0 * Rs
            else:
                R, Rv, Ru, Rx = Ra[sl], Rav[sl], Rau[sl], Rax[sl]
            zL, zLb = D0.weights(p, Ur, Vr, R)
            dv = zL * (-e_i * Rv / R - l_v); du = zLb * (-e_o * Ru / R - l_u)
            if w == 'approx':
                du = du + bb[sl] * zLb * (-e_o * Rx / R)          # b d_x zb: the covariant divergence
            BV, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), dv.ravel(), du.ravel(), full=False)
            ar = LF.ray_rates(BV, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
            a_o, a_i, A, Bv = LF.lp_rates(ar, D0.TS, u[iu], v)
            row['L0_' + w] = float((A + Bv) / np.log(10) + np.log10(2))
            row['A_' + w], row['B_' + w] = float(A), float(Bv)
        row['seed_minus_final3'] = row['L0_seed'] - row['L0_final3']
        out['%d%s' % (seed, 'A' if ust == -2.0 else 'S')] = row
        print('%d u*=%s L0 final3 %.10f | seed %.10f (diff %.1e) | approx %.6f | approx, remark only %.6f'
              % (seed, key, row['L0_final3'], row['L0_seed'], row['seed_minus_final3'], row['L0_approx'], row['L0_approxr']), flush=True)
    print('seed %d: %.1f CPU-s' % (seed, time.process_time() - t0), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l0.json'), 'w'), indent=1)
