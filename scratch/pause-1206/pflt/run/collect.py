# PREFLIGHT: one line per run: log10 f/10, rho/10 (= the record's r[1] - 1, r[2] - 1; r[0] is their min), the chosen row, K3, pft deltas, conv
import json, glob, sys, os
pat = sys.argv[1] if len(sys.argv) > 1 else 'levelV_s*_4_*_vq_dDK_*.json'
CASE = {('1', '-2.0'): '1A', ('2', '-2.0'): '2A', ('1', '-1.1'): '1S', ('2', '-1.1'): '2S'}
rows = []
for f in sorted(glob.glob(pat)):
    b = os.path.basename(f); p = b.split('_'); seed, u, suf = p[1][1:], p[3], b.split('vq_dDK_')[1][:-5]
    d = json.load(open(f)); e = d[list(d)[0]]; r = e['rule']['1|-']; dd = [x for x in r if isinstance(x, dict)][0]
    pf = e.get('pflt', {}); pt = dd.get('pft') or {}
    conv = pf.get('conv_gres'); cp = pf.get('conv_prog')
    rows.append((CASE[(seed, u)], suf, r[1] - 1, r[2] - 1, r[5], r[7], r[9], r[11], r[22], r[13], dd['k3'],
                 ' '.join('%s %+.3f' % (k[1:], v) for k, v in pt.items() if k.startswith('d') and v is not None),
                 ('conv %s' % {k: round(v, 4) for k, v in conv.items()}) if conv else ''))
for c in ('1A', '2A', '1S', '2S'):
    for x in rows:
        if x[0] == c:
            print('%s %-10s f/10 %.5f rho/10 %.5f | th %.4g th2 %.3g sb %.3g spl %.3g x %.6g s1 %.5g K3 %.2f | %s %s' % x)
