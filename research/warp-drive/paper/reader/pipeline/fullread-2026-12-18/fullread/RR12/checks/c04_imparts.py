"""RR12 check 04: lem:ii-f-3-2 -- Q_0 for mu_b, Re/Im conventions, Im(-1/2 x^2 D^2), the density correction
-4 hhat xi_ch, and the identity -2 h^2 R^-1 R d_R = -2 hhat R(1+hhat) V_1 (no factor i).
Operators act on a test function; S_0 replaced by a real scalar s (its own adjoint part).  sympy, exact."""
import sympy as sp
ok = True
def check(name, expr):
    global ok
    e = sp.simplify(expr)
    good = (e == 0)
    ok &= bool(good)
    print(("PASS " if good else "FAIL ") + name + ("" if good else f"  residual={e}"))

R, x, h = sp.symbols('R x h', positive=True)
c, s = sp.symbols('c s', real=True)
f = sp.Function('f')(R)
RdR = lambda w: R*sp.diff(w, R)
# adjoint for mu_b = dR/R: (R d_R)* = -R d_R ; multiplication operators self-adjoint (real)
Y = lambda w: -2/R*(RdR(w) + (c + s)*w)
Ystar = lambda w: -2*(-RdR(w/R) + (c + s)*w/R)          # (R^-1 (R d_R + c + s))* = (-R d_R + c + s) R^-1
ReY = lambda w: (Y(w) + Ystar(w))/2
check("Q_0 = Re Y = -R^-1 (1 + 2c + 2 Re S_0)", ReY(f) + (1 + 2*c + 2*s)*f/R)
check("1 + 2c = 4 at c = 3/2", (1 + 2*c).subs(c, sp.Rational(3, 2)) - 4)
# Im(A) := (A - A*)/(2i); Re(A) := (A + A*)/2. Im(iY) = Re Y; Re(iY) = -Im Y
Ya, Ys = sp.symbols('Y Ystar')   # formal: A = iY, A* = -i Y*
check("Im(iY) = Re Y", ((sp.I*Ya - (-sp.I*Ys))/(2*sp.I)) - (Ya + Ys)/2)
check("Re(iY) = -Im Y", ((sp.I*Ya + (-sp.I*Ys))/2) + (Ya - Ys)/(2*sp.I))
# F_I: D = x d_x, D* = -D for dx/x; (x^2 D^2)* = D^2 x^2 = x^2 (D+2)^2; Im(-1/2 x^2 D^2) = -i x^2 (D + 1)
g = sp.Function('g')(x)
D = lambda w: x*sp.diff(w, x)
A = lambda w: -sp.Rational(1, 2)*x**2*D(D(w))
Astar = lambda w: -sp.Rational(1, 2)*D(D(x**2*w))
check("D^2 x^2 = x^2 (D+2)^2", D(D(x**2*g)) - x**2*(D(D(g)) + 4*D(g) + 4*g))
check("Im(-1/2 x^2 D^2) = -i x^2 (D + 1)", (A(g) - Astar(g))/(2*sp.I) - (-sp.I*x**2*(D(g) + g)))
# symbol of h^2 * that with h D -> i xi : h^2 (-i) x^2 (D) -> -i x^2 h (i xi) = h x^2 xi
xi = sp.symbols('xi', real=True)
check("symbol h x^2 xi", (-sp.I*x**2*h*(sp.I*xi)) - h*x**2*xi)
# eq3-7 total
S = sp.symbols('ReS', real=True)
check("eq3-7: x^2 h (1 + c + Re S) xi - h x^2 (4 + 2 Re S), c = 3/2",
      ((1 + sp.Rational(3, 2) + S)*xi - (4 + 2*S)) - ((sp.Rational(5, 2) + S)*xi - (4 + 2*S)))
# density correction: [RD_R, R^-4] = 4i R^-4 ; [(RD_R)^2, R^-4] = 8i R^-4 RD_R - 16 R^-4
RD = lambda w: -sp.I*RdR(w)
check("[RD_R, R^-4] = 4i R^-4", RD(f/R**4) - RD(f)/R**4 - 4*sp.I*f/R**4)
check("[(RD_R)^2, R^-4] = 8i R^-4 RD_R - 16 R^-4", RD(RD(f/R**4)) - RD(RD(f))/R**4 - (8*sp.I*RD(f)/R**4 - 16*f/R**4))
n = sp.symbols('n', positive=True)
comm_n = sp.simplify((RD(RD(f*R**-n)) - RD(RD(f))*R**-n)*R**n)
check("dimension n: R^n[(RD_R)^2, R^-n] = 2n i RD_R - n^2", comm_n - (2*n*sp.I*RD(f) - n**2*f))
# correction -(1/2i) * 2n i h^2 R^-2 RD_R = -n h^2 R^-2 RD_R ; symbol with RD_R -> R zeta_R, zeta_R = xi_ch/h: -n hhat xi_ch
xc = sp.symbols('xi_c', real=True)
corr = -(1/(2*sp.I))*2*n*sp.I*h**2/R**2*(R*xc/h)
check("correction = -n hhat xi_ch", corr + n*(h/R)*xc)
# n2: V_1 = (h/(h+R)) R d_R ; -2 h^2 R^-1 R d_R (c+s) = -2 hhat R (1 + hhat) V_1 (c+s)
hh = h/R
V1 = lambda w: h/(h + R)*RdR(w)
check("-2h^2 R^-1 R d_R = -2 hhat R (1+hhat) V_1 (no i)", -2*h**2/R*RdR(f) - (-2*hh*R*(1 + hh)*V1(f)))
print("  with the printed factor i the two sides differ by the factor i:",
      sp.simplify((-2*hh*R*(1 + hh)*sp.I*V1(f))/(-2*h**2/R*RdR(f))))
# Lemma 3.2 (c): symbol of h(-2R^-1 R d_R) with h R d_R -> i(h+R) xi_ch : -2 i (1 + hhat) xi_ch
check("sigma(h(-2R^-1 R d_R)) = -2i(1+hhat) xi_ch", (-2/R*sp.I*(h + R)*xc) - (-2*sp.I*(1 + hh)*xc))
# R3 (ii): varpi^-1 (-y) sigma(Q_1) with sigma(Q_1) = -2(1+hhat) xi, varpi = rho' = hhat/(1+hhat)
y, xi2 = sp.symbols('y xi2', real=True)
check("(R3)(ii) varpi^-1(-y)sigma(Q_1) = 2 y xi (1+hhat)^2 R/h",
      ((1 + hh)/hh)*(-y)*(-2*(1 + hh)*xi2) - 2*y*xi2*(1 + hh)**2*R/h)
print("ALL PASS" if ok else "SOME FAIL")
