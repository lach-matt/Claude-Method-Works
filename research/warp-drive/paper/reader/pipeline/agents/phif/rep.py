"""PHI-F: the report's tables from t1w outputs (floats from the JSON files; nothing is recomputed).
usage: rep.py OUT.json ...   (each file one site; ordinary sites e:... and the special ones u1, u2, b2)
Prints, per file: (1) rinv4 / r4 and min / r4 on the cells both modes ran (vc, the d0 tiles, t4, ...), at k = kmax
and the worst (largest) over k >= 1; (2) the loss of each wide cell, wide / max of the d0 tiles it covers, per k, for
every mode that ran the tiles; (3) min's picks; (4) for the special sites, the smallest ratio cell / gres5 float over
the cells containing the validation cell and every k (must be >= 1)."""
import sys, json, glob, ast

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
FL = {}
for f in sorted(glob.glob(S + '/phic/out/val_s*.json')):
    for e in json.load(open(f)):
        FL[e['tag']] = e['float'] if isinstance(e['float'], dict) else ast.literal_eval(e['float'].replace('-inf', 'None'))
VCTAG = {'u1': 'v1_S121_0', 'u2': 'v2_S210_0', 'b2': 'v2_S201_2'}
COVER = {'t4': [(0, 0, 0), (1, 0, 0)], 's3': [(0, 0, 0), (0, 1, 0)], 'x3': [(0, 0, 0), (0, 0, 1)],
         'sx3': [(0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)], 't4sx3': [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]}
tile = lambda a, b, c: 'd0%d' % (4 * a + 2 * b + c)
INVC = ('vc', 'd00', 't4', 's3', 'x3', 'sx3', 't4sx3')      # the cells that contain the validation cell (a corner cube)


def floats(site, mu):
    tag = VCTAG.get(site)
    if tag is None or tag not in FL:
        return None
    fl = FL[tag]; key = '1' if mu == 1.0 else ('%g' % mu); out = {}
    for q in ('Gmax', 'Gw'):
        v5 = fl.get('%s|v5_%s' % (key, q)); v4 = fl.get('%s|v4_%s' % (key, q))
        if v5 is None:
            return None
        out[q] = [v5[k] if (v5[k] is not None and k < 4) else (v4[k] if v4 and k < len(v4) else None) for k in range(5)]
    return out


ALL = {}
for path in sys.argv[1:]:
    d = json.load(open(path)); site, mu, K = d['site'], d['mu'], d['kmax']; R = d['runs']
    name = path.split('/')[-1].replace('.json', '').replace('t1_', '')
    print('### %s (site %s, mu %g, k <= %d)' % (name, site, mu, K))
    rows = {m: R[m]['rows'] for m in R}
    ok = lambda r: r is not None and 'Gmax' in r
    # (1) the rho^-1 forms
    if 'r4' in rows:
        for m in rows:
            if m == 'r4':
                continue
            for lb, r in rows[m].items():
                b = rows['r4'].get(lb)
                if ok(r) and ok(b):
                    gm = [r['Gmax'][k] / b['Gmax'][k] for k in range(K + 1)]; gw = [r['Gw'][k] / b['Gw'][k] for k in range(K + 1)]
                    print('  %s/r4 %-6s k%d %.4f ; %.4f   max over k>=1 %.4f ; %.4f' % (m, lb, K, gm[K], gw[K], max(gm[1:]), max(gw[1:])))
                    ALL.setdefault('ratio', []).append((name, m, lb, gm, gw))
    # (2) widening losses
    for m, rw in rows.items():
        if not all(ok(rw.get(tile(*t))) for t in COVER['t4sx3'][:1]):
            continue
        for w, cov in COVER.items():
            if ok(rw.get(w)) and all(ok(rw.get(tile(*t))) for t in cov):
                gm = [rw[w]['Gmax'][k] / max(rw[tile(*t)]['Gmax'][k] for t in cov) for k in range(K + 1)]
                gw = [rw[w]['Gw'][k] / max(rw[tile(*t)]['Gw'][k] for t in cov) for k in range(K + 1)]
                print('  loss[%s] %-6s Gmax %s ; Gw %s' % (m, w, ' '.join('%.3f' % x for x in gm), ' '.join('%.3f' % x for x in gw)))
                ALL.setdefault('loss', []).append((name, m, w, K, gm, gw))
    # (3) picks
    for m in R:
        for b in R[m]['batches']:
            pk = {s: v.get('irho_rinv4_cells') for s, v in b['timing'].items() if isinstance(v, dict) and 'irho_rinv4_cells' in v}
            if pk:
                print('  picks[%s] cells taking the R^-1 form: %s of %d' % (m, pk, len(b['labels'])))
    # (4) floats
    fl = floats(site, mu)
    if fl:
        for m, rw in rows.items():
            worst = (9e9, None)
            for lb in INVC:
                r = rw.get(lb)
                if not ok(r):
                    continue
                for k in range(K + 1):
                    for q in ('Gmax', 'Gw'):
                        if fl[q][k]:
                            x = r[q][k] / fl[q][k]
                            if x < worst[0]:
                                worst = (x, '%s k%d %s' % (lb, k, q))
            print('  floats[%s] smallest cell/float over the cells containing the vc: %.4f at %s' % (m, worst[0], worst[1]))
    # costs
    for m in R:
        for b in R[m]['batches']:
            print('  cost[%s] %d cells %.1f CPU-s' % (m, len(b['labels']), b['cpu']))
if 'loss' in ALL:
    print('### summary of losses (k = kmax): per wide cell, range over files, Gmax ; Gw')
    for w in COVER:
        for m in ('min', 'r4'):
            v = [(x[4][x[3]], x[5][x[3]], x[0]) for x in ALL['loss'] if x[2] == w and x[1] == m]
            if v:
                a = max(v, key=lambda t: t[0]); b = max(v, key=lambda t: t[1])
                print('  %-6s [%s] n=%d Gmax %.3f..%.3f (max %s) ; Gw %.3f..%.3f (max %s); median Gmax %.3f' % (
                    w, m, len(v), min(t[0] for t in v), a[0], a[2], min(t[1] for t in v), b[1], b[2], sorted(t[0] for t in v)[len(v) // 2]))
if 'ratio' in ALL:
    print('### summary of min/r4 and rinv4/r4 (k = kmax and worst over k >= 1)')
    for m in ('min', 'rinv4'):
        v = [x for x in ALL['ratio'] if x[1] == m]
        if v:
            print('  %s/r4: n=%d cells; largest over cells and k>=1: Gmax %.4f, Gw %.4f; smallest at kmax: Gmax %.4f, Gw %.4f' % (
                m, len(v), max(max(x[3][1:]) for x in v), max(max(x[4][1:]) for x in v), min(x[3][-1] for x in v), min(x[4][-1] for x in v)))
