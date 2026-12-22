import mpmath as mp
mp.mp.dps = 40
def coeffs(K):
    return [ -64, -255998991, 192*K - 319994650002515, 511997982*K - 127994763015010999375,
      -192*K**2 + 319992327003268*K + 895982956005094002579,
      -255998991*K**2 - 3218988513000625*K - 2047993994985531001634,
      64*K**3 + 2322999247*K**2 + 5157998188999183*K + 1536019389993366000000]
minre = 10
for l in range(1000, 8400):
    K = l*(l+2)
    rs = mp.polyroots([mp.mpf(c) for c in coeffs(K)], maxsteps=400, extraprec=200)
    for r in rs:
        if mp.re(r) > 1.9:
            minre = min(minre, mp.re(r))
print("least real part > 1.9 of P_l roots, 1000<=l<8400:", mp.nstr(minre, 10))
# reproduce mu_G with the search routine
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
I = 17 + 2*z - mp.sqrt(mp.mpf(1000001000001))/125000
d1 = (mp.sqrt(I) - 3)/2
eps0 = d0 - 4*d1
y = mp.mpf('1.4901')
nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
best=(nplus+1)*d1-y; arg=None
for n in range(nminus+1, nplus+1):
    th=y-n*d1; p=int(mp.floor(th/eps0))+1
    if 4*p<=n:
        val=p*d0+(n-4*p)*d1-y
        if val<best: best,arg=val,(p,n-4*p)
print("search reproduces mu_G:", mp.nstr(best, 14), arg)
