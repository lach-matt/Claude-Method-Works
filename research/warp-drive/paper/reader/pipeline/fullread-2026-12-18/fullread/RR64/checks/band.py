# RR64 check: sec:tb2 (resolvent bound on the band), recomputed from chapter 70 (lem:band-weight-z,
# prop:band-polynomial, lem:band-algebraic-constants, lem:band-sharp, lem:band-barrier, thm:band, prop:band-points).
# Polynomials: exact rationals. Algebraic constants: mpmath at 50 digits, compared with the printed outward roundings.
import re
from fractions import Fraction as F
from math import comb
import sympy as sp
import mpmath as mp
mp.mp.dps = 50
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(TAB, encoding='utf-8').read().split('\n')
z, v = sp.symbols('z v'); R = sp.Rational
problems = []
def report(ok, msg):
    if not ok: problems.append(msg); print('PROBLEM:', msg)
def pf(s):
    s = s.strip().replace('−', '-')
    if '/' in s: a, b = s.split('/'); return F(int(a), int(b))
    return F(s)
def coeffs(expr, var):
    P = sp.Poly(sp.expand(expr), var)
    return [F(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for c in reversed(P.all_coeffs())]
def bern(c, a, b):
    n = len(c) - 1; d = [F(0)]*(n + 1)
    for i, ci in enumerate(c):
        for j in range(i + 1): d[j] += ci*comb(i, j)*a**(i - j)*(b - a)**j
    return [sum(F(comb(k, j), comb(n, j))*d[j] for j in range(k + 1)) for k in range(n + 1)]
def floor3(x):
    # round down to three significant digits (x > 0)
    e = 0; X = x
    while X >= 1000: X /= 10; e += 1
    while X < 100: X *= 10; e -= 1
    m = X.numerator // X.denominator
    return F(m)*F(10)**e
rows = {}
for n in range(3109, 3112):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    rows[c[0]] = {'l1': int(c[1]), 'Psi': sp.sympify(c[2].replace('−', '-').replace('z³', 'z**3').replace('z²', 'z**2').replace('z⁴', 'z**4').replace(')z', ')*z')),
                  'w': F(c[3]), 'm': F(c[4]), 'M': F(c[5])}
for n in range(3115, 3118):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    rows[c[0]]['G'] = [pf(u) for u in re.sub(r'\(degree \d\)', '', c[1]).split(',')]
for k, r in rows.items():
    Th = z*r['Psi']; l = r['l1']; a = l*(l + 2) + R(3, 4); b = R(9, 4)
    Xi = (1 + z)**2*(1 - z)**3
    Vy = a*z + (b/4)*(1 - z)*(1 + 3*z)
    G = 2*Th*Vy - R(1, 2)*sp.diff(Xi, z, 2)*sp.diff(Th, z) - R(3, 2)*sp.diff(Xi, z)*sp.diff(Th, z, 2) - Xi*sp.diff(Th, z, 3)
    Gc = coeffs(G, z)
    report(Gc == r['G'], 'G_l1 %s: computed %s printed %s' % (k, Gc, r['G']))
    r['Gp'] = G; r['Th'] = Th
    # formulas of eq:band-weight-z for Xi_z, Xi_zz
    report(sp.expand(sp.diff(Xi, z) + (1 + z)*(1 - z)**2*(1 + 5*z)) == 0 and sp.expand(sp.diff(Xi, z, 2) - 4*(1 - z)*(5*z**2 + 2*z - 1)) == 0, 'Xi derivatives')
    # values
    T = lambda u: sp.Rational(Th.subs(z, u))
    vals = [T(1), -T(-1), T(R(7, 8)), -T(R(-7, 18))]
    r['vals'] = vals
for n in range(3124, 3127):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    r = rows[c[0]]
    pr = [pf(u) for u in c[1:5]]
    report(pr == [F(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in r['vals']], 'Theta values %s: %s' % (c[0], r['vals']))
    pinf = max(r['vals'][0], r['vals'][1]); pI = max(r['vals'][2], r['vals'][3])
    report(pf(c[5]) == F(int(sp.fraction(pinf)[0]), int(sp.fraction(pinf)[1])), 'p_inf %s' % c[0])
    fr, bd = c[6].split('<')
    report(pf(fr) == F(int(sp.fraction(pI)[0]), int(sp.fraction(pI)[1])) and F(bd.strip()) > F(int(sp.fraction(pI)[0]), int(sp.fraction(pI)[1])) and F(bd.strip()) - pf(fr) < F(1, 10**5), 'p_I %s' % c[0])
    r['pI'] = pf(fr); r['pinf'] = pf(c[5]); r['pIb'] = F(bd.strip())
# the polynomials of items 4-6 in v
lists = {}
for n in range(3146, 3152):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    lists[(c[0], c[1])] = (pf(c[2]), [pf(u) for u in c[3].split(',')])
items = {}
for k, r in rows.items():
    zz = 1 - 2*v**2; eta = (1 - v**2)*v**3
    w = sp.expand(eta*r['Gp'].subs(z, zz)); ph = sp.expand(4*eta*sp.diff(r['Th'], z).subs(z, zz))
    wn = 'w_%d' % r['l1']
    for nm, P in ((wn, w), ('φ′', ph)):
        fac, cl = lists[(k, nm)]
        Q = sum(sp.Rational(cc.numerator, cc.denominator)*v**(3 + 2*i) for i, cc in enumerate(cl))*sp.Rational(fac.numerator, fac.denominator)
        report(sp.expand(P - Q) == 0, 'item polynomial %s %s' % (k, nm))
    items[(k, 1)] = coeffs(r['Psi'], z); items[(k, 2)] = coeffs(sp.diff(r['Th'], z), z); items[(k, 3)] = coeffs(r['Gp'], z)
    items[(k, 4)] = coeffs(w - sp.Rational(r['w'].numerator, r['w'].denominator), v)
    items[(k, 5)] = coeffs(ph - sp.Rational(r['m'].numerator, r['m'].denominator), v)
    items[(k, 6)] = coeffs(sp.Rational(r['M'].numerator, r['M'].denominator) - ph, v)
    report(sp.expand(sp.diff(r['Th'], z) - (r['Psi'] + z*sp.diff(r['Psi'], z))) == 0, 'Theta_z')
    print(k, 'degrees', [len(items[(k, i)]) - 1 for i in range(1, 7)])
# Bernstein table
ent = {}
for n in range(3160, 3225):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    m = re.match(r'\[(.*?), (.*?)\](?:, b_(\d+)–b_(\d+))?', c[2])
    key = (c[0], int(c[1]), pf(m.group(1)), pf(m.group(2)))
    vals = [u.strip() for u in c[3].split(',')]
    lo = int(m.group(3)) if m.group(3) else 0
    ent.setdefault(key, {})
    for i, s in enumerate(vals): ent[key][lo + i] = s
cover = {}
nchk = 0
for key, d in ent.items():
    nm, it, a, b = key
    bk = bern(items[(nm, it)], a, b)
    report(sorted(d) == list(range(len(bk))), 'Bernstein count %s: %d printed, degree %d' % (key, len(d), len(bk) - 1))
    for kk, s in d.items():
        x = bk[kk]; p = pf(s)
        ok = x > 0 and p == floor3(x)
        report(ok, 'Bernstein %s b_%d: printed %s exact %.6g floor3 %s' % (key, kk, s, float(x), float(floor3(x)) if x > 0 else None))
        nchk += 1
    cover.setdefault((nm, it), []).append((a, b))
for k, iv in cover.items():
    iv.sort(); want = (F(-1), F(1)) if k[1] <= 3 else (F(1, 4), F(5, 6))
    report(iv[0][0] == want[0] and iv[-1][1] == want[1] and all(iv[i][1] == iv[i+1][0] for i in range(len(iv)-1)), 'cover %s %s' % (k, iv))
print('Bernstein values checked:', nchk, 'items:', len(cover))
# B-sharp of thm:band (a)-(c) and prop:band-points from these constants
Lam = mp.mpf('3.7436')
def Bsharp(sig, wI, m1, M1, pI, pinf):
    rho = mp.sqrt(M1**2 + 4*sig**2*pinf**2)
    return (rho + mp.sqrt(rho**2 + 2*pI**2*wI/m1))/(2*wI)
for k, s, claim in (('Ψ_5', mp.mpf(15)/4, '10.51'), ('Ψ_7', 6, '9.261'), ('Ψ_11', 14, '9.544'), ('Ψ_5', 3, '8.878'), ('Ψ_11', 6, '4.683')):
    r = rows[k]
    B = Bsharp(mp.mpf(s), mp.mpf(r['w'].numerator)/r['w'].denominator, mp.mpf(r['m'].numerator)/r['m'].denominator,
               mp.mpf(r['M'].numerator)/r['M'].denominator, mp.mpf(r['pI'].numerator)/r['pI'].denominator, mp.mpf(r['pinf'].numerator)/r['pinf'].denominator)
    print('B# %s at %s = %s (claim < %s)' % (k, s, mp.nstr(B, 8), claim)); report(B < mp.mpf(claim), 'B# %s' % k)
# ---------- algebraic rows
def eta_z(zz): return mp.mpf(2)**(-2.5)*(1 + zz)*(1 - zz)**1.5
def h(nu, zz): return eta_z(zz)*zz**2/mp.sqrt(1 + nu**2*zz**2)
def consts(nu, a, tau):
    A = 6*nu**4 + mp.mpf(17)/2*nu**3
    al = (a - A)/nu
    core = 2*nu**3*min(eta_z(tau), mp.mpf(1375)/7776)
    flank = 2*al*nu**2*min(h(nu, tau), h(nu, mp.mpf(7)/8))
    m1 = 15*nu/256*(1 + 49*nu**2/64)**(-1.5)
    M1 = mp.mpf('0.74362')*nu
    pI = (7*nu/8)/mp.sqrt(1 + (7*nu/8)**2); pinf = nu/mp.sqrt(1 + nu**2)
    return A, al, core, flank, m1, M1, pI, pinf
def dn(s, x): p = mp.mpf(pf(s).numerator)/pf(s).denominator; u = mp.mpf(10)**(-len(s.split('.')[1])) if '.' in s else 1; return p <= x and x - p < u
def upp(s, x): p = mp.mpf(pf(s).numerator)/pf(s).denominator; u = mp.mpf(10)**(-len(s.split('.')[1])) if '.' in s else 1; return p >= x and p - x < u
def M(x): return mp.mpf(x.numerator)/x.denominator
alg = {}
for n in range(3235, 3238):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    nu = pf(c[1]); sa, sb = [pf(u) for u in c[2].strip('[]').split(',')]
    astar = 4*sa**2 - 2*sa - F(4, 3)
    report(pf(c[3]) == astar, 'a_* %s' % c[0])
    Aex = 6*nu**4 + F(17, 2)*nu**3
    report(pf(c[4]) == Aex, 'A_nu %s: %s vs %s' % (c[0], c[4], Aex))
    A, al, core, flank, m1, M1, pI, pinf = consts(M(nu), M(astar), M(pf(c[7])))
    report(dn(c[5], al), 'alpha %s: %s vs %s' % (c[0], c[5], mp.nstr(al, 10)))
    t72 = F(7, 2)*nu**3
    report(upp(c[6], M(t72)) or pf(c[6]) == t72, '(7/2)nu^3 %s: %s vs %s' % (c[0], c[6], float(t72)))
    report(astar >= Aex + F(7, 2)*nu**4, 'a_* >= A + 7/2 nu^4 fails %s' % c[0])
    report(dn(c[8], core), 'core %s: %s vs %s' % (c[0], c[8], mp.nstr(core, 10)))
    report(dn(c[9], flank), 'flank %s: %s vs %s' % (c[0], c[9], mp.nstr(flank, 10)))
    alg[c[0]] = (nu, sa, sb, min(core, flank), m1, M1, pI, pinf)
for n in range(3241, 3244):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    nu, sa, sb, wI, m1, M1, pI, pinf = alg[c[0]]
    report(dn(c[1], wI), 'w_I %s: %s vs %s' % (c[0], c[1], mp.nstr(wI, 10)))
    report(dn(c[2], m1), "m' %s: %s vs %s" % (c[0], c[2], mp.nstr(m1, 10)))
    report(upp(c[3], M1), "M' %s: %s vs %s" % (c[0], c[3], mp.nstr(M1, 10)))
    report(upp(c[4], pI), 'p_I %s: %s vs %s' % (c[0], c[4], mp.nstr(pI, 10)))
    report(upp(c[5], pinf), 'p_inf %s: %s vs %s' % (c[0], c[5], mp.nstr(pinf, 10)))
    B = Bsharp(M(sb), M(pf(c[1])), M(pf(c[2])), M(pf(c[3])), M(pf(c[4])), M(pf(c[5])))
    report(upp(c[6], B), 'B# %s: %s vs %s' % (c[0], c[6], mp.nstr(B, 10)))
    print('row', c[0], 'B# =', mp.nstr(B, 8), 'printed', c[6])
# the barrier bounds of thm:band (a)-(c)
for s, kap, claim in ((3, 24, '4.531'), (mp.mpf(15)/4, 48, '9.107'), (6, 120, '4.100')):
    bb = Lam*s/(s**2 - mp.mpf(kap)/4 - mp.mpf(25)/48); print('barrier', s, mp.nstr(bb, 8), claim); report(bb < mp.mpf(claim), 'barrier claim %s' % claim)
# ---------- sampled frequencies
for n in range(3253, 3263):
    c = [u.strip() for u in L[n-1].strip('|').split('|')]
    sm, sp_ = [pf(u) for u in c[0].strip('[]').split(',')]
    l1 = int(c[1]); nu = pf(c[2]); tau = pf(c[3])
    a = F(l1*(l1 + 2)) + F(3, 4)
    Aex = 6*nu**4 + F(17, 2)*nu**3
    report(a >= Aex + F(7, 2)*nu**4, 'points %s: a < A + 7/2 nu^4' % c[0])
    report(F(2) <= nu <= F(12), 'nu range')
    A, al, core, flank, m1, M1, pI, pinf = consts(M(nu), M(a), M(tau))
    wI = min(core, flank)
    report(dn(c[4], al), 'points alpha %s: %s vs %s' % (c[0], c[4], mp.nstr(al, 10)))
    report(dn(c[5], wI), 'points w_I %s: %s vs %s (core %s flank %s)' % (c[0], c[5], mp.nstr(wI, 10), mp.nstr(core, 8), mp.nstr(flank, 8)))
    report(dn(c[6], m1), "points m' %s: %s vs %s" % (c[0], c[6], mp.nstr(m1, 10)))
    report(upp(c[7], M1), "points M' %s" % c[0])
    report(upp(c[8], pI), 'points p_I %s: %s vs %s' % (c[0], c[8], mp.nstr(pI, 10)))
    report(upp(c[9], pinf), 'points p_inf %s: %s vs %s' % (c[0], c[9], mp.nstr(pinf, 10)))
    kap = (l1 - 1)*(l1 + 1)
    s = M(sm)
    den = s**2 - mp.mpf(kap)/4 - mp.mpf(25)/48
    report(den > 0, 'points barrier: not above the barrier %s' % c[0])
    bb = Lam*s/den
    if den >= s/2: bb2 = 2*Lam
    else: bb2 = bb
    report(upp(c[10], bb), 'points barrier %s: %s vs %s (den %s, sigma/2 %s)' % (c[0], c[10], mp.nstr(bb, 10), mp.nstr(den, 6), mp.nstr(s/2, 6)))
    # is l_1 the least l with kappa/4 + 25/48 > sigma^2 - sigma/2 ?  (not required; reported)
    B = Bsharp(M(sp_), M(pf(c[5])), M(pf(c[6])), M(pf(c[7])), M(pf(c[8])), M(pf(c[9])))
    report(upp(c[11], B), 'points B# %s: %s vs %s' % (c[0], c[11], mp.nstr(B, 10)))
    print('points', c[0], 'l1', l1, 'alpha', mp.nstr(al, 8), 'wI', mp.nstr(wI, 8), 'barrier', mp.nstr(bb, 6), 'B#', mp.nstr(B, 6))
print('TOTAL PROBLEMS:', len(problems))
