"""Second reader, RR44: exact checks (sympy 1.14, fractions).
1. RR44m4: with Bt := (2 + (1 + m)|Pi|) B, eta := 1/(4 Bt) and Bt X <= rho/4, the bound
   2 eta rho + (1 + (1 + T)|Pi|) B (eta rho + X) of the split step is <= rho for every T <= m, B >= 1 (symbolic),
   and with Bt := (2 + |Pi|) B it is > rho at an exact point (control).
2. RR44m2: the iterated use of lem:class-mixed-product (a) in the proof of (b) at a = s: every partial target
   s - (a_1 + ... + a_k) is >= 0 and every step has sigma1 + sigma2 - sigma = s, for all compositions with a_i >= 1.
3. RR44m3: f_z - A(u) dz = 0 and (f_z + R) - A(u) dz = R from the two equations (noncommutative symbols).
"""
import itertools
from fractions import Fraction as Fr
import sympy as sp

# 1 ------------------------------------------------------------------------------------------------
B, P, m, rho, T = sp.symbols('B P m rho T', positive=True)
Bt = (2 + (1 + m) * P) * B
eta = 1 / (4 * Bt)
X = rho / (4 * Bt)                       # largest X allowed by Bt X <= rho/4
total = 2 * eta * rho + (1 + (1 + T) * P) * B * (eta * rho + X)
gap = sp.simplify(rho - total.subs(T, m))
# gap = rho (Bt + B - 1)/(2 Bt) >= 0 for B >= 1
assert sp.simplify(gap - rho * (Bt + B - 1) / (2 * Bt)) == 0
assert sp.simplify(sp.diff(total, T)) != 0 and sp.simplify(sp.diff(total, T) - P * B * (eta * rho + X)) == 0
print("OK  m4: with (2+(1+m)|Pi|)B the split-step bound is <= rho: rho - total(T=m) = rho (Bt + B - 1)/(2 Bt), "
      "increasing in T")
# control: the printed constant fails
Bt0 = (2 + P) * B
eta0 = 1 / (4 * Bt0)
X0 = rho / (4 * Bt0)
tot0 = 2 * eta0 * rho + (1 + (1 + T) * P) * B * (eta0 * rho + X0)
val = tot0.subs({B: 1, P: 1, m: 100, rho: 1000, T: 47})
assert val > 1000, val
print("OK  m4 control: with (2+|Pi|)B, B=1, |Pi|=1, T=47 <= m=100, the bound is %s > rho = 1000" % sp.nsimplify(val))

# 2 ------------------------------------------------------------------------------------------------
cnt = 0
for s in range(2, 9):
    for a in range(1, s + 1):                        # a = s included
        for l in range(1, a + 1):
            for comp in itertools.product(range(1, a + 1), repeat=l):
                if sum(comp) > a:
                    continue
                tgt = s - comp[0]
                assert tgt >= 0
                for ai in comp[1:]:
                    new = tgt - ai
                    assert new >= 0 and tgt >= new and (s - ai) >= new
                    assert tgt + (s - ai) - new == s
                    tgt = new
                assert tgt == s - sum(comp) >= s - a >= 0
                cnt += 1
print("OK  m2: %d compositions (s = 2..8, a <= s): partial targets >= 0 and each step's excess is s" % cnt)

# 3 ------------------------------------------------------------------------------------------------
Au, As, du, dus, Fu, Fs, R = sp.symbols('A_u A_s Du Dus F_u F_s R', commutative=False)
Fs_from_eq = As * dus - R                 # A(u_*) D u_* = F(u_*) + R
Fu_from_eq = Au * du                      # A(u) D u = F(u)
fz = Fu_from_eq - Fs_from_eq - R - (Au - As) * dus
assert sp.expand(fz - Au * (du - dus)) == 0
assert sp.expand(fz + R - Au * (du - dus)) == R
print("OK  m3: f_z = A(u) D z exactly; f_z + R differs from it by R")
