"""GN4-3, part 3: second transverse jets on C_out (the induction step checked at k = 2).

d_u of the five evolution components at u = 0, with f = J0 + u J1 + u^2 J2/2 + u^3 J3/6:
 (i)   J3 does not occur;
 (ii)  J2 occurs linearly (degree 1), with the same d_v-principal matrix M as J1 at first order, and the
       same rows holding the same kinds of J2-terms (triangularity);
 (iii) axis regularity: d_v J2 solved and expanded at both axes, with J0, J1, J2 satisfying the axis
       conditions (parity and conical conditions at orders 0, 1, 2), has no negative power and the right
       parity, and the second-order conical defect propagates.
"""
import sys
import sympy as sp
from ricci_dn import cached, u, v, th, NAMES

ROWS = ['uv', 'uth', 'thth', 'E1', 'E2']
x = sp.Symbol('x')
K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
NOUT = int(sys.argv[2]) if len(sys.argv) > 2 else 2


def system2():
    F, E = cached(True)
    J = [{n: sp.Function(n + str(l))(v, th) for n in NAMES} for l in range(4)]
    e2, e3 = sp.symbols('e2 e3')
    tay = {F[n]: J[0][n] + u * J[1][n] + e2 * u**2 * J[2][n] / 2 + e3 * u**3 * J[3][n] / 6 for n in NAMES}
    rows = []
    for k in ROWS:
        R = E[k].subs(tay).doit()
        R1 = sp.expand(sp.diff(R, u).subs(u, 0))
        P = sp.Poly(R1, e2, e3)
        print(f'{k:5s} d_u-row monomials in (J2, J3) markers: {sorted(P.monoms())}')
        rows.append(sp.expand(R1.subs(e3, 0)))
    M = sp.zeros(5, 5)
    for i, r in enumerate(rows):
        lin = r.coeff(e2)
        for j, n in enumerate(NAMES):
            M[i, j] = sp.simplify(lin.coeff(sp.Derivative(J[2][n], v)))
        present = [n for n in NAMES if lin.has(J[2][n])]
        ang = [n for n in NAMES if lin.has(sp.Derivative(J[2][n], th))]
        print(f'{ROWS[i]:5s} J2 present {present}; d_th J2 {ang}')
    print('principal matrix for J2:'); sp.pprint(M)
    W = {n: sp.Symbol('W_' + n) for n in NAMES}
    rs = [r.subs(e2, 1).subs({sp.Derivative(J[2][n], v): W[n] for n in NAMES}) for r in rows]
    sol = sp.solve(rs, [W[n] for n in NAMES], dict=True)[0]
    return J, {n: sol[W[n]] for n in NAMES}


def check(axis, J, W, conical2=True):
    reg = 's' if axis == 2 else 'a'
    cf = {}
    for l in range(3):
        for n in NAMES:
            odd = (n == 'b')
            ks = [k for k in range(K + 1) if (k % 2 == 1) == odd]
            cf[(n, l)] = {k: sp.Function(f'{n}{l}_{k}')(v) for k in ks}
    # conical: gam(u) - e^{2 reg(u)} = 0 at x = 0 to order u^2
    r = [cf[(reg, l)][0] for l in range(3)]
    cf[('gam', 0)][0] = sp.exp(2 * r[0])
    cf[('gam', 1)][0] = 2 * r[1] * sp.exp(2 * r[0])
    if conical2:
        cf[('gam', 2)][0] = (2 * r[2] + 4 * r[1]**2) * sp.exp(2 * r[0])
    Xs = th if axis == 2 else sp.pi / 2 - th
    rep = {}
    for l in range(3):
        for n in NAMES:
            rep[J[l][n]] = sum(c * Xs**k for k, c in cf[(n, l)].items())
    thx = x if axis == 2 else sp.pi / 2 - x
    out = {}
    for n in NAMES:
        expr = W[n].subs(rep).doit().subs(th, thx)
        ser = sp.expand(sp.series(expr, x, 0, NOUT).removeO())
        co = {p: sp.simplify(ser.coeff(x, p)) for p in range(-6, NOUT)}
        out[n] = co
        neg = [p for p, c in co.items() if p < 0 and c != 0]
        bad = [p for p, c in co.items() if p >= 0 and c != 0 and (p % 2 == 1) != (n == 'b')]
        print(f'  axis {axis}, conical2={conical2}: d_v {n}2: negative powers {neg}; wrong parity {bad}')
        for p in neg:
            print(f'      x^{p}: {sp.factor(co[p])}')
    if conical2:
        g = [cf[('gam', l)][0] for l in range(3)]
        # second-order conical defect d2 := gam2 - (2 r2 + 4 r1^2) gam0 ; its d_v at x = 0
        dv = out['gam'][0] - sp.diff((2 * r[2] + 4 * r[1]**2) * sp.exp(2 * r[0]), v).subs(
            sp.Derivative(r[2], v), out[reg][0])
        print(f'  axis {axis}: d_v(second-order conical defect) at x=0 =', sp.simplify(dv))
        return out, cf, sp.simplify(dv)
    return out, cf, None


if __name__ == '__main__':
    J, W = system2()
    for axis in (2, 1):
        check(axis, J, W, True)
    check(2, J, W, False)
