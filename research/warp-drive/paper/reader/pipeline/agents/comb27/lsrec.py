"""COMB27: list rule '1|-' of records: f/10 = r[1]-1, rho/10 = r[2]-1 (log10), the choice (th, t1, t2, r, sb, mu, split, x),
what binds (closing gap r[12]: > 0 s_* binds) and the rho route.  usage: lsrec.py FILE ..."""
import json, sys
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
for fn in sys.argv[1:]:
    try: R = load(fn)
    except Exception as e: print('%s: %s' % (fn, e)); continue
    a = R['rule']['1|-']
    print('%-58s f/10 %.5f rho/10 %.5f | th %g t1 %.4g t2 %g r %g sb %g mu %g sp %g x %g | %s %.3f | rho by %d' % (
        fn.split('scratchpad/')[-1], a[1] - 1, a[2] - 1, a[5], a[6], a[7], a[8], a[9], a[10], a[11], a[22],
        's_* binds, closing' if a[12] > 0 else 'closing binds, s_*', abs(a[12]), a[3]))
