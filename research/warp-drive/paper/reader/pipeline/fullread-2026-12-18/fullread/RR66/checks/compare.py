"""Compare parts (d) and (e) of sec:tab-d-worked (96-tables.md lines 16116-16584) with box.py's evaluation by the rules.

Run after box.py:  python3 compare.py [outer|inner]
Checks: each printed interval v +- r contains the interval the rules give; each printed number of (e) is at least the
number the rules give; reports the ratios printed/rules (radius in (d), number in (e)).
"""
import os, pickle, re, sys
from fractions import Fraction as Fr
from mpmath import mpf, mp
import parse, core

mp.prec = 200
form = sys.argv[1] if len(sys.argv) > 1 else 'outer'
D = pickle.load(open(os.path.join(core.HERE, 'cache_box_%s.pkl' % form), 'rb'))
Qc, Qb, KA = D['Qc'], D['Qb'], D['kappa']

L = parse.lines()
i_d = next(i for i, s in enumerate(L) if s.startswith('*(d) The jets of f_ll'))
i_e = next(i for i, s in enumerate(L) if s.startswith('*(e) The eight components'))
i_end = next(i for i, s in enumerate(L) if s.startswith('Hence κ(𝔟) = max_ab'))

NAMES = {'x': 'x', 'R': 'R', 'R_v': 'R_v', 'R_vv': 'R_vv', 'm_v': 'm_v', 'm_vv': 'm_vv', 'n_v': 'n_v',
         'n_vv': 'n_vv', 'W_v': 'W_v', '1/R': '1/R', 'ℓ_v': 'l_v', 'ℓ_vv': 'l_vv', 'S_v': 'S_v', 'S_vv': 'S_vv',
         'P_v': 'P_v', 'P_vv': 'P_vv', 'Q_v': 'Q_v', 'Q_vv': 'Q_vv', 'ζ_v': 'zeta_v', 'ζ_vv': 'zeta_vv',
         'A_v': 'A_v', 'A_vv': 'A_vv', 'B_v': 'B_v', 'B_vv': 'B_vv', 'ω': 'omega', 'k': 'k', 'L(k)': 'Lk',
         'Ric[g3](L, L)': 'RLL', 'M_A(L, L)': 'M_A(LL)', 'M_B(L, L)': 'M_B(LL)', 'N(L, L)': 'N(LL)', 'ρ': 'rho',
         'f_ll': 'f_ll'}

entries = []   # (name, where, text, first line)
cur = None
for ln in range(i_d + 3, i_e):
    s = L[ln].rstrip()
    if not s.strip():
        continue
    m = re.match(r'^(\S.*?) (at c|on 𝔟):\s+(.*)$', s)
    if m:
        cur = [m.group(1), m.group(2), m.group(3), ln + 1]
        entries.append(cur)
    else:
        cur[2] += ' ' + s.strip()

order = []
bad = 0
ratios = []
for name, where, txt, line in entries:
    if name not in order:
        order.append(name)
    pairs = re.findall(r'(\S+) ± (\S+)', txt)
    n_exp = 10 if where == 'at c' else 20
    assert len(pairs) == n_exp, (name, where, len(pairs))
    key = NAMES[name]
    comp = (Qc if where == 'at c' else Qb)[key]
    for idx, (v, r) in enumerate(pairs):
        v = parse.num(v); r = parse.num(r)
        clo, chi = mpf(comp[idx][0]), mpf(comp[idx][1])
        plo = mpf(v.numerator) / v.denominator - mpf(r.numerator) / r.denominator
        phi = mpf(v.numerator) / v.denominator + mpf(r.numerator) / r.denominator
        if not (plo <= clo and chi <= phi):
            bad += 1
            print('NOT CONTAINED line %d %s %s alpha=%s printed [%s, %s] rules [%s, %s]' % (
                line, name, where, core.multis(0, 3)[idx], mp.nstr(plo, 10), mp.nstr(phi, 10), mp.nstr(clo, 10),
                mp.nstr(chi, 10)))
        crad = (chi - clo) / 2
        if crad > 0:
            ratios.append((float(mpf(r.numerator) / r.denominator / crad), name, where, idx, line))
print('(d): %d quantities, %d entries, not contained: %d' % (len(order), sum(10 if w == 'at c' else 20
                                                                       for _, w, _, _ in entries), bad))
print('    order printed:', ', '.join(order))
ratios.sort()
print('    printed radius / rules radius: min %.4f, max %.4g' % (ratios[0][0], ratios[-1][0]))
big = [r for r in ratios if r[0] > 1.07]
print('    entries with printed radius > 1.07 x rules radius:', len(big))
for r in big[-8:]:
    print('       ', r)
onbox = [r for r in ratios if r[2] == 'on 𝔟' and r[0] > 1.0]
print('    on the box, max ratio among radii > 1e-3 relative to midpoint:',
      max((r for r in ratios if r[2] == 'on 𝔟'), key=lambda r: r[0]))

# ---- (e)
bad = 0
er = []
ab = None
for ln in range(i_e + 2, i_end):
    s = L[ln].strip()
    if not s:
        continue
    m = re.match(r'^f_(\w\w) at c:\s+(.*)$', s)
    if m:
        ab = m.group(1)
        vals = [parse.num(t) for t in m.group(2).split()]
        assert len(vals) == 10
        for v, c in zip(vals, KA[ab]['maxc']):
            c = mpf(c)
            if mpf(v.numerator) / v.denominator < c:
                bad += 1; print('(e) below rules', ab, 'at c', float(v), float(c))
            er.append((float(mpf(v.numerator) / v.denominator / c), ab, 'c'))
        continue
    m = re.match(r'^order 3 on 𝔟:\s+(.*)$', s)
    if m:
        vals = [parse.num(t) for t in m.group(1).split()]
        assert len(vals) == 10
        for v, c in zip(vals, KA[ab]['maxb']):
            c = mpf(c)
            if mpf(v.numerator) / v.denominator < c:
                bad += 1; print('(e) below rules', ab, 'on b', float(v), float(c))
            er.append((float(mpf(v.numerator) / v.denominator / c), ab, 'b'))
        continue
    m = re.match(r'^sums (\S+) \+ (\S+); κ_(\w\w)\(𝔟\) ≤ (\S+)$', s)
    assert m, s
    assert m.group(3) == ab
    for key, t in (('s1', m.group(1)), ('s2', m.group(2)), ('k', m.group(4))):
        v = parse.num(t); c = mpf(KA[ab][key])
        if mpf(v.numerator) / v.denominator < c:
            bad += 1; print('(e) below rules', ab, key, float(v), float(c))
        er.append((float(mpf(v.numerator) / v.denominator / c), ab, key))
    print('  f_%s: rules sums %.5e + %.5e = %.5e; printed %s + %s, kappa <= %s' % (
        ab, float(mpf(KA[ab]['s1'])), float(mpf(KA[ab]['s2'])), float(mpf(KA[ab]['k'])), m.group(1), m.group(2),
        m.group(4)))
er.sort()
print('(e): numbers below the rules:', bad, '; printed/rules min %.4f max %.4f' % (er[0][0], er[-1][0]))
print('     largest ratios:', er[-5:])
kmax = max(KA, key=lambda a: mpf(KA[a]['k']))
print('kappa(b) by the rules = %.6e, attained by f_%s' % (float(mpf(KA[kmax]['k'])), kmax))
