import pickle, flint
from math import isqrt
flint.ctx.prec = 600
ctx = flint.fmpz_mpoly_ctx.get(('k','h'), 'lex')
F = ctx.from_dict(pickle.load(open('Dt_flint.pkl','rb')))
Sk = pickle.load(open('Sk.pkl','rb'))
def at_h(d, hv):
    deg = max(a for (a,b) in d)
    co = [flint.fmpq(0)]*(deg+1)
    for (a,b),c in d.items():
        co[a] += flint.fmpq(int(c))*hv**b
    return flint.fmpq_poly(co)
H1 = flint.fmpq(1, 10**6); H0 = flint.fmpq(1, 2*10**10)
def posroots(p):
    out=[]
    for r,m in p.complex_roots():
        if r.imag.contains(0) and r.real > 0: out.append(r.real)
    return sorted(out, key=lambda a: float(a.mid()))
def L(X):  # number of l>=1 with l(l+2) <= X, X arb; need floor exact
    # l(l+2) <= X  <=> (l+1)^2 <= X+1
    lo = int(flint.arb(X).lower().floor().unique_fmpz()) if False else None
    xm = X.mid(); 
    a = int(xm.floor().unique_fmpz())
    assert X.lower() > a and X.upper() < a+1, X
    return isqrt(a+1)-1
print('disc families')
r1 = posroots(at_h(F.to_dict(), H1)); r0 = posroots(at_h(F.to_dict(), H0))
tot=0
for j,(a,b) in enumerate(zip(r1,r0)):
    n = abs(L(b)-L(a))
    tot+=n
    print(j+1, a.str(15), b.str(15), 'count', n, 'l range', L(a)+1, L(b))
print('disc total', tot)
tot3=0
rows=[]
for kk in sorted(Sk):
    a = posroots(at_h(Sk[kk], H1)); b = posroots(at_h(Sk[kk], H0))
    assert len(a)==1 and len(b)==1
    n = L(b[0])-L(a[0])
    tot3+=n
    rows.append((kk, a[0].str(12), b[0].str(12), L(a[0])+1, L(b[0]), n))
for r in rows: print(r)
print('res total', tot3)
