#!/usr/bin/env python3
"""RR20 check 3: prop:np-10-52 (i) identities and theta bounds, lem:s14-delta50, cor:s14-eps-ind-point numbers,
lem:s14-vector-distance (residues, nine squares, brute force over all l), lem:s14-scalar-zero, C values of
thm:t49-uniform and prop:t49-simple, p_(v) values. Exact rationals (sympy / fractions), mpmath 60 digits."""
from fractions import Fraction as F
from math import isqrt
import mpmath as mp
from sympy import symbols, sqrt, expand, simplify, Rational as Q, Poly, nsimplify
mp.mp.dps = 60

# ---- prop:np-10-52 (i): roots of Q_l(iota-1)
io, z, u = symbols('iota z u', positive=True)
l = u - 1; kap = l*(l + 2)
s_ = (io - 1)*(io - 2)
Ql = s_**2 - (2 + 2*kap + z)*s_ + kap*(kap + 1) + z*kap
w = sqrt(u**2 + z + z**2/4) - u
d1 = sqrt((2*u + 1)**2 + 2*z + 4*w)/2 - (2*u + 1)/2
d2 = sqrt((2*u - 1)**2 + 2*z - 4*w)/2 - (2*u - 1)/2
for r in [l + 3 + d1, -l - d1, l + 2 + d2, 1 - l - d2]:
    for U_, Z_ in [(2, F(4, 10**6)), (51, F(4, 10**6)), (7, F(1, 2))]:
        val = Ql.subs({u: U_, z: Q(Z_.numerator, Z_.denominator)}).subs(io, r.subs({u: U_, z: Q(Z_.numerator, Z_.denominator)}))
        assert abs(val.evalf(50)) < 1e-30, (r, U_, val.evalf(50))
print('(i) the four roots of Q_l(iota-1) verified at u=2,51,7 (z=4e-6,4e-6,1/2)')
# discriminant identity
kk = symbols('kappa')
print('(i) discriminant identity:', expand((2 + 2*kk + z)**2 - 4*kk*(kk + 1) - 4*z*kk - ((z + 2)**2 + 4*kk)) == 0,
      expand((z + 2)**2 + 4*kap - (4*u**2 + 4*z + z**2)) == 0)

def theta_check(U_, Z_):
    zz = mp.mpf(Z_.numerator) / Z_.denominator
    ww = mp.sqrt(U_**2 + zz + zz**2/4) - U_
    D1 = mp.sqrt((2*U_ + 1)**2 + 2*zz + 4*ww)/2 - mp.mpf(2*U_ + 1)/2
    D2 = mp.sqrt((2*U_ - 1)**2 + 2*zz - 4*ww)/2 - mp.mpf(2*U_ - 1)/2
    th1 = D1*2*U_*(2*U_ + 1)/(zz*(U_ + 1)) - 1
    th2 = D2*2*U_*(2*U_ - 1)/(zz*(U_ - 1)) - 1
    ok1 = -2*zz/(2*U_ + 1)**2 <= th1 <= zz/(4*(U_ + 1))
    ok2 = -zz/(4*(U_ - 1)) - zz/(2*(2*U_ - 1)**2) <= th2 <= 0
    return D1, D2, th1, th2, ok1 and ok2
bad = []
for U_ in list(range(2, 200)) + [1000, 10**5]:
    for Z_ in [F(4, 10**6), F(1, 1000), F(1, 10), F(1, 2)]:
        D1, D2, t1, t2, ok = theta_check(U_, Z_)
        if not (ok and 0 < D2 < D1 < mp.mpf(1)/4):
            bad.append((U_, Z_))
print('(i) eq:s14-theta bounds and 0<d2<d1<1/4 at u=2..199,1000,1e5, z in {4e-6,1e-3,0.1,0.5}: failures', bad)

# ---- (iii) numbers
print('(iii) f(50)/f(51) =', F(49, 50*99)/F(50, 51*101), '== 252399/247500:', F(49, 50*99)/F(50, 51*101) == F(252399, 247500),
      '> 1.0197:', F(252399, 247500) > F(10197, 10000))
zz = F(4, 10**6)
print('(iii) z/(3+z/3) =', float(zz/(3 + zz/3)), '> 1e-6:', zz/(3 + zz/3) > F(1, 10**6))
print('(iii) 1.0197*(1 - z/4 - z/18) > 1:', F(10197, 10000)*(1 - zz/4 - zz/18) > 1)
print('(iii) 50z/(2*51*101) == 2e-4/10302:', 50*zz/(2*51*101) == F(2, 10**4)/10302)

