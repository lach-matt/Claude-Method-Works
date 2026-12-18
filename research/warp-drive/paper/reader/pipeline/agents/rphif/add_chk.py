"""R-PHI-F: the addendum's tables recomputed from PHI-F's raw JSONs and logs, independently of addendum.py."""
import json, glob, os, re, math, statistics as st
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
O = S + '/phif/out/'
COV = {'t4': ['d00', 'd04'], 's3': ['d00', 'd02'], 'x3': ['d00', 'd01'], 'sx3': ['d00', 'd01', 'd02', 'd03'],
       't4sx3': ['d0%d' % n for n in range(8)]}
def rusage(name):
    t = open(O + name + '.log').read()
    m = re.findall(r'RUSAGE cpu ([\d.]+) s wall ([\d.]+) s maxrss (\d+) MB', t); e = re.findall(r'EXIT (\d+)', t)
    return (float(m[-1][0]), int(m[-1][2])) if m else None, (e[-1] if e else None)
def lab(d): return 'seed %d %s(%d,%d)' % (d['seed'], d['lay'], d['i'], d['j'])
def sideblk(t): return [v for k, v in t.items() if k.startswith('side') and isinstance(v, dict)][0]
print('== mu = 1 ordinary sites (k3), Gmax ; Gw')
rows = []; allrat = []; nbatches = []; picks = 0; ncell = 0
for f in sorted(glob.glob(O + 't1_e*.json')):
    d = json.load(open(f)); R4 = d['runs']['r4']; MN = d['runs']['min']; r4, mn = R4['rows'], MN['rows']
    assert len(R4['batches']) == 1 and len(MN['batches']) == 1, f
    K = 3; L = lab(d)
    rr = {}
    for t in ('d00', 'd04'):
        rr['mr_' + t] = tuple(mn[t][q][K] / r4[t][q][K] for q in ('Gmax', 'Gw'))
        for k in range(4):
            for q in ('Gmax', 'Gw'):
                allrat.append((mn[t][q][k] / r4[t][q][k], L, t, k, q))
    for w, cov in COV.items():
        rr['loss_' + w] = tuple(mn[w][q][K] / max(mn[c][q][K] for c in cov) for q in ('Gmax', 'Gw'))
    pk = sideblk(MN['batches'][0]['timing'])['irho_pick']; picks += sum(pk); ncell += len(pk)
    ru, ex = rusage(os.path.basename(f)[:-5])
    cpu = (R4['batches'][0]['cpu'], MN['batches'][0]['cpu'])
    nbatches += [(d['lay'], 2, cpu[0]), (d['lay'], 13, cpu[1])]
    rows.append((L, rr, d['c0'], '%d/%d' % (sum(pk), len(pk)), cpu, ru, ex))
    print('%-16s c0 (%.3f, %.3f, %.3f) | %s | picks %s | CPU %.0f / %.0f | job %s EXIT %s' % (
        L, *d['c0'], ' | '.join('%s %.3f ; %.3f' % (k, *v) for k, v in rr.items()), '%d/%d' % (sum(pk), len(pk)),
        cpu[0], cpu[1], ru, ex))
print('-- over the 18 sites: min / median / max (where)')
for col in rows[0][1]:
    out = []
    for qi in (0, 1):
        v = [(r[1][col][qi], r[0]) for r in rows]
        vs = sorted(x for x, _ in v); mx = max(v)
        out.append('%.3f / %.3f / %.3f (%s)' % (vs[0], st.median(vs), mx[0], mx[1]))
    print('  %-10s %s | %s' % (col, *out))
mx = max(allrat); print('-- min/r4 over %d values: max %.6f at %s; count > 1: %d; count == 1: %d' % (
    len(allrat), mx[0], mx[1:], sum(1 for a in allrat if a[0] > 1), sum(1 for a in allrat if a[0] == 1)))
print('-- R^-1 picks at mu 1: %d of %d' % (picks, ncell))
print('-- CPU r4 (2 cells) %.1f-%.1f, min (13) %.1f-%.1f; job VmHWM %d-%d MB' % (
    min(r[4][0] for r in rows), max(r[4][0] for r in rows), min(r[4][1] for r in rows), max(r[4][1] for r in rows),
    min(r[5][1] for r in rows), max(r[5][1] for r in rows)))
