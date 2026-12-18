#!/usr/bin/env python3
"""RR20 check 4: sec:s14-exceptional. eq:t49-coeffs, eq:t49-shift, lem:t49-shifted bounds, eq:t49-disc against
the table, Descartes signs and brackets, eq:t49-res against the table, the cubic table, cor:t49-right,
prop:t49-six. Exact (sympy over ZZ/QQ, Python integers); mpmath only for orientation (root values)."""
import re, os
from fractions import Fraction as F
from sympy import (symbols, Matrix, Rational as Q, expand, Poly, discriminant, resultant, sqrt, nroots, factor)
import mpmath as mp
mp.mp.dps = 50
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'

io, kap, h, e, v, K, s, w, y = symbols('iota kappa h e v K s w y')

def hN(io, kap, h, e, v):
    return Matrix([
        [h*(kap - io**2 + 2*io) - 2*v*(io - 2), 2*(io - 2), 2*kap],
        [2*e*(io + 1), h*(kap + 3 - io**2 + 2*io) + 2*e*v*(io + 1) - 4*v*(io - 2), -2*kap*(h + v)],
        [-2*e, -2*(e*v + h), h*(kap - 1 - io**2 + 2*io) - 2*v*(io - 3)]])

Pe = expand(hN(io, kap, h, e, Q(1, 2)).det())        # P(iota; kappa, h) with e free, v = 1/2
E = Q(1, 102400)
P = expand(Pe.subs(e, E))
# ---- eq:t49-coeffs
a = {}
a[6] = -h**3
a[5] = 6*h**3 - Q(409599, 102400)*h**2
a[4] = (3*kap - 10)*h**3 + Q(2559997, 102400)*h**2 - Q(255997, 51200)*h
a[3] = -12*kap*h**3 + (Q(409599, 51200)*kap - Q(5017599, 102400))*h**2 + Q(3379181, 102400)*h - Q(40959, 20480)
a[2] = ((-3*kap**2 + 12*kap + 11)*h**3 - (Q(819199, 25600)*kap - Q(2150403, 102400))*h**2
        + (Q(511991, 102400)*kap - Q(3635197, 51200))*h + Q(71679, 5120))
a[1] = ((6*kap**2 - 6)*h**3 - (Q(409599, 102400)*kap**2 - Q(3379199, 102400)*kap - Q(1075199, 51200))*h**2
        - (Q(430077, 20480)*kap - Q(4608021, 102400))*h - Q(3, 102400)*kap - Q(655359, 20480))
a[0] = ((kap**3 - 2*kap**2 - 3*kap)*h**3 + (Q(716799, 102400)*kap**2 + Q(102399, 102400)*kap - 6)*h**2
        + (Q(3, 102400)*kap**2 + Q(2252797, 102400)*kap + Q(102399, 10240))*h + Q(3, 51200)*kap + Q(245763, 10240))
PP = Poly(P, io)
okc = {j: expand(PP.coeff_monomial(io**j) - a[j]) == 0 for j in range(7)}
print('eq:t49-coeffs:', okc)
for j in range(7):
    if not okc[j]:
        print('   a_%d diff:' % j, expand(PP.coeff_monomial(io**j) - a[j]))

# ---- eq:t49-shift (identity in K, s, h, e)
q3 = -2*(1 + h*s)*(1 - 2*h + 2*h*s)*(1 - e - 4*h + 2*h*s)
q2 = (14 - 6*s + e*(12*s - 14) - h*(25*s**2 - 78*s + 49) + 3*e*h*(9*s**2 - 14*s + 1) - 2*h**2*(16*s**3 - 59*s**2 + 57*s - 11)
      + 2*e*h**2*(4*s**3 - 7*s**2 + s + 1) - 4*h**3*(3*s**4 - 12*s**3 + 12*s**2 - 2))
