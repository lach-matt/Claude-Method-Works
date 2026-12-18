"""R-PHI-F: recompute the report's sec 1.2, 1.4, 2 tables from PHI-F's JSON files independently of rep.py."""
import json, ast, glob
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
O = S + '/phif/out/'
def rows(f):
    d = json.load(open(O + f)); return {m: R['rows'] for m, R in d['runs'].items()}, d
tile = lambda a, b, c: 'd0%d' % (4 * a + 2 * b + c)
COVER = {'t4': [(0, 0, 0), (1, 0, 0)], 's3': [(0, 0, 0), (0, 1, 0)], 'x3': [(0, 0, 0), (0, 0, 1)],
         'sx3': [(0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)], 't4sx3': [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]}
# min/r4 over all cell-site pairs, every k incl. k0
pairs = 0; worst = (0, None); worstk0 = (0, None)
for site in ('u1', 'u2', 'b2'):
    for mu, files in (('mu1', ['t1_%s_mu1.json' % site]), ('case', ['t1_%s_case_min.json' % site, 't1_%s_case_r.json' % site])):
        R = {}
        for f in files:
            r, d = rows(f)
            for m in r: R.setdefault(m, {}).update(r[m])
        K = len(next(iter(R['min'].values()))['Gmax']) - 1
        for lb in R['r4']:
            if lb in R['min'] and 'Gmax' in R['min'][lb] and 'Gmax' in R['r4'][lb]:
                pairs += 1
                for q in ('Gmax', 'Gw'):
                    for k in range(K + 1):
                        x = R['min'][lb][q][k] / R['r4'][lb][q][k]
                        if k >= 1 and x > worst[0]: worst = (x, (site, mu, lb, q, k))
                        if k == 0 and x > worstk0[0]: worstk0 = (x, (site, mu, lb, q, k))
        # table 1.2 rows
        out = []
        for lb in ['vc', 't4', 's3', 'x3', 'sx3', 't4sx3']:
            if lb in R['min'] and lb in R['r4']:
                out.append('%s %.4f;%.4f' % (lb, R['min'][lb]['Gmax'][K] / R['r4'][lb]['Gmax'][K], R['min'][lb]['Gw'][K] / R['r4'][lb]['Gw'][K]))
        d0 = [(R['min'][tile(a, b, c)]['Gmax'][K] / R['r4'][tile(a, b, c)]['Gmax'][K], R['min'][tile(a, b, c)]['Gw'][K] / R['r4'][tile(a, b, c)]['Gw'][K])
              for a in range(2) for b in range(2) for c in range(2) if tile(a, b, c) in R['r4']]
        if d0:
            out.append('d0 %.4f-%.4f;%.4f-%.4f' % (min(x[0] for x in d0), max(x[0] for x in d0), min(x[1] for x in d0), max(x[1] for x in d0)))
        print(site, mu, ' | '.join(out))
        # thin ratios
        th = R['min']['thin']; thr = R['r4']['thin']
        vc = 'vc' if site != 'b2' else 'vc'
        print('   thin(min) %.5g;%.5g  vc/thin r4 %.3f;%.3f -> min %.3f;%.3f  t4/thin r4 %.3f;%.3f -> min %.3f;%.3f' % (
            th['Gmax'][K], th['Gw'][K], R['r4'][vc]['Gmax'][K] / thr['Gmax'][K], R['r4'][vc]['Gw'][K] / thr['Gw'][K],
            R['min'][vc]['Gmax'][K] / th['Gmax'][K], R['min'][vc]['Gw'][K] / th['Gw'][K],
            R['r4']['t4']['Gmax'][K] / thr['Gmax'][K], R['r4']['t4']['Gw'][K] / thr['Gw'][K],
            R['min']['t4']['Gmax'][K] / th['Gmax'][K], R['min']['t4']['Gw'][K] / th['Gw'][K]))
        # losses
        for m in R:
            if 'd00' not in R[m] or 'd04' not in R[m]: continue
            for w, cov in COVER.items():
                if w in R[m] and all(tile(*t) in R[m] for t in cov):
                    gm = [R[m][w]['Gmax'][k] / max(R[m][tile(*t)]['Gmax'][k] for t in cov) for k in range(K + 1)]
                    gw = [R[m][w]['Gw'][k] / max(R[m][tile(*t)]['Gw'][k] for t in cov) for k in range(K + 1)]
                    print('   loss[%s] %-5s Gmax %s ; Gw %s' % (m, w, ' '.join('%.3f' % x for x in gm), ' '.join('%.3f' % x for x in gw)))
print('pairs', pairs, 'worst min/r4 k>=1', worst, 'worst at k0', worstk0)
