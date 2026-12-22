# Exact certification of enclosures of all roots in Z with 2 < Re < 3 at h = 1e-6.
import mpmath as mp, pickle
from fractions import Fraction as F
from poly import pis
mp.mp.dps = 80
CC = [409605307200000000, -204794385598692800, -307198795200, -102400]  # 102400e12*C, low->high

def coeffs(l):
    return CC if l == 0 else pis(l*(l+2))

def eval_int(cf, N, D):   # D-scaled: returns 10^(D*deg) * P(N/10^D) as integer
    deg = len(cf)-1
    return sum(c * N**k * 10**(D*(deg-k)) for k, c in enumerate(cf))

def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gpow_list(z, n):
    out = [(1,0)]
    for _ in range(n): out.append(gmul(out[-1], z))
    return out
def eval_gauss(cf, A, B, D):  # 10^(D*deg) * P((A+iB)/10^D)
    deg = len(cf)-1
    pw = gpow_list((A,B), deg)
    re = sum(c*pw[k][0]*10**(D*(deg-k)) for k,c in enumerate(cf))
    im = sum(c*pw[k][1]*10**(D*(deg-k)) for k,c in enumerate(cf))
    return re, im
def deriv(cf): return [k*cf[k] for k in range(1, len(cf))]

roots = pickle.load(open('roots.pkl','rb'))
Z3 = [(l, mp.mpf(a), mp.mpf(b)) for l,a,b in roots if 2 < mp.mpf(a) < 3]
DR, DC = 21, 22
R = 6
# uniform bound for |P''| (in the integer normalisation) on |iota| <= R, l <= 815
def Mbound(l):
    cf = coeffs(l)
    return sum(k*(k-1)*abs(cf[k])*R**(k-2) for k in range(2, len(cf)))
Mmax = max(Mbound(l) for l in range(1, 816))
print('M (64e18 P) max over l<=815, |iota|<=6:', mp.nstr(mp.mpf(Mmax), 6))
certs = []
bad = 0
for l, a, b in Z3:
    cf = coeffs(l)
    if abs(b) < mp.mpf(10)**-40:   # real root
        N = int(mp.floor(a*10**DR))
        v1 = eval_int(cf, N, DR); v2 = eval_int(cf, N+1, DR)
        ok = (v1 > 0) != (v2 > 0) and v1 != 0 and v2 != 0
        if not ok: bad += 1; print('FAIL real', l, a)
        certs.append(dict(l=l, kind='R', N=N, D=DR, lo=F(N,10**DR), hi=F(N+1,10**DR)))
    elif b > 0:
        A = int(mp.nint(a*10**DC)); B = int(mp.nint(b*10**DC))
        pr, pi_ = eval_gauss(cf, A, B, DC)          # scaled by 10^(6*DC)
        dr, di = eval_gauss(deriv(cf), A, B, DC)    # scaled by 10^(5*DC)
        r = F(1, 10**DR)
        lhs = F(abs(pr) + abs(pi_), 10**(6*DC)) + F(Mmax)*r*r/2
        rhs = r * F(max(abs(dr), abs(di)), 10**(5*DC))
        ok = lhs < rhs and F(B,10**DC) > r and abs(F(A,10**DC)) + abs(F(B,10**DC)) + r <= R
        if not ok: bad += 1; print('FAIL cplx', l, a, b, float(lhs), float(rhs))
        certs.append(dict(l=l, kind='C', A=A, B=B, D=DC, lo=F(A,10**DC)-r, hi=F(A,10**DC)+r,
                          ratio=float(lhs/rhs)))
print('certified', len(certs), 'rows; failures', bad)
print('max ratio lhs/rhs (complex):', max(c['ratio'] for c in certs if c['kind']=='C'))
pickle.dump(certs, open('certs.pkl','wb'))