q1 = (-2*(s - 2)*(3*s - 8) + 5*e*(3*s**2 - 8*s + 1) - h*(20*s**3 - 99*s**2 + 142*s - 45) + 3*e*h*(s - 1)*(8*s**2 - 11*s - 7)
      - h**2*(20*s**4 - 100*s**3 + 147*s**2 - 42*s - 21) + e*h**2*(s - 1)*(5*s**3 - 7*s**2 - 4*s + 2)
      - 2*h**3*(s - 1)*(3*s**4 - 12*s**3 + 8*s**2 + 8*s - 3))
q0 = (-2*(s - 3)*(s - 2)**2 + 5*e*(s - 3)*(s - 2)*(s + 1) - h*(s - 2)*(5*s**3 - 23*s**2 + 25*s + 5)
      + e*h*(s - 2)*(s + 1)*(2*s - 1)*(3*s - 5) - h**2*(s - 2)*(4*s**4 - 17*s**3 + 15*s**2 + 9*s - 3)
      + e*h**2*s*(s - 2)*(s - 1)**2*(s + 1) - h**3*s*(s - 3)*(s - 2)*(s - 1)**2*(s + 1))
for sg in (1, -1):
    lhs = expand(Pe.subs(kap, K**2).subs(io, sg*K + s))
    rhs = expand(sg*K**3*q3 + K**2*q2 + sg*K*q1 + q0)
    print('eq:t49-shift sign %+d:' % sg, expand(lhs - rhs) == 0)

# ---- lem:t49-shifted bounds on [7/5, 43/10]
def supabs(p, lo, hi, N=4000):
    f = lambda t: abs(p.subs(s, t)) if not isinstance(p, (int, F)) else abs(p)
    pts = [lo + (hi - lo)*F(i, N) for i in range(N + 1)]
    pp = Poly(p, s)
    return max(abs(sum(F(int(c.p), int(c.q))*t**m[0] for m, c in zip(pp.monoms(), pp.coeffs()))) for t in pts)
lo, hi = F(7, 5), F(43, 10)
free = [14 - 6*s, -2*(s - 2)*(3*s - 8), -2*(s - 3)*(s - 2)**2]
eord = [12*s - 14, 5*(3*s**2 - 8*s + 1), 5*(s - 3)*(s - 2)*(s + 1)]
hord = [25*s**2 - 78*s + 49, 20*s**3 - 99*s**2 + 142*s - 45, (s - 2)*(5*s**3 - 23*s**2 + 25*s + 5)]
print('free parts sup (11.8, 22.54, 13.754):', [float(supabs(expand(p), lo, hi)) for p in free])
print('e-parts sup (37.6, 110.4, 79.3):', [float(supabs(expand(p), lo, hi)) for p in eord])
print('h-parts sup (175.9, 325.3, 195):', [float(supabs(expand(p), lo, hi)) for p in hord])
hv = Q(1, 10**6)
# rigorous-ish: evaluate the full q's at e=E (e < 0.98e-5), h in {0, 1e-6} on a fine grid (orientation)
for nm, q in [('q2', q2), ('q1', q1), ('q0', q0)]:
    m = max(float(supabs(expand(q.subs({e: E, h: hh})), lo, hi, 2000)) for hh in (0, hv))
    print('  sup|%s| on grid (h=0,1e-6):' % nm, m)
m3 = min(abs(float(expand(q3.subs({e: E, h: hh})).subs(s, t))) for hh in (hv, Q(1, 10**9)) for t in
         [lo + (hi - lo)*F(i, 2000) for i in range(2001)])
