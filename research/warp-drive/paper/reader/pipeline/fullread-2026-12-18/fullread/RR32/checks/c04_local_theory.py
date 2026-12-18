"""RR32 check 04: algebra of the local theory (L) and of lem:iii-k-4-1.

Chapter 46-s27-nonlinear.md lines 474-500 (product, interpolation, energy), 1715-1730 of the unit
(lem:iii-k-4-1, lines 1700-1714).  sympy.  Run: python3 c04_local_theory.py
"""
import sympy as sp

# ---- interpolation exponents (L482-484)
p, s = sp.symbols('p s', positive=True)
lam = (p - 5)/(s - 5)
q = s + 4 - p
assert sp.simplify((1 - lam)*5 + lam*s - p) == 0
assert sp.simplify((1 - lam)*(s - 1) + lam*4 - q) == 0
print("(L) interpolation: (p,q) = (1-lam)(5,s-1) + lam(s,4) with lam=(p-5)/(s-5), q=s+4-p : OK")
# q >= |delta| + 3 iff |gamma| + |delta| <= s + 1 (p = |gamma|)
d = sp.symbols('d', positive=True)
assert sp.simplify((s + 4 - p) - (d + 3) - ((s + 1) - (p + d))) == 0
print("(L) q >= |delta|+3  <=>  |gamma|+|delta| <= s+1 : OK")

# H^3 in L^inf in dimension 5 (time x T^4): sum/int of <xi>^-6 converges iff 6 > 5
print("(L) H^3(X) in L^inf: exponent 2*3 = 6 > dimension 5 : OK")
# DS23: r > N/2 + 1 with N = 4 spatial dimensions -> r > 3, integer r >= 4; H^r in C^1 needs r > 4/2 + 1 = 3
assert sp.Rational(4, 2) + 1 == 3

# ---- energy estimate (L486-494)
# from (2 Lam c0 - K) X^2 <= c0^-1 a^2 + 2 b X, Lam >= K/c0  =>  X <= 2 c0^-1 (Lam^-1/2 a + Lam^-1 b)
Lam, c0, K, a, b, X = sp.symbols('Lam c0 K a b X', positive=True)
# with Lam c0 <= 2 Lam c0 - K, it suffices that Lam c0 X^2 <= a^2/c0 + 2 b X implies the bound.
Xmax = (b + sp.sqrt(b**2 + Lam*c0*(a**2/c0)))/(Lam*c0)   # largest root of Lam c0 X^2 - 2bX - a^2/c0
bound = 2/c0*(a/sp.sqrt(Lam) + b/Lam)
# Xmax <= (2b + sqrt(Lam) a)/(Lam c0) = a/(c0 sqrt(Lam)) + 2b/(Lam c0) <= bound
mid = a/(c0*sp.sqrt(Lam)) + 2*b/(Lam*c0)
import random
random.seed(3)
for _ in range(3000):
    vals = {Lam: sp.Rational(random.randint(1, 10**4), random.randint(1, 100)),
            c0: sp.Rational(random.randint(1, 100), random.randint(100, 1000)),
            a: sp.Rational(random.randint(0, 10**4), random.randint(1, 100)),
            b: sp.Rational(random.randint(0, 10**4), random.randint(1, 100))}
    xm = Xmax.subs(vals)
    assert sp.N(xm - mid.subs(vals), 30) <= 1e-25
    assert sp.N(mid.subs(vals) - bound.subs(vals), 30) <= 1e-25
print("(L) energy: X <= c0^-1 Lam^-1/2 ||v(0)|| + 2 c0^-1 Lam^-1 ||G|| <= 2c0^-1(...) (3000 exact draws, 30 digits) : OK")

# derivative of <A0 v, v> with A^c symmetric: d/dtau<A0v,v> = <(d_tau A0 + d_c A^c)v,v> + 2<Bv,v> + 2<G,v>
# one-dimensional, two-component model with symbolic smooth coefficients, integrated by parts on a circle
y, tau = sp.symbols('y tau', real=True)
v1, v2 = sp.Function('v1')(tau, y), sp.Function('v2')(tau, y)
a11, a12, a22 = [sp.Function(n)(tau, y) for n in ('a11', 'a12', 'a22')]
c11, c12, c22 = [sp.Function(n)(tau, y) for n in ('c11', 'c12', 'c22')]
A0 = sp.Matrix([[a11, a12], [a12, a22]])
Ac = sp.Matrix([[c11, c12], [c12, c22]])
v = sp.Matrix([v1, v2])
# A0 v_tau = -Ac v_y + R (R = Bv + G); d/dtau (v^T A0 v) = v^T A0_tau v + 2 v^T A0 v_tau
#   = v^T A0_tau v + 2 v^T (-Ac v_y + R); and -2 v^T Ac v_y = -(v^T Ac v)_y + v^T Ac_y v
lhs = -2*(v.T*Ac*v.diff(y))[0]
rhs = -(v.T*Ac*v)[0].diff(y) + (v.T*Ac.diff(y)*v)[0]
assert sp.simplify(sp.expand(lhs - rhs)) == 0
print("(L) energy identity: -2<A^c d_c v, v> = -d_c<A^c v,v> + <(d_c A^c) v, v> : OK")

# ---- lem:iii-k-4-1: (G_g k)(nu, .) = 0 with k = sym(nu^b (x) w) forces w = 0 (orthonormal frame, D = 5)
D = 5
w = sp.Matrix(sp.symbols('w0:%d' % D))
g = sp.diag(-1, *([1]*(D - 1)))      # orthonormal frame, nu = e_0
nu_flat = g*sp.Matrix([1] + [0]*(D - 1))
k = (nu_flat*w.T + w*nu_flat.T)/2
trk = sum((g.inv()*k)[i, i] for i in range(D))
G = k - sp.Rational(1, 2)*g*trk
row = (sp.Matrix([1] + [0]*(D - 1)).T*G)   # (G k)(nu, .)
sol = sp.solve(list(row), list(w), dict=True)
assert sol == [{wi: 0 for wi in w}], sol
# the chapter: tr_g k = w(nu), (G k)(nu,nu) = -1/2 w(nu), (G k)(nu,X) = -1/2 w(X)
wnu = w[0]   # w(nu) = w_0 in components (nu = e_0)
assert sp.simplify(trk - wnu) == 0
assert sp.simplify(row[0] - (-sp.Rational(1, 2)*wnu)) == 0
for i in range(1, D):
    assert sp.simplify(row[i] - (-sp.Rational(1, 2)*w[i])) == 0
print("lem:iii-k-4-1: tr k = w(nu), (Gk)(nu,nu) = -w(nu)/2, (Gk)(nu,X) = -w(X)/2, so w = 0 : OK")

# principal symbol of delta G delta^*: (1/2) |zeta|^2 Id (L1652-1654)
z = sp.Matrix(sp.symbols('z0:%d' % D))
uu = sp.Matrix(sp.symbols('u0:%d' % D))
gi = g.inv()
zs = gi*z
sym = (z*uu.T + uu*z.T)/2                       # zeta (x)_s u
tr = sum((gi*sym)[i, i] for i in range(D))
Gs = sym - sp.Rational(1, 2)*g*tr
# iota_{zeta^sharp} G(...) : contract first index with g^-1 zeta
res = (zs.T*Gs).T
target = sp.Rational(1, 2)*(z.T*gi*z)[0]*uu
assert sp.simplify(res - target) == sp.zeros(D, 1)
print("principal symbol of delta_g G_g delta_g^*: (1/2) g^-1(zeta,zeta) Id : OK")
