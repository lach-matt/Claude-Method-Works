#!/usr/bin/env python3.13
"""RR58 check 3: counts and polynomial identities of sec:tl5-hfs, sec:tl5-hfq and sec:tl5-hfx (sympy, exact).
beta_2 sharp (def at 5629), its first two values (used in varpi_2 of lem:tl5-hfs-mixed), its count against
(7/3)(4^k - 1), the hockey-stick identity, the coefficients c^Mq of lem:tl5-hfq-m, the numbers 98, 686, 602, 301,
and the first-order constant of lem:tl5-hfx-c1 / rem:tl5-hfx-what / proof of lem:tl5-hfz-c1."""
import sympy as sp
from math import comb

Lam = sp.symbols('L1:30', nonnegative=True)
def beta2(k, Lv):
    tot = sp.Integer(1)
    for l in range(1, k + 1):
        for j in range(1, l + 1):
            inner = 7 + 10*sum(comb(l - j, i)*Lv[i-1] for i in range(1, l - j + 1))
            tot += comb(l - 1, j - 1)*Lv[j-1]*inner
    return sp.expand(tot)
L1, L2 = Lam[0], Lam[1]
assert beta2(1, Lam) - 1 == 7*L1
assert sp.expand(beta2(2, Lam) - 1 - (14*L1 + 10*L1**2 + 7*L2)) == 0
# with nu^(a/2) Lambda_a (mu weights), as in varpi_2 of lem:tl5-hfs-mixed
mu = sp.symbols('mu', positive=True)
w = [sp.sqrt(mu)**a*Lam[a-1] for a in range(1, 30)]
assert sp.expand(beta2(1, w) - 1 - 7*sp.sqrt(mu)*L1) == 0
assert sp.expand(beta2(2, w) - 1 - (14*sp.sqrt(mu)*L1 + 10*mu*L1**2 + 7*mu*L2)) == 0
# recurrence beta2(k) - beta2(k-1) for the coefficient 7 = 5 + 2 cannot be checked without the
# text's derivation; the count of monomials with all Lambda = 1:
for k in range(1, 12):
    v = beta2(k, [1]*29) - 1
    assert v == 5*3**k - 3*2**k - 2, k
for k in range(1, 400):
    cnt = 5*3**k - 3*2**k - 2
    assert 3*cnt <= 7*(4**k - 1), k        # count <= (7/3)(4^k - 1), equality at k = 1
assert 3*(5*3 - 3*2 - 2) == 7*(4 - 1)
# hockey stick: sum_{l=j}^k C(l-1, j-1) = C(k, j)
for k in range(1, 30):
    for j in range(1, k + 1):
        assert sum(comb(l - 1, j - 1) for l in range(j, k + 1)) == comb(k, j)

# lem:tl5-hfq-m: the coefficients
g0, g1, sb = sp.symbols('g0 g1 sb', positive=True)
c1 = 480 + 6*16*g1*sb*(g0 + sp.sqrt(5))        # six sets S with |S| = 2; sum |c_m| = 16
c2 = 4 + 4*(g1*sb + g1*sb + g1**2*sb**2)      # four sets S with |S| = 3; three monomials
assert sp.expand(c1 - (480 + 96*g1*(g0 + sp.sqrt(5))*sb)) == 0
assert sp.expand(c2 - (4 + 4*g1*sb*(2 + g1*sb))) == 0
assert sp.binomial(4, 2) == 6 and sp.binomial(4, 3) == 4
# counts of words
assert 1 + 6 + 36 == 43 and 7*43 == 301 and 2*301 == 602 and 2*7*43 == 602
assert 49*2 == 98 and 343*2 == 686 and 7**4 == 49**2 and 16*5 == 80 and 6*80 == 480

# lem:tl5-hfx-c1: varpi' <= 1320 x^2 with x = Lambda_2^mu >= mu Lambda_1, mu^(3/2) Lambda_2
x = sp.symbols('x', nonnegative=True)
assert 6*(2*x)**2 + 36*(4*x + 2*x)**2 == 1320*x**2
assert 1320 <= 37**2
# rem:tl5-hfx-what: second entry smaller than C1 sharp when 8 Lambda <= k+1
K, X = sp.symbols('K X', nonnegative=True)
diff = sp.expand(43*(72*X**2 + 8*K**2) - (2*sp.sqrt(43)*K + sp.sqrt(2*1320)*X)**2)
q = sp.Poly(diff.subs(X, 1), K)
roots = sorted(sp.N(r_, 12) for r_ in sp.solve(q.as_expr(), K))
print('roots of 43(72+8t^2) - (2 sqrt43 t + sqrt2640)^2 in t = (k+1)/Lambda:', roots)
assert roots[1] < 8
assert sp.expand(43*(1 + 6*X)**2 - (1 + 37*X)**2) == 179*X**2 + 442*X + 42
# proof of lem:tl5-hfz-c1: 4 l^2 + 8 varpi' <= 43*4*(72 Lambda^2 + 2 kappa^2) given l^2 <= 43 kappa^2
assert 8*1320 <= 43*4*72 and 4*43 <= 43*4*2
print('c3_counts: all assertions passed')