print('  min|q3| on grid:', m3, ' 2(1-e-6h/5)=', float(2*(1 - E - Q(6, 5)*hv)))
# other terms: moduli of eh, h^2, h^3 factors
oth = [27*s**2 - 42*s + 3, 2*(16*s**3 - 59*s**2 + 57*s - 11), 2*(4*s**3 - 7*s**2 + s + 1), 4*(3*s**4 - 12*s**3 + 12*s**2 - 2),
       3*(s - 1)*(8*s**2 - 11*s - 7), 20*s**4 - 100*s**3 + 147*s**2 - 42*s - 21, (s - 1)*(5*s**3 - 7*s**2 - 4*s + 2),
       2*(s - 1)*(3*s**4 - 12*s**3 + 8*s**2 + 8*s - 3), (s - 2)*(s + 1)*(2*s - 1)*(3*s - 5),
       (s - 2)*(4*s**4 - 17*s**3 + 15*s**2 + 9*s - 3), s*(s - 2)*(s - 1)**2*(s + 1), s*(s - 3)*(s - 2)*(s - 1)**2*(s + 1)]
print('  other factor sups (claim <= 2000):', [round(float(supabs(expand(p), lo, hi, 1000)), 1) for p in oth])
print('  e < 0.98e-5:', E < Q(98, 10**7))
b2 = 11.8 + 37.6*float(E) + 175.9e-6 + 1e-11*2000*4
b1 = 22.54 + 110.4*float(E) + 325.3e-6 + 1e-11*2000*4
b0 = 13.754 + 79.3*float(E) + 195e-6 + 1e-11*2000*4
print('  assembled bounds q2,q1,q0:', b2, b1, b0, ' (claims 11.8006, 22.5415, 13.755)')
g = lambda Kv: 1.9999*Kv**3 - 11.8006*Kv**2 - 22.5415*Kv - 13.755
print('  g(7.6) =', g(7.6), "  g'(7.6) =", 5.9997*7.6**2 - 23.6012*7.6 - 22.5415)
print('  K at l=6,7:', 48**0.5, 63**0.5)
# (a) small l: 4Q5 and the h-perturbation sum
P0 = expand(Pe.subs(h, 0))
Q5x4 = -2*(io - 2)*(io - 3) + 5*e*(io - 3)*(io + 1) - 3*e*kap
print('  P(y;kappa,0) == 4(y-2)Q5:', expand(P0 - (io - 2)*Q5x4) == 0)
print('  (2-14e)(17/10)^2(7/10) =', float((2 - 14*E)*Q(289, 100)*Q(7, 10)), ' 5*47/17 =', 5*47/17)
tot = 0
for j in range(7):
    d = Poly(expand(a[j] - a[j].subs(h, 0)), h, kap)
    tj = sum(abs(c)*Q(1, 10**6)**m[0]*48**m[1] for m, c in zip(d.monoms(), d.coeffs()))
    tot += tj*Q(113, 10)**j
print('  sum_j |a_j(48,h)-a_j(48,0)| (11.3)^j at h=1e-6 =', float(tot), ' (claim < 0.19)')

# ---- the integer sextic and its discriminant
Pi = expand(64*10**18*P.subs(h, hv))
Pint = Poly(Pi, io)
print('64e18 P integral:', all(c.is_integer for c in Poly(Pi, io, kap).coeffs()))
# parse table
txt = open(TAB, encoding='utf-8').read().split('\n')
def grab(prefix_re, start, stop):
    out = {}
    cur = None
    for ln in txt[start - 1:stop]:
        m = re.match(prefix_re, ln.strip())
        if m:
            cur = m.group(1)
            out[cur] = m.group(2)
        elif cur and ln.strip() and re.match(r'^[0-9 ]+$', ln.strip()):
            out[cur] += ln.strip()
        else:
            cur = None if not ln.strip().startswith(tuple('0123456789')) else cur
    return {k: int(v.replace(' ', '').replace('−', '-')) for k, v in out.items()}
