"""RR41 check c05: the integer arithmetic of sec:cs (71-explicit-constants.md lines 4623-5438).
Exact Python integers and Fractions only. Inputs are the numbers of sec:uc that sec:cs quotes
(N_bar_Lambda, k_bar_0, J', L_<, L_>, R_b, D_e), each re-derived here where sec:cs relies on it."""
from fractions import Fraction as F
from math import floor, ceil

ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond

# inputs from sec:uc (lem:uc-lambda, lem:uc-n-iota, prop:uc-explicit)
NL = 3_683_190_611            # N_bar_Lambda
k0 = 3
Jstar, lstar = 15_000_015, 50
Jp = (Jstar + 1) * (lstar + 1)
chk("J' = 765,000,816", Jp == 765_000_816)
kmax = k0 + Jp * NL
chk("k_bar_max", kmax == 2_817_643_822_898_538_579)
dPhi = 62 * NL + 2
chk("d_bar_Phi", dPhi == 228_357_817_884)
Niota = (k0 + 1) * NL + Jp * NL * (NL + 1) // 2
chk("N_iota exact (NL+1 even)", (NL + 1) % 2 == 0 and Niota == 5_188_959_638_229_843_970_554_286_700)
# Delta beta_0 = 0.999^2 eps_K; L_<, L_>, R_b
eps_K = F(14_589, 10**14)  # 10^20(1+eps_K) = 100,000,000,014,589,000,000 => eps_K = 1.4589e-10
dB0 = F(999, 1000) ** 2 * eps_K
chk("Delta beta_0 = 1.4559836589e-10", dB0 == F(14_559_836_589, 10**20))
Llt = floor(1 / dB0); Lgt = floor((1 + eps_K) / dB0) + 1; Rb = Llt + 2
chk("L_< , L_>, R_b", (Llt, Lgt, Rb) == (6_868_208_951, 6_868_208_953, 6_868_208_953))
De = 141_633 * 10**15
chk("D_e integer", De == 141_633_000_000_000_000_000)

# lem:cs-elem (e), (g)
chk("20,180 + 3 = 20,183", 20_180 + 3 == 20_183)
w = F(0); steps = 0  # worst case: first weight just above 0, each step +3/4, target 3
while True:
    steps += 1
    if w + 1 >= 3: break
    w = w + F(3, 4)
