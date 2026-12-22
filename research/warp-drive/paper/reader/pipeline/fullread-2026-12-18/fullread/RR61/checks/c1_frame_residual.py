"""RR61 check 1: lem:tl5-hfphi-frame and the J = empty formula of lem:tl5-hfphi-residual (a).

Exact (sympy).  Frame F = (E0, E1, e_x, e_1, e_2) is k-orthonormal; components in F are coordinates.
Checks
  * l = e4hat = sqrt(c) Om (E0 + E1) equals (|T|/sqrt2) E_+, nhat = (E0 - E1)/(2 sqrt(c) Om) equals (sqrt2/|T|) E_-,
    with |T| = 2 sqrt(c) Om;
  * the components of rho*Ric in F^Phi and the identity eq:tl5-hfphi-identity;
  * the values of dv, du, dx - b du on F^Phi and the nonzero Y^Phi_MN at J = empty, whose squares give
    G^Phi_empty = rho^-1 (4|T|^-4 + |T|^4/4 + w (4|T|^-2 + |T|^2) + 5)^(1/2).
"""
import sympy as sp

c, Om, w, rho = sp.symbols('c Omega w rho', positive=True)
T = 2*sp.sqrt(c)*Om
E0 = sp.Matrix([1, 0, 0, 0, 0]); E1 = sp.Matrix([0, 1, 0, 0, 0])
ex = sp.Matrix([0, 0, 1, 0, 0]); e1 = sp.Matrix([0, 0, 0, 1, 0]); e2 = sp.Matrix([0, 0, 0, 0, 1])
Ep = (E0 + E1)/sp.sqrt(2); Em = (E0 - E1)/sp.sqrt(2)
FPhi = [Ep, Em, ex, e1, e2]
# orthonormality in k (Euclidean in F)
G = sp.Matrix(5, 5, lambda i, j: (FPhi[i].T*FPhi[j])[0])
assert sp.simplify(G - sp.eye(5)) == sp.zeros(5)
l = sp.sqrt(c)*Om*(E0 + E1)
nh = (E0 - E1)/(2*sp.sqrt(c)*Om)
assert sp.simplify(l - (T/sp.sqrt(2))*Ep) == sp.zeros(5, 1)
assert sp.simplify(nh - (sp.sqrt(2)/T)*Em) == sp.zeros(5, 1)

# rho*Ric(e_a,e_b) = f_ab on the frame (l, nhat, e_x, e_1, e_2); others zero
fll, fln, fnn, flx, fnx, fxx, f11, f22 = sp.symbols('f_ll f_ln f_nn f_lx f_nx f_xx f_11 f_22', real=True)
basis = [l, nh, ex, e1, e2]
Bm = sp.Matrix.hstack(*basis)            # columns: frame vectors in F coordinates
A = sp.zeros(5)                          # components of rho Ric in basis (l, nh, ex, e1, e2)
A[0, 0] = fll; A[0, 1] = A[1, 0] = fln; A[1, 1] = fnn
A[0, 2] = A[2, 0] = flx; A[1, 2] = A[2, 1] = fnx
A[2, 2] = fxx; A[3, 3] = f11; A[4, 4] = f22
Binv = Bm.inv()
AF = sp.simplify(Binv.T*A*Binv)          # components in F
P = sp.Matrix.hstack(*FPhi)
APhi = sp.simplify(P.T*AF*P)             # components in F^Phi
expect = {(0, 0): 2*fll/T**2, (0, 1): fln, (1, 1): T**2*fnn/2, (0, 2): sp.sqrt(2)*flx/T, (1, 2): T*fnx/sp.sqrt(2),
          (2, 2): fxx, (3, 3): f11, (4, 4): f22}
for i in range(5):
    for j in range(5):
        e = expect.get((i, j), expect.get((j, i), 0))
        assert sp.simplify(APhi[i, j] - e) == 0, (i, j, APhi[i, j], e)
