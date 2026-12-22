# PREFLIGHT item 7 table: per case the rule row (unrounded, rounded down), the same-floor pin row, and the front at f pins
# 0.01 / 0.05 / 0.10 below, for a list of runs; with SHIFT (log10) added to f of every row (chart g: +dlog C_f e - g).
# usage: t7.py CASE RUN.json [SHIFT]
import json, sys, math
fl2 = lambda v: math.floor(v * 100 + 1e-9) / 100
fn = sys.argv[2]; sh = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']
src = e.get('pfront')
if src is None:
    pts = [(v[1] - 1 + sh, v[2] - 1, v[5], v[7], v[9], v[11], v[22]) for k, v in e['rule_th'].items() if k.startswith('1|-|')]
else:
    pts = [(p[0] - 1 + sh, p[1] - 1, p[2], p[3], p[4], p[5], p[6]) for p in src]
# the rule row under the shift: largest min(f, rho), first on ties (the record's row when sh = 0)
if sh == 0:
    rr = (r[1] - 1, r[2] - 1, r[5], r[7], r[9], r[11], r[22])
else:
    rr = max(pts, key=lambda p: min(p[0], p[1]))
rf = fl2(rr[0])
def best(pin):
    c = [p for p in pts if p[0] >= pin - 1e-12]
    return max(c, key=lambda p: p[1]) if c else None
row = lambda p: 'f %.5f rho %.5f [%.2f / %.2f] th %g th2 %g sb %g split %g x %.6g' % (p[0], p[1], fl2(p[0]), fl2(p[1]), p[2], p[3], p[4], p[5], p[6])
print('%s %s shift %+.5f (%s)' % (sys.argv[1], fn.split('/')[-1], sh, 'pfront' if src is not None else 'rule_th'))
print('  rule  ', row(rr))
for dd in (0, 0.01, 0.05, 0.10):
    b = best(round(rf - dd, 2))
    if b: print('  f>=%.2f' % (rf - dd), row(b))
