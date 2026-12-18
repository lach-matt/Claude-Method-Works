"""Recompute every constant Lambda^F_gamma (both kinds, five fields, 2 <= |gamma| <= 7) exactly and compare with
sec:tab-d-constants (96-tables.md lines 12360-12473) and with part (b) of sec:tab-d-worked.

Run: python3 check_lambda.py
"""
from fractions import Fraction
import core, parse

for n, vals in ((24, (25, 4900, 586040)), (30, (31, 9455, 1754848)), (15, (16, 1240, 59024))):
    for a in range(3):
        assert core.theta(n, a) == vals[a] == core.theta_formula(n, a), (n, a)
print('Theta values of lem:tl5-rounding: OK')

D = core.load(7)
lam = core.lambdas(D)
pc = parse.constants()
gam = core.multis(2, 7)
assert len(gam) == 116
bad = 0
margins = []
for kind in (1, 2):
    for F in core.FIELDS:
        for g, s in zip(gam, pc[kind][F]):
            printed = parse.num(s)
            exact, rounded = lam[(kind, F, g)]
            if printed != rounded:
                bad += 1
                print('MISMATCH', kind, F, g, s, float(exact), float(rounded))
            margins.append((float(printed / exact), kind, F, g))
print('constants checked:', 2 * 5 * 116, 'mismatches:', bad)
margins.sort()
print('smallest printed/exact ratio:', margins[0], ' largest:', margins[-1])

# part (b) of the worked box: same numbers for the first kind
L = parse.lines()
txt = L[16304 - 1:16358]
# locate lines between '*(b)' and '*(c)'
i0 = next(i for i, s in enumerate(L) if s.startswith('*(b) The constants'))
i1 = next(i for i, s in enumerate(L) if s.startswith('*(c) The fields on'))
blk = {}
F = None
for s in L[i0 + 2:i1]:
    s = s.strip()
    if not s:
        continue
    if s[:2] in ('R:', 'm:', 'n:', 'W:', 's:'):
        F = s[0]
        blk[F] = s[2:].split()
    else:
        blk[F].extend(s.split())
bad_b = 0
for F in core.FIELDS:
    assert len(blk[F]) == 116, (F, len(blk[F]))
    for g, s1, s2 in zip(gam, blk[F], pc[1][F]):
        if parse.num(s1) != parse.num(s2):
            bad_b += 1
            print('(b) differs from sec:tab-d-constants', F, g, s1, s2)
print('part (b) lines', i0 + 1, '-', i1, ': 580 numbers, differences from sec:tab-d-constants:', bad_b)
