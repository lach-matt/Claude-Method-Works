# certified numbers for Lambda_4 with Chebyshev-Lobatto constants
import math
from mpmath import iv, mp
iv.prec = 200
mp.dps = 60
m = 1456; n = m-1; p = 14
L10 = iv.log(10)
def l10(x): return iv.log(x)/L10
# exact C_(1,m) = m ((2n)^n/n!)^(1/m): certified with exact log factorial via lgamma interval
lfact_n = iv.mpf(0)
for k in range(2, n+1): lfact_n += iv.log(k)
lC = l10(m) + (n*l10(2*n) - lfact_n/L10)/m
print("log10 C_(1,1456) exact enclosure:", lC)
# trapezoid upper bound of ln n!: (n+1/2) ln n - n + 1
ub = (n+iv.mpf(1)/2)*iv.log(n) - n + 1
print("ln n! encl", lfact_n, " trapezoid ub", ub, " diff", ub-lfact_n)
lC_tr = l10(m) + (n*l10(2*n) - ub/L10)/m
print("log10 C lower via trapezoid:", lC_tr)
# grid check like source: log-kappa grid step 0.005
a = 2*n*n
def f(k): return a/k + mp.e**(n*mp.log(k) - mp.loggamma(m))
lk = [mp.mpf(k)/200 for k in range(1200,1300)]
best = min(lk, key=lambda t: f(mp.e**t))
print("grid best lk", best, "kappa", mp.e**best, "log10 f", mp.log10(f(mp.e**best)))
kstar = mp.e**((mp.log(2*n) + mp.loggamma(m))/m)
print("kappa* exact", kstar, "log10 f(k*)", mp.log10(f(kstar)))
# Taylor lower bound for M_1456 at x0 = 3/5776, t0 = 1/2888
ce_lo = iv.mpf('1.3240867')
lfact_m = lfact_n + iv.log(m)
s = iv.pi/5776
sinlo = s - s**3/6
lnM = lfact_m + iv.log(ce_lo) + 12*iv.log(sinlo) - (1443 + iv.mpf(1444)/5775) + m*iv.log(iv.mpf(5776)/3)
print("log10 M_1456 >=", lnM/L10, " with exact ln m!")
# same with c_e > 1
lnM1 = lnM - iv.log(ce_lo)
print("log10 M_1456 >= (c_e>1)", lnM1/L10)
# midpoint lower bound of ln m!
mid = (m+iv.mpf(1)/2)*iv.log(m+iv.mpf(1)/2) - (m+iv.mpf(1)/2) - iv.mpf(3)/2*iv.log(iv.mpf(3)/2) + iv.mpf(3)/2
print("ln m! encl", lfact_m, " midpoint lb", mid, " diff", lfact_m - mid)
lnM_mid = mid + iv.log(ce_lo) + 12*iv.log(sinlo) - (1443 + iv.mpf(1444)/5775) + m*iv.log(iv.mpf(5776)/3)
print("log10 M_1456 >= (midpoint)", lnM_mid/L10)
# optimum x scan with exact env
def lenv(x):
    t = 2*x/3
    return mp.log(mp.mpf('1.3240867')) + 12*mp.log(mp.sin(mp.pi*t/2)) + 1 - 1/(t*(2-t))
best=None
for k in range(4000,6000):
    x = mp.mpf(3)/(4*mp.mpf(k)/ (1) ) # x=3/(4k)
    v = lenv(x) - m*mp.log(x)
    if best is None or v>best[0]: best=(v,k)
print("best k (x=3/(4k))", best[1], "log10 val+lfact", (best[0]+mp.loggamma(m+1))/mp.log(10))
def base_log10(lCv, lMv):
    return l10(8) - l10(2)/m + l10(4*iv.pi) + lCv + lMv/m
for name,lCv,lMv in [("exact C, exact m!", lC, lnM/L10), ("trap C, midpoint m!", lC_tr, lnM_mid/L10), ("trap C, mid, c_e>1", lC_tr, (lnM_mid-iv.log(ce_lo))/L10), ("source C 3.89723, M 8091.604", iv.mpf('3.89723'), iv.mpf('8091.604'))]:
    b = base_log10(lCv, lMv)
    e = iv.mpf(m)/(m-p)
    L4 = -b*e
    print(name, " log10 base", b, " log10 Lam4(0) <=", L4, " Lam4 <=", mp.mpf(10)**mp.mpf(L4.b))
