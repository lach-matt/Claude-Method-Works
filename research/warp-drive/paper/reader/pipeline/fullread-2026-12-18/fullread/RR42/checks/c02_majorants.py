"""RR42 check 2: the majorant numbers of lem:tr-small, lem:tr-large (a)-(d) and lem:tr-slopes (a),
recomputed in exact rational arithmetic from the polynomials of lem:tr-split.
Majorant convention of the text: every coefficient by its absolute value, varpi by 0.1024 (or a smaller
known bound), h by 1e-6, e by 1/102400, |iota| by R and x by X."""
import sympy as sp
from fractions import Fraction as Fr

i, x, w, h, e, s, y, t = sp.symbols('iota x varpi h e s y t')
F1 = (5*i**3 - 20*i**2 + 5*i + 30 + x*(-9*i**2 + 15*i - 3) + x**2*(i - 1)
      + w*(-5*i**4 + 33*i**3 - 71*i**2 + 45*i + 10 + x*(8*i**3 - 32*i**2 + 33*i + 1) + x**2*(-3*i**2 + 6*i - 2)))
F2 = (6*i**4 - 19*i**3 + 6*i**2 + 21*i - 10 + x*(-2*i**3 + 4*i**2 - i - 1)
      + w*(-4*i**5 + 25*i**4 - 49*i**3 + 21*i**2 + 21*i - 6 + x*(3*i**4 - 12*i**3 + 12*i**2 - 3)))
F3 = -i*(i - 2)*(i - 1)**2*(i + 1)*(w*i - 3*w - 1)
F = F1 + h*F2 + h**2*F3
Fi = sp.diff(F, i)
Fx = sp.diff(F, x)
Fw = sp.diff(F1, w) + e*F2 + h*sp.diff(F2, w) + 2*e*h*F3 + h**2*sp.diff(F3, w)
gB = (24 + 10*x + 3*x**2 - 6*w*x - 3*w*x**2
      + h*(w*x**4 + 3*w*x**3 - 3*w*x**2 - 7*w*x + 6*w - 4*x**3 - 21*x**2 - 27*x - 6)
      + h**2*(x + 1)**2*(x + 2)*(x + 3)*(w*x - w - 1))
R = sp.Rational
A = [(-R(35, 8) - R(363, 16)*x - R(357, 32)*x**2 - R(141, 64)*x**3
      + w*(-R(15, 16) + R(91, 16)*x + R(85, 16)*x**2 + R(117, 64)*x**3 + R(27, 256)*x**4)),
     -R(5, 4) - R(15, 4)*x - R(65, 16)*x**2 + w*(-R(15, 4) + R(13, 2)*x + R(69, 16)*x**2 + R(9, 16)*x**3),
     R(35, 2) + R(9, 4)*x - w*(11 + R(41, 4)*x + R(15, 8)*x**2),
     5 - w*(17 + 7*x),
     -5*w]

E = Fr(1, 102400)
H = Fr(1, 10**6)
W0 = Fr(1024, 10000)


def maj(poly, vals):
    """sum |c| * prod vals^exp over the monomials of poly in the variables of vals (exact)."""
    gens = list(vals.keys())
    P = sp.Poly(sp.expand(poly), *gens)
    tot = Fr(0)
    for mon, c in P.terms():
        c = Fr(int(sp.numer(c)), int(sp.denom(c)))
        term = abs(c)
        for g, ex in zip(gens, mon):
            term *= Fr(vals[g]) ** ex
        tot += term
    return tot


def M(poly, Rv, Xv, Wv=W0, Hv=H):
    return maj(poly, {i: Rv, x: Xv, w: Wv, h: Hv, e: E})


def f(q, n=8):
    return float(q)


out = []
def rep(label, val, claim, kind='<='):
    ok = (val <= claim) if kind == '<=' else (val >= claim)
    out.append((label, float(val), claim, kind, ok))
    print(f"{'OK ' if ok else 'BAD'} {label}: {float(val):.8g} {kind} {claim}")


