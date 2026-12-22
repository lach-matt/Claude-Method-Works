#!/usr/bin/env python3
"""RR18 evidence for the findings (sympy, exact).

M1  prop:np-10-13 (i): with trace weight 1 the parameter is e' = (3e-1)/2, which is
    negative only for e < 1/3; for e in (1/3, 1) the inner product B is positive definite.
n1  prop:np-10-79 (i): for the unrescaled Hamilton field H_G, rho^-1 H_G rho = xi f'(r_h),
    while rho^-1 (rho H_G) rho = H_G rho = f'(r_h)  (rho = 1/xi).
n2  lem:iv4-1-2: S-bar^C = h^-1 M of prop:np-10-21 (i) is not constant in the Cartesian
    frame dt_*, dx^1..dx^4 (it depends on x-hat); its spectrum is constant.
"""
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------------- M1 ----------------
e, ep = sp.symbols('e ep', real=True)
# weight 1 * (1 - e) must equal weight 2/3 * (1 - e')
sol = sp.solve(sp.Eq(1 - e, sp.Rational(2, 3) * (1 - ep)), ep)[0]
check("e' = (3e-1)/2", sp.simplify(sol - (3*e - 1)/2) == 0)
# B = g^-1 - (1+e')G(c)^-1 c# (x) c#, 4+1 Minkowski, c = dt (G(c) = -1); B = diag(e', 1, 1, 1, 1)
def B_of(epv):
    ginv = sp.diag(-1, 1, 1, 1, 1)
    csharp = ginv * sp.Matrix([1, 0, 0, 0, 0])
    Gc = (sp.Matrix([1, 0, 0, 0, 0]).T * ginv * sp.Matrix([1, 0, 0, 0, 0]))[0]
    return ginv - (1 + epv) / Gc * csharp * csharp.T
for ev in [sp.Rational(0), sp.Rational(1, 102400), sp.Rational(1, 4), sp.Rational(1, 3),
           sp.Rational(1, 2), sp.Rational(9, 10)]:
    epv = (3*ev - 1) / 2
    eig = list(B_of(epv).eigenvals().keys())
    print(f"     e = {ev}: e' = {epv}, eigenvalues of B: {sorted(eig)}")
check("e = 1/2 gives e' = 1/4 > 0 and B positive definite",
      all(x > 0 for x in B_of(sp.Rational(1, 4)).eigenvals()))
check("e = 1/3 gives e' = 0 and B degenerate", 0 in B_of(sp.Integer(0)).eigenvals())
check("e = 1/102400 (the constant e_C) gives B indefinite",
      min(B_of((3*sp.Rational(1, 102400) - 1) / 2).eigenvals()) < 0)

# ---------------- n1 ----------------
t, r, m, xi, zt, zr = sp.symbols('t r m xi zeta_t zeta_r', positive=True)
f = 1 - m / r**2
gtt, gtr, grr = -1 - m / r**2, m / r**2, f
G = gtt*zt**2 + 2*gtr*zt*zr + grr*zr**2
# H_G = dG/dzeta . d_x - dG/dx . d_zeta ; act on a function of (r, zeta) only (stationary)
def H(F):
    return (sp.diff(G, zt)*sp.diff(F, t) + sp.diff(G, zr)*sp.diff(F, r)
            - sp.diff(G, t)*sp.diff(F, zt) - sp.diff(G, r)*sp.diff(F, zr))
rh = sp.sqrt(m)
at = {zt: 0, zr: xi, r: rh}
rho = 1 / zr                     # rho_inf = xi^-1 at zeta = xi dr
fp = sp.diff(f, r).subs(r, rh)   # f'(r_h) = 2/r_h
v1 = sp.simplify((H(rho) / rho).subs(at))          # rho^-1 H_G rho (H_G unrescaled)
v2 = sp.simplify((rho * H(rho) / rho).subs(at))    # rho^-1 (rho H_G) rho = H_G rho
print("     rho^-1 H_G rho =", v1, "   rho^-1 (rho H_G) rho =", v2, "   f'(r_h) =", sp.simplify(fp))
check("base component of H_G at zeta = xi dr, r = r_h, has no d_r part",
      sp.simplify(sp.diff(G, zr).subs(at)) == 0)
check("rho^-1 (rho H_G) rho = f'(r_h) = 2/r_h", sp.simplify(v2 - 2/rh) == 0)
check("rho^-1 H_G rho = xi f'(r_h), not f'(r_h)", sp.simplify(v1 - xi*fp) == 0)

# ---------------- n2 ----------------
v, h = sp.symbols('v h', positive=True)
def M_cart(xhat):
    """M of prop:np-10-21 (i) as a matrix on the coefficient vector (w_t*, w_1..w_4)."""
    xh = sp.Matrix(xhat)
    # basis covectors: dt_*, dx^1..dx^4; dr = xhat . dx; r d(omega) = projection orthogonal to xhat
    P = xh * xh.T                     # projection onto dr
    Q = sp.eye(4) - P                 # projection onto r d(omega)
    Mm = sp.zeros(5, 5)
    # M(dt_*) = (1-e)(1-v) dt_*
    Mm[0, 0] = (1 - e) * (1 - v)
    # M(dr) = 2(1-v) dr + (1 - e v) dt_*  ;  M = (1-v) on r d(omega)
    # on the dx-block: 2(1-v) P + (1-v) Q ; dt_*-row picks (1 - e v) times the dr-component
    Mm[1:, 1:] = 2*(1 - v)*P + (1 - v)*Q
    for i in range(4):
        Mm[0, 1 + i] = (1 - e*v) * xh[i]
    return Mm
M1 = M_cart([1, 0, 0, 0])
M2 = M_cart([0, 1, 0, 0])
check("M in the Cartesian frame differs at two directions x-hat", sp.simplify(M1 - M2) != sp.zeros(5, 5))
s1 = sorted(M1.eigenvals(multiple=True), key=str)
s2 = sorted(M2.eigenvals(multiple=True), key=str)
check("its spectrum is the same at both", [sp.simplify(a - b) for a, b in zip(s1, s2)] == [0]*5)
print("     spectrum of M:", sp.factor(M1.charpoly().as_expr()))

print("ALL OK" if ok else "SOME CHECK FAILED")
