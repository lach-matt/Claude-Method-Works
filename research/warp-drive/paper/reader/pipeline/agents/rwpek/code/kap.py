"""WPE-K step 3: how the rate program moves with kappa, kappa' (FLOAT; the rates only -- the evaluator is not run at another kappa).
usage: kap.py CASE [cells]
For each (kappa, kappa') of the list:
  node   the R1 program (the nodes of D^kappa, the evaluator's ray data ar0, the tilt and tau at that kappa): Phi ends
  slack  R2 (ratetest, set_kappa) on the uniform depth-1 cover of D^kappa with FIXED rates: WPE's R1c depth-2 rates (c2) and
         R1 (t), read at that kappa's tau: max lam and the number of failing cells
  V      (with the argument 'cells', for the kappa of VSET) the vertex program V~kc (cand.py; V0's program without the
         lattice) at that kappa, knots and domain moved with kappa: Phi ends
  B0     (= V0 in WPE-K.md) the fixed rates of candidate V0 (r/cov_<case>_cand_<case>_VL4~kc_x1.npz) in the slack test as well
Writes out/kap_<case>.json."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import ratetest
from ratetest import RateTest
from slabg import grid_cells

VSET = [(Fr(1, 400), Fr(1, 400)), (Fr(1, 100), Fr(1, 100)), (Fr(1, 25), Fr(1, 25)), (Fr(1, 4), Fr(1, 4))]
KAPS = [(Fr(1, 400), Fr(1, 400)), (Fr(1, 200), Fr(1, 200)), (Fr(1, 100), Fr(1, 100)), (Fr(1, 50), Fr(1, 50)), (Fr(1, 25), Fr(1, 25)),
        (Fr(1, 10), Fr(1, 10)), (Fr(1, 4), Fr(1, 4)), (Fr(1, 4), Fr(1, 100)), (Fr(1, 100), Fr(1, 4))]


def node_lp(Z, kap, kapp):
    uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0]); t1, t2 = Z['t1'], Z['t2']
    U2, V2 = np.meshgrid(uu, vv, indexing='ij')
    ins = (U2 + kapp * (V2 - 0.5) <= ust + 1e-12) & (V2 + kap * (U2 + 10) <= VSTAR + 1e-12)
    I, J = np.nonzero(ins)
    co, ci = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)
    eo, ei, nr, res = lp_points(Z['ar0'][:, I, J], Z['RTS'], uu[I], vv[J], uu, vv, kap, kapp, co, ci)
    return eo / (1 - t1), ei / (1 - t2), int(ins.sum())


def main(case, do_cells):
    Z = load(case); N = Z['C'].shape[0] - 1; uu, vv = Z['uu'], Z['vv']
    t1, t2 = float(Z['t1']), float(Z['t2'])
    fixed = {'R1c2': r1_rates(case, 'c2'), 'R1': r1_rates(case, 't')}
    bfn = '%s/r/cov_%s_cand_%s_VL4~kc_x1.npz' % (W, case, case)
    if not os.path.exists(bfn):
        bfn = '%s/r/cov_%s_cand_%s_V~kc_x1.npz' % (W, case, case)
    if os.path.exists(bfn):
        d = np.load(bfn); fixed['B0'] = (d['ko'], d['ao'], d['ki'], d['ai'])
    out = []
    for kap, kapp in KAPS:
        t0 = time.process_time()
        kf, kpf = float(kap), float(kapp)
        ao, ai, nn = node_lp(Z, kf, kpf)
        pe = phi_ends(Z, uu, ao, vv, ai)
        L, lmax, _ = node_lam(Z, uu, ao, vv, ai, kf, kpf)
        rec = dict(kap=str(kap), kapp=str(kapp), nodes=nn, node_Phi=pe, node_Phi_sum=pe[0] + pe[1], node_lam=lmax)
        ratetest.set_kappa(kap, kapp)
        P0, _ = provider(case, Z=Z)
        T = RateTest(P0, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
        C, _ = grid_cells(T.dom, uu, vv); ids = list(range(len(C)))
        nxt = []
        for i in ids:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        ids = nxt
        rec['cells_d1'] = len(ids)
        for nm, (ko, a_o, ki, a_i) in fixed.items():
            P, _ = provider(case, rates=(ko, a_o, ki, a_i), Z=Z)
            Tr = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
            lam = Tr.test(C, ids)['lam']
            rec['slack_' + nm] = dict(max=float(lam.max()), fail=int(np.sum(lam > 1)), q99=float(np.quantile(lam, 0.99)))
            L2, lm2, _ = node_lam(Z, ko, a_o, ki, a_i, kf, kpf)
            rec['nodelam_' + nm] = lm2
        ratetest.set_kappa()

        if do_cells and (kap, kapp) in VSET:
            import cand
            r, _ = cand.build(case, 'V~kc^kap%s,%s' % (kap, kapp), Z=Z, write=False, verbose=False)
            rec['V_Phi'] = [r['Phi_o_end'], r['Phi_i_end']]; rec['V_Phi_sum'] = r['Phi_sum']; rec['V_points'] = r['n_points']
        rec['cpu'] = time.process_time() - t0
        out.append(rec)
        print('%s kap %-6s kap\' %-6s | node LP: %d nodes, Phi %.4f + %.4f = %.4f (lam %.5f) | R2 d1 fixed R1c2: max %.5f fail %d, R1: max %.5f fail %d | node lam R1c2 %.5f%s | cpu %.1f VmHWM %d' % (
            case, kap, kapp, nn, pe[0], pe[1], pe[0] + pe[1], lmax, rec['slack_R1c2']['max'], rec['slack_R1c2']['fail'], rec['slack_R1']['max'], rec['slack_R1']['fail'],
            rec['nodelam_R1c2'], (' | V program Phi %.4f' % rec['V_Phi_sum']) if 'V_Phi_sum' in rec else '', rec['cpu'], hwm()), flush=True)
        if 'B0' in fixed:
            print('    B0 (fixed): R2 d1 max %.5f fail %d, node lam %.5f' % (rec['slack_B0']['max'], rec['slack_B0']['fail'], rec['nodelam_B0']), flush=True)
    json.dump(out, open('%s/out/kap_%s.json' % (W, case), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], len(sys.argv) > 2 and sys.argv[2] == 'cells')
