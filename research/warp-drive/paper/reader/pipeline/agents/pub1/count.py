import pickle, mpmath as mp
from fractions import Fraction as F
from lattice import d0lo,d0hi,d1lo,d1hi
mp.mp.dps = 50
rows = pickle.load(open('rows.pkl','rb'))
def fm(x): return mp.mpf(x.numerator)/x.denominator
S1 = F(0); S2 = F(0); S2nr = F(0); n = 0; nnr = 0
sumN = 0
for r in rows:
    mult = 2 if r['kind']=='C' else 1
    y_hi = 3 - r['lo']; y_lo = 3 - r['hi']
    S1 += mult*y_hi; S2 += mult*y_hi**2; n += mult
    if r['kind']=='C': S2nr += 2*y_lo**2; nnr += 2
    sumN += mult*(r['nplus']+1)
print('n roots', n, 'nonreal', nnr)
print('S1 upper', mp.nstr(fm(S1), 20), 'S2 upper', mp.nstr(fm(S2), 20), 'S2 nonreal lower', mp.nstr(fm(S2nr),20))
inv = 1/(2*d0lo*d1lo)   # upper bound of 1/(2 d0 d1)
invlo = 1/(2*d0hi*d1hi)
print('1/(2d0d1) in', mp.nstr(fm(invlo), 20), mp.nstr(fm(inv),20))
epsp = F('1.67478e-17')
nu0 = epsp + d0hi + d1hi
print('nu0', float(nu0))
newpart = (S2 + 2*nu0*S1 + n*nu0**2)*inv
print('new part upper', mp.nstr(fm(newpart), 15))
Nold_hi = F('1.67472e13')
print('N_Lambda upper (old bound + new)', mp.nstr(fm(Nold_hi + newpart), 15))
# using epsilon_+ < delta-bar
nu0b = F('1.94137057e-8') + d0hi + d1hi
print('new part upper (eps_+<deltabar)', mp.nstr(fm((S2 + 2*nu0b*S1 + n*nu0b**2)*inv), 15))
print('lower: 1.62066e13 + nonreal', mp.nstr(fm(F('1.62066e13') + S2nr*invlo), 15))
print('c_b=0: sum (n+ +1) =', sumN, ' plus 59377257 ->', sumN + 59377257, ' plus 56436656 ->', sumN+56436656)
# minimal (n+ + 1) d1 - y over all
m1 = min(((r['nplus']+1)*d1lo - (3 - r['lo']), r['l'], r['kind']) for r in rows)
print('min one-offset excess lower bound', float(m1[0]), m1[1:])
srt = sorted(((r['nplus']+1)*d1lo - (3 - r['lo']), r['l'], r['kind']) for r in rows)
print([ (float(a),b,c) for a,b,c in srt[:4]])
# real parts extremes
print('min Re', float(min(r['lo'] for r in rows)), 'max Re', float(max(r['hi'] for r in rows)))
print('min Re nonreal', float(min(r['lo'] for r in rows if r['kind']=='C')))
print('max Re nonreal', float(max(r['hi'] for r in rows if r['kind']=='C')))
