"""RR04 check 3 (sympy, exact): smaller identities of ch. 11.

1. eq. 3-6: V(phi_e^2) = 2 kappa theta_e (rho^-1 V rho) phi_e^2 and
   V(rho^-a phi_e^2) = -(a - 2 kappa theta_e)(rho^-1 V rho) rho^-a phi_e^2, phi_e = (1 + e/rho)^-kappa.
2. Lemma 2-3: l = int_0^oo e^{-t K} M e^{-t K} dt solves K l + l K = M for K positive (exact 3x3 example,
   K diagonalised: l_ij = M_ij / (k_i + k_j)); and l is Hermitian when M is.
3. Lemma 2-4: D_t^-1 (D + J) D_t = D + t J for D_t = diag(1, t, t^2, ...), J the nilpotent Jordan part (5x5).
4. Lemma 4-8: [V1^a, rho V1] = rho((V1 + 1)^a - V1^a) V1 = a rho V1^a + rho Diff^(a-1)_b, V1 = rho d_rho, a = 1..5.
5. Remark 4-8-sign and Props. 4-6, 4-9: the threshold arithmetic.
6. Lemma 6-1: for (D_mu w)(x) = w(x / mu) on R^4, ||D_mu w|| = mu^2 ||w|| and D_mu f(D) D_mu^-1 = f(mu D)
   (checked on Fourier transforms of a Gaussian, exact).
"""
import sympy as sp

# 1. regulariser
rho, e, kap, a = sp.symbols('rho epsilon kappa a', positive=True)
Vr = sp.Function('Vrho')(rho)          # V applied to rho, an arbitrary function; V acts as a derivation:
# for f(rho), V f = f'(rho) * V rho
phi2 = (1 + e/rho)**(-2*kap)
theta = (e/rho)/(1 + e/rho)
lhs1 = sp.diff(phi2, rho)*Vr
assert sp.simplify(lhs1 - 2*kap*theta*(Vr/rho)*phi2) == 0
lhs2 = sp.diff(rho**(-a)*phi2, rho)*Vr
assert sp.simplify(lhs2 - (-(a - 2*kap*theta)*(Vr/rho)*rho**(-a)*phi2)) == 0
assert sp.simplify(theta - e/(rho + e)) == 0
print('OK 1: eq. 3-6 (and theta_e = e/(rho + e) in [0, 1))')

# 2. Lyapunov
t = sp.symbols('t', positive=True)
k = [sp.Rational(1, 2), 2, 3]
K = sp.diag(*k)
M = sp.Matrix([[1, 2 + sp.I, -3], [2 - sp.I, 5, sp.I], [-3, -sp.I, 7]])   # Hermitian
L = sp.zeros(3, 3)
for i in range(3):
    for j in range(3):
        L[i, j] = sp.integrate(sp.exp(-t*k[i])*M[i, j]*sp.exp(-t*k[j]), (t, 0, sp.oo))
assert sp.simplify(K*L + L*K - M) == sp.zeros(3, 3)
assert sp.simplify(L - L.H) == sp.zeros(3, 3)
# in a non-diagonal basis: conjugate by an invertible U and the h-inner product H = (U U^*)^-1
U = sp.Matrix([[1, 1, 0], [0, 1, 2], [1, 0, 1]])
K2, M2, L2 = U*K*U.inv(), U*M*U.inv(), U*L*U.inv()
assert sp.simplify(K2*L2 + L2*K2 - M2) == sp.zeros(3, 3)
print('OK 2: the Lyapunov integral solves k^(1/2) l + l k^(1/2) = k_j, Hermitian for Hermitian data')

# 3. Lemma 2-4
tt = sp.symbols('t', positive=True)
n = 5
lam = sp.symbols('l0:%d' % n)
D = sp.diag(*lam)
J = sp.zeros(n, n)
for i in range(n - 1):
    J[i, i + 1] = 1 if i != 2 else 0         # two Jordan blocks
Dt = sp.diag(*[tt**i for i in range(n)])
assert sp.simplify(Dt.inv()*(D + J)*Dt - (D + tt*J)) == sp.zeros(n, n)
# eigenvalues equal within each block for a genuine Jordan form: impose it and recheck
Dj = sp.diag(lam[0], lam[0], lam[0], lam[3], lam[3])
assert sp.simplify(Dt.inv()*(Dj + J)*Dt - (Dj + tt*J)) == sp.zeros(n, n)
print('OK 3: D_t^-1 (D + J) D_t = D + t J')

# 4. commutator in Lemma 4-8, on a test function
r = sp.symbols('rho', positive=True)
u = sp.Function('u')(r)
V1 = lambda f: r*sp.diff(f, r)
def V1pow(f, m):
    for _ in range(m):
        f = V1(f)
    return f
