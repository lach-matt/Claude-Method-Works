import pickle, mpmath as mp
from fractions import Fraction as F
from certify import eval_int, coeffs
from lattice import d0lo,d0hi,d1lo,d1hi
mp.mp.dps=80
rows = pickle.load(open('rows.pkl','rb'))
r390 = [r for r in rows if r['l']==390 and r['kind']=='R']
for r in r390: print(float(r['lo']), [ (float(c[0]), c[2], c[3]) for c in r['cands']])
cf = coeffs(390)
print('coeffs 64e18 P_390 low->high:', cf)
for D in (23, 24, 25):
    roots = pickle.load(open('roots.pkl','rb'))
    a = [mp.mpf(x) for l,x,y in roots if l==390 and abs(mp.mpf(x)-mp.mpf('2.1528705'))<1e-6][0]
    N = int(mp.floor(a*10**D))
    v1, v2 = eval_int(cf,N,D), eval_int(cf,N+1,D)
    lo, hi = F(N,10**D), F(N+1,10**D)
    p,q = 356327, 1116082
    A_lo, A_hi = p*d0lo, p*d0hi; B_lo, B_hi = q*d1lo, q*d1hi
    ex_lo = A_lo + B_lo - (3 - lo); ex_hi = A_hi + B_hi - (3 - hi)
    print(D, N, v1>0, v2>0, 'excess in', mp.nstr(mp.mpf(ex_lo.numerator)/ex_lo.denominator, 12), mp.nstr(mp.mpf(ex_hi.numerator)/ex_hi.denominator,12))
    print('  values at ends (P units):', mp.nstr(mp.mpf(v1)/10**(6*D)/(64*10**18),6), mp.nstr(mp.mpf(v2)/10**(6*D)/(64*10**18),6))
    print('  A bounds', A_lo, A_hi); print('  B bounds', B_lo, B_hi)
