# PREFLIGHT: the cost of a change = (rule row of B) - (rule row of A), in log10 f/10, rho/10 and min; usage: cost.py A.json B.json ...
# (pairs). Also prints the best-rho row per theta-floor? No: rule rows only (the records A may lack pfront).
import json, sys
def rr(fn):
    d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']; dd = [y for y in r if isinstance(y, dict)][0]
    return r[1] - 1, r[2] - 1, r[0] - 1, r[5], r[9], r[22], r[13], dd.get('k3'), (dd.get('pft') or {})
a = sys.argv[1:]
for i in range(0, len(a), 2):
    A, B = rr(a[i]), rr(a[i + 1])
    print('%-38s -> %-38s df %+.5f drho %+.5f dmin %+.5f | B: f %.5f rho %.5f th %g sb %g x %g s1 %.5g | pft %s' % (
        a[i].split('/')[-1][7:], a[i + 1].split('/')[-1][7:], B[0] - A[0], B[1] - A[1], B[2] - A[2], B[0], B[1], B[3], B[4], B[5], B[6],
        {k: (round(v, 3) if isinstance(v, float) else v) for k, v in B[8].items()}))
