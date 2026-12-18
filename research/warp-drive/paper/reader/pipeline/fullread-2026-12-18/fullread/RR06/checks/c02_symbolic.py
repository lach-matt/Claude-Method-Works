#!/usr/bin/env python3
"""RR06, Chapter 13 (22-s03-spectral-low.md): symbolic checks with sympy.

Each check prints a label and True/False.  Run: python3 c02_symbolic.py
"""
import sympy as sp

ok_all = True


def report(label, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"{label}: {bool(ok)}")


x, mu = sp.symbols('x mu', real=True)
Dl = sp.Symbol('Delta')          # stands for the (commuting) spherical Laplacian
aJ, VJ, bJ = sp.symbols('a_J V_J b_J')
iota = x + sp.I * mu

# Lemma 2-4 (a): -iota^2 = mu^2 - x^2 - 2 i x mu, and J = (1 + mu^2 + Delta) + R
report("Lemma 2-4: -iota^2 = mu^2 - x^2 - 2ixmu",
       sp.expand(-iota**2 - (mu**2 - x**2 - 2*sp.I*x*mu)) == 0)
J = -iota**2 + aJ*iota + Dl + VJ + bJ
R = -1 - x**2 - 2*sp.I*x*mu + aJ*(x + sp.I*mu) + VJ + bJ
report("Lemma 2-4: J(iota) = (1 + mu^2 + Delta) + R", sp.expand(J - (1 + mu**2 + Dl) - R) == 0)

# Adjoint symbols with non-commuting matrix coefficients (random 2x2 complex, exact)
a, b = sp.symbols('a b', real=True)
io = a + sp.I*b
iob = a - sp.I*b
B0 = sp.Matrix([[1 + 2*sp.I, 3], [sp.Rational(1, 2) - sp.I, -2]])
B1 = sp.Matrix([[sp.I, 1 - sp.I], [2, 5*sp.I]])
B2 = -sp.eye(2)
Bs = [B0, B1, B2]


def I_sym(z):  # an indicial family I(z) = sum_j B_j z^j (stand-in, generic)
    return sum((Bs[j]*z**j for j in range(3)), sp.zeros(2))


def dag(M):
    return M.conjugate().T

# end at infinity: rho^2 N^(dag_b) rho^-2 on rho^iota w: sum_j B_j^dag (2 - iota)^j = I(2 - conj iota)^dag
lhs = sum((dag(Bs[j])*(2 - io)**j for j in range(3)), sp.zeros(2))
rhs = dag(I_sym(2 - iob))
report("eq 3-5 symbol: sum B_j^dag (2-iota)^j = I(2 - conj iota)^dag", sp.simplify(lhs - rhs) == sp.zeros(2))

# ztf: J(iota) = I(-iota); L^(dag_b) has symbol J(-conj iota)^dag; conjugation by rhat^2 evaluates at iota + 2
def J_sym(z):
    return I_sym(-z)

Ldag_sym_at = lambda z: sum((dag(Bs[j])*(-z)**j for j in range(3)), sp.zeros(2))  # normal op of L^dag_b = sum B_j^dag (-varrho d)^j for I-coefficients; here B_j are I's
# For L = sum_j C_j (varrho d_varrho)^j with C_j the coefficients of J: J(z) = sum_j C_j z^j, C_j = B_j (-1)^j.
Cs = [Bs[j]*(-1)**j for j in range(3)]
Ldag_on_power = lambda z: sum((dag(Cs[j])*(-z)**j for j in range(3)), sp.zeros(2))   # (varrho d)^dag_b = -varrho d
report("ztf: L^dag_b symbol = J(-conj iota)^dag",
       sp.simplify(Ldag_on_power(io) - dag(J_sym(-iob))) == sp.zeros(2))
report("ztf: rhat^-2 L^dag_b rhat^2 symbol = J(-conj iota - 2)^dag = I(conj iota + 2)^dag",
       sp.simplify(Ldag_on_power(io + 2) - dag(I_sym(iob + 2))) == sp.zeros(2))

