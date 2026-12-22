import pickle, flint, sys, io
_o = sys.stdout; sys.stdout = io.StringIO()
from count import at_h, posroots, L
from biv2 import ctx, uni_h
sys.stdout = _o
flint.ctx.prec = 1500
lo = flint.arb(476)*flint.arb(10)**-13; hi = flint.arb(10)**-6
H1 = flint.fmpq(1, 10**6); H0 = flint.fmpq(476, 10**13)
def nroots(p):
    n = 0
    for fac, m in p.factor()[1]:
        if fac.degree()==0: continue
        for r, mm in fac.complex_roots():
            if r.imag.contains(0) and r.real.upper() >= lo and r.real.lower() <= hi: n += 1
    return n
F = ctx.from_dict(pickle.load(open('Dt_flint.pkl','rb')))
d = F.to_dict()
chk = [nroots(uni_h(ctx.from_dict({(0,b):c for (a,b),c in d.items() if a==9}))),
       nroots(uni_h(ctx.from_dict({(0,b):c for (a,b),c in d.items() if a==0}))),
       nroots(uni_h(F.discriminant('k'))), nroots(uni_h(F.resultant(F.derivative('h'),'k')))]
print('disc checks (lc, F0, disc, resh):', chk)
r1 = posroots(at_h(d, H1)); r0 = posroots(at_h(d, H0))
tot = 0
for j,(a,b) in enumerate(zip(r1, r0)):
    n = abs(L(b) - L(a)); tot += n
    print('branch', j+1, b.str(12), 'count', n)
print('disc total', tot)
Sk = pickle.load(open('Sk.pkl','rb')); Pn = pickle.load(open('Pn.pkl','rb'))
totR = 0; bad = []
for kk in range(3, 52):
    S = ctx.from_dict(Sk[kk]); dd = S.to_dict()
    c = [nroots(uni_h(ctx.from_dict({(0,b):v for (a,b),v in dd.items() if a==3}))),
         nroots(uni_h(ctx.from_dict({(0,b):v for (a,b),v in dd.items() if a==0}))),
         nroots(uni_h(S.resultant(S.derivative('h'),'k'))), nroots(uni_h(S.resultant(ctx.from_dict(Pn[kk]),'k')))]
    if any(c): bad.append((kk, c))
    a = posroots(at_h(dd, H1)); b = posroots(at_h(dd, H0))
    assert len(a) == 1 and len(b) == 1
    totR += L(b[0]) - L(a[0])
print('R checks bad:', bad, 'R total', totR)
totB = 0
for n in range(3, 52):
    G = ctx.from_dict(Pn[n]); dd = G.to_dict()
    a = posroots(at_h(dd, H1)); b = posroots(at_h(dd, H0))
    assert len(a)==1 and len(b)==1
    totB += L(b[0]) - L(a[0])
print('B total', totB)
from math import isqrt
def cnt_le(X): return isqrt(X+1)-1
totV = 0
for n in range(4, 51):
    lo_k = (n-3)*10**6 + n*n - 2*n
    # h >= 4.76e-11  <=> kappa - n^2 + 2n <= (n-3)/4.76e-11
    hi_k = ((n-3)*10**13)//476 + n*n - 2*n
    totV += cnt_le(hi_k) - cnt_le(lo_k - 1)
print('V total (n=4..50)', totV)
