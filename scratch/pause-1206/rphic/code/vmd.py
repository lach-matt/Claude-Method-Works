"""markdown rows for the hand-back: validation (vcell json) and width study (t12 json). usage: vmd.py val|width files..."""
import sys, json, math


def f(x):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return '–'
    return '%.4g' % x


mode = sys.argv[1]
if mode == 'val':
    print('| cell | μ | k | 𝒢^Φ max (enclosure) | gres v5 (nodes) | ratio | 𝒢^Φ_(k) (enclosure) | gres v5 | ratio |')
    print('|---|---|---|---|---|---|---|---|---|')
    for fn in sys.argv[2:]:
        for r in json.load(open(fn)):
            it = r['item']; c = r['cell']
            hw = '%g/%g/%g' % tuple((c[a][1] - c[a][0]) / 2 for a in range(3))
            name = 's%s %s(%d,%d) %s, u %.3f..%.3f, v %.3f..%.3f, x %g..%g' % (r['tag'][1], it['lay'], it['i'], it['j'], hw, r['u'][0], r['u'][1],
                                                                             r['v'][0], r['v'][1], c[2][0], c[2][1])
            for key, P in r['phic'].items():
                mu = float(key.split('|')[0]); nb = key.split('|')[1]
                if nb == 'nb8':
                    continue
                for k in range(1, len(P['Gmax'])):
                    fm = r['float'].get('%g|v5_Gmax' % mu); fw = r['float'].get('%g|v5_Gw' % mu)
                    lab = 'v5'
                    if k == 4:
                        fm = r['float'].get('%g|v4_Gmax' % mu); fw = r['float'].get('%g|v4_Gw' % mu); lab = 'v4'
                    gm = fm[k] if fm and fm[k] > -1e300 else float('nan'); gw = fw[k] if fw and fw[k] > -1e300 else float('nan')
                    print('| %s | %g | %d | %s | %s%s | %s | %s | %s | %s |' % (name if k == 1 else '', mu, k, f(P['Gmax'][k]), f(gm), '' if lab == 'v5' else ' (v4)',
                                                                  f(P['Gmax'][k] / gm), f(P['Gw'][k]), f(gw), f(P['Gw'][k] / gw)))
                name = ''
elif mode == 'width':
    for fn in sys.argv[2:]:
        R = json.load(open(fn))
        print('node', R['node'], R['lay'], R['el'])
        th = R['cells']['thin']['Gmax']
        for nm, d in R['cells'].items():
            print('| %s | %s |' % (nm, ' | '.join('%s (×%.2f)' % (f(d['Gmax'][k]), d['Gmax'][k] / th[k]) for k in range(4))))
