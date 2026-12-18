"""RR40 check 1: Lemma uc-two-offsets and the numbers that use the offsets (exact rationals + arb balls)."""
from fractions import Fraction as F
from decimal import Decimal, getcontext
import flint
flint.ctx.prec = 400
getcontext().prec = 80

z = F(1, 250000)
# d0 = sqrt(9/4+z) - 3/2 ; 9/4+z = 562501/250000
assert F(9, 4) + z == F(562501, 250000)
# Q1 discriminant
disc = (8 + z) ** 2 - 4 * (12 + 3 * z)
assert disc == 16 + 4 * z + z * z
D = 1000001000001
assert disc == F(D, 250000 ** 2)
# 4(1/4 + s11) = 1 + 4*s11, s11 = ((8+z) - sqrt(disc))/2
# -> 17 + 2z - 2 sqrt(disc) = 17 + 2z - sqrt(D)/125000
print("disc ok")

def sq(s):
    return F(Decimal(s)) ** 2

for lo, hi, N in [("750.0006666663703706337445", "750.0006666663703706337446", 562501),
                  ("1000000.500000374999812500", "1000000.500000374999812501", D)]:
    assert sq(lo) < N < sq(hi), (lo, hi)
    print("sqrt bracket ok", N, float(sq(lo) - N), float(sq(hi) - N))
print("printed squares:")
print(" ", Decimal(lo) ** 2 if False else "")
for s in ["750.0006666663703706337445", "750.0006666663703706337446",
          "1000000.500000374999812500", "1000000.500000374999812501"]:
    print(s, "^2 =", Decimal(s) * Decimal(s))

# I bounds: I = 17 + 2z - sqrtD/125000; sqrtD in (lo, hi)
sDlo, sDhi = F(Decimal("1000000.500000374999812500")), F(Decimal("1000000.500000374999812501"))
print("1000000.500000374999812500/125000 =", Decimal(1000000.500000374999812500) if False else (Decimal("1000000.500000374999812500") / Decimal(125000)))
Ilo = 17 + 2 * z - sDhi / 125000
Ihi = 17 + 2 * z - sDlo / 125000
print("I in", Decimal(Ilo.numerator) / Decimal(Ilo.denominator), Decimal(Ihi.numerator) / Decimal(Ihi.denominator))
assert F(Decimal("9.000003999997000001499992")) <= Ilo and Ihi <= F(Decimal("9.0000039999970000015"))  # I strictly inside since sqrt(D) strictly inside
print("printed I bounds ok")
for s in ["3.0000006666660925929701631", "3.0000006666660925929701645"]:
    print(s, "^2 =", Decimal(s) * Decimal(s))
assert sq("3.0000006666660925929701631") < F(Decimal("9.000003999997000001499992"))
assert sq("3.0000006666660925929701645") > F(Decimal("9.0000039999970000015"))
sIlo, sIhi = F(Decimal("3.0000006666660925929701631")), F(Decimal("3.0000006666660925929701645"))
s5lo, s5hi = F(Decimal("750.0006666663703706337445")), F(Decimal("750.0006666663703706337446"))
d0lo, d0hi = (s5lo - 750) / 500, (s5hi - 750) / 500
d1lo, d1hi = (sIlo - 3) / 2, (sIhi - 3) / 2
dec = lambda q: Decimal(q.numerator) / Decimal(q.denominator)
print("d0 in", dec(d0lo), dec(d0hi))
print("d1 in", dec(d1lo), dec(d1hi))
assert F(Decimal("1.333332740741267489e-6")) <= d0lo and d0hi <= F(Decimal("1.3333327407412674892e-6"))
assert F(Decimal("3.3333304629648508155e-7")) <= d1lo and d1hi <= F(Decimal("3.3333304629648508225e-7"))
print("printed d0, d1 bounds ok")
a, b = 1109655, 31682
print("a d0 in", dec(a * d0lo), dec(a * d0hi))
print("b d1 in", dec(b * d1lo), dec(b * d1hi))
# printed bounds use the printed (rounded) d0,d1 bounds
pd0lo, pd0hi = F(Decimal("1.333332740741267489e-6")), F(Decimal("1.3333327407412674892e-6"))
pd1lo, pd1hi = F(Decimal("3.3333304629648508155e-7")), F(Decimal("3.3333304629648508225e-7"))
print("a*printed d0:", dec(a * pd0lo), dec(a * pd0hi))
print("b*printed d1:", dec(b * pd1lo), dec(b * pd1hi))
assert F(Decimal("1.479539342427251175506295")) <= a * pd0lo and a * pd0hi <= F(Decimal("1.479539342427251175728226"))
assert F(Decimal("0.0105606575727652403536671")) <= b * pd1lo and b * pd1hi <= F(Decimal("0.0105606575727652403758445"))
lo = F(Decimal("1.479539342427251175506295")) + F(Decimal("0.0105606575727652403536671")) - F(Decimal("1.4901"))
hi = F(Decimal("1.479539342427251175728226")) + F(Decimal("0.0105606575727652403758445")) - F(Decimal("1.4901"))
print("a d0 + b d1 - 1.4901 in", dec(lo), dec(hi))
assert F(Decimal("1.6415e-14")) < lo and hi < F(Decimal("1.6417e-14"))
# high-precision direct
d0 = flint.arb(F(562501, 250000).numerator) / flint.arb(250000)
d0 = d0.sqrt() - flint.arb(3) / 2
I = 17 + 2 * flint.arb(1) / 250000 - flint.arb(D).sqrt() / 125000
d1 = (I.sqrt() - 3) / 2
lam = flint.arb(15099) / 10000
print("direct: lam + a d0 + b d1 - 3 =", (lam + a * d0 + b * d1 - 3).str(25))
print("direct: a d0 + (b-1) d1 - 1.4901 =", (a * d0 + (b - 1) * d1 - flint.arb(14901) / 10000).str(10))
print("d0 =", d0.str(30), " d1 =", d1.str(30))
print("1/d1 =", (1 / d1).str(20), " 0.4901/d1 =", (flint.arb(4901) / 10000 / d1).str(20), " 5/d1 =", (5 / d1).str(20))
# lem:is-offsets lower bound used in uc-explicit
print("3.333330462964850822194855e-7 inside d1 interval?",
      d1lo < F(Decimal("3.333330462964850822194855e-7")) < d1hi,
      "below d1?", (d1 - flint.arb("3.333330462964850822194855e-7")).str(5))
print("3.333330462964850822194855*1.47030127 =", Decimal("3.333330462964850822194855") * Decimal("1.47030127"))
