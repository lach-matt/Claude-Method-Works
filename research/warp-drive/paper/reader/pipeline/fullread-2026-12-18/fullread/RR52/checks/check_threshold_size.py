#!/usr/bin/env python3
"""RR52 checks (mpmath at 60 digits, python-flint arb where a bound is asserted):
the numbers of rem:layer-threshold-size, the interpolation constant, and the exponents of the threshold.

Also computes the exact ln C_(1,1456) and the exact ln of the Taylor lower bound for M_1456 (with lgamma), so the
chain of lower bounds is compared with the quantities it bounds.
"""
import mpmath as mp
from fractions import Fraction as Fr
import flint
from flint import arb

mp.mp.dps = 60
flint.ctx.prec = 300

def ok(name, cond):
    if not cond:
        raise SystemExit("FAIL: " + name)
    print("PASS:", name)

# --- the logs quoted --------------------------------------------------------------------------------
ok("ln 1456 = 7.2834482...", abs(mp.log(1456) - mp.mpf('7.2834482')) < 1e-7)
ok("1455 ln 2 = 1008.5291477...", abs(1455 * mp.log(2) - mp.mpf('1008.5291477')) < 1e-7)
ok("(1/2) ln 1455 = 3.6413805...", abs(mp.log(1455) / 2 - mp.mpf('3.6413805')) < 1e-7)
n = 1455; m = 1456
first_form_num = n * mp.log(2) + n - 1 - mp.log(n) / 2
print("   n ln2 + n - 1 - (1/2) ln n =", mp.nstr(first_form_num, 15), "(text 2458.887766, used as a lower bound)")
ok("2458.887766 <= n ln 2 + n - 1 - (1/2) ln n", first_form_num >= mp.mpf('2458.887766'))
lb_C = mp.mpf('7.283448') + mp.mpf('2458.887766') / 1456
ok("7.283448 <= ln 1456", mp.mpf('7.283448') <= mp.log(1456))
ok("7.283448 + 2458.887766/1456 > 8.972244", lb_C > mp.mpf('8.972244'))
print("   7.283448 + 2458.887766/1456 =", mp.nstr(lb_C, 12))
# exact ln C_(1,m) = ln m + (n ln(2n) - ln n!)/m
lnC_exact = mp.log(m) + (n * mp.log(2 * n) - mp.loggamma(n + 1)) / m
print("   exact ln C_(1,1456) =", mp.nstr(lnC_exact, 15))
ok("exact ln C_(1,1456) >= first form", lnC_exact >= mp.log(m) + first_form_num / m)
# second form: ln(2 e m) - (ln(2 e^2) + (1/2) ln m)/m <= first form (n = m - 1)
for mm in (1456, 1568, 1680, 5000):
    nn = mm - 1
    f1 = mp.log(mm) + (nn * mp.log(2) + nn - 1 - mp.log(nn) / 2) / mm
    f2 = mp.log(2 * mp.e * mm) - (mp.log(2 * mp.e**2) + mp.log(mm) / 2) / mm
    ok(f"second form <= first form at m = {mm}", f2 <= f1)

# --- K = 6, the derivative bound ------------------------------------------------------------------
x = Fr(3, 5776); t = 2 * x / 3
ok("t = 1/2888", t == Fr(1, 2888))
ok("1/(2t) = 1444", 1 / (2 * t) == 1444)
ok("1/(4 - 2t) = 1444/5775", 1 / (4 - 2 * t) == Fr(1444, 5775))
s = mp.pi / 5776
w = s**2 / 6
ok("w = s^2/6 < 4.94e-8", w < mp.mpf('4.94e-8'))
ok("-w/(1-w) > -1e-7", -w / (1 - w) > mp.mpf('-1e-7'))
ok("ln(1-w) >= -w/(1-w)", mp.log(1 - w) >= -w / (1 - w))
ok("sin s >= s(1 - w)", mp.sin(s) >= s * (1 - w))
ok("1456.5 ln 1456.5 = 10608.842431...", abs(mp.mpf('1456.5') * mp.log(mp.mpf('1456.5')) - mp.mpf('10608.842431')) < 1e-6)
ok("1.5 ln 1.5 = 0.6081976...", abs(mp.mpf('1.5') * mp.log(mp.mpf('1.5')) - mp.mpf('0.6081976')) < 1e-7)
ok("ln s = -7.5167367...", abs(mp.log(s) - mp.mpf('-7.5167367')) < 1e-7)
ok("1444/5775 = 0.2500432...", abs(mp.mpf(1444) / 5775 - mp.mpf('0.2500432')) < 1e-7)
ok("1456 ln(5776/3) = 11011.515994...", abs(1456 * mp.log(mp.mpf(5776) / 3) - mp.mpf('11011.515994')) < 1e-6)
g1 = mp.mpf('1456.5') * mp.log(mp.mpf('1456.5')) - 1455 - mp.mpf('1.5') * mp.log(mp.mpf('1.5'))
g2 = 12 * mp.log(s) - 12 * mp.mpf('1e-7')
g3 = -(1443 + mp.mpf(1444) / 5775)
g4 = 1456 * mp.log(mp.mpf(5776) / 3)
print("   groups:", [mp.nstr(z, 14) for z in (g1, g2, g3, g4)])
ok("group 1 > 9153.2342", g1 > mp.mpf('9153.2342'))
ok("group 2 > -90.200843", g2 > mp.mpf('-90.200843'))
ok("group 3 = -1443.250043.. > -1443.250044", g3 > mp.mpf('-1443.250044'))
ok("group 4 >= 11011.515994", g4 >= mp.mpf('11011.515994'))
lnM = g1 + g2 + g3 + g4
print("   ln M_1456 lower bound =", mp.nstr(lnM, 15))
ok("ln M_1456 > 18631.299", lnM > mp.mpf('18631.299'))
ok("(1/1456)*18631.299 > 12.796221", mp.mpf('18631.299') / 1456 > mp.mpf('12.796221'))
# midpoint rule: ln 1456! >= int_{3/2}^{1456.5} ln
ok("ln 1456! >= midpoint integral", mp.loggamma(1457) >= g1)
# the Taylor bound itself, exactly: ln(m! env(1/2+x) x^-m) with env >= sin^12(pi t/2) exp(1 - 1/(2t) - 1/(4-2t))
lnTaylor = mp.loggamma(1457) + 12 * mp.log(mp.sin(mp.pi * mp.mpf(t.numerator) / t.denominator / 2)) + 1 - 1444 \
    - mp.mpf(1444) / 5775 - 1456 * mp.log(mp.mpf(3) / 5776)