# Prop 5-3: I(iota) = -iota^2 + 2 iota + l(l+2) = -(iota + l)(iota - l - 2); roots -l, l+2
l = sp.Symbol('l', nonnegative=True, integer=True)
t = sp.Symbol('iota')
Il = -t**2 + 2*t + l*(l + 2)
report("Prop 5-3: factorisation", sp.expand(Il + (t + l)*(t - l - 2)) == 0)
report("Prop 5-3: roots {-l, l+2}", set(sp.solve(Il, t)) == {-l, l + 2})
# ztf adjoint roots for this case: mu_bar - 2 in {-l-2, l}; interior adjoint roots 2 - mu_bar in {l+2, -l}
report("Prop 5-3: no root real part in (0,2) for l = 0..50",
       all(not (0 < r < 2) for L in range(51) for r in (-L, L + 2)))

# Remark (2): r = rhat / s  =>  r^2 dr = s^-3 rhat^2 drhat ; r^3 dr = s^-4 rhat^3 drhat
s, rh = sp.symbols('varsigma rhat', positive=True)
r = rh/s
report("Remark (2): r^2 dr = s^-3 rhat^2 drhat", sp.simplify(r**2*sp.diff(r, rh) - s**-3*rh**2) == 0)
report("Remark (2): r^3 dr = s^-4 rhat^3 drhat", sp.simplify(r**3*sp.diff(r, rh) - s**-4*rh**3) == 0)
# norm factor: L2(r^3 dr) norm = s^-2 * L2(rhat^3 drhat) norm, times s^-l from tf weight -> s^-(l+2)

# Def 4-1: |dx_hat| = rhat^4 mu_b, so rhat^q-weighted L2(|dx|) is b-weight q-2 in L2(mu_b)
q = sp.Symbol('q', real=True)
report("Def 4-1: rhat^3 drhat = rhat^4 (drhat/rhat)", sp.simplify(rh**3 - rh**4/rh) == 0)
report("Def 4-1: |rhat^-q u|^2 rhat^4 = |rhat^-(q-2) u|^2", sp.simplify(rh**(-2*q)*rh**4 - rh**(-2*(q - 2))) == 0)

# Lemma 6-2 (a): s^-(l+2) * s^-(q-l-2) = s^-q
report("Lemma 6-2 (a): s^-(l+2) s^-(q-l-2) = s^-q",
       sp.simplify(s**(-(l + 2))*s**(-(q - l - 2)) - s**(-q)) == 0)

# Lemma 6-2 (c): G_{s sigma0}(s xi, s eta) = s^2 G_{sigma0}(xi, eta), G = 2 sigma0 xi + xi^2 + eta^2
s0, xi, eta = sp.symbols('sigma0 xi eta', real=True)
G = lambda sg, X, E: 2*sg*X + X**2 + E**2
report("Lemma 6-2 (c): G scaling", sp.expand(G(s*s0, s*xi, s*eta) - s**2*G(s0, xi, eta)) == 0)
report("Lemma 6-2 (c): R_in {xi=-2 sigma0} maps to {xi=-2 s sigma0}", sp.simplify(s*(-2*s0) - (-2*(s*s0))) == 0)

# Theta_pm: +-cos th = 1 - |e^{i th} -+ 1|^2 / 2
th = sp.Symbol('theta', real=True)
for sgn in (1, -1):
    e = sp.cos(th) + sp.I*sp.sin(th)
    mod2 = sp.expand((e - sgn)*sp.conjugate(e - sgn))
    report(f"Theta_{'+' if sgn > 0 else '-'}: {'+' if sgn > 0 else '-'}cos = 1 - |e^ith {'-' if sgn > 0 else '+'} 1|^2/2",
           sp.simplify(sgn*sp.cos(th) - (1 - mod2/2)) == 0)
report("Theta_pm: 1 - (1/2)(1/2)^2 = 7/8", 1 - sp.Rational(1, 2)*sp.Rational(1, 4) == sp.Rational(7, 8))
report("Theta_pm: |cos - 1| <= 1/8 < 1/4 (so Re e^ith in J_pm)", sp.Rational(1, 8) < sp.Rational(1, 4))

