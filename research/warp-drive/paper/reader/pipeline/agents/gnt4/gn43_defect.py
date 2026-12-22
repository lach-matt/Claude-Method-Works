"""GN4-3: without imposing the first-order conical condition on J1, compute d_v of the conical defect
d1 := gam1 - 2 s1 gam0 at the axis (x^0 coefficients) and show that it is a multiple of d1."""
import sympy as sp
import gn43_axis as G
G.K, G.NOUT = 6, 2
for axis in (2, 1):
    out, cf = G.check(axis, conical1=False, verbose=False)
    reg = 's' if axis == 2 else 'a'
    g0 = cf[('gam', '0')][0]; g1 = cf[('gam', '1')][0]; r1 = cf[(reg, '1')][0]
    d1 = g1 - 2 * r1 * g0
    dv_d1 = sp.simplify(out['gam'][0] - 2 * out[reg][0] * g0 - 2 * r1 * sp.diff(g0, sp.Symbol('v')))
    D = sp.Symbol('D')
    q = sp.simplify(dv_d1.subs(g1, D + 2 * r1 * g0))
    print(f'axis {axis}: d_v d1 at x=0 =', sp.factor(q), '   (D := d1)')
    print('   value at D = 0:', sp.simplify(q.subs(D, 0)))