# ---------------- lem:tr-small ----------------
print('--- lem:tr-small')
# F1(2+y)/y positive terms at y = 3/20, varpi = 0.1024
Y = Fr(3, 20)
pos = 10*Y + 5*Y**2 + W0**2*(3 + 2*Y + 17*Y**2 + 8*Y**3)
rep('positive terms of F1(2+y)/y', pos, 1.652)
G = sp.expand(((F2 + h*F3).subs(i, 2 + y).subs(x, w*y)) / y)
G = sp.cancel(G)
rep('majorant of (F2+hF3)(2+y)/y', maj(G, {y: Y, w: W0, h: H}), 15.8)
# at a
rep('A0bar(0.01536,0.1024)', maj(A[0], {x: Fr(1536, 100000), w: W0}), 4.832)
rep('1e-6 F2bar(2.512,0.01536)+1e-12 F3bar(2.512)',
    H*M(F2, Fr(2512, 1000), Fr(1536, 100000)) + H*H*M(F3, Fr(2512, 1000), 0), 0.0009)
# at 3 - y/2 : |F1(3-y/2)| <= 8 varpi + 13.89 y  for y <= 3/20, varpi <= 0.1024
F13 = sp.expand(F1.subs(i, 3 - y/2).subs(x, w*y))
P13 = sp.Poly(F13, y, w)
rest = 0
for (ey, ew), c in P13.terms():
    if (ey, ew) == (0, 1):
        assert c == -8
        continue
    assert ey >= 1
    rest += abs(Fr(int(sp.numer(c)), int(sp.denom(c)))) * Y**(ey - 1) * W0**ew
rep('(|F1(3-y/2)| - 8 varpi)/y majorant', rest, 13.89)
rep('1e-6 F2bar(3,0.01536)+1e-12 F3bar(3)', H*M(F2, 3, Fr(1536, 100000)) + H*H*M(F3, 3, 0), 0.0016)
# near 2: majorant of d_iota F(2+t', x, varpi, h) in t' <= 3.1e-6, x <= 0.01536
Fi2 = sp.expand(Fi.subs(i, 2 + t))
rep('|d_iota F| on [2,2+3.1e-6]', maj(Fi2, {t: Fr(31, 10**7), x: Fr(1536, 100000), w: W0, h: H}), 15.64)
F2pt = 9 + Fr(1536, 100000) + 3*W0 + 2*W0*Fr(1536, 100000) + 3*H + 3*W0*H
rep('|F(2)|/x', F2pt, 9.326)
kap = 15
val = Fr(27952, 10000)*kap*(kap - Fr(31, 10)) - Fr(9326, 1000)*kap - Fr(4849, 100)
print('  2.7952k(k-3.1) - 9.326k - 48.49 at k=15:', float(val))

# ---------------- lem:tr-large (a) ----------------
print('--- lem:tr-large (a)')
rep('gBbar(1/2)', maj(gB, {x: Fr(1, 2), w: W0, h: H}), 30.14)
rep('F_iota bar(11/4,1/2)/2', M(Fi, Fr(11, 4), Fr(1, 2))/2, 222.7)
rows = [(0, Fr(1, 2), 30.14, 385.8, 1.849e-4, 3.836e-3),
        (Fr(1, 2), 5, 159.8, 4038, 8.195e-3, 0.1311),
        (5, 20, 1560, 76270, 0.312, 1.313),
        (20, 40, 5741, 457900, 2.288, 5.255),
        (40, 55, 10620, 1.093e6, 5.808, 10.51),
        (55, 70, 16980, 2.141e6, 11.82, 14.45)]
