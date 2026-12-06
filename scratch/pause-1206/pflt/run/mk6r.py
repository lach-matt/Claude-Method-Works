# PREFLIGHT item 7 (K3 replaced by fac x L): mk6's levels for RUN.json plus the same window and xcap moved by the K3 ratio
# s = fac L(th, sb) / K3_row of the run's rule row. usage: mk6r.py RUN.json L.json FAC
import json, sys, math, subprocess
d = json.load(open(sys.argv[1])); e = d[list(d)[0]]; r = e['rule']['1|-']; fac = float(sys.argv[3])
L = json.load(open(sys.argv[2]))['table']
dd = [y for y in r if isinstance(y, dict)][0]
th, sb, x = r[5], r[9], r[22]
s = fac * L['%g|%g' % (th, sb)] / dd['k3']
base = subprocess.run([sys.executable, 'mk6.py', sys.argv[1]], capture_output=True, text=True).stdout.strip().split(',')
new = set(float(v) for v in base)
cap = min(2 * dd['sbh'], dd['cK'], dd['capv']); xcap = cap * dd['k3'] * s * 0.625 / (1 - cap)
if xcap < 0.95: new.add(math.ceil(xcap * 1e9) / 1e9)
lo, hi = max(0.0, x * s - 0.05), min(0.95, x * s + 0.05)
t = math.floor(lo * 100) / 100
while t < hi + 1e-9:
    if min(abs(t - l_) for l_ in new) > 1e-8: new.add(round(t, 6))
    t += 0.01
new = sorted(l for l in new if 0 <= l < 1)
print(','.join(repr(l) for l in new))
sys.stderr.write('K3 ratio s %.4f x %.4g -> %.4g xcap %.6g levels %d\n' % (s, x, x * s, xcap, len(new)))
