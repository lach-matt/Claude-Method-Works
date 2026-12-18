"""RR63: sec:tab-a-crossings and sec:tab-a-vector (96-tables.md lines 172-258), exact rationals and integers."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
from fractions import Fraction as F
from math import isqrt
import sympy as sp
from parse import lines

L = lines()
ok = True


def rep(name, cond, extra=''):
    global ok
    if not cond or extra:
        print(('OK   ' if cond else 'FAIL ') + name + ('  ' + extra if extra else ''))
    ok = ok and bool(cond)


y = sp.symbols('y')
c0 = y**2 + sp.Rational(5866, 1683) * y + sp.Rational(5000, 561)
Pi0 = y**2 * sp.Rational(9, 8) - sp.Rational(10598081, 215424) * y - sp.Rational(5719855, 71808)
n = sp.symbols('n')
gam = n**2 - (866 * n - 10000) / sp.Integer(1683)
sig = sp.Rational(4, 3) * n**2 - sp.Rational(12213761, 242352) * n + sp.Rational(62580515, 969408)
rep('gamma_n = c0(n-2)', sp.expand(gam - c0.subs(y, n - 2)) == 0, 'identity')
rep('sigma_n = (2/3) Pi0((4n-10)/3)', sp.expand(sig - sp.Rational(2, 3) * Pi0.subs(y, (4 * n - 10) / sp.Integer(3))) == 0, 'identity')
# Pi0 = Lambda0 - c0 (lem:s14-sextic-split (v))
Lam0 = sp.Rational(17, 8) * y**2 - sp.Rational(5851, 128) * y - sp.Rational(9055, 128)
rep('Pi0 = Lambda0 - c0', sp.expand(Pi0 - (Lam0 - c0)) == 0, 'identity')


def num(t):
    return F(t.strip().replace('−', '-'))


def r2(q):   # round a Fraction to 2 decimals, half away from zero
    q100 = q * 100
    sgn = -1 if q100 < 0 else 1
    a = abs(q100)
    f = a.numerator // a.denominator
    if a - f >= F(1, 2):
        f += 1
    return F(sgn * f, 100)


start = [j for j in range(1, len(L) + 1) if L[j - 1].startswith('| n | γ_n | l |')][0]
rows = []
j = start + 2
while L[j - 1].startswith('|'):
    rows.append([c.strip() for c in L[j - 1].strip().strip('|').split('|')])
    j += 1
rep('rows n = 3..51', [int(r[0]) for r in rows] == list(range(3, 52)), f'{len(rows)} rows')
d1, d2 = {}, {}
for r in rows:
    nn = int(r[0])
    g = F(nn * nn) - F(866 * nn - 10000, 1683)
    Kn = (nn - 2) * 10**6 + g
    sg = F(4 * nn * nn, 3) - F(12213761 * nn, 242352) + F(62580515, 969408)
    Kp = F((4 * nn - 10) * 10**6, 3) + sg
    # nearest l
    def nearest(K):
        l0 = isqrt(int(K) + 1) - 1
        best = min(range(max(1, l0 - 3), l0 + 4), key=lambda l: abs(l * (l + 2) - K))
        return best
    l = nearest(Kn); lp = nearest(Kp)
    rep(f'n={nn} gamma', r2(g) == num(r[1]), f'{float(g):.4f} vs {r[1]}' if r2(g) != num(r[1]) else '')
    rep(f'n={nn} l', l == int(r[2]), f'{l} vs {r[2]}' if l != int(r[2]) else '')
    D = l * (l + 2) - Kn
    rep(f'n={nn} l(l+2)-K_n', abs(D - num(r[3])) <= F(5, 1000), f'{float(D):.4f} vs {r[3]}' if abs(D - num(r[3])) > F(5, 1000) else '')
    rep(f'n={nn} |l(l+2)-K_n| <= l', abs(D) <= l)
    rep(f'n={nn} sigma', r2(sg) == num(r[4]), f'{float(sg):.4f} vs {r[4]}' if r2(sg) != num(r[4]) else '')
    rep(f'n={nn} K\'_n', r2(Kp) == num(r[5]), f'{float(Kp):.4f} vs {r[5]}' if r2(Kp) != num(r[5]) else '')
    rep(f'n={nn} l\'', lp == int(r[6]), f'{lp} vs {r[6]}' if lp != int(r[6]) else '')
    Dp = lp * (lp + 2) - Kp
    rep(f'n={nn} l\'(l\'+2)-K\'_n', abs(Dp - num(r[7])) <= F(5, 1000), f'{float(Dp):.4f} vs {r[7]}' if abs(Dp - num(r[7])) > F(5, 1000) else '')
    rep(f'n={nn} |..| <= l\'', abs(Dp) <= lp)
    rep(f'n={nn} rounding of D', r2(D) == num(r[3]), f'{float(D):.5f} vs {r[3]}' if r2(D) != num(r[3]) else '')
    rep(f'n={nn} rounding of D\'', r2(Dp) == num(r[7]), f'{float(Dp):.5f} vs {r[7]}' if r2(Dp) != num(r[7]) else '')
    d1[nn] = D; d2[nn] = Dp
m1a = min(range(3, 18), key=lambda q: abs(d1[q])); m1b = min(range(18, 52), key=lambda q: abs(d1[q]))
m2a = min(range(3, 29), key=lambda q: abs(d2[q])); m2b = min(range(29, 52), key=lambda q: abs(d2[q]))
print('least |D|: n<=17', m1a, float(d1[m1a]), '; n>=18', m1b, float(d1[m1b]))
print('least |D\'|: n<=28', m2a, float(d2[m2a]), '; n>=29', m2b, float(d2[m2b]))
rep('least entries as stated', (m1a, m1b, m2a, m2b) == (3, 18, 18, 33))
rep('exact values -14.398.., -321.679.., -141.079.., -392.128..',
    F(-14399, 1000) < d1[3] <= F(-14398, 1000) and F(-321680, 1000) < d1[18] <= F(-321679, 1000)
    and F(-141080, 1000) < d2[18] <= F(-141079, 1000) and F(-392129, 1000) < d2[33] <= F(-392128, 1000))
rep('bounds 14.39, 321.67, 141.07, 392.12',
    abs(d1[3]) > F(1439, 100) and abs(d1[18]) > F(32167, 100) and abs(d2[18]) > F(14107, 100) and abs(d2[33]) > F(39212, 100))
# the crossings lemma's constants against these: 3.1 < 14.39, 33 < 321.67, 27 < 141.07, 103 < 392.12
rep('margins against lem:s14-crossings', 3.1 < 14.39 and 33 < 321.67 and 27 < 141.07 and 103 < 392.12)

# --- the vector type
start = [j for j in range(1, len(L) + 1) if L[j - 1].startswith('| k | f | X_k + f |')][0]
j = start + 2
ks = []
while L[j - 1].startswith('|'):
    c = [t.strip().replace('−', '-') for t in L[j - 1].strip().strip('|').split('|')]
    kk, f, val = int(c[0]), int(c[1].replace('+', '')), int(c[2])
    lo = c[3].split('='); hi = c[4].split('=')
    a, b = int(lo[0].replace('²', '')), int(hi[0].replace('²', ''))
    X = kk * kk + 10**6 * (kk - 2)
    rep(f'k={kk} X_k+f', X + f == val)
    rep(f'k={kk} squares', a * a == int(lo[1]) and b * b == int(hi[1]) and b == a + 1 and a * a < val < b * b)
    ks.append((kk, f))
    j += 1
# independent recomputation of which (k, f) survive the congruences mod 8 and 25, 2 <= k <= 50
surv = []
for kk in range(2, 51):
    for f in (1, -1):
        X = kk * kk + 10**6 * (kk - 2)
        v = X + f
        if v % 8 not in (0, 1, 4):
            continue
        if v % 5 == 0 and v % 25 != 0:
            continue
        if v % 5 in (2, 3):
            continue
        surv.append((kk, f))
rep('the nine survivors', sorted(surv) == sorted(ks), str(sorted(surv)))
# and none of X_k + f, 2<=k<=50, is a square
rep('no X_k +- 1 is a square (2<=k<=50)', all(isqrt(kk*kk+10**6*(kk-2)+f)**2 != kk*kk+10**6*(kk-2)+f for kk in range(2, 51) for f in (1, -1)))
print('ALL OK' if ok else 'SOME FAIL')
