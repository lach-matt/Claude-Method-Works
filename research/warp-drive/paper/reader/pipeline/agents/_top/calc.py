from fractions import Fraction as F
from math import floor
def c(n): return f"{n:,}"
NL = 16_747_199_999_999          # N̄_Λ
Jp = (15_000_015+1)*(50+1)
assert Jp == 765_000_816
Niota = 4*NL + Jp*NL*(NL+1)//2
print("N_iota", c(Niota), Niota == 107_279_395_180_026_392_909_234_131_199_999_996)
Clev = 2*Niota + NL + 529
print("C_lev", c(Clev), Clev == 214_558_790_360_052_785_818_485_009_600_000_520)
kmax = 3 + Jp*NL
print("kmax", c(kmax), kmax == 12_811_621_665_714_434_999_187)
Rb = 61_038_200_000_000
Ilev = 16*1_470_302 + 3 + 3*3_000_004 + 5*6_847_261_001
print("I_lev", c(Ilev), Ilev == 34_268_829_852)
Ibase = 469*Rb + 466*(Rb+1) + 16*1_470_302*(Rb+3)
print("I_base", c(Ibase), Ibase == 1_435_970_471_299_470_574_962)
X12 = 4*kmax + 24
T11 = 20_183 + 1_914 + Ibase + 22 + Clev + Ilev
T12 = Clev + Ilev + X12
print("X12", c(X12)); print("T11", c(T11)); print("T12", c(T12)); print("T12>T11", T12>T11)
dPhi = 62*NL + 2
print("dPhi", c(dPhi), dPhi == 1_038_326_399_999_940)
# c0 bound eq:cs-c0
c0 = 20_183 + 1_914 + T11 + 2*T12 + 11 + dPhi + (NL+2)*(dPhi+30)
print("c0", c(c0), c0 == 643_676_388_469_322_172_480_826_383_357_103_759)
seven = 1_587 + 44_227 + 3*Ilev + (8*kmax+48) + Ibase + dPhi + (NL+2)*(dPhi+30)
print("seven", c(seven), seven == 17_389_163_815_025_371_354_557_103_786)
print("6Niota+3NL+seven == c0", 6*Niota+3*NL+seven == c0)
print("2*20183+2*1914+33 =", 2*20183+2*1914+33, " 3*529=",3*529)
Cstar = 643_680_000_000_000_000_000_000_000_000_000_000
De = 1_258_700_000_000_000_000_000_000
Mc = 244_153_000_000_000
Dacc = De + Mc*Cstar
print("D_acc", c(Dacc), Dacc == 157_156_403_040_000_000_000_000_001_258_700_000_000_000_000_000_000)
print("21Dacc+6", c(21*Dacc+6), 21*Dacc+6 == 3_300_284_463_840_000_000_000_000_026_432_700_000_000_000_000_000_006)
print("Dacc < 1.57157e50", Dacc < 157157*10**45, " margin", c(157157*10**45 - Dacc))
print("21Dacc+6 < 3.30029e51", 21*Dacc+6 < 330029*10**46, " margin", c(330029*10**46-(21*Dacc+6)))
# rem:cs-sharpness checks
print("Cstar - 6Niota", c(Cstar-6*Niota), Cstar-6*Niota < 363*10**28)
print("c0 - 6Niota", c(c0-6*Niota), c0-6*Niota < 174*10**26)
print("(NL+2)(dPhi+30)", c((NL+2)*(dPhi+30)), (NL+2)*(dPhi+30) < 1739*10**25)
# K bound
eK = F(16416, 10**18)       # 1.6416e-14
db0 = F(998001,10**6)*eK
print("db0", float(db0), db0 == F(16383184416, 10**24))
inv = 1/db0
print("1/db0", float(inv), inv < F(61038195,10**6)*10**7*1)  # 6.1038195e13
Kreal = (2+eK)/db0 + 1
Kbar = floor(Kreal)
print("K <=", c(Kbar), float(Kreal))
Nbreal = inv + 1
print("N_b <=", float(Nbreal), Nbreal < Rb)
Dflat = De + Kbar*Clev + 469*Rb + 466*(Rb+1) + Cstar
print("D_flat", c(Dflat), float(Dflat), Dflat < 262*10**47)
print("2.62e49 - Dflat", c(262*10**47-Dflat))
Kbar_prev = 122_077*10**9
print("Kbar < 1.22077e14", Kbar < Kbar_prev)
Rbase = 20_183 + 1_914 + Ibase
print("R_base", c(Rbase))
k0 = 10 + 2 + 20_183 + 407 + 466*Rb
print("k0bar", c(k0), " k0+2", c(k0+2), " k0+5", c(k0+5))
Dstar = T12 + 14
print("D_star", c(Dstar), float(Dstar))
# fine bound on d
dfine = Dflat + Dstar + dPhi
print("d fine <=", c(dfine), float(dfine), dfine < 262*10**47)
print("2.62e49 - dfine", c(262*10**47 - dfine))
print("21 dfine + 6", c(21*dfine+6), float(21*dfine+6), 21*dfine+6 < 5503*10**47)
# cumulative reading
Dss = T12 + 18 + Kbar*(Clev + Ilev - 9) + Rbase
print("D_starstar", c(Dss), float(Dss), Dss < 262*10**47)
drob = Dflat + Dss + dPhi
print("d robust <=", c(drob), float(drob), drob < 524*10**47, drob < Dacc)
print("21 drob + 6", c(21*drob+6), float(21*drob+6), 21*drob+6 < 21*Dacc+6)
print("==== refined ====")
num = (2*10**18 + 16416)*10**6
den = 16_383_184_416
Kb = num // den
print("Kbar", c(Kb), den*Kb <= num < den*(Kb+1))
print("den*Kb", c(den*Kb)); print("num", c(num)); print("den*(Kb+1)", c(den*(Kb+1)))
# 1/db0 and N_b
print("10^24//den", c(10**24//den), "  N_b <= 10^24/den + 1 <", c(10**24//den + 2))
Df = De + Kb*Clev + 469*Rb + 466*(Rb+1) + Cstar
print("D_flat", c(Df), Df < 262*10**47, " < 2.6193e49?", Df < 26193*10**45)
print("  KbClev", c(Kb*Clev)); print("  469Rb+466(Rb+1)", c(469*Rb+466*(Rb+1)))
Dss = T12 + 18 + Kb*(Clev + Ilev - 9) + Rbase
print("D_ss", c(Dss), Dss < 26193*10**45)
print(" Kb*(Clev+Ilev-9)", c(Kb*(Clev+Ilev-9)))
dfine = Df + Dstar + dPhi
print("dfine", c(dfine), dfine < 262*10**47, dfine < 26193*10**45)
print("21dfine+6", c(21*dfine+6), 21*dfine+6 < 55005*10**46)
drob = Df + Dss + dPhi
print("drob", c(drob), drob < 52386*10**45, drob < Dacc)
print("21drob+6", c(21*drob+6), 21*drob+6 < 110009*10**46, 21*drob+6 < 21*Dacc+6)
print("Dacc - drob", c(Dacc - drob))
print("Dstar < 2.14559e35", Dstar < 214559*10**30)
print("Rbase+14", c(Rbase+14), " Rbase+11", c(Rbase+11))
print("Clev-11+Ilev", c(Clev-11+Ilev))
print("Clev-11+Ilev+X12", c(Clev-11+Ilev+X12), "< T12", Clev-11+Ilev+X12 < T12)
print("k0+2 <= Rbase+11", k0+2 <= Rbase+11, " 20183<=", 20183<=Rbase+11)
print("T11 < T12", T11 < T12, " Rbase < T12", Rbase<T12)
# sum lines for presentation
print("dPhi bound check 62*NL+2", c(62*NL+2))
print("check Dflat pieces sum:", De + Kb*Clev + (469*Rb+466*(Rb+1)) + Cstar == Df)
print("==== cumulative v2 ====")
Dp = T12 + 18 + Kb*(Clev + Ilev - 9) + 2*Rbase
print("D'_*", c(Dp), Dp < 26193*10**45)
drob2 = Df + Dp + dPhi
print("d robust2", c(drob2), drob2 < 52386*10**45, drob2 < Dacc)
print("21 d robust2 + 6", c(21*drob2+6), 21*drob2+6 < 110009*10**46)
print("Dacc - drob2", c(Dacc-drob2))
print("2Rbase+16", c(2*Rbase+16))
print("Clev-11+Ilev+Rbase+16", c(Clev-11+Ilev+Rbase+16), "<= T12+14", Clev-11+Ilev+Rbase+16 <= T12+14)
print("469Rb", c(469*Rb), "466(Rb+1)", c(466*(Rb+1)))
print("level<3 iter", c(16*1_470_302 + 3*6_847_261_002), "< Ilev", 16*1_470_302 + 3*6_847_261_002 < Ilev)
print("1/(2db0)+1 < Rb", F(1,2)/db0 + 1 < Rb)
print("den*61038194688415 > 1e24", den*61_038_194_688_415 > 10**24)
print("20602+466Rb", c(20602+466*Rb))
print("==== verify printed in proof ====")
print("Df+Dstar", c(Df+Dstar))
print("Df+Dp", c(Df+Dp))
print("Df+Dstar+dPhi", c(Df+Dstar+dPhi))
print("Df+Dp+dPhi", c(Df+Dp+dPhi))
print("21*(Df+Dstar+dPhi)+6", c(21*(Df+Dstar+dPhi)+6))
print("2Rbase", c(2*Rbase))
print("Dacc-(Df+Dp+dPhi)", c(Dacc-(Df+Dp+dPhi)))
print("check Dp = T12+18+Kb*(Clev+Ilev-9)+2Rbase:", Dp == T12+18+Kb*(Clev+Ilev-9)+2*Rbase)
print("leading", str(Df)[:7], str(Df+Dstar+dPhi)[:7], str(21*(Df+Dstar+dPhi)+6)[:7], str(Df+Dp+dPhi)[:7], str(21*(Df+Dp+dPhi)+6)[:7])
print("len digits Df", len(str(Df)), " (=> 10^", len(str(Df))-1, ")")
print("1/Dtau0 bound: 1/(0.999*1.4619e-10) =", 1/(F(999,1000)*F(14619,10**14)))
