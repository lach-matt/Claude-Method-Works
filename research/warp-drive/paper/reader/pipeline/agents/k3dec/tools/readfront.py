# K3-DEC: read the evaluator's levelV JSON (levelM_pf7c.py) of each scenario and print, in R-PREFLIGHT's convention
# (the JSON's log10 values minus 1, as R-PREFLIGHT's RC7cr table prints them):
#   the rule row (f, rho_t, theta, split, x, s1); the best rho_t on the front at f >= -21.20 (the same floor), -21.25
#   (floor -0.05) and -21.30 (floor -0.10), and the front's largest rho_t at any f;
#   the K3 floor used per theta (k3floor), and (2,1)'s margin rho_t - log10(2 G^rho_21) - log10(B3), with
#   log10(2 G^rho_21) = 2.187 (P-RES2's layout-A float, R-PREFLIGHT's tables) and 2.3024 (p1A's G^rho <= 100.323, PROVED
#   about p1A's background, chunks.log 01:58:50Z), B3 = 1.2e-24 (estimated, R-PREFLIGHT).
# usage: readfront.py NAME=levelV.json [NAME=levelV.json ...]   (the first is the reference for the differences)
import json, sys, math
FLOORS = [('same-floor', -21.20), ('floor-0.05', -21.25), ('floor-0.10', -21.30)]
B3 = math.log10(1.2e-24); FAC = [('P-RES2 2.187', 2.187), ('p1A 2.3024', math.log10(2 * 100.323))]
def load(fn):
    e = json.load(open(fn))['-2.00']
    r = e['rule']['1|-']
    rule = dict(f=r[0] - 1, rho=r[2] - 1, th=r[5], spl=r[11], x=r[21], s1=r[13])
    fr = [dict(f=q[0] - 1, rho=q[1] - 1, th=q[2], spl=q[5], x=q[6], s1=q[7]) for q in e['pfront']]
    out = dict(rule=rule, front_n=len(fr), k3floor=e['pflt'].get('k3floor'))
    for nm, fl in FLOORS:
        c = [q for q in fr if q['f'] >= fl - 1e-12]
        out[nm] = max(c, key=lambda q: q['rho']) if c else None
    out['front_max'] = max(fr, key=lambda q: q['rho'])
    return out
res = {}
for a in sys.argv[1:]:
    nm, fn = a.split('=', 1); res[nm] = load(fn)
ref = list(res)[0]
for nm, o in res.items():
    print('== %s (front rows %d)' % (nm, o['front_n']))
    if o['k3floor']:
        print('   K3 floor: ' + '; '.join('%s %.2f (k3n %.2f)' % (k, v['floor'], v['k3n']) for k, v in sorted(o['k3floor'].items())))
    for key in ['rule'] + [f[0] for f in FLOORS] + ['front_max']:
        q = o[key]
        if q is None:
            print('   %-11s none' % key); continue
        d = ''
        if nm != ref and res[ref][key]:
            d = '  d f %+.5f d rho %+.5f' % (q['f'] - res[ref][key]['f'], q['rho'] - res[ref][key]['rho'])
        m = '  margin(2,1) ' + ' / '.join('%.2f [%s]' % (q['rho'] - fac - B3, lab) for lab, fac in FAC)
        print('   %-11s f %.5f rho %.5f  th %g spl %g x %.4g s1 %.4g%s%s' % (key, q['f'], q['rho'], q['th'], q['spl'], q['x'], q['s1'], d, m))
json.dump(res, open('front_summary.json', 'w'), indent=1)
