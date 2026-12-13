"""GN4-3: the second-order conical defect propagates once the first-order equations hold.
Substitute, in d_v(d2) at the axis, the value of d_v s1 (axis 2) or d_v a1 (axis 1) at x = 0 given by the
first-order system (gn43_axis), and simplify."""
import sympy as sp
import gn43_axis as G1
import gn43_order2 as G2
G1.K, G1.NOUT = 5, 1
G2.K, G2.NOUT = 5, 1
v = sp.Symbol('v')
J, W = G2.system2()
for axis in (2, 1):
    reg = 's' if axis == 2 else 'a'
    out1, cf1 = G1.check(axis, True, verbose=False)
    out2, cf2, dv = G2.check(axis, J, W, True)
    r1 = sp.Function(f'{reg}1_0')(v)
    res = sp.simplify(dv.subs(sp.Derivative(r1, v), out1[reg][0]))
    print(f'axis {axis}: d_v(d2) at x=0 after the first-order equation for {reg}1 =', res)