chk("(g) at most 4 steps from weight > 0 to target <= 3 (worst case 0)", steps == 4)
chk("(g) 1 + 4*2 = 9", 1 + 4 * 2 == 9)
# lem:cs-transforms
chk("(a) ceil(1/2 - (-2)) = 3", ceil(F(1, 2) + 2) == 3)
chk("(c) ceil(19/4) = 5 and 1 + 5 = 6", ceil(F(19, 4)) == 5 and 1 + 5 == 6)
chk("(e) 2*6 + 4 + 3 = 19, +1 = 20; 3+2+5 = 10; 20 + 10 = 30", 2*6 + 4 + 3 == 19 and 3 + 2 + 5 == 10)
# lem:cs-null
chk("(a) 2 + 2*2 = 6", 2 + 2 * 2 == 6)
cnt = [ceil(F(251, 100) / F(2, 5)), 1, ceil(F(2) / F(2, 5)), ceil(F(3) / F(2, 5)), ceil(F(5) / F(2, 5))]
chk("(b) step counts 7,1,5,8,13 sum 34 <= 37; 37*11 = 407", cnt == [7, 1, 5, 8, 13] and sum(cnt) == 34 and 37 * 11 == 407)
# lem:cs-levels
a = 11 + 11 + 6 + 2 + (30 + 1 + 1 + 2 + 9 + 2 + 1 + 2) + 2 + (5 + 5) + 407
chk("(a) = 497", a == 497)
chk("step 3 inner = 48", 30 + 1 + 1 + 2 + 9 + 2 + 1 + 2 == 48)
b_const = 11 + 11 + 6 + 2 + 30 + 9 + 3 * (9 + 2) + (9 + 2 + 2) + 5 + 2 + 407
chk("(b) constant = 529", b_const == 529)
Clev = 2 * Niota + NL + 529
chk("C_lev integer", Clev == 10_377_919_276_459_687_944_791_764_540)
# lem:cs-base
chk("c'_b = 466", 11 + 6 + 2 + 1 + 30 + 2 + 5 + 2 + 407 == 466)
chk("c_b = 469", 11 + 6 + 2 + 30 + 1 + 1 + 2 + 2 + 5 + 2 + 407 == 469)
chk("the 43 of the round", 30 + 1 + 1 + 2 + 2 + 5 + 2 == 43)
# lem:cs-iterations
chk("1/Delta tau_0 < 6.847261e9 (Delta tau_0 = 1.4604381e-10)", 1 / F(14_604_381, 10**17) < F(6_847_261, 1000) * 10**6)
Ilev = 16 * 1_470_302 + 3 + 3 * 3_000_004 + 5 * 6_847_261_001
chk("I_lev", Ilev == 34_268_829_852)
Ibase = 469 * Rb + 466 * (Rb + 1) + 16 * 1_470_302 * (Rb + 3)
chk("I_base", Ibase == 161_579_883_606_166_913)
# lem:cs-rest
chk("(4) = 497", 22 + 8 + 48 + 2 + (5 + 5) + 407 == 497)
chk("(6) = 508", 11 + 0 + 497 == 508)
chk("(2) = 469", 11 + 6 + 2 + 43 + 407 == 469)
chk("1,914", 407 + 469 + 11 + 497 + 11 + 508 + 11 == 1_914)
X12 = 4 * kmax + 24
chk("X_12", X12 == 11_270_575_291_594_154_340)
T11 = 20_183 + 1_914 + Ibase + 22 + Clev + Ilev
T12 = Clev + Ilev + X12
chk("T_12 integer", T12 == 10_377_919_287_730_263_270_654_748_732)
c0 = 20_183 + 1_914 + T11 + 2 * T12 + 11 + dPhi + (NL + 2) * (dPhi + 30)
# prop:cs-cstar
chk("2*20183 + 2*1914 + 33 = 44,227", 2 * 20_183 + 2 * 1_914 + 33 == 44_227)
chk("3*I_lev", 3 * Ilev == 102_806_489_556)
chk("2*X_12", 2 * X12 == 22_541_150_583_188_308_680 and 2 * X12 == 8 * kmax + 48)
prod = (NL + 2) * (dPhi + 30)
chk("(N+2)(d+30)", prod == 841_085_371_346_008_041_282 and (NL + 2, dPhi + 30) == (3_683_190_613, 228_357_817_914))
seven = 1_587 + 44_227 + 102_806_489_556 + 22_541_150_583_188_308_680 + 161_579_883_606_166_913 + 228_357_817_884 + prod
chk("seven numbers sum", seven == 863_788_102_143_966_870_129)
chk("6N_iota, 3N_Lambda", 6 * Niota == 31_133_757_829_379_063_823_325_720_200 and 3 * NL == 11_049_571_833)
Cstar = 6 * Niota + 3 * NL + seven
chk("C_* integer", Cstar == 31_133_758_693_167_165_978_342_162_162)
chk("C_* = c_0 bound exactly", Cstar == c0)
chk("C_* < 3.11338e28", Cstar < F(311_338, 10**5) * 10**28)
chk("C_* > C_lev", Cstar > Clev)
# rem:cs-sharpness
chk("C_* - 6N_iota < 8.64e20", Cstar - 6 * Niota < 864 * 10**18)
chk("(N+2)(d+30) < 8.411e20", prod < 8_411 * 10**17)
# lem:cs-sharp
chk("L_> C_lev", Lgt * Clev == 71_277_718_088_091_710_886_004_966_934_295_926_620)
chk("497 L_<", 497 * Llt == 3_413_499_848_647)
chk("469R_b, 466(R_b+1), sum", (469 * Rb, 466 * (Rb + 1)) == (3_221_189_998_957, 3_200_585_372_564)
    and 469 * Rb + 466 * (Rb + 1) == 6_421_775_371_521)