Dtab = grab(r'^𝔡_(\d) = ([−0-9 ]+)$', 2269, 2286)
print('parsed D coefficients:', sorted(Dtab))
import time
t0 = time.time()
disc = discriminant(Pint, io)
print('discriminant computed in %.1fs' % (time.time() - t0))
dP = Poly(disc, kap)
print('disc = 144*D (table):', all(dP.coeff_monomial(kap**j) == 144*Dtab[str(j)] for j in range(10)), ' deg', dP.degree())
Dp = Poly(sum(Dtab[str(j)]*kap**j for j in range(10)), kap)
print('signs kappa^9..kappa^0:', ''.join('+' if Dtab[str(j)] > 0 else '-' for j in range(9, -1, -1)))
for n in (18656, 214373184, 2354423533873, 24600231683951):
    A_, B_ = Dp.eval(n), Dp.eval(n + 1)
    print('  D(%d) = %s  D(n+1) = %s  opposite: %s' % (n, mp.nstr(mp.mpf(int(A_)), 5), mp.nstr(mp.mpf(int(B_)), 5), A_*B_ < 0))
rts = Poly(Dp, kap).nroots(n=30, maxsteps=200)
print('  roots of D (orientation):', [mp.nstr(r, 15) for r in rts])
# check l(l+2) adjacent to each positive root
for r in rts:
    if r.is_real and r > 0:
        import math
        L = int(math.isqrt(int(r) + 1)) - 1
        print('    root %.5f lies between l(l+2)=%d and %d' % (float(r), L*(L + 2), (L + 1)*(L + 3)))

# ---- resultant
kk = symbols('k')
Pk = expand(Pi.subs(io, kk + w))
phi = [Poly(Pk, w).coeff_monomial(w**j) for j in range(7)]
Ak = expand(phi[0] - phi[2]*s + phi[4]*s**2 - phi[6]*s**3)
Bk = expand(phi[1] - phi[3]*s + phi[5]*s**2)
print('lead A_k =', Poly(Ak, s).LC(), '  phi5 =', expand(phi[5]))
# identity P(k+iy) = A(y^2) + i y B(y^2)
from sympy import I
yy = symbols('yy', real=True)
print('P(k+iy) = A(y^2) + iyB(y^2):', expand(Pi.subs(io, kk + I*yy) - (Ak.subs(s, yy**2) + I*yy*Bk.subs(s, yy**2))) == 0)
t0 = time.time()
R = expand(resultant(Ak, Bk, s))
print('resultant computed in %.1fs' % (time.time() - t0))
Stab = {}
for ln in txt[2306:2358]:
    m = re.match(r'^s_\((\d+),(\d)\) = ([−0-9 ]+)$', ln.strip())
    if m:
        Stab[(int(m.group(1)), int(m.group(2)))] = int(m.group(3).replace(' ', '').replace('−', '-'))
print('parsed S coefficients:', len(Stab))
RP = Poly(R, kk, kap)
Rd = {m: c for m, c in zip(RP.monoms(), RP.coeffs())}
print('Res = 4*S (table, all coefficients, none missing):', set(Rd) == set(Stab) and all(Rd[m] == 4*Stab[m] for m in Stab))
if not (set(Rd) == set(Stab)):
    print('   keys only in computed:', sorted(set(Rd) - set(Stab)), ' only in table:', sorted(set(Stab) - set(Rd)))
S = sum(c*kk**i*kap**j for (i, j), c in Stab.items())
# cubic table rows
rows = []
for ln in txt[2365:2414]:
    if ln.startswith('| ') and ln[2].isdigit():
        p = [c.strip() for c in ln.strip('|').split('|')]
        rows.append(p)
