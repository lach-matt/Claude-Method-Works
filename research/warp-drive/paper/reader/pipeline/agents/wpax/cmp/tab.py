import json, math, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
for r in rows:
    st = r['stub']; A = r['A_sup']; RA = r['routeA']['A']
    off = ['10', '20', '21', '30', '31', '32']
    ts = [A[k] / st[k] for k in off]; rs = [RA[k] / st[k] for k in off]; rt = [RA[k] / A[k] for k in off]
    print(r['case'], '%-4s' % r['tag'], 'pt', [round(v, 3) for v in r['pt']], 'v=%.3f' % r['v'],
          'true/stub off [%s]' % ' '.join('%.3g' % v for v in ts), 'RA/stub max %.3g' % max(rs), 'RA/true max %.3g' % max(rt),
          'diag RA/stub %.3f' % (RA['11'] / st['11']), 'Mal RA/stub %.3f true/stub %.3f' % (r['routeA']['Maleph'] / r['stubM'], r['sup']['0']['Maleph']['sup'] / r['stubM']))
