#!/usr/bin/env python3
"""RR57 checks (sympy, exact): the frame of def:tl5-hf-frame and lem:tl5-hf-khat; the volume
element of the double-null metric; the closed form eq:tl5-hf-residual of lem:tl5-hf-residual (b),
the norms of its last two tensors, and K_ab(x) of (c).  Exits 1 on a failure."""
import sympy as sp

fails = 0
def ok(name, cond):
    global fails
    print(("OK   " if cond else "FAIL ") + name)
    if not cond:
        fails += 1

# ---- frame and the two norms ------------------------------------------------
c, Om = sp.symbols('c Omega', positive=True)
# null pair with g(e3,e4) = -2 Om^2 (so that |T| = 2 sqrt(c) Om); work in the k-hat frame e0, e1
e0 = sp.Matrix([1, 0]); e1 = sp.Matrix([0, 1])
eta = sp.diag(-1, 1)
e4 = Om * (e0 + e1); e3 = Om * (e0 - e1)          # e0 = (e3+e4)/(2 Om), e1 = (e4-e3)/(2 Om)
g = lambda a, b: (a.T * eta * b)[0]
ok("g(e3,e4) = -2 Om^2, e3, e4 null", sp.simplify(g(e3, e4) + 2*Om**2) == 0 and g(e3, e3) == 0 and g(e4, e4) == 0)
T = e4 + c * e3
ok("|T| = 2 sqrt(c) Om", sp.simplify(-g(T, T) - 4*c*Om**2) == 0)
E0 = T / (2*sp.sqrt(c)*Om); E1 = (e4 - c*e3) / (2*sp.sqrt(c)*Om)
ok("E0, E1 orthonormal, g(E0,E0) = -1",
   all(sp.simplify(x) == 0 for x in (g(E0, E0) + 1, g(E1, E1) - 1, g(E0, E1))))
ok("e4 = sqrt(c) Om (E0+E1), e3 = (Om/sqrt c)(E0-E1)",
   sp.simplify(e4 - sp.sqrt(c)*Om*(E0 + E1)) == sp.zeros(2, 1)
   and sp.simplify(e3 - Om/sp.sqrt(c)*(E0 - E1)) == sp.zeros(2, 1))
beta = sp.log(1/sp.sqrt(c))
chb = (sp.exp(beta) + sp.exp(-beta))/2; shb = (sp.exp(beta) - sp.exp(-beta))/2
ok("E0 = ch(b) e0 + sh(b) e1, E1 = sh(b) e0 + ch(b) e1, e^b = c^(-1/2), ch b = (1+c)/(2 sqrt c)",
   (E0 - (chb*e0 + shb*e1)).applyfunc(sp.simplify) == sp.zeros(2, 1)
   and (E1 - (shb*e0 + chb*e1)).applyfunc(sp.simplify) == sp.zeros(2, 1)
   and sp.simplify(chb - (1 + c)/(2*sp.sqrt(c))) == 0)
Mx = sp.Matrix.hstack(E0, E1)
sv = [sp.simplify(s) for s in (Mx.T * Mx).eigenvals()]
ok("singular values of the frame change: c^(-1/2), c^(1/2) (squares 1/c, c)",
   set(sp.simplify(s) for s in sv) == {1/c, c})

# ---- volume element of g3 ------------------------------------------------------
u, v, x = sp.symbols('u v x', real=True)
W, z, b = sp.symbols('W zeta b', real=True)
G3 = sp.Matrix([[sp.exp(2*z)*b**2, -2*sp.exp(2*W), -sp.exp(2*z)*b],
                [-2*sp.exp(2*W), 0, 0],
                [-sp.exp(2*z)*b, 0, sp.exp(2*z)]])     # coordinates (u, v, x)
ok("det g3 = -4 Om^4 e^(2 zeta)", sp.simplify(G3.det() + 4*sp.exp(4*W)*sp.exp(2*z)) == 0)

