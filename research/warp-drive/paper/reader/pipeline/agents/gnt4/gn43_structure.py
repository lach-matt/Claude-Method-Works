"""GN4-3, part 1: structure of the transverse-jet hierarchy on C_out = {u = 0}.

(i)  which second derivatives occur in the five evolution components, and whether any d_u^2 occurs;
(ii) whether the coefficients of the second derivatives depend on the undifferentiated functions only;
(iii) first jets: degree in (J1, J2), the d_v-principal matrix, and which rows hold which first jets and
     which angular derivatives of first jets (triangularity).
Done in the axis-regular variables A_c = log cos th + a, A_s = log sin th + s; the raw-variable run
reproduces S-T4's scratch table.
"""
import sympy as sp
from ricci_dn import cached, u, v, th, NAMES

ROWS = ['uv', 'uth', 'thth', 'E1', 'E2']


def deriv_profile(expr, F):
    out = set()
    for d in expr.atoms(sp.Derivative):
        f = d.expr
        name = [n for n in NAMES if F[n] == f]
        if not name:
            continue
        cnt = {str(var): c for var, c in d.variable_count}
        out.add((name[0], cnt.get('u', 0), cnt.get('v', 0), cnt.get('th', 0)))
    return sorted(out)


def run(regular):
    F, E = cached(regular)
    tag = 'regular variables (a, s)' if regular else 'raw variables (A_c, A_s)'
    print(f'=== {tag}')
    funcs = list(F.values())
    for k in ROWS:
        prof = deriv_profile(E[k], F)
        second = [p for p in prof if p[1] + p[2] + p[3] == 2]
        uu = [p for p in prof if p[1] >= 2]
        print(f'{k:5s} second derivatives: {[(p[0], "u" * p[1] + "v" * p[2] + "t" * p[3]) for p in second]}')
        print(f'      d_u^2 present: {bool(uu)}')
        # coefficients of second derivatives: must not contain any derivative
        bad = []
        for d in E[k].atoms(sp.Derivative):
            if sum(c for _, c in d.variable_count) == 2:
                co = sp.expand(E[k]).coeff(d)
                if co.atoms(sp.Derivative):
                    bad.append(d)
        print(f'      second-derivative coefficients holding derivatives: {bad}')
        firstu = [p for p in prof if p[1] == 1]
        print(f'      terms with one d_u: {[(p[0], "u" * p[1] + "v" * p[2] + "t" * p[3]) for p in firstu]}')
    # first and second jets at u = 0
    J0 = {n: sp.Function(n + '0')(v, th) for n in NAMES}
    J1 = {n: sp.Function(n + '1')(v, th) for n in NAMES}
    J2 = {n: sp.Function(n + '2')(v, th) for n in NAMES}
    eps, eta = sp.symbols('eps eta')
    tay = {F[n]: J0[n] + eps * u * J1[n] + eta * u**2 * J2[n] / 2 for n in NAMES}
    rows = {}
    for k in ROWS + ['vv', 'vth', 'uu']:
        R0 = sp.expand(E[k].subs(tay).doit().subs(u, 0))
        P = sp.Poly(R0, eps, eta)
        print(f'{k:5s} monomials in (eps, eta): {sorted(P.monoms())}')
        if k in ROWS:
            rows[k] = sp.expand(R0.subs(eta, 0))
    M = sp.zeros(5, 5)
    for i, k in enumerate(ROWS):
        lin = rows[k].coeff(eps)
        for j, n in enumerate(NAMES):
            M[i, j] = sp.simplify(lin.coeff(sp.Derivative(J1[n], v)))
        present = [n for n in NAMES if lin.has(J1[n])]
        angular = [n for n in NAMES if lin.has(sp.Derivative(J1[n], th)) or lin.has(sp.Derivative(J1[n], v, th))]
        dvv = [n for n in NAMES if lin.has(sp.Derivative(J1[n], (v, 2)))]
        dtt = [n for n in NAMES if lin.has(sp.Derivative(J1[n], (th, 2)))]
        print(f'{k:5s} first jets present {present}; d_th of jets {angular}; d_v^2 {dvv}; d_th^2 {dtt}')
    print('d_v-principal matrix (rows uv, uth, thth, E1, E2; columns', NAMES, '):')
    sp.pprint(M)
    print('det =', sp.factor(sp.simplify(M.det())))
    return M


if __name__ == '__main__':
    run(False)
    run(True)
