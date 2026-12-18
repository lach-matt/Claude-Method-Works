"""RR61 check 2: lem:tl5-hfpi-dir, lem:tl5-hfpi-column and lem:tl5-hflambda-dir.

Exact part (sympy): components of d_gamma and d~_gamma in (E0, E1), (d_gamma^1)^2 k_par = k~_gamma, the
Cauchy-Schwarz weights of hfpi-dir (b), the scalar products q(.,.) of hflambda-dir, and the choice of t in
hfpi-column (c).
Numerical part (numpy, orientation, float64, many random points): the exact operator norm of the map
(D Phi_Z)_Z -> X_gamma (D Phi_Z)_Z, built from the definitions of hfpi-column and the density P1, is compared
with k_dir^Lambda (claimed equal) and with k_dir and k_X (claimed upper bounds); sum |v_ab|^2 <= k_v.
The model: frame (e4hat, e3hat, f_2, f_3, f_4) with f_2 = e_x; M diagonal in (f_j) with eigenvalues
R^2 e^{-2(P+Q)} (along e_x), R^2 e^{2P}, R^2 e^{2Q}; C = M^{-1/2} O with O a random 3 x 6 matrix with orthonormal
rows, so C C^T = M^{-1}; d_gamma^par = kappa' bhat d_x with |d_x| = e^zeta.
"""
import sympy as sp
import numpy as np

c, kp, Om, bh, ze = sp.symbols('c kappa_p Omega bhat zeta', positive=True)
T = 2*sp.sqrt(c)*Om
# vectors as (X+, X-, X^par) in the basis (e4hat, e3hat, leaf); E0, E1 from eq:tl5-hf-null-pair
E0 = sp.Matrix([1/(2*sp.sqrt(c)*Om), sp.sqrt(c)/(2*Om)])
E1 = sp.Matrix([1/(2*sp.sqrt(c)*Om), -sp.sqrt(c)/(2*Om)])
dg = sp.Matrix([1, -kp]); dgt = sp.Matrix([1, kp])
g0 = Om*(c - kp)/sp.sqrt(c); g1 = Om*(c + kp)/sp.sqrt(c)
assert sp.simplify(dg - (g0*E0 + g1*E1)) == sp.zeros(2, 1)
assert sp.simplify(dgt - (g1*E0 + g0*E1)) == sp.zeros(2, 1)
kpar = 1/((c + kp)*Om**2); kE1 = (1/c + 1/kp)/(4*Om**2)
kg = 1 + kp/c + kp**2*bh**2*sp.exp(2*ze)/((c + kp)*Om**2); kgt = 1 + kp/c
assert sp.simplify(g1**2*kpar - kgt) == 0
# |T| E1 = e4hat - c e3hat (def:tl5-hf-frame) and |T| = 2 sqrt(c) Om, |T|^2 = 4 c Om^2 k-norm of T
assert sp.simplify(T*E1 - sp.Matrix([1, -c])) == sp.zeros(2, 1)
# weights of hfpi-dir (b) for d_gamma: x1 = sqrt(c) Om |w+|, x2 = kp Om/sqrt(c) |w-|, x3 = kp |bh| e^ze |grad|
wp, wm, gr, al, ll = sp.symbols('wp wm gr alpha ell', positive=True)
P1 = c*Om**2*wp**2 + kp*Om**2*wm**2 + (c + kp)*Om**2*gr**2
x = [sp.sqrt(c)*Om*wp, kp*Om/sp.sqrt(c)*wm, kp*bh*sp.exp(ze)*gr]
s_ = [1, kp/c, kp**2*bh**2*sp.exp(2*ze)/((c + kp)*Om**2)]
assert sp.simplify(sum(s_) - kg) == 0
assert sp.simplify(sum(xi**2/si for xi, si in zip(x, s_)) - P1) == 0
# for alpha E1 + ell: D_{E1} Psi = (w+ - w-)/2
x = [al*wp/2, al*wm/2, ll*gr]; s_ = [al**2/(4*c*Om**2), al**2/(4*kp*Om**2), ll**2*kpar]
assert sp.simplify(sum(s_) - (al**2*kE1 + ll**2*kpar)) == 0
assert sp.simplify(sum(xi**2/si for xi, si in zip(x, s_)) - P1) == 0
print('hfpi-dir (a), (b) weights: OK')
# q of hflambda-dir: q(X,X') = X+X'+ + X-X'-/(c kp) + kpar <Xpar, X'par>
def q(X, Y, xp=0, yp=0):
    return X[0]*Y[0] + X[1]*Y[1]/(c*kp) + kpar*xp*yp
