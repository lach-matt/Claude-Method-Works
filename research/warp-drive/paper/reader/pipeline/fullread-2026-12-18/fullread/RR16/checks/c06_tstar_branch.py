# RR16 check 6 (sympy): the repair of RR16M1 states Γ̄_u ∩ {r ≤ r_h} in t_* variables.
# Near the horizon (r < 2R₁, off supp χ_∞): T_m' = 0 and ψ' = 1, so t_* = v − 2r + const and xi_* = xi_v − 2 z0.
# Checks: (1) F' = 1 − 1/f − T_m' + ψ' reduces to 2 − 1/f there; (2) on the branch f xi_s = z0 u, xi_* = 0;
# (3) xi_v = xi_s + z0/f gives xi_v = 2 z0 there; (4) on {xi_v = 2 z0, C = 4m} G = 0, H_G xi = 0, H_G r = 2 z0 u;
# (5) the geodesic flow of C = |eta|^2 on the round S^3 has one period on {C = 4m} (n3): speed 2|eta| on unit-speed
#     great circles of length 2π, period π/|eta| = π/(2 m^(1/2)), independent of the orbit.
import sympy as sp
r, m, z0, C = sp.symbols('r m z0 C', real=True)
f = 1 - m/r**2
u = 1 - 2*m/r**2
Fp = 1 - 1/f - 0 + 1                      # T_m' = 0, psi' = 1 on r < 2R1
assert sp.simplify(Fp - (2 - 1/f)) == 0
xi_s = z0*u/f                             # branch f xi_s = z0 u
xi_star = xi_s - z0*Fp                    # eq:s12-shift relation xi_* = xi_s − z0 F'
res2 = sp.simplify(xi_star.subs(z0**2, 1))
print('xi_* on branch:', res2)
assert res2 == 0
xi_v = xi_s + z0/f
res3 = sp.simplify(xi_v - 2*z0)
print('xi_v - 2 z0 on branch:', res3)
assert res3 == 0
xi = sp.symbols('xi', real=True)
G = f*xi**2 - 2*z0*xi + C/r**2
on = {xi: 2*z0, C: 4*m}
for name, val in [('G', G), ('H_G xi = -dG/dr', -sp.diff(G, r)), ('H_G r - 2 z0 u', sp.diff(G, xi) - 2*z0*u)]:
    v = sp.simplify(val.subs(on).subs(z0**2, 1).expand().subs(z0**2, 1))
    print(name, '=', v)
    assert v == 0
eta = sp.sqrt(C)
period = 2*sp.pi/(2*eta)
print('period on C = 4m:', sp.simplify(period.subs(C, 4*m)), '(independent of the orbit)')
print('ALL PASS')
