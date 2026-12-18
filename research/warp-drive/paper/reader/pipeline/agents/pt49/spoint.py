import sympy as sp, pickle, flint
from math import gcd, isqrt
c, k, h, e = sp.symbols('c kappa h e')
R = pickle.load(open('Rc.pkl','rb'))
fl = sp.factor_list(R)
const = fl[0]
fac = [(a,m) for a,m in fl[1]]
print('const', const, [(sp.Poly(a, c,k,h,e).degree(h), m) for a,m in fac])
S = [a for a,m in fac if sp.Poly(a,c,k,h,e).degree(c) == 15][0]
Hh = sp.Rational(1,10**6); E = sp.Rational(1,102400)
S1 = sp.Poly(sp.expand(S.subs({h: Hh, e: E})), c, k)
co = S1.terms()
den = sp.ilcm(*[sp.Rational(v).q for m,v in co])
iv = {m: int(sp.Rational(v)*den) for m,v in co}
g = 0
for a in iv.values(): g = gcd(g, a)
iv = {m: a//g for m,a in iv.items()}
print('nterms', len(iv), 'max digits', max(len(str(abs(a))) for a in iv.values()), 'total digits', sum(len(str(abs(a))) for a in iv.values()))
# also R = const * h^3 * S * other? record the factor relation
pickle.dump((iv, sp.Rational(g, den), const), open('frakS.pkl','wb'))
# per k analysis
flint.ctx.prec = 600
rows = []
for kk in range(3, 52):
    cub = [0]*4
    for (a,b), v in iv.items():
        cub[b] += v * kk**a
    gg = 0
    for x in cub: gg = gcd(gg, x)
    cub = [x//gg for x in cub]
    fp = flint.fmpz_poly(cub)
    a0,a1,a2,a3 = cub
    disc = 18*a3*a2*a1*a0 - 4*a2**3*a0 + a2**2*a1**2 - 4*a3*a1**3 - 27*a3**2*a0**2
    pos = [r.real for r,m in fp.complex_roots() if r.imag.contains(0) and r.real > 0]
    assert len(pos) == 1
    X = pos[0]
    n = int(X.mid().floor().unique_fmpz())
    l = isqrt(n+1) - 1
    lo, hi = l*(l+2), (l+1)*(l+3)
    s_lo, s_hi = fp(lo), fp(hi)
    signs = [(x>0)-(x<0) for x in cub]
    ch = sum(1 for j in range(3) if signs[j]*signs[j+1] < 0)
    rows.append((kk, X.str(15), l, lo, hi, (s_lo>0)-(s_lo<0), (s_hi>0)-(s_hi<0), (disc>0)-(disc<0), ch, [len(str(abs(x))) for x in cub]))
    print(rows[-1])
pickle.dump(rows, open('srows.pkl','wb'))
