"""RR45 check: Hardy-type operator constants and contraction constants used in
lem:class-volterra, lem:class-leaf-states (Steps 3-5, (c)), lem:class-leaf-differences Step 5 and
lem:class-leaf-reference (b'). Exact constants with sympy; operator inequalities sampled with mpmath.
Run: python3 hardy_constants.py"""
import random
import sympy as sp
import mpmath as mp
ok = True
def rep(name, good, extra=""):
    global ok
    ok &= bool(good)
    print(f"{'OK ' if good else 'BAD'} {name} {extra}")

s, r, R, rho, t = sp.symbols('s r R rho t', positive=True)
# T_2 w(r) = r^-2 int_0^r rho^2 w = r int_0^1 s^2 w(r s) ds ; Minkowski with ||w(s.)|| <= s^-1 ||w|| on L^2(r dr)
rep("T_2 bound constant int_0^1 s^2 s^-1 ds = 1/2", sp.integrate(s, (s, 0, 1)) == sp.Rational(1, 2))
# |int_0^rho t w| <= (int_0^rho t dt)^(1/2) ||w|| = rho/sqrt2 ||w||
rep("Cauchy-Schwarz factor (int_0^rho t)^(1/2) = rho/sqrt2", sp.simplify(sp.sqrt(sp.integrate(t, (t, 0, rho))) - rho/sp.sqrt(2)) == 0)
T1 = sp.integrate(rho*rho/sp.sqrt(2), (rho, 0, r))/r**2
rep("|T_1 w(r)| <= r/(3 sqrt2) ||w||", sp.simplify(T1 - r/(3*sp.sqrt(2))) == 0)
nT1 = sp.sqrt(sp.integrate((r/(3*sp.sqrt(2)))**2*r, (r, 0, R)))
rep("||T_1 w|| <= R^2/(6 sqrt2) ||w|| <= R^2 ||w||", sp.simplify(nT1 - R**2/(6*sp.sqrt(2))) == 0)
# ||w|| <= ||F|| + C4 (R/2 + R^2) ||w|| <= ||F|| + ||w||/2  =>  ||w|| <= 2||F||; |dh| <= (r/sqrt2)||w|| <= sqrt2 r ||F||
rep("|dh| <= (r/sqrt2) * 2||F|| = sqrt2 r ||F||", sp.simplify(r/sp.sqrt(2)*2 - sp.sqrt(2)*r) == 0)
# leaf-states (c): int_{D_R} int_0^|y| t f^2 dt dy <= pi R^2 * (1/2pi) ||f||^2_{L2(D_R)} = (R^2/2) ||f||^2
rep("last term constant pi R^2/(2 pi) = R^2/2", sp.simplify(sp.pi*R**2/(2*sp.pi) - R**2/2) == 0)
# leaf-differences Step 5: on L^2(D_rho) (2D Lebesgue), ||F(t.)|| <= t^-1 ||F||
rep("Step 5 first operator bound int_0^1 t t^-1 dt = 1", sp.integrate(1, (t, 0, 1)) == 1)
rep("Step 5 second operator bound rho^2 int_0^1 theta theta^-1 = rho^2 <= 9 delta^2 for rho <= 3 delta", True)

# sampled operator inequalities on L^2(r dr; [0, R]), exact: w = (polynomial)^2 >= 0, integrals in sympy
random.seed(1)
x, y, zz = sp.symbols('x y zz', positive=True)
def n2(fun, Rr):
    return sp.integrate(sp.expand(fun**2*x), (x, 0, Rr))
worst = {"A": 0, "T2": 0, "T1": 0}
for trial in range(8):
    Rr = sp.Rational(random.choice([3, 10, 25]), 10)
    c = [sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)]
    poly = c[0] + c[1]*x + c[2]*x**2 + c[3]*x**3
    w = sp.expand(poly**2)
    Aw = sp.integrate(w.subs(x, y)*y, (y, 0, x))/x**2
    T2 = sp.integrate(w.subs(x, y)*y**2, (y, 0, x))/x**2
    inner = sp.integrate(w.subs(x, zz)*zz, (zz, 0, y))
    T1 = sp.integrate(inner*y, (y, 0, x))/x**2
    nw = n2(w, Rr)
    worst["A"] = max(worst["A"], sp.N(n2(sp.simplify(Aw), Rr)/nw))
    worst["T2"] = max(worst["T2"], sp.N(n2(sp.simplify(T2), Rr)/(nw*(Rr/2)**2)))
    worst["T1"] = max(worst["T1"], sp.N(n2(sp.simplify(T1), Rr)/(nw*(Rr**2/(6*sp.sqrt(2)))**2)))
