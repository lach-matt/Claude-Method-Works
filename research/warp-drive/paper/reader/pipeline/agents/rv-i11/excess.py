import mpmath as mp
mp.mp.dps = 80
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
D = mp.mpf(1000001000001)
I = 17 + 2*z - mp.sqrt(D)/125000
d1 = (mp.sqrt(I) - 3)/2
print("d0 =", mp.nstr(d0, 30)); print("d1 =", mp.nstr(d1, 30))
cs = [-64, -255998991, -319994620649555, -127994684740759511215, 944903378469873089619, -2546096242636821502034, 2379096657426967221840]
f = lambda x: mp.polyval([mp.mpf(c) for c in cs], x)
istar = mp.findroot(f, mp.mpf('2.1528705315132127326161'))
print("iota* =", mp.nstr(istar, 40))
ex = istar + 356327*d0 + 1116082*d1 - 3
print("excess =", mp.nstr(ex, 20))
# check mu_G
lam = mp.mpf(3)/2 + (1 - mp.mpf(1)/100)*mp.mpf(1)/100  # lambda_sharp = 3/2 + (1-e_U)gamma_U ; check values
print("lambda_sharp =", lam)
muG = lam + 1109655*d0 + 31682*d1 - 3
print("mu_G =", mp.nstr(muG, 20))
# least excess for y = 3 - iota* via lem:is-reduction brute
y = 3 - istar
eps0 = d0 - 4*d1
nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
best = (nplus+1)*d1 - y; arg=('p0',nplus+1)
for n in range(nminus+1, nplus+1):
    th = y - n*d1
    p = int(mp.floor(th/eps0)) + 1
    if 4*p <= n:
        val = p*d0 + (n-4*p)*d1 - y
        if val < best: best, arg = val, (p, n-4*p)
print("least excess over p,q for iota*:", mp.nstr(best, 20), arg)
