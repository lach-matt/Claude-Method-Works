# Independent re-check of the printed tables, from the printed numbers only.
import re
from fractions import Fraction as F
from math import floor
from poly import pis
txt = open('merged/96-tables.md', encoding='utf-8').read()
sec = txt[txt.index('{#sec:tab-is}'):txt.index('{#sec:tab-t49}')]
real_part = sec[sec.index('{#sec:tab-is-real}'):sec.index('{#sec:tab-is-complex}')]
cplx_part = sec[sec.index('{#sec:tab-is-complex}'):]
SUPINV = str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹', '-0123456789')
def parse_m(s):
    m = re.fullmatch(r'(\d)\.(\d{4})·10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)', s); assert m, s
    return F(int(m.group(1)+m.group(2)), 10**4) * F(10)**int(m.group(3).translate(SUPINV))
def rows(part, n):
    out = []
    for line in part.split('\n'):
        if line.startswith('| ') and not line.startswith('| l ') :
            cells = [c.strip() for c in line.strip('|').split('|')]
            assert len(cells) == n, line
            out.append(cells)
    return out
R = rows(real_part, 6); C = rows(cplx_part, 6)
print('rows', len(R), len(C))
CC = [409605307200000000, -204794385598692800, -307198795200, -102400]
def cf(l): return CC if l == 0 else pis(l*(l+2))
def ev(c, x):  # exact Fraction evaluation (Horner)
    v = F(0)
    for a in reversed(c): v = v*x + a
    return v
def evc(c, x, y):  # complex Horner, returns (re, im)
    vr, vi = F(0), F(0)
    for a in reversed(c):
        vr, vi = vr*x - vi*y + a, vr*y + vi*x
    return vr, vi
d0lo = F('1.333332740741267489126658250e-6'); d0hi = F('1.333332740741267489126658252e-6')
d1lo = F('3.333330462964850822194855e-7');    d1hi = F('3.333330462964850822194865e-7')
e0lo = F('5.55555327160248712250e-13');        e0hi = F('5.55555327160248716252e-13')
r21 = F(1, 10**21)
def lattice(ylo, yhi, p_pr, q_pr, m_pr):
    nP = floor(ylo/d1hi); assert nP == floor(yhi/d1lo)
    nM = floor(4*ylo/d0hi); assert nM == floor(4*yhi/d0lo)
    assert nP - nM <= 2
    cands = [((nP+1)*d1lo - yhi, (nP+1)*d1hi - ylo, 0, nP+1)]
    for n in range(nM+1, nP+1):
        a = floor((ylo - n*d1hi)/e0hi); assert a == floor((yhi - n*d1lo)/e0lo)
        p = a + 1
        if 4*p <= n: cands.append((p*d0lo + (n-4*p)*d1lo - yhi, p*d0hi + (n-4*p)*d1hi - ylo, p, n-4*p))
    cands.sort()
    best = cands[0]
    assert (best[2], best[3]) == (p_pr, q_pr), (best, p_pr, q_pr)
    assert best[0] >= m_pr
    for c in cands[1:]: assert c[0] > m_pr and c[0] > best[1]
    return nP, cands
S1 = F(0); S2 = F(0); S2nr = F(0); cnt = 0; sumN = 0; sumNnr = 0
ms = []
prev_l = None; j = 0; perl = {}
for l, jj, r, p, q, m in R:
    l = int(l); jj = int(jj); r = F(r); p = int(p); q = int(q); m = parse_m(m)
    perl[l] = perl.get(l, 0) + 1; assert perl[l] == jj
    c = cf(l)
    v1, v2 = ev(c, r), ev(c, r + r21)
    assert v1 != 0 and v2 != 0 and (v1 > 0) != (v2 > 0)
    assert 2 < r and r + r21 < 3
    nP, cands = lattice(3 - r - r21, 3 - r, p, q, m)
    ms.append((m, l, 'R', cands)); S1 += 3 - r; S2 += (3 - r)**2; cnt += 1; sumN += nP + 1
# M bound for P'' on |iota| <= 6, l <= 815
Mmax = 0
for l in range(1, 816):
    c = cf(l); Mmax = max(Mmax, sum(k*(k-1)*abs(c[k])*6**(k-2) for k in range(2, 7)))
assert Mmax < 7*10**21
Mr = F(7*10**21) * r21 * r21 / 2
prev_b = None; prev_lc = None
for l, a, b, p, q, m in C:
    l = int(l); a = F(a); b = F(b); p = int(p); q = int(q); m = parse_m(m)
    assert 136 <= l <= 815 and (prev_lc is None or l == prev_lc + 1); prev_lc = l
    c = cf(l); dc = [k*c[k] for k in range(1, 7)]
    pr, pi_ = evc(c, a, b); dr, di = evc(dc, a, b)
    assert abs(pr) + abs(pi_) + Mr < r21 * max(abs(dr), abs(di))
    assert b > r21 and a < 3 and b < 3 and 2 < a - r21 and a + r21 < 3
    if prev_b is not None: assert b - prev_b > 2*r21
    prev_b = b
    nP, cands = lattice(3 - a - r21, 3 - a + r21, p, q, m)
    ms.append((m, l, 'C', cands)); S1 += 2*(3 - a + r21); S2 += 2*(3 - a + r21)**2; S2nr += 2*(3 - a - r21)**2
    cnt += 2; sumN += 2*(nP + 1); sumNnr += 2*(nP + 1)
print('count', cnt, 'S1 < 1207.93630800:', S1 < F('1207.93630800'), 'S2 < 793.55925810:', S2 < F('793.55925810'),
      'S2nr > 150.70791670:', S2nr > F('150.70791670'))
print('sum n+ + 1:', sumN, sumNnr)
ms.sort(key=lambda t: t[0])
print('least m:', float(ms[0][0]), ms[0][1:3], 'second:', float(ms[1][0]), ms[1][1:3])
assert ms[0][1] == 390 and all(x[0] >= F('1.1076e-15') for x in ms[1:])
# pattern of rows per l
from collections import Counter
cr = Counter(int(x[0]) for x in R); cc = Counter(int(x[0]) for x in C)
assert cr[0] == 1 and cr[1] == 2 and all(cr[l] == 3 for l in range(2, 136)) and all(cr[l] == 1 for l in range(136, 1000))
assert all(cc[l] == 1 for l in range(136, 816)) and len(cr) == 1000 and len(cc) == 680
print('min r', min(F(x[2]) for x in R) > F('2.000002932'), 'max end < 2.99998561', max([F(x[2])+r21 for x in R]+[F(x[1])+r21 for x in C]) < F('2.99998561'),
      'min a > 2.5141162', min(F(x[1]) for x in C) > F('2.5141162'))
# one-offset excess (cor:is-flat)
one = []
for l, jj, r, p, q, m in R:
    r = F(r); y_hi = 3 - r; y_lo = y_hi - r21; n = floor(y_lo/d1hi); one.append(((n+1)*d1lo - y_hi, int(l), 'R'))
for l, a, b, p, q, m in C:
    a = F(a); y_lo = 3 - a - r21; y_hi = 3 - a + r21; n = floor(y_lo/d1hi)
    one.append(((n+1)*d1lo - y_hi, int(l), 'C', (n+1)*d1hi - y_lo, n))
one.sort(key=lambda t: t[0]); print('one-offset least', float(one[0][0]), one[0][1:3], float(one[0][3]), one[0][4], 'second', float(one[1][0]))
assert one[1][0] > F('4.2406e-10') and F('3.548125563e-10') < one[0][0] and one[0][3] < F('3.548125564e-10')
print('ALL CHECKS PASSED')
