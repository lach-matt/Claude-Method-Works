"""C-W12 check 2: the algebra of devices (1)-(3) of the repaired proof and of the s01 second form (exact).

(a) Cauchy-Schwarz for a form M >= 0: 2 Re<M a, b> <= <M a, a> + <M b, b>, as the identity
    <M(a-b), a-b> >= 0.  NEGATIVE CONTROL: an indefinite M violates it.
(b) Realness: with sigma(W_k) = i zeta_k and D_j = Op(i d_j), the symbol of (D_j)^* M W_k is d_j M zeta_k,
    real exactly when M is real.  NEGATIVE CONTROL: M = i m gives a non-real symbol, so Re(...) loses it.
(c) Hadamard representation r = sum_k a_k zeta_k = sum_(j,k) c_j M_jk zeta_k is solvable for every a iff M
    is invertible (c = M^-T a).  NEGATIVE CONTROL: a singular M leaves some a unreachable.
(d) rho log(1/rho) <= 1/e on (0, 1]; rho_sf = h/(h + rho_K) >= h/2 for h, rho_K in (0, 1].
(e) Device (1): f smooth, f <= 0 at rho = 0  =>  f <= C rho (here: a polynomial example, exact).
    NEGATIVE CONTROL: if f > 0 somewhere at rho = 0, no C works.
(f) Hadamard with a retraction (s01 second form): f - f(pi) = p-hat * g-tilde, g-tilde polynomial, exact.
(g) Order bookkeeping, componentwise (s; a, c, l; b): the mapping of Op(q)^*, of Op(q_eps)^*h, (D6),
    and the sf order of R_D.
"""
import sympy as sp
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name)

# (a)
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)
a = sp.Matrix([a1, a2]); b = sp.Matrix([b1, b2])
m11, m22, m12 = sp.symbols('m11 m22 m12', real=True)
M = sp.Matrix([[m11, m12], [m12, m22]])
lhs = 2*(M*a).dot(b); rhs = (M*a).dot(a) + (M*b).dot(b)
check('(a) <Ma,a> + <Mb,b> - 2<Ma,b> = <M(a-b),a-b>', sp.expand(rhs - lhs - (M*(a - b)).dot(a - b)) == 0)
Mbad = sp.diag(1, -1); va = sp.Matrix([0, 1]); vb = sp.Matrix([0, -1])
check('(a) NEGATIVE CONTROL: indefinite M violates the inequality',
      2*(Mbad*va).dot(vb) > (Mbad*va).dot(va) + (Mbad*vb).dot(vb))

# (b)
d, zeta, m = sp.symbols('d zeta m', real=True)
sym = sp.conjugate(sp.I*d)*m*(sp.I*zeta)
check('(b) real M: symbol of D^* M W is d M zeta = d M Im sigma(W)', sp.simplify(sym - d*m*zeta) == 0)
symc = sp.conjugate(sp.I*d)*(sp.I*m)*(sp.I*zeta)
check('(b) NEGATIVE CONTROL: M = i m gives a purely imaginary symbol (Re part 0, not d M Im sigma(W))',
      sp.simplify(sp.re(symc)) == 0 and sp.simplify(symc) != 0)

# (c)
k1, k2, k3 = sp.symbols('k1 k2 k3', positive=True)
Mt = sp.diag(k1, k2, k3)  # diagonal, scalar, positive, as in the cone chart
aa = sp.Matrix(sp.symbols('A1 A2 A3', real=True))
c = Mt.T.inv()*aa
check('(c) positive diagonal M: c = M^-T a solves sum c_j M_jk = a_k', sp.simplify(Mt.T*c - aa) == sp.zeros(3, 1))
Ms = sp.diag(1, 1, 0)
cs = sp.Matrix(sp.symbols('C1 C2 C3'))
sol = sp.solve(list(Ms.T*cs - sp.Matrix([0, 0, 1])), list(cs), dict=True)
check('(c) NEGATIVE CONTROL: singular M cannot represent zeta_3', sol == [])

