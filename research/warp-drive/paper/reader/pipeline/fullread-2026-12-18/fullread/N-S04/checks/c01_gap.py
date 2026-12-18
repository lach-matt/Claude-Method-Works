"""N-S04 c01: the gap.  thm:ii-a1-5-4 (B) asks for H s <= 0 on a neighbourhood in phase space of the backward
segments; the results cited at the uses give the sign on the characteristic set only.

A. The stationary 3b model over iota+ (s05, the H formula after eq:ii-b-2/3-2 and eq:ii-b-3-4), with |eta|^2 kept as one
   variable Q (the angular part H_{|eta|^2} preserves |eta|^2 and acts on nothing else used here).  Exact identities:
   Hbar xi^ = -2(2 - xi^) xi^,  Hbar f_T = 2/varrho,  Hbar p = -4(1 - xi^) p  for p := sigma^-2 Gbar_3b.
B. A slab order (the s07 definition: +-H s <= 0 on dSigma^+-) that is not monotone on any neighbourhood:
   s_k := s0 + k c(rho_K) p.  On Sigma, Hbar s_k = 0; at points with p < 0, arbitrarily near Sigma, Hbar s_k > 0, and
   then the term 2(H k) log rho_inf of Q_eps in prop:ii-a1-5-3 tends to -infinity at fibre infinity.
C. Monotonicity on a neighbourhood is not invariant under l -> f l (f > 0 a function of the base), which s06 uses
   (L' = W'^-1 P): flat model, s = xi/tau has H_G s = 0 identically but H_{fG} s = G xi / tau^2 (f = 1 + t).
Negative controls: k = 0; p = 0; f constant.
"""
import sympy as sp

rK, rp, sig, xi, Q, k = sp.symbols('rho_K rho_p sigma xi Q k', real=True)


def H3b(F):
    """H_{Gbar_3b} F, from the formula in s05 (ch. 24) before eq:ii-b-3-3; Q = |eta_3b|^2 is H-invariant."""
    return (2*(xi - sig)*(rK*sp.diff(F, rK) - rp*sp.diff(F, rp) + sig*sp.diff(F, sig))
            + 2*sig*xi*sp.diff(F, xi) + 2*xi*rK**2*sp.diff(F, rK))


def Hbar(F):
    return sp.simplify(-H3b(F)/sig)          # rho_inf = -1/sigma_3b


xh = xi/sig
qh = Q/sig**2
fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    fails += (not cond)


# A. identities (exact, off Sigma as well)
check('A1 Hbar xi^ = -2(2 - xi^) xi^ identically', sp.simplify(Hbar(xh) + 2*(2 - xh)*xh) == 0)
fT = (1 - xh)/rp
check('A2 Hbar f_T = 2/varrho identically', sp.simplify(Hbar(fT) - 2/rp) == 0)
check('A3 Hbar rho_K = 2(1-xi^)rho_K - 2 xi^ rho_K^2', sp.simplify(Hbar(rK) - (2*(1 - xh)*rK - 2*xh*rK**2)) == 0)
p = xh**2 - 2*xh + qh                         # sigma^-2 Gbar_3b
Gbar = -2*sig*xi + xi**2 + Q
check('A4 p = sigma^-2 Gbar_3b', sp.simplify(p - Gbar/sig**2) == 0)
check('A5 Hbar p = -4(1 - xi^) p identically', sp.simplify(Hbar(p) + 4*(1 - xh)*p) == 0)

# B. slab order with sign on Sigma only
c = rK**2
s_k = 7 + k*c*p
Hs = sp.factor(Hbar(s_k))
expected = k*p*(sp.diff(c, rK)*Hbar(rK) - 4*(1 - xh)*c)
check('B1 Hbar s_k = k p (c\' Hbar rho_K - 4(1 - xi^)c)', sp.simplify(Hs - expected) == 0)
# on Sigma: choose Q so that p = 0
X, Pv = sp.symbols('X P', real=True)       # X = xi^, Pv = p
sub = {xi: X*sig, Q: (Pv - X**2 + 2*X)*sig**2}
Hs_sub = sp.simplify(Hs.subs(sub))
check('B2 on Sigma (p = 0) Hbar s_k = 0', sp.simplify(Hs_sub.subs(Pv, 0)) == 0)
pt = {rK: sp.Rational(1, 2), X: sp.Rational(1, 10), k: 1, sig: -1, rp: sp.Rational(1, 1000)}
vals = []
for j in (3, 6, 12, 24):
    v = Hs_sub.subs(pt).subs(Pv, -sp.Rational(1, 10**j))
    vals.append(v)
    # the point is off Sigma at distance ~10^-j and still has |eta^|^2 = p - xi^2 + 2 xi^ > 0
    check(f'B3 p = -1e-{j}: Hbar s_k = {sp.nsimplify(v)} > 0 and |eta^|^2 > 0',
          v > 0 and (-sp.Rational(1, 10**j) - sp.Rational(1, 100) + sp.Rational(2, 10)) > 0)
check('B4 the positive value scales like |p| (arbitrarily near Sigma)', all(vals[i] / vals[i+1] == 10**[3, 6, 12][i]
                                                                        for i in range(3)))
# Q_eps: 2 C_z + bounded + 2 (H k) log rho_inf, with H k = H s > 0 fixed: -> -oo as rho_inf -> 0
r = sp.symbols('r', positive=True)
Cz, B = sp.symbols('C_z B', positive=True)
Qeps = 2*Cz + B + 2*vals[0]*sp.log(r)
check('B5 Q_eps -> -oo at fibre infinity where H s > 0', sp.limit(Qeps, r, 0, '+') == -sp.oo)
# negative controls
check('B6 control: k = 0 gives Hbar s = 0 everywhere', sp.simplify(Hs.subs(k, 0)) == 0)
check('B7 control: same point with p > 0 gives the other sign', Hs_sub.subs(pt).subs(Pv, sp.Rational(1, 1000)) < 0)

# C. rescaling of the symbol by a base function
t, x, tau, z = sp.symbols('t x tau xi_f', real=True)
G = -tau**2 + z**2


def Ham(a, F):
    return (sp.diff(a, tau)*sp.diff(F, t) + sp.diff(a, z)*sp.diff(F, x)
            - sp.diff(a, t)*sp.diff(F, tau) - sp.diff(a, x)*sp.diff(F, z))


s = z/tau
check('C1 H_G s = 0 identically (monotone on every neighbourhood)', sp.simplify(Ham(G, s)) == 0)
f = 1 + t
HfG = sp.simplify(Ham(f*G, s))
check('C2 H_{fG} s = G xi / tau^2', sp.simplify(HfG - G*z/tau**2) == 0)
v_plus = HfG.subs({t: 0, tau: 1, z: sp.Rational(1) + sp.Rational(1, 10**9)})
check(f'C3 H_(fG) s > 0 at G = +2e-9 (off Sigma, near it): {sp.N(v_plus, 5)}', v_plus > 0)
check('C4 control: f constant gives H_(fG) s = 0', sp.simplify(Ham(3*G, s)) == 0)

print('ALL PASS' if fails == 0 else f'{fails} FAIL')