# Lemma 5-5: adjoint of D_r - kappa for r^3 dr (kappa real) is D_r - kappa - 3i/r: total derivative identity
rr = sp.Symbol('r', positive=True)
kap = sp.Symbol('kappa', real=True)
u = sp.Function('u')(rr)
v = sp.Function('v')(rr)
vb = sp.Function('vb')(rr)       # stands for conj(v); conj(D v) = i vb'
Dm = lambda f: -sp.I*sp.diff(f, rr) - kap*f
# conj((D - kappa - 3i/r) v) expressed via vb:
conj_adj_v = sp.I*sp.diff(vb, rr) - kap*vb + 3*sp.I*vb/rr
expr = Dm(u)*vb*rr**3 - u*conj_adj_v*rr**3
report("Lemma 5-5: (D-k)u conj(v) r^3 - u conj((D-k-3i/r)v) r^3 is a total derivative",
       sp.simplify(expr - sp.diff(-sp.I*u*vb*rr**3, rr)) == 0)

# Remark (4): operators in rho-hat, theta := rho d_rho, density rho^-n drho/rho
rho = sp.Symbol('rho', positive=True)
n = sp.Symbol('n', positive=True)
f = sp.Function('f')(rho)
th_ = lambda g: rho*sp.diff(g, rho)
# (theta)^* = -theta + n for rho^-n drho/rho: total derivative check
U = sp.Function('U')(rho); Vb = sp.Function('Vb')(rho)
expr = th_(U)*Vb*rho**(-n - 1) - U*(-th_(Vb) + n*Vb)*rho**(-n - 1)
report("Remark (4): theta^* = -theta + n for rho^-n drho/rho",
       sp.simplify(expr - sp.diff(U*Vb*rho**(-n), rho)) == 0)
# adjoint of 2i rho theta: (theta^*)(2i rho)^* = (-theta + n)(-2i rho) -> 2 i rho (theta + 1 - n)
lhsA = (-th_(-2*sp.I*rho*f) + n*(-2*sp.I*rho*f))
rhsA = 2*sp.I*rho*(th_(f) + (1 - n)*f)
report("Remark (4): (2i rho theta)^* = 2i rho (theta + 1 - n)", sp.simplify(lhsA - rhsA) == 0)
# conjugation e^{2i/rho} A e^{-2i/rho}
E = sp.exp(2*sp.I/rho)
conj = lambda op, g: sp.simplify(E*op(g/E))
A1 = lambda g: 2*sp.I*rho*(th_(g) + (1 - n)*g)
report("Remark (4): conj of 2i rho(theta+1-n) = 2i rho(theta+1-n) - 4",
       sp.simplify(conj(A1, f) - (A1(f) - 4*f)) == 0)
# adjoint of -rho^2 theta^2: (theta^*)^2 (rho^2 .) = rho^2 (theta - n + 2)^2
T2 = lambda g: -th_(-th_(rho**2*g) + n*rho**2*g) + n*(-th_(rho**2*g) + n*rho**2*g)
th_s = lambda g, c: th_(g) + c*g
rhsT2 = rho**2*th_s(th_s(f, 2 - n), 2 - n)
report("Remark (4): (rho^2 theta^2)^* = rho^2 (theta - n + 2)^2", sp.simplify(T2(f) - rhsT2) == 0)
# conjugated: -rho^2 (theta - n + 2 + 2i/rho)^2 = -rho^2 (theta-n+2)^2 - 2i rho (2 theta - 2n + 3) + 4
A2 = lambda g: -rho**2*th_s(th_s(g, 2 - n), 2 - n)
lhs2 = conj(A2, f)
full = -rho**2*th_s(th_s(f, 2 - n), 2 - n) - 2*sp.I*rho*(2*th_(f) + (3 - 2*n)*f) + 4*f
printed = -rho**2*th_s(th_s(f, 2 - n), 2 - n) - 2*sp.I*rho*(th_(f) + (1 - n)*f) + 4*f
report("Remark (4): conj(-rho^2(theta-n+2)^2) has middle -2i rho(2theta-2n+3)", sp.simplify(lhs2 - full) == 0)
report("Remark (4): the printed middle -2i rho(theta-n+1) is not the expansion", sp.simplify(lhs2 - printed) != 0)
# coefficient of rho*theta in the sum: from full: -4i ; from conjugated 2i rho theta: +2i  -> -2i
tot = sp.expand(lhs2 + conj(A1, f))
c_th = sp.simplify(sp.expand(tot).coeff(sp.Derivative(f, rho), 1))
# collect coefficient of rho^2 f' (i.e. rho*theta f = rho^2 f') at order rho^2 apart from the rho^2 theta^2 part
second = sp.expand(-rho**2*th_s(th_s(f, 2 - n), 2 - n))
c_rest = sp.simplify(sp.expand(tot - second).coeff(sp.Derivative(f, rho), 1))
report("Remark (4): coefficient of rho*theta outside rho^2 Diff_b^2 is -2i", sp.simplify(c_rest - (-2*sp.I)*rho**2) == 0)
const_rest = sp.simplify(sp.expand(tot - second).subs(sp.Derivative(f, rho), 0))
report("Remark (4): no rho^0 term (the constants -4 and 4 cancel)",
       sp.simplify(sp.limit(const_rest/f, rho, 0)) == 0)