# ---- the residual in closed form ------------------------------------------------
R, P, Q, s = sp.symbols('R P Q s', positive=True)
fll, fln, fnn, flx, fnx, fxx, f11, f22, rho = sp.symbols('f_ll f_ln f_nn f_lx f_nx f_xx f_11 f_22 rho')
xs = sp.symbols('x', real=True)
w = 1 - xs**2; S = P + Q; bb = w*s; Om2 = sp.exp(2*W)
zeta = sp.log(R) - S - sp.log(4*w)/2
A = sp.log(R) + P + sp.log((1 + xs)/2)/2
B = sp.log(R) + Q + sp.log((1 - xs)/2)/2
# coordinates (u, v, x, phi1, phi2); 1-forms as row vectors
du = sp.Matrix([[1, 0, 0, 0, 0]]); dv = sp.Matrix([[0, 1, 0, 0, 0]]); dx = sp.Matrix([[0, 0, 1, 0, 0]])
dp1 = sp.Matrix([[0, 0, 0, 1, 0]]); dp2 = sp.Matrix([[0, 0, 0, 0, 1]])
sym = lambda a, b_: (a.T*b_ + b_.T*a)/2      # the product ab := (a(x)b + b(x)a)/2 of the paper
# dual coframe of (l, n-hat, e_x, e_1, e_2)
th = {'l': dv, 'n': 2*Om2*du, 'x': sp.exp(zeta)*(dx - bb*du), '1': sp.exp(A)*dp1, '2': sp.exp(B)*dp2}
f = {('l', 'l'): fll, ('l', 'n'): fln, ('n', 'n'): fnn, ('l', 'x'): flx, ('n', 'x'): fnx, ('x', 'x'): fxx,
     ('1', '1'): f11, ('2', '2'): f22}
rhoRic = sp.zeros(5, 5)
for (a, b_), val in f.items():
    rhoRic += (1 if a == b_ else 2) * val * sym(th[a], th[b_])
# the closed form, with ftilde_lx = f_lx/sqrt(w), ftilde_nx = f_nx/sqrt(w)
ftlx, ftnx = flx/sp.sqrt(w), fnx/sp.sqrt(w)
gam0 = dx.T*dx/(4*w) + (1 + xs)/2*dp1.T*dp1 + (1 - xs)/2*dp2.T*dp2
K12 = (1 + xs)/2*dp1; K34 = (1 - xs)/2*dp2
D1 = sp.exp(2*P)*f11 - sp.exp(-2*S)*fxx; D2 = sp.exp(2*Q)*f22 - sp.exp(-2*S)*fxx
closed = (fll*dv.T*dv + 4*Om2*fln*sym(du, dv) + 4*Om2**2*fnn*du.T*du
          + R*sp.exp(-S)*sym(ftlx*dv + 2*Om2*ftnx*du, dx - bb*du)
          + R**2*sp.exp(-2*S)/4*fxx*(4*gam0 - 2*s*sym(du, dx) + w*s**2*du.T*du)
          + 2*R**2*(K12.T*K12*D1/(1 + xs) + K34.T*K34*D2/(1 - xs)))
diff = (rhoRic - closed).applyfunc(lambda e: sp.simplify(sp.expand(e)))
ok("eq:tl5-hf-residual reproduces rho Ric = sum f_ab theta^a theta^b (|x| < 1)", diff == sp.zeros(5, 5))
# norms of the last two tensors in the k-norm (= g on the leaf): |W| = rho^-1 (1+x) e^-2P, rho^-1 (1-x) e^-2Q
n1 = 2*R**2*(sp.exp(-A)*(1 + xs)/2)**2 / rho          # |K12^flat|^2 = ((1+x)/2)^2 e^(-2A)
n2 = 2*R**2*(sp.exp(-B)*(1 - xs)/2)**2 / rho
ok("|W_7| = rho^-1 (1+x) e^(-2P), |W_8| = rho^-1 (1-x) e^(-2Q)",
   sp.simplify(n1 - (1 + xs)*sp.exp(-2*P)/rho) == 0 and sp.simplify(n2 - (1 - xs)*sp.exp(-2*Q)/rho) == 0)

# ---- K_ab(x) on S^3 and K12^flat --------------------------------------------------
X = sp.symbols('X1:5', real=True)
xf = X[0]**2 + X[1]**2 - X[2]**2 - X[3]**2              # x = cos 2 theta
K = lambda a, b_, F: X[a]*sp.diff(F, X[b_]) - X[b_]*sp.diff(F, X[a])
vals = {(0, 1): 0, (2, 3): 0, (0, 2): -4*X[0]*X[2], (0, 3): -4*X[0]*X[3], (1, 2): -4*X[1]*X[2], (1, 3): -4*X[1]*X[3]}
ok("K_ab(x): K12 = K34 = 0, K13 = -4X1X3, K14 = -4X1X4, K23 = -4X2X3, K24 = -4X2X4",
   all(sp.expand(K(a, b_, xf) - val) == 0 for (a, b_), val in vals.items()))
th_, p1 = sp.symbols('vartheta phi1', real=True)
X1, X2 = sp.cos(th_)*sp.cos(p1), sp.cos(th_)*sp.sin(p1)
k12 = sp.simplify(X1*sp.diff(X2, p1) - X2*sp.diff(X1, p1))   # dphi1-coefficient of X1 dX2 - X2 dX1
ok("K12^flat = ((1+x)/2) dphi1 with x = cos 2 theta", sp.simplify(k12 - (1 + sp.cos(2*th_))/2) == 0)

print("failures:", fails)
raise SystemExit(1 if fails else 0)
