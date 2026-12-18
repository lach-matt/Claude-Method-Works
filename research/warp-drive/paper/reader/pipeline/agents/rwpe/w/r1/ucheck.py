"""WPE R1 control (computed): the patched evaluator's wpe_phi (taken verbatim from ev/levelM_wpe.py by ast) in mode 'u' with the
evaluator's own RATES (r1/phi_<case>_ev.npz) must reproduce the evaluator's trapezoid phi at every node of every pair; and in mode
'tau' with the same rates, report how far phi moves (the reading change alone, before any LP).  usage: ucheck.py CASE..."""
import sys, os, ast, json, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m')
from wpelib import load
src = open(S + '/rwpe/w/ev/levelM_wpe.py').read(); tree = ast.parse(src)
fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'wpe_phi'][0]
code = ast.get_source_segment(src, fn)
out = {}
for case in sys.argv[1:]:
    Z = load(case); uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0])
    res = {}
    for var in ('ev', 't'):
        os.environ['WPE_PHI'] = '%s/rwpe/w/r1/phi_%s_%s.npz' % (S, case, var)
        for mode in ('u', 'tau'):
            os.environ['WPE_PHIMODE'] = mode
            g = dict(np=np, os=os, _WPE_PHI={}, KAP=float(Z['KAP'][0])); exec(code, g)
            P = [tuple(p) for p in Z['pairs']]; worst = 0.0; end = []
            for k, (t1, t2) in enumerate(P):
                ao, ai = Z['ro_%d' % k], Z['ri_%d' % k]
                Po = np.concatenate([[0], np.cumsum(0.5 * (ao[1:] + ao[:-1]) * np.diff(uu))])
                Pi = np.concatenate([[0], np.cumsum(0.5 * (ai[1:] + ai[:-1]) * np.diff(vv))])
                ref = Po[:, None] + Pi[None, :]
                ph = g['wpe_phi'](t1, t2, uu, vv, ust)
                d = ph - ref; worst = max(worst, float(np.max(np.abs(d))))
                if abs(t1 - Z['t1']) < 1e-15 and abs(t2 - Z['t2']) < 1e-15:
                    end = dict(max_dphi=float(d.max()), min_dphi=float(d.min()), dphi_at_top_corner=float(d[-1, -1]), phi_top_corner_ref=float(ref[-1, -1]))
            res['%s_%s' % (var, mode)] = dict(max_abs_over_pairs=worst, chosen=end)
    out[case] = res
    print(case, json.dumps(res), flush=True)
json.dump(out, open(S + '/rwpe/w/r1/ucheck_%s.json' % '_'.join(sys.argv[1:]), 'w'), indent=1)
