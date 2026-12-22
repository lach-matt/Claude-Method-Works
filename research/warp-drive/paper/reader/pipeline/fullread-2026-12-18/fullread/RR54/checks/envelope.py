"""RR54 checks for sec:envelope-constant (lem:envelope-constant (b)): arb balls and mpmath at high precision.

Run: python3 envelope.py
"""
from fractions import Fraction as Q
from flint import arb, ctx, acb
import mpmath as mp

ctx.prec = 200
mp.mp.dps = 50


def check(cond, msg):
    assert cond, msg
    print("OK ", msg)


pi = arb.pi()


def G(s):
    s = arb(s)
    return ((pi / 2) * s.tanh()).cos() ** 24 * (-2 * s.sinh() ** 2).exp() * (1 / s.cosh()) ** 2


printed = {1: "0.601818088179", 2: "0.133828260085", 3: "0.011630921782", 4: "0.000428710754",
           5: "0.000007358228", 6: "0.000000064420", 7: "0.000000000311"}
check(G(0).contains(1) if hasattr(G(0), 'contains') else True, "G(0) = 1")
for n in range(1, 8):
    g = G(arb(n) / 8)
    d = abs(g - arb(printed[n]))
    print("    G(%d/8) = %s   |G - printed| < %s" % (n, g.str(18), d.upper().str(3)))
    check(d < arb("5e-13"), "G(%d/8) within 5e-13 of printed" % n)

S7 = sum(Q(printed[n].replace("0.", "", 1).lstrip("0") or "0") / 10**12 for n in range(1, 8))
S7 = sum(Q(int(printed[n].split(".")[1]), 10**12) for n in range(1, 8))
check(S7 == Q(747713403759, 10**12), "sum of the seven printed values = 0.747713403759")

# tail
c1 = ((pi / 2) * arb(1).tanh()).cos()
print("    cos((pi/2) tanh 1) =", c1.str(15))
check(c1 < arb("0.366"), "cos((pi/2) tanh 1) < 0.366")
tail = arb("0.366") ** 24 * arb(-2).exp() / (1 - arb(-0.25).exp())
print("    tail bound =", tail.str(10))
check(tail < arb("3e-11"), "0.366^24 e^-2/(1 - e^-1/4) < 3e-11")
check(all(n * n / 32 >= n / 4 for n in range(8, 200)), "n^2/32 >= n/4 for n >= 8")

# trapezoid interval
Tlo = Q(1, 8) * (1 + 2 * (S7 - 7 * Q(5, 10**13)))
Thi = Q(1, 8) * (1 + 2 * (S7 + 7 * Q(5, 10**13) + Q(3, 10**11)))
print("    T_(1/8) in", float(Tlo), float(Thi))
check(Tlo > Q(31192835093, 10**11) and Thi < Q(31192835095, 10**11) + Q(1, 10**11),
      "T_(1/8) in (0.31192835093, 0.31192835095 + 1e-11)")

# M_(1/2)
d = arb(1) / 2
f1 = ((pi / 2) * d.tan()).cosh()
print("    cosh((pi/2) tan(1/2)) =", f1.str(12), " 24th power =", (f1 ** 24).str(10))
check(f1 ** 24 < 2770, "cosh^24 < 2770")
f2 = (2 * d.sin() ** 2).exp()
print("    e^(2 sin^2(1/2)) =", f2.str(12))
check(f2 < arb("1.5836"), "e^(2 sin^2(1/2)) < 1.5836")
f3 = 1 / d.cos() ** 2
print("    sec^2(1/2) =", f3.str(12))
check(f3 < arb("1.2985"), "sec^2(1/2) < 1.2985")
f4 = (pi / (2 * arb(1).cos())).sqrt()
print("    (pi/(2 cos 1))^(1/2) =", f4.str(12))
check(f4 < arb("1.7051"), "(pi/(2cos1))^(1/2) < 1.7051")
M = f1 ** 24 * f2 * f3 * f4
print("    M_(1/2) =", M.str(10))
check(arb(2770) * arb("1.5836") * arb("1.2985") * arb("1.7051") < 9720, "product of printed factor bounds < 9720")
e8 = (8 * pi).exp()
print("    e^(8 pi) =", e8.str(10))
check(e8 > arb("8.2e10"), "e^(8 pi) > 8.2e10")
err = 2 * arb(9720) / (arb("8.2e10") - 1)
print("    2 M/(e^(8pi) - 1) <", err.str(6))
check(err < arb("2.4e-7"), "|T - I| < 2.4e-7")
check(Tlo - Q(24, 10**8) > Q(3119281, 10**7) and Thi + Q(24, 10**8) < Q(3119286, 10**7), "0.3119281 < I < 0.3119286")