# ---- lem:s14-delta50
A = zz + zz**2/4
print('A =', A, '== 4.000004e-6:', A == F(4000004, 10**12))
zm = mp.mpf(4)/10**6
Am = zm + zm**2/4
wm = mp.sqrt(2601 + Am) - 51
Bm = 2*zm - 4*wm
dm = (mp.sqrt(101**2 + Bm) - 101)/2
print('w =', mp.nstr(wm, 25), ' B =', mp.nstr(Bm, 25))
print('delta50 =', mp.nstr(dm, 25))
print('  w bracket (3.921572547511889e-8, ...890e-8):', mp.mpf('3.921572547511889e-8') < wm < mp.mpf('3.921572547511890e-8'))
print('  B bracket (7.843137098099524e-6, ...525e-6):', mp.mpf('7.843137098099524e-6') < Bm < mp.mpf('7.843137098099525e-6'))
print('  delta50 in (1.941370568463e-8, 1.941370568464e-8):', mp.mpf('1.941370568463e-8') < dm < mp.mpf('1.941370568464e-8'))
print('  delta50 in (1.94137056846335e-8, 1.94137056846336e-8):', mp.mpf('1.94137056846335e-8') < dm < mp.mpf('1.94137056846336e-8'))
print('  A/102 =', mp.nstr(Am/102, 16), ' A^2/(8*51^3) =', mp.nstr(Am**2/(8*51**3), 5), ' B/101 =', mp.nstr(Bm/101, 8),
      ' B^2/(4*101^3) =', mp.nstr(Bm**2/(4*101**3), 5))
print('  2e-4/10302 =', mp.nstr(mp.mpf(2)/10**4/10302, 15), ' < 1.9413707e-8:', F(2, 10**4)/10302 < F(19413707, 10**15))
print('  102(A-z) == 25.5 z^2:', 102*(A - zz) == F(51, 2)*zz**2, '  25.5z^2 > zA/102:', F(51, 2)*zz**2 > zz*A/102)
print('  w > z/102:', wm > zm/102, '  delta50 < B/404:', dm < Bm/404)
# delta50 is d2 at u=51
print('  d2(u=51) from theta_check equals delta50:', mp.almosteq(theta_check(51, zz)[1], dm, 1e-50))

# ---- cor:s14-eps-ind-point numbers
D1, D2, _, _, _ = theta_check(2, zz)
print('cor: u=2: d2 =', mp.nstr(D2, 10), '> 3.3e-7:', D2 > mp.mpf('3.3e-7'), ';  d1 =', mp.nstr(D1, 10), '> 5.9e-7:',
      D1 > mp.mpf('5.9e-7'))
print('cor: z(1-z/4-z/18)/12 > 3.3e-7:', zz*(1 - zz/4 - zz/18)/12 > F(33, 10**8),
      ' 3z(1-2z/25)/20 > 5.9e-7:', 3*zz*(1 - 2*zz/25)/20 > F(59, 10**8))
print('cor: z/(3+z/3) > 1.33e-6:', zz/(3 + zz/3) > F(133, 10**8))
print('rem eps-ind-scope: 13*delta50/40 =', mp.nstr(13*dm/40, 8))

# ---- lem:s14-vector-distance
G = 250002000000
print('vector: 499999^2 =', 499999**2, ' Gamma check (h^-1(3)+...):', (499999**2 + 3*10**6 - 1) == G)
# roots formula: -h^-1 p(iota) = iota^2 + 999998 iota - kappa - 3e6 with kappa=(l+1)^2-1
print('vector: at l=1 sqrt(G+4) =', isqrt(G + 4), isqrt(G + 4)**2 == G + 4, ' iota_v =', isqrt(G + 4) - 499999)
# X_k identity
print('vector: (n+499999)^2 - G == X_{n-1}:', all((n + 499999)**2 - G == (n - 1)**2 + 10**6*(n - 3) for n in range(3, 52)))
# residue analysis: for k in 2..50, f=+-1, which X_k+f are squares; which survive mod 8 and mod 25
surv = []
for k in range(2, 51):
    X = k*k + 10**6*(k - 2)
    for f in (1, -1):
        y = X + f
        r = isqrt(y)
        if r*r == y:
            print('  SQUARE found! k,f', k, f)
        ok8 = (y % 8) in (0, 1, 4)
        ok25 = any((t*t - y) % 25 == 0 for t in range(25))
        if ok8 and ok25:
            surv.append((k, f, y, r, r + 1))
print('vector: survivors of mod 8 and mod 25 sieves:', [(k, f) for k, f, *_ in surv])
for k, f, y, r, r1 in surv:
    print('   k=%d f=%+d X+f=%d  %d^2=%d < . < %d^2=%d' % (k, f, y, r, r*r, r1, r1*r1))
# also mod 4 claim: (l+1)^2 - X_k never = +-2
# brute force over all l with iota_v <= 51
lmax = 0
mind = None
for L in range(1, 8000):
    iv = mp.sqrt(G + (L + 1)**2) - 499999
    if iv > 51:
        break
    lmax = L
    n = int(mp.nint(iv))
    dd = abs(iv - n)
    if dd != 0 and (mind is None or dd < mind[0]):
        mind = (dd, L, n)