for m in range(1, 6):
    comm = V1pow(r*V1(u), m) - r*V1(V1pow(u, m))
    # rho((V1 + 1)^m - V1^m) V1 u
    w = V1(u)
    target = r*(sum(sp.binomial(m, j)*V1pow(w, j) for j in range(m + 1)) - V1pow(w, m))
    assert sp.simplify(comm - target) == 0
    # leading term m rho V1^m u; remainder has at most m-1 factors of V1 after the first: rho Diff^(m-1)_b o V1
    lead = m*r*V1pow(u, m)
    rem = sp.expand(comm - lead)
    rem_target = sp.expand(r*sum(sp.binomial(m, j)*V1pow(w, j) for j in range(m - 1)))
    assert sp.simplify(rem - rem_target) == 0
print('OK 4: [V1^a, rho V1] = a rho V1^a + rho * (sum of V1^j V1, j <= a-2), i.e. modulo rho Diff^(a-1)_b')

# 5. thresholds
r_, Sbar, a1, kk, th = sp.symbols('r Sbar alpha1 k theta_in', real=True)
s0 = sp.symbols('s0', positive=True)
# R_out: Q = (2r+1)(rho^-1 H~ rho) - 2 p~ with rho^-1 H~ rho = -2 and p~ = -2 Sbar (+ 2 alpha1 or - 2k)
Q_plain = (2*r_ + 1)*(-2) - 2*(-2*Sbar)
assert sp.solve(sp.Eq(Q_plain, 0), r_)[0] == -sp.Rational(1, 2) + Sbar
Q_plus = (2*r_ + 1)*(-2) - 2*(-2*Sbar + 2*a1)
assert sp.simplify(sp.solve(sp.Eq(Q_plus, 0), r_)[0] - (-sp.Rational(1, 2) + Sbar - a1)) == 0
Q_minus = (2*r_ + 1)*(-2) - 2*(-2*Sbar - 2*kk)
assert sp.simplify(sp.solve(sp.Eq(Q_minus, 0), r_)[0] - (-sp.Rational(1, 2) + Sbar + kk)) == 0
# sign remark: Im(sigma^-1 * (-2 i k sigma rho)) = -2 k rho; Im(sigma^-1 * 2 i a1 sigma rho) = 2 a1 rho
sg = sp.symbols('sigma')
assert sp.im(sp.simplify((-2*sp.I*kk*sg*r)/sg)) == -2*kk*r
assert sp.im(sp.simplify((2*sp.I*a1*sg*r)/sg)) == 2*a1*r
# R_in: Q = 2|s0| [(2r+1) - theta_in] > 0  <=>  r > (-1 + theta_in)/2, the (O3) threshold
assert sp.solve(sp.Eq(2*s0*((2*r_ + 1) - th), 0), r_)[0] == (-1 + th)/2
print('OK 5: thresholds -1/2 + Sbar at R_out, shifted by -alpha1 (+2i alpha1 sigma rho) or +k (-2ik sigma rho);'
      ' (-1 + theta_in)/2 at R_in')

# 6. dilations, on Fourier transforms (R^4, convention w^(z) = int e^{-i x z} w(x) dx)
mu, z, xx = sp.symbols('mu zeta x', positive=True)
# radial Gaussian w = exp(-|x|^2/2): w^ = (2 pi)^2 exp(-|z|^2/2); D_mu w = exp(-|x|^2/(2 mu^2)): (D_mu w)^ = mu^4 w^(mu z)
w_hat = lambda zz: (2*sp.pi)**2*sp.exp(-zz**2/2)
Dw_hat = (2*sp.pi)**2*mu**4*sp.exp(-mu**2*z**2/2)
assert sp.simplify(Dw_hat - mu**4*w_hat(mu*z)) == 0
# L^2 norms by Plancherel: ||w||^2 = (2 pi)^-4 int |w^|^2 d^4 z, d^4 z = 2 pi^2 z^3 dz
nrm2 = lambda F: sp.integrate(sp.Abs(F)**2*2*sp.pi**2*z**3, (z, 0, sp.oo))/(2*sp.pi)**4
assert sp.simplify(nrm2(Dw_hat) - mu**4*nrm2(w_hat(z))) == 0
# D_mu f(D) D_mu^-1: on Fourier side, (D_mu g)^(z) = mu^4 g^(mu z), (D_mu^-1 g)^(z) = mu^-4 g^(z/mu)
f = sp.Function('f')
g_hat = sp.Function('G')
step1 = lambda zz: mu**-4*g_hat(zz/mu)                # D_mu^-1 g
step2 = lambda zz: f(zz)*step1(zz)                    # f(D)
step3 = mu**4*step2(mu*z)                             # D_mu
assert sp.simplify(step3 - f(mu*z)*g_hat(z)) == 0
print('OK 6: ||D_mu w|| = mu^2 ||w|| and D_mu f(D) D_mu^-1 = f(mu D) for (D_mu w)(x) = w(x/mu) on R^4')