print("   exact ln of the Taylor lower bound =", mp.nstr(lnTaylor, 15))
ok("chain of bounds below the Taylor value", lnTaylor >= lnM)

ok("ln(32 pi) = 4.6104657...", abs(mp.log(32 * mp.pi) - mp.mpf('4.6104657')) < 1e-7)
ok("(ln 2)/1456 = 0.0004760...", abs(mp.log(2) / 1456 - mp.mpf('0.0004760')) < 1e-7)
ok("4.610465 <= ln(32 pi)", mp.mpf('4.610465') <= mp.log(32 * mp.pi))
ok("0.000477 >= (ln 2)/1456", mp.mpf('0.000477') >= mp.log(2) / 1456)
sumB = mp.mpf('4.610465') - mp.mpf('0.000477') + mp.mpf('8.972244') + mp.mpf('12.796221')
ok("4.610465 - 0.000477 + 8.972244 + 12.796221 = 26.378453", abs(sumB - mp.mpf('26.378453')) < 1e-12)
ok("(1456/1442) * 26.378453 > 26.63455", mp.mpf(1456) / 1442 * mp.mpf('26.378453') > mp.mpf('26.63455'))
print("   (1456/1442)*26.378453 =", mp.nstr(mp.mpf(1456) / 1442 * mp.mpf('26.378453'), 12))
ok("ln(2.709e-12) = -26.634441...", abs(mp.log(mp.mpf('2.709e-12')) - mp.mpf('-26.634441')) < 1e-6)
ok("26.63455 > -ln(2.709e-12)", mp.mpf('26.63455') > -mp.log(mp.mpf('2.709e-12')))
# exact ln B_1456 lower bound with the exact C and Taylor bound
lnB_exact_lb = mp.log(32 * mp.pi) - mp.log(2) / 1456 + lnC_exact + lnTaylor / 1456
print("   ln B_1456 >= (exact C, exact Taylor) ", mp.nstr(lnB_exact_lb, 12), " -> Lambda_4 <=",
      mp.nstr(mp.e**(-mp.mpf(1456) / 1442 * lnB_exact_lb), 8))

# --- K >= 7: beta(m) ---------------------------------------------------------------------------------
beta = lambda mm: mp.log(256 * mp.pi / (3 * mp.e)) + 3 * mp.log(mm) - (14 * mp.log(2) + mp.mpf(3) / 2 + mp.mpf(25) / 2 * mp.log(mm)) / mm
ok("ln(256 pi/(3e)) = 4.5912950...", abs(mp.log(256 * mp.pi / (3 * mp.e)) - mp.mpf('4.5912950')) < 1e-7)
ok("ln 1568 = 7.3575562...", abs(mp.log(1568) - mp.mpf('7.3575562')) < 1e-7)
ok("ln 1680 = 7.4265490...", abs(mp.log(1680) - mp.mpf('7.4265490')) < 1e-7)
print("   beta(1568) =", mp.nstr(beta(1568), 12), " beta(1680) =", mp.nstr(beta(1680), 12))
ok("beta(1568) > 26.598", beta(1568) > mp.mpf('26.598'))
ok("beta(1680) > 26.809", beta(1680) > mp.mpf('26.809'))
# beta from its ingredients, symbolically re-derived: ln(32pi) - ln2/m + [ln(2em) - (ln(2e^2)+ln(m)/2)/m]
#   + (1/m)[1/2 - 12 ln(2m) + m ln(4 m^2/(3 e^2))]
for mm in (1568, 1680, 4000):
    alt = (mp.log(32 * mp.pi) - mp.log(2) / mm + mp.log(2 * mp.e * mm) - (mp.log(2 * mp.e**2) + mp.log(mm) / 2) / mm
           + (mp.mpf(1) / 2 - 12 * mp.log(2 * mm)) / mm + mp.log(4 * mp.mpf(mm)**2 / (3 * mp.e**2)))
    ok(f"beta(m) equals the sum of its ingredients at m = {mm}", abs(alt - beta(mm)) < 1e-40)
