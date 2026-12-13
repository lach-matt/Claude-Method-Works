"""PHI-F addendum: tables from the ordinary sites (t1_e*, c_e*) and fast/full on the 2^-4 cells (full_t4_*).
Floats from the JSON files; nothing is recomputed.  usage: addendum.py  (paths fixed below)
Prints Markdown: (A) every place where min > r4 (any tile both ran, any k, either number) and every place where
fast < full or fast > full; (B) the mu = 1 ordinary-site table and summary; (C) the case-mu ordinary sites; (D) fast/full
on t4; (E) per-layout costs."""
import json, glob, os, math, statistics as st, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
O = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/phif/out/'
COVER = {'t4': [(0, 0, 0), (1, 0, 0)], 's3': [(0, 0, 0), (0, 1, 0)], 'x3': [(0, 0, 0), (0, 0, 1)],
         'sx3': [(0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)], 't4sx3': [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]}
tile = lambda a, b, c: 'd0%d' % (4 * a + 2 * b + c)
ok = lambda r: r is not None and 'Gmax' in r
el = lambda d: 'seed %d %s(%d,%d)' % (d['seed'], d['lay'], d['i'], d['j'])
TOL = 1e-12


def load(pat):
    out = []
    for p in sorted(glob.glob(O + pat)):
        d = json.load(open(p))
        log = p.replace('.json', '.log')
        if not (os.path.exists(log) and 'EXIT 0' in open(log).read()):
            continue                     # unfinished
        d['_name'] = os.path.basename(p).replace('.json', ''); out.append(d)
    return out


E = load('t1_e*.json'); C = load('c_e*.json')
FT = {s: (load('full_t4_%s.json' % s) or [None])[0] for s in ('u1', 'u2', 'b2')}

# (A) min against r4, everywhere both ran
viol, mx, rnd, npair = [], (0.0, None), [], [0]
for d in E:
    K = d['kmax']; mn = d['runs']['min']['rows']; r4 = d['runs']['r4']['rows']
    for t in r4:
        if ok(mn.get(t)) and ok(r4[t]):
            for k in range(K + 1):
                for q in ('Gmax', 'Gw'):
                    x = mn[t][q][k] / r4[t][q][k]
                    if k >= 1 and x > mx[0]:
                        mx = (x, '%s %s k%d %s' % (el(d), t, k, q))
                    if x > 1 + TOL:
                        viol.append('%s %s k%d %s: min/r4 = %.6f' % (el(d), t, k, q, x))
                    elif x > 1:
                        rnd.append(x - 1)
                    npair[0] += 1
print('## (A) checks')
print('min > r4 at %d (tile, k, number) of the ordinary sites (%d sites); largest min/r4 over k >= 1: %.6f at %s' % (
    len(viol), len(E), mx[0], mx[1]))
for v in viol:
    print('  ' + v)
print('values compared (tile, k, number, k0 included): %d; above 1 within rounding: %d (largest excess %.2e)' % (
    npair[0], len(rnd), max(rnd) if rnd else 0.0))


def t1(path, lab, mode='r4'):
    if not os.path.exists(path):
        return None
    r = json.load(open(path))['runs'][mode]['rows'].get(lab)
    return r if ok(r) else None


FF = []
for s in ('u1', 'u2', 'b2'):
    fu = t1(O + 'full_t4_%s.json' % s, 't4') if FT[s] else None
    fa = t1(O + 't1_%s_case_r.json' % s, 't4')
    if fu and fa:
        gm = [fa['Gmax'][k] / fu['Gmax'][k] for k in range(5)]; gw = [fa['Gw'][k] / fu['Gw'][k] for k in range(5)]
        FF.append((s, gm, gw))
        for k in range(5):
            for q, g in (('Gmax', gm), ('Gw', gw)):
                if g[k] < 1 - TOL:
                    print('  fast < full: %s t4 k%d %s %.9f' % (s, k, q, g[k]))
print('fast/full on t4: %d of 3 sites run; smallest %.9f, largest %.6f' % (
    len(FF), min([min(min(a), min(b)) for _, a, b in FF] or [float('nan')]), max([max(max(a), max(b)) for _, a, b in FF] or [float('nan')])))

# (B) mu = 1 ordinary sites
print('\n## (B) ordinary sites, mu = 1, k3 (min/r4 on d00, d04; wide / max of covered tiles under min), Gmax ; Gw')
hdr = ['element', 'c₀ (t, σ, x)', 'min/r4 d00', 'min/r4 d04'] + ['loss ' + w for w in COVER] + ['R⁻¹ picks', 'CPU-s (r4 2 / min 13)', 'VmHWM']
print('| ' + ' | '.join(hdr) + ' |'); print('|' + '---|' * len(hdr))
agg = {}
for d in E:
    K = d['kmax']; mn = d['runs']['min']['rows']; r4 = d['runs']['r4']['rows']
    c = [el(d), '(%.3f, %.3f, %.3f)' % tuple(d['c0'])]
    for t in ('d00', 'd04'):
        a, b = mn[t]['Gmax'][K] / r4[t]['Gmax'][K], mn[t]['Gw'][K] / r4[t]['Gw'][K]
        c.append('%.3f ; %.3f' % (a, b)); agg.setdefault('min/r4 ' + t, []).append((a, b, el(d)))
    for w, cov in COVER.items():
        if ok(mn.get(w)) and all(ok(mn.get(tile(*t))) for t in cov):
            a = mn[w]['Gmax'][K] / max(mn[tile(*t)]['Gmax'][K] for t in cov)
            b = mn[w]['Gw'][K] / max(mn[tile(*t)]['Gw'][K] for t in cov)
            c.append('%.3f ; %.3f' % (a, b)); agg.setdefault('loss ' + w, []).append((a, b, el(d)))
        else:
            c.append('')
    bt = d['runs']['min']['batches'][0]
    c.append('%d/%d' % (sum(v.get('irho_rinv4_cells', 0) for v in bt['timing'].values() if isinstance(v, dict)), len(bt['labels'])))
    c.append('%.0f / %.0f' % (d['runs']['r4']['batches'][0]['cpu'], bt['cpu']))
    lg = open(O + d['_name'] + '.log').read(); i = lg.find('maxrss'); c.append(lg[i + 7:].split(' MB')[0] + ' MB' if i >= 0 else '')
    print('| ' + ' | '.join(c) + ' |')