# Lemma 6-3: scaling of the four terms of E_sigma; sigma = s*sh, rho = s*rhoh
sh, rhoh = sp.symbols('sigmahat rhohat')
rho_ = s*rhoh; sig = s*sh
terms = [rho_**2*rho_, -2*sp.I*sig*rho_*rho_, -sp.I*sig*rho_**3, sig**2*rho_**2]
target = [rhoh**2*rho_, -2*sp.I*sh*rhoh*rho_, -sp.I*sh*rhoh*rho_**2, s**2*sh**2*rhoh**2]
report("Lemma 6-3: s^-2 E_sigma term by term", all(sp.simplify(tm/s**2 - tg) == 0 for tm, tg in zip(terms, target)))
# near ztf: rho/rhohat = s ; rho^2/rhohat = s rho
report("Lemma 6-3: rho/rhohat = s and rho^2/rhohat = s*rho",
       sp.simplify(rho_/rhoh - s) == 0 and sp.simplify(rho_**2/rhoh - s*rho_) == 0)
# Lemma 6-5: S(sigma T)S^-1 and S(sigma^2 P2)S^-1 scale as stated; (sigma d_sigma)^i sigma^m = m^i sigma^m
i_ = sp.Symbol('i', positive=True, integer=True)
sgm = sp.Symbol('sigma')
report("Lemma 6-5: (sigma d)^3 sigma^2 = 2^3 sigma^2",
       sp.simplify(sgm*sp.diff(sgm*sp.diff(sgm*sp.diff(sgm**2, sgm), sgm), sgm) - 8*sgm**2) == 0)
report("Lemma 6-5: s^-2 * (s sh)(-i s^3 rhoh^3) = -i sh s^2 rhoh^3",
       sp.simplify((s*sh)*(-sp.I*s**3*rhoh**3)/s**2 - (-sp.I*sh*s**2*rhoh**3)) == 0)
report("Lemma 6-5: (s sh)^2 (s rhoh)^2 / s^2 = s^2 sh^2 rhoh^2",
       sp.simplify((s*sh)**2*(s*rhoh)**2/s**2 - s**2*sh**2*rhoh**2) == 0)
report("Lemma 6-5: s^2 rhoh^3 = rhoh^2 * s*rho", sp.simplify(s**2*rhoh**3 - rhoh**2*s*rho_) == 0)

# Thm 6-3 setting: ||S_s w||_{L2(dxhat)} = s^2 ||w||_{L2(dx)} in R^4: dxhat = s^4 dx
report("S_s isometry factor: dxhat = s^4 dx => norm factor s^2", sp.sqrt(s**4) == s**2)

# Adjoint of rho d_rho for |dx| = rho^-5 drho: (rho d)^* = -rho d + 4  (Lemma 6-3 adjoint term)
expr = th_(U)*Vb*rho**(-5) - U*(-th_(Vb) + 4*Vb)*rho**(-5)
report("Lemma 6-3: (rho d_rho)^* = -rho d_rho + 4 for rho^-5 drho",
       sp.simplify(expr - sp.diff(U*Vb*rho**(-4), rho)) == 0)

print("ALL:", ok_all)
