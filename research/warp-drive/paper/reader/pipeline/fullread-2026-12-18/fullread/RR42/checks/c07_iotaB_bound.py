"""RR42 check 7 (finding RR42-m1): the lower bound for iota_B in the proof of lem:tr-z3 (a).
The proof writes  iota_B > min(2 + x/2, 2 + x - 1/100) >= 2 + 7687h  for l >= 123 (x = h l(l+2) <= 70).
lem:tr-large (a) gives |iota_B - 2 - x| < 1/100 always and iota_B in (2 + x/2, 2 + 3x/2) for x <= 1/2.
Exact rationals."""
from fractions import Fraction as Fr
hm = Fr('4.76e-11')
bad = 0
for h in (Fr(1, 10**6), Fr(5, 10**7), hm):
    for l in (123, 142, 143, 300, 1000):
        x = h*l*(l+2)
        if x > 70:
            continue
        mn = min(2 + x/2, 2 + x - Fr(1, 100))
        mx = max(2 + x/2, 2 + x - Fr(1, 100))
        lhs_ok = mn >= 2 + 7687*h
        if not lhs_ok:
            bad += 1
        print(f"h={float(h):.3e} l={l:5d} x={float(x):.6f}  min-2={float(mn-2):+.3e}  max-2={float(mx-2):+.3e}"
              f"  7687h={float(7687*h):.3e}  min>=2+7687h: {lhs_ok}  max>=2+7687h: {mx >= 2 + 7687*h}")
        assert mx >= 2 + 7687*h          # the repaired chain holds
print("cases where the printed min-chain fails:", bad)
# the repaired chain in general: for l >= 123, x >= 15375h, so x/2 >= 7687.5h; and iota_B > 2 + x/2 for all x <= 70:
# x <= 1/2 by lem:tr-large (a); x > 1/2 since then x - 1/100 > x/2.
assert all(x - Fr(1, 100) > x/2 for x in (Fr(1, 2) + Fr(1, 10**9), Fr(1), Fr(70)))
assert 123*125 == 15375 and Fr(15375, 2) >= 7687
