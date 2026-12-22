import mpmath as mp
mp.mp.dps=50
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
I = 17 + 2*z - mp.sqrt(mp.mpf(1000001000001))/125000
d1 = (mp.sqrt(I) - 3)/2
eps0 = d0-4*d1
def coeffs(K):
    return [ -64, -255998991, 192*K - 319994650002515, 511997982*K - 127994763015010999375,
      -192*K**2 + 319992327003268*K + 895982956005094002579,
      -255998991*K**2 - 3218988513000625*K - 2047993994985531001634,
      64*K**3 + 2322999247*K**2 + 5157998188999183*K + 1536019389993366000000]
h = mp.mpf(10)**-6; e = mp.mpf(1)/102400
R=[]
for r in mp.polyroots([-h**2, h*(2*h+e-3), 3*h**2+e*h+6*h+5*e-2, 3*h+5*e+4], maxsteps=200, extraprec=200):
    if 2 < mp.re(r) < 3: R.append(r)
for l in range(1,1000):
    for r in mp.polyroots([mp.mpf(c) for c in coeffs(l*(l+2))], maxsteps=400, extraprec=300):
        if 2 < mp.re(r) < 3 and abs(r-2)>1e-30: R.append(r)
def excesses(y, w):
    out=[]
    nplus=int(mp.floor(y/d1)); nminus=int(mp.floor(4*y/d0))
    for n in range(max(nminus-2,0), nplus+1):
        th=y-n*d1; p=int(mp.floor(th/eps0))+1
        while 4*p<=n:
            val=p*d0+(n-4*p)*d1-y
            if val>w: break
            if val>0: out.append(val)
            p+=1
    v=(nplus+1)*d1-y
    if 0<v<=w: out.append(v)
    return out
for w in [mp.mpf('1.6416e-14'), mp.mpf('1.64160217e-14'), mp.mpf('4.2e-13')]:
    cnt=sum(len(excesses(3-mp.re(r), w)) for r in R)
    print("elements of 1+Z sums with real part in (3, 3+%s]:" % mp.nstr(w,6), cnt)
