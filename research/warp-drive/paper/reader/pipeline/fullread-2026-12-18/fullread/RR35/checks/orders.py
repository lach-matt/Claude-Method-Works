"""RR35: exact-rational checks of the order bookkeeping of Ch 44.
(1) eq:own-kstar with M = 15 + 2(k1+1), j = k1: the first entry is the maximum for a in (2,3), k1 >= 8, and equals
    k1 + 4 + (4k1+35)(k1+a)/(7-2a) (line 69); it exceeds d_1 + 14 = k1 + 10.
(2) the interpolation exponent identity of lem:own-e-flux (1).
(3) prop:own-poly: B_3 = -1, B_(J+1) = 2 + max(B_J + 1, J - 2).
(4) the order count of the proof of thm:own-data."""
from fractions import Fraction as Fr
import sympy as sp
def kstar_entries(a, M, j):
    sR = max(Fr(5, 2), Fr(2*M + 1) / (7 - 2*a))
    first = 4 + j + sR*(a + j)
    others = []
    for k in range(4, 9):
        th = Fr(k - 4, 5)
        for i in range(0, j + 2):
            others.append((3 + i + (sR*max(0, 2*a + 2 - k)/2 + (M + i)*th)/(1 - th), k, i))
    return sR, first, others
bad = 0
for k1 in list(range(8, 60)) + [100, 200, 400, 1000]:
    M = 15 + 2*(k1 + 1)
    for an in range(1, 100):
        a = 2 + Fr(an, 100)
        sR, first, others = kstar_entries(a, M, k1)
        assert sR == Fr(4*k1 + 35) / (7 - 2*a)
        assert first == k1 + 4 + Fr(4*k1 + 35)*(k1 + a)/(7 - 2*a)
        mo = max(others)
        if mo[0] >= first:
            bad += 1
        assert first > k1 + 10
print('(1) K* first entry is the max on a in (2,3) grid, k1 in 8..59 and 100..1000; violations:', bad)
sR, first, others = kstar_entries(Fr(299, 100), 15 + 2*9, 8)
print('    example a=2.99, k1=8: first =', float(first), ', largest other =', float(max(others)[0]), max(others)[1:])
K, i, M, th = sp.symbols('K i M theta')
ystar5 = K - 3 + M          # y_*^5 = lambda^(K-3+M)
lhs = (K - 3 - i) - ystar5*th          # lambda^(K-3-i) * y_*^(-(k-4)), (k-4) = 5 theta
rhs = (K - 3 - i)*(1 - th) - (M + i)*th
print('(2) interpolation exponent identity:', sp.simplify(lhs - rhs) == 0)
B = {3: -1}
for J in range(3, 20):
    B[J + 1] = 2 + max(B[J] + 1, J - 2)
print('(3) B_J:', B)
print('    B_J == 3J-9 for J >= 4:', all(B[J] == 3*J - 9 for J in range(4, 21)),
      '; B_(J+1) == B_J + 3 at J = 3:', B[4] == B[3] + 3, '(the text asserts it for every step)')
print('    G_(J+1) = (2/(J-2)) int S_q: coefficient of r^(-p-1) d_v G in -(1/2) box(r^-p G) at p=(J+1)/2 is (p-3/2) =',
      sp.simplify(sp.Rational(1, 2)*(2*sp.Symbol('p') - 3)).subs(sp.Symbol('p'), (sp.Symbol('J') + 1)/2))
# (4) thm:own-data order count
for d1 in [100, 300, 2000]:
    k1 = max(8, d1 + 4); kP = 2*k1 + 14; J = d1 + 10
    mp_max = 3   # Taylor orders: least m with p + m >= 9/2 over p in {3/2,2,5/2,...}
    ms = {p: min(m for m in range(0, 10) if p + m >= Fr(9, 2)) for p in [Fr(3, 2), Fr(2), Fr(5, 2), Fr(3), Fr(7, 2), Fr(4)]}
    print('(4) d1 =', d1, ': kP - 4 =', kP - 4, '= 2k1+10:', kP - 4 == 2*k1 + 10, '; kP >= 2d1+22 >= J+3:',
          kP >= 2*d1 + 22 >= J + 3, '; m_p =', {str(k): v for k, v in ms.items()}, '; 2(max m_p + k1 + 1) + 2 =',
          2*(max(ms.values()) + k1 + 1) + 2, '<= 2k1+10:', 2*(max(ms.values()) + k1 + 1) + 2 <= 2*k1 + 10)
