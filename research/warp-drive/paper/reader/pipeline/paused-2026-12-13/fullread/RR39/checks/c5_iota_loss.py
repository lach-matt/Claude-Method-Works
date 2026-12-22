# lem:ec-closed-forms (e): the proof's loss d_iota = 6 + ceil(max(0,-s)) + ceil(1/2 - s) + 2 ceil(l_I - Re k),
# s := min(1/2, 2 - Re k) - delta, against the stated closed form eq:ec-iota-loss
#   6 + ceil(max(0, Re k - 2 + delta)) + ceil(max(0, Re k - 3/2) + delta) + 2 ceil(l_I - Re k).
# Exact rationals. Shows agreement for delta < 1/2 and failure for delta > 1/2; then checks the sup = 12 claims.
from fractions import Fraction as F
from math import ceil

def proof_loss(rk, d, lI):
    s = min(F(1, 2), 2 - rk) - d
    return 6 + ceil(max(F(0), -s)) + ceil(F(1, 2) - s) + 2 * ceil(lI - rk)

def stated(rk, d, lI):
    return 6 + ceil(max(F(0), rk - 2 + d)) + ceil(max(F(0), rk - F(3, 2)) + d) + 2 * ceil(lI - rk)

grid = [F(i, 97) for i in range(-300, 340)]
bad_small, bad_large = [], []
for lI in [F(301, 100), F(13, 4), F(349, 100)]:
    for d in [F(1, 1000), F(1, 10), F(49, 100), F(51, 100), F(7, 10), F(9, 10)]:
        for rk in grid:
            if rk >= lI:
                continue
            s = min(F(1, 2), 2 - rk) - d
            if (s - F(1, 2)).denominator == 1:
                continue
            a, b = proof_loss(rk, d, lI), stated(rk, d, lI)
            if a != b:
                (bad_small if d < F(1, 2) else bad_large).append((float(lI), float(d), float(rk), a, b))
print("disagreements with delta < 1/2:", len(bad_small))
print("disagreements with delta > 1/2:", len(bad_large), "e.g.", bad_large[:3])
assert not bad_small and bad_large

# sup claims: 3 < l_I < 3.5, delta < 3.5 - l_I, lambda_- in (l_I - 2, 3/2): sup over [lambda_-, l_I - eps] is 12.
for lI in [F(301, 100), F(13, 4), F(349, 100)]:
    for d in [F(1, 1000), (F(7, 2) - lI) * F(99, 100)]:
        lam = (lI - 2 + F(3, 2)) / 2
        vals = [stated(rk, d, lI) for rk in grid if lam <= rk < lI and (min(F(1, 2), 2 - rk) - d - F(1, 2)).denominator != 1]
        assert max(vals) == 12, (lI, d, max(vals))
        assert stated(F(2), d, lI) == 12
        # (f): l' = 2 ceil(l_I) + 10 + sup d_iota = 30
        assert 2 * ceil(lI) + 10 + max(vals) == 30
print("sup d_iota = 12 and l' = 30 confirmed on the grid")
