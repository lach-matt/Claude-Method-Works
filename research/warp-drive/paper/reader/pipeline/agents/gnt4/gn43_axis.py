"""GN4-3, part 2: the first transverse jets on C_out through the axes.

Solve the five evolution equations at u = 0 for d_v J1 (J1 = d_u (Om, gam, b, a, s) at u = 0) and expand
the right side at each axis, with the 0-jets J0 and the 1-jets J1 given by truncated Taylor series in the
distance x to the axis that satisfy the axis conditions:
  axis 2 (x = th):         Om, gam, a, s even in x, b odd; conical  gam = e^{2 s}  at x = 0 (orders 0 and 1);
  axis 1 (x = pi/2 - th):  the same with a in place of s.
Checks: (A) no negative power of x in any component of d_v J1;
        (B) parity: even components even, b odd (up to the order computed);
        (C) the conical condition propagates: d_v (gam1 - 2 s1 gam0) = 0 at x = 0 (axis 2),
            d_v (gam1 - 2 a1 gam0) = 0 at x = 0 (axis 1);
        (D) without the first-order conical condition on J1, (A) fails: the condition is needed, and it is
            exactly what the hierarchy carries.
"""
import sys
import sympy as sp
from ricci_dn import cached, u, v, th, NAMES

ROWS = ['uv', 'uth', 'thth', 'E1', 'E2']
x = sp.Symbol('x')
K = int(sys.argv[1]) if len(sys.argv) > 1 else 7      # Taylor degree of the inputs
NOUT = int(sys.argv[2]) if len(sys.argv) > 2 else 4   # expand outputs to O(x^NOUT)


def first_jet_system():
    F, E = cached(True)
    J0 = {n: sp.Function(n + '0')(v, th) for n in NAMES}
    J1 = {n: sp.Function(n + '1')(v, th) for n in NAMES}
    eps = sp.Symbol('eps')
    tay = {F[n]: J0[n] + eps * u * J1[n] for n in NAMES}
    rows = []
    for k in ROWS:
        R0 = sp.expand(E[k].subs(tay).doit().subs(u, 0))
        rows.append(R0)
    # unknowns d_v J1 as symbols
    W = {n: sp.Symbol('W_' + n) for n in NAMES}
    rows_s = [r.subs({sp.Derivative(J1[n], v): W[n] for n in NAMES}).subs(eps, 1) for r in rows]
    sol = sp.solve(rows_s, [W[n] for n in NAMES], dict=True)
    assert len(sol) == 1
    return J0, J1, {n: sol[0][W[n]] for n in NAMES}


def taylor_inputs(axis, conical1=True):
    """Return substitution dicts for J0, J1 (functions of v, th) at the given axis."""
    cf = {}
    subs = {}
    for lvl in ('0', '1'):
        for n in NAMES:
            odd = (n == 'b')
            ks = [k for k in range(K + 1) if (k % 2 == 1) == odd]
            cs = {k: sp.Function(f'{n}{lvl}_{k}')(v) for k in ks}
            cf[(n, lvl)] = cs
    # conical conditions
    reg = 's' if axis == 2 else 'a'
    cf[('gam', '0')][0] = sp.exp(2 * cf[(reg, '0')][0])
    if conical1:
        cf[('gam', '1')][0] = 2 * cf[(reg, '1')][0] * sp.exp(2 * cf[(reg, '0')][0])
    for n in NAMES:
        for lvl in ('0', '1'):
            poly = sum(c * x**k for k, c in cf[(n, lvl)].items())
            # b is odd as a function of the distance; at axis 1, d_th = -d_x, so b d_th = (-b) d_x:
            # a smooth radial field is f(x^2) x d_x, so b = -f x: still odd in x.
            subs[(n, lvl)] = poly
    return subs, cf


def check(axis, conical1=True, verbose=True):
    J0, J1, W = first_jet_system()
    subs, cf = taylor_inputs(axis, conical1)
    thx = x if axis == 2 else sp.pi / 2 - x
    rep = {}
    for n in NAMES:
        rep[J0[n]] = subs[(n, '0')].subs(x, sp.Symbol('X_'))
        rep[J1[n]] = subs[(n, '1')].subs(x, sp.Symbol('X_'))
    out = {}
    for n in NAMES:
        expr = W[n]
        # replace th-dependence: functions of (v, th) -> polynomials in X_, with X_ = x (axis 2) or pi/2 - th
        expr = expr.subs({J0[m]: sp.Function('P0' + m)(v, th) for m in NAMES}).subs(
            {J1[m]: sp.Function('P1' + m)(v, th) for m in NAMES})
        polys = {}
        for m in NAMES:
            Xs = x if axis == 2 else (sp.pi / 2 - th)
            polys[sp.Function('P0' + m)(v, th)] = subs[(m, '0')].subs(x, Xs) if axis == 1 else subs[(m, '0')].subs(x, th)
            polys[sp.Function('P1' + m)(v, th)] = subs[(m, '1')].subs(x, Xs) if axis == 1 else subs[(m, '1')].subs(x, th)
        expr = expr.subs(polys).doit()
        expr = expr.subs(th, thx)
        ser = sp.series(expr, x, 0, NOUT).removeO()
        ser = sp.expand(ser)
        coeffs = {p: sp.simplify(ser.coeff(x, p)) for p in range(-6, NOUT)}
        out[n] = coeffs
        if verbose:
            neg = {p: c for p, c in coeffs.items() if p < 0 and c != 0}
            par_bad = {p: c for p, c in coeffs.items() if p >= 0 and c != 0 and (p % 2 == 1) != (n == 'b')}
            print(f'  axis {axis}, conical1={conical1}: d_v {n}1: negative powers {list(neg)}; '
                  f'wrong-parity powers {list(par_bad)}')
            for p, c in neg.items():
                print(f'      x^{p}: {c}')
    return out, cf


if __name__ == '__main__':
    for axis in (2, 1):
        out, cf = check(axis, True)
        reg = 's' if axis == 2 else 'a'
        g0 = cf[('gam', '0')][0]
        g1 = cf[('gam', '1')][0]
        r1 = cf[(reg, '1')][0]
        r0 = cf[(reg, '0')][0]
        # d_v of the conical defect at x = 0, using the computed d_v J1 at order x^0
        dv_g1 = out['gam'][0]
        dv_r1 = out[reg][0]
        defect = sp.simplify(dv_g1 - 2 * dv_r1 * g0 - 2 * r1 * sp.diff(g0, v))
        print(f'  axis {axis}: d_v(gam1 - 2 {reg}1 gam0) at x=0 =', defect)
    for axis in (2, 1):
        check(axis, False)
