import pickle, flint
from math import isqrt
S = pickle.load(open('frakS_pi.pkl','rb'))
flint.ctx.prec = 400
rows = []
for kk in range(3, 52):
    cub = [0]*4
    for (a,b), v in S.items(): cub[b] += v*kk**a
    a0,a1,a2,a3 = cub
    disc = 18*a3*a2*a1*a0 - 4*a2**3*a0 + a2**2*a1**2 - 4*a3*a1**3 - 27*a3**2*a0**2
    fp = flint.fmpz_poly(cub)
    pos = [r.real for r,m in fp.complex_roots() if r.imag.contains(0) and r.real > 0]
    X = pos[0]
    n = int(X.mid().floor().unique_fmpz()); l = isqrt(n+1)-1
    lo, hi = l*(l+2), (l+1)*(l+3)
    sg = lambda z: '+' if z > 0 else '−'
    signs = [sg(x) for x in cub]
    ch = sum(1 for j in range(3) if signs[j] != signs[j+1])
    xs = X.mid().str(10, radius=False)
    rows.append('| %d | %s | %d | %s | %s | %s | %s |' % (kk, ''.join(reversed(signs)), l, sg(fp(lo)), sg(fp(hi)), sg(disc), xs))
open('krows.txt','w').write('\n'.join(rows))
print('\n'.join(rows[:5])); print(rows[-1])
# signs of coefficient a3 (kappa^3) etc
