"""RR40 check 2: the counts and integers of sec:uc-eval (Lemmas uc-lambda, uc-n-iota, Prop. uc-explicit,
Thm uc-integer, Prop. uc-dependence, Cor. uc-two-offsets), redone in exact rational arithmetic."""
from fractions import Fraction as F
from math import floor, ceil
import flint
flint.ctx.prec = 300

def Fd(s):
    from decimal import Decimal
    d = Decimal(s)
    return F(d)

eK = Fd("1.4589e-10"); eU = Fd("1.4619e-10"); ep = Fd("1.459e-10")
dB0 = F(999, 1000) ** 2 * eK
dT0 = F(999, 1000) * eU
print("dB0 =", float(dB0), dB0 == Fd("1.4559836589e-10"))
print("dT0 =", float(dT0), dT0 == Fd("1.4604381e-10"))
# Prop uc-explicit: the three products
for m in (6868208951, 6868208952, 6868208953):
    print(f"14559836589*{m} =", 14559836589 * m)
print("1e20(1+eK) =", 10**20 * (1 + eK))
Llt = floor(1 / dB0); Lgt = floor((1 + eK) / dB0) + 1; Rb = Llt + 2
print("L_<, L_>, R_b =", Llt, Lgt, Rb)
assert (Llt, Lgt, Rb) == (6868208951, 6868208953, 6868208953)
# offsets d1 (ball)
D = 1000001000001
I = 17 + flint.arb(2) / 250000 - flint.arb(D).sqrt() / 125000
d1 = (I.sqrt() - 3) / 2
d1lo = Fd("3.333330462964850822194855e-7")  # lower bound printed in uc-explicit (from lem:is-offsets (b))
print("1/dB0 =", float(1 / dB0), "< 6.868209e9:", 1 / dB0 < Fd("6.868209e9"))
print("1/dT0 =", float(1 / dT0), "< 6.847261e9:", 1 / dT0 < Fd("6.847261e9"))
x = 1 / (2 * dB0 * dT0)
print("1/(2 dB0 dT0) =", float(x), "< 2.3514208e19:", x < Fd("2.3514208e19"), " exact ratio to bound", float(x / Fd("2.3514208e19")))
print("1/d1 < 3.0000026e6:", 1 / d1lo < Fd("3.0000026e6"), "  0.4901/d1 < 1470301.27:", Fd("0.4901") / d1lo < Fd("1470301.27"))
print("eK/dB0 =", float(eK / dB0), "= 1/0.998001:", eK / dB0 == 1 / Fd("0.998001"))
# the bounds of eq:uc-counts
Nlt = 1 / dB0; Ngt = (1 + eK) / dB0 + 1; Nb = 1 / dB0 + 1
print("N_<, N_>, N_b bounds:", float(Nlt), float(Ngt), float(Nb), " all < 6.86821e9:", max(Nlt, Ngt, Nb) < Fd("6.86821e9"))
Tlt = (1 + dB0 / 2) ** 2 / (2 * dB0 * dT0) + 1 / dB0
Tgt = (1 + eK + dB0 / 2) ** 2 / (2 * dB0 * dT0) + 2 * (1 + eK) / dB0 + 2
print("T_< <=", float(Tlt), " T_> <=", float(Tgt), " both < 2.35143e19:", max(Tlt, Tgt) < Fd("2.35143e19"))
print("(1+dB0/2)^2 - 1 =", float((1 + dB0 / 2) ** 2 - 1), " (1+eK+dB0/2)^2 - 1 =", float((1 + eK + dB0 / 2) ** 2 - 1))
print("2(1+eK)/dB0 + 2 =", float(2 * (1 + eK) / dB0 + 2))
T2fac = (1 + ep) / d1lo + 2
print("(1+eta2-eta1)/d1 + 2 <=", float(T2fac), "< 3.000005e6:", T2fac < Fd("3.000005e6"))
print("(1+1e-9)*3.0000026e6+2 =", float((1 + Fd('1e-9')) * Fd('3.0000026e6') + 2))
print("(1+1e-7)*3.0000026e6+2 =", float((1 + Fd('1e-7')) * Fd('3.0000026e6') + 2))
T2 = Fd("6.86821e9") * Fd("3.000005e6")
print("6.86821e9*3.000005e6 =", float(T2), "< 2.06047e16:", T2 < Fd("2.06047e16"))
W = Fd("0.4901") / d1lo + 1
print("W <=", float(W))
print("4(1/dT0 + 2) bound:", float(4 * (Fd("6.847261e9") + 2)))
print("3*6.86821e9+3 =", float(3 * Fd("6.86821e9") + 3), "< 2.060464e10:", 3 * Fd("6.86821e9") + 3 < Fd("2.060464e10"))
wl = 16 * Fd("1470302.27") * Fd("2.060464e10")
print("16*1470302.27*2.060464e10 =", float(wl), "< 4.84721e17:", wl < Fd("4.84721e17"))
first = 3 * (2 * Fd("2.35143e19") + Fd("2.06047e16"))
print("3(2*2.35143e19+2.06047e16) =", float(first), "< 1.4114762e20:", first < Fd("1.4114762e20"))
tot = Fd("1.4114762e20") + Fd("4.84721e17") + Fd("2.74e10")
print("sum =", float(tot), "< 1.41633e20:", tot < Fd("1.41633e20"))
# F_1 of prop uc-dependence, at the choice (with 1/d1 from the lower bound), against D_e
F1 = (3 * ((1 + dB0 / 2) ** 2 + (1 + eK + dB0 / 2) ** 2) / (2 * dB0 * dT0) + 3 * (3 + 2 * eK) / dB0 + 6 + 4 / dT0 + 8
      + 3 * ((1 + eK) / dB0 + 1) * ((1 + ep) / d1lo + 2) + 16 * (Fd("0.4901") / d1lo + 1) * ((3 + eK) / dB0 + 5))