Dflat = De + 497 * Llt + Lgt * Clev + 469 * Rb + 466 * (Rb + 1) + Cstar
chk("D_flat integer", Dflat == 71_277_718_119_225_469_720_805_142_747_913_308_950)
chk("D_flat < 7.12778e37 and leading 7.127771", Dflat < 712_778 * 10**32 and str(Dflat)[:7] == "7127771")
chk("D_acc form of prop:uc-explicit (935R_b + 466) agrees", Dflat == De + 497 * Llt + Lgt * Clev + 935 * Rb + 466 + Cstar)
chk("D_acc - L_> C_lev < 3.12e28", Dflat - Lgt * Clev < 312 * 10**26)
# sec:cs-small
Rbase = 20_183 + 1_914 + Ibase
chk("R_base", Rbase == 161_579_883_606_189_010)
k0hat = 20_602 + 466 * Rb
chk("k_hat_0", k0hat == 3_200_585_392_700 and 12 + 20_590 == 20_602 and 20_183 + 407 == 20_590)
chk("1/(2 Delta beta_0) + 1 < R_b", 1 / (2 * dB0) + 1 < Rb)
chk("2R_base + 16", 2 * Rbase + 16 == 323_159_767_212_378_036)
chk("20,183 and k_hat_0 + 5 < R_base", 20_183 < Rbase and k0hat + 5 < Rbase)
chk("(d) 16*1,470,302 and 3*6,847,261,002", 16 * 1_470_302 == 23_524_832 and 3 * 6_847_261_002 == 20_541_783_006)
chk("(d) 23,524,832 + 20,541,783,006 < I_lev", 23_524_832 + 20_541_783_006 < Ilev)
chk("(e) X_12 > R_base + 22", X12 > Rbase + 22)
chk("(e) T_11 < T_12", T11 < T12)
Dst = T12 + 14
chk("D_* integer and < 1.0378e28", Dst == 10_377_919_287_730_263_270_654_748_746 and Dst < 10_378 * 10**24)
# rem:uc-small-reading
step_lt = 2 + 497 + 23_524_832 + 20_541_783_006
chk("rho step below 3 = 20,565,308,337", step_lt == 20_565_308_337)
chk("20,565,308,337 L_<", step_lt * Llt == 141_246_834_800_258_324_487)
chk("(C_lev + I_lev - 9) L_>", (Clev + Ilev - 9) * Lgt == 71_277_718_088_091_711_121_370_450_870_822_110_999)
chk("T_12 + 18, 2R_base", T12 + 18 == 10_377_919_287_730_263_270_654_748_750 and 2 * Rbase == 323_159_767_212_378_020)
Dpst = T12 + 18 + step_lt * Llt + (Clev + Ilev - 9) * Lgt + 2 * Rbase
chk("D'_* integer", Dpst == 71_277_718_098_469_630_550_670_708_708_947_562_256)
chk("D'_* < 7.12778e37", Dpst < 712_778 * 10**32)
# prop:uc-d-small
chk("D_flat + D_*", Dflat + Dst == 71_277_718_129_603_389_008_535_406_018_568_057_696)
b = Dflat + Dst + dPhi
chk("(b) integer", b == 71_277_718_129_603_389_008_535_406_246_925_875_580)
chk("(b) < 7.12778e37, leading 7.127771", b < 712_778 * 10**32 and str(b)[:7] == "7127771")
chk("(b) 21x+6", 21 * b + 6 == 1_496_832_080_721_671_169_179_243_531_185_443_387_186 and 21 * b + 6 < 14_969 * 10**35
    and str(21 * b + 6)[:7] == "1496832")
chk("D_flat + D'_*", Dflat + Dpst == 142_555_436_217_695_100_271_475_851_456_860_871_206)
c = Dflat + Dpst + dPhi
chk("(c) integer = D_NM of thm:uc-integer", c == 142_555_436_217_695_100_271_475_851_685_218_689_090)
chk("(c) < 1.42556e38, leading 1.425554", c < 142_556 * 10**33 and str(c)[:7] == "1425554")
chk("(c) 21x+6", 21 * c + 6 == 2_993_664_160_571_597_105_700_992_885_389_592_470_896 and 21 * c + 6 < 299_367 * 10**34
    and str(21 * c + 6)[:7] == "2993664")
chk("(d) D'_* >= D_*", Dpst >= Dst)
print("ALL PASS" if ok else "SOME FAIL")
