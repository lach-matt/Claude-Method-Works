"""P-RES2: summaries of gres3.py chunk files.  usage: ana.py SEED [DIRS...]
Per t-row: log10 of 2 max_(|J|<=3) G_J(1) (the rho_t factor) per variant and chart; per element of each layout: the same,
the maximum over the nodes of its use set; and log10 G_j(mu) (the RSS over the words of length j) at the case's mu."""
import sys, glob, numpy as np
SEED = int(sys.argv[1]); dirs = sys.argv[2:] or ['g3s%d' % SEED, 'g3row%d' % SEED]
VARS = ['v0', 'v1', 'v2', 'v3', 'v4', 'v5']
rows = {}; elem = {}
for d in dirs:
    for f in sorted(glob.glob('%s/s%d_*_c*.npz' % (d, SEED))):
        Z = np.load(f, allow_pickle=True); u0 = float(Z['U'][0])
        for r in Z['res']:
            key = (r['chart'], r['el'], r['mu']); msk = np.asarray(r['mask'], bool)
            for v in VARS:
                if v + '_Gmax' not in r or np.isnan(r[v + '_Gmax'][:4]).all():
                    continue
                gm = np.nanmax(r[v + '_Gmax'][:4], axis=0)[msk]
                if r['mu'] == 1.0:
                    rows.setdefault((round(u0, 4), r['chart'], v), []).append(gm.max())
                    if r['el'] is not None:
                        elem.setdefault((r['chart'], r['el'], v), []).append(gm.max())
                else:
                    gq = r[v + '_Gq'][:, msk]
                    rows.setdefault((round(u0, 4), r['chart'] + '@%g' % r['mu'], v), []).append(np.nanmax(gq, axis=1))
                    if v + '_Gw' in r:
                        rows.setdefault((round(u0, 4), r['chart'] + '@%g' % r['mu'], v + 'w'), []).append(np.nanmax(r[v + '_Gw'][:, msk], axis=1))
us = sorted({k[0] for k in rows})
charts = sorted({k[1] for k in rows})
print('rho_t factor: log10 2 max_(|J|<=3) G_J(1), max over the nodes of the row (and the elements holding them)')
for ch in [c for c in charts if '@' not in c]:
    print(' chart', ch)
    for u in us:
        line = ['%9.4f' % u]
        for v in VARS:
            x = rows.get((u, ch, v))
            line.append('%s %6.3f' % (v, np.log10(2 * max(x))) if x else '%s    -  ' % v)
        print('   ', '  '.join(line))
print('per element (max over its nodes):')
for k in sorted({(c, e) for (c, e, v) in elem}):
    print('   ', k, '  '.join('%s %6.3f' % (v, np.log10(2 * max(elem[(k[0], k[1], v)]))) for v in VARS if (k[0], k[1], v) in elem))
print('log10 max over the row of G_j(mu), j = 0..4, small mu')
for ch in [c for c in charts if '@' in c]:
    print(' chart', ch)
    for u in us:
        out = []
        for v in ('v0', 'v4', 'v4w', 'v5', 'v5w'):
            x = rows.get((u, ch, v))
            if x:
                out.append('%s [%s]' % (v, ' '.join('%6.3f' % y for y in np.log10(np.nanmax(np.array(x), axis=0)))))
        if out:
            print('   %9.4f  ' % u + '  '.join(out))

RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
def word(k, i):
    w = []
    for _ in range(k):
        w.append(RL[i % 7]); i //= 7
    return '.'.join(reversed(w)) or '()'
print('maximising words at mu = 1 (k = 3; v0 and v4), chart g, per row: the word at the node of the largest G')
for d in dirs:
    for f in sorted(glob.glob('%s/s%d_*_c*.npz' % (d, SEED))):
        Z = np.load(f, allow_pickle=True)
        for r in Z['res']:
            if r['chart'] == 'g' and r['mu'] == 1.0:
                out = []
                for v in ('v0', 'v4'):
                    j = int(np.argmax(r[v + '_Gmax'][3])); out.append('%s %s (%.3f)' % (v, word(3, int(r[v + '_Garg'][3, j])), np.log10(r[v + '_Gmax'][3, j])))
                print('   u %.4f v %.3f  ' % (float(Z['U'][0]), float(Z['V'][j])) + '  '.join(out))
