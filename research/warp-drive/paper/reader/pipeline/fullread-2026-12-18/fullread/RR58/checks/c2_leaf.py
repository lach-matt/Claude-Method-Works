#!/usr/bin/env python3.13
"""RR58 check 2: the leaf constants of lem:tl5-hft-leaf and lem:tl5-hfp-leaf.
(i) the so(4) relations and the Casimir on the vector representation (sympy, exact);
(ii) C_(E,0)^2 = 1/12 exactly (sympy summation);
(iii) the algebra of lem:tl5-hfp-leaf: (4/3)(1+c+c^2) - (1+c)^2 = (1-c)^2/3, (1+c)^2/2 <= 1+c+c^2,
      (2/9)^(1/2) < 0.48, 6 C_(S^3)^2 = 1/2;
(iv) orientation only (mpmath partial sums, not evidence for a bound): C_(E,r)^2, C_(E,r)^#^2 for r <= 4,
     against p_r/12 = (1 + 12 r^2 + 144 r^4)/12."""
import sympy as sp
import mpmath as mp

# (i) so(4) on R^4: K_ab = E_ab - E_ba
def K(a, b):
    M = sp.zeros(4)
    M[a-1, b-1] = 1; M[b-1, a-1] = -1
    return M
L = [K(2, 3), -K(1, 3), K(1, 2)]
M = [K(1, 4), K(2, 4), K(3, 4)]
br = lambda A, B: A*B - B*A
for sgn in (1, -1):
    J = [(L[i] + sgn*M[i])/2 for i in range(3)]
    c12 = br(J[0], J[1])
    # the text states [J1, J2] = -J3 and cyclic; with this sign convention of K_ab it may be +J3
    s = None
    for cand in (1, -1):
        if c12 == cand*J[2] and br(J[1], J[2]) == cand*J[0] and br(J[2], J[0]) == cand*J[1]:
            s = cand
    assert s is not None
    print('sign', sgn, ': [J1,J2] =', s, '* J3 (cyclic)')
Jp = [(L[i] + M[i])/2 for i in range(3)]; Jm = [(L[i] - M[i])/2 for i in range(3)]
assert all(br(Jp[i], Jm[l]) == sp.zeros(4) for i in range(3) for l in range(3))
Omega = -sum((K(a, b)**2 for a in range(1, 5) for b in range(a+1, 5)), sp.zeros(4))
assert Omega == 3*sp.eye(4)                       # c_(1/2,1/2) = 2(3/4) + 2(3/4) = 3
# Omega = -sum K_ab^2 = -2 (sum J+^2 + sum J-^2) (both su(2) Casimirs; each -sum J^2 = j(j+1))
assert Omega == -2*(sum((A**2 for A in Jp), sp.zeros(4)) + sum((A**2 for A in Jm), sp.zeros(4)))
print('so(4): Omega = 3 on R^4 = 2 j1(j1+1) + 2 j2(j2+1) at (1/2,1/2)')

# (ii) r = 0: pi = (l/2, l/2), m = 1, dim = (l+1)^2, 1 + c = (l+1)^2
n = sp.symbols('n', integer=True, positive=True)
CE0 = sp.summation(n**2/n**4, (n, 1, sp.oo))/(2*sp.pi**2)
assert sp.simplify(CE0 - sp.Rational(1, 12)) == 0
print('C_(E,0)^2 =', CE0)
c = sp.symbols('c', nonnegative=True)
# (iii)
assert sp.expand(sp.Rational(4, 3)*(1 + c + c**2) - (1 + c)**2 - (1 - c)**2/3) == 0
assert sp.expand((1 + c + c**2) - (1 + c)**2/2 - (1 + c**2)/2) == 0
assert sp.Rational(2, 9) < sp.Rational(48, 100)**2
assert 6*sp.Rational(1, 12) == sp.Rational(1, 2)
assert sp.Rational(4, 3) == sp.Rational(2, 9)*6
# sharp constant at r = 0: 1 + c + c^2 = n^4 - n^2 + 1 for c = n^2 - 1
assert sp.expand(1 + (n**2 - 1) + (n**2 - 1)**2 - (n**4 - n**2 + 1)) == 0
mp.mp.dps = 30
CE0s = mp.nsum(lambda k: k**2/(k**4 - k**2 + 1), [1, mp.inf])/(2*mp.pi**2)
print('C#_(E,0)^2 =', mp.nstr(CE0s, 12), ' (4/3)/12 =', mp.nstr(mp.mpf(1)/9, 12))
assert CE0s <= mp.mpf(1)/9

# (iv) orientation: e_j(r) in (2[0] + [1])^(x r), m_(j1 j2)(r), partial sums
def tensor(rep, other):
    out = {}
    for j1, a in rep.items():
        for j2, b in other.items():
            for j in range(abs(j1 - j2), j1 + j2 + 1):
                out[j] = out.get(j, 0) + a*b
    return out
base = {0: 2, 1: 1}
e = {0: {0: 1}}
for r in range(1, 5):
    e[r] = tensor(e[r-1], base)
    assert sum(m*(2*j + 1) for j, m in e[r].items()) == 5**r
print('e_j(r):', {r: e[r] for r in range(5)})

def CE(r, J2max, sharp):
    tot = mp.mpf(0)
    for t1 in range(0, J2max + 1):            # t = 2 j
        for t2 in range(max(0, t1 - 2*r), t1 + 2*r + 1):
            if (t1 + t2) % 2:
                continue
            m = sum(e[r].get(j, 0) for j in range(abs(t1 - t2)//2, (t1 + t2)//2 + 1))
            if m == 0:
                continue
            cc = mp.mpf(t1*(t1 + 2) + t2*(t2 + 2))/2
            den = (1 + cc + cc**2) if sharp else (1 + cc)**2
            tot += (t1 + 1)*(t2 + 1)*m/den
    return tot/(2*mp.pi**2)
for r in range(0, 5):
    a, b = CE(r, 400, False), CE(r, 800, False)
    s1 = CE(r, 800, True)
    pr = (1 + 12*r**2 + 144*r**4)/mp.mpf(12)
    print(f'r={r}: C_(E,r)^2 ~ {mp.nstr(a,8)} (2j<=400), {mp.nstr(b,8)} (2j<=800); '
          f'C#^2 ~ {mp.nstr(s1,8)}; ratio C#^2/C^2 ~ {mp.nstr(s1/b,6)}; p_r/12 = {mp.nstr(pr,8)}')
print('c2_leaf: all assertions passed')
