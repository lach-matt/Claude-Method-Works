import pickle, mpmath as mp
from fractions import Fraction as F
from certify import eval_int, coeffs
from lattice import d0lo,d0hi,d1lo,d1hi
mp.mp.dps = 50
def fm(x): return mp.mpf(x.numerator)/x.denominator
D=24; N=2152870531513212732616134
cf = coeffs(390)
v1 = F(eval_int(cf,N,D), 10**(6*D)); v2 = F(eval_int(cf,N+1,D), 10**(6*D))
print('64e18 P390 at r1, r2:', mp.nstr(fm(v1),8), mp.nstr(fm(v2),8))
r1 = F(N,10**D); r2 = F(N+1,10**D)
A_lo = F('0.4751024555101136205980347542'); A_hi = F('0.4751024555101136205980347550')
B_lo = F('0.3720270129766736635336878158'); B_hi = F('0.3720270129766736635336889319')
assert A_lo < 356327*d0lo and 356327*d0hi < A_hi and B_lo < 1116082*d1lo and 1116082*d1hi < B_hi
print('3 - r1 =', mp.nstr(fm(3-r1),30), ' 3 - r2 =', mp.nstr(fm(3-r2),30))
print('A+B in', mp.nstr(fm(A_lo+B_lo),30), mp.nstr(fm(A_hi+B_hi),30))
print('mu_Z in', mp.nstr(fm(A_lo+B_lo-(3-r1)),12), mp.nstr(fm(A_hi+B_hi-(3-r2)),12))
rows = pickle.load(open('rows.pkl','rb'))
r700 = [r for r in rows if r['l']==700 and r['kind']=='C'][0]
lo = (r700['nplus']+1)*d1lo - (3 - r700['lo']); hi = (r700['nplus']+1)*d1hi - (3 - r700['hi'])
print('l=700 one-offset excess in', mp.nstr(fm(lo),12), mp.nstr(fm(hi),12), 'n+ =', r700['nplus'], 'a =', r700['A'])
srt = sorted(((r['nplus']+1)*d1lo - (3 - r['lo']), r['l'], r['kind']) for r in rows)
print('second', float(srt[1][0]), srt[1][1:])
print('sum n+ +1 nonreal:', sum(2*(r['nplus']+1) for r in rows if r['kind']=='C'), ' all:', sum((2 if r['kind']=='C' else 1)*(r['nplus']+1) for r in rows))
# 2nd smallest excess candidate overall and its row
allc=[]
for r in rows:
    for c in r['cands']: allc.append((c[0], r['l'], r['kind'], c[2], c[3]))
allc.sort(); print([ (float(a),b,c,d,e) for a,b,c,d,e in allc[:3]])
# max over rows of the m lower bound for p>0 rows? and min over p=0 rows
print('min over rows with p=0 least:', float(min(r['cands'][0][0] for r in rows if r['cands'][0][2]==0)))
