"""WPF: what changes when the proved letter-free parts replace the evaluator's floats, for one case (Markdown to stdout).

Normalisation.  The evaluator forms every face constant with C_(E,0) at y = (1, 1) (CSH = C2(0, 1, 1), levelM_dz 806) and
applies the leaf factor qm_ = (C_(E,0)(y)^2 / C_(E,0)(1,1)^2)^(1/2), y = (mu^-2, mu^-1), once to its supremum
(lsupW = LSUP + ln qm_, levelM_dz 830-835, 2541-2557).  PORT-B's face constants carry C_(E,0)(y) (and C_(E,0)(y^h) for h)
themselves.  So every comparison below multiplies the evaluator's node arrays and its W by qm_ (read from the dump, w_qm_):
log10(proved / (evaluator qm_)) = log10(proved / evaluator) - log10 qm_.

Reads: out/wpfrun_sS_D.json (W, cell/node ratios), out/wpfnodes_sS_D.json or the node stage inside wpfrun's JSON,
out/bnbw_sS_D_tau_tol0.0001_L18_argmin.json (the stub's W), the dump (qm_), the record (lsupW at rule 1|-).
usage: prov4.py SEED DOM"""
import sys, os, json, math, glob
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wprov import dump_paths
from summarize import leaves

HERE = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(HERE, 'out')
U = {'A': '-2.0', 'S': '-1.1'}


def main(seed, dom):
    z = np.load(dump_paths(seed, dom)[0])
    qm = float(z['w_qm_']); lq = math.log10(qm)
    rec = json.load(open(os.path.join(HERE, 'ev', 'levelV_s%d_4_%s_vq_dDK_WPF.json' % (seed, U[dom]))))
    lsup = [v for p, v in leaves(rec) if p.endswith(']') and '/rule/1|-[' in p]
    lsup = lsup[0] if lsup else float('nan')
    B = json.load(open(os.path.join(O, 'bnbw_s%d_%s_tau_tol0.0001_L18_argmin.json' % (seed, dom))))
    W = json.load(open(os.path.join(O, 'wpfrun_s%d_%s.json' % (seed, dom))))
    Nd = W.get('nodes')
    nsrc = 'wpfrun'
    if Nd is None and os.path.exists(os.path.join(O, 'wpfnodes_s%d_%s.json' % (seed, dom))):
        Nd = json.load(open(os.path.join(O, 'wpfnodes_s%d_%s.json' % (seed, dom))))['nodes']; nsrc = 'wpfnodes'
    print('qm_ = %.15g (log10 %.10f), read from the dump; record lsupW (rule 1|-) = %.12f.\n' % (qm, lq, lsup))
    stubL, stubU = B['log10L'] + lq, B['log10U'] + lq
    wt = W['log10W']['entry_txtPi1L2']; wp = W['log10W']['entry_Pi1L2']
    print('| W, record normalisation (log10) | value | minus the stub\'s text W (U) | minus the record |')
    print('|---|---|---|---|')
    print('| record lsupW (nodes, all) | %.6f | %+.4f | 0 |' % (lsup, lsup - stubU))
    print('| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [%.6f, %.6f] | 0 | %+.4f |' % (stubL, stubU, stubU - lsup))
    print('| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | %.6f | %+.4f | %+.4f |' % (wt, wt - stubU, wt - lsup))
    print('| proved letter-free parts, PORT-B\'s factor (1 − 𝔵^Π_q)⁻¹ | %.6f | %+.4f | %+.4f |' % (wp, wp - stubU, wp - lsup))
    ql = W['query_levels']
    k = 'entry_txtPi1L2'
    steps = []
    for i in range(len(ql) - 1):
        a, b = ql[i][k], ql[i + 1][k]
        if math.isfinite(a) and math.isfinite(b):
            steps.append('%.4f' % math.log10(a / b))
        else:
            steps.append('level %d unbounded (%d of %d cells infinite)' % (i, ql[i].get('infinite', -1), ql[i]['cells']))
    print('\n- proved-parts query: %d levels, %d → %d cells; decrease of the upper bound per level (decades): %s.' % (
        len(ql), ql[0]['cells'], ql[-1]['cells'], ', '.join(steps)))
    print('- at the proved W: ' + ', '.join('%s %.4g' % kv for kv in W['at_W'].items()) + '; lead fractions over the query cells: ' +
          ', '.join('%s %.3f' % kv for kv in W['lead_frac'].items()) + '.')
    print()
    print('| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |')
    print('|---|---|---|---|---|---|')
    for kk, d in W['cell_over_evaluator_nodes'].items():
        print('| %s | %d | %.4g | %.4g | %.4g | %s |' % (kk, d['cells'], d['min'] / qm, d['med'] / qm, d['max'] / qm,
                                                       '0' if d['min'] / qm >= 1 else 'some (min below 1)'))
    if Nd:
        print('\nNode stage (`%s`): %d evaluator nodes of %d provably inside D^κ, each a degenerate chart box; the stub letters read the '
              'node\'s own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.\n' % (nsrc, Nd['nodes'], Nd['nodes_inside']))
        print('| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |')
        print('|---|---|---|---|---|---|')
        for kk, d in Nd.items():
            if isinstance(d, dict) and 'l10_med' in d:
                a_ = 'all' if d['l10_min'] - lq > 0 else ('none' if d['l10_max'] - lq < 0 else 'some')
                print('| %s | %d | %+.4f | %+.4f | %+.4f | %s |' % (kk, d['n'], d['l10_min'] - lq, d['l10_med'] - lq, d['l10_max'] - lq, a_))
        e = [d for kk, d in Nd.items() if kk.startswith('evaluator_CP0')]
        if e:
            e = e[0]
            print('\n- the evaluator\'s C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 %.1e … %.1e), G1X = %.4g; the text\'s 𝔤₁ = %.6g.' % (
                e['l10_min'], e['l10_max'], e['G1X'], e['g1_text']))
    print('\n- 𝔰₁: leaf %.6g in the proved run, evaluator HMAX %.6g; 𝔵^ψ %.6g, 𝔵^ψ_q %.6g; cover %d cells; stub map check %s.' % (
        W['s1'], W['HMAX'], W['xpsi'], W['xpsiq'], W['cover_cells'], W['stub_map_ok']))


if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
