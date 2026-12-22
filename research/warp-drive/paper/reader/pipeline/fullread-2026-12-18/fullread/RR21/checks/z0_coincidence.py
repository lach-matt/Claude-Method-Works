"""RR21-n2: what meets at z = 0 in the scalar-type root chains of prop iii-f1-2-3.

iota^Y_(sl,l+j) = 1/2 + sqrt(1/4 + s_(l,j)), s_(l,1) < s_(l,2) the roots of
Q_l(s) = s^2 - (2 + 2k + z) s + k(k + 1) + z k, k = l(l + 2) (chapter lines 494-496).
Integer roots at sl: -l, 2 - l, l + 2, l + 4 (line 436-437). Run: python3 z0_coincidence.py
"""
import sympy as sp

s, z, l = sp.symbols('s z l', positive=True)
k = l*(l + 2)
Q = s**2 - (2 + 2*k + z)*s + k*(k + 1) + z*k
roots = sorted(sp.solve(Q.subs(z, 0), s), key=lambda e: e.subs(l, 3))
iota = [sp.simplify(sp.Rational(1, 2) + sp.sqrt(sp.Rational(1, 4) + r)) for r in roots]
iota = [sp.simplify(sp.sqrtdenest(i)) for i in iota]
print("z = 0: s roots", roots, " iota_(l+1), iota_(l+2) =", iota)
for L in range(2, 40):
    i1, i2 = [sp.nsimplify(i.subs(l, L)) for i in iota]
    assert (i1, i2) == (L + 1, L + 2), (L, i1, i2)
    assert 2 - i2 == -L          # meets the integer root -l
    assert 1 + i1 == L + 2       # meets the integer root l + 2
    assert 2 - i1 == 1 - L and 1 - L not in (-L, 2 - L, L + 2, L + 4)   # meets a bound, not a root
    assert 1 + i2 == L + 3 and L + 3 not in (-L, 2 - L, L + 2, L + 4)   # meets a bound, not a root
# for z > 0 small both are off the integers (the chapter's z > 0 assumption)
for L in (2, 3, 10):
    for zz in (sp.Rational(1, 100), sp.Rational(1, 2)):
        r = sp.solve(Q.subs({z: zz, l: L}), s)
        ii = sorted(float(sp.Rational(1, 2) + sp.sqrt(sp.Rational(1, 4) + x)) for x in r)
        assert L + 1 < ii[0] < L + 1.25 and L + 2 < ii[1] < L + 2.25, (L, zz, ii)
print("PASS: at z = 0, 2 - iota_(sl,l+2) = -l and 1 + iota_(sl,l+1) = l + 2 (l = 2..39); "
      "2 - iota_(sl,l+1) = 1 - l and 1 + iota_(sl,l+2) = l + 3 meet bounds only")
