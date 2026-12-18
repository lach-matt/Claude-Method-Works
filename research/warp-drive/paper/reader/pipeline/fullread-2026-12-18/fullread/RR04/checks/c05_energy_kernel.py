"""RR04 check 5 (sympy, exact): Section 6 and the kernel/leading-term computations of Section 7 in ch. 11.

1. Lemma 6-2: for a concrete non-flat Lorentzian metric in 1+1 dimensions and a complex u = a + i b with a, b
   arbitrary functions, div T = -Re(Box u d_j ubar) and div(T(W, .)^#) = -Re(Box u W ubar) + 1/2 T^ij (L_W g)_ij
   for a concrete W; and the deformation identity for wX with w = e^(gamma r), X = grad r.
2. Prop. 6-3: T(e0, e0) = 1/2 sum |e_alpha u|^2 in an orthonormal frame (signature -+++), and the weighted
   Poincare inequality: int_a^s e^(gamma r) dr <= e^(gamma s)/gamma, on an exact example.
3. Lemma 7-4: int_0 rho^(2a - 2r - 5) d rho < oo iff r < a - 2; H^(0,r) = rho^(r + 2) L^2(mu_b).
4. Thm 7-2 (5): the solution formula of (rho d_rho - mu - J) v = g for a nilpotent J (2x2 Jordan block), the
   bound ||tau^(mu + J)|| <= C tau^Re mu (1 + |log tau|)^(N-1), and the two integrals of the case analysis.
5. Lemma 7-1: the arithmetic of the neighbourhood J.
Run: python3 c05_energy_kernel.py
"""
import sympy as sp

I = sp.I
# ---------------- 1. energy identity on a curved 1+1 metric ----------------
t, x = sp.symbols('t x', real=True)
X = (t, x)
g = sp.Matrix([[-(2 + x**2), t*x/3], [t*x/3, 1 + t**2]])       # Lorentzian where det < 0 (near the origin)
gi = g.inv()
detg = g.det()
sq = sp.sqrt(-detg)
a = sp.Function('a')(t, x)
b = sp.Function('b')(t, x)
u = a + I*b
ub = a - I*b
d = lambda f, i: sp.diff(f, X[i])
n = 2
Gam = [[[sum(gi[l, m]*(d(g[m, i], k) + d(g[m, k], i) - d(g[i, k], m)) for m in range(n))/2
         for k in range(n)] for i in range(n)] for l in range(n)]      # Gam[l][i][k] = Gamma^l_ik
# Re(z wbar) for z = p + i q, w = p' + i q' with p, q real is p p' + q q'; a and b are real, Box is real
ReProd = lambda f, h: d(a, f)*d(a, h) + d(b, f)*d(b, h)          # Re(d_f u d_h ubar)
grad2 = sum(gi[k, l]*ReProd(k, l) for k in range(n) for l in range(n))
T = sp.Matrix(n, n, lambda i, j: ReProd(i, j) - g[i, j]*grad2/2)
T = T.applyfunc(lambda e: sp.expand(e))
box = lambda f: -sum(d(sq*gi[i, j]*d(f, j), i) for i in range(n) for j in range(n))/sq
divT = [sum(gi[i, k]*(d(T[i, j], k) - sum(Gam[l][k][i]*T[l, j] + Gam[l][k][j]*T[i, l] for l in range(n)))
            for i in range(n) for k in range(n)) for j in range(n)]
for j in range(n):
    rhs = -(box(a)*d(a, j) + box(b)*d(b, j))
    assert sp.simplify(divT[j] - rhs) == 0, j
print('OK 1: div T = -Re(Box u d_j ubar) on a curved 1+1 metric (Box = -|g|^-1/2 d_i |g|^1/2 g^ij d_j)')
W = [1 + x**2, t - x]
J = [sum(gi[i, k]*T[k, j]*W[j] for k in range(n) for j in range(n)) for i in range(n)]
divJ = sum(d(sq*J[i], i) for i in range(n))/sq
LWg = sp.Matrix(n, n, lambda i, j: sum(W[k]*d(g[i, j], k) + g[k, j]*d(W[k], i) + g[i, k]*d(W[k], j)
                                         for k in range(n)))
