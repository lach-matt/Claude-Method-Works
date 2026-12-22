import mpmath as mp
mp.mp.dps=40
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
I = 17 + 2*z - mp.sqrt(mp.mpf(1000001000001))/125000
d1 = (mp.sqrt(I) - 3)/2
def coeffs(K):
    return [ -64, -255998991, 192*K - 319994650002515, 511997982*K - 127994763015010999375,
      -192*K**2 + 319992327003268*K + 895982956005094002579,
      -255998991*K**2 - 3218988513000625*K - 2047993994985531001634,
      64*K**3 + 2322999247*K**2 + 5157998188999183*K + 1536019389993366000000]
h = mp.mpf(10)**-6; e = mp.mpf(1)/102400
ys=[]
for r in mp.polyroots([-h**2, h*(2*h+e-3), 3*h**2+e*h+6*h+5*e-2, 3*h+5*e+4], maxsteps=200, extraprec=200):
    if 2 < mp.re(r) < 3: ys.append(3-mp.re(r))
for l in range(1,1000):
    for r in mp.polyroots([mp.mpf(c) for c in coeffs(l*(l+2))], maxsteps=400, extraprec=300):
        if 2 < mp.re(r) < 3 and abs(r-2)>1e-30: ys.append(3-mp.re(r))
Sy = sum(ys); S2 = sum(y*y for y in ys)
print("n roots", len(ys), "sum y", mp.nstr(Sy,8), "expected min excess ~", mp.nstr(d0*d1/Sy, 4))
newcount = S2/(2*d0*d1) + Sy*(1/d0+1/d1)/2
Nold_hi = mp.mpf('16747199999999')
Nnew = Nold_hi + newcount
print("new elements below 3 ~", mp.nstr(newcount,6), " N_Lambda new ~", mp.nstr(Nnew,6))
J = 765000816
Niota = 4*Nnew + J*Nnew*(Nnew+1)/2
Cst = 6*Niota
epsK = mp.mpf('1.6747e-17'); Db0 = mp.mpf('0.999')**2*epsK
Mc = 4/Db0 + 2
De = mp.mpf('1.2587e24')*(mp.mpf('1.6416e-14')/epsK)
print("N_iota ~", mp.nstr(Niota,5), "C_* ~", mp.nstr(Cst,5), "M_c ~", mp.nstr(Mc,5))
print("D_acc-type bound ~", mp.nstr(De + Mc*Cst, 5), " ratio to old:", mp.nstr((De+Mc*Cst)/mp.mpf('1.57157e50'),5))
Kbar = (2+epsK)/Db0
print("D_flat-type (level by level) ~", mp.nstr(Kbar*(2*Niota) + Cst + De, 5))
print("K <= 22 D + 345 ~", mp.nstr(22*(De+Mc*Cst),5))
