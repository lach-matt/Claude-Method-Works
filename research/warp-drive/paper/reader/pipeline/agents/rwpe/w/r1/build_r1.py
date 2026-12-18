"""WPE R1 (step 4): the rates as exact piecewise-linear functions of (tau1, tau2), from the evaluator's own ray data (ar0, the
inner polygons of lemmaF), by the LP whose constraints are eq:tl5-hf-admissible at every node of D^kappa with the rates READ AT
tau and the tilt included (margins.tlp); variant 'nt': without the tilt (rigio.lp_rates_tilt, RIG-S1's tau-LP).
For every pair (t1, t2) of the run's PAIRS (weights as the evaluator's: wu/(1 - t1), wv/(1 - t2) when t1 != t2, plain when equal);
the rates entering phi are the LP values divided by (1 - t).  Writes
  r1/phi_<case>_<var>.npz   (pairs, nu, nv, tao_k, tai_k) for ev/levelM_wpe.py WPE_PHI
  r1/phi_<case>_ev.npz      the evaluator's own RATES in the same format (control: WPE_PHIMODE=u must reproduce the baseline)
  r1/rates_<case>.json      the chosen pair's tau-rates (tilt variant) as exact Fractions (nodes and values), with Phi_o(u*),
                            Phi_i(v*) exact and the hat rates' exact minimum, the R1 artefact
FLOAT in what it is fitted to (the evaluator's ray data are floats); the PL functions themselves are exact rationals."""
import sys, json, time, numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/lib')
from wpelib import load, VSTAR, CASES
from margins import tlp
import rigio
from phi import PLRate


def main(case):
    t0 = time.process_time()
    Z = load(case); uu, vv = Z['uu'], Z['vv']; kap = float(Z['KAP'][0]); ust = float(Z['ust'][0])
    P = [tuple(p) for p in Z['pairs']]
    out = {'t': {}, 'nt': {}, 'ev': {}}
    for k, (t1, t2) in enumerate(P):
        if abs(t1 - t2) < 1e-12:
            wu, wv = Z['wu'], Z['wv']
        else:
            wu, wv = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)
        eo, ei = tlp(Z['ar0'], Z['RTS'], uu, vv, ust, VSTAR, kap, kap, wu, wv)
        out['t']['tao_%d' % k], out['t']['tai_%d' % k] = eo / (1 - t1), ei / (1 - t2)
        co, ci = rigio.lp_rates_tilt(Z['ar0'], Z['RTS'], uu, vv, ust, VSTAR, kap, kap, wu, wv)
        out['nt']['tao_%d' % k], out['nt']['tai_%d' % k] = co / (1 - t1), ci / (1 - t2)
        out['ev']['tao_%d' % k], out['ev']['tai_%d' % k] = Z['ro_%d' % k], Z['ri_%d' % k]
    for var, d in out.items():
        np.savez('%s/rwpe/w/r1/phi_%s_%s.npz' % (S, case, var), pairs=np.array(P), nu=uu, nv=vv, **d)
    # the chosen pair, exact
    k = [i for i, p in enumerate(P) if abs(p[0] - Z['t1']) < 1e-15 and abs(p[1] - Z['t2']) < 1e-15][0]
    ao = PLRate(uu, out['t']['tao_%d' % k], -10); ai = PLRate(vv, out['t']['tai_%d' % k], 0.5)
    ust_ex = Fr(-2) if ust < -1.5 else Fr(-11, 10)
    rec = dict(case=case, pair=[float(Z['t1']), float(Z['t2'])], pair_exact=[str(Fr(float(Z['t1']))), str(Fr(float(Z['t2'])))],
               kap='1/100', ustar=str(ust_ex), vstar='7/2',
               a_o=dict(nodes=[str(t) for t in ao.t], vals=[str(a) for a in ao.a], start='-10'),
               a_i=dict(nodes=[str(t) for t in ai.t], vals=[str(a) for a in ai.a], start='1/2'),
               Phi_o_ustar=str(ao.Phi(ust_ex)), Phi_i_vstar=str(ai.Phi(Fr(7, 2))),
               Phi_o_ustar_f=float(ao.Phi(ust_ex)), Phi_i_vstar_f=float(ai.Phi(Fr(7, 2))),
               min_a_o=float(min(ao.a)), min_a_i=float(min(ai.a)), nonneg=bool(ao.nonneg and ai.nonneg),
               ev_Phi_o_ustar=float(PLRate(uu, Z['a_o'], -10).Phi(ust_ex)), ev_Phi_i_vstar=float(PLRate(vv, Z['a_i'], 0.5).Phi(Fr(7, 2))),
               nt_Phi_o_ustar=float(PLRate(uu, out['nt']['tao_%d' % k], -10).Phi(ust_ex)), nt_Phi_i_vstar=float(PLRate(vv, out['nt']['tai_%d' % k], 0.5).Phi(Fr(7, 2))),
               uu0=float(uu[0]), uuN=float(uu[-1]), vv0=float(vv[0]), vvN=float(vv[-1]), cpu_s=time.process_time() - t0)
    json.dump(rec, open('%s/rwpe/w/r1/rates_%s.json' % (S, case), 'w'), indent=0)
    print(case, 'pair', rec['pair'], 'Phi_o(u*) ev %.5f tau %.5f nt %.5f | Phi_i(v*) ev %.5f tau %.5f nt %.5f | grid u [%.6f, %.6f] v [%.6f, %.6f] cpu %.1f' % (
        rec['ev_Phi_o_ustar'], rec['Phi_o_ustar_f'], rec['nt_Phi_o_ustar'], rec['ev_Phi_i_vstar'], rec['Phi_i_vstar_f'], rec['nt_Phi_i_vstar'],
        rec['uu0'], rec['uuN'], rec['vv0'], rec['vvN'], rec['cpu_s']), flush=True)


if __name__ == '__main__':
    for c in sys.argv[1:]:
        main(c)
