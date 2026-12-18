"""RR31 check 3: the commutator identity of lem:iv1-2-4, in a free associative algebra (sympy noncommutative symbols).

[L, Z1...Zl] = sum_{q=1}^l (-1)^(q-1) sum_{i1<...<iq} (ad_{Z_i1} ... ad_{Z_iq} L) prod_{j not in I} Z_j,
with ad_Z := [., Z], the product in increasing order of j. Checked for l = 1, ..., 5.
Also checks the induction step identity of the proof:
[L, Z1..Z(l+1)] = [L, Z1..Zl] Z(l+1) + [L, Z(l+1)] Z1..Zl - [ad_{Z(l+1)} L, Z1..Zl].
"""
import itertools
import sympy as sp

L = sp.Symbol('L', commutative=False)

def comm(A, B):
    return sp.expand(A*B - B*A)

def ad(Z, A):
    return comm(A, Z)

def prod(seq):
    out = sp.Integer(1)
    for s in seq:
        out = out*s
    return out

ok_all = True
for l in range(1, 6):
    Z = sp.symbols('Z1:%d' % (l + 1), commutative=False)
    lhs = comm(L, prod(Z))
    rhs = sp.Integer(0)
    for q in range(1, l + 1):
        for I in itertools.combinations(range(l), q):
            A = L
            for i in reversed(I):  # ad_{Z_i1}...ad_{Z_iq} L: innermost is Z_iq
                A = ad(Z[i], A)
            rest = [Z[j] for j in range(l) if j not in I]
            rhs += (-1)**(q - 1)*A*prod(rest)
    ok = sp.expand(lhs - rhs) == 0
    ok_all = ok_all and ok
    print('l =', l, ':', ok)
    if l >= 2:
        Zl1 = Z[-1]
        Zs = Z[:-1]
        step = comm(L, prod(Zs))*Zl1 + comm(L, Zl1)*prod(Zs) - comm(ad(Zl1, L), prod(Zs))
        print('   induction step identity:', sp.expand(lhs - step) == 0)
print('all:', ok_all)
