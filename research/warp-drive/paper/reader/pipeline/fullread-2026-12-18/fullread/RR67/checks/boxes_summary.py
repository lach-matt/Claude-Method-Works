"""Summarise the box recomputations against the printed tables.  Usage: python3 boxes_summary.py work/box*.pkl"""
import sys, pickle, numpy as np
ABS = ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']
for f in sys.argv[1:]:
    B = pickle.load(open(f, 'rb'))
    n = B['n']; diff = B['printed'] - B['vmin']
    print(f, 'region', B['region'], 'boxes', len(B['sel']))
    print('  printed - recomputed: min', diff.min(), 'max', diff.max(), 'histogram', np.bincount(diff - diff.min()).tolist())
    i = B['vmin'].argmax(); print('  largest recomputed', B['vmin'][i], 'at', np.unravel_index(B['sel'][i], (n, n, n)),
                                 'kappa =', B['kap'][i], 'printed there', B['printed'][i], 'component', ABS[B['arg'][i]])
    j = B['printed'].argmax(); print('  largest printed', B['printed'][j], 'at', np.unravel_index(B['sel'][j], (n, n, n)),
                                    'recomputed there', B['vmin'][j], 'kappa', B['kap'][j])
    print('  kappa upper/lower relative spread max', ((B['kap'] - B['kap_lo']) / B['kap']).max())
    print('  components attaining kappa:', {ABS[a]: int((B['arg'] == a).sum()) for a in range(8)})
    print('  min R lower end on boxes', B['Rmin'])
