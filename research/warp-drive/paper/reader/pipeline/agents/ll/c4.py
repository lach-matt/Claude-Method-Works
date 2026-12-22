from mpmath import iv, mp
iv.prec=200; mp.dps=30
m=1456; n=m-1; p=14; M=26
L10=iv.log(10)
lf={}
acc=iv.mpf(0)
for k in range(1,m+1):
    acc+=iv.log(k); lf[k]=acc
def Tder(i):
    v=iv.mpf(1)
    for j in range(i): v*=iv.mpf(n*n-j*j)/(2*j+1)
    return v
def lnC(i):
    a=iv.mpf(2)**i*Tder(i)
    # C = (m a/(m-i))^(1-i/m) (m/(i (m-i)!))^(i/m)
    return (1-iv.mpf(i)/m)*iv.log(m*a/(m-i)) + (iv.mpf(i)/m)*(iv.log(iv.mpf(m)/i) - lf[m-i])
for i in (1,2,3,4,26):
    print("log10 C_(%d,1456) ="%i, mp.nstr(mp.mpf((lnC(i)/L10).a),8))
# M lower bound (exact ln m!, c_e>1.3240867, x=3/5776) and source's B upper bound
s=iv.pi/5776
lnMlo = lf[m] + iv.log(iv.mpf('1.3240867')) + 12*iv.log(s-s**3/6) - 1443 - iv.mpf(1444)/5775 + m*iv.log(iv.mpf(5776)/3)
lnMhi = iv.mpf('8573.894')*L10   # source's certified B(1456), not re-derived here
for tag,lnMm in (("upper bound on Lam5' (M lower)",lnMlo),("lower bound on Lam5' (B upper, source figure)",lnMhi)):
    vals=[]
    for i in range(0,5):
        lc = iv.mpf(0) if i==0 else lnC(i)
        base = iv.log(5)+lc+(1-iv.mpf(i)/m)*iv.log(iv.mpf(5)/4)+ (iv.mpf(i)/m)*lnMm
        ex = p*(1-iv.mpf(i)/m)-1
        vals.append((-base/ex/L10, i))
    best=min(vals,key=lambda t: mp.mpf(t[0].a))
    print(tag, " log10 Lam5' =", mp.nstr(mp.mpf(best[0].a if 'upper' in tag else best[0].b),6), "binding i =", best[1])
# C_eps = sum_{i<=M} C_(i,m)(5/4)^(1-i/m) M^(i/m)
for tag,lnMm in (("C_eps lower (M lower)",lnMlo),("C_eps upper (B)",lnMhi)):
    tot=iv.mpf(5)/4
    for i in range(1,M+1):
        tot+=iv.exp(lnC(i)+(1-iv.mpf(i)/m)*iv.log(iv.mpf(5)/4)+(iv.mpf(i)/m)*lnMm)
    print(tag," log10 C_eps =", mp.nstr(mp.mpf((iv.log(tot)/L10).a),7))
# equally spaced C_(1,1456) lower bound check: Lambda_(1,m) >= 2^(m-1)/m^2
print("log10 2^(m-1)/m^2 =", mp.nstr(mp.mpf(((m-1)*iv.log(2)-2*iv.log(m))/L10).a,6))
