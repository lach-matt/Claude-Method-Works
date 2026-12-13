"""RIG-S1: the table of targets per case and variant (G0w-grid and dense runs): log10 f, rho, their differences to the base,
and the corrected rho_t where the residual conversion was evaluated"""
import json, glob, os, sys
CASES = [(1, '-2.0', '1e-5', 'D_A'), (2, '-2.0', '3e-5', 'D_A'), (1, '-1.1', '1e-6', 'D*'), (2, '-1.1', '3e-6', 'D*')]
VAR = sys.argv[1].split(',') if len(sys.argv) > 1 else ['base', 'lam', 'mex', 'z', 'zpt', 'tilt', 'tilt1', 'thr', 'gres', 'd0.001', 'd0.005', 'd0.01', 'all', 'alld0.005', 'ld', 'allP', 'allPd0.001', 'allPd0.005', 'allPd0.01']
for s, u, mu, dom in CASES:
    base = None
    for v in VAR:
        fn = 'levelV_s%d_4_%s_vH_w5%s.json' % (s, u, v) if not v.startswith('dA2') and not v.startswith('dS15') else 'levelV_s%d_4_%s_vH_%s.json' % (s, u, v)
        if not os.path.exists(fn):
            continue
        J = json.load(open(fn)); row = list(J.values())[0]; r = row['rule']['1|-']
        if v == 'base':
            base = r
        agg = r[-1].get('agg', {})
        gr = row.get('rig_gres', {}); g = list(gr.values())[0] if gr else None
        d = ('%+.3f %+.3f' % (r[1] - base[1], r[2] - base[2])) if base else ''
        print('(%d, %-3s) %-12s f %.4f  rho %.4f  %s  gap %+.3f  W %.3f S %.3f C_f %.3f k3 %.0f%s' % (s, dom, v, r[1], r[2], d, r[12], agg.get('lsupW', float('nan')),
              agg.get('lStot', float('nan')), agg.get('conv', float('nan')), r[-1].get('k3', float('nan')),
              ('  rho_t(corr) = rho - 1 - %.3f = %.4f' % (g['rho_t_factor'], r[2] - 1 - g['rho_t_factor'])) if g else ''))
