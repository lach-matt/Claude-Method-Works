"""Part (e) of sec:tab-d-worked: the two sums of eq:tl5-certificate and kappa_ab formed, in exact arithmetic, from the
printed four-digit maxima, against the printed sums and kappa_ab (a hand check of the kind rem:tl5-how-checked invites).

Run: python3 check_e_sums.py
"""
import re
from fractions import Fraction as Fr
import parse, core

L = parse.lines()
i_e = next(i for i, s in enumerate(L) if s.startswith('*(e) The eight components'))
i_end = next(i for i, s in enumerate(L) if s.startswith('Hence κ(𝔟) = max_ab'))
MI = core.multis(0, 3)
H = (Fr(1, 128), Fr(1, 128), Fr(1, 256))
hp = [H[0] ** a[0] * H[1] ** a[1] * H[2] ** a[2] for a in MI]
for ln in range(i_e + 2, i_end):
    s = L[ln].strip()
    m = re.match(r'^f_(\w\w) at c:\s+(.*)$', s)
    if m:
        ab = m.group(1); c = [parse.num(t) for t in m.group(2).split()]; continue
    m = re.match(r'^order 3 on 𝔟:\s+(.*)$', s)
    if m:
        b = [parse.num(t) for t in m.group(1).split()]; continue
    m = re.match(r'^sums (\S+) \+ (\S+); κ_(\w\w)\(𝔟\) ≤ (\S+)$', s)
    if m:
        s1 = sum(x * h for x, h in zip(c, hp[:10])); s2 = sum(x * h for x, h in zip(b, hp[10:]))
        p1, p2, pk = (parse.num(m.group(i)) for i in (1, 2, 4))
        flags = []
        if s1 > p1: flags.append('first sum %.6e > printed %s' % (s1, m.group(1)))
        if s2 > p2: flags.append('second sum %.6e > printed %s' % (s2, m.group(2)))
        if s1 + s2 > pk: flags.append('total %.6e > printed kappa %s' % (s1 + s2, m.group(4)))
        print('line %d f_%s: from printed maxima %.6e + %.6e = %.6e; printed %s + %s, kappa <= %s  %s' % (
            ln + 1, ab, s1, s2, s1 + s2, m.group(1), m.group(2), m.group(4), '; '.join(flags) or 'consistent'))
