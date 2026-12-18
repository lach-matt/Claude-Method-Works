"""R-PHI-F: my reruns against PHI-F's JSONs (bitwise / relative), and the ratios the report prints."""
import json, ast, os
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
O = S + '/phif/out/'; M = S + '/rphif/out/'
def rows(p):
    if not os.path.exists(p): return None
    d = json.load(open(p)); return {m: R['rows'] for m, R in d['runs'].items()}, d
def rel(a, b): return max(abs(x - y) / abs(y) if y else abs(x) for x, y in zip(a, b))
FL = {}
for f in ('val_s1.json', 'val_s2.json'):
    for e in json.load(open(S + '/phic/out/' + f)):
        FL[e['tag']] = e['float'] if isinstance(e['float'], dict) else ast.literal_eval(e['float'].replace('-inf', 'None'))
VCTAG = {'u2': 'v2_S210_0', 'b2': 'v2_S201_2'}
for mine, theirs, site in (('J4a_u2_mu1.json', 't1_u2_mu1.json', 'u2'), ('J4b_b2_mu1.json', 't1_b2_mu1.json', 'b2')):
    a = rows(M + mine); b = rows(O + theirs)
    if a is None: print(mine, 'not yet'); continue
    a, da = a; b, db = b
    print('==', mine, 'vs', theirs)
    for m in a:
        for lb, r in a[m].items():
            q = b[m][lb]
            same = r['Gmax'] == q['Gmax'] and r['Gw'] == q['Gw']
            print('  %-5s %-5s bitwise %s  rel %.2e' % (m, lb, same, max(rel(r['Gmax'], q['Gmax']), rel(r['Gw'], q['Gw']))))
    for m, X in da['runs'].items():
        print('  CPU %s %d cells %.1f' % (m, len(X['batches'][0]['labels']), X['batches'][0]['cpu']))
    fl = FL[VCTAG[site]]; K = 3
    f5 = (fl['1|v5_Gmax'][K], fl['1|v5_Gw'][K])
    for m in ('r4', 'min'):
        R = a[m]; th = R['thin']
        out = ['thin %.5g;%.5g' % (th['Gmax'][K], th['Gw'][K])]
        for lb in [l for l in ('vc', 'd00', 't4') if l in R]:
            out.append('%s/thin %.3f;%.3f' % (lb, R[lb]['Gmax'][K] / th['Gmax'][K], R[lb]['Gw'][K] / th['Gw'][K]))
            out.append('%s/float %.3f;%.3f' % (lb, R[lb]['Gmax'][K] / f5[0], R[lb]['Gw'][K] / f5[1]))
        if 'd04' in R:
            for k in range(1, 4):
                mx = [max(R['d00'][q][k], R['d04'][q][k]) for q in ('Gmax', 'Gw')]
                out.append('k%d t4/max(d00,d04) %.3f;%.3f' % (k, R['t4']['Gmax'][k] / mx[0], R['t4']['Gw'][k] / mx[1]))
        print('  %s: float %.5g;%.5g | %s' % (m, f5[0], f5[1], ' | '.join(out)))
    print('  min/r4 per cell, kmax:', {lb: '%.4f;%.4f' % (a['min'][lb]['Gmax'][K] / a['r4'][lb]['Gmax'][K], a['min'][lb]['Gw'][K] / a['r4'][lb]['Gw'][K]) for lb in a['r4']})
# J5: s2batch None vs 1 on a three-cell batch
a = rows(M + 'J5a_b2_s2none.json'); b = rows(M + 'J5b_b2_s2one.json')
if a and b:
    a, da = a; b, db = b
    print('== J5 s2batch None vs 1 (b2, mu 1, k<=3, min):')
    for lb in a['min']:
        r, q = a['min'][lb], b['min'][lb]
        diff = [(f, k, r[f][k], q[f][k]) for f in ('Gmax', 'Gw') for k in range(4) if r[f][k] != q[f][k]]
        print('  %s bitwise %s %s' % (lb, not diff, diff))
    for nm, d in (('None', da), ('1', db)):
        print('  CPU s2batch %s: %.1f' % (nm, d['runs']['min']['batches'][0]['cpu']))
    # against PHI-F's own min run on the same cells (15-cell batch, s2batch None at mu 1)
    _, d0 = rows(O + 't1_b2_mu1.json'); P = d0['runs']['min']['rows']
    for lb in a['min']:
        print('  vs PHI-F 15-cell batch %s: None-run bitwise %s, rel %.2e' % (lb, a['min'][lb]['Gmax'] == P[lb]['Gmax'] and a['min'][lb]['Gw'] == P[lb]['Gw'],
              max(rel(a['min'][lb]['Gmax'], P[lb]['Gmax']), rel(a['min'][lb]['Gw'], P[lb]['Gw']))))
# J6 / J7: fast vs full b2 vc case mu
a = rows(M + 'J6_b2vc_fast.json'); b = rows(M + 'J7_b2vc_full.json')
for nm, x, ref in (('fast', a, 'fast_b2vc_fast.json'), ('full', b, 'fast_b2vc_full.json')):
    if x is None: print(nm, 'not yet'); continue
    r = x[0]['r4']['vc']; q = rows(O + ref)[0]['r4']['vc']
    print('== J %s b2 vc: bitwise vs PHI-F %s rel %.2e; CPU %.1f' % (nm, r['Gmax'] == q['Gmax'] and r['Gw'] == q['Gw'],
          max(rel(r['Gmax'], q['Gmax']), rel(r['Gw'], q['Gw'])), x[1]['runs']['r4']['batches'][0]['cpu']))
if a and b:
    fa, fu = a[0]['r4']['vc'], b[0]['r4']['vc']
    print('  fast/full Gmax', ' '.join('%.6f' % (x / y) for x, y in zip(fa['Gmax'], fu['Gmax'])))
    print('  fast/full Gw  ', ' '.join('%.6f' % (x / y) for x, y in zip(fa['Gw'], fu['Gw'])))
    print('  k0,k1 bitwise', [fa['Gmax'][k] == fu['Gmax'][k] and fa['Gw'][k] == fu['Gw'][k] for k in (0, 1)])
    for nm, x in (('fast', a[1]), ('full', b[1])):
        t = x['runs']['r4']['batches'][0]['timing']; sd = [v for k_, v in t.items() if k_.startswith('side') and isinstance(v, dict)][0]
        print('  %s CPU stage1 W %.1f A %.1f stage2 %.1f' % (nm, sd['cpu_stage1_W'], sd['cpu_stage1_A'], sd['cpu_stage2t']))
