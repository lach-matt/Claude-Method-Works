"""RR54 checks of the numbers of sec:lambda0-norms, prop:lambda0, rem:envelope-dependence, rem:lambda0-norms-c,
rem:m22-value (exact rationals, and arb balls for the true values).

Run: python3 norms.py
"""
from fractions import Fraction as Q
from flint import arb, ctx

ctx.prec = 200


def check(cond, msg):
    assert cond, msg
    print("OK ", msg)


def D(s):
    return Q(s)


a_lo, a_hi = D("0.2698587885"), D("0.269858789")
# a^(-3/2) > 7.1333765  <=>  a^3 * 7.1333765^2 < 1 at the upper a
check(a_hi**3 * D("7.1333765")**2 < 1, "0.269858789^3 * 7.1333765^2 < 1  (a^-3/2 > 7.1333765)")
check(a_lo**3 * D("7.1333766")**2 > 1, "0.2698587885^3 * 7.1333766^2 > 1  (a^-3/2 < 7.1333766)")
check(a_hi**2 * D("13.7317809") < 1, "0.269858789^2 * 13.7317809 < 1  (a^-2 > 13.7317809)")
check(D("13.7317809") - D("7.1333766") / 2 == D("10.1650926"), "13.7317809 - 3.5666883 = 10.1650926")
check(D("7.1333766") / 2 == D("3.5666883"), "7.1333766/2 = 3.5666883")
# rem:envelope-dependence uses a^-3/2 > 7.133376
check(D("7.1333765") > D("7.133376"), "7.1333765 > 7.133376")
check(Q(4, 3) * D("1.3240711") * D("7.133376") > D("12.593309"), "(4/3)(1.3240711)(7.133376) > 12.593309")
ce = D("1.3240711")
A43 = Q(4, 3) * ce * D("7.1333765")
print("    (4/3)(1.3240711)(7.1333765) =", float(A43))
check(A43 > D("12.5934635"), "(4/3) alpha* > 12.5934635")
chis = ce**2 / 3 * D("10.1650926")
print("    (1.3240711^2/3)(10.1650926) =", float(chis))
check(chis > D("5.9403588"), "chi* > 5.9403588")
Bv = Q(3, 4) * D("12.5934635")**2 + 4 * D("5.9403588")**2
print("    (3/4)(12.5934635)^2 + 4(5.9403588)^2 =", float(Bv))
check(Bv > D("260.097942"), "B > 260.097942")
check(D("260.097942") > D("16.127552")**2, "260.097942 > 16.127552^2")
print("    16.127552^2 =", D("16.127552")**2, float(D("16.127552")**2))
check(str(float(D("16.127552")**2)).startswith("260.0979335"), "16.127552^2 = 260.0979335...")
# thresholds
check(D("0.0024433") * D("12.593309") > D("0.03076918"), "0.0024433 * 12.593309 > 0.03076918")
check(D("0.0019079") * D("16.127552") > D("0.03076975"), "0.0019079 * 16.127552 > 0.03076975")
check(D("0.0012228") * D("12.593309") > D("0.01539909"), "0.0012228 * 12.593309 > 0.01539909")
check(D("0.03076918") > D("0.030768560") and D("0.03076975") > D("0.030768560") and D("0.01539909") > D("0.0153989"),
      "products exceed the numerators")
print("    exact products:", float(D("0.0024433") * D("12.593309")), float(D("0.0019079") * D("16.127552")),
      float(D("0.0012228") * D("12.593309")))
check(D("0.030768560") / D("12.593309") < D("0.0024433"), "quotient (i)")
check(D("0.030768560") / D("16.127552") < D("0.0019079"), "quotient (ii)")
check(D("0.0153989") / D("12.593309") < D("0.0012228"), "quotient (iii)")
print("    quotients:", float(D("0.030768560") / D("12.593309")), float(D("0.030768560") / D("16.127552")),
      float(D("0.0153989") / D("12.593309")))
check(409 * D("0.0024433") < 1, "409 * 0.0024433 < 1")
print("    409*0.0024433 =", float(409 * D("0.0024433")), " 410*0.0024433 =", float(410 * D("0.0024433")))

