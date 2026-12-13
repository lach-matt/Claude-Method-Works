"""Decay rates of the printed stand-in coefficients per element, field and direction (computed): geometric fit of the
running-maximum envelope between A/10 and 100 x the quantum (the stand-in's floor).  Compare S-APP's rates (2 x 2 on
D_A, rates_*_2_2_-2.json).  usage: rates_napp.py case"""
import sys, json, numpy as np
import rep
case = sys.argv[1]
meta = json.load(open('prov2_%s.json' % case)); p = meta['p']; Z = dict(np.load('prov2_%s.npz' % case))
L = rep.layout(case)
def rate(env, lo, hi):
    k = np.arange(len(env)); e = np.maximum.accumulate(env[::-1])[::-1]
    sel = (e < hi) & (e > lo)
    if sel.sum() < 3:
        return float('nan')
    return float(np.exp(-np.polyfit(k[sel], np.log(e[sel]), 1)[0]))
out = []
for i in range(len(L['xi'])):
    for j in range(len(L['v'])):
        row = {}
        for k in rep.FIELDS:
            c = np.abs(Z['%d_%d_%s' % (i, j, k)].astype(float)) * 10.0 ** -p
            A = c.max(); lo = 100 * 10.0 ** -p
            row[k] = dict(A=A, rho=[rate(c.max(axis=(1, 2)), lo, A / 10), rate(c.max(axis=(0, 2)), lo, A / 10), rate(c.max(axis=(0, 1)), lo, A / 10)])
        m, h = L['xi'][i]
        out.append(dict(el=[i + 1, j + 1], u=[rep.u_of_xi(float(m - h)), rep.u_of_xi(float(m + h))], fields=row))
        print('%s element (%d,%d) u [%.2f, %.2f]: ' % (case, i + 1, j + 1, out[-1]['u'][0], out[-1]['u'][1]) +
              ' | '.join('%s A %.0e rho %.1f %.1f %.2f' % (k, row[k]['A'], *row[k]['rho']) for k in rep.FIELDS))
json.dump(out, open('rates_napp_%s.json' % case, 'w'), indent=1)
