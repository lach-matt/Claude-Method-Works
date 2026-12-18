"""RR42 check 5: the excesses and counts of prop:tr-flat-lambda (a), (c), def:tr-flat-excess,
prop:tr-flat-lower (b), from the closed forms of the offsets (lem:is-offsets (a)).
mpmath at 80 digits; every comparison printed with its margin."""
from mpmath import mp, mpf, sqrt, floor
mp.dps = 80
z = mpf(1)/250000
D1 = mpf(4*4*250000**2 + 1000001)      # D_l at l=1
D2 = mpf(4*9*250000**2 + 1000001)      # l=2
I  = 17 + 2*z - sqrt(D1)/125000
Ip = 17 + 2*z + sqrt(D1)/125000
I2 = 37 + 2*z - sqrt(D2)/125000
d1 = (sqrt(I)-3)/2          # frak d_1
dp1 = (sqrt(Ip)-5)/2        # delta'_1
dl2 = (sqrt(I2)-5)/2        # delta_2
d0 = (sqrt(mpf(562501))-750)/500
print("d0 =", mp.nstr(d0,30)); print("d1 =", mp.nstr(d1,30))
print("dp1=", mp.nstr(dp1,30)); print("dl2=", mp.nstr(dl2,30))
assert D1 == 1000001000001 and D2 == 2250001000001
assert dl2 < dp1 < d0, "delta2 < delta'1 < d0"
lam = mpf(15099)/10000
s = [0, 99, 100, 200]
sig2 = sorted(set(a+b for a in s for b in s))
sig3 = sorted(set(a+b+c for a in s for b in s for c in s))
print("sigma2 (1e-4):", sig2, len(sig2)); print("sigma3 (1e-4):", sig3, len(sig3))
assert len(sig2) == 9 and len(sig3) == 16
B = [lam, lam+1+dp1, lam+1+dl2, lam+1+d0, lam+1+2*d0] + [2+mpf(c)/10000 for c in sig2] + [mpf(5)/2+mpf(c)/10000 for c in sig3]
assert len(B) == 30   # B-flat minus {3}
def mflat(y):
    return (floor(y/d1)+1)*d1 - y
ys = [3-b for b in B]
vals = sorted(((mflat(y), y) for y in ys), key=lambda t: t[0])
mu_flat = 4470304*d1 - mpf('1.4901')
print("mu_flat =", mp.nstr(mu_flat, 15), " (0.0 < 5.0193e-8:", mu_flat < mpf('5.0193e-8'), ")")
print("least m-flat:", mp.nstr(vals[0][0],15), "at y =", mp.nstr(vals[0][1],10))
assert vals[0][0] == mu_flat
print("second least:", mp.nstr(vals[1][0],15), "at y =", mp.nstr(vals[1][1],12), "> 1.3888e-7:", vals[1][0] > mpf('1.3888e-7'))
m4901 = mflat(mpf('0.4901')); m4901d0 = mflat(mpf('0.4901')-d0)
print("m-flat(0.4901)      =", mp.nstr(m4901, 12), "> 2.446e-7:", m4901 > mpf('2.446e-7'))
print("m-flat(0.4901 - d0) =", mp.nstr(m4901d0, 12), "> 2.446e-7:", m4901d0 > mpf('2.446e-7'))
# the count of prop:tr-flat-lambda (c) and cor:is-flat
tot = sum(floor(y/d1)+1 for y in ys)
print("sum over 30 of floor((3-beta)/d1)+1 =", int(tot), "(printed 59,377,256)")
tot_wo = sum(floor(y/d1)+1 for y in ys if y not in (3-(lam+1+dp1), 3-(lam+1+dl2))) + 1
print("without lam+1+d'1, lam+1+d2, plus beta=3:", int(tot_wo), "(printed 56,436,656)")
for y in (mpf('0.4901')-d0, mpf('0.4901')-2*d0):
    print("y/d1 at", mp.nstr(y,12), "=", mp.nstr(y/d1, 14))
# 1/d1 and 5/d1
print("1/d1 =", mp.nstr(1/d1, 15), "< 3000002.5834:", 1/d1 < mpf('3000002.5834'))
print("5/d1 =", mp.nstr(5/d1, 15), " ceil+2 =", int(floor(5/d1))+1+2)
# the bound of (c)
print("426*3000002.5834 =", mp.nstr(426*mpf('3000002.5834'), 15), "< 1278001101")
print("3000002.5834*1.356537 =", mp.nstr(mpf('3000002.5834')*mpf('1.356537'), 15), "< 4069614.6")
print("59377257+426 =", 59377257+426)
print("59377683+1278001101 =", 59377683+1278001101, "< 1.33738e9")
print("2.7177+4069614.6 =", mpf('2.7177')+mpf('4069614.6'), "< 4.0697e6")
# prop:tr-flat-lower (b): 2541391 d1 against y(iota_*)
yst_lo = mpf('0.847129468486787267383865'); yst_hi = mpf('0.847129468486787267383866')
print("2541391*d1 =", mp.nstr(2541391*d1, 20), "< 0.8471297:", 2541391*d1 < mpf('0.8471297'))
print("2541391*d1 - y* >", mp.nstr(2541391*d1 - yst_hi, 12), "> 1.35e-7:", 2541391*d1 - yst_hi > mpf('1.35e-7'))
print("floor(y*/d1) =", int(floor(yst_lo/d1)), int(floor(yst_hi/d1)), "(printed n+ = 2541390)")
# 4470304 d1 at the second window: lam + 4470304 d1 = 3 + mu_flat
print("check 1.4901/d1 =", mp.nstr(mpf('1.4901')/d1, 14))
# the 'frac' column of the table of thm:is-gap (quoted), and n+
for y in ys:
    q = y/d1
    print("  y=%-28s n+=%-9d frac=%.4f  m-flat=%s" % (mp.nstr(y,14), int(floor(q)), float(q-floor(q)), mp.nstr(mflat(y),8)))
