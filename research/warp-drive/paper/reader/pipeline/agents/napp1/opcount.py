import sympy as sp, time
from chform import x, ES, OM2, J
from regform import regular_components
f = regular_components(x, J, ES, OM2, one=sp.Integer(1))
exprs = [f[k] for k in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22')]
t0 = time.time()
rep, red = sp.cse(exprs)
ops = sum(sp.count_ops(e, visual=False) for _, e in rep) + sum(sp.count_ops(e) for e in red)
vis = sum((sp.count_ops(e, visual=True) for _, e in rep), sp.Integer(0)) + sum((sp.count_ops(e, visual=True) for e in red), sp.Integer(0))
print('cse subexpressions', len(rep), 'total ops', ops, 'by kind', vis, '%.1f s' % (time.time() - t0))
# the four uv-equations and the s-equation: coefficients of the second derivatives
uv = [J[k]['uv'] for k in ('R', 'm', 'n', 'W')]
M = sp.Matrix([[sp.diff(f[c], t) for t in uv] for c in ('11', '22', 'xx', 'ln')])
Mx = M.subs({J[k][d]: 0 for k in ('m', 'n', 's') for d in J[k]})
Mx = sp.simplify(Mx.subs({J['R'][d]: 0 for d in J['R'] if d}).subs({J['W'][d]: 0 for d in J['W'] if d}))
print('uv-coefficient matrix on a spherical state (m = n = s = 0, R, W constant):')
sp.pprint(sp.factor(Mx))
print('det:', sp.factor(Mx.det()))
