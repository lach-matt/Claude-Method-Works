import pickle, mpmath as mp
from fractions import Fraction as F
from lattice import d0lo,d0hi,d1lo,d1hi
mp.mp.dps = 40
def fm(x): return mp.mpf(x.numerator)/x.denominator
rows = pickle.load(open('rows.pkl','rb'))
S1=F(0);S2=F(0);S2nr=F(0)
for r in rows:
    m = 2 if r['kind']=='C' else 1
    S1 += m*(3-r['lo']); S2 += m*(3-r['lo'])**2
    if r['kind']=='C': S2nr += 2*(3-r['hi'])**2
print('S1 <', mp.nstr(fm(S1),15), ' S2 <', mp.nstr(fm(S2),15), ' S2nr >', mp.nstr(fm(S2nr),15))
S1b, S2b, S2nrb = F('1207.93630800'), F('793.55925810'), F('150.70791670')
assert S1 < S1b and S2 < S2b and S2nr > S2nrb
inv_up = F('1125001468750.5'); inv_lo = F('1125001468750.4')
assert 1/(2*d0lo*d1lo) < inv_up and 1/(2*d0hi*d1hi) > inv_lo
nu0 = F('1.69e-6')
assert F('1.94137057e-8') + d0hi + d1hi < nu0
new = (S2b + 2*nu0*S1b + 2629*nu0**2)*inv_up
print('new part <', mp.nstr(fm(new), 20))
tot = F('1.67472e13') + new
print('N_Lambda <', mp.nstr(fm(tot), 20))
low = F('1.62066e13') + S2nrb*inv_lo
print('N_Lambda >', mp.nstr(fm(low), 20))
# lower bound on R for every admissible eps_K < 1.6747859e-17
dh = F('1.46214e-10'); db = F('1.94137057e-8'); eK = F('1.6747859e-17')
R = (1 - 3*eK - 2*dh - db)/(eK*dh)
print('R >', mp.nstr(fm(R), 12), ' 3R >', mp.nstr(fm(3*R),12), ' 21*3R+6 >', mp.nstr(fm(63*R+6),12))
# R at choice eps_K = 1.6747e-17
eK2 = F('1.6747e-17'); R2 = (1 - 3*eK2 - 2*dh - db)/(eK2*dh); print('at choice: 3R >', mp.nstr(fm(3*R2),12))
print('Delta beta_0 =', F('0.999')**2*F('1.6747e-17'))