Tup = gi*T*gi
K = sum(Tup[i, j]*LWg[i, j] for i in range(n) for j in range(n))/2
ReBoxW = box(a)*sum(W[j]*d(a, j) for j in range(n)) + box(b)*sum(W[j]*d(b, j) for j in range(n))
assert sp.simplify(divJ - (-ReBoxW + K)) == 0
print('OK 1b: div(T(W, .)^#) = -Re(Box u W ubar) + (W)K[u] with (W)K = 1/2 T^ij (L_W g)_ij')
# deformation of wX: (wX)K = w (X)K + T(grad w, X)
gam = sp.symbols('gamma', positive=True)
r = t + x/2                        # any function; X = grad r
Xv = [sum(gi[i, j]*d(r, j) for j in range(n)) for i in range(n)]
w = sp.exp(gam*r)
def Kof(V):
    L = sp.Matrix(n, n, lambda i, j: sum(V[k]*d(g[i, j], k) + g[k, j]*d(V[k], i) + g[i, k]*d(V[k], j)
                                         for k in range(n)))
    return sum(Tup[i, j]*L[i, j] for i in range(n) for j in range(n))/2
gradw = [sum(gi[i, j]*d(w, j) for j in range(n)) for i in range(n)]
check = Kof([w*v for v in Xv]) - (w*Kof(Xv) + sum(T[i, j]*gradw[i]*Xv[j] for i in range(n) for j in range(n)))
assert sp.simplify(check) == 0
assert all(sp.simplify(gradw[i] - gam*w*Xv[i]) == 0 for i in range(n))
print('OK 1c: (wX)K = w (X)K + T(grad w, X), and grad e^(gamma r) = gamma e^(gamma r) X')

# ---------------- 2. T(e0, e0) and the weighted Poincare inequality ----------------
v = sp.symbols('v0:4')     # e_alpha u, alpha = 0..3 (take them real and imaginary parts implicit: |.|^2 -> v^2)
eta = sp.diag(-1, 1, 1, 1)
grad2 = sum(eta[i, i]*v[i]**2 for i in range(4))
T00 = v[0]**2 - sp.Rational(1, 2)*eta[0, 0]*grad2
assert sp.expand(T00 - sum(vi**2 for vi in v)/2) == 0
print('OK 2: T(e0, e0) = 1/2 sum_alpha |e_alpha u|^2 for signature (-+++)')
rr, s_, aa, bb = sp.symbols('r s a b', real=True)
inner = sp.integrate(sp.exp(gam*rr), (rr, aa, s_))
assert sp.simplify(inner - (sp.exp(gam*s_) - sp.exp(gam*aa))/gam) == 0
# exact example: a = 0, b = 1, u = (1 - r)^2 sin(3 r), gamma = 5
uu = (1 - rr)**2*sp.sin(3*rr)
lhs = sp.integrate(sp.exp(5*rr)*uu**2, (rr, 0, 1))
rhs = sp.Rational(1, 5)*sp.integrate(sp.exp(5*rr)*sp.diff(uu, rr)**2, (rr, 0, 1))
assert sp.N(lhs, 30) <= sp.N(rhs, 30), (sp.N(lhs), sp.N(rhs))
# backward: u vanishes at a = 0, weight e^(-gamma r)
uu = rr**2*sp.cos(2*rr)
lhs = sp.integrate(sp.exp(-5*rr)*uu**2, (rr, 0, 1))
rhs = sp.Rational(1, 5)*sp.integrate(sp.exp(-5*rr)*sp.diff(uu, rr)**2, (rr, 0, 1))
assert sp.N(lhs, 30) <= sp.N(rhs, 30), (sp.N(lhs), sp.N(rhs))
print('OK 2b: int_a^s e^(gamma r) dr <= e^(gamma s)/gamma, and the weighted Poincare inequality on two examples '
      '(forward and backward, l = 1)')

# ---------------- 3. Lemma 7-4 ----------------
rho = sp.symbols('rho', positive=True)
for A, R in ((sp.Rational(7, 2), sp.Rational(3, 2)), (sp.Rational(7, 2), sp.Rational(1, 2)),
             (2, -sp.Rational(1, 3)), (2, 0)):
    val = sp.integrate(rho**(2*A - 2*R - 5), (rho, 0, 1))
    finite = val.is_finite
    assert bool(finite) == (R < A - 2), (A, R, val)
