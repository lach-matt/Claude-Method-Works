# Recheck of the tables of sec:tab-is as used by lem:is-z3, lem:is-gap-z, prop:is-count, cor:is-flat (Chapter 49).
# Exact integer arithmetic for the root certificates; arb balls (python-flint) for the lattice excesses.
import re, sys
from fractions import Fraction as F
from flint import arb, ctx
ctx.prec = 400
TAB = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md"
lines = open(TAB, encoding="utf-8").read().split("\n")
real_rows, cplx_rows = [], []
for i, L in enumerate(lines, 1):
    if not L.startswith("| ") or not L[2].isdigit(): continue
    c = [x.strip() for x in L.strip("|").split("|")]
    if 285 <= i < 1565:
        real_rows.append((int(c[0]), int(c[1]), c[2], int(c[3]), int(c[4]), c[5], i))
    elif 1565 <= i < 2256:
        cplx_rows.append((int(c[0]), c[1], c[2], int(c[3]), int(c[4]), c[5], i))
print("rows", len(real_rows), len(cplx_rows))
def pis(kap):
    return [64*kap**3 + 2322999247*kap**2 + 5157998188999183*kap + 1536019389993366000000,
            -255998991*kap**2 - 3218988513000625*kap - 2047993994985531001634,
            -192*kap**2 + 319992327003268*kap + 895982956005094002579,
            511997982*kap - 127994763015010999375,
            192*kap - 319994650002515, -255998991, -64]
P0 = [409605307200000000, -204794385598692800, -307198795200, -102400]
def coeffs(l):
    return P0 if l == 0 else pis(l*(l+2))
# P_390 printed
p390 = pis(390*392)
print("P390", p390[::-1])
def dec(s):  # exact decimal -> (integer, scale)
    a, b = s.split(".")
    return int(a+b), len(b)
def ev_int(cf, N, s):  # 10^(s*deg) * P(N/10^s) as integer
    d = len(cf)-1
    return sum(c * N**k * 10**(s*(d-k)) for k, c in enumerate(cf))
bad = 0
for (l, j, r, p, q, m, ln) in real_rows:
    cf = coeffs(l); N, s = dec(r)
    v1 = ev_int(cf, N, s); v2 = ev_int(cf, N+1, s)
    if not ((v1 > 0) != (v2 > 0)) or v1 == 0 or v2 == 0: bad += 1; print("sign fail", l, j)
print("real sign-change failures:", bad)
# complex rows: |Re P|+|Im P|+3.5e-21 < 1e-21 max(|Re P'|,|Im P'|)
badc = 0
for (l, a, b, p, q, m, ln) in cplx_rows:
    cf = coeffs(l); A, s = dec(a); B, s2 = dec(b); assert s == s2 == 22
    # c = (A + iB)/10^22 ; compute 10^132 P(c), 10^110 P'(c) as gaussian ints
    z = complex(0)
    def gpow(n):
        re, im = 1, 0
        out = [(1, 0)]
        for _ in range(n):
            re, im = re*A - im*B, re*B + im*A
            out.append((re, im))
        return out
    pw = gpow(6)
    Pre = sum(cf[k]*pw[k][0]*10**(22*(6-k)) for k in range(7)); Pim = sum(cf[k]*pw[k][1]*10**(22*(6-k)) for k in range(7))
    dcf = [k*cf[k] for k in range(1,7)]
    Dre = sum(dcf[k]*pw[k][0]*10**(22*(5-k)) for k in range(6)); Dim = sum(dcf[k]*pw[k][1]*10**(22*(5-k)) for k in range(6))
    lhs = F(abs(Pre)+abs(Pim), 10**132) + F(35, 10**22)
    rhs = F(max(abs(Dre), abs(Dim)), 10**110) / 10**21
    if not lhs < rhs: badc += 1; print("disc fail", l)
print("complex disc failures:", badc)
# M bound for P'' on |iota|<=6 for l<=815
kap = 815*817
pi2 = 192*kap**2 + 319992327003268*kap + 895982956005094002579
print("kappa815", kap, "pi2 bound", pi2, pi2 < 1.10914e21, abs(511997982*kap - 127994763015010999375) < 127994763015010999375, abs(192*kap - 319994650002515) < 319994650002515)
Mb = 2*1.10914e21 + 36*127994763015010999375 + 432*319994650002515 + 4320*255998991 + 38880*64
print("M sum", Mb, Mb < 7e21)
# row counts per l
from collections import Counter
cr = Counter(r[0] for r in real_rows); cc = Counter(r[0] for r in cplx_rows)
ok = cr[0]==1 and cr[1]==2 and all(cr[l]==3 for l in range(2,136)) and all(cr[l]==1 for l in range(136,1000)) and set(cr)==set(range(0,1000))
print("real row pattern ok", ok, "complex rows l=136..815 once", set(cc)==set(range(136,816)) and all(v==1 for v in cc.values()))
# distinctness and ranges
rs = sorted(F(r[2]) for r in real_rows)
print("min gap real r", float(min(b-a for a,b in zip(rs,rs[1:]))))
bs = [F(r[2]) for r in sorted(cplx_rows)]
print("b increasing by >2e-21", all(y-x > F(2,10**21) for x,y in zip(bs,bs[1:])), "min b", float(min(bs)))
print("least r", min(rs), "max r+1e-21", float(max(rs)+F(1,10**21)), "max a", float(max(F(r[1]) for r in cplx_rows)+F(1,10**21)), "min a", min(F(r[1]) for r in cplx_rows))
# offsets as arb
z = arb(1)/250000
d0 = (arb(562501).sqrt() - 750)/500
I = 17 + 2*z - arb(1000001000001).sqrt()/125000
d1 = (I.sqrt() - 3)/2
eps0 = d0 - 4*d1
def floor_exact(x):
    lo = int(x.lower().floor().unique_fmpz()) if hasattr(x,'lower') else None
