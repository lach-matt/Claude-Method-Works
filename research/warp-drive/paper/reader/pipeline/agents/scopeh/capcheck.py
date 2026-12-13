# SCOPE-H: each record's s1 at its optimum against RIG-S2's proved cap min(th1 S1(c(-10)), th2 S2(c_*), c_* kap/2, s_flat),
# in rationals, with the record's own th1, th2, sb taken as exact dyadics (notes/reports/RIG-S2.md:87-88).
import json, glob
from fractions import Fraction as F
k = F(1, 100); c10 = (1 - F(1, 100)) / 2
S1 = 2 * c10 * k / (c10 ** 2 + k ** 2)
CS = {'-2.0': F(3, 8), '-1.1': F(21, 242)}
for f in sorted(glob.glob('base/levelV_*.json')) + sorted(glob.glob('levelV_*.json')):
    if 'nw0' in f: continue
    nm = f.split('levelV_')[1][:-5]; u = nm.split('_')[2]
    v = json.load(open(f))['%.2f' % float(u)]['rule']['1|-']
    cs = CS[u]; S2 = 2 * k * cs / (1 + k ** 2 * cs ** 2)
    terms = {'th1': F(v[6]) * S1, 'th2': F(v[7]) * S2, 'ck/2': cs * k / 2, 'sb': F(v[9])}
    cap = min(terms.values()); by = min(terms, key=terms.get); s1 = F(v[13]); r = float((s1 - cap) / cap)
    print('%-28s s1 %.10e cap %.10e (%s) %s' % (nm, float(s1), float(cap), by,
          ('OVER %.3e' % r) if s1 > cap else ('ok %.2e below' % (-r) if r < -1e-12 else 'AT cap (%.1e)' % r)))
