"""RR23 check: lem:iii-c-1-1 (eq:iii-c-1-4, eq:iii-c-1-5) and the Tangherlini variant below it.
Run: python3 corner.py
"""
import sympy as sp

r0, rI, C, m0 = sp.symbols('rho0 rhoI Cprime m0', positive=True)
X0 = lambda F: r0 * sp.diff(F, r0)
XI = lambda F: rI * sp.diff(F, rI)

x1 = 2 - 1 / r0
R = 1 / (r0 * rI)
t = x1 + R
tstar = t - R + C - 8 * m0 / R
rho = 1 / R

# eq:iii-c-1-4: V := rho0 (X0 - XI) has V t* = 1, V rho = 0; W := XI + 8 m0 rho0^2 rhoI (X0 - XI) has W t* = 0, W rho = rho
V = lambda F: r0 * (X0(F) - XI(F))
W = lambda F: XI(F) + 8 * m0 * r0**2 * rI * (X0(F) - XI(F))
assert sp.simplify(V(tstar) - 1) == 0 and sp.simplify(V(rho)) == 0
assert sp.simplify(W(tstar)) == 0 and sp.simplify(W(rho) - rho) == 0
print("eq:iii-c-1-4 OK")

# eq:iii-c-1-5 and the Tangherlini variant: d0, d1 determined by their action on x1 and |x|
for fsym in (sp.Integer(1), sp.Function('f')(R)):
    d0 = lambda F: -(fsym / 2) * r0 * rI * XI(F)
    d1 = lambda F: r0 * (X0(F) - XI(F) + (fsym / 2) * rI * XI(F))
    assert sp.simplify(d0(x1)) == 0 and sp.simplify(d0(R) - fsym / 2) == 0
    assert sp.simplify(d1(x1) - 1) == 0 and sp.simplify(d1(R) + fsym / 2) == 0
print("eq:iii-c-1-5 and its f-variant OK")

# x^1 <= 1 on U: x1 = t* - C' + 8 m0/|x| <= T0 - C' + 2 R1 = 1 for |x| >= 4 R1, m0 = R1^2
R1 = sp.symbols('R1', positive=True)
T0 = C + 1 - 2 * R1
print("bound at |x| = 4R1:", sp.simplify(T0 - C + 8 * R1**2 / (4 * R1)))
# the (tau, rho) and (t0, rho) charts of the proof
tau, rr = sp.symbols('tau rho', positive=True)
rI_tau = 1 - tau + 2 * rr
assert sp.simplify(((2 - (tau / rr - 1 / rr)) * rr) - rI_tau) == 0  # x1 = t - |x| = (tau-1)/rho
print("chart relations OK")