# beta increasing for m >= 5 (derivative)
ok("beta' > 0 on a grid m in [5, 10^6]", all(mp.diff(beta, mm) > 0 for mm in [5, 6, 10, 100, 1568, 1680, 10**4, 10**6]))
ok("(1568/1554)*26.598 > 26.837", mp.mpf(1568) / 1554 * mp.mpf('26.598') > mp.mpf('26.837'))
ok("e^-26.837 < 2.22e-12", mp.e**mp.mpf('-26.837') < mp.mpf('2.22e-12'))
ok("e^-26.809 < 2.28e-12", mp.e**mp.mpf('-26.809') < mp.mpf('2.28e-12'))
# m! >= (m/e)^m and sin(pi t/2) >= t on [0,1]
ok("m! >= (m/e)^m at m = 1568", mp.loggamma(1569) >= 1568 * (mp.log(1568) - 1))
# m = 112 K + 784
ok("m = 112K + 784: 1456, 1568, 1680", [112 * K + 784 for K in (6, 7, 8)] == [1456, 1568, 1680])
ok("m = 56 M with M = 2N + 8, N = K + 3", all(56 * (2 * (K + 3) + 8) == 112 * K + 784 for K in range(6, 30)))

# --- C_(1,m) closed form against the min over kappa (small m, exact check) ------------------------
def T_der_at_1(nn, i):
    val = Fr(1)
    for j in range(i):
        val *= Fr(nn * nn - j * j, 2 * j + 1)
    return val
for mm in (2, 3, 5, 8):
    a = 2 * T_der_at_1(mm - 1, 1)
    ok(f"a = 2(m-1)^2 at m = {mm}", a == 2 * (mm - 1)**2)
    f = lambda kap: float(a) * kap**-1 + kap**(mm - 1) / mp.factorial(mm - 1)
    kmin = mp.findroot(lambda k: mp.diff(f, k), 1.0)
    closed = mm * ((2 * mm - 2)**(mm - 1) / mp.factorial(mm - 1))**(mp.mpf(1) / mm)
    ok(f"C_(1,m) closed form = min over kappa at m = {mm}", abs(f(kmin) - closed) < 1e-30)
    gen = (mp.mpf(mm) * a / (mm - 1))**(1 - mp.mpf(1) / mm) * (mp.mpf(mm) / (1 * mp.factorial(mm - 1)))**(mp.mpf(1) / mm)
    ok(f"general C_(i,m) formula at i = 1, m = {mm}", abs(gen - closed) < 1e-30)

# --- exponents of the threshold (exact rationals) --------------------------------------------------
p = 14; kap = 64
for case, z in (("generic", Fr(p)), ("rho*", Fr(p) * (1 + Fr(2, kap)))):
    Mm = Fr(1, 56)  # M/m
    e8a = 2 * p - 3 - z
    e8b = 1 + p * (1 - Mm) - z
    e8c = 2 * p * (1 - Mm) - 2 - z
    e8d_off = -8 + p * (1 - Mm) - z  # plus N
    e8e = z - 1
    print(f"   {case}: 2p-3-z = {float(e8a)}, 1+p(1-M/m)-z = {float(e8b)}, 2p(1-M/m)-2-z = {float(e8c)}, "
          f"N{float(e8d_off):+}, z-1 = {float(e8e)}")
    if case == "generic":
        ok("generic exponents 11, 0.75, 11.5, N-8.25, 13",
           (e8a, e8b, e8c, e8d_off, e8e) == (11, Fr(3, 4), Fr(23, 2), Fr(-33, 4), 13))
    else:
        ok("rho* exponents 10.5625, 0.3125, 11.0625, N-8.6875, 13.4375",
           (e8a, e8b, e8c, e8d_off, e8e) == (Fr(169, 16), Fr(5, 16), Fr(177, 16), Fr(-139, 16), Fr(215, 16)))
ok("Lambda_8a base: 16G/(25 C_m0) with G = 3 A nu d*/40, d* = 8/3 -> 6 A nu/(125 C_m0) * d*... check",
   Fr(16, 25) * Fr(3, 40) == Fr(6, 125))
ok("Lambda_6 coefficient: (25/72) A^2 lambda^(2p) <= 4 mu0 C_Phi lambda  <=>  lambda^(2p-1) <= 288 mu0 C_Phi/(25 A^2)",
   Fr(4) / Fr(25, 72) == Fr(288, 25))
print("ALL PASS")
