"""RR63: the two tables of sec:tab-is (96-tables.md lines 260-2254), exact integer arithmetic.

For every row: the sign change (real rows) or the disc criterion of lem:is-disc (non-real rows) with the
integer coefficients of sec:tab-a-sextic; the separation claims; and the reduction of lem:is-reduction with the
printed bounds of lem:is-offsets (b) (71-explicit-constants.md), giving n+, n-, p_n, the least excess, the pair (p, q)
and the printed m.  It also recomputes the numbers that other chapters quote from these tables.
Run: python3 check_tab_is.py   (about a minute)
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
from fractions import Fraction as F
import json
from parse import lines

L = lines()
ok = True
nfail = 0


def rep(name, cond, extra=''):
    global ok, nfail
    if not cond:
        nfail += 1
        if nfail < 60:
            print('FAIL ' + name + ('  ' + extra if extra else ''))
    elif extra:
        print('OK   ' + name + '  ' + extra)
    ok = ok and bool(cond)


def pis(kap):
    return [1536019389993366000000 + 5157998188999183 * kap + 2322999247 * kap**2 + 64 * kap**3,
            -2047993994985531001634 - 3218988513000625 * kap - 255998991 * kap**2,
            895982956005094002579 + 319992327003268 * kap - 192 * kap**2,
            -127994763015010999375 + 511997982 * kap,
            -319994650002515 + 192 * kap,
            -255998991,
            -64]


P0 = [409605307200000000, -204794385598692800, -307198795200, -102400]   # eq:is-c-int, ascending


def coeffs(l):
    return P0 if l == 0 else pis(l * (l + 2))


def scaled_val(c, X, D):
    """10^(D*deg) * P(X/10^D) for integer X (exact)."""
    n = len(c) - 1
    return sum(ck * X**k * 10**(D * (n - k)) for k, ck in enumerate(c))


SUP = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-'}


def num(t):
    t = t.strip().replace('−', '-')
    if '·10' in t:
        a, b = t.split('·10')
        return F(a) * F(10)**int(''.join(SUP[c] for c in b))
    return F(t)


def dec_int(t, D):
    a, b = t.split('.')
    assert len(b) == D, (t, D)
    return int(a) * 10**D + int(b)


def rows_after(header):
    j = [n for n in range(1, len(L) + 1) if L[n - 1].startswith(header)]
    assert len(j) == 1
    j = j[0] + 2
    out = []
    while L[j - 1].startswith('|'):
        out.append((j, [c.strip() for c in L[j - 1].strip().strip('|').split('|')]))
        j += 1
    return out


R = rows_after('| l | j | r | p | q | m |')
C = rows_after('| l | a | b | p | q | m |')
print('real rows', len(R), 'non-real rows', len(C))
rep('1269 real rows', len(R) == 1269)
rep('680 non-real rows', len(C) == 680)

# ---- the printed bounds of lem:is-offsets (b) (71-explicit-constants.md:3042-3045)
d0l, d0u = F('1.333332740741267489126658250e-6'), F('1.333332740741267489126658252e-6')
d1l, d1u = F('3.333330462964850822194855e-7'), F('3.333330462964850822194865e-7')
e0l, e0u = F('5.55555327160248712250e-13'), F('5.55555327160248716252e-13')

# ---- row structure
from collections import Counter
cnt = Counter(int(c[0]) for _, c in R)
exp = Counter({0: 1, 1: 2})
for l in range(2, 136):
    exp[l] = 3
for l in range(136, 1000):
    exp[l] = 1
rep('real row counts per l as lem:is-z3 (c)', cnt == exp)
rep('non-real rows l = 136..815', [int(c[0]) for _, c in C] == list(range(136, 816)))
byl = {}
for ln, c in R:
    byl.setdefault(int(c[0]), []).append((int(c[1]), c[2]))
rep('j = 1..n_l in order and r increasing in j',
    all([jj for jj, _ in v] == list(range(1, len(v) + 1)) and
        all(dec_int(v[t][1], 21) < dec_int(v[t + 1][1], 21) for t in range(len(v) - 1)) for v in byl.values()))

# ---- real rows: sign changes
rs = []
for ln, c in R:
    l, jj = int(c[0]), int(c[1])
    X = dec_int(c[2], 21)
    co = coeffs(l)
    v0 = scaled_val(co, X, 21)
    v1 = scaled_val(co, X + 1, 21)
    rep(f'line {ln}: sign change l={l} j={jj}', v0 != 0 and v1 != 0 and (v0 > 0) != (v1 > 0))
    rep(f'line {ln}: 2 < r and r + 1e-21 < 3', 2 * 10**21 < X and X + 1 < 3 * 10**21)
    rs.append(X)
srs = sorted(rs)
mind = min(srs[t + 1] - srs[t] for t in range(len(srs) - 1))
rep('any two r differ by more than 2e-21', mind > 2, f'min difference {mind}e-21')

# ---- non-real rows: disc criterion
prevB = None
for ln, c in C:
    l = int(c[0])
    A = dec_int(c[1], 22)
    B = dec_int(c[2], 22)
    co = pis(l * (l + 2))
    z = complex  # not used: Gaussian integers as pairs
    # powers of (A + iB)
    pw = [(1, 0)]
    for k in range(6):
        a_, b_ = pw[-1]
        pw.append((a_ * A - b_ * B, a_ * B + b_ * A))
    Pre = sum(co[k] * pw[k][0] * 10**(22 * (6 - k)) for k in range(7))
    Pim = sum(co[k] * pw[k][1] * 10**(22 * (6 - k)) for k in range(7))
    Dre = sum(k * co[k] * pw[k - 1][0] * 10**(22 * (6 - k)) for k in range(1, 7))
    Dim = sum(k * co[k] * pw[k - 1][1] * 10**(22 * (6 - k)) for k in range(1, 7))
    # 10^132 P(c) = Pre + i Pim ; 10^110 P'(c) = Dre + i Dim
    lhs = 2 * (abs(Pre) + abs(Pim)) + 7 * 10**111
    rhs = 20 * max(abs(Dre), abs(Dim))
    rep(f'line {ln}: disc criterion l={l}', lhs < rhs)
    rep(f'line {ln}: 2 < a, a + 1e-21 < 3, 1e-21 < b < 3', 2 * 10**22 < A and A + 10 < 3 * 10**22 and 10 < B < 3 * 10**22)
    if prevB is not None:
        rep(f'line {ln}: b increases by more than 2e-21', B - prevB > 20)
    prevB = B

# ---- the reduction (lem:is-reduction) with the printed bounds
def floor(q):
    return q.numerator // q.denominator


def floor5(q):   # round a positive Fraction down to five significant figures
    e = 0
    while q >= 10**(e + 1):
        e += 1
    while q < F(10)**e:
        e -= 1
    unit = F(10)**(e - 4)
    return floor(q / unit) * unit


mins = []          # (m lower bound, line, l, kind)
S1 = F(0); S2 = F(0); S2nr = F(0)
nplus_sum = 0; nplus_sum_nr = 0
flat = []
for kind, rows in (('real', R), ('nonreal', C)):
    for ln, c in rows:
        l = int(c[0])
        if kind == 'real':
            X = dec_int(c[2], 21)
            yl, yu = 3 - F(X + 1, 10**21), 3 - F(X, 10**21)
            p, q, mm = int(c[3]), int(c[4]), num(c[5])
        else:
            A = dec_int(c[1], 22)
            yl, yu = 3 - F(A, 10**22) - F(1, 10**21), 3 - F(A, 10**22) + F(1, 10**21)
            p, q, mm = int(c[3]), int(c[4]), num(c[5])
        tag = f'line {ln} ({kind} l={l})'
        npl, npu = floor(yl / d1u), floor(yu / d1l)
        nml, nmu = floor(4 * yl / d0u), floor(4 * yu / d0l)
        rep(tag + ' n+ determined', npl == npu)
        rep(tag + ' n- determined', nml == nmu)
        npl_, nm = npl, nml
        rep(tag + ' n+ - n- <= 2', npl_ - nm <= 2)
        cands = []    # (lo, hi, (p, q))
        cands.append(((npl_ + 1) * d1l - yu, (npl_ + 1) * d1u - yl, (0, npl_ + 1)))
        for n in range(nm + 1, npl_ + 1):
            tl, tu = yl - n * d1u, yu - n * d1l
            rep(tag + f' theta_{n} >= 0', tl >= 0)
            a1, a2 = floor(tl / e0u), floor(tu / e0l)
            rep(tag + f' p_{n} determined', a1 == a2)
            pn = a1 + 1
            if 4 * pn <= n:
                cands.append((pn * d0l + (n - 4 * pn) * d1l - yu, pn * d0u + (n - 4 * pn) * d1u - yl, (pn, n - 4 * pn)))
        cands.sort()
        best = cands[0]
        rep(tag + ' least candidate separated', all(best[1] < o[0] for o in cands[1:]))
        rep(tag + ' (p, q) as printed', best[2] == (p, q), f'computed {best[2]} printed {(p, q)}' if best[2] != (p, q) else '')
        rep(tag + ' m <= lower bound', mm <= best[0], f'{float(best[0])} vs {float(mm)}' if mm > best[0] else '')
        rep(tag + ' others exceed m', all(o[0] > mm for o in cands[1:]))
        f5l, f5u = floor5(best[0]), floor5(best[1])
        rep(tag + ' m is the five-figure round-down of the lower bound', f5l == mm,
            f'{float(f5l)} {float(f5u)} printed {float(mm)}' if f5l != mm else '')
        if f5l != f5u:
            print('     (info) ' + tag + f' the interval for m(y) straddles a fifth figure: {float(f5l)}, {float(f5u)}; printed {float(mm)}')
        mins.append((best[0], ln, l, kind, mm))
        w = 1 if kind == 'real' else 2
        S1 += w * yu; S2 += w * yu * yu
        if kind == 'nonreal':
            S2nr += 2 * yl * yl
        nplus_sum += w * (npl_ + 1)
        if kind == 'nonreal':
            nplus_sum_nr += 2 * (npl_ + 1)
        flat.append(((npl_ + 1) * d1l - yu, ln, l, kind, yl, yu, npl_))

mins.sort()
print('smallest m (lower bounds):')
for t in mins[:4]:
    print('   ', float(t[0]), 'line', t[1], 'l', t[2], t[3], 'printed', float(t[4]))
pm = sorted((t[4], t[1]) for t in mins)
print('printed m: least two', [(float(a), b) for a, b in pm[:2]])
rep('every printed m >= 1.1076e-15 except the row l=390 j=1', all(t[4] >= F('1.1076e-15') for t in mins[1:]) and mins[0][2] == 390)
print('S1 =', float(S1), ' S2 =', float(S2), ' sum y^2 lower (non-real, twice) =', float(S2nr))
rep('S1 < 1207.93630800', S1 < F('1207.93630800'), f'{float(S1):.10f}')
rep('S2 < 793.55925810', S2 < F('793.55925810'), f'{float(S2):.10f}')
rep('sum y^2 non-real > 150.70791670', S2nr > F('150.70791670'), f'{float(S2nr):.10f}')
print('sum of n+ + 1 over Z3:', nplus_sum, ' over non-real:', nplus_sum_nr)
rep('sum n+ + 1 = 3,623,813,354', nplus_sum == 3623813354)
rep('sum over non-real = 1,227,124,256', nplus_sum_nr == 1227124256)
flat.sort()
print('least (n+ + 1)d1 - y (lower bounds):', [(float(t[0]), t[1], t[2], t[3]) for t in flat[:3]])
f0 = flat[0]
rep('cor:is-flat: least at l=700 non-real, others > 4.2406e-10',
    f0[2] == 700 and f0[3] == 'nonreal' and all(t[0] > F('4.2406e-10') for t in flat[1:]))
rep('cor:is-flat: y interval and n+ at l=700',
    f0[4] == F('0.1313982198300303806313') and f0[5] == F('0.1313982198300303806333') and f0[6] == 394194)
# lem:is-z3 (c) and lem:is-gap-z quotations
lr = min((dec_int(c[2], 21), int(c[0])) for _, c in R)
rep('least r = 2.000002932350446240725 at l = 2', lr == (dec_int('2.000002932350446240725', 21), 2))
mr = max((dec_int(c[2], 21) * 10 + 10, int(c[0])) for _, c in R)
ma = max((dec_int(c[1], 22) + 10, int(c[0])) for _, c in C)
rep('r + 1e-21, a + 1e-21 below 2.99998561, largest at l = 999',
    max(mr, ma)[0] < dec_int('2.9999856100000000000000', 22) and max(mr, ma)[1] == 999)
la = min((dec_int(c[1], 22), int(c[0])) for _, c in C)
rep('every a exceeds 2.5141162, least at l = 136', la[0] > dec_int('2.5141162000000000000000', 22) and la[1] == 136)
rep('2 + 2.932e-6 < Re < 3 - 1.439e-5 (table ends)',
    lr[0] > dec_int('2.000002932000000000000', 21) and max(mr, ma)[0] < dec_int('2.9999856100000000000000', 22))
# r_* of lem:is-gap-z
row390 = [c for _, c in R if c[0] == '390' and c[1] == '1'][0]
X390 = dec_int(row390[2], 21)
rst = dec_int('2.152870531513212732616134', 24)
rep('r_* in the row l=390 j=1', X390 * 1000 <= rst and rst + 1 <= (X390 + 1) * 1000, row390[2])
co = pis(390 * 392)
pr = [-64, -255998991, -319994620649555, -127994684740759511215, 944903378469873089619,
      -2546096242636821502034, 2379096657426967221840]
rep('P_390 coefficients of lem:is-gap-z', list(reversed(co)) == pr)
v0 = scaled_val(co, rst, 24); v1 = scaled_val(co, rst + 1, 24)
rep('P_390(r_*) > 2.155e-4 and P_390(r_*+1e-24) < -4.17e-5',
    F(v0, 10**144) > F('2.155e-4') and F(v1, 10**144) < F('-4.17e-5'), f'{float(F(v0,10**144)):.5g} {float(F(v1,10**144)):.5g}')
print('ALL OK' if ok else f'SOME FAIL ({nfail})')
