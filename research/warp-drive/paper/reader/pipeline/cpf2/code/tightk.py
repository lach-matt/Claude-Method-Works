"""WP-CPF: k(eps) at WPE's four tightest cells for each m = 0 quantity, worst over x, for eps = 0.199 % and for the cell's own
stub-relative eps_req (stub2, FLOAT); mdtab's rule.  usage: tightk.py VAL.json [...]"""
import sys, json, math
REQ = {'1A': dict(F_0_p=72.31, F_0_m=9.02, F_0_par=9.84, F_0_0=1.37), '1S': dict(F_0_p=26.27, F_0_m=11.83, F_0_par=13.95, F_0_0=3.05),
       '2A': dict(F_0_p=131.29, F_0_m=3.46, F_0_par=3.77, F_0_0=0.378), '2S': dict(F_0_p=79.77, F_0_m=2.56, F_0_par=2.81, F_0_0=0.0539)}
NAME = {(1, -0.30052): '1A', (1, 0.74425): '1S', (2, -0.81964): '2A', (2, -0.66171): '2S'}
def kneed(d, tgt):
    ks = sorted(d); e = [max(d[k], 1e-12) for k in ks]
    if e[0] <= tgt:
        return ks[0]
    for a, b, ea, eb in zip(ks, ks[1:], e, e[1:]):
        if eb <= tgt:
            return a + (b - a) * (math.log(ea) - math.log(tgt)) / (math.log(ea) - math.log(eb))
    return ks[-1] + math.log2(e[-1] / tgt)
cells = {}
for fn in sys.argv[1:]:
    R = json.load(open(fn)); cen = []
    for c in R['cells']:
        if tuple(c['c']) not in cen: cen.append(tuple(c['c']))
    for i, cell in enumerate(R['cells']):
        c = tuple(cell['c']); k = cell['k']; ic = cen.index(c)
        nm = NAME[(R['seed'], round(c[0], 5))]
        inside = [f for f in R['float'] if f['owner'][0] == ic and (f['owner'][1] is None or f['owner'][1] >= k)]
        for q in REQ[nm]:
            vals = [f['vals'][q] for f in inside if q in f['vals']]
            cells.setdefault((nm, q), {}).setdefault(c[2], {})[k] = R['tmk'][q][i] / max(vals) - 1
print('| cell | quantity | ε_req (stub2) | k(ε_req) worst over x | k(0.199 %) worst over x | at x |')
print('|---|---|---|---|---|---|')
for nm in ('1A', '1S', '2A', '2S'):
    for q in ('F_0_p', 'F_0_m', 'F_0_par', 'F_0_0'):
        d = cells[(nm, q)]
        kr = max(kneed(v, REQ[nm][q]) for v in d.values())
        k1 = max((kneed(v, 0.00199), x) for x, v in d.items())
        print('| %s | %s | %.4g %% | %.2f | %.2f | %.4g |' % (nm, q, 100 * REQ[nm][q], kr, k1[0], k1[1]))
