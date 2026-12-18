"""RR50 check 2.
(A) Sign conventions used by lem:loc-kid (a): with K(X,Y) = g(nabla_X n, Y), n future unit normal,
    H := Scal(gamma) + (tr K)^2 - |K|^2 = 2 Ein(n, n) and M_i := D_j K^j_i - D_i tr K = Ein(n, e_i).
    Test metric: g = -N^2 dt^2 + diag(e^{2a}, e^{2b}, e^{2c}) on R x R^3, a, b, c, N functions of (t, x, y)
    (3+1 is enough: Gauss-Codazzi signs do not depend on the dimension).
(B) The pair kappa = (-Y_s, N_s) of eq:racz-kid satisfies the first KID equation nabla_(i Y_j) = N K_ij on a vacuum
    round slice of the chart g = -q^2 f dvh^2 + 2 q dvh dR + R^2 dOmega_3^2, q = e^{psi(vh)}, f = 1 - mu/R^2,
    using G, kappa0 = kappa, Y0 of lem:racz-split-formulas (a), (b) and eq:racz-vacuum, and the equations
    of the proof of lem:loc-kid-space (b).
(C) Lie derivative components used in lem:loc-kid (c) and lem:loc-kid-space (b).
"""
import sympy as sp

# ---------------- (A)
t, x, y, z = sp.symbols('t x y z')
X = [t, x, y, z]
a = sp.Function('a')(t, x, y)
b_ = sp.Function('b')(t, x, y)
c = sp.Function('c')(t, x, y)
N = sp.Function('N')(t, x, y)
g = sp.diag(-N**2, sp.exp(2*a), sp.exp(2*b_), sp.exp(2*c))
gi = g.inv()
n = 4
Gam = [[[sp.expand(sum(gi[i, d]*(sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d]))
                       for d in range(n))/2) for k in range(n)] for j in range(n)] for i in range(n)]
def ric(Gm, X, n):
    R = sp.zeros(n, n)
    for j in range(n):
        for k in range(n):
            e = 0
            for i in range(n):
                e += sp.diff(Gm[i][j][k], X[i]) - sp.diff(Gm[i][i][j], X[k])
                for m in range(n):
                    e += Gm[i][i][m]*Gm[m][j][k] - Gm[i][k][m]*Gm[m][i][j]
            R[j, k] = sp.expand(e)
    return R
Ric = ric(Gam, X, n)
Scal4 = sp.expand(sum(gi[i, j]*Ric[i, j] for i in range(n) for j in range(n)))
Ein = Ric - Scal4*g/2
nvec = [1/N, 0, 0, 0]
Enn = sp.simplify(sum(nvec[i]*nvec[j]*Ein[i, j] for i in range(n) for j in range(n)))
Enx = sp.simplify(sum(nvec[i]*Ein[i, 1] for i in range(n)))
# spatial data
gs = g[1:, 1:]
gsi = gs.inv()
Xs = [x, y, z]
K = sp.Matrix(3, 3, lambda i, j: sp.diff(gs[i, j], t)/(2*N))   # K_ij = g(nabla_i n, e_j) for zero shift
Gs = [[[sp.expand(sum(gsi[i, d]*(sp.diff(gs[d, j], Xs[k]) + sp.diff(gs[d, k], Xs[j]) - sp.diff(gs[j, k], Xs[d]))
                      for d in range(3))/2) for k in range(3)] for j in range(3)] for i in range(3)]
Rs = ric(Gs, Xs, 3)
Scal3 = sp.expand(sum(gsi[i, j]*Rs[i, j] for i in range(3) for j in range(3)))
trK = sum(gsi[i, j]*K[i, j] for i in range(3) for j in range(3))
K2 = sum(gsi[i, k]*gsi[j, l]*K[i, j]*K[k, l] for i in range(3) for j in range(3) for k in range(3) for l in range(3))
H = Scal3 + trK**2 - K2
# D_j K^j_i: mixed tensor Km^j_i = gsi^{jk} K_ki
Km = gsi*K
def DKm(j, i):  # nabla_j K^j_i summed later
    return (sp.diff(Km[j, i], Xs[j]) + sum(Gs[j][j][m]*Km[m, i] for m in range(3))
            - sum(Gs[m][j][i]*Km[j, m] for m in range(3)))