# true values
q0 = (arb(9) / 1250) ** (arb(1) / 8)
a = q0 / 2
I = arb("0.3119283379175749610755158")
ce_t = (arb(35) / (64 * I)).sqrt()
al = ce_t * a ** (arb(-3) / 2)
chi_t = ce_t**2 / 3 * (a ** -2 - a ** (arb(-3) / 2) / 2)
B_t = (arb(4) / 3) * al**2 + 4 * chi_t**2
print("    true: a^-3/2 =", (a ** (arb(-3) / 2)).str(12), " a^-2 =", (a ** -2).str(12))
print("    true: (4/3)alpha* =", (4 * al / 3).str(12), " chi* =", chi_t.str(12), " sqrt(B) =", B_t.sqrt().str(12))

# rem:lambda0-norms-c
thr = D("12.593309") / (Q(4, 3) * D("7.1333765"))
print("    c_e threshold for 12.593309:", float(thr))
check(Q(4, 3) * D("1.3240549") * D("7.1333765") >= D("12.593309"), "12.593309 holds for c_e >= 1.3240549")
c2 = D("1.32404")
A43b = Q(4, 3) * c2 * D("7.1333765")
chib = c2**2 / 3 * D("10.1650926")
Bb = Q(3, 4) * A43b**2 + 4 * chib**2
print("    at c_e = 1.32404: (4/3)alpha* >", float(A43b), " sqrt(B) >", float(Bb) ** 0.5)
check(A43b > D("12.593167"), "(4/3) alpha* > 12.593167 at 1.32404")
check(Bb > D("16.12696")**2, "B > 16.12696^2 at 1.32404")
check(D("0.0024433") * D("12.593167") > D("0.030768560"), "0.0024433 * 12.593167 > 0.030768560")
check(D("0.0019079") * D("16.12696") > D("0.030768560"), "0.0019079 * 16.12696 > 0.030768560")
check(D("0.0012228") * D("12.593167") > D("0.0153989"), "0.0012228 * 12.593167 > 0.0153989")
print("    products at 1.32404:", float(D("0.0024433") * D("12.593167")), float(D("0.0019079") * D("16.12696")),
      float(D("0.0012228") * D("12.593167")))
c3 = D("1.3240867")
A43c = Q(4, 3) * c3 * D("7.1333765")
chic = c3**2 / 3 * D("10.1650926")
Bc = Q(3, 4) * A43c**2 + 4 * chic**2
print("    at c_e = 1.3240867: (4/3)alpha* >", float(A43c), " sqrt(B) >", float(Bc) ** 0.5)
check(A43c > D("12.593611"), "C_app > 12.593611 with sharper c_e")
check(Bc > D("16.127845")**2, "C_app > 16.127845 with sharper c_e")
# what is the smallest c_e for which the three bounds hold (orientation)
def bounds_hold(c):
    A_ = Q(4, 3) * c * D("7.1333765")
    ch_ = c**2 / 3 * D("10.1650926")
    B_ = Q(3, 4) * A_**2 + 4 * ch_**2
    return (D("0.0024433") * A_ > D("0.030768560") and (D("0.0019079")**2 * B_ > D("0.030768560")**2)
            and D("0.0012228") * A_ > D("0.0153989"))
lo, hi = D("1.30"), D("1.3240711")
for _ in range(60):
    mid = (lo + hi) / 2
    if bounds_hold(mid):
        hi = mid
    else:
        lo = mid
print("    smallest c_e for the three bounds ~", float(hi))
check(bounds_hold(D("1.32404")), "three bounds hold at c_e = 1.32404")

# rem:m22-value
M22 = D("2.207738")
Ci = D("12.593309") + M22
Cii2 = D("16.127552")**2 + M22**2
q1 = D("0.030768560") / Ci
q2sq = D("0.030768560")**2 / Cii2
q3 = D("0.0153989") / Ci
print("    with M22: quotients", float(q1), float(q2sq) ** 0.5, float(q3))
check(q1 < D("0.0020789"), "with M22: (i) < 0.0020789")
check(q2sq < D("0.0018902")**2, "with M22: (ii) < 0.0018902")
check(q3 < D("0.0010404"), "with M22: (iii) < 0.0010404")
print("ALL NORM CHECKS PASSED")