def fl(x):
    a = x.floor()
    try:
        return int(a.unique_fmpz())
    except Exception:
        return None
def mexc(ylo, yhi):
    # returns list of candidates (value arb, p, q) via lem:is-reduction on interval [ylo,yhi]
    y = arb.union(arb(ylo), arb(yhi)) if False else None
    nplus_lo, nplus_hi = fl(arb(ylo)/d1), fl(arb(yhi)/d1)
    nm_lo, nm_hi = fl(4*arb(ylo)/d0), fl(4*arb(yhi)/d0)
    assert nplus_lo is not None and nplus_lo == nplus_hi and nm_lo == nm_hi, (ylo, yhi)
    np_, nm = nplus_lo, nm_lo
    cands = []
    # p=0 candidate
    cands.append(((np_+1)*d1 - arb(ylo), (np_+1)*d1 - arb(yhi), 0, np_+1))
    for n in range(nm+1, np_+1):
        tlo = (arb(ylo) - n*d1)/eps0; thi = (arb(yhi) - n*d1)/eps0
        a1, a2 = fl(tlo), fl(thi)
        assert a1 is not None and a1 == a2
        pn = a1 + 1
        if 4*pn <= n:
            cands.append((pn*d0 + (n-4*pn)*d1 - arb(ylo), pn*d0 + (n-4*pn)*d1 - arb(yhi), pn, n-4*pn))
    return np_, nm, cands
def best(cands):
    # cands: (upper-ish value at ylo, lower-ish value at yhi, p, q); value decreasing in y
    vals = [(c[1].lower(), c[0].upper(), c[2], c[3]) for c in cands]  # (lower bound, upper bound)
    vals.sort(key=lambda t: float(t[0].mid()) if hasattr(t[0],'mid') else 0)
    return vals
results = []
S1 = arb(0); S2 = arb(0); S2nr_lo = arb(0); sumN = 0; sumNnr = 0
mins_flat = []
for (l, j, r, p, q, m, ln) in real_rows:
    R = F(r); ylo, yhi = 3 - R - F(1,10**21), 3 - R
    yl = arb(ylo.numerator)/arb(ylo.denominator); yh = arb(yhi.numerator)/arb(yhi.denominator)
    results.append(("R", l, j, yl, yh, p, q, m, 1))
for (l, a, b, p, q, m, ln) in cplx_rows:
    A = F(a); ylo, yhi = 3 - A - F(1,10**21), 3 - A + F(1,10**21)
    yl = arb(ylo.numerator)/arb(ylo.denominator); yh = arb(yhi.numerator)/arb(yhi.denominator)
    results.append(("C", l, 0, yl, yh, p, q, m, 2))
nfail = 0; worst = []
for (kind, l, j, yl, yh, p, q, m, mult) in results:
    np_, nm, cands = mexc(yl, yh)
    assert np_ - nm <= 2
    # each cand: value interval [lower of (val at yhi), upper of (val at ylo)]
    ivs = []
    for (vlo_y, vhi_y, pp, qq) in cands:
        lo = vhi_y.lower(); hi = vlo_y.upper()
        ivs.append((lo, hi, pp, qq))
    ivs.sort(key=lambda t: float(t[0]))
    lo, hi, pp, qq = ivs[0]
    mm = arb(m.replace("·10","e").replace("⁻","-").translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹","0123456789")))
    okpair = (pp, qq) == (p, q)
    okm = bool(lo >= mm.lower()) if True else None
    okothers = all(bool(t[0] > mm.upper()) for t in ivs[1:])
    if not (okpair and okm and okothers):
        nfail += 1; print("row mismatch", kind, l, j, (pp,qq), (p,q), float(lo), m, [float(t[0]) for t in ivs])
    worst.append((float(lo), kind, l, j))
    S1 += yh*mult; S2 += yh*yh*mult
    if kind == "C": S2nr_lo += yl*yl*mult; sumNnr += (np_+1)*mult
    sumN += (np_+1)*mult
    # flat excess (n+ +1) d1 - y
    mins_flat.append(((np_+1)*d1 - yh, kind, l, j))
print("row check failures:", nfail)
worst.sort(); print("smallest m lower bounds:", worst[:4])
print("min over rows other than (R,390,1):", [w for w in worst if not (w[1]=="R" and w[2]==390 and w[3]==1)][0])
print("S1 <", S1.upper(), " S2 <", S2.upper(), " sum y^2 nonreal >", S2nr_lo.lower())
print("sum n+ + 1 over Z3:", sumN, " over non-real:", sumNnr)
mins_flat.sort(key=lambda t: float(t[0].lower()))
print("flat: smallest", [(float(t[0].lower()), t[1], t[2], t[3]) for t in mins_flat[:3]])
