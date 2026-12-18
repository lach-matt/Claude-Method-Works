"""RR49 check for the finding on line 3437: multiplying compatible jets by a cut-off zeta on N that is
not constant along the generators at S_c destroys the corner compatibility d_v^k a_j(0) = d_u^j b_k(0)
that lem:loc-cone-borel needs (lem:loc-cone-jets (i) / lem:civp-axes-jets (ii)); def:loc-cone-data (i)
asks only that the values agree.

Model: w(u, v) = 1 + u + v (any smooth function; its jets a_j(v) = d_u^j w(0, v), b_k(u) = d_v^k w(u, 0)
are compatible), zeta = 1 - v on N_o and zeta = 1 on N_i (continuous at the corner, values agree).
New jets: a'_j = zeta|_{N_o} a_j, b'_k = zeta|_{N_i} b_k.  Then d_v a'_0(0) = 0 but b'_1(0) = 1.
With zeta constant along the generators near S_c (zeta = zeta_c(omega)) compatibility is kept.
Run: python3 check_zeta_jets.py
"""
import sympy as sp

u, v = sp.symbols('u v')
w = 1 + u + v
a = lambda j: sp.diff(w, u, j).subs(u, 0) if j else w.subs(u, 0)
b = lambda k: sp.diff(w, v, k).subs(v, 0) if k else w.subs(v, 0)
for j in range(3):
    for k in range(3):
        lhs = (sp.diff(a(j), v, k) if k else a(j)).subs(v, 0)
        rhs = (sp.diff(b(k), u, j) if j else b(k)).subs(u, 0)
        assert lhs == rhs
zo, zi = 1 - v, sp.Integer(1)
ap = lambda j: zo * a(j)
bp = lambda k: zi * b(k)
assert zo.subs(v, 0) == zi  # values agree on S_c
lhs = sp.diff(ap(0), v).subs(v, 0)
rhs = bp(1).subs(u, 0)
print('d_v a\'_0(0) =', lhs, ' b\'_1(0) =', rhs)
assert lhs != rhs
zc = sp.Rational(3, 5)  # constant along generators: compatibility kept
for j in range(3):
    for k in range(3):
        l2 = (sp.diff(zc * a(j), v, k) if k else zc * a(j)).subs(v, 0)
        r2 = (sp.diff(zc * b(k), u, j) if j else zc * b(k)).subs(u, 0)
        assert l2 == r2
print('compatibility lost for zeta varying along a generator at S_c; kept for zeta constant there: OK')
