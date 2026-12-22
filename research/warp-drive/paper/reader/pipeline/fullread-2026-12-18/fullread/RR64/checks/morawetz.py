# RR64 check: sec:tb-morawetz (Appendix B), recomputed exactly from prop:morawetz-polynomial,
# lem:morawetz-polynomial-weight (eq:pb-weight-poly), eq:pb-weight-general and prop:morawetz-master-potentials.
# Exact rationals (sympy / fractions); decimal comparisons only against printed roundings.
import re, sys
from fractions import Fraction as F
from decimal import Decimal
import sympy as sp
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(TAB, encoding='utf-8').read().split('\n')
y, z, t = sp.symbols('y z t')
R = sp.Rational
TH = {'A': z + R(3,16)*z**2 - R(7,40)*z**3,
      'B': z + R(9,20)*z**2 - R(17,120)*z**3 - R(1,12)*z**4,
      'E': z - z**3/3,
      'C': z + R(11,24)*z**2 - R(9,40)*z**3 - R(17,60)*z**4,
      'T': z + R(7,20)*z**2 - R(3,40)*z**4}
GG = {'A': 0, 'B': 0, 'E': 0, 'C': 0, 'T': y/2}
def Vab(a, b): return (1 - y)*(a*y + b*y**2)
def VS(p):
    H = p + 6*y
    Q = 1296*y**3 + (624*p - 144)*y**2 + 36*p*(p - 12)*y + 16*p**3 + 60*p**2
    return (1 - y)*y*Q/(16*H**2)
def weight_poly(Th, g, V):
    Tz = sp.diff(Th, z); Tzz = sp.diff(Tz, z); Tzzz = sp.diff(Tzz, z)
    sub = lambda e: e.subs(z, 1 - 2*y)
    h = (R(3,2) - R(5,2)*y)*g + y*(1 - y)*sp.diff(g, y)
    G = (2*sub(Th)*sp.diff(V, y) - 8*y*(10*y**2 - 12*y + 3)*sub(Tz) + 24*(1 - y)*y**2*(3 - 5*y)*sub(Tzz)
         - 32*(1 - y)**2*y**3*sub(Tzzz) + 4*y*((2 - 3*y)*h + y*(1 - y)*sp.diff(h, y)) - 2*g*V)
    return sp.together(sp.expand(G))