M_x = sum(DKm(j, 0) for j in range(3)) - sp.diff(trK, x)
print('(A) H - 2 Ein(n,n)      =', sp.simplify(H - 2*Enn))
print('(A) M_x - Ein(n, d_x)   =', sp.simplify(M_x - Enx))

# ---------------- (B)
R, mu, tau = sp.symbols('R mu tau', positive=True)
psi = sp.Function('psi')
q = sp.exp(psi(tau + R))
f = 1 - mu/R**2
fp = 2*mu/R**3
psip = sp.diff(psi(tau + R), R)   # psi'(vh) at vh = tau + R
G = q*(2 - q*f)
Nl = (2/q - f)**sp.Rational(-1, 2)
Nkappa = (q*fp/2)*(q*f - 3) - psip
kappa0 = -Nkappa/(q*(2 - q*f)*sp.sqrt(2/q - f))
Y0 = (q*f - 1)/(q*R*sp.sqrt(2/q - f))
Ns = Nl/q
YsR = (1 - q*f)/G
YR = -YsR      # kappa = (-Y_s, N_s)
NN = Ns
eq_sum = sp.simplify(YR - NN*Y0*R)                                    # phi1phi1 + phi2phi2 components
eq_RR = sp.simplify(YR*sp.diff(G, R)/2 + G*sp.diff(YR, R) - NN*kappa0*G)  # RR component
print('(B) Y^R - N Y0 R            =', eq_sum)
print('(B) RR component residual   =', eq_RR)
qq = sp.symbols('qq', positive=True)   # qq stands for e^psi > 0
_e = (Ns*sp.sqrt(G)).subs(sp.exp(psi(tau + R)), qq)
print('(B) (N_s sqrt(G))^2 - 1     =', sp.simplify(sp.expand((Ns**2*G).subs(sp.exp(psi(tau + R)), qq)) - 1))
print('(B) N_s sqrt(G) - 1 (e^psi = qq > 0, where 2/qq - f > 0) =', sp.simplify(_e - 1))
print('(B) N_s^2 - G (Y_s^R)^2 - f =', sp.simplify(Ns**2 - G*YsR**2 - f))

# ---------------- (C) Lie derivatives
th, p1, p2, vv = sp.symbols('th p1 p2 v')
Gf = sp.Function('G')(R)
XR = sp.Function('XR')(R, th)
Xth = sp.Function('Xth')(R, th)
gam = sp.diag(Gf, R**2, R**2*sp.cos(th)**2, R**2*sp.sin(th)**2)
co = [R, th, p1, p2]
Yv = [XR, Xth, 0, 0]
L = sp.Matrix(4, 4, lambda i, j: sum(Yv[k]*sp.diff(gam[i, j], co[k]) + gam[k, j]*sp.diff(Yv[k], co[i])
                                     + gam[i, k]*sp.diff(Yv[k], co[j]) for k in range(4)))
print('(C) (L_Y gamma)_p1p1/2 =', sp.simplify(L[2, 2]/2), ' expected R cos^2 XR - R^2 sc Xth')
print('(C) (L_Y gamma)_p2p2/2 =', sp.simplify(L[3, 3]/2))
print('(C) (L_Y gamma)_Rth/2  =', sp.simplify(L[0, 1]/2))
print('(C) (L_Y gamma)_RR/2   =', sp.simplify(L[0, 0]/2))
# Tangherlini, X = X^v(v,R,th) d_v
Xv = sp.Function('Xv')(vv, R, th)
ft = sp.Function('f')(R)
gT = sp.zeros(5, 5)
cT = [vv, R, th, p1, p2]
gT[0, 0] = -ft; gT[0, 1] = gT[1, 0] = 1; gT[2, 2] = R**2; gT[3, 3] = R**2*sp.cos(th)**2; gT[4, 4] = R**2*sp.sin(th)**2
XT = [Xv, 0, 0, 0, 0]
LT = sp.Matrix(5, 5, lambda i, j: sum(XT[k]*sp.diff(gT[i, j], cT[k]) + gT[k, j]*sp.diff(XT[k], cT[i])
                                      + gT[i, k]*sp.diff(XT[k], cT[j]) for k in range(5)))
print('(C) Tangherlini L_X g: RR =', LT[1, 1], ', Rth =', LT[1, 2], ', vR =', sp.simplify(LT[0, 1]))