bad = []
for p in rows:
    k_ = int(p[0]); lk = int(p[2])
    Sk = Poly(expand(S.subs(kk, k_)), kap)
    cs = Sk.all_coeffs()
    sig = ''.join('+' if c > 0 else '-' for c in cs)
    d3 = discriminant(Sk, kap)
    v1 = Sk.eval(lk*(lk + 2)); v2 = Sk.eval((lk + 1)*(lk + 3))
    reals = [r for r in Sk.nroots(n=20) if r.is_real]
    pos = [r for r in reals if r > 0]
    ok = (sig == p[1].replace('−', '-') and v1 > 0 and v2 < 0 and (('+' if d3 > 0 else '-') == p[5].replace('−', '-'))
          and len(pos) == 1 and abs(float(pos[0]) - float(p[6])) < 0.02)
    lead1 = mp.nstr(mp.mpf(int(v1)), 5); lead2 = mp.nstr(mp.mpf(int(v2)), 5)
    tab1 = p[3]; tab2 = p[4]
    if not ok:
        bad.append((k_, sig, p[1], d3 > 0, v1 > 0, v2 < 0, pos, p[6]))
    rows_print = (k_, lead1, tab1, lead2, tab2)
    if k_ in (3, 4, 18, 51):
        print('  row', rows_print)
print('cubic table rows checked:', len(rows), ' failures:', bad)
# leading digits of table values vs computed (sample all)
def lead(vv):
    m = mp.mpf(int(vv)); ex = int(mp.floor(mp.log10(abs(m)))); return float(m/mp.mpf(10)**ex), ex
mism = []
for p in rows:
    k_ = int(p[0]); lk = int(p[2]); Sk = Poly(expand(S.subs(kk, k_)), kap)
    for col, arg in ((3, lk*(lk + 2)), (4, (lk + 1)*(lk + 3))):
        mant, ex = lead(Sk.eval(arg))
        tm = re.match(r'([−\-]?[0-9.]+)…·10([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', p[col])
        sup = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
        tmant = float(tm.group(1).replace('−', '-')); tex = int(tm.group(2).translate(sup))
        if not (tex == ex and int(mant*1e4) == int(round(tmant*1e4)) or (tex == ex and abs(mant - tmant) < 1.5e-4)):
            mism.append((k_, col, mant, ex, p[col]))
print('leading digits of the S values, mismatches:', mism)

# ---- cor:t49-right
P51 = Poly(expand(Pi.subs(io, 51)), kap)
print('P(51;kappa) table:', P51.as_expr() == 64*kap**3 - 10733448686*kap**2 + 673357544904696250*kap - 14753258230942677244890000)
print("  derivative disc < 0:", 21466897372**2 < 4*192*673357544904696250)
print('  P(51;49002580) < 0 < P(51;49002581):', P51.eval(49002580) < 0 < P51.eval(49002581))
print('  8365*8367 =', 8365*8367, ' x0 =', 8365*8367/1e6)
x0 = F(69989955, 10**6)
print('  2+x-5155h-29h =', float(2 + x0 - F(5155 + 29, 10**6)), '  (3x+10)/4 - h(1994.17)/2 - 72h =',
      float((3*x0 + 10)/4 - F(199417, 100)/2/10**6 - F(72, 10**6)))
Pi0 = lambda X: F(9, 8)*X*X - F(10598081, 215424)*X - F(5719855, 71808)
print('  Pi0(x0) =', float(Pi0(x0)), '< 1990:', Pi0(x0) < 1990)

# ---- prop:t49-six
ef = F(1, 102400)
import decimal
for L in range(130, 136):
    kv = L*(L + 2)
    hm = (mp.sqrt(96 - mp.mpf(3)/500 + 24*mp.mpf(1)/102400*kv) - 10)/kv
    hp = (mp.sqrt(96 + mp.mpf(1)/1000 + 24*mp.mpf(1)/102400*kv) - 10)/kv
    D = lambda hh: hh*hh*kv*kv + 20*hh*kv + 4 - 24*ef*kv
    print('  l=%d  (h-,h+) = (%s, %s)   Delta(h1)=%.5f  Delta(1e-6)=%.5f' % (L, mp.nstr(hm, 6), mp.nstr(hp, 6),
          float(D(F(5, 10**11))), float(D(F(1, 10**6)))))
