import pickle, flint
from math import isqrt
S = pickle.load(open('frakS_pi.pkl','rb'))
flint.ctx.prec = 400
sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def sci(v):
    s = str(abs(v)); sg = '−' if v < 0 else ''
    return '%s%s.%s…·10%s' % (sg, s[0], s[1:5], str(len(s)-1).translate(sup))
rows = []
for kk in range(3, 52):
    cub = [0]*4
    for (a,b), v in S.items(): cub[b] += v*kk**a
    a0,a1,a2,a3 = cub
    disc = 18*a3*a2*a1*a0 - 4*a2**3*a0 + a2**2*a1**2 - 4*a3*a1**3 - 27*a3**2*a0**2
    fp = flint.fmpz_poly(cub)
    X = [r.real for r,m in fp.complex_roots() if r.imag.contains(0) and r.real > 0][0]
    n = int(X.mid().floor().unique_fmpz()); l = isqrt(n+1)-1
    lo, hi = l*(l+2), (l+1)*(l+3)
    f = lambda x: a0 + a1*x + a2*x*x + a3*x**3
    sg = lambda z: '+' if z > 0 else '−'
    signs = ''.join(sg(x) for x in reversed(cub))
    rows.append('| %d | %s | %d | %s | %s | %s | %s |' % (kk, signs, l, sci(f(lo)), sci(f(hi)), sg(disc), X.mid().str(10, radius=False)))
open('krows2.txt','w').write('\n'.join(rows))
print('\n'.join(rows[:3])); print(rows[-1]); print(max(len(r) for r in rows))
