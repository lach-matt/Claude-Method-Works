# recompute the rule (first row of largest min(f,rho)) on a front shifted in f, plus same-floor row
import sys; sys.path.insert(0, '.')
from myfront import load, best, fl2
fn, sh = sys.argv[1], float(sys.argv[2])
e, r, pts, _ = load(fn)
P = [(p[0] + sh,) + tuple(p[1:]) for p in pts]
R = max(P, key=lambda p: min(p[0], p[1]))
F = fl2(R[0]); b = best(P, F); n = best(P, F - 0.01)
print('%s +%.5f: rule %.5f/%.5f [%.2f/%.2f] th %g x %g | same-floor %.5f/%.5f [%.2f/%.2f] | next %.5f/%.5f [%.2f/%.2f]' % (fn.split('_dDK_')[1], sh, R[0], R[1], fl2(R[0]), fl2(R[1]), R[2], R[6], b[0], b[1], fl2(b[0]), fl2(b[1]), n[0], n[1], fl2(n[0]), fl2(n[1])))
