from fractions import Fraction as F
def n(s): return int(s.replace(",", ""))
def chk(name, val, printed=None):
    s = "{:,}".format(val) if isinstance(val, int) else str(val)
    ok = "" if printed is None else ("OK" if val == n(printed) else "MISMATCH printed %s" % printed)
    print("%-28s %s %s" % (name, s, ok))
N_iota = n("107,279,395,180,026,392,909,234,131,199,999,996")
NbarL = n("16,747,199,999,999")
C_lev = 2*N_iota + NbarL + 529; chk("C_lev", C_lev, "214,558,790,360,052,785,818,485,009,600,000,520")
kmax = 3 + 765000816*NbarL; chk("kbar_max", kmax, "12,811,621,665,714,434,999,187")
R_b = n("61,038,200,000,000")
I_lev = 16*1470302 + 3 + 3*3000004 + 5*6847261001; chk("I_lev", I_lev, "34,268,829,852")
I_base = 469*R_b + 466*(R_b+1) + 16*1470302*(R_b+3); chk("I_base", I_base, "1,435,970,471,299,470,574,962")
X12 = 4*kmax + 24; chk("X_12", X12, "51,246,486,662,857,739,996,772")
T11 = 20183 + 1914 + I_base + 22 + C_lev + I_lev; chk("T_11", T11, "214,558,790,360,054,221,788,956,343,339,427,453")
T12 = C_lev + I_lev + X12; chk("T_12", T12, "214,558,790,360,104,032,305,147,901,608,827,144")
print("T_11 < T_12 - 11:", T11 < T12 - 11)
D_e = n("1,258,700,000,000,000,000,000,000"); M_c = n("244,153,000,000,000")
C_star = n("643,680,000,000,000,000,000,000,000,000,000,000")
D_acc = D_e + M_c*C_star; chk("D_acc", D_acc, "157,156,403,040,000,000,000,000,001,258,700,000,000,000,000,000,000")
print("D_acc < 1.57157e50:", D_acc < 157157*10**45)
chk("21D_acc+6", 21*D_acc+6, "3,300,284,463,840,000,000,000,000,026,432,700,000,000,000,000,000,006")
print("21D_acc+6 < 3.30029e51:", 21*D_acc+6 < 330029*10**46)
dPhi = 62*NbarL + 2; chk("d_Phi bar", dPhi, "1,038,326,399,999,940")
# c0 bound
c0sum = 2*20183 + 2*1914 + 33 + 3*C_lev + 3*I_lev + 2*X12 + I_base + dPhi + (NbarL+2)*(dPhi+30)
cst = c0sum  # = 6N_iota + 3NbarL + seven
chk("c0 bound (eq:cs-cstar)", cst, "643,676,388,469,322,172,480,826,383,357,103,759")
print("c0 bound < C_*:", cst < C_star)
# eps, deltas
epsK = F(16416, 10**18); dB0 = F(999,1000)**2*epsK
print("Delta beta_0 == 16,383,184,416e-24:", dB0 == F(16383184416, 10**24))
epsU = F(14619, 10**14); dT0 = F(999,1000)*epsU
print("Delta tau_0 == 1.4604381e-10:", dT0 == F(14604381, 10**17))
q = (2 + epsK)/dB0
print("(2+eps_K)/dB0 =", q, float(q))
print("numerator form:", (2+epsK)*10**24, "== 2,000,000,000,000,016,416,000,000:", (2+epsK)*10**24 == n("2,000,000,000,000,016,416,000,000"))
Kbar = n("122,076,389,376,829")
chk("16383184416*Kbar", 16383184416*Kbar, "2,000,000,000,000,012,824,296,864")
chk("16383184416*(Kbar+1)", 16383184416*(Kbar+1), "2,000,000,000,000,029,207,481,280")
print("K <= Kbar:", int(q) == Kbar, q < Kbar+1)
print("16383184416*61,038,194,688,415 > 1e24:", 16383184416*61038194688415 > 10**24, 16383184416*61038194688415)
Nb = 1/dB0 + 1; print("1/dB0+1 =", float(Nb), "< 61,038,194,688,416:", Nb < 61038194688416, "< R_b:", 61038194688416 < R_b)
# D_flat
KC = Kbar*C_lev; chk("Kbar*C_lev", KC, "26,192,562,436,215,228,354,699,390,649,792,285,562,280,875,951,080")
a = 469*R_b; b = 466*(R_b+1)
chk("469R_b", a, "28,626,915,800,000,000"); chk("466(R_b+1)", b, "28,443,801,200,000,466"); chk("sum", a+b, "57,070,717,000,000,466")
Dflat = D_e + KC + a + b + C_star
chk("D_flat", Dflat, "26,192,562,436,215,872,034,699,391,908,492,342,632,997,875,951,546")
print("D_flat < 2.6193e49:", Dflat < 26193*10**45, "leading", str(Dflat)[:7])
# kbar_0
k0 = 20602 + 466*R_b; chk("kbar_0", k0, "28,443,801,200,020,602"); print("12+20590+466R_b == kbar_0:", 12+20590+466*R_b == k0)
print("20,183+407+466R_b + 12 =", 20183+407+466*R_b+12 == k0)
print("eq:s20-d max:", max(20180, k0+2, 10+20180+7) == k0+2)
# steps
print("1/(2dB0)+1 < R_b:", 1/(2*dB0)+1 < R_b, float(1/(2*dB0)+1))
# R_base
R_base = 20183 + 1914 + I_base; chk("R_base", R_base, "1,435,970,471,299,470,597,059")
chk("2R_base", 2*R_base, "2,871,940,942,598,941,194,118"); chk("2R_base+16", 2*R_base+16, "2,871,940,942,598,941,194,134")
print("2R_base+16 < T_12:", 2*R_base+16 < T12)
print("20183 < R_base, k0+5 < R_base:", 20183 < R_base, k0+5 < R_base)
# levels below 3
print("16*1470302 =", 16*1470302, "3*6847261002 =", 3*6847261002, "sum", 16*1470302+3*6847261002, "< I_lev:", 16*1470302+3*6847261002 < I_lev)
print("497 + that < I_lev:", 497+16*1470302+3*6847261002 < I_lev)
print("1/dT0 + 1 =", float(1/dT0+1), "< 6,847,261,002:", 1/dT0+1 < 6847261002)
# Step 4' charges
print("C_lev-11+I_lev+X12 == T12-11:", C_lev-11+I_lev+X12 == T12-11, " T11 < T12:", T11 < T12)
# D_*
Dst = T12 + 14; chk("D_*", Dst, "214,558,790,360,104,032,305,147,901,608,827,158"); print("D_* < 2.14559e35:", Dst < 214559*10**30)
lev_ref = C_lev - 11 + I_lev + R_base + 16
print("C_lev-11+I_lev+R_base+16 == C_lev+I_lev+R_base+5:", lev_ref == C_lev+I_lev+R_base+5, "< D_*:", lev_ref < Dst)
print("X_12 > R_base:", X12 > R_base, " X_12 - R_base - 2 =", float(X12-R_base-2))
# m3: T_12 + 3
print("T_12 + 3 == D_* - 11:", T12+3 == Dst-11, " <= D_*:", T12+3 <= Dst)
print("reviewer's max(2R_base+16, C_lev+I_lev+3) =", max(2*R_base+16, C_lev+I_lev+3) == C_lev+I_lev+3)
# D'_*
KCI = Kbar*(C_lev + I_lev - 9); chk("Kbar(C_lev+I_lev-9)", KCI, "26,192,562,436,215,228,354,699,394,833,207,300,964,646,683,858,927")
Dpst = T12 + 18 + KCI + 2*R_base
chk("D'_*", Dpst, "26,192,562,436,215,442,913,489,754,940,111,547,055,147,233,880,207"); print("D'_* < 2.6193e49:", Dpst < 26193*10**45)
rho1 = T12 + KCI
print("rho_1 + 2R_base + 18 == D'_*:", rho1 + 2*R_base + 18 == Dpst)
# recursion check: rho_K <= T12 + 2 + C_lev - 11 + I_lev; rho_k <= rho_{k+1} + 2 + C_lev - 11 + I_lev; K <= Kbar
step = 2 + C_lev - 11 + I_lev
print("step == C_lev+I_lev-9:", step == C_lev + I_lev - 9, " rho_1 <= T12 + K*step at K=Kbar:", T12 + Kbar*step == rho1)
# fine and cumulative
fine = Dflat + Dst + dPhi
chk("D_flat + D_*", Dflat + Dst, "26,192,562,436,216,086,593,489,752,012,524,647,780,899,484,778,704")
chk("fine", fine, "26,192,562,436,216,086,593,489,752,012,524,648,819,225,884,778,644"); print("fine < 2.6193e49:", fine < 26193*10**45, str(fine)[:7])
chk("21 fine + 6", 21*fine+6, "550,043,811,160,537,818,463,284,792,263,017,625,203,743,580,351,530"); print("< 5.5005e50:", 21*fine+6 < 55005*10**46, str(21*fine+6)[:7])
cum = Dflat + Dpst + dPhi
chk("D_flat + D'_*", Dflat + Dpst, "52,385,124,872,431,314,948,189,146,848,603,889,688,145,109,831,753")
chk("cum", cum, "52,385,124,872,431,314,948,189,146,848,603,890,726,471,509,831,693"); print("cum < 5.2386e49:", cum < 52386*10**45, str(cum)[:7])
print("21 cum + 6 =", "{:,}".format(21*cum+6), "< 1.10009e51:", 21*cum+6 < 110009*10**46, str(21*cum+6)[:7])
chk("D_acc - cum", D_acc - cum, "104,771,278,167,568,685,051,810,854,410,096,109,273,528,490,168,307")
print("cum < D_acc:", cum < D_acc, " 21cum+6 < 21D_acc+6:", 21*cum+6 < 21*D_acc+6)
# eq:uc-d-small second term vs first term
print("D_flat vs D_*+D_flat+dPhi: second dominates:", Dflat < fine)
# d_Phi + 8
chk("d_Phi+8", dPhi + 8, "1,038,326,399,999,948"); print("62N_L+10 < 1.04e15:", 62*NbarL+10 < 104*10**13)
# finer bounds stated in thm:uc-integer replacement
print("d_R <= D_flat < 2.6193e49; d_NM < 5.2386e49 (cum) ok")
# remark cs-sharpness: K < 1.22077e14, D_flat < 2.62e49
print("Kbar < 1.22077e14:", Kbar < 122077*10**9, " D_flat < 2.62e49:", Dflat < 262*10**47)
# m6 numbers
print("3(1/dT0+1) =", float(3*(1/dT0+1)), "< 2.06e10:", 3*(1/dT0+1) < F(206, 10**-8 and 1)*10**8)
# lower bounds
print("1.2497e24 < D_flat?", F(12497,10**4)*10**24 < Dflat)
