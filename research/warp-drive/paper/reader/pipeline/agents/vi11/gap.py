# Numerical observation: the roots iota of the □^C polynomials at h=1e-6 with 2 < Re iota < 3,
# i.e. the roots iota-1 of L̂_b(0) with 1 < Re < 2, and the least excess above 3 of iota + p d0 + q d1.
import mpmath as mp, sympy as sp, sys
mp.mp.dps = 60
I, K = sp.symbols('iota kappa')
h = sp.Rational(1,10**6); e = sp.Rational(1,102400); v = sp.Rational(1,2)
M = sp.Matrix([
  [h*(K - I**2 + 2*I) - 2*v*(I-2), 2*(I-2), 2*K],
  [2*e*(I+1), h*(K+3-I**2+2*I) + 2*e*v*(I+1) - 4*v*(I-2), -2*K*(h+v)],
  [-2*e, -2*(e*v+h), h*(K-1-I**2+2*I) - 2*v*(I-3)]])
P = sp.Poly(sp.expand(M.det()), I)          # coefficients polynomial in K
coeffs_K = [sp.Poly(c, K) for c in P.all_coeffs()]
C0 = sp.Poly(sp.expand(-M[:2,:2].subs(K,0).det()/(I-2)), I) if False else None
P0 = sp.expand(M[:2,:2].subs(K,0).det())
Cpoly = sp.Poly(sp.cancel(-P0/(I-2)), I)
z = mp.mpf(4)/10**6
d0 = (mp.sqrt(562501) - 750)/500
u = 2; w = mp.sqrt(u*u + z + z*z/4) - u
d1 = mp.sqrt((2*u-1)**2 + 2*z - 4*w)/2 - (2*u-1)/mp.mpf(2)
eps0 = d0 - 4*d1
lam = mp.mpf(3)/2 + mp.mpf(99)/10000
print("d0=",mp.nstr(d0,25)," d1=",mp.nstr(d1,25)," eps0=",mp.nstr(eps0,15))
print("check muG =", mp.nstr(lam + 1109655*d0 + 31682*d1 - 3, 20))
def mexcess(y):
    nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
    best = (nplus+1)*d1 - y; arg=(0,nplus+1)
    for n in range(nminus+1, nplus+1):
        th = y - n*d1
        p = int(mp.floor(th/eps0)) + 1
        if 4*p <= n:
            val = p*eps0 - th
            if val < best: best = val; arg=(p, n-4*p)
    return best, arg
def count(y):  # number of (p,q) with p d0 + q d1 < y
    s = 0; p = 0
    while p*d0 < y:
        s += int(mp.floor((y - p*d0)/d1)) + 1
        p += 1
    return s
roots = []
# scalar type 0: C
cs = [mp.mpf(sp.Rational(c).p)/mp.mpf(sp.Rational(c).q) for c in Cpoly.all_coeffs()]
for r in mp.polyroots(cs, maxsteps=200, extraprec=200):
    if 2 < mp.re(r) < 3: roots.append((0, r))
lmax = int(sys.argv[1]) if len(sys.argv)>1 else 1000
for l in range(1, lmax+1):
    kap = l*(l+2)
    cs = [c.eval(kap) for c in coeffs_K]
    cs = [mp.mpf(sp.Rational(c).p)/mp.mpf(sp.Rational(c).q) for c in cs]
    rs = mp.polyroots(cs, maxsteps=400, extraprec=300)
    for r in rs:
        if 2 < mp.re(r) < 3 and not (l==1 and abs(r-2) < mp.mpf(10)**-30):
            roots.append((l, r))
print("number of roots with 2<Re<3 (L-roots in (1,2)):", len(roots))
reals = sum(1 for l,r in roots if abs(mp.im(r)) < mp.mpf(10)**-40)
print("real:", reals, " non-real:", len(roots)-reals)
best = None; tot = 0
for l, r in roots:
    y = 3 - mp.re(r)
    m, arg = mexcess(y)
    if best is None or m < best[0]: best = (m, l, r, arg)
for l,r in roots[:8]: print("  l=",l," iota=",mp.nstr(r,20))
print("least excess above 3 over the new generators:", mp.nstr(best[0],10), " at l=",best[1]," iota=",mp.nstr(best[2],25)," (p,q)=",best[3])
S2 = sum((3 - mp.re(r))**2 for l, r in roots)
print("sum y^2 =", mp.nstr(S2, 10), "  approx new points of Lambda below 3: ", mp.nstr(S2/(2*d0*d1), 6))
# smallest few excesses
ex = sorted(((mexcess(3 - mp.re(r))[0], l, r) for l, r in roots), key=lambda t: t[0])
for m,l,r in ex[:5]: print("  excess", mp.nstr(m,6), " l=", l, " iota=", mp.nstr(r, 18))
# real parts of the new generators closest to 2 and to 3
print("min Re iota - 2:", mp.nstr(min(mp.re(r)-2 for l,r in roots),8), " min 3 - Re iota:", mp.nstr(min(3-mp.re(r) for l,r in roots),8))
print("max l with a root in (2,3):", max(l for l, r in roots))
from collections import Counter
cnt = Counter(l for l, r in roots)
print("l with 3 roots up to:", max(l for l in cnt if cnt[l]==3), " counts for l=999,1000:", cnt.get(999), cnt.get(1000))
print("min |Im| among nonreal:", mp.nstr(min(abs(mp.im(r)) for l,r in roots if abs(mp.im(r))>mp.mpf(10)**-40),5))