# identity with f_lx = sqrt(w) ftilde_lx, f_nx = sqrt(w) ftilde_nx
tlx, tnx = sp.symbols('ft_lx ft_nx', real=True)
ssq = sum(APhi[i, j]**2 for i in range(5) for j in range(5)).subs({flx: sp.sqrt(w)*tlx, fnx: sp.sqrt(w)*tnx})
rhs = 4*fll**2/T**4 + 2*fln**2 + T**4*fnn**2/4 + w*(4*tlx**2/T**2 + T**2*tnx**2) + fxx**2 + f11**2 + f22**2
assert sp.simplify(ssq - rhs) == 0
print('eq:tl5-hfphi-identity: OK')

# J = empty: the forms dv^2, 4 Om^2 du dv, 4 Om^4 du^2, R e^-S dv (dx - b du), 2 Om^2 R e^-S du (dx - b du),
# (R^2 e^-2S/4) (dx - b du)^2 / w on F^Phi, symmetric products, with R e^-S e^-zeta = 2 sqrt(w).
zeta = sp.symbols('zeta', real=True)
# covectors from their values on (e4hat = l, e3hat = 2 Om^2 nhat, e_x = e^-zeta d_x, e_1, e_2)
e4h, e3h = l, 2*Om**2*nh
Bc = sp.Matrix.hstack(e4h, e3h, ex, e1, e2)
def covec(vals):                          # row vector a with a*Bc = vals
    return sp.Matrix([vals]) * Bc.inv()
dvF = covec([1, 0, 0, 0, 0]); duF = covec([0, 1, 0, 0, 0]); dxbF = covec([0, 0, sp.exp(-zeta), 0, 0])
dv = [sp.simplify((dvF*v)[0]) for v in FPhi]
du = [sp.simplify((duF*v)[0]) for v in FPhi]
dxb = [sp.simplify((dxbF*v)[0]) for v in FPhi]
assert sp.simplify(dv[0] - sp.sqrt(2)/T) == 0 and all(x == 0 for x in dv[1:])
assert sp.simplify(du[1] - T/(2*sp.sqrt(2)*Om**2)) == 0 and du[0] == 0 and all(x == 0 for x in du[2:])
assert sp.simplify(dxb[2] - sp.exp(-zeta)) == 0 and all(dxb[i] == 0 for i in (0, 1, 3, 4))
print('values of dv, du, dx - b du on F^Phi: OK')
ReS = 2*sp.sqrt(w)*sp.exp(zeta)          # R e^-S
def sym(a, b):
    return sp.Matrix(5, 5, lambda i, j: (a[i]*b[j] + a[j]*b[i])/2)
forms = [sym(dv, dv), 4*Om**2*sym(du, dv), 4*Om**4*sym(du, du), ReS*sym(dv, dxb), 2*Om**2*ReS*sym(du, dxb),
         (ReS**2/4)*sym(dxb, dxb)/w]
Y = sp.zeros(5)
for F_ in forms:
    Y += F_.applyfunc(sp.Abs)
Y = Y/rho
Y[3, 3] = 1/rho; Y[4, 4] = 1/rho          # replaced slots (e_1,e_1), (e_2,e_2)
Y = sp.simplify(Y)
expectY = {(0, 0): 2/(T**2*rho), (0, 1): 1/rho, (1, 1): T**2/(2*rho), (0, 2): sp.sqrt(2)*sp.sqrt(w)/(T*rho),
           (1, 2): T*sp.sqrt(w)/(sp.sqrt(2)*rho), (2, 2): 1/rho, (3, 3): 1/rho, (4, 4): 1/rho}
for i in range(5):
    for j in range(5):
        e = expectY.get((i, j), expectY.get((j, i), 0))
        assert sp.simplify(Y[i, j] - e) == 0, (i, j, Y[i, j], e)
G0 = sp.sqrt(sum(Y[i, j]**2 for i in range(5) for j in range(5)))
G0claim = (4/T**4 + T**4/4 + w*(4/T**2 + T**2) + 5)**sp.Rational(1, 2)/rho
assert sp.simplify(G0**2 - G0claim**2) == 0
print('G^Phi_empty formula: OK')
# du(E_-) value as printed
assert sp.simplify(du[1] - T/(2*sp.sqrt(2)*Om**2)) == 0
print('all checks of c1 passed')
