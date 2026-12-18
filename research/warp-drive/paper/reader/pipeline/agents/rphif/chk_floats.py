import json, ast, glob
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
O = S + '/phif/out/'
FL = {}
for f in sorted(glob.glob(S + '/phic/out/val_s*.json')):
    for e in json.load(open(f)):
        FL[e['tag']] = (e['float'] if isinstance(e['float'], dict) else ast.literal_eval(e['float'].replace('-inf', 'None')), f, e.get('nnodes'), e['cell'])
VCTAG = {'u1': 'v1_S121_0', 'u2': 'v2_S210_0', 'b2': 'v2_S201_2'}
INVC = ('vc', 'd00', 't4', 's3', 'x3', 'sx3', 't4sx3')
gmin = (9, None)
for site in ('u1', 'u2', 'b2'):
    fl, f, nn, cell = FL[VCTAG[site]]
    for mu, files in (('1', ['t1_%s_mu1.json' % site]), ('case', ['t1_%s_case_min.json' % site, 't1_%s_case_r.json' % site])):
        R = {}; mv = None
        for fn in files:
            d = json.load(open(O + fn)); mv = d['mu']
            for m, X in d['runs'].items(): R.setdefault(m, {}).update(X['rows'])
        key = '1' if mu == '1' else '%g' % mv
        flt = {}
        for q in ('Gmax', 'Gw'):
            v5 = fl.get('%s|v5_%s' % (key, q)); v4 = fl.get('%s|v4_%s' % (key, q))
            flt[q] = [v5[k] if (k < 4 and v5[k] is not None) else (v4[k] if v4 and k < len(v4) else None) for k in range(5)]
        K = 3 if mu == '1' else 4
        print(site, mu, 'vc cell in t1', R['min']['vc']['cell'] if 'vc' in R['min'] else None, 'val cell', cell, 'nnodes', nn)
        print('  float k%d %.5g ; %.5g' % (K, flt['Gmax'][K], flt['Gw'][K]))
        for lb in ('vc', 't4'):
            print('  %s/float r4 %.3f;%.3f -> min %.3f;%.3f' % (lb, R['r4'][lb]['Gmax'][K] / flt['Gmax'][K], R['r4'][lb]['Gw'][K] / flt['Gw'][K],
                  R['min'][lb]['Gmax'][K] / flt['Gmax'][K], R['min'][lb]['Gw'][K] / flt['Gw'][K]))
        for m in R:
            for lb in INVC:
                r = R[m].get(lb)
                if r is None or 'Gmax' not in r: continue
                for k in range(K + 1):
                    for q in ('Gmax', 'Gw'):
                        if flt[q][k]:
                            x = r[q][k] / flt[q][k]
                            if x < gmin[0]: gmin = (x, (site, mu, m, lb, k, q))
print('smallest cell/float over cells containing the vc, all forms, all k:', gmin)