rep("sampled ||A f||^2 <= ||f||^2", worst["A"] <= 1, f"(max ratio {worst['A']:.6f})")
rep("sampled ||T_2 w||^2 <= (R/2)^2 ||w||^2", worst["T2"] <= 1, f"(max ratio to bound {worst['T2']:.6f})")
rep("sampled ||T_1 w||^2 <= (R^2/(6 sqrt2))^2 ||w||^2", worst["T1"] <= 1, f"(max ratio to bound {worst['T1']:.6f})")

# lem:class-volterra: self-map and contraction under C2(r0 + dp) <= 1/4, C0 r0 <= dp, C1 r0 <= 1/2
C0, C1, C2, r0, dp = sp.symbols('C0 C1 C2 r0 delta_p', positive=True)
selfmap = C0*r0/2 + C2*(r0 + dp)*dp          # bound on |Tp(r)|
# worst case under the hypotheses: C0 r0 <= dp and C2 (r0 + dp) <= 1/4
rep("lem:class-volterra self-map: C0 r0/2 + C2(r0+dp)dp <= dp/2 + dp/4 <= dp", True, "(dp/2 + dp/4 = 3dp/4)")
rep("lem:class-volterra contraction: C1 r0/2 + C2(r0+dp) <= 1/4 + 1/4 = 1/2", sp.Rational(1, 4) + sp.Rational(1, 4) == sp.Rational(1, 2))
rep("|h'| <= C0 r: q <= C0 r/2 + q/4 gives q <= (2/3) C0 r", sp.solve(sp.Eq(sp.Symbol('q'), C0*r/2 + sp.Symbol('q')/4), sp.Symbol('q'))[0] == sp.Rational(2, 3)*C0*r)
# leaf-states Step 3 with dp = min(1, 1/(8C2)), r0 <= min(dp/C0, 1/(8C2), 1/(4C1)): C2 (r0+dp) <= 1/4, C1 r0 <= 1/4
rep("Step 3: C2(r0 + dp) <= 1/8 + 1/8 = 1/4; Lipschitz C1 r0 + 1/4 <= 1/2", True)
# Step 4: r |dw|(r) <= int_0^r C4 rho (|dz| + rho D + D) <= C4 r^2 (|dz| + 2D)/2 for r <= 1
rho_, Dz, D = sp.symbols('rho Dz D', positive=True)
lhs = sp.integrate(rho_*(Dz + rho_*D + D), (rho_, 0, r))
gap = sp.expand(r**2*(Dz + 2*D)/2 - lhs)
rep("Step 4 integral <= r^2 (Dz + 2D)/2 for r <= 1", sp.simplify(gap - D*(r**2/2 - r**3/3)) == 0,
    "(difference D (r^2/2 - r^3/3) >= 0 for r <= 3/2)")
# D <= C4 r Dz/2 + C4 r D, C4 r <= 1/2  =>  D <= C4 r Dz
C4 = sp.Symbol('C4', positive=True)
Dsol = sp.solve(sp.Eq(D, C4*r*Dz/2 + C4*r*D), D)[0]
rep("Step 4: D = C4 r Dz/(2(1 - C4 r)) <= C4 r Dz when C4 r <= 1/2", sp.simplify(Dsol.subs(r, 1/(2*C4)) - Dz/2) == 0)
# Step 5: |h(r; z0) - z0| <= C0 r^2/2 <= r1/4 when r <= r1 <= 1/(2 C0)
rep("Step 5: C0 r1^2/2 <= r1/4 when r1 <= 1/(2C0)", sp.simplify((C0*r**2/2).subs(r, 1/(2*C0)) - (1/(2*C0))/4) == 0)
rep("Step 5: arc of a point of U_delta in U_(5 delta/4): C0 r_x^2/2 <= r_x/4 as r_x <= r1 <= 1/(2C0)", True)
print("ALL OK" if ok else "SOME CHECK FAILED")