L = kp*bh*sp.exp(ze)                      # |d_gamma^par|
assert sp.simplify(q(dg, dg, L, L) - kg) == 0
assert sp.simplify(q(dgt, dgt) - kgt) == 0
assert sp.simplify(q(dg, dgt) - (1 - kp/c)) == 0
assert sp.simplify(q(E1, E1) - kE1) == 0
assert sp.simplify(q(dg, E1) - 1/(sp.sqrt(c)*Om)) == 0
assert sp.simplify(q(dg, E1) - kpar*g1) == 0
print('hflambda-dir scalar products: OK')
# hfpi-column (c): choice of t
kT, kR, kg_, kl, Tn = sp.symbols('kT kR kgt kl Tn', positive=True)
kdir = (kT + kR + sp.sqrt((kT - kR)**2 + 4*kg_*kl/Tn**2))/2
t = (kdir - kT)/(kg_/Tn**2)
assert sp.simplify(kT + t*kg_/Tn**2 - kdir) == 0
assert sp.simplify(sp.expand((kR + kl/t - kdir)*(kdir - kT))) == 0
print('hfpi-column (c) choice of t: OK')

# ---------------- numerical part ----------------
rng = np.random.default_rng(61)
worst = {'Lambda_eq': 0.0, 'dirL<=dir': -1e9, 'dir>=norm': -1e9, 'kX>=normX': -1e9, 'v<=kv': -1e9}
for trial in range(3000):
    cc = 10**rng.uniform(-1.5, 1.5); kk = 10**rng.uniform(-1.5, 1.5); OO = 10**rng.uniform(-1, 1)
    b_ = rng.normal()*10**rng.uniform(-2, 1); zz = rng.uniform(-2, 2)
    R = 10**rng.uniform(-1, 1); Pp = rng.uniform(-1.5, 1.5); Qq = rng.uniform(-1.5, 1.5)
    if rng.random() < 0.1: b_ = 0.0
    Tn_ = 2*np.sqrt(cc)*OO
    eig = np.array([R**2*np.exp(-2*(Pp + Qq)), R**2*np.exp(2*Pp), R**2*np.exp(2*Qq)])
    Mi_half = np.diag(eig**-0.5)
    O = np.linalg.qr(rng.normal(size=(6, 3)))[0].T          # 3 x 6, orthonormal rows
    Cm = Mi_half @ O                                           # C C^T = M^{-1}; rows j, columns ab
    lamM = eig.min()
    # vectors in basis (e4hat, e3hat, f2=e_x, f3, f4); k-orthonormal frame is (E0, E1, f_j)
    e4 = np.array([1, 0, 0, 0, 0.]); e3 = np.array([0, 1, 0, 0, 0.])
    E1v = np.array([1/(2*np.sqrt(cc)*OO), -np.sqrt(cc)/(2*OO), 0, 0, 0])
    par = np.array([0, 0, kk*b_*np.exp(zz), 0, 0])
    dgv = e4 - kk*e3 + par; dgtv = e4 + kk*e3
    f = [np.eye(5)[2 + j] for j in range(3)]
    g1_ = OO*(cc + kk)/np.sqrt(cc); g0_ = OO*(cc - kk)/np.sqrt(cc)
    gj = par[2:]                                               # components of d_gamma^par in (f_j)
    v = [sum(Cm[j, ab]*(gj[j]*E1v - g1_*f[j]) for j in range(3)) for ab in range(6)]
    kpar_ = 1/((cc + kk)*OO**2); kE1_ = (1/cc + 1/kk)/(4*OO**2)
    kg_n = 1 + kk/cc + kk**2*b_**2*np.exp(2*zz)/((cc + kk)*OO**2); kgt_n = 1 + kk/cc
    trMi = (1/eig).sum()
    parn = abs(kk*b_*np.exp(zz))
    kv = parn**2/lamM + g1_**2*trMi
    # k-norm of a vector given in (e4, e3, f) basis: write in (E0, E1, f)
    def knorm2(X):
        Xp, Xm = X[0], X[1]
        # e4 = sqrt c Om (E0 + E1), e3 = Om/sqrt c (E0 - E1)
        a0 = np.sqrt(cc)*OO*Xp + OO/np.sqrt(cc)*Xm; a1 = np.sqrt(cc)*OO*Xp - OO/np.sqrt(cc)*Xm
        return a0**2 + a1**2 + (X[2:]**2).sum()
    sv = sum(knorm2(vv) for vv in v)
    worst['v<=kv'] = max(worst['v<=kv'], sv/kv - 1)
    # the map: member i = sum_Z D_{X_{Z,i}} Phi_Z, with D_X Phi = X+ y+ + X- (c k)^{-1/2} y- + kpar^{1/2} sum X^j y_j
    def row(X):
        return np.concatenate([[X[0], X[1]/np.sqrt(cc*kk)], np.sqrt(kpar_)*X[2:]])
    # Z order: T, then six K_ab; members: 0, 1, j=2,3,4
    Lm = np.zeros((5, 7*5))
    Lm[0, 0:5] = row(dgv/Tn_)
    Lm[1, 0:5] = row(dgtv/Tn_)
    for ab in range(6):
        Lm[1, 5*(ab + 1):5*(ab + 2)] = row(v[ab])
        for j in range(3):
            Lm[2 + j, 5*(ab + 1):5*(ab + 2)] = row(Cm[j, ab]*dgv)
    lamG = np.linalg.eigvalsh(Lm @ Lm.T).max()
    # claimed k_dir^Lambda
    klL = R**-2*np.exp(2*(Pp + Qq))*parn**2*kE1_ + kgt_n*trMi
    B2 = np.array([[kg_n/Tn_**2, (1 - kk/cc)/Tn_**2], [(1 - kk/cc)/Tn_**2, kgt_n/Tn_**2 + klL]])
    kdirL = max(np.linalg.eigvalsh(B2).max(), kg_n/lamM)
    worst['Lambda_eq'] = max(worst['Lambda_eq'], abs(lamG/kdirL - 1))
    # claimed k_dir of hfpi-column
    kl_ = parn**2*kE1_/lamM + kgt_n*trMi
    kTg = (kg_n + kgt_n)/Tn_**2; kRg = kg_n/lamM + kl_
    kdir_ = (kTg + kRg + np.sqrt((kTg - kRg)**2 + 4*kgt_n*kl_/Tn_**2))/2
    worst['dir>=norm'] = max(worst['dir>=norm'], lamG/kdir_ - 1)
    worst['dirL<=dir'] = max(worst['dirL<=dir'], kdirL/kdir_ - 1)
    # k_X of (b): |X_gamma x| <= k_X (sum |x_Z|^2)^(1/2) for arbitrary rank-3 x (first slot = vector)
    # map from first slots (k-orthonormal components in (E0, E1, f)) of the seven x_Z to the five members
    def krow(X):
        a0 = np.sqrt(cc)*OO*X[0] + OO/np.sqrt(cc)*X[1]; a1 = np.sqrt(cc)*OO*X[0] - OO/np.sqrt(cc)*X[1]
        return np.concatenate([[a0, a1], X[2:]])
    K = np.zeros((5, 35))
    K[0, 0:5] = krow(dgv/Tn_); K[1, 0:5] = krow(dgtv/Tn_)
    for ab in range(6):
        K[1, 5*(ab + 1):5*(ab + 2)] = krow(v[ab])
        for j in range(3):
            K[2 + j, 5*(ab + 1):5*(ab + 2)] = krow(Cm[j, ab]*dgv)
    nX = np.linalg.eigvalsh(K @ K.T).max()
    dg2 = knorm2(dgv); dgt2 = knorm2(dgtv)
    B3 = np.array([[(dg2 + dgt2)/Tn_**2, np.sqrt(dgt2*kv)/Tn_], [np.sqrt(dgt2*kv)/Tn_, dg2/lamM + kv]])
    kX2 = np.linalg.eigvalsh(B3).max()
    worst['kX>=normX'] = max(worst['kX>=normX'], nX/kX2 - 1)
print('numerical worst cases over 3000 random points:', {k: float('%.3e' % v) for k, v in worst.items()})
assert worst['Lambda_eq'] < 1e-8
assert worst['dir>=norm'] < 1e-9 and worst['dirL<=dir'] < 1e-9 and worst['kX>=normX'] < 1e-9 and worst['v<=kv'] < 1e-9
print('all checks of c2 passed')
