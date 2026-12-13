# PREFLIGHT item 6: a finer x grid near the level a case needs. usage: mk6.py RUN.json [STEP] [K]
# prints G0L_XL = XLF + {xa} + {x_chosen +- k*STEP, k = 1..K} + the levels between the chosen level's neighbours at STEP
import json, sys
XLF = [0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95]
d = json.load(open(sys.argv[1])); e = d[list(d)[0]]; r = e['rule']['1|-']
step = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01
xa, x = r[21], r[22]
dd = [y for y in r if isinstance(y, dict)][0]
cap = min(2 * dd['sbh'], dd['cK'], dd['capv']); xcap = cap * dd['k3'] * 0.625 / (1 - cap)   # the level at which s1 meets its cap on this row
lo = max(l for l in XLF if l < min(xa, x)); hi = min([l for l in XLF if l > x] or [0.95])
import math; new = set(XLF)
for z_ in (xa, xcap):
    if z_ < 0.95 and min(abs(z_ - l_) for l_ in new) > 1e-8: new.add(math.ceil(z_ * 1e9) / 1e9)
t = lo + step
while t < hi - 1e-9:
    new.add(round(t, 6)); t += step
new = sorted(l for l in new if 0 <= l < 1)
print(','.join(repr(l) for l in new))
sys.stderr.write('xcap %.6g xa %.6g x %.6g lo %g hi %g added %d levels\n' % (xcap, xa, x, lo, hi, len(new) - len(XLF)))
