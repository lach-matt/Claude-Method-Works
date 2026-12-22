# Second reader, RR39: independent checks of RR39-m1 and RR39-n1 (chapter 49), exact rationals only.
#
# m1. The proof of lem:ec-closed-forms (e) gives d = 6 + ceil(max(0,-s)) + ceil(1/2 - s) + 2 ceil(l_I - Re k) with
#     s = min(1/2, 2 - Re k) - delta (Step 5 of thm:iii-g1-3-1, which only asks delta > 0 and s - 1/2 not an integer).
#     The statement prints 6 + ceil(max(0, Re k - 2 + delta)) + ceil(max(0, Re k - 3/2) + delta) + 2 ceil(l_I - Re k).
#     Claim: the stated value never exceeds the proof's; they agree for every delta in (0, 1/2]; for delta > 1/2 the
#     stated value is smaller at every Re k < 2 - delta (by ceil(delta - 1/2) >= 1); and on Re k >= 3/2 they agree for
#     every delta > 0 (so every use with Re k >= lambda_sharp > 3/2 is unaffected whatever delta is).
# n1. The exact counts behind the brackets of (d) and (e) of prop:fwd-calculus, from eq:fwd-local and eq:fwd-ecount
#     with n = 5 (fixed by the text: 2L' = e(6T + 7) for A = B = T), against the linear bounds 34T + 32, 58T + 16.
from fractions import Fraction as F
from math import ceil

half = F(1, 2)


def proof(rk, d, lI):
    s = min(half, 2 - rk) - d
    return 6 + ceil(max(F(0), -s)) + ceil(half - s) + 2 * ceil(lI - rk)


def stated(rk, d, lI):
    return 6 + ceil(max(F(0), rk - 2 + d)) + ceil(max(F(0), rk - F(3, 2)) + d) + 2 * ceil(lI - rk)


rks = [F(i, 240) for i in range(-1200, 840)]
deltas = [F(j, 480) for j in range(1, 241)] + [F(j, 100) for j in range(51, 300, 7)]
lIs = [F(301, 100), F(13, 4), F(349, 100), F(9, 2), F(1, 3)]
n = agree_small = bad_small = bad_large_lo = bad_large_hi = 0
for lI in lIs:
    for d in deltas:
        for rk in rks:
            if rk >= lI:
                continue
            s = min(half, 2 - rk) - d
            if (s - half).denominator == 1:
                continue
            n += 1
            a, b = proof(rk, d, lI), stated(rk, d, lI)
            assert a >= b, (rk, d, lI, a, b)
            if d <= half:
                bad_small += a != b
            elif rk < F(3, 2):
                bad_large_lo += a != b
                if rk < 2 - d:
                    assert a - b == ceil(d - half) >= 1, (rk, d, lI, a, b)
            else:
                bad_large_hi += a != b
print('m1: %d admissible grid points' % n)
print('m1: disagreements, delta <= 1/2: %d; delta > 1/2 and Re k < 3/2: %d; delta > 1/2 and Re k >= 3/2: %d'
      % (bad_small, bad_large_lo, bad_large_hi))
assert bad_small == 0 and bad_large_lo > 0 and bad_large_hi == 0


def e(x):  # least even integer strictly above x (chapter 49, before eq:fwd-local)
    return x + 2 if x % 2 == 0 else x + 1


nn = 5
for T in (99, 100, 101, 102):
    # (d): K(T, 2T + 2) + (J_C - 1) + 2(J_R - 1), J_C = 7T + 3, J_R = 6T + 3
    J1 = 2 * T + 2 * (2 * T + 2) + 1
    K = J1 + 6 + e(nn + 1 + J1 + T + (2 * T + 2))
    d_exact = K + (7 * T + 3 - 1) + 2 * (6 * T + 3 - 1)
    # (e), r = 6, S = 2T: J_C = 14T + 1, B = 7T + 6, J_R = 9T + 1, last entry of eq:fwd-ecount
    JC, B, JR = 14 * T + 1, 7 * T + 6, 9 * T + 1
    e_exact = JC + B + e(nn + 1 + JC + 5 * T) + 2 * (JR - 1)
    print('n1: T=%d  (d) exact %d, 34T + 32 = %d;  (e) exact %d, 58T + 16 = %d'
          % (T, d_exact, 34 * T + 32, e_exact, 58 * T + 16))
    assert d_exact <= 34 * T + 32 and e_exact <= 58 * T + 16
    assert (d_exact == 34 * T + 32) == (T % 2 == 1) and (e_exact == 58 * T + 16) == (T % 2 == 1)
print('ALL OK')
