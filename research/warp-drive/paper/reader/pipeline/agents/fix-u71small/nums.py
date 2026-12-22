from fractions import Fraction as F
Nl=16_747_199_999_999
Ni=107_279_395_180_026_392_909_234_131_199_999_996
Clev=2*Ni+Nl+529
assert Clev==214_558_790_360_052_785_818_485_009_600_000_520
kmax=3+765_000_816*Nl
assert kmax==12_811_621_665_714_434_999_187
Rb=61_038_200_000_000
Ilev=16*1_470_302+3+3*3_000_004+5*6_847_261_001
assert Ilev==34_268_829_852
Ibase=469*Rb+466*(Rb+1)+16*1_470_302*(Rb+3)
assert Ibase==1_435_970_471_299_470_574_962
De=1_258_700_000_000_000_000_000_000
Cs=643_680_000_000_000_000_000_000_000_000_000_000
Mc=244_153_000_000_000
Dacc=De+Mc*Cs
assert Dacc==157_156_403_040_000_000_000_000_001_258_700_000_000_000_000_000_000
dPhi=62*Nl+2
assert dPhi==1_038_326_399_999_940
Kb=122_076_389_376_829
epsK=F(16416,10**18); dB=F(16_383_184_416,10**24)
assert dB==F(998001,10**6)*epsK
q=(2+epsK)/dB
print("(2+epsK)/dB =",float(q), q.numerator, q.denominator)
assert Kb < q < Kb+1
assert 16_383_184_416*Kb==2_000_000_000_000_012_824_296_864
assert 16_383_184_416*(Kb+1)==2_000_000_000_000_029_207_481_280
assert (2*10**18+16416)*10**6==2_000_000_000_000_016_416_000_000
assert 16_383_184_416*61_038_194_688_415 > 10**24
assert 1/dB+1 < 61_038_194_688_416 < Rb
assert F(1,2)/dB+1 < Rb
KC=Kb*Clev
assert KC==26_192_562_436_215_228_354_699_390_649_792_285_562_280_875_951_080
assert 469*Rb==28_626_915_800_000_000 and 466*(Rb+1)==28_443_801_200_000_466
assert 469*Rb+466*(Rb+1)==57_070_717_000_000_466
Dflat=De+KC+469*Rb+466*(Rb+1)+Cs
assert Dflat==26_192_562_436_215_872_034_699_391_908_492_342_632_997_875_951_546
assert Dflat < F(26193,1000)*10**49
print("Dflat lead", str(Dflat)[:7])
k0=20_602+466*Rb
assert k0==28_443_801_200_020_602 and k0==12+20_590+466*Rb
assert max(20_180,k0+2,10+20_180+7)==k0+2
Rbase=20_183+1_914+Ibase
assert Rbase==1_435_970_471_299_470_597_059
assert 2*Rbase==2_871_940_942_598_941_194_118 and 2*Rbase+16==2_871_940_942_598_941_194_134
X12=4*kmax+24
assert X12==51_246_486_662_857_739_996_772
T11=20_183+1_914+Ibase+22+Clev+Ilev
T12=Clev+Ilev+X12
assert T11==214_558_790_360_054_221_788_956_343_339_427_453
assert T12==214_558_790_360_104_032_305_147_901_608_827_144
assert T11<T12-11
Dst=T12+14
assert Dst==214_558_790_360_104_032_305_147_901_608_827_158 and Dst < F(214559,10**5)*10**35
assert 2*Rbase+16 < T12
# (d) levels
assert 16*1_470_302==23_524_832 and 3*6_847_261_002==20_541_783_006
assert 23_524_832+20_541_783_006 < Ilev
dt0=F(14_604_381,10**17)
assert 1/dt0+1 < 6_847_261_002
assert 497+23_524_832+20_541_783_006 <= Clev-11+Ilev
rho_lev=Clev-11+Ilev
assert rho_lev==214_558_790_360_052_785_818_485_043_868_830_361
assert rho_lev+Rbase+16==Clev+Ilev+Rbase+5
assert Clev+Ilev+Rbase+5==214_558_790_360_054_221_788_956_343_339_427_436
assert Clev+Ilev+Rbase+5 < Dst and X12>Rbase
assert Clev-11+Ilev+X12==T12-11
# conventions: largest use
uses=[2*Rbase+16, k0+5, 20_183, rho_lev+14, rho_lev+Rbase+16, (T12-11)+14]
print("max use", max(uses), "D_* - max use =", Dst-max(uses))
assert max(uses)<=Dst
print("rev's max(2Rbase+16, Clev+Ilev+3) =", max(2*Rbase+16,Clev+Ilev+3), "< D_*:", max(2*Rbase+16,Clev+Ilev+3)<Dst)
# rem:uc-small-reading
KCI=Kb*(Clev+Ilev-9)
assert KCI==26_192_562_436_215_228_354_699_394_833_207_300_964_646_683_858_927
Dpst=T12+18+KCI+2*Rbase
assert Dpst==26_192_562_436_215_442_913_489_754_940_111_547_055_147_233_880_207
assert Dpst < F(26193,1000)*10**49
# recursion check: rho_K <= T12+2+Clev-11+Ilev, rho_k <= rho_{k+1}+2+Clev-11+Ilev, K<=Kb
rhoK=T12+2+Clev-11+Ilev
rho1=rhoK+(Kb-1)*(2+Clev-11+Ilev)
assert rho1==T12+Kb*(Clev+Ilev-9)
assert rho1+2*Rbase+4+14==Dpst
# second seminorms at the base: reg <= Rbase+2+Rbase
assert Rbase+2+Rbase==2*Rbase+2 and 2*Rbase+2+14==2*Rbase+16
# prop:uc-d-small
A=Dflat+Dst
assert A==26_192_562_436_216_086_593_489_752_012_524_647_780_899_484_778_704
B=A+dPhi
assert B==26_192_562_436_216_086_593_489_752_012_524_648_819_225_884_778_644
assert B < F(26193,1000)*10**49
NB=21*B+6
assert NB==550_043_811_160_537_818_463_284_792_263_017_625_203_743_580_351_530
assert NB < F(55005,10**4)*10**50
print("fine lead", str(B)[:7], str(NB)[:7])
A2=Dflat+Dpst
assert A2==52_385_124_872_431_314_948_189_146_848_603_889_688_145_109_831_753
B2=A2+dPhi
assert B2==52_385_124_872_431_314_948_189_146_848_603_890_726_471_509_831_693
assert B2 < F(52386,10**4)*10**49
NB2=21*B2+6
print("cum N", NB2, str(NB2)[:7])
assert NB2 < F(110009,10**5)*10**51
assert Dacc-B2==104_771_278_167_568_685_051_810_854_410_096_109_273_528_490_168_307
assert Dacc < F(157157,10**5)*10**50
assert 21*Dacc+6==3_300_284_463_840_000_000_000_000_026_432_700_000_000_000_000_000_006
assert 21*Dacc+6 < F(330029,10**5)*10**51
assert dPhi+8==1_038_326_399_999_948 and 62*Nl+10==dPhi+8 and 62*Nl+10 < F(104,100)*10**15
# rem:cs-sharpness
assert Cs-6*Ni==3_628_919_841_642_544_595_212_800_000_024
assert Kb < F(122077,1000)*10**14 and Dflat < F(262,100)*10**49
# m6: transition face rounds count
print("3(1/dt0+1) =", float(3*(1/dt0+1)), "slack X12-Rbase =", X12-Rbase, float(X12-Rbase))
print("all asserts passed")
