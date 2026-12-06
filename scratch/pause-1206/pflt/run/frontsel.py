# PREFLIGHT: the front as targets. For each pin of f at the rule row's two-decimal floor minus d, the largest rho/10 of a
# row whose f/10 is at least that pin (row['pfront'], every row at cr = 1), rounded down. usage: frontsel.py RUN.json ...
import json, sys, math
fl2 = lambda v: math.floor(v * 100 + 1e-9) / 100
D = [0, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0]
for fn in sys.argv[1:]:
    d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']; rf = fl2(r[1] - 1)
    pts = [(p[0] - 1, p[1] - 1, p) for p in e['pfront']]
    out = []
    for d_ in D:
        pin = round(rf - d_, 2); c = [q for q in pts if q[0] >= pin - 1e-12]
        if not c: continue
        b = max(c, key=lambda q: q[1]); p = b[2]
        out.append('f %.2f: rho %.5f (%.2f) [th %g th2 %g sb %g split %g x %g]' % (pin, b[1], fl2(b[1]), p[2], p[3], p[4], p[5], p[6]))
    print(fn.split('/')[-1]); print('   ' + '\n   '.join(out))
