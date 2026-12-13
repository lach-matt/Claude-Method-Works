import pickle, flint, sys, io
_o = sys.stdout; sys.stdout = io.StringIO()
from count import at_h, posroots
sys.stdout = _o
from math import isqrt
flint.ctx.prec = 600
F = pickle.load(open('Dt_flint.pkl','rb'))
Sk = pickle.load(open('Sk.pkl','rb'))
Pn = pickle.load(open('Pn.pkl','rb'))
H1 = flint.fmpq(1, 10**6)
def at_k(d, kv):
    deg = max(b for (a,b) in d)
    co = [flint.fmpz(0)]*(deg+1)
    for (a,b),c in d.items():
        co[b] += int(c)*kv**a
    return flint.fmpz_poly(co)
def root_h_near(d, kv, guess):
    p = at_k(d, kv)
    best=None
    for r,m in p.complex_roots():
        if r.imag.contains(0):
            v = float(r.real.mid())
            if 0 < v <= 1.0000001e-6 and abs(v-guess) < 0.5*guess:
                if best is None or v > float(best.mid()): best = r.real
    return best
cands = []
def nxt(kap, increasing_in_h):
    # branch value at 1e-6 is kap; lattice point reached first as h decreases
    a = int(kap.mid().floor().unique_fmpz())
    l = isqrt(a+1)-1   # l(l+2) <= a
    if increasing_in_h:   # kappa decreases as h decreases -> next lattice below
        return l*(l+2)
    else:
        return (l+1)*(l+3)
fam = []
pr = posroots(at_h(F, H1))
for j,kap in enumerate(pr):
    inc = (j==0)
    kv = nxt(kap, inc)
    hr = root_h_near(F, kv, 1e-6)
    fam.append(('disc%d'%(j+1), kv, hr))
for kk in Sk:
    kap = posroots(at_h(Sk[kk], H1))[0]
    kv = nxt(kap, False)
    fam.append(('res%d'%kk, kv, root_h_near(Sk[kk], kv, 1e-6)))
for n in Pn:
    kap = posroots(at_h(Pn[n], H1))[0]
    kv = nxt(kap, False)
    fam.append(('B%d'%n, kv, root_h_near(Pn[n], kv, 1e-6)))
for n in range(4,52):
    k0 = (n-3)*10**6 + n*n - 2*n
    l = isqrt(k0 + 1) - 1
    if l*(l+2) < k0: l += 1
    kv = l*(l+2)
    # h = (n-3)/(kv - n^2 + 2n) ; if kv == k0 then h = 1e-6 exactly
    hv = flint.fmpq(n-3, kv - n*n + 2*n)
    fam.append(('V%d'%n, kv, flint.arb(hv)))
fam.sort(key=lambda t: -float(t[2].mid()))
for f in fam[:12]: print(f[0], f[1], f[2].str(15))
pickle.dump([(a,b,c.str(25)) for a,b,c in fam], open('htop.pkl','wb'))