for xa, xb, g_cl, fi_cl, up_cl, lo_cl in rows:
    xa, xb = Fr(xa), Fr(xb)
    gb = maj(gB, {x: xb, w: W0, h: H})
    fi = M(Fi, Fr(201, 100) + xb, xb)
    up = E*(xb*gb + fi/100)
    m = max(abs(xa - 2), abs(xb - 2))
    lo = (max(Fr(40392, 100000), Fr(26296875, 1000000)*xa) - m/100 - Fr(2, 10000))/100
    rep(f'  [{float(xa)},{float(xb)}] gBbar', gb, g_cl)
    rep(f'  [{float(xa)},{float(xb)}] Fibar', fi, fi_cl)
    rep(f'  [{float(xa)},{float(xb)}] upper', up, up_cl)
    rep(f'  [{float(xa)},{float(xb)}] lower', lo, lo_cl, '>=')
    print('     upper < lower:', up < lo)

# ---------------- lem:tr-large (b) ----------------
print('--- lem:tr-large (b)')
Xb = Fr(2048, 100000)
cl = [4.9526, 1.7264, 18.695, 6.7555, 0.512]
tot = Fr(0)
for j in range(5):
    v = maj(A[j], {x: Xb, w: W0})
    rep(f'Abar_{j}(0.02048,0.1024)', v, cl[j])
    tot += v*Fr(2, 5)**j
tot += H*M(F2, Fr(29155, 10000), Xb) + H*H*M(F3, Fr(29155, 10000), 0)
rep('|F| on |iota-a|=2/5', tot, 9.081)

# ---------------- lem:tr-large (d) ----------------
print('--- lem:tr-large (d)')
Fd = sp.Poly(sp.expand(F.subs({w: sp.Rational(1024, 10000), h: sp.Rational(1, 10**6)})), i, x)
# majorant: abs coefficients of F in (iota, x, varpi, h); collect by power of x at |iota|=51
P = sp.Poly(sp.expand(F), i, x, w, h)
c = [Fr(0)]*3
for (ei, ex, ew, eh), co in P.terms():
    co = Fr(int(sp.numer(co)), int(sp.denom(co)))
    c[ex] += abs(co)*Fr(51)**ei*W0**ew*H**eh
rep('c0', c[0], 4646946)
rep('c1', c[1], 141543)
rep('c2', c[2], 882.57)
rep('e(c0/4900 + c1/70 + c2)', E*(c[0]/4900 + c[1]/70 + c[2]), 0.0377)

# ---------------- lem:tr-slopes (a) ----------------
print('--- lem:tr-slopes (a)')
ivs = [(Fr(98, 100), 2), (2, 5), (5, 10), (10, 20), (20, 35), (35, Fr(4902, 100))]
Qc = [25.76, 52.56, 131.4, 262.7, 525.6, 919.9]
Ac = [0.04152, 0.1004, 0.2386, 0.8528, 2.878, 5.997]
Bc = [0.02129, 0.06983, 0.231, 0.9253, 3.46, 8.242]
qc = [0.9975, 0.9967, 0.9964, 0.9932, 0.988, 0.9846]
for (xa, xb), qq, aa, bb, qcl in zip(ivs, Qc, Ac, Bc, qc):
    xa, xb = Fr(xa), Fr(xb)
    m = max(abs(xa - 2), abs(xb - 2))
    Qlo = Fr(26296875, 1000000)*xa - m/100 - Fr(2, 10000)
    Aup = (1 + xb + Fr(3, 100))/100 + E*M(Fx, Fr(201, 100) + xb, xb) + H*M(Fw, Fr(201, 100) + xb, xb)/xa
    Bup = (m + Fr(4, 100))/100 + E*M(Fi, Fr(201, 100) + xb, xb)
    rep(f'  [{float(xa)},{float(xb)}] Q lower', Qlo, qq, '>=')
    rep(f'  [{float(xa)},{float(xb)}] A', Aup, aa)
    rep(f'  [{float(xa)},{float(xb)}] B', Bup, bb)
    qv = (Fr(qq) - Fr(aa))/(Fr(qq) + Fr(bb))
    rep(f'  [{float(xa)},{float(xb)}] quotient', qv, qcl, '>=')

bad = [o for o in out if not o[4]]
print('\nBAD lines:', len(bad))
for b in bad:
    print('  ', b)
