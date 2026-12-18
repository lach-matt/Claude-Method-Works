#!/usr/bin/env python3
"""Exact-rational checks of the exponent and weight inequalities used in chapter 44 (unit RR30).

Constants (as fixed in the paper): lambda_sharp = 3/2 + delta, delta in (0, 1/4);
0 < eps_K < eps_plus < delta;  w_plus = 5 + eps_plus;  alpha in (4, 4 + eps_K];
eta_1 < eta_2 in (eps_K, eps_plus);  alpha_1 in (2, 3) with alpha_1 < alpha - 2.
Lambda: contains lambda_sharp and 3, closed under +1; Re >= lambda_sharp on Lambda.
Gap (G): no element of Lambda has real part in (2, 2+eps_K] or (3, 3+eps_K];
(G+): none in (3, 3+eps_plus].

Every inequality is checked with Fractions on a grid of admissible constants; real parts of exponents
are sampled on a grid of [lambda_sharp, 2] (pi_1 M_rot) and of (2, 3 + eta_2) (v1 coefficients of q),
the latter filtered by (G).
"""
from fractions import Fraction as F
import itertools, sys

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

def grid(a, b, n):
    """n interior points of (a, b), exact."""
    return [a + (b - a) * F(i, n + 1) for i in range(1, n + 1)]

def in_gap(x, eK):
    return (2 < x <= 2 + eK) or (3 < x <= 3 + eK)

count = 0
for delta in grid(F(0), F(1, 4), 5):
    lam = F(3, 2) + delta
    for eK, ep in itertools.combinations(grid(F(0), delta, 4), 2):  # eK < ep < delta
        wplus = 5 + ep
        for alpha in [4 + eK * F(i, 4) for i in range(1, 5)]:          # alpha in (4, 4+eK]
            for eta1, eta2 in itertools.combinations(grid(eK, ep, 3), 2):
                eps = min(eK, delta, eta1) / 100                        # a small epsilon > 0
                alpha1 = alpha - 2 - (alpha - 4) / 2                    # some alpha_1 < alpha - 2, in (2, 3)
                count += 1
                # line 89 / lem:s25-p6: kappa_nu - eps > alpha, kappa_nu > lam + 3
                check(lam + 3 - eps > alpha, "kappa")
                # line 104: Re lam + 2 + lam_sharp > w_plus for Re lam >= lam_sharp
                check(2 * lam + 2 > wplus, "plain weight above w_+")
                # line 145: tower terms a^(3), a^(4): Re lam + 3 - eps > alpha
                check(lam + 3 - eps > alpha, "a^(3) terms")
                # lem:iii-i15-2-1 / Step 1: rotation-row K+-weight Re lam - eps > 1 > alpha_1 - 2
                check(lam - eps > 1 and 1 > alpha1 - 2 and 2 < alpha1 < 3, "rotation rows above base")
                # lambda_sharp + 1 is in Lambda, real part > 2, so (G) forces > 2 + eK
                check(lam + 1 > 2 + eK and not in_gap(lam + 1, eK), "lam_sharp + 1 vs (G)")
                # lem:iii-i15-2-4: at b0 rotation-row rates Re lam + 1 > alpha - 2 >= beta - 2
                for re in grid(lam, F(2), 4) + [F(2)]:
                    check(re + 1 > alpha - 2, "b0 rotation rates")
                    check(re + 1 - eps > alpha - 2, "Re lam + 1 - eps > beta - 2")
                    # k = K: rotation rows at b have rate Re lam <= 2 < alpha - 2
                    check(re < alpha - 2, "rates at k = K")
                # prop:iii-i15-2-2 (b): level 2 rate alpha0 + 1 >= 2 + eta1 > 2 + eK >= alpha - 2
                check(2 + eta1 > 2 + eK and 2 + eK >= alpha - 2, "level-2 v1 rate")
                # Step 3 (2): R_q m_rows K+-weight (lam + alpha - 3) > alpha_1; w_+ > 4
                check(lam + alpha - 3 > alpha1 and wplus > 4, "R_q m_rows")
                # Step 3 (2): r^nu K+-weight Re e_nu + a_K - eps > alpha_1 with Re e_nu >= lam - 1, a_K >= 4 + eK
                check(lam - 1 + 4 + eK - eps > alpha1, "r^nu K+-weight")
                # w_0 = min(alpha - 2, lam - 1) = lam - 1 < alpha - 2
                check(min(alpha - 2, lam - 1) == lam - 1 and lam - 1 < alpha - 2, "w_0")
                # (Ex3) at b, rotation-row exponents lambda + j, Re lambda in [lam_sharp, 2]
                for i in (0, 1, 2):
                    t = alpha - 2 + i
                    check(2 + i < t <= 2 + i + eK, "alpha - 2 + i interval")
                    for re in grid(lam, F(2), 6) + [lam, F(2)]:
                        for j in range(0, 8):
                            check(re + j != t, "(Ex3) rotation rows: Re(lambda + j) = alpha - 2 + i")
                # (Ex3) at b, v1 coefficients of q: z in Lambda, 2 < Re z < 3 + eta_2, z + j in Lambda
                # line 638: Re z < 3 + eta_2 < 3 + eps_plus, and (G+) excludes (3, 3 + eps_plus]
                check(3 + eta2 < 3 + ep, "3 + eta_2 < 3 + eps_plus")
                for re in grid(F(2), 3 + eta2, 40):
                    if in_gap(re, eK):
                        continue                                       # excluded by (G)
                    if 3 < re <= 3 + ep:
                        continue                                       # excluded by (G+)
                    check(re <= 3, "(G+) gives Re z <= 3")
                    for j in range(0, 8):
                        if in_gap(re + j, eK):
                            continue
                        check(re + j != alpha - 2 and re + j != alpha - 1, "(Ex3) q: alpha-2, alpha-1")
                        if re + j == alpha:
                            check(j >= 1, "(Ex3) q: alpha forces j >= 1")
                    check(re < 4 < alpha, "Re z < 4 < alpha")

print(f"constant tuples checked: {count}")
if fails:
    from collections import Counter
    print("FAIL", Counter(fails))
    sys.exit(1)
print("all inequalities hold")