print('  24e = 3/12800:', 24*ef == F(3, 12800), '  Delta_130(1e-6) =', float((lambda hh, kv: hh*hh*kv*kv + 20*hh*kv + 4 - 24*ef*kv)(F(1, 10**6), 130*132)))
# R_j = eps0 R_j^e + R_j^0 and the bounds on J = [21/10, 59/20], x <= 0.0185
import pickle
d = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sextic.pkl'), 'rb'))
eps0, x = symbols('epsilon0 x')
R1e = Poly(d['R1'], eps0).coeff_monomial(eps0); R10 = Poly(d['R1'], eps0).coeff_monomial(1)
print('  R1 linear in eps0:', Poly(d['R1'], eps0).degree() == 1, Poly(d['R2'], eps0).degree() == 1, Poly(d['R3'], eps0).degree() == 1)
iota = symbols('iota')
print('  R1e text:', expand(R1e - (5*(iota - 2)*(iota - 3)*(iota + 1) - x*(9*iota**2 - 15*iota + 3) + x**2*(iota - 1))) == 0)
print('  R10 text:', expand(R10 - ((iota - 2)*(-5*iota**3 + 23*iota**2 - 25*iota - 5) + x*(8*iota**3 - 32*iota**2 + 33*iota + 1)
                                  - x**2*(3*iota**2 - 6*iota + 2))) == 0)
R3e = Poly(d['R3'], eps0).coeff_monomial(eps0); R30 = Poly(d['R3'], eps0).coeff_monomial(1)
print('  R3e, R30 text:', expand(R3e - iota*(iota - 2)*(iota - 1)**2*(iota + 1)) == 0, expand(R30 - (3 - iota)*R3e) == 0)
R2e = Poly(d['R2'], eps0).coeff_monomial(eps0); R20 = Poly(d['R2'], eps0).coeff_monomial(1)
def termsum(p, I0, X0):
    pp = Poly(p, iota, x)
    return sum(abs(c)*I0**m[0]*X0**m[1] for m, c in zip(pp.monoms(), pp.coeffs()))
print('  term sums at iota=59/20, x=0.0185: R2e %.2f (<1070), R20 %.2f (<4310)' % (float(termsum(R2e, Q(59, 20), Q(185, 10000))),
      float(termsum(R20, Q(59, 20), Q(185, 10000)))))
grid = [Q(21, 10) + Q(17, 20)*Q(i, 400) for i in range(401)]
print('  max (i-2)(3-i)(i+1) on J:', max(float((t - 2)*(3 - t)*(t + 1)) for t in grid), ' max 9i^2-15i+3:', float(9*Q(59, 20)**2 - 15*Q(59, 20) + 3))
cub1 = [float(-5*t**3 + 23*t**2 - 25*t - 5) for t in grid]; cub2 = [float(8*t**3 - 32*t**2 + 33*t + 1) for t in grid]
print('  cubic1 range', min(cub1), max(cub1), ' cubic2 range', min(cub2), max(cub2))
xs = [Q(i, 10**4)*185/100 for i in range(0, 101)]
m1 = max(abs(float(R1e.subs({iota: t, x: X}))) for t in grid[::10] for X in xs[::10])
m0 = max(abs(float(R10.subs({iota: t, x: X}))) for t in grid[::10] for X in xs[::10])
print('  grid sup |R1e| %.4f (<5.1), |R10| %.4f (<7.1)' % (m1, m0))
EE = F(1, 102400); hh = F(1, 10**6)
print('  |hW| bound =', float(F(51, 10)*EE + F(71, 10)*hh + 1070*EE*hh + 4310*hh*hh + 43*EE*hh*hh + 38*hh**3), '< 5.7e-5')
print('  Q(21/10) >= 2(2/5)^2-0.3217/8 =', 2*0.16 - 0.3217/8, '; Q(59/20) >= 2(0.436)^2-0.3217/8 =', 2*0.436**2 - 0.3217/8)
print('  U(a) >= (2-0.0185)*0.001/32 =', (2 - 0.0185)*0.001/32, '; (1/10-0.0185)*(3/500)/8 =', (0.1 - 0.0185)*(3/500)/8)
