# Model of a grazing transport across the face {u=0}: w*d_u q + d_v q = 0, w = theta^2 >= 0.
# Characteristics: u - w v = const, w = const. Data on u=0: q(0,v,w) = Q(v,w).
# For s := u - w v <= 0 the ray entered through u = 0 at v_e = -s/w, so q = Q(-s/w, w).
import sympy as sp
s, w, v = sp.symbols('s w v', real=True)
def F_from(Q):  # value of the solution in terms of (s, w)
    return sp.simplify(Q.subs(v, -s/w))
tests = {'Q=1': sp.Integer(1), 'Q=w*v (deg 1 in v at order w^1)': w*v,
         'Q=w*v**2 (deg 2 at order w^1)': w*v**2, 'Q=v (deg 1 at order w^0)': v,
         'Q=w**2*v**2 (deg 2 at order w^2)': w**2*v**2}
for name, Q in tests.items():
    F = F_from(Q)
    print(f"{name:36s} -> q = {F}   smooth at (s,w)=(0,0): {not F.has(1/w) and sp.denom(sp.together(F)).free_symbols.isdisjoint({w})}")
# transverse speed of the face's grazing family: g^{-1}(du, du_A) ~ w (prop:class-separation (a): -1+cos(beta) ~ -beta^2/2)
