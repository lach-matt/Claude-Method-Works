"""PHI-F: Markdown tables for the report from t1w outputs at ordinary sites (floats from the JSON; nothing recomputed).
usage: etab.py OUT.json ...
Per site, at k = kmax: min / r4 on the default tiles both ran (d00, d04), Gmax ; Gw; the loss of each wide cell under
min (wide / max of the default tiles it covers), Gmax ; Gw; min's picks; CPU-s per batch.  Then the range and median
over sites of each column, and the largest min / r4 over every tile, site and k >= 1."""
import sys, json, statistics as st
COVER = {'t4': [(0, 0, 0), (1, 0, 0)], 's3': [(0, 0, 0), (0, 1, 0)], 'x3': [(0, 0, 0), (0, 0, 1)],
         'sx3': [(0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)], 't4sx3': [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]}
tile = lambda a, b, c: 'd0%d' % (4 * a + 2 * b + c)
ok = lambda r: r is not None and 'Gmax' in r
rows, agg, worst = [], {}, [0.0, 0.0, None]
cpu = []
for p in sys.argv[1:]:
    d = json.load(open(p)); K = d['kmax']; R = d['runs']
    el = '%s %s(%d,%d)' % ('seed %d' % d['seed'], d['lay'], d['i'], d['j'])
    c0 = '(%.3f, %.3f, %.3f)' % tuple(d['c0'])
    mn = R.get('min', {}).get('rows', {}); r4 = R.get('r4', {}).get('rows', {})
    cells = [el, c0]
    for t in ('d00', 'd04'):
        if ok(mn.get(t)) and ok(r4.get(t)):
            a, b = mn[t]['Gmax'][K] / r4[t]['Gmax'][K], mn[t]['Gw'][K] / r4[t]['Gw'][K]
            cells.append('%.3f ; %.3f' % (a, b)); agg.setdefault('m/r4 ' + t, []).append((a, b))
            for k in range(1, K + 1):
                a1, b1 = mn[t]['Gmax'][k] / r4[t]['Gmax'][k], mn[t]['Gw'][k] / r4[t]['Gw'][k]
                if max(a1, b1) > max(worst[0], worst[1]):
                    worst = [a1, b1, '%s %s k%d' % (el, t, k)]
        else:
            cells.append('')
    for w, cov in COVER.items():
        if ok(mn.get(w)) and all(ok(mn.get(tile(*t))) for t in cov):
            a = mn[w]['Gmax'][K] / max(mn[tile(*t)]['Gmax'][K] for t in cov)
            b = mn[w]['Gw'][K] / max(mn[tile(*t)]['Gw'][K] for t in cov)
            cells.append('%.3f ; %.3f' % (a, b)); agg.setdefault(w, []).append((a, b))
        else:
            cells.append('')
    pk = []
    for m in R:
        for bt in R[m]['batches']:
            n = sum(v.get('irho_rinv4_cells', 0) for v in bt['timing'].values() if isinstance(v, dict))
            if m == 'min':
                pk.append('%d/%d' % (n, len(bt['labels'])))
            cpu.append((d['lay'], m, len(bt['labels']), bt['cpu'], d['mu']))
    cells.append(', '.join(pk))
    cells.append(', '.join('%s %d: %.0f' % (m, len(bt['labels']), bt['cpu']) for m in R for bt in R[m]['batches']))
    rows.append(cells)
hdr = ['element', 'c0 (t, σ, x)', 'min/r4 d00', 'min/r4 d04'] + ['loss ' + w for w in COVER] + ['R⁻¹ picks', 'CPU-s']
print('| ' + ' | '.join(hdr) + ' |'); print('|' + '---|' * len(hdr))
for c in rows:
    print('| ' + ' | '.join(c) + ' |')
print()
print('| column | n | Gmax min / median / max | Gw min / median / max |'); print('|---|---|---|---|')
for key, v in agg.items():
    a = [x[0] for x in v]; b = [x[1] for x in v]
    print('| %s | %d | %.3f / %.3f / %.3f | %.3f / %.3f / %.3f |' % (key, len(v), min(a), st.median(a), max(a), min(b), st.median(b), max(b)))
print()
print('largest min/r4 over the tiles both ran, every site and k >= 1: Gmax %.4f ; Gw %.4f at %s' % tuple(worst))
print('batches (layout, mode, cells, CPU-s, mu):', ', '.join('(%s %s %d %.1f %g)' % x for x in cpu))