print('OK 3: int_0^1 rho^(2a - 2r - 5) d rho < oo exactly when r < a - 2 (four cases, both sides of the line)')
# rho^r L^2(|dx|) = rho^(r+2) L^2(mu_b): |dx| = rho^-5 d rho d omega = rho^-4 mu_b
Rr = sp.symbols('r', real=True)
f = sp.Function('f')(rho)
assert sp.simplify(abs(f)**2*rho**(-2*Rr)*rho**-5 - abs(rho**(-Rr - 2)*f)**2*rho**-1) == 0
print('OK 3b: ||u||_(H^(0,r)) = ||rho^(-r-2) u||_(L^2(mu_b)) with mu_b = rho^-1 d rho d omega')

# ---------------- 4. the leading-term ODE ----------------
mu = sp.symbols('mu', positive=True)
beta = sp.symbols('beta', positive=True)       # g = s^beta (g1, g2) with beta > mu
g1, g2, c1, c2 = sp.symbols('g1 g2 c1 c2')
Jm = sp.Matrix([[0, 1], [0, 0]])
L = sp.log(rho)
powJ = lambda lg: sp.eye(2) + Jm*lg            # tau^J for the 2x2 Jordan block: exp(J log tau)
assert powJ(L) == (Jm*L).exp()
s = sp.symbols('s', positive=True)
gv = sp.Matrix([g1, g2])*s**beta
integrand = (s**(-mu - 1)*powJ(-sp.log(s))*gv)
integ = integrand.applyfunc(lambda e: sp.integrate(e, (s, 0, rho), conds='none'))
vsol = rho**mu*powJ(L)*sp.Matrix([c1, c2]) + rho**mu*powJ(L)*integ
lhs = (rho*vsol.diff(rho) - mu*vsol - Jm*vsol).applyfunc(sp.simplify)
rhs = (sp.Matrix([g1, g2])*rho**beta).applyfunc(sp.simplify)
assert (lhs - rhs).applyfunc(lambda e: sp.simplify(sp.expand(e))) == sp.zeros(2, 1), lhs - rhs
print('OK 4: v = rho^(mu+J) c + rho^(mu+J) int_0^rho s^(-mu-J-1) g ds solves (rho d_rho - mu - J) v = g '
      '(2x2 Jordan block, g = s^beta g0, beta > mu)')
tau = sp.symbols('tau', positive=True)
N = 3
J3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
M = (J3*sp.log(tau)).exp()
assert all(sp.Poly(sp.simplify(e).subs(sp.log(tau), sp.Symbol('Lg')), sp.Symbol('Lg')).degree() <= N - 1
           for e in M if e != 0)
print('OK 4b: tau^J for a nilpotent J on C^3 is a polynomial of degree <= 2 in log tau')
# Case Re mu < a + 1: int_0^1 tau^(a - Re mu) (1 + |log tau|)^(N-1) d tau finite; example a - mu = -1/2
val = sp.integrate(tau**sp.Rational(-1, 2)*(1 - sp.log(tau))**2, (tau, 0, 1))
assert val.is_finite and val == 26
# Case Re mu = a + 1 (the borderline): int_1^(1/rho) tau^-1 (1 + log tau)^(N-1) d tau = ((1 + |log rho|)^N - 1)/N
Lr = sp.symbols('Lr', positive=True)     # Lr = log(1/rho)
val2 = sp.integrate((1 + sp.log(tau))**(N - 1)/tau, (tau, 1, sp.exp(Lr)))
assert sp.simplify(val2 - ((1 + Lr)**N - 1)/N) == 0
print('OK 4c: the integrals of both cases: finite when a - Re mu > -1; O(|log rho|^N) at Re mu = a + 1')

# ---------------- 5. Lemma 7-1 ----------------
ss = sp.symbols('sigma_star', positive=True)
lo, hi = ss - ss/4, ss + ss/4            # |sigma0| in (3/4, 5/4) |sigma_*| (same sign as sigma_*)
assert sp.simplify(-2*lo + sp.Rational(3, 2)*ss) == 0       # -2|sigma0| < -3/2 |sigma_*| on the open interval
assert sp.simplify(9*ss**2 - 4*hi**2) == sp.Rational(11, 4)*ss**2   # 4 sigma0^2 < 25/4 sigma_*^2 < 9 sigma_*^2
print('OK 5: on J, -2|sigma0| < -(3/2)|sigma_*| (with equality only at the excluded endpoint) and '
      '4 sigma0^2 < 9 sigma_*^2')