print("F_1 at the choice =", float(F1), "<= 1.41633e20:", F1 <= Fd("1.41633e20"))
# Lemma uc-lambda
NL = 3683190611; k0 = 3; Js = 15000015; ls = 50
Jp = (Js + 1) * (ls + 1)
print("J' =", Jp, Jp == 765000816)
kmax = k0 + Jp * NL
print("kbar_max =", kmax, kmax == 2817643822898538579)
dPhi = 62 * NL + 2
print("62*NL =", 62 * NL, " dbar_Phi =", dPhi, " +8 =", dPhi + 8)
Ni = (k0 + 1) * NL + Jp * NL * (NL + 1) // 2
assert (Jp * NL * (NL + 1)) % 2 == 0
print("N_iota =", Ni, Ni == 5188959638229843970554286700, " < 5.18896e27:", Ni < Fd("5.18896e27"))
print("(NL+1)/2 =", (NL + 1) // 2)
Clev = 2 * Ni + NL + 529
print("C_lev =", Clev, "< 1.0378e28:", Clev < Fd("1.0378e28"))
# J_* bounds
print("5/1.4619e-10 =", float(5 / eU), " ceil =", ceil(5 / eU), " +2 =", ceil(5 / eU) + 2)
print("5/d1 ceil + 2 =", ceil(F(5) / d1lo) + 2, "(ceil of the lower-bound quotient)")
# Prop uc-dependence closed forms
Ilev = 34268829852
Ibase = 935 * Rb + 466 + 23524832 * (Rb + 3)
Rbase = 22097 + Ibase
T11 = Clev + Ilev + Rbase + 22
T12 = Clev + Ilev + 4 * kmax + 24
Cst = 6 * Ni + 3 * NL + 3 * Ilev + 8 * kmax + Ibase + dPhi + (NL + 2) * (dPhi + 30) + 45862
Dps = max(T11, T12) + 18 + 20565308337 * Llt + (Clev + Ilev - 9) * Lgt + 2 * Rbase
De = 141633 * 10**15
Dacc = De + 497 * Llt + Lgt * Clev + 935 * Rb + 466 + Cst
DNM = Dacc + Dps + dPhi
print("I_base =", Ibase, " R_base =", Rbase)
print("T11 < T12:", T11 < T12, " 4kmax+24 > Ibase+22119:", 4 * kmax + 24 > Ibase + 22119)
print("C_* =", Cst, "< 3.11338e28:", Cst < Fd("3.11338e28"))
print("D'_* =", Dps)
print("D_acc =", Dacc)
print("  printed 71277718119225469720805142747913308950 equal:", Dacc == 71277718119225469720805142747913308950)
print("D_NM  =", DNM)
print("  printed 142555436217695100271475851685218689090 equal:", DNM == 142555436217695100271475851685218689090)
print("21 D_NM + 6 =", 21 * DNM + 6, (21 * DNM + 6) == 2993664160571597105700992885389592470896)
print("D_acc < 7.12778e37:", Dacc < Fd("7.12778e37"), " D_NM < 1.42556e38:", DNM < Fd("1.42556e38"),
      " 21D_NM+6 < 2.99367e39:", 21 * DNM + 6 < Fd("2.99367e39"))
print("D_acc - L_> C_lev =", Dacc - Lgt * Clev, " (rem uc-missing says < 3.12e28)")
print("L_> C_lev =", Lgt * Clev)
print("1.0071*1.40639e20 =", float(Fd("1.0071") * Fd("1.40639e20")))
# Thm uc-integer lower bound at the choice
dh = Fd("1.46214e-10"); db = Fd("1.94137057e-8")
s = 3 * eK + 2 * dh + db
print("3eK+2dh+db =", float(s), "< 2.015e-8:", s < Fd("2.015e-8"))
print("eK*dh =", eK * dh == Fd("2.133116046e-20"), float(eK * dh))
R3 = 3 * (1 - Fd("2.015e-8")) / Fd("2.13312e-20")
print("3(1-2.015e-8)/2.13312e-20 =", float(R3), "> 1.40639e20:", R3 > Fd("1.40639e20"))
R3exact = 3 * (1 - s) / (eK * dh)
print("3R lower bound exact at choice =", float(R3exact), " D_e/3R_lb =", float(Fd('1.41633e20') / R3exact))
# Cor uc-two-offsets (a)
eK2 = Fd("1.6417e-14")
num = 1 - 3 * eK2 - 2 * dh - db
print("numerator =", float(num), "> 0.99999998:", num > Fd("0.99999998"), " 1-num =", float(1 - num))
print("eK*dh =", float(eK2 * dh), "< 2.4004e-24:", eK2 * dh < Fd("2.4004e-24"))
R = num / (eK2 * dh)
print("R >", float(R), " >4.16597e23:", R > Fd("4.16597e23"), " 0.99999998/2.4004e-24 =", float(Fd("0.99999998") / Fd("2.4004e-24")))
print("3*4.16597e23 =", float(3 * Fd("4.16597e23")), " 21*1.2497e24 =", float(21 * Fd("1.2497e24")))
