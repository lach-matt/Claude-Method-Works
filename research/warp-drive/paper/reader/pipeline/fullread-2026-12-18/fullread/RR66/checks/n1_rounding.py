"""Evidence for RR66-n1: how much of the width of the printed intervals at c in part (d) of sec:tab-d-worked
(96-tables.md) is the rounding of the printed midpoint rather than the product rule.

Run after box.py:  python3 n1_rounding.py
For every entry v +- r at c: the rules' interval [lo, hi] (box.py, endpoint rule), its radius h, and the smallest
radius about the printed v that contains it, |v - (lo+hi)/2| + h.  Reports the ratios r/h and r/(needed radius).
"""
import os, pickle, re
from mpmath import mpf, mp
import parse, core

mp.prec = 200
D = pickle.load(open(os.path.join(core.HERE, 'cache_box_outer.pkl'), 'rb'))
Qc = D['Qc']
exec(open(os.path.join(core.HERE, 'compare.py')).read().split('order = []')[0].split("mp.prec = 200", 1)[1]
     .replace("form = sys.argv[1] if len(sys.argv) > 1 else 'outer'", "form = 'outer'"))
rows = []
for name, where, txt, line in entries:
    if where != 'at c':
        continue
    for idx, (v, r) in enumerate(re.findall(r'(\S+) ± (\S+)', txt)):
        v = parse.num(v); r = parse.num(r)
        if r == 0:
            continue
        lo, hi = mpf(Qc[NAMES[name]][idx][0]), mpf(Qc[NAMES[name]][idx][1])
        h = (hi - lo) / 2
        vv = mpf(v.numerator) / v.denominator
        rr = mpf(r.numerator) / r.denominator
        need = abs(vv - (lo + hi) / 2) + h
        rows.append((float(rr / h) if h > 0 else float('inf'), float(rr / need), name, idx, line, vv, rr, h, need))
wide = [x for x in rows if x[0] > 1.07]
print('entries at c with r > 0: %d; with r > 1.07 x rules radius: %d' % (len(rows), len(wide)))
print('  of these, needed radius (rounding of v included) > 1.07 x rules radius: %d'
      % sum(1 for x in wide if x[8] > mpf('1.07') * x[7]))
print('  max r / needed radius over all entries at c: %.4f' % max(x[1] for x in rows))
for x in rows:
    if x[2] == 'R' and x[3] == 0:
        print('  R at c, alpha=(0,0,0): printed %s +- %s; rules radius %s; |v - rules midpoint| %s; needed %s'
              % (mp.nstr(x[5], 10), mp.nstr(x[6], 3), mp.nstr(x[7], 3), mp.nstr(x[8] - x[7], 3), mp.nstr(x[8], 3)))
print('  largest r / rules radius at c:')
for x in sorted(rows)[-3:]:
    print('    line %d %s alpha=%s: r/h = %.3g, r/needed = %.3f' % (x[4], x[2], core.multis(0, 3)[x[3]], x[0], x[1]))