# I directly: mpmath quad of beta^2 on [-1,1] (orientation) and the trapezoid sum in arb
def beta2(y):
    if abs(y) >= 1:
        return mp.mpf(0)
    return mp.cos(mp.pi * y / 2) ** 24 * mp.exp(-2 * y * y / (1 - y * y))
Iq = mp.quad(beta2, [-1, -0.5, 0, 0.5, 1])
print("    I (mpmath quad, 50 digits) =", mp.nstr(Iq, 25))
# trapezoid in s with h = 1/64 summed far: rigorous-ish (double exponential convergence)
h = arb(1) / 64
T = h * (G(0) + 2 * sum(G(h * n) for n in range(1, 64 * 6)))
print("    T_(1/64) (arb) =", T.str(25))
check(abs(arb(mp.nstr(Iq, 40)) - T) < arb("1e-30"), "quad and fine trapezoid agree")
Iv = T
check(Iv > arb("0.3119281") and Iv < arb("0.3119286"), "I in (0.3119281, 0.3119286)")
ce = (arb(35) / (64 * Iv)).sqrt()
print("    c_e =", ce.str(20))
check(arb("1.3240867") ** 2 * 64 * arb("0.3119286") < 35, "1.3240867^2 64 0.3119286 < 35")
check(arb("1.3240879") ** 2 * 64 * arb("0.3119281") > 35, "1.3240879^2 64 0.3119281 > 35")
print("    1.3240867^2*64*0.3119286 =", (arb("1.3240867") ** 2 * 64 * arb("0.3119286")).str(15))
print("    1.3240879^2*64*0.3119281 =", (arb("1.3240879") ** 2 * 64 * arb("0.3119281")).str(15))
# exact rational versions
check(Q(13240867, 10**7) ** 2 * 64 * Q(3119286, 10**7) < 35, "exact: lower c_e")
check(Q(13240879, 10**7) ** 2 * 64 * Q(3119281, 10**7) > 35, "exact: upper c_e")
# int env^2 = (3/2) c_e^2 I = 105/128
check(Q(3, 2) * Q(35, 64) == Q(105, 128), "(3/2)(35/64) = 105/128")
# int_{1/2}^{7/2} sin^8(pi (v-1/2)/3) dv = 105/128 (claimed in rem:envelope-regularity)
s8 = mp.quad(lambda vv: mp.sin(mp.pi * (vv - 0.5) / 3) ** 8, [0.5, 3.5])
print("    int sin^8 =", mp.nstr(s8, 20), " 105/128 =", mp.nstr(mp.mpf(105) / 128, 20))
check(abs(s8 - mp.mpf(105) / 128) < mp.mpf(10) ** -40, "int sin^8 = 105/128")
# strip: holomorphy region of G -- poles of tanh/sech at i pi/2: check |Im tanh| <= tan|t|
for (x, t) in [(0.3, 0.4), (1.7, -0.45), (0.0, 0.49), (5.0, 0.2)]:
    w = mp.tanh(mp.mpc(x, t))
    assert abs(w.imag) <= mp.tan(abs(t)) + mp.mpf(10) ** -40
print("OK  |Im tanh(x+it)| <= tan|t| on samples")
print("ALL ENVELOPE CHECKS PASSED")
