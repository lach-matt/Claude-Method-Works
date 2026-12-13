"""PHI-F task 4: cell counts per element (element_grid) at the candidate widths, and the full-run costs from measured
batch costs.  usage: cost.py MU1_JSONS... -- CASE_JSONS...
A batch of n cells costs a + b n CPU-s (least squares over the measured batches of each kind); a run costs, per element
and chart side, ceil(cells / batch) a + cells b."""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH

W = {'d0 (2^-5, 2^-4, 2^-4)': (2 ** -5, 2 ** -4, 2 ** -4), 't4 (2^-4, 2^-4, 2^-4)': (2 ** -4, 2 ** -4, 2 ** -4),
     's3 (2^-5, 2^-3, 2^-4)': (2 ** -5, 2 ** -3, 2 ** -4), 'x3 (2^-5, 2^-4, 2^-3)': (2 ** -5, 2 ** -4, 2 ** -3),
     'sx3 (2^-5, 2^-3, 2^-3)': (2 ** -5, 2 ** -3, 2 ** -3), 't4s3 (2^-4, 2^-3, 2^-4)': (2 ** -4, 2 ** -3, 2 ** -4),
     't4x3 (2^-4, 2^-4, 2^-3)': (2 ** -4, 2 ** -4, 2 ** -3), 't4sx3 (2^-4, 2^-3, 2^-3)': (2 ** -4, 2 ** -3, 2 ** -3)}
ELEM = {1: [('A', i, j) for i in range(2) for j in range(2)] + [('S1', i, j) for i in range(3) for j in range(2)],
        2: [('A', i, j) for i in range(2) for j in range(2)] + [('S2', i, j) for i in range(2) for j in range(2)]}


def counts(w):
    out = {}
    for seed, els in ELEM.items():
        for (lay, i, j) in els:
            g = PH.element_grid(lay, i, j, *w)
            out[(seed, lay, i, j)] = (g, g[0] * g[1] * 2 * g[2])
    return out


def fit(paths):
    xs, ys = [], []
    for p in paths:
        d = json.load(open(p))
        for mode, R in d['runs'].items():
            for b in R['batches']:
                xs.append(len(b['labels'])); ys.append(b['cpu'])
    xs, ys = np.array(xs, float), np.array(ys, float)
    if len(set(xs)) < 2:
        return None, float(np.mean(ys / xs)), xs, ys
    A = np.vstack([np.ones_like(xs), xs]).T
    (a, b), *_ = np.linalg.lstsq(A, ys, rcond=None)
    return float(a), float(b), xs, ys


if __name__ == '__main__':
    args = sys.argv[1:]
    k = args.index('--') if '--' in args else len(args)
    mu1, case = args[:k], args[k + 1:]
    print('cells per element (element_grid), by width (t, sigma, x half-widths):')
    tot = {}
    for name, w in W.items():
        c = counts(w)
        s1 = sum(v[1] for key, v in c.items() if key[0] == 1); s2 = sum(v[1] for key, v in c.items() if key[0] == 2)
        per = {lay: next(v for key, v in c.items() if key[1] == lay) for lay in ('A', 'S1', 'S2')}
        tot[name] = (s1, s2)
        print('  %-26s A %s=%d  S1 %s=%d  S2 %s=%d | seed1 %d seed2 %d total %d (x%.2f fewer than d0)' % (
            name, per['A'][0], per['A'][1], per['S1'][0], per['S1'][1], per['S2'][0], per['S2'][1], s1, s2, s1 + s2,
            30528 / (s1 + s2)))
    for lab, paths in (('mu = 1, k <= 3', mu1), ('case mu, k <= 4', case)):
        if not paths:
            continue
        a, b, xs, ys = fit(paths)
        print('%s: batches (cells, CPU-s): %s' % (lab, ', '.join('(%d, %.0f)' % (x, y) for x, y in zip(xs, ys))))
        print('   fit: %s + %.2f CPU-s per cell' % ('%.1f' % a if a is not None else '?', b))
        for name, (s1, s2) in tot.items():
            n = s1 + s2
            for B in (12, 15):
                nb = sum(math.ceil(v[1] / 2 / B) * 2 for v in counts(W[name]).values())   # two chart sides per element
                cpu = (a or 0.0) * nb + b * n
                print('   %-26s batch %2d: %6d cells, %5d batches: %.0f CPU-hours' % (name, B, n, nb, cpu / 3600))
