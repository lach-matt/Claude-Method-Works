#!/usr/bin/env python3
"""RR26: symbolic checks of identities used in chapter 39 (s20).

1. lem:iii-i4-1-2 (a): time-origin identity, with t_* = tbar - |x|, tbar - C' - t = -8 m0/|x|.
2. lem:iii-i6-1-4: h^aug(sigma)(Sigma) for Sigma = -sigma^2 |sigma|^(alpha-3) S', from eq:iii-i6-1-1.
3. lem:iii-i3-1-3 / eq:iii-i2-4-1: with Psi = Phi(sigma r), sigma d_sigma Psi = zeta Phi'(zeta), zeta = sigma r.
4. eq:iii-i6-2-8: the first components and rows telescope; third-component identity of eq:iii-i6-2-9.
5. sec:iii-i3-1: c <= 1/(8 sqrt 5) gives rhat = |sigma|<x> <= 1/8 on {r <= 2}.
6. lem:s20-rows: |B - I| <= 1/2 gives |B^-1| <= sum 2^-n = 2.
"""
import sympy as sp

# 1. lem:iii-i4-1-2 (a); differentials as formal symbols (the identity is linear in them)
t, C1, m0, r = sp.symbols('t Cprime m0 r', positive=True)
dS, dt, dr = sp.symbols('d_rS dt dr')       # d_rS stands for d(|x| S); S d|x| = S*dr
S = sp.symbols('S')
tbar = t + C1 - 8*m0/r                       # tbar - C' - t = -8 m0 / r
dtbar = dt + sp.diff(tbar, r)*dr             # d tbar
assert sp.simplify(sp.diff(tbar, r) - 8*m0/r**2) == 0   # d(tbar - t) = 8 m0 r^-2 dr
tstar = tbar - r
lhs = (tstar - C1)*dS + r*dS - r*S*dtbar - t*dS + r*S*dt
mid = (tbar - C1 - t)*dS - r*S*(dtbar - dt)
rhs = -8*m0/r*(dS + S*dr)
assert sp.simplify(lhs - mid) == 0 and sp.simplify(mid - rhs) == 0
print('1. lem:iii-i4-1-2 (a) identity: OK')

# 2. h^aug(Sigma)
sig = sp.symbols('sigma', positive=True)     # one sign; |sigma| = sigma; the other sign is the same with |sigma|
al = sp.symbols('alpha', positive=True)
Psi = sp.Function('Psi')(sig)
h, hb = sp.symbols('h_b h_breve')            # h_b(S'), h_breve_b(S') (linear, so scalars suffice)
Sigma_coef = -sig**2*sig**(al - 3)           # Sigma = coef * S'
haug = sp.diff(Psi/sig, sig)*Sigma_coef*h + sp.I/sig*Psi*Sigma_coef*hb
claim = sig**(al - 3)*(Psi*h - sig*sp.diff(Psi, sig)*h - sp.I*sig*Psi*hb)
assert sp.simplify(sp.expand(haug - claim)) == 0
# and |Sigma| = sigma^(alpha-1) = O(sigma^(1-eps)) at alpha = 2 - eps
eps = sp.symbols('epsilon', positive=True)
assert sp.simplify(sp.powsimp(sig**2*sig**(al - 3)).subs(al, 2 - eps) - sig**(1 - eps)) == 0
print('2. lem:iii-i6-1-4 formula for h^aug(Sigma) and Sigma_3 = O(|sigma|^(1-eps)): OK')

# 3. sigma d_sigma Phi(sigma r) = zeta Phi'(zeta) and r d_r Phi(sigma r) = zeta Phi'(zeta)
Phi = sp.Function('Phi')
z = sp.symbols('zeta')
expr1 = sig*sp.diff(Phi(sig*r), sig)
expr2 = r*sp.diff(Phi(sig*r), r)
target = (z*sp.diff(Phi(z), z)).subs(z, sig*r)
assert sp.simplify(expr1 - target.doit()) == 0 and sp.simplify(expr2 - target.doit()) == 0
print('3. sigma d_sigma Psi = r d_r Psi = zeta Phi\'(zeta): OK')

# 4. eq:iii-i6-2-8 telescoping (first components as symbols, rows as symbols)
fflat, f2, f4, f5, rho3 = sp.symbols('fflat f2 f4 f5 r_u3prime')
s = sp.symbols('sigma_s')
first = (fflat - f2) + s*(f2/s - f4) + s*(f4 - f5) + s*f5 - 0
rows = 0 + s*(rho3 + 0 + 0) - s*rho3
assert sp.simplify(first - fflat) == 0 and rows == 0
# third components: S1 = 0 + s*(Sigma3 + S4 + S5) - Sigma_r
Sig3, S4, S5, Sigr = sp.symbols('Sigma3 S4 S5 Sigma_r')
S1 = s*(Sig3 + S4 + S5) - Sigr
assert sp.simplify(S1/s - S4 - (Sig3 + S5 - Sigr/s)) == 0
print('4. eq:iii-i6-2-8 telescopes; sigma^-1 S1 - S4 = Sigma3 + S5 - sigma^-1 Sigma_r: OK')

# 5. cut-off: r <= 2 gives <x> <= sqrt 5; c <= 1/(8 sqrt5) gives rhat <= 1/8
c = 1/(8*sp.sqrt(5))
assert sp.simplify(c*sp.sqrt(1 + 2**2) - sp.Rational(1, 8)) == 0
print('5. c = 1/(8 sqrt5): rhat <= 1/8 on {r <= 2}: OK')

# 6. Neumann bound
assert sp.summation(sp.Rational(1, 2)**sp.Symbol('n', integer=True, nonnegative=True),
                    (sp.Symbol('n', integer=True, nonnegative=True), 0, sp.oo)) == 2
print('6. Neumann series bound 2: OK')
