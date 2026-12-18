"""RR54 numeric checks for lem:lambda0-point, sec:epsilon-one, X* in Omega (exact rationals + arb balls).

Run: python3 domain.py
"""
from fractions import Fraction as Q
from flint import arb, ctx

ctx.prec = 300
ok = []


def check(cond, msg):
    assert cond, msg
    print("OK ", msg)


F = Q
# (a)
q8 = F(72, 10**4)
check(q8 == F(9, 1250), "q0^8 = 72/10^4 = 9/1250")
check(F(539717577, 10**9)**8 < q8 < F(539717578, 10**9)**8, "0.539717577^8 < 0.0072 < 0.539717578^8")
qlo, qhi = F(539717577, 10**9), F(539717578, 10**9)
check(qlo / 2 == F(2698587885, 10**10) and qhi / 2 == F(269858789, 10**9), "a = q0/2 bounds 0.2698587885, 0.269858789")
check(4 / qhi**2 > F(1373, 100), "4/0.539717578^2 > 13.73")
q0 = arb(F(9, 1250).numerator) / arb(F(9, 1250).denominator)
q0 = q0 ** (arb(1) / 8)
print("    q0 =", q0.str(20))
# (b)
mu_end = 1 + F(2, 9) * F(105, 128)
check(mu_end == F(227, 192), "mu_end = 227/192")
check(F(1042752, 10**6)**4 < mu_end < F(1042753, 10**6)**4, "1.042752^4 < 227/192 < 1.042753^4")
# (c)
lo = qlo * F(1042752, 10**6)
hi = qhi * F(1042753, 10**6)
print("    products:", float(lo), float(hi))
check(lo > F(5627915, 10**7) and hi < F(5627922, 10**7), "q_end in (0.5627915, 0.5627922) from products")
qend = q0 * (arb(227) / 192) ** (arb(1) / 4)
print("    q_end =", qend.str(20))
# alternative from sec:profiles (ii): q_end^8 = 72 mu_end^2 l5^4
check(F(72) * mu_end**2 / 10**4 == F(51529, 5120000), "q_end^8 = 51529/5120000")
# (d)
V = F(9, 2)
check(V - F(5627922, 10**7) + F(2698587885, 10**10) > F(42, 10), "9/2 - q_end + a > 4.2 (using upper q_end, lower a)")
check(F(227, 48) / qhi**2 > F(1623497014, 10**8), "(227/48)/0.539717578^2 > 16.23497014")
check(F(227, 48) / qlo**2 < F(1623497021, 10**8), "(227/48)/0.539717577^2 < 16.23497021")
check(F(227, 192) * 4 == F(227, 48), "(227/192)(4/q0^2) = (227/48) q0^-2")
mstar = arb(227) / 48 / q0**2
print("    m* =", mstar.str(20))
# corner in Omega: v = tau_end + a <= V - q0 + a < V + 1
check(V - qlo + qhi / 2 < V + 1, "V - q0 + a < V + 1")
# (e) r_q' bound
check(qhi / 4 * F(2, 9) * F(133, 100)**2 < F(6, 100), "(q0/4)(2/9)(1.33)^2 < 0.06")
check(qhi / 4 * F(2, 9) * 9 < 1, "with c_e < 3: (q0/4)(2/9) 9 < 1")
# X* in Omega
a_hi = F(269858789, 10**9)
check(F(-2) < 2 - a_hi and 2 - F(2698587885, 10**10) < V - F(5627922, 10**7), "tau0 < 2 - a < V - q_end")
# sec:epsilon-one: s0 bounds via x^2 + 2 m* x < 1 test, with m* = (227/48) q0^-2 and q0^-2 = (1250/9)^(1/4)
s0 = (mstar**2 + 1).sqrt() - mstar
print("    s0 =", s0.str(20))
check(s0 > arb("0.030768559") and s0 < arb("0.030768560"), "0.030768559 < s0 < 0.030768560 (arb)")
# exact test from sec:profiles (iii): (24(1-x^2)/(227 x))^4 vs 1250/9
for x, sgn in [(F(30768559, 10**9), 1), (F(30768560, 10**9), -1)]:
    val = (24 * (1 - x**2) / (227 * x))**4
    print("    x =", float(x), " (24(1-x^2)/(227x))^4 =", float(val))
    check((val > F(1250, 9)) if sgn > 0 else (val < F(1250, 9)), "s0 test at x = %s" % float(x))
check(4 / qhi**2 - 1 > 12, "mu0/a^2 - 1 > 12")
# 1/(4 m*) < 0.0153989 with m* > 16.23497014
check(1 / (4 * F(1623497014, 10**8)) < F(153989, 10**7), "1/(4 * 16.23497014) < 0.0153989")
print("    1/(4m*) =", (1 / (4 * mstar)).str(15))
# outer boundary epsilon (sec:profiles (ii)) quoted in sec:epsilon-one
eps_out_bound = (3 + F(227, 192) / F(134372, 10**4)**2) / 5
check(eps_out_bound < F(6013096, 10**7), "eps_out < 0.6013096")
check(F(5628, 10**4)**8 > F(51529, 5120000), "0.5628^8 > q_end^8")
print("ALL DOMAIN CHECKS PASSED")
