"""RR04 check 1 (sympy, exact).

(a) Minkowski in R^4 with t_* = t - r: the spectral family of P0 = d_t^2 - sum d_i^2 is
    P(sigma) = Delta_x + sigma*T with T = 2 i rho (rho d_rho - 3/2), P2 = 0, and
    rho^-2 Delta_x = (rho D_rho)^2 + Delta_S + 2 rho d_rho  (ch. 11 (H2), with S = 0, Q = 0).
(b) Formal adjoints for the density rho^-5 d rho:  (rho^2 d_rho)^dag = -rho^2 d_rho + 3 rho,
    (rho D_rho)^dag = rho D_rho + 4i, A := 2 i rho (rho d_rho - 3/2) is formally self-adjoint,
    and for a scalar fibre metric H(rho): A^(*h) = H^-1 A H = A + 2 i rho^2 H'/H  (Lemma 4-4 (b)).
(c) The adjoint family: T^(*h) = 2 i rho (rho d_rho - 3/2 - S') - i Q' forces
    S' = -conj(S) - rho H'/H (scalar case), which equals -S^(*h) only at rho = 0 (finding RR04-n1).
Run: python3 c01_spectral_family_adjoints.py   (prints OK lines; asserts)
"""
import sympy as sp

r, rho, sig, t = sp.symbols('r rho sigma t', positive=True)
lam = sp.symbols('lambda', nonnegative=True)       # eigenvalue of Delta_S3 on a spherical harmonic
I = sp.I

# ---------- (a) Minkowski spectral family, acting on v(x) = f(r) Y(omega), Delta_S Y = lam Y ----------
f = sp.Function('f')
# P0 on e^{-i sigma t_*} v with t_* = t - r: d_t -> -i sigma, d_i -> d_i + i sigma x_i/r.
# sum_i (d_i + i s w_i)^2 v = sum d_i^2 v + i s (2 d_r + 3/r) v - s^2 v   (w = x/r, div w = 3/r in R^4)
# Laplacian on f(r)Y: sum d_i^2 = f'' + 3/r f' - lam/r^2 f
def lap_flat(F):  # sum_i d_i^2 (negative Laplacian sign convention: this is +sum d_i^2)
    return sp.diff(F, r, 2) + 3/r*sp.diff(F, r) - lam/r**2*F
F = f(r)
P_sigma = (-sig**2)*F - (lap_flat(F) + I*sig*(2*sp.diff(F, r) + 3/r*F) - sig**2*F)
Delta_x = -lap_flat(F)                               # positive Laplacian
T_r = -I*(2*sp.diff(F, r) + 3/r*F)                   # the sigma-linear part
assert sp.simplify(P_sigma - (Delta_x + sig*T_r)) == 0
# change to rho = 1/r: d_r = -rho^2 d_rho
g = sp.Function('g')
G = g(rho)
sub = {r: 1/rho}
def to_rho(expr_in_r_of_f):
    # express an operator applied to f(r) = g(1/r) in rho variables
    e = expr_in_r_of_f.subs(f(r), g(1/r)).doit()
    return sp.simplify(e.subs(r, 1/rho))
T_rho = to_rho(T_r)
A_rho = 2*I*rho*(rho*sp.diff(G, rho) - sp.Rational(3, 2)*G)
assert sp.simplify(T_rho - A_rho) == 0
print('OK (a) T = 2 i rho (rho d_rho - 3/2) for Minkowski with t_* = t - r')
D_rho = lambda H: -I*rho*sp.diff(H, rho)             # rho D_rho
P0_rho = to_rho(Delta_x)
P00 = sp.simplify(P0_rho/rho**2)
target = D_rho(D_rho(G)) + lam*G + 2*rho*sp.diff(G, rho)
assert sp.simplify(P00 - target) == 0
print('OK (a) rho^-2 Delta_x = (rho D_rho)^2 + Delta_S + 2 rho d_rho, so P^(0) - ((rho D_rho)^2 + Delta_S) is in Diff^1_b')

# ---------- (b) adjoints for the density w = rho^-5 ----------
w = rho**-5
u, v = sp.Function('u')(rho), sp.Function('v')(rho)
def formal_adjoint_first_order(a, b):
    """adjoint of a(rho) d_rho + b(rho) w.r.t. w d rho, applied to v (coefficients may be complex)."""
    return -sp.diff(sp.conjugate(a)*w*v, rho)/w + sp.conjugate(b)*v
# rho^2 d_rho
adj = formal_adjoint_first_order(rho**2, 0)
assert sp.simplify(adj - (-rho**2*sp.diff(v, rho) + 3*rho*v)) == 0
print('OK (b) (rho^2 d_rho)^dag = -rho^2 d_rho + 3 rho')
adj = formal_adjoint_first_order(-I*rho, 0)
assert sp.simplify(adj - (-I*rho*sp.diff(v, rho) + 4*I*v)) == 0
print('OK (b) (rho D_rho)^dag = rho D_rho + 4i  (Lemma 4-7)')
adj = formal_adjoint_first_order(2*I*rho**2, -3*I*rho)
A_v = 2*I*rho*(rho*sp.diff(v, rho) - sp.Rational(3, 2)*v)
assert sp.simplify(adj - A_v) == 0
print('OK (b) A = 2 i rho (rho d_rho - 3/2) is formally self-adjoint for rho^-5 d rho d omega')
Hf = sp.Function('H')(rho)
Ah = sp.simplify(formal_adjoint_first_order(2*I*rho**2, -3*I*rho).subs(v, Hf*v)/Hf)   # H^-1 A^dag H v
assert sp.simplify(Ah - (A_v + 2*I*rho**2*sp.diff(Hf, rho)/Hf*v)) == 0
print('OK (b) A^(*h) = A + 2 i rho^2 H^-1 H\', so Im_h A = -rho^2 H^-1 d_rho H')

# ---------- (c) the adjoint family's S ----------
S = sp.Function('S')(rho)    # complex scalar
Tfull_adj = sp.simplify(formal_adjoint_first_order(2*I*rho**2, -3*I*rho - 2*I*rho*S).subs(v, Hf*v)/Hf)
Sprime = sp.symbols('Sprime')
# solve T^(*h) v = 2 i rho (rho v' - 3/2 v - S' v)
sol = sp.solve(sp.Eq(Tfull_adj, 2*I*rho*(rho*sp.diff(v, rho) - sp.Rational(3, 2)*v - Sprime*v)), Sprime)[0]
assert sp.simplify(sol - (-sp.conjugate(S) - rho*sp.diff(Hf, rho)/Hf)) == 0
print("OK (c) S' = -S^(*h) - rho H^-1 H' : equals -S^(*h) at rho = 0 only; the rho^2 term is not in rho^3 Diff^1_b")
