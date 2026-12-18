from fractions import Fraction as F
d0lo = F('1.333332740741267489126658250e-6'); d0hi = F('1.333332740741267489126658252e-6')
d1lo = F('3.333330462964850822194855e-7'); d1hi = F('3.333330462964850822194865e-7')
r1 = F('2.152870531513212732616'); r2 = r1 + F(1,10**21)
p,q = 356327, 1116082
lo = r1 + p*d0lo + q*d1lo - 3
hi = r2 + p*d0hi + q*d1hi - 3
print(float(p*d0lo), float(p*d0hi)); print(float(q*d1lo), float(q*d1hi))
print("excess in (", float(lo), ",", float(hi), ")")
print(lo > F('1.67477e-17'), hi < F('1.67488e-17'))
# check also lem:is-offsets (b) squared brackets for d0 (the first two squares)
a = F('750.000666666370370633744563329125'); b = F('750.000666666370370633744563329126')
print(a*a < 562501 < b*b)