print('\n| column | sites | Gmax min / median / max (where) | Gw min / median / max (where) |'); print('|---|---|---|---|')
for key, v in agg.items():
    a = [x[0] for x in v]; b = [x[1] for x in v]
    print('| %s | %d | %.3f / %.3f / %.3f (%s) | %.3f / %.3f / %.3f (%s) |' % (
        key, len(v), min(a), st.median(a), max(a), v[a.index(max(a))][2], min(b), st.median(b), max(b), v[b.index(max(b))][2]))

# (C) case-mu ordinary sites
print('\n## (C) ordinary sites, case mu, k4, min (wide / max of covered tiles), Gmax ; Gw; k1..k4 in brackets for t4')
hdr = ['element', 'μ', 'loss t4', 'loss s3', 'loss x3', 't4 by k (Gmax)', 'R⁻¹ picks', 'CPU-s (7 cells)', 'VmHWM']
print('| ' + ' | '.join(hdr) + ' |'); print('|' + '---|' * len(hdr))
for d in C:
    K = d['kmax']; mn = d['runs']['min']['rows']; c = [el(d), '%g' % d['mu']]
    for w in ('t4', 's3', 'x3'):
        cov = COVER[w]
        a = mn[w]['Gmax'][K] / max(mn[tile(*t)]['Gmax'][K] for t in cov); b = mn[w]['Gw'][K] / max(mn[tile(*t)]['Gw'][K] for t in cov)
        c.append('%.3f ; %.3f' % (a, b))
    c.append(' / '.join('%.3f' % (mn['t4']['Gmax'][k] / max(mn[tile(*t)]['Gmax'][k] for t in COVER['t4'])) for k in range(1, K + 1)))
    bt = d['runs']['min']['batches'][0]
    c.append('%d/%d' % (sum(v.get('irho_rinv4_cells', 0) for v in bt['timing'].values() if isinstance(v, dict)), len(bt['labels'])))
    c.append('%.0f' % bt['cpu'])
    lg = open(O + d['_name'] + '.log').read(); i = lg.find('maxrss'); c.append(lg[i + 7:].split(' MB')[0] + ' MB' if i >= 0 else '')
    print('| ' + ' | '.join(c) + ' |')

# (D) fast/full on t4
print('\n## (D) fast / full on the 2^-4 cells (r4, case mu, k0..k4)')
for s, gm, gw in FF:
    print('| %s t4 | %s | %s |' % (s, ' / '.join('%.6f' % x for x in gm), ' / '.join('%.6f' % x for x in gw)))
for s in ('u1', 'u2', 'b2'):
    if FT[s]:
        for b in FT[s]['runs']['r4']['batches']:
            lg = open(O + 'full_t4_%s.log' % s).read(); i = lg.find('maxrss')
            print('full_t4_%s: %d cell(s) %.1f CPU-s, %s; timing %s' % (s, len(b['labels']), b['cpu'], lg[i:].split('\n')[0],
                  {k: round(v, 1) for k, v in b['timing'].get('sideA', b['timing'].get('sideB', {})).items() if isinstance(v, float) and k.startswith('cpu')}))

# (E) costs per layout
import phic as PH
from cost import W, ELEM
print('\n## (E) costs per layout')
fits = {}
for lay in ('A', 'S1', 'S2'):
    xs, ys = [], []
    for d in E:
        if d['lay'] == lay:
            for m in d['runs']:
                for b in d['runs'][m]['batches']:
                    xs.append(len(b['labels'])); ys.append(b['cpu'])
    if len(set(xs)) >= 2:
        n = len(xs); mx_, my = sum(xs) / n, sum(ys) / n
        b_ = sum((x - mx_) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx_) ** 2 for x in xs); a_ = my - b_ * mx_
        fits[lay] = (a_, b_)
        print('mu = 1 %s: %d batches, fit %.1f + %.2f n CPU-s' % (lay, n, a_, b_))
case = {}
for lay in ('A', 'S1', 'S2'):
    v = [d['runs']['min']['batches'][0]['cpu'] / len(d['runs']['min']['batches'][0]['labels']) for d in C if d['lay'] == lay]
    if v:
        case[lay] = max(v); print('case mu %s: per cell at 7 cells %s (max %.1f)' % (lay, ', '.join('%.1f' % x for x in v), max(v)))
for name, w in W.items():
    cnt = {}
    for seed, els in ELEM.items():
        for (lay, i, j) in els:
            g = PH.element_grid(lay, i, j, *w); cnt.setdefault(lay, []).append(g[0] * g[1] * 2 * g[2])
    out = []
    if len(fits) == 3:
        for B in (12, 15):
            cpu = sum(math.ceil(c / 2 / B) * 2 * fits[l][0] + c * fits[l][1] for l in cnt for c in cnt[l])
            out.append('mu=1 batch %d: %.0f CPU-h' % (B, cpu / 3600))
    if len(case) == 3:
        cpu = sum(c * case[l] for l in cnt for c in cnt[l]); out.append('case mu at the 7-cell rate (an upper bound for batches >= 7): %.0f CPU-h' % (cpu / 3600))
    print('%-26s %s' % (name, '; '.join(out)))
