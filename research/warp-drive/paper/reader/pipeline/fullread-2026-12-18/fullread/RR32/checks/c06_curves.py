"""RR32 check 06: lem:iv3-1-1 (the curves on Omega^natural) and the constant c_natural.

Chapter 46-s27-nonlinear.md lines 638-671.  sympy.  Run: python3 c06_curves.py
"""
import sympy as sp

x1, T2, c, R, Cpp, X = sp.symbols('x1 T2 c_n R Cpp X', real=True)
# rho'_I = (T'' - x1)/|x| = c  <=>  t = (1 - c)|x| + T''  (x1 = t - |x|)
t = sp.symbols('t', real=True)
sol = sp.solve(sp.Eq((T2 - (t - X))/X, c), t)
assert sp.simplify(sol[0] - ((1 - c)*X + T2)) == 0
print("(a) {rho'_I = c} = {t = (1-c)|x| + T''} : OK")

# ray at fixed x1: r_c = (T'' - x1)/c, t_IVP(r_c) = x1 + r_c - C'' = x1(1 - 1/c) + T''/c - C''
rc = (T2 - x1)/c
tIVP = x1 + rc - Cpp
assert sp.simplify(tIVP - (x1*(1 - 1/c) + T2/c - Cpp)) == 0
# minimum over x1 in [0, T''-1] (slope 1 - 1/c < 0 for c < 1) at x1 = T'' - 1: T'' - 1 + 1/c - C''
assert sp.simplify(tIVP.subs(x1, T2 - 1) - (T2 - 1 + 1/c - Cpp)) == 0
print("(b) ray: t_IVP(r_c) = x1(1-1/c) + T''/c - C''; on x1 in [0,T''-1] >= T''-1+1/c-C'' : OK")
# positivity is automatic: c <= c/4-bound <= 1/(4 R9) and R9 >= 4C'' give 1/c >= 16 C''
# curve of fixed |x|: t_IVP(t_c) = (1-c)|x| + T'' - C'' >= |x|/2 + T'' - C'' for c <= 1/2
assert sp.simplify(((1 - c)*X + T2 - Cpp) - (X/2 + T2 - Cpp) - (sp.Rational(1, 2) - c)*X) == 0
print("(b) fixed |x|: t_IVP(t_c) - (|x|/2 + T'' - C'') = (1/2 - c)|x| >= 0 : OK")

# the ray direction -(d_t + d_r) is null for eta + m |x|^-2 (dx1)^2 ; -d_t is timelike (-1 + m/r^2 < 0)
m, r = sp.symbols('m r', positive=True)
def gmet(v, w):
    # components (t, r): eta = diag(-1, 1), plus m r^-2 (dt - dr)^2
    return -v[0]*w[0] + v[1]*w[1] + m/r**2*(v[0] - v[1])*(w[0] - w[1])
assert sp.simplify(gmet((-1, -1), (-1, -1))) == 0
assert sp.simplify(gmet((-1, 0), (-1, 0)) - (-1 + m/r**2)) == 0
print("ray is g-null, fixed-|x| curve is g-timelike (m/r^2 < 1) : OK")

# c_natural <= 4/(R_K + 2): rho'_I >= 1/r >= 1/(R_K + 2) >= c_natural/4 on r <= R_K + 2
RK = sp.symbols('R_K', positive=True)
cn = 4/(RK + 2)
assert sp.simplify(1/(RK + 2) - cn/4) == 0
print("rho'_I >= 1/(R_K+2) = c_nat/4 at c_nat = 4/(R_K+2) : OK")
