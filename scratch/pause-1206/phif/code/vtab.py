"""tables from vcell.py's json: enclosure vs gres5 floats at the 27 nodes. usage: vtab.py out/val_s1.json [...]"""
import sys, os, json, glob, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def node_range(tag, el, mu, key, k):
    """min and max over the cell's nodes of gres's field (the float's spread over the cell)"""
    vals = []
    for f in sorted(glob.glob(os.path.join(HERE, 'fl', 'run_%s_0' % tag, 'out', '*.npz'))):
        Z = np.load(f, allow_pickle=True)
        for r in Z['res']:
            if tuple(r['el']) != tuple(el) or abs(r['mu'] / mu - 1) > 1e-9:
                continue
            m = np.asarray(r['mask'], bool)
            a = np.asarray(r[key])[k][m]
            vals += [float(x) for x in a if np.isfinite(x) and x > -1e300]
    return (min(vals), max(vals)) if vals else (float('nan'), float('nan'))


for fn in sys.argv[1:]:
    R = json.load(open(fn))
    for r in R:
        it = r['item']; c = r['cell']
        print('### %s  %s(%d,%d)  %s' % (r['tag'], it['lay'], it['i'], it['j'], it['what']))
        print('cell t [%.6f, %.6f] sigma [%.6f, %.6f] x [%g, %g]; half-widths %g %g %g; u [%.4f, %.4f] v [%.4f, %.4f]; gres %.0f s' % (
            c[0][0], c[0][1], c[1][0], c[1][1], c[2][0], c[2][1], (c[0][1] - c[0][0]) / 2, (c[1][1] - c[1][0]) / 2, (c[2][1] - c[2][0]) / 2,
            r['u'][0], r['u'][1], r['v'][0], r['v'][1], r['t_gres']))
        for key, P in r['phic'].items():
            mu = float(key.split('|')[0]); kmax = len(P['Gmax']) - 1
            print('  mu %g %s: time %.0f s (stage1 %.0f, stage2t %.0f)' % (mu, key.split('|')[1], P['time'], P['timing'].get('stage1_W', 0) + P['timing'].get('stage1_A', 0),
                                                                     P['timing'].get('stage2t', 0)))
            for k in range(kmax + 1):
                f5m = r['float'].get('%g|v5_Gmax' % mu); f5w = r['float'].get('%g|v5_Gw' % mu)
                f4m = r['float'].get('%g|v4_Gmax' % mu); f4w = r['float'].get('%g|v4_Gw' % mu)
                g = lambda a: (a[k] if a is not None and a[k] > -1e300 else float('nan'))
                lo, hi = node_range(r['tag'], (it['i'], it['j']), mu, 'v5_Gmax' if k <= 3 else 'v4_Gmax', k)
                print('    k %d  Gmax %10.5g  v5 %10.5g (nodes %.5g..%.5g)  v4 %10.5g  ratio v5 %.3f v4 %.3f | Gw %10.5g  v5 %10.5g  v4 %10.5g  ratio %.3f %.3f' % (
                    k, P['Gmax'][k], g(f5m), lo, hi, g(f4m), P['Gmax'][k] / g(f5m), P['Gmax'][k] / g(f4m),
                    P['Gw'][k], g(f5w), g(f4w), P['Gw'][k] / g(f5w), P['Gw'][k] / g(f4w)))
