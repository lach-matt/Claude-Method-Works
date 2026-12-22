# Independent exact evaluation of f_ll at the named point from the printed coefficients.
import re, sys
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 50
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(P, encoding='utf-8').read().split('\n')
s0 = next(i for i,l in enumerate(L) if l.startswith('#### The coefficients'))
s1 = next(i for i,l in enumerate(L) if l.startswith('#### The values at the points of G'))
kinds = []; cur = None; blk = None
for l in L[s0:s1]:
    if l.startswith('*First table.*') or l.startswith('*Second table.*'):
        cur = {}; kinds.append(cur); blk = None; continue
    if cur is None: continue
    m = re.match(r'^([RmnWs]), i = (\d+):$', l)
    if m:
        blk = []; cur[(m.group(1), int(m.group(2)))] = blk; continue
    if blk is not None and l.strip():
        toks = l.replace('−','-').split()
        if all(re.fullmatch(r'-?\d+', t) for t in toks):
            blk.extend(int(t) for t in toks)
        else:
            blk = None
for kn,k in enumerate(kinds):
    assert len(k) == 125, len(k)
    assert all(len(v) == 496 for v in k.values()), [ (a,len(v)) for a,v in k.items() if len(v)!=496][:3]
print('parsed', len(kinds), 'kinds, 125 blocks x 496 each')
def cheb(n, x):
    T=[Fr(1), x]
    for _ in range(n-1): T.append(2*x*T[-1]-T[-2])
    return T[:n+1]
def chebd(n, x):
    # T_j(x), T_j'(x), T_j''(x) by recurrence
    T=[Fr(1), x]; D=[Fr(0), Fr(1)]; DD=[Fr(0), Fr(0)]
    for j in range(1, n):
        T.append(2*x*T[j]-T[j-1]); D.append(2*T[j]+2*x*D[j]-D[j-1]); DD.append(4*D[j]+2*x*DD[j]-DD[j-1])
    return T, D, DD
def field(kind, F, t, s, x):
    Tt = cheb(24, t); Ts, Ds, DDs = chebd(30, s); Tx = cheb(15, x)
    v = [Fr(0)]*3
    for i in range(25):
        z = kind[(F, i)]
        for j in range(31):
            row = sum(z[16*j+k]*Tx[k] for k in range(16))
            if row == 0: continue
            v[0] += Tt[i]*Ts[j]*row; v[1] += Tt[i]*Ds[j]*row; v[2] += Tt[i]*DDs[j]*row
    return [w*Fr(1,10**18) for w in v]   # F, F_sigma, F_sigmasigma
def fll(kind, t, s, x):
    c = Fr(40,21)
    R, Rs, Rss = field(kind,'R',t,s,x); m = field(kind,'m',t,s,x); n = field(kind,'n',t,s,x); W = field(kind,'W',t,s,x)
    Rv, Rvv, Wv, mv, nv = c*Rs, c*c*Rss, c*W[1], c*m[1], c*n[1]
    Pv = (2*(1+x)*mv - (1-x)*nv)/3; Qv = (2*(1-x)*nv - (1+x)*mv)/3
    N = -Fr(3)/R*(Rvv - 2*Wv*Rv) - (Pv**2 + Qv**2 + (Pv+Qv)**2)
    num = R**4 * N     # f_ll = num / sqrt(72)
    return num, R
def dec(fr): return Decimal(fr.numerator)/Decimal(fr.denominator)
s72 = Decimal(72).sqrt()
pt = (Fr(-23,24), Fr(23,24), Fr(-21,32))
num, R = fll(kinds[0], *pt)
f = dec(num)/s72
print('first kind, printed approximant, f_ll at (-23/24,23/24,-21/32) =', f)
print('R there =', dec(R))
a = abs(f)
print('|f| in [2.4141e-3,2.4143e-3]:', Decimal('2.4141e-3') <= a <= Decimal('2.4143e-3'))
print('|f| in [2.41411e-3,2.41424e-3]:', Decimal('2.41411e-3') <= a <= Decimal('2.41424e-3'))
print('rounds (3 s.f.) to', format(a, '.2e'), '; > 2.41e-3:', a > Decimal('2.41e-3'), '; < 2.42e-3:', a < Decimal('2.42e-3'))
# also at the second point named, for the reading-check
import math
d = lambda k: (1-math.cos(math.pi/32))*1.5**k if k<=9 else 0.25
x6 = Fr(-1) + (Fr(d(6)) + Fr(d(7)))/2
num2,_ = fll(kinds[0], Fr(-23,24), Fr(23,24), x6)
num3,_ = fll(kinds[1], Fr(-23,24), Fr(23,24), x6)
print('first kind at (-23/24,23/24,x6): f_ll =', dec(num2)/s72)
print('second kind at (-23/24,23/24,x6): f_ll =', dec(num3)/s72)
