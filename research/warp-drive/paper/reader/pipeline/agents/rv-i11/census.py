import mpmath as mp, time
mp.mp.dps = 60
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
I = 17 + 2*z - mp.sqrt(mp.mpf(1000001000001))/125000
d1 = (mp.sqrt(I) - 3)/2
eps0 = d0 - 4*d1
def coeffs(K):
    return [ -64, -255998991, 192*K - 319994650002515, 511997982*K - 127994763015010999375,
      -192*K**2 + 319992327003268*K + 895982956005094002579,
      -255998991*K**2 - 3218988513000625*K - 2047993994985531001634,
      64*K**3 + 2322999247*K**2 + 5157998188999183*K + 1536019389993366000000]
h = mp.mpf(10)**-6; e = mp.mpf(1)/102400
Cc = [-h**2, h*(2*h+e-3), 3*h**2+e*h+6*h+5*e-2, 3*h+5*e+4]
roots = []  # (l, root)
for r in mp.polyroots(Cc, maxsteps=200, extraprec=200):
    if 2 < mp.re(r) < 3: roots.append((0, r))
t=time.time()
for l in range(1, 1101):
    K = l*(l+2)
    rs = mp.polyroots([mp.mpf(c) for c in coeffs(K)], maxsteps=400, extraprec=300)
    for r in rs:
        if 2 < mp.re(r) < 3 and abs(r-2) > mp.mpf(10)**-30: roots.append((l, r))
# vector roots: larger root of p_v = -h i^2 + (2h-1) i + h K + 3
vec=0
for l in range(2, 1101):
    K = l*(l+2)
    a, b, c = -h, 2*h-1, h*K+3
    r = (-b - mp.sqrt(b*b-4*a*c))/(2*a)
    if 2 < r < 3: vec+=1
print("time", time.time()-t)
nreal = sum(1 for _, r in roots if abs(mp.im(r)) < mp.mpf(10)**-40)
print("roots of C,P_l with 2<Re<3:", len(roots), "real:", nreal, "nonreal:", len(roots)-nreal, "max l:", max(l for l,_ in roots), "vector in (2,3):", vec)
print("max |iota| among them:", mp.nstr(max(abs(r) for _, r in roots), 6))
def m(y):
    nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
    best = (nplus+1)*d1 - y; arg=(0, nplus+1)
    for n in range(nminus+1, nplus+1):
        th = y - n*d1
        p = int(mp.floor(th/eps0)) + 1
        if 4*p <= n:
            val = p*d0 + (n-4*p)*d1 - y
            if val < best: best, arg = val, (p, n-4*p)
    return best, arg
res = sorted(((m(3 - mp.re(r)), l, r) for l, r in roots), key=lambda x: x[0][0])
for (ex, arg), l, r in res[:6]:
    print("l=", l, "iota=", mp.nstr(r, 22), "least excess", mp.nstr(ex, 8), arg)
S = sum((3 - mp.re(r))**2 for _, r in roots)
print("sum (3-Re)^2 =", mp.nstr(S, 8), " approx new count of sums below 3:", mp.nstr(S/(2*d0*d1), 6))
# also check window (2,2+eps]: least Re iota - 2
print("least Re(iota)-2:", mp.nstr(min(mp.re(r)-2 for _, r in roots), 6))
