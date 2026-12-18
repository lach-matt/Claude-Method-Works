# Second reader, RR47: the one "MISMATCH" line in the referee's dn_ricci.out is sympy declining to simplify
# sqrt(exp(2x)) for complex x. With the metric functions real, sqrt|det g| = 2 Om^2 V holds exactly, given the
# referee's own confirmed det g = -4 Om^4 gam e^{2Ac + 2As}, Om = e^w, gam = e^{2 k1}, V = e^{k1 + k2 + k3}.
import sympy as sp
w, k1, k2, k3 = sp.symbols('w k1 k2 k3', real=True)
detg = -4 * sp.exp(4 * w) * sp.exp(2 * k1) * sp.exp(2 * k2 + 2 * k3)
r = sp.simplify(sp.sqrt(-detg) - 2 * sp.exp(2 * w) * sp.exp(k1 + k2 + k3))
print('sqrt|det g| - 2 Om^2 V with real functions:', r)
assert r == 0
print('ALL OK')
