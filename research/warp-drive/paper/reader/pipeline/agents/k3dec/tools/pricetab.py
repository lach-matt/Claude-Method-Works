#!/usr/bin/env python3
"""K3-DEC: the price table of section 5 from the evaluator's levelV JSONs (levelM_pf7c.py, R-PREFLIGHT's RC7cr setting).
For each scenario: at the rule row, the best rho_t at f >= -21.20 / -21.25 / -21.30 and the front's largest rho_t, print
f, rho_t, theta, split, x, s1, the K3 the evaluator used at that row's theta (k3floor), the change against the first file,
and the margin of the binding element  m = rho_t - log10(2 G^rho_bind) - log10(1.2e-24)  with p1A's G^rho_21 <= 100.323
(PROVED about p1A's background; (2,1) binds among the three elements read: (1,1) 10.5557, (1,2) 5.59207), then m minus
the S_F loss bracket 0.52 (R-SCOPE-P, face sum) and 0.86 (R-SCOPE-W M1, WP-PROV's H run), both FLOAT and partial.
Printed values follow R-PREFLIGHT's convention (JSON log10 minus 1).  Writes price.json in the cwd.
usage: pricetab.py NAME=levelV.json [...]   (the first is the reference)"""
import json, sys, math
FLOORS = [('same-floor', -21.20), ('floor-0.05', -21.25), ('floor-0.10', -21.30)]
B3 = math.log10(1.2e-24)
G = {'11': 10.5557, '12': 5.59207, '21': 100.323}
GB = max(G.values()); BIND = max(G, key=G.get); FAC = math.log10(2 * GB)
SF = (0.52, 0.86)
def load(fn):
    e = json.load(open(fn))['-2.00']
    r = e['rule']['1|-']
    kf = e['pflt'].get('k3floor') or {}
    def k3(th):
        for k, v in kf.items():
            if abs(float(k.split('|')[0]) - th) < 1e-9: return v['floor']
        return None
    rows = {'rule': dict(f=r[0] - 1, rho=r[2] - 1, th=r[5], spl=r[11], x=r[21], s1=r[13])}
    fr = [dict(f=q[0] - 1, rho=q[1] - 1, th=q[2], spl=q[5], x=q[6], s1=q[7]) for q in e['pfront']]
    for nm, fl in FLOORS:
        c = [q for q in fr if q['f'] >= fl - 1e-12]
        rows[nm] = max(c, key=lambda q: q['rho']) if c else None
    rows['front_max'] = max(fr, key=lambda q: q['rho']) if fr else None
    for q in rows.values():
        if q: q['K3'] = k3(q['th'])
    return rows
res = {}
for a in sys.argv[1:]:
    nm, fn = a.split('=', 1); res[nm] = load(fn)
ref = list(res)[0]
print('binding element (%s) log10(2 G^rho) = %.4f; B3 %.4f' % (BIND, FAC, B3))
out = {}
for key in ['rule'] + [f[0] for f in FLOORS] + ['front_max']:
    print('== %s' % key)
    for nm, rows in res.items():
        q = rows[key]
        if q is None:
            print('   %-6s none' % nm); continue
        m = q['rho'] - FAC - B3
        d = (q['rho'] - res[ref][key]['rho'], q['f'] - res[ref][key]['f']) if res[ref][key] else (float('nan'),) * 2
        print('   %-6s f %.5f rho %.5f  th %-6g spl %-4g x %-6.4g s1 %.4g K3 %s | d rho %+.3f d f %+.4f | margin %.2f; after S_F %.2f to %.2f' % (
            nm, q['f'], q['rho'], q['th'], q['spl'], q['x'], q['s1'], '%.1f' % q['K3'] if q['K3'] else '-', d[0], d[1], m, m - SF[0], m - SF[1]))
        out.setdefault(key, {})[nm] = dict(q, margin=m, margin_sf=[m - SF[0], m - SF[1]], d_rho=d[0], d_f=d[1])
json.dump(dict(binding=BIND, fac=FAC, B3=B3, rows=out), open('price.json', 'w'), indent=1)
