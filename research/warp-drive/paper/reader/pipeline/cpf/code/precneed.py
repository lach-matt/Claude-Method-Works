"""per quantity, the half-width 2^-k at which enc / max27 - 1 meets a budget, by log-linear interpolation in k between the
measured levels 8, 10, 12 (FLOAT); worst over the four tightest cells"""
import sys, json, math, re
B = [float(b) for b in sys.argv[1].split(',')]
D = {}
for fn in sys.argv[2:]:
    d = json.loads([l for l in open(fn) if l.startswith('{')][0])
    ks = d['ks']
    for q in d['rows'][str(ks[0])]['q']:
        lower = q.startswith(('Eo', 'Ei', 'T_lo'))
        ov = []
        for k in ks:
            e, f = d['rows'][str(k)]['q'][q]
            ov.append(max(1e-9, (1 - e / f) if lower else (e / f - 1)))
        name = re.sub(r'_[12][AS]$', '', q)
        D.setdefault(name, []).append((d['case'], ks, ov))
def need(ks, ov, b):
    if ov[0] <= b: return ks[0]
    for i in range(len(ks) - 1):
        if ov[i + 1] <= b:
            l0, l1 = math.log(ov[i]), math.log(ov[i + 1])
            return ks[i] + (ks[i + 1] - ks[i]) * (l0 - math.log(b)) / (l0 - l1)
    return float('inf')
print('%-9s ' % 'quantity' + ' '.join('k(%.3g%%)' % (100 * b) for b in B) + '   worst case   overestimate at k = 8 / 10 / 12 (worst, %)')
for name, rows in D.items():
    ns = [max(need(ks, ov, b) for (c, ks, ov) in rows) for b in B]
    worst = max(rows, key=lambda r: need(r[1], r[2], B[0]))
    w = [max(r[2][i] for r in rows) for i in range(3)]
    print('%-9s ' % name + ' '.join('%7.2f' % n for n in ns) + '   %-4s        ' % worst[0] + ' / '.join('%.3f' % (100 * x) for x in w))
