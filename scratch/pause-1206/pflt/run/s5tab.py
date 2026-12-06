# PREFLIGHT item 5 table: (d) = T5step_tau_strip - XSC; (b) = T5step_tau_opt_strip - T5step_tau_strip; rule rows and the
# pft diagnostics (dlog10 of S_F, S_M, r_M^rho, r_M^0, eps_M at the rule row, slab against node trapezoid) per case.
import json, math, os
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
C = [('(1, D_A)', 's1_4_-2.0'), ('(2, D_A)', 's2_4_-2.0'), ('(1, D*)', 's1_4_-1.1'), ('(2, D*)', 's2_4_-1.1')]
def rr(fn):
    if not os.path.exists(fn): return None
    d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']; dd = [y for y in r if isinstance(y, dict)][0]
    return dict(f=r[1] - 1, r=r[2] - 1, th=r[5], sb=r[9], sp=r[11], x=r[22], pft=dd.get('pft') or {})
fl = lambda v: math.floor(v * 100 + 1e-9) / 100
for nm, t in C:
    X = rr('%s/comb27/levelV_%s_vq_dDK_XSC.json' % (S, t)); D = rr('%s/pflt/run/levelV_%s_vq_dDK_T5step_tau_strip.json' % (S, t))
    B = rr('%s/pflt/run/levelV_%s_vq_dDK_T5step_tau_opt_strip.json' % (S, t))
    row = lambda R: '%.5f / %.5f [%.2f / %.2f] (θ %g, s_b %g, split %g, x %g)' % (R['f'], R['r'], fl(R['f']), fl(R['r']), R['th'], R['sb'], R['sp'], R['x'])
    out = ['| %s | %s' % (nm, row(X))]
    for P, Q, lab in ((X, D, '(d)'), (D, B, '(b)')):
        if Q is None: out.append('pending'); continue
        p = Q['pft']
        out.append('%s %s: Δ %+.5f / %+.5f; at its row ΔS_F %+.3f ΔS_M %+.3f Δ𝔯^ϱ %+.3f Δ𝔯^0 %+.3f Δε %+.3f slabs %s opts %s old %s' % (
            lab, row(Q), Q['f'] - P['f'], Q['r'] - P['r'], p.get('dSF', float('nan')), p.get('dSM', float('nan')), p.get('drMr', float('nan')),
            p.get('drM0', float('nan')), p.get('deMc', float('nan')), p.get('n_slab'), p.get('n_opts'), p.get('old_share')))
    print('\n   '.join(out))