# (d)
r = sp.symbols('rho', positive=True)
f = r*sp.log(1/r)
crit = sp.solve(sp.diff(f, r), r)
check('(d) rho log(1/rho) has one critical point, rho = 1/e', crit == [sp.exp(-1)])
check('(d) its value there is 1/e and the endpoint value at rho = 1 is 0',
      sp.simplify(f.subs(r, sp.exp(-1)) - sp.exp(-1)) == 0 and f.subs(r, 1) == 0)
h, rk = sp.symbols('h rho_K', positive=True)
check('(d) h/(h+rho_K) - h/2 = h(2 - h - rho_K)/(2(h+rho_K)) >= 0 for h, rho_K <= 1',
      sp.simplify(h/(h + rk) - h/2 - h*(2 - h - rk)/(2*(h + rk))) == 0)

# (e)
x = sp.symbols('x', real=True)
fe = -x**2 + 3*r - 5*r**2 + x*r   # <= 0 at rho = 0
C = 3 + sp.Rational(1, 4)          # f <= -x^2 + 3 rho + x rho <= 3 rho + rho^2/4 <= C rho for rho <= 1
check('(e) device (1): C rho - f = (x - rho/2)^2 + rho/4 + (19/4) rho^2 >= 0 for rho >= 0',
      sp.expand((C*r - fe) - ((x - r/2)**2 + r/4 + sp.Rational(19, 4)*r**2)) == 0)
fbad = r + 1 - x**2  # = 1 > 0 at rho = 0, x = 0
check('(e) NEGATIVE CONTROL: f(0,0) = 1 > 0, so f <= C rho fails as rho -> 0 at x = 0',
      sp.limit(fbad.subs(x, 0)/r, r, 0, '+') == sp.oo)

# (f)
X, Xi, t = sp.symbols('X Xi t', real=True)
F = X**3*Xi + 2*X*Xi**3 - Xi**2 + 7*X
phat = Xi*(1 + X**2)                 # zero set {Xi = 0}, d phat != 0 there
Fpi = F.subs(Xi, 0)                  # pi(X, Xi) = (X, 0)
gt = sp.integrate(sp.diff(F, Xi).subs(Xi, t*Xi), (t, 0, 1))/(1 + X**2)
check('(f) F - F(pi) = phat * g-tilde with g-tilde smooth', sp.simplify(F - Fpi - phat*gt) == 0)

# (g) order vectors (s; a, c, l; b)
o = sp.Matrix(sp.symbols('s a c l b'))
e = sp.Matrix([1, 0, 0, 0, 1]); mm = sp.Matrix([2, -2, 2, 0, 0]); eps = sp.symbols('epsilon', positive=True)
q_order = 2*o - mm + eps*e
check('(g) Op(q)^*: H^(o-(1-eps)e) -> H^(-o+m-e)', sp.expand((o - (1 - eps)*e) - q_order - (-o + mm - e)) == sp.zeros(5, 1))
kk = o - (mm - e)/2
check('(g) (D6): (m - e) + 2k = 2o', sp.expand((mm - e) + 2*kk - 2*o) == sp.zeros(5, 1))
one = sp.Matrix([1, 1, 1, 1, 1]); dl = sp.symbols('delta', positive=True)
sv = sp.Matrix(sp.symbols('s1 s2 s3 s4 s5')); mv = sp.Matrix(sp.symbols('n1 n2 n3 n4 n5'))
check('(g) s01: Op(q_eps)^*h: H^(s-1+delta 1) -> H^(-s+m-1)',
      sp.expand((sv - one + dl*one) - (2*sv - mv + dl*one) - (-sv + mv - one)) == sp.zeros(5, 1))
RD = 2*kk - 2*(1 - eps)*e
check('(g) R_D: sf order of 2k - 2(1-eps)e equals that of 2o - e + 2 eps e (m has sf order 0)',
      sp.expand(RD[4] - (2*o - e + 2*eps*e)[4]) == 0)
check('(g) remainder class: 2o - e + 2 eps e <= 2o - (1/2)e + eps e in the sf order for eps <= 1/2',
      sp.simplify(((2*o - sp.Rational(1, 2)*e + eps*e) - (2*o - e + 2*eps*e))[4] - (sp.Rational(1, 2) - eps)) == 0)
print('RESULT', 'OK' if ok else 'PROBLEM')
