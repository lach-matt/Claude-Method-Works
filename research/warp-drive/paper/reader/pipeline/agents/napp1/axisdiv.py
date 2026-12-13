import sympy as sp
from chform import x, ES, OM2, J
from regform import regular_components
f = regular_components(x, J, ES, OM2, one=sp.Integer(1))
for name, e, pt in (('f11 - fxx at x=-1', f['11'] - f['xx'], -1), ('f22 - fxx at x=+1', f['22'] - f['xx'], 1),
                    ('f11 - fxx at x=+1', f['11'] - f['xx'], 1), ('f22 - fxx at x=-1', f['22'] - f['xx'], -1)):
    val = sp.simplify(sp.expand(e.subs(x, pt)))
    print(name, '=', 'identically 0' if val == 0 else sp.factor(val))