print('vector: l with iota_v<=51: 1..%d; min nonzero dist = %s at l=%d (n=%d); 3/1000100 = %s' %
      (lmax, mp.nstr(mind[0], 12), mind[1], mind[2], mp.nstr(mp.mpf(3)/1000100, 12)))
print('   >= 3/1000100:', mind[0] >= mp.mpf(3)/1000100, '  3/1000100 > 2.9997e-6:', F(3, 1000100) > F(29997, 10**10))
# integer roots: iota_v integer when (l+1)^2 = X_k
ints = [L for L in range(1, lmax + 1) if isqrt(G + (L + 1)**2)**2 == G + (L + 1)**2]
print('   l with integer iota_v:', ints[:20], '... count', len(ints))

# ---- lem:s14-scalar-zero, thm:t49-uniform C values, prop:t49-simple C values
ee = F(1, 102400)
def C(i, h, e=ee):
    return (5*e - 2)*i + 5*e + 4 + 3*h*(1 + 2*i - i*i) + h*h*i*(3 + 2*i - i*i) + e*h*i*(i + 1)
hv = F(1, 10**6)
dC = F(294, 10**8)
print('scalar-zero: C(2+deltaC) =', float(C(2 + dC, hv)), '>0;  C(5/2) =', float(C(F(5, 2), hv)), '<0')
print('   C0(2+dC) = 15e-(2-5e)dC =', float(15*ee - (2 - 5*ee)*dC), ' 15e =', float(15*ee))
# for all h in (0,1e-6]: C(2+dC) and C(5/2) signs (polynomial in h, check endpoints and monotone pieces)
hs = [F(k, 10**8) for k in range(0, 101)]
print('   signs hold on h-grid [0,1e-6]:', all(C(2 + dC, t) > 0 and C(F(5, 2), t) < 0 for t in hs[1:]))
# t49-uniform C(1),C(3),C(4),C(5)
e_, h_ = symbols('e h')
Cs = lambda i: (5*e_ - 2)*i + 5*e_ + 4 + 3*h_*(1 + 2*i - i*i) + h_**2*i*(3 + 2*i - i*i) + e_*h_*i*(i + 1)
print('t49: C(1) text:', expand(Cs(1) - (2 + 10*e_ + 6*h_ + 2*e_*h_ + 4*h_**2)) == 0,
      ' C(3):', expand(Cs(3) - (-2 + 20*e_ - 6*h_ + 12*e_*h_)) == 0,
      ' C(4):', expand(Cs(4) - (-4 + 25*e_ - 21*h_ + 20*e_*h_ - 20*h_**2)) == 0,
      ' C(5):', expand(Cs(5) - (-6 + 30*e_ - 42*h_ + 30*e_*h_ - 60*h_**2)) == 0)
for X, claim in [(-3*10**6, '> 5.9e6'), (-15*10**5, '< -3.7e5'), (-10**6, '< -39'), (-100, '> 0')]:
    print('t49-simple: C(%d) = %s  (claim %s)' % (X, float(C(F(X), hv)), claim))
# p_(v) brackets
l_, h2 = symbols('l h2')
kp = l_*(l_ + 2)
pv = lambda y: h2*(kp + 2*y - y**2) + 3 - y
print('t49: p_v(l+3), p_v(l+4), p_v(1-l), p_v(2-l):',
      [expand(pv(y)) for y in (l_ + 3, l_ + 4, 1 - l_, 2 - l_)])
# prop:t49-vector numbers
print('t49-vector: 1/1001992 =', 1/1001992, '> 1e-6 - 2e-9:', F(1, 1001992) > F(1, 10**6) - F(2, 10**9),
      ' 1003*997 =', 1003*997)
gap = lambda L: F(2*L + 3, (L + 4)*(L - 2)*(L + 5)*(L - 1))
print('   gap(1000) =', float(gap(1000)), '< 2e-9:', gap(1000) < F(2, 10**9), ' decreasing:', all(gap(L + 1) < gap(L) for L in range(1000, 3000)))
best = None
for n in range(4, 51):
    T = (n - 3)*10**6 + n*n - 2*n
    L = 1
    # least l with l(l+2) > T
    L = isqrt(T + 1) - 1
    while L*(L + 2) <= T:
        L += 1
    while L > 2 and (L - 1)*(L + 1) > T:
        L -= 1
    hvn = F(n - 3, L*(L + 2) - n*n + 2*n)
    assert hvn < F(1, 10**6)
    if best is None or hvn > best[0]:
        best = (hvn, n, L)
print('   largest h^v below 1e-6: n=%d l=%d h=%s = %.10e  > 9.99984e-7: %s' % (best[1], best[2], best[0], float(best[0]),
      best[0] > F(999984, 10**12)))