def coeffs(expr, var=y):
    P = sp.Poly(sp.expand(expr), var)
    return [F(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for c in reversed(P.all_coeffs())]
def pfrac(s):
    s = s.strip().replace('−', '-')
    if '/' in s: a, b = s.split('/'); return F(int(a), int(b))
    return F(s)
problems = []
def report(ok, msg):
    if not ok: problems.append(msg); print('PROBLEM:', msg)
# ---------- the weight polynomials
corners = {'A1': ('A', R(15,4), R(5,4)), 'A2': ('A', R(15,4), R(9,4)), 'B1': ('B', R(35,4), R(-7,4)),
           'B2': ('B', R(35,4), R(9,4)), 'E2': ('E', R(35,4), R(9,4)), 'C1': ('C', R(63,4), R(-27,4)),
           'C3': ('C', R(63,4), R(9,4)), 'C4': ('C', R(99,4), R(9,4)), 'C5': ('C', R(143,4), R(9,4)),
           'C6': ('C', R(195,4), R(9,4)), 'T2': ('T', R(35,4), R(-27,4))}
POLY = {}
for name, (m, a, b) in corners.items():
    POLY[name] = coeffs(weight_poly(TH[m], GG[m], Vab(a, b)))
GS3 = weight_poly(TH['C'], 0, VS(12))
POLY['S3'] = coeffs(sp.cancel(120*(2 + y)**3*GS3))
# S4: 16 H^3 G as polynomial in t, H = 21 + t + 6y, p = 21 + t
p_ = 21 + t; H = p_ + 6*y
GS4 = weight_poly(TH['C'], 0, VS(p_))
num = sp.expand(sp.cancel(16*H**3*GS4))
for j in range(5):
    POLY['c_%d' % j] = coeffs(sp.Poly(num, t).coeff_monomial(t**j)) if True else None
printed = {}
for n in range(2496, 2517):
    m = re.match(r'^- (\w+) \(.*?\): (.*)\.$', L[n-1]) or re.match(r'^- (c_\d): (.*)\.?$', L[n-1])
    if m:
        txt = m.group(2)
        if n == 2511: txt += ' ' + L[n].strip()
        printed[m.group(1)] = [pfrac(u) for u in txt.rstrip('.').split(',')]
for k, v in printed.items():
    report(v == POLY[k], 'weight %s: printed %s computed %s' % (k, v, POLY[k]))
print('weight polynomials checked:', sorted(printed))
# c_4 = 32 z Theta_C claim
report(sp.expand(sp.Poly(num, t).coeff_monomial(t**4) - (32*z*TH['C']).subs(z, 1 - 2*y)) == 0, 'c_4 != 32 z Theta_C')
# ---------- Bernstein machinery
def bern(c, a, b):
    # c: coefficients in the variable; b_k of lem:bernstein-lower-bound on [a, b]
    n = len(c) - 1
    # p(a + (b-a)s) = sum d_j s^j
    d = [F(0)]*(n + 1)
    from math import comb
    for i, ci in enumerate(c):
        for j in range(i + 1):
            d[j] += ci*comb(i, j)*a**(i - j)*(b - a)**j
    return [sum(F(comb(k, j), comb(n, j))*d[j] for j in range(k + 1)) for k in range(n + 1)]
def ulp(s):
    s = s.strip().replace('−', '-')
    if '.' in s: return F(1, 10**len(s.split('.')[1]))
    return F(1)
def near(s, x):   # printed s is a rounding of x
    return abs(pfrac(s) - x) <= ulp(s)/2 + F(1, 10**30)
def down(s, x):   # printed s is x rounded down
    return pfrac(s) <= x and x - pfrac(s) < ulp(s)
def up(s, x):
    return pfrac(s) >= x and pfrac(s) - x < ulp(s)
def five(s, x):   # five significant digits or nearest integer when > 1e5
    return near(s, x)
# ---------- positivity on [0, 1]
cnt = 0
for n in range(2522, 2568):
    m = re.match(r'^\| (\S+) \| \[(.*?), (.*?)\] \| (.*) \|$', L[n-1])
    if not m: continue
    nm, a, b, lst = m.group(1), pfrac(m.group(2)), pfrac(m.group(3)), [u.strip() for u in m.group(4).split(',')]
    bk = bern(POLY[nm], a, b)
    report(len(bk) == len(lst), 'positivity %s [%s,%s]: count %d vs %d' % (nm, a, b, len(bk), len(lst)))
    for s, x in zip(lst, bk):
        report(near(s, x), 'positivity %s [%s,%s] line %d: printed %s exact %.8g' % (nm, a, b, n, s, float(x)))
    report(min(bk) > 0, 'positivity %s [%s,%s]: a coefficient is not positive' % (nm, a, b))
    cnt += 1
print('positivity rows checked:', cnt)
# coverage of [0,1] for each polynomial
cov = {}
for n in range(2522, 2568):
    m = re.match(r'^\| (\S+) \| \[(.*?), (.*?)\] \|', L[n-1])
    if m: cov.setdefault(m.group(1), []).append((pfrac(m.group(2)), pfrac(m.group(3))))
for k, iv in cov.items():
    iv.sort(); ok = iv[0][0] == 0 and iv[-1][1] == 1 and all(iv[i][1] == iv[i+1][0] for i in range(len(iv) - 1))
    report(ok, 'positivity cover %s %s' % (k, iv))
print('positivity polynomials:', sorted(cov), 'need', sorted(POLY))
# ---------- eta
def eta_min(y0, y1):  # least of eta on [y0, y1]: at an end; exact value comparison needs sqrt -> use high precision
    import mpmath as mp
    mp.mp.dps = 50
    e = lambda u: (1 - mp.mpf(u.numerator)/u.denominator)*(mp.mpf(u.numerator)/u.denominator)**mp.mpf(1.5)
    return min(e(y0), e(y1))
def eta_max(y0, y1):
    import mpmath as mp
    mp.mp.dps = 50
    e = lambda u: (1 - mp.mpf(u.numerator)/u.denominator)*(mp.mpf(u.numerator)/u.denominator)**mp.mpf(1.5)
    if y0 <= F(3, 5) <= y1: return 6*mp.sqrt(15)/125
    return max(e(y0), e(y1))
import mpmath as mp
mp.mp.dps = 50
def mpf(x): return mp.mpf(x.numerator)/x.denominator if isinstance(x, F) else mp.mpf(x)
def downm(s, x): v = mpf(pfrac(s)); return v <= x and x - v < mpf(ulp(s))
def upm(s, x): v = mpf(pfrac(s)); return v >= x and v - x < mpf(ulp(s))
def piece(s):
    a, b = s.split('–'); r1, r2 = pfrac(a), pfrac(b)
    return r1, r2, 1/r1**2, 1/r2**2
# ---------- the weight on I
rows = []; cur = None
n = 2577
while n <= 2903:
    tline = L[n-1]
    m = re.match(r'^Row (\S+) \((.*?)\), w_I ≥ ([\d.]+)', tline)
    if m: cur = (m.group(1), F(m.group(3).rstrip("."))); n += 1; continue
    if tline.startswith('| ') and not tline.startswith('| piece') and not tline.startswith('|---') and cur and cur[0] != 'S4':
        cells = [c.strip() for c in tline.strip('|').split('|')]
        if cells[0] == '':
            prev = rows[-1]; prev['coef'] += ', ' + cells[3]; prev['least'] = cells[4]; prev['prod'] = cells[5]
        else:
            rows.append({'row': cur[0], 'wI': cur[1], 'piece': cells[0], 'w': cells[1], 'eta': cells[2], 'coef': cells[3].rstrip(', '), 'least': cells[4], 'prod': cells[5], 'line': n})
    n += 1
print('piece lines parsed:', len(rows))
for rr in rows:
    r1, r2, y0, y1 = piece(rr['piece'])
    G = POLY[rr['w']]
    bk = bern(G, y0, y1)
    lst = [u.strip() for u in rr['coef'].split(',') if u.strip()]
    report(len(lst) == len(bk), 'piece count %s' % rr)
    for s, x in zip(lst, bk):
        report(near(s, x), 'piece line %d %s %s: printed %s exact %.9g' % (rr['line'], rr['row'], rr['piece'], s, float(x)))
    em = eta_min(y0, y1)
    report(downm(rr['eta'], em), 'eta line %d: printed %s exact %s' % (rr['line'], rr['eta'], mp.nstr(em, 10)))
    lb = min(bk)
    report(lb > 0, 'nonpositive coefficient line %d' % rr['line'])
    if rr['w'] == 'S3':
        a_, b_ = rr['least'].split('/')
        den = 120*(2 + y1)**3
        report(down(a_, lb), 'S3 least line %d: %s vs %.8g' % (rr['line'], a_, float(lb)))
        report(up(b_, den), 'S3 divisor line %d: %s vs %.8g' % (rr['line'], b_, float(den)))
        prod = em*mpf(lb)/mpf(den)
        pp = mpf(pfrac(rr['eta']))*mpf(pfrac(a_))/mpf(pfrac(b_))
    else:
        report(down(rr['least'], lb), 'least line %d: %s vs %.9g' % (rr['line'], rr['least'], float(lb)))
        prod = em*mpf(lb)
        pp = mpf(pfrac(rr['eta']))*mpf(pfrac(rr['least']))
    report(downm(rr['prod'], prod), 'product line %d: printed %s exact %s' % (rr['line'], rr['prod'], mp.nstr(prod, 10)))
    report(prod >= mpf(rr['wI']), 'product below w_I line %d' % rr['line'])
    report(pp >= mpf(rr['wI']), 'printed-factor product below w_I line %d: %s' % (rr['line'], mp.nstr(pp, 8)))
# coverage of I per row and weight
cv = {}
for rr in rows:
    r1, r2, y0, y1 = piece(rr['piece']); cv.setdefault((rr['row'], rr['w']), []).append((y0, y1))
for k, iv in cv.items():
    iv.sort(); ok = iv[0][0] == F(1, 16) and iv[-1][1] == F(25, 36) and all(iv[i][1] == iv[i+1][0] for i in range(len(iv) - 1))
    report(ok, 'cover of I for %s' % (k,))
print('rows/weights covered:', sorted(cv))
# ---------- Row S4
s4 = []; n = 2848
curp = None
while n <= 2903:
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    if cells[0]: curp = cells[0]
    if cells[1]:
        s4.append({'piece': curp, 'c': cells[1], 'coef': cells[2].rstrip(', '), 'least': cells[3], 'line': n})
    else:
        s4[-1]['coef'] += ', ' + cells[2]; s4[-1]['least'] = cells[3]
    n += 1
from math import comb
kS = {}
for e in s4:
    r1, r2, y0, y1 = piece(e['piece'])
    bk = bern(POLY[e['c']], y0, y1)
    lst = [u.strip() for u in e['coef'].split(',') if u.strip()]
    report(len(lst) == len(bk), 'S4 count line %d' % e['line'])
    for s, x in zip(lst, bk): report(near(s, x), 'S4 line %d %s %s: printed %s exact %.9g' % (e['line'], e['piece'], e['c'], s, float(x)))
    report(down(e['least'], min(bk)), 'S4 least line %d: %s vs %.9g' % (e['line'], e['least'], float(min(bk))))
    j = int(e['c'][2]); H0 = 21 + 6*y1
    kS.setdefault(e['piece'], []).append(min(bk)/(16*comb(3, j)*H0**(3 - j)))
for n in range(2907, 2920):
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    r1, r2, y0, y1 = piece(cells[0]); em = eta_min(y0, y1); k = min(kS[cells[0]])
    report(downm(cells[1], em), 'S4 eta line %d' % n)
    report(down(cells[2], k), 'S4 k_S line %d: %s vs %.9g' % (n, cells[2], float(k)))
    report(downm(cells[3], em*mpf(k)), 'S4 product line %d: %s vs %s' % (n, cells[3], mp.nstr(em*mpf(k), 10)))
    report(em*mpf(k) >= mpf(F('0.515')), 'S4 product below w_I line %d' % n)
    report(mpf(pfrac(cells[1]))*mpf(pfrac(cells[2])) >= mpf(F('0.515')), 'S4 printed product below w_I line %d' % n)
print('S4 pieces:', len(kS))
# ---------- constants m' and M'
for n in range(2928, 2933):
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    key = cells[0][-1]
    Th = TH[key]; g = GG[key]
    p1 = coeffs((4*sp.diff(Th, z)).subs(z, 1 - 2*y) - g); p2 = coeffs((4*sp.diff(Th, z)).subs(z, 1 - 2*y) - 2*g)
    report([pfrac(u) for u in cells[1].split(',')] == p1, 'm-prime poly %s' % key)
    report([pfrac(u) for u in cells[3].split(',')] == p2, 'M-prime poly %s' % key)
def polyfor(key, which):
    Th = TH[key]; g = GG[key]
    return coeffs((4*sp.diff(Th, z)).subs(z, 1 - 2*y) - which*g)
mins = {}
for n in range(2936, 2945):
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    key = cells[0][-1]; r1, r2, y0, y1 = piece(cells[1])
    bk = bern(polyfor(key, 1), y0, y1); em = eta_min(y0, y1)
    for s, x in zip(cells[3].split(','), bk): report(near(s, x), "m' line %d: %s vs %.9g" % (n, s, float(x)))
    report(downm(cells[2], em), "m' eta line %d" % n)
    report(down(cells[4], min(bk)), "m' least line %d" % n)
    report(downm(cells[5], em*mpf(min(bk))), "m' product line %d: %s vs %s" % (n, cells[5], mp.nstr(em*mpf(min(bk)), 10)))
    mins.setdefault(key, []).append((y0, y1, em*mpf(min(bk)), mpf(pfrac(cells[2]))*mpf(pfrac(cells[4]))))
mp_ = {'A': F('0.0537'), 'B': F('0.0718'), 'E': F('0.0135'), 'C': F('0.0305'), 'T': F('0.0814')}
Mp_ = {'A': F('0.72'), 'B': F('0.735'), 'E': F('0.735'), 'C': F('0.735'), 'T': F('0.65')}
for key, lst in mins.items():
    lst.sort(); ok = lst[0][0] == F(1, 16) and lst[-1][1] == F(25, 36) and all(lst[i][1] == lst[i+1][0] for i in range(len(lst)-1))
    report(ok, "m' cover %s" % key)
    report(min(u[2] for u in lst) >= mpf(mp_[key]), "m' bound %s" % key)
    report(min(u[3] for u in lst) >= mpf(mp_[key]), "m' printed-factor bound %s" % key)
maxs = {}
for n in range(2948, 3014):
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    key = cells[0][-1]; r1, r2, y0, y1 = piece(cells[1])
    bk = bern(polyfor(key, 2), y0, y1); eM = eta_max(y0, y1)
    for s, x in zip(cells[3].split(','), bk): report(near(s, x), "M' line %d: %s vs %.9g" % (n, s, float(x)))
    report(upm(cells[2], eM), "M' eta line %d: %s vs %s" % (n, cells[2], mp.nstr(eM, 10)))
    gm = max(abs(u) for u in bk)
    report(up(cells[4], gm), "M' greatest line %d" % n)
    etaf = mpf(F('0.18591')) if y0 <= F(3, 5) <= y1 else eM
    report(upm(cells[5], etaf*mpf(gm)), "M' product line %d: %s vs %s" % (n, cells[5], mp.nstr(etaf*mpf(gm), 10)))
    maxs.setdefault(key, []).append((y0, y1, etaf*mpf(gm), mpf(pfrac(cells[2]))*mpf(pfrac(cells[4]))))
for key, lst in maxs.items():
    lst.sort(); ok = lst[0][0] == F(1, 16) and lst[-1][1] == F(25, 36) and all(lst[i][1] == lst[i+1][0] for i in range(len(lst)-1))
    report(ok, "M' cover %s" % key)
    report(max(u[2] for u in lst) <= mpf(Mp_[key]), "M' bound %s" % key)
    report(max(u[3] for u in lst) <= mpf(Mp_[key]), "M' printed-factor bound %s: %s" % (key, mp.nstr(max(u[3] for u in lst), 8)))
# ---------- monotonicity
for n in range(3022, 3028):
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    key = re.search(r'Θ_(\w)$', cells[0]).group(1)
    a, b = [pfrac(u) for u in cells[1].strip('[]').split(',')]
    if cells[0].startswith('4Θ'):
        P = polyfor(key, 1)
    else:
        P = coeffs(sp.diff(TH[key], z), z)
    bk = bern(P, a, b)
    for s, x in zip(cells[2].split(','), bk): report(near(s, x), 'monotone line %d: %s vs %.9g' % (n, s, float(x)))
    report(len(bk) == len(cells[2].split(',')) and min(bk) > 0, 'monotone count/positivity line %d' % n)
for n in range(3032, 3037):
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    key = cells[0][-1]
    vals = [TH[key].subs(z, v) for v in (1, -1, R(7, 8), R(-7, 18))]
    report([pfrac(u) for u in cells[1:5]] == [F(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in vals], 'Theta values line %d: %s' % (n, vals))
# ---------- T1 and T3
eta = (1 - y)*y**R(3, 2)
def weight_general(Th, g, V):
    h = (R(3,2) - R(5,2)*y)*g + y*(1 - y)*sp.diff(g, y)
    Ty = sp.diff(Th, y)
    G = 2*Th*sp.diff(V, y) + 4*sp.diff(eta*sp.diff(eta*Ty, y), y) + 4*y*((2 - 3*y)*h + y*(1 - y)*sp.diff(h, y)) - 2*g*V
    return sp.simplify(G)
GT1 = sp.expand(sp.simplify(weight_general(1 - 2*y, R(5, 3)*y, Vab(R(15, 4), R(-7, 4)))))
PiT1 = coeffs(GT1)
print('T1 Pi =', PiT1)
report(PiT1 == [F(15, 2), F(-61), F(188), F(-728, 3), F(665, 6)], 'T1 Pi differs from the chapter')
GT3 = weight_general((1 - 4*y)/(1 + 2*y), y*(1 + y)/2, VS(5))
D3 = 4*(1 + 2*y)**4*(5 + 6*y)**3
PiT3 = coeffs(sp.cancel(sp.simplify(GT3*D3)))
print('T3 Pi =', PiT3)
report(PiT3 == [F(v) for v in (8750, -52800, -52305, 661453, 1153253, -668761, -2258994, -1768052, -1623176, 831312, 3571104, 2896704, 777600)], 'T3 Pi differs from the chapter')
t13 = []; n = 3046
while n <= 3054:
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    if cells[0]: t13.append([cells[0], cells[1], cells[2].rstrip(', '), cells[3], n])
    else: t13[-1][2] += ', ' + cells[2]; t13[-1][3] = cells[3]
    n += 1
for nm, iv, cf, least, ln in t13:
    a, b = [pfrac(u) for u in iv.strip('[]').split(',')]
    bk = bern(PiT1 if nm == 'T1' else PiT3, a, b)
    lst = [u.strip() for u in cf.split(',') if u.strip()]
    report(len(lst) == len(bk), 'T13 count line %d' % ln)
    for s, x in zip(lst, bk): report(near(s, x), 'T13 line %d: %s vs %.9g' % (ln, s, float(x)))
    report(down(least, min(bk)), 'T13 least line %d: %s vs %.9g' % (ln, least, float(min(bk))))
t13p = []; n = 3058
while n <= 3089:
    cells = [c.strip() for c in L[n-1].strip('|').split('|')]
    if cells[0]: t13p.append({'row': cells[0], 'piece': cells[1], 'eta': cells[2], 'coef': cells[3].rstrip(', '), 'least': cells[4], 'prod': cells[5], 'line': n})
    else: t13p[-1]['coef'] += ', ' + cells[3]; t13p[-1]['least'] = cells[4]; t13p[-1]['prod'] = cells[5]
    n += 1
wI13 = {'T1': F('0.0455'), 'T3': F('0.0413')}
cv = {}
for e in t13p:
    r1, r2, y0, y1 = piece(e['piece']); P = PiT1 if e['row'] == 'T1' else PiT3
    bk = bern(P, y0, y1); em = eta_min(y0, y1)
    lst = [u.strip() for u in e['coef'].split(',') if u.strip()]
    report(len(lst) == len(bk), 'T13 piece count line %d' % e['line'])
    for s, x in zip(lst, bk): report(near(s, x), 'T13 piece line %d: %s vs %.9g' % (e['line'], s, float(x)))
    report(downm(e['eta'], em), 'T13 eta line %d' % e['line'])
    if e['row'] == 'T3':
        a_, b_ = e['least'].split('/'); D = D3.subs(y, sp.Rational(y1.numerator, y1.denominator)); D = F(int(sp.fraction(D)[0]), int(sp.fraction(D)[1]))
        report(down(a_, min(bk)), 'T3 least line %d' % e['line']); report(up(b_, D), 'T3 D line %d: %s vs %.9g' % (e['line'], b_, float(D)))
        prod = em*mpf(min(bk))/mpf(D); pp = mpf(pfrac(e['eta']))*mpf(pfrac(a_))/mpf(pfrac(b_))
    else:
        report(down(e['least'], min(bk)), 'T1 least line %d' % e['line'])
        prod = em*mpf(min(bk)); pp = mpf(pfrac(e['eta']))*mpf(pfrac(e['least']))
    report(downm(e['prod'], prod), 'T13 product line %d: %s vs %s' % (e['line'], e['prod'], mp.nstr(prod, 10)))
    report(prod >= mpf(wI13[e['row']]) and pp >= mpf(wI13[e['row']]), 'T13 below w_I line %d' % e['line'])
    cv.setdefault(e['row'], []).append((y0, y1))
for k, iv in cv.items():
    iv.sort(); report(iv[0][0] == F(1, 16) and iv[-1][1] == F(25, 36) and all(iv[i][1] == iv[i+1][0] for i in range(len(iv)-1)), 'T13 cover %s' % k)
print('T1/T3 lines:', len(t13), len(t13p))
print('TOTAL PROBLEMS:', len(problems))
