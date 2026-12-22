"""summarise precv JSON logs: per quantity, enc/max27 - 1 (upper) or 1 - enc/min27 (lower) per k, in %"""
import sys, json
for fn in sys.argv[1:]:
    line = [l for l in open(fn) if l.startswith('{')][0]
    d = json.loads(line)
    ks = [str(k) for k in d['ks']]
    print('== %s centre %s' % (d['case'], d['centre']), ' cpu(enc) ' + ' '.join('%.1f' % d['rows'][k]['cpu_enclosure'] for k in ks))
    for q in d['rows'][ks[0]]['q']:
        lower = q.startswith(('Eo', 'Ei', 'T_lo'))
        vals = []
        for k in ks:
            e, f = d['rows'][k]['q'][q]
            vals.append(100 * ((1 - e / f) if lower else (e / f - 1)))
        print('%-10s %s  (float %.5g)' % (q, ' '.join('%9.4f' % v for v in vals), d['rows'][ks[-1]]['q'][q][1]))
