"""Identities (i)-(v) of lem:two-dust-identities, the constraint propagation of lem:two-dust-equations,
the chart of (v), and Remark rem:two-dust-symbol's derivative (80-two-dusts.md lines 124-207, 641-646)."""
import sympy as sp

u, v = sp.symbols('u v')
s = sp.Function('sigma')(u, v)
R = sp.Function('R')(u, v)
A = sp.Function('A')(v)
B = sp.Function('B')(u)
E = sp.exp(2*s)
Ru, Rv = R.diff(u), R.diff(v)

# evolution: R R_uv = -(e^{2s} + 2 Ru Rv), s_uv = 3 (e^{2s} + 2 Ru Rv)/(2 R^2)
Ruv_rule = -(E + 2*Ru*Rv)/R
suv_rule = 3*(E + 2*Ru*Rv)/(2*R**2)


def reduce_(expr, constraints=True):
    """Replace mixed derivatives by the evolution and pure second derivatives by the constraints, repeatedly."""
    for _ in range(6):
        expr = expr.subs({R.diff(u, v): Ruv_rule, s.diff(u, v): suv_rule})
        expr = expr.subs({R.diff(u, u, v): sp.diff(Ruv_rule, u), R.diff(u, v, v): sp.diff(Ruv_rule, v)})
        if constraints:
            expr = expr.subs({R.diff(u, 2): 2*s.diff(u)*Ru - B/(3*R**2),
                              R.diff(v, 2): 2*s.diff(v)*Rv - A/(3*R**2)})
        expr = expr.doit()
    return sp.simplify(expr)


# propagation: d_v (R^2 C_u) = (1/3) d_v B = 0 modulo evolution (no constraints used)
Cu = R.diff(u, 2) - 2*s.diff(u)*Ru + B/(3*R**2)
prop = reduce_(sp.diff(R**2*Cu, v), constraints=False)
print('d_v(R^2 C_u) modulo evolution:', prop)
Cv = R.diff(v, 2) - 2*s.diff(v)*Rv + A/(3*R**2)
print('d_u(R^2 C_v) modulo evolution:', reduce_(sp.diff(R**2*Cv, u), constraints=False))

# the displayed computation of d_v Y, Y = R^2 (R_uu - 2 s_u R_u)
Y = R**2*(R.diff(u, 2) - 2*s.diff(u)*Ru)
dY = reduce_(sp.diff(Y, v), constraints=False)
print('d_v Y = 0:', dY == 0)

mu = R**2*(1 + 2*sp.exp(-2*s)*Ru*Rv)
f = 1 - mu/R**2
print('(i) mu_u:', reduce_(mu.diff(u) + sp.Rational(2, 3)*B*sp.exp(-2*s)*Rv) == 0)
print('(i) mu_v:', reduce_(mu.diff(v) + sp.Rational(2, 3)*A*sp.exp(-2*s)*Ru) == 0)
print('(ii) R_uv:', reduce_(R.diff(u, v) + E*mu/R**3) == 0)
print('(ii) s_uv:', reduce_(s.diff(u, v) - sp.Rational(3, 2)*E*mu/R**4) == 0)
print('(ii) (R^3)_uv:', reduce_((R**3).diff(u, v) + 3*R*E) == 0)
print('(iii) mu_uv:', reduce_(mu.diff(u, v) - sp.Rational(2, 9)*A*B*sp.exp(-2*s)/R**2) == 0)
print('(iv) (e^-2s R_u)_u:', reduce_((sp.exp(-2*s)*Ru).diff(u) + sp.exp(-2*s)*B/(3*R**2)) == 0)
print('(iv) (e^-2s R_v)_v:', reduce_((sp.exp(-2*s)*Rv).diff(v) + sp.exp(-2*s)*A/(3*R**2)) == 0)
# (v) chart: e^psi = -e^{2s}/(R_u vhat'), vhat = vhat(v)
vh = sp.Function('vhat')(v)
epsi = -E/(Ru*vh.diff(v))
# g = -2 e^{2s} du dv ; in terms of (vhat, R): dv = dvhat/vhat', du = (dR - R_v dv)/R_u
dvh, dR = sp.symbols('dvhat dR')
dv_ = dvh/vh.diff(v)
du_ = (dR - Rv*dv_)/Ru
quad = sp.expand(-2*E*du_*dv_)
target = sp.expand(-epsi**2*f*dvh**2 + 2*epsi*dvh*dR)
print('(v) chart form:', sp.simplify(quad - target) == 0)
psi = sp.log(-E/(Ru*vh.diff(v)))  # formal; derivative of log is what matters
print('(v) psi_u = B/(3 R^2 R_u):', reduce_(sp.diff(psi, u) - B/(3*R**2*Ru)) == 0)
uh = sp.Function('uhat')(u)
epsit = E/(Rv*uh.diff(u))
duh = sp.symbols('duhat')
du2 = duh/uh.diff(u)
dv2 = (dR - Ru*du2)/Rv
quad2 = sp.expand(-2*E*du2*dv2)
target2 = sp.expand(-epsit**2*f*duh**2 - 2*epsit*duh*dR)
print('(v) second chart form:', sp.simplify(quad2 - target2) == 0)
psit = sp.log(E/(Rv*uh.diff(u)))
print('(v) psitilde_v = A/(3 R^2 R_v):', reduce_(sp.diff(psit, v) - A/(3*R**2*Rv)) == 0)
# chart: R_v = e^psi f/2 with vhat = v
print('R_v = e^psi f /2 (vhat = v):', sp.simplify((epsi*f/2).subs(vh.diff(v), 1) - Rv) == 0)
# Remark rem:two-dust-symbol: along constant u, d ln e^{-2s}/dv = -psi_v - e^psi mu/R^3 (vhat = v)
lhs = sp.diff(-2*s, v)
psi1 = sp.log(-E/Ru)
rhs = -sp.diff(psi1, v) - (-E/Ru)*mu/R**3
print('rem symbol derivative:', reduce_(lhs - rhs) == 0)