s3 = sorted(((r[1]['loss_s3'][0], r[0]) for r in rows)); x3 = sorted(r[1]['loss_x3'][0] for r in rows)
print('-- s3 Gmax sorted:', ', '.join('%.3f %s' % x for x in s3[-4:]), '| first 15 range %.3f-%.3f' % (s3[0][0], s3[14][0]))
print('-- x3 Gmax range %.3f-%.3f' % (x3[0], x3[-1]))
t4g = sorted(r[1]['loss_t4'][0] for r in rows); print('-- t4 Gmax sorted', ' '.join('%.3f' % x for x in t4g))
# per-layout fits
print('== fits per layout (CPU-s per batch of n), least squares')
FIT = {}
for lay in ('A', 'S1', 'S2'):
    pts = [(n, c) for l, n, c in nbatches if l == lay]
    xm = sum(n for n, _ in pts) / len(pts); ym = sum(c for _, c in pts) / len(pts)
    b = sum((n - xm) * (c - ym) for n, c in pts) / sum((n - xm) ** 2 for n, _ in pts); a = ym - b * xm
    FIT[lay] = (a, b); print('  %s %d batches: %.2f + %.3f n' % (lay, len(pts), a, b))
C3 = json.load(open(S + '/rphif/out/A0_counts3.json'))
for w in ('d0', 't4'):
    for bs in (12, 15):
        tot = sum(FIT[l][0] * C3[w][l]['b%d' % bs] + FIT[l][1] * C3[w][l]['cells'] for l in FIT) / 3600
        print('  mu=1 %s batch %d: %.1f CPU-h' % (w, bs, tot))
print('  S2 fit at n = 15: %.1f' % (FIT['S2'][0] + 15 * FIT['S2'][1]))
print('== case-mu ordinary sites (k4), Gmax ; Gw')
rate = {}
for f in sorted(glob.glob(O + 'c_e*.json')):
    d = json.load(open(f)); MN = d['runs']['min']; mn = MN['rows']; K = 4; L = lab(d)
    assert len(MN['batches']) == 1
    ls = {w: tuple(mn[w][q][K] / max(mn[c][q][K] for c in cov) for q in ('Gmax', 'Gw')) for w, cov in COV.items() if w in mn}
    byk = [mn['t4']['Gmax'][k] / max(mn['d00']['Gmax'][k], mn['d04']['Gmax'][k]) for k in range(1, 5)]
    pk = sideblk(MN['batches'][0]['timing'])['irho_pick']; cpu = MN['batches'][0]['cpu']; n = len(MN['batches'][0]['labels'])
    ru, ex = rusage(os.path.basename(f)[:-5])
    rate.setdefault(d['lay'], []).append(cpu / n)
    print('%-16s mu %g | %s | t4 by k %s | picks %d/%d | CPU %.1f (%.2f per cell) | job %s EXIT %s' % (
        L, d['mu'], ' | '.join('%s %.3f ; %.3f' % (w, *v) for w, v in ls.items()), ' / '.join('%.3f' % x for x in byk),
        sum(pk), len(pk), cpu, cpu / n, ru, ex))
hi = {l: max(v) for l, v in rate.items()}
for w in ('d0', 't4'):
    print('  case mu %s at the highest per-cell rate per layout: %.1f CPU-h' % (
        w, sum(hi[l] * C3[w][l]['cells'] for l in hi) / 3600))
print('== fast / full on the 2^-4 cells (r4, case mu)')
for s in ('u1', 'u2', 'b2'):
    fa = json.load(open(O + 't1_%s_case_r.json' % s))['runs']['r4']; fu = json.load(open(O + 'full_t4_%s.json' % s))
    fr = fu['runs']['r4']; a, b = fa['rows']['t4'], fr['rows']['t4']
    print('  %s fast batch %s s2batch %s deep %s | full batch %s s2batch %s deep %s' % (
        s, fa['batches'][0]['labels'], json.load(open(O + 't1_%s_case_r.json' % s))['s2batch'],
        json.load(open(O + 't1_%s_case_r.json' % s))['deep'], fr['batches'][0]['labels'], fu['s2batch'], fu['deep']))
    for q in ('Gmax', 'Gw'):
        rat = [x / y for x, y in zip(a[q], b[q])]
        print('    %s %s | bitwise %s | ulps %s' % (q, ' / '.join('%.6f' % r for r in rat), [x == y for x, y in zip(a[q], b[q])],
              [round((x - y) / math.ulp(y)) for x, y in zip(a[q], b[q])]))
    t = sideblk(fr['batches'][0]['timing']); ru, ex = rusage('full_t4_%s' % s)
    print('    full cell CPU %.1f, stage1 W %.1f, job %s EXIT %s' % (fr['batches'][0]['cpu'], t['cpu_stage1_W'], ru, ex))
