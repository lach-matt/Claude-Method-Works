"""PHI-F: tables from t1w outputs.  usage: t1sum.py OUT1.json [OUT2.json ...]
Per site and mode: every cell's Gmax / Gw per k; ratios of each cell to the thin cell; of each wide cell to the largest
of the default (d0) tiles it covers (the loss of widening); of rinv4 and min to r4 on the same cell; of the vc and the
cells containing it to gres5's floats at the vc's 27 nodes (v5, k <= 3; v4 at k = 4)."""
import sys, json, ast, glob, numpy as np

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
FL = {}
for f in sorted(glob.glob(S + '/phic/out/val_s*.json')):
    for e in json.load(open(f)):
        fl = e['float'] if isinstance(e['float'], dict) else ast.literal_eval(e['float'].replace('-inf', 'None'))
        FL[e['tag']] = fl
VCTAG = {'u1': 'v1_S121_0', 'u2': 'v2_S210_0', 'b2': 'v2_S201_2'}
# which default tiles (a, b, c) a corner cell covers (t, sigma, x tile indices from c0)
COVER = {'vc': [(0, 0, 0)], 't4': [(0, 0, 0), (1, 0, 0)], 's3': [(0, 0, 0), (0, 1, 0)], 'x3': [(0, 0, 0), (0, 0, 1)],
         'sx3': [(0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)], 't4sx3': [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]}


def tile(a, b, c):
    return 'd0%d' % (4 * a + 2 * b + c)


def floats(site, mu):
    tag = VCTAG.get(site)
    if tag is None or tag not in FL:
        return None
    fl = FL[tag]
    key = '1' if mu == 1.0 else ('%g' % mu)
    out = {}
    for q in ('Gmax', 'Gw'):
        v5 = fl.get('%s|v5_%s' % (key, q)); v4 = fl.get('%s|v4_%s' % (key, q))
        if v5 is None:
            return None
        out[q] = [v5[k] if (v5[k] is not None and k < 4) else (v4[k] if v4 and k < len(v4) else None) for k in range(5)]
    return out


def fmt(v):
    return '%.4g' % v


for path in sys.argv[1:]:
    d = json.load(open(path))
    site, mu, kmax = d['site'], d['mu'], d['kmax']
    print('=' * 100)
    print('%s  site %s  mu %g  kmax %d  deep %s  s2batch %s' % (path.split('/')[-1], site, mu, kmax, d.get('deep'), d.get('s2batch')))
    fl = floats(site, mu)
    runs = d['runs']
    for mode, R in runs.items():
        rows = R['rows']
        for b in R['batches']:
            tm = b['timing']
            print('  [%s] batch %s: %.0f CPU-s %.0f s wall; irho picks %s' % (mode, ','.join(b['labels']), b['cpu'], b['wall'],
                                                                          {s: v.get('irho_rinv4_cells') for s, v in tm.items() if isinstance(v, dict) and 'irho_rinv4_cells' in v} or None))
        for lb, r in rows.items():
            if 'fail' in r:
                print('  [%s] %-6s FAILED %s' % (mode, lb, r['fail'])); continue
            print('  [%s] %-6s Gmax %s | Gw %s' % (mode, lb, ' '.join(fmt(x) for x in r['Gmax']), ' '.join(fmt(x) for x in r['Gw'])))
        th = rows.get('thin')
        if th and 'Gmax' in th:
            print('  [%s] ratio to thin (Gmax; Gw):' % mode)
            for lb, r in rows.items():
                if lb == 'thin' or 'Gmax' not in r:
                    continue
                print('      %-6s %s ; %s' % (lb, ' '.join('%.3f' % (r['Gmax'][k] / th['Gmax'][k]) for k in range(kmax + 1)),
                                            ' '.join('%.3f' % (r['Gw'][k] / th['Gw'][k]) for k in range(kmax + 1))))
        if all(tile(*t) in rows and 'Gmax' in rows[tile(*t)] for t in COVER['t4sx3']):
            print('  [%s] wide cell / max of the default tiles it covers (Gmax; Gw):' % mode)
            for lb in ('vc', 't4', 's3', 'x3', 'sx3', 't4sx3'):
                if lb not in rows or 'Gmax' not in rows[lb]:
                    continue
                tl = [rows[tile(*t)] for t in COVER[lb]]
                gm = [max(t['Gmax'][k] for t in tl) for k in range(kmax + 1)]
                gw = [max(t['Gw'][k] for t in tl) for k in range(kmax + 1)]
                print('      %-6s %s ; %s' % (lb, ' '.join('%.3f' % (rows[lb]['Gmax'][k] / gm[k]) for k in range(kmax + 1)),
                                            ' '.join('%.3f' % (rows[lb]['Gw'][k] / gw[k]) for k in range(kmax + 1))))
        if fl:
            print('  [%s] cell / gres5 float at the vc nodes (Gmax; Gw) [must be >= 1 for every cell containing the vc]:' % mode)
            for lb, r in rows.items():
                if lb == 'thin' or 'Gmax' not in r or (lb.startswith('d0') and lb != 'd00'):
                    continue
                print('      %-6s %s ; %s' % (lb, ' '.join('%.3f' % (r['Gmax'][k] / fl['Gmax'][k]) for k in range(kmax + 1) if fl['Gmax'][k]),
                                            ' '.join('%.3f' % (r['Gw'][k] / fl['Gw'][k]) for k in range(kmax + 1) if fl['Gw'][k])))
    if 'r4' in runs:
        base = runs['r4']['rows']
        for mode in runs:
            if mode == 'r4':
                continue
            print('  %s / r4 on the same cell (Gmax; Gw):' % mode)
            for lb, r in runs[mode]['rows'].items():
                if lb in base and 'Gmax' in base[lb] and 'Gmax' in r:
                    print('      %-6s %s ; %s' % (lb, ' '.join('%.4f' % (r['Gmax'][k] / base[lb]['Gmax'][k]) for k in range(kmax + 1)),
                                                ' '.join('%.4f' % (r['Gw'][k] / base[lb]['Gw'][k]) for k in range(kmax + 1))))
                elif lb in base and 'fail' in base[lb]:
                    print('      %-6s r4 failed (%s)' % (lb, base[lb]['fail'][:60]))
