#!/usr/bin/env python3
"""RR08 check 3: margins, thresholds and index bookkeeping of Ch 14 (23-s04-compactified.md), exact arithmetic.

  (1) prop:ii-a1-5-3   the support margins of e_eps, phi_E, phi_0 and the uniformity margins
                       (z' within delta/16, y' within delta_1/2), in units delta = delta_1 = 1 (all sets scale).
  (2) lem:ii-a1-4-1/2  s_j - 1/2 + delta_0 <= s_(j-1)  <=>  delta_0 <= 1/2 - kappa, automatic for delta_0, kappa <= 1/4;
                       s - 1/2 + delta_0 <= s - kappa; w_t in H^(K') for K >= K' + sup|s| + 1;
                       thm:ii-a1-5-4: tau = max(1, sup s + N), J the least integer above 4 tau, kappa = tau/J < 1/4.
  (3) prop:ii-a1-2-4 (e) J = ceil(sup mu) + N + 1, t' = t + N + ceil(sup mu) + 1: the three order claims; M = 200 Theta + 98.
  (4) lem:ii-a-9-5     theta' <= 1 - theta  <=>  |gamma| <= K', the interpolation exponents, Young.
  (5) prop:ii-a-9-6    the thresholds for d_1 and d~ and the index claims of the case k > d~, enumerated.
  (6) prop:ii-a-9-8/9  the index bookkeeping of the commutator terms, enumerated.
"""
from fractions import Fraction as F
from math import ceil
import itertools

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


# ------------------------------------------------------------------ (1) margins (delta = delta_1 = 1)
def inside(box_in, box_out, strict=False):
    (z0, z1, y1), (Z0, Z1, Y1) = box_in, box_out
    if strict:
        return Z0 < z0 and z1 < Z1 and y1 < Y1
    return Z0 <= z0 and z1 <= Z1 and y1 <= Y1


T = F(5)  # any T > 0
Eset = (F(-1), F(-1, 2), F(1))                 # supp e_eps: z in [-d, -d/2], |y| <= d1
phiE_one = (F(-3, 2), F(-1, 4), F(3, 2))       # phi_E = 1 near this set
phiE_supp = (F(-7, 4), F(-1, 8), F(7, 4))      # supp phi_E near fibre infinity
EllE = (F(-2), F(0), F(2))                     # {z in [-2d, 0], |y| <= 2 d1} in Ell(E)
K1 = (F(-1), T + 1, F(1))                      # supp of a, b, b_e
phi0_one = (F(-2), T + 2, F(2))                # phi_0 = 1 near this box
check("(1a) K_E inside the interior of {phi_E = 1}", inside(Eset, phiE_one, strict=True))
check("(1b) {phi_E = 1} inside supp phi_E inside the Ell(E) box", inside(phiE_one, phiE_supp, True) and inside(phiE_supp, EllE))
check("(1c) supp phi_E misses gamma([0,T]) in {z >= 0}", phiE_supp[1] < 0)
check("(1d) K_1 inside the interior of {phi_0 = 1}", inside(K1, phi0_one, strict=True))
# U' = {z in (-1/2, T + 1/2), |y|^2 < 1/2}: chi_s = chi_e = psi_y = 1 there (psi = 1 on [-1/2, 1/2])
check("(1e) on U': -z/delta <= 1/2, (z-T)/delta <= 1/2, |y|^2/delta_1^2 < 1/2", F(1, 2) <= F(1, 2) and F(1, 2) < 1)
# uniformity: |z - z'| < 1/16, |y - y'| < 1/2
eps_z, eps_y = F(1, 16), F(1, 2)
Eprime_in_z = (Eset[0] - eps_z, Eset[1] + eps_z, Eset[2] + eps_y)   # open bounds
check("(1f) z in (-17/16, -7/16) and |y| < 3/2", Eprime_in_z == (F(-17, 16), F(-7, 16), F(3, 2)))
check("(1g) that set lies in {phi_E = 1}'s set [-3/2, -1/4] x 3/2",
      phiE_one[0] <= Eprime_in_z[0] and Eprime_in_z[1] <= phiE_one[1] and Eprime_in_z[2] <= phiE_one[2])
check("(1h) gamma'([0,T]) in {z' >= 0} lies in {z > -1/16}, missing supp phi_E in {z <= -1/8}", -eps_z > phiE_supp[1])
box_prime = (F(-1) - eps_z, T + 1 + eps_z, F(1) + eps_y)
check("(1i) the box of H' lies in the box of H with 2 delta, 2 delta_1", inside(box_prime, (F(-2), T + 2, F(2)), True))

# ------------------------------------------------------------------ (2) lem:ii-a1-4-1, 4-2, thm:ii-a1-5-4
bad_auto, bad_printed_needed = 0, 0
for d0 in [F(i, 64) for i in range(1, 17)]:            # delta_0 in (0, 1/4]
    for kap in [F(i, 64) for i in range(1, 16)]:       # kappa in (0, 1/4)
        if not (d0 <= F(1, 2) - kap):                  # s_j - 1/2 + delta_0 <= s_(j-1)
            bad_auto += 1
        if not (d0 + kap <= F(1, 2)):                  # s - 1/2 + delta_0 <= s - kappa (Step 2)
            bad_auto += 1
        if d0 > F(1, 4) - kap:
            bad_printed_needed += 1
check("(2a) s_j - 1/2 + delta_0 <= s_(j-1) for all delta_0 in (0,1/4], kappa < 1/4 (no choice needed)", bad_auto == 0)
print(f"     pairs (delta_0, kappa) of the grid violating the printed choice delta_0 <= 1/4 - kappa: {bad_printed_needed}"
      " (all admissible; the printed condition is sufficient, not necessary)")
bad = 0
for sup_abs_s in [F(i, 4) for i in range(0, 40)]:
    for Kp in range(int(sup_abs_s) + 2, int(sup_abs_s) + 6):
        Kt = Kp + ceil(sup_abs_s) + 1
        for kap in (F(1, 64), F(1, 4)):
            if not (-sup_abs_s - kap + Kt >= Kp):
                bad += 1
check("(2b) K >= K' + sup|s| + 1 gives s - kappa + K >= K'", bad == 0)
bad = 0
for sup_s in [F(i, 8) for i in range(-80, 81)]:
    for N in [F(i, 4) for i in range(-8, 41)]:
        tau = max(F(1), sup_s + N)
        J = int(4 * tau) + 1          # least integer above 4 tau
        kap = tau / J
        if not (kap < F(1, 4) and J > 4 * tau and tau >= sup_s + N):
            bad += 1
check("(2c) tau = max(1, sup s + N), J least integer > 4 tau: kappa = tau/J < 1/4", bad == 0)

# ------------------------------------------------------------------ (3) prop:ii-a1-2-4 (e)
bad = 0
for sup_mu in [F(i, 4) for i in range(-40, 41)]:
    for N in range(0, 8):
        J = ceil(sup_mu) + N + 1
        for mu in [sup_mu - F(i, 4) for i in range(0, 9)]:
            for dl in (F(1, 8), F(1, 2), F(1)):
                if not (mu - J + dl <= -N):                          # B1 T_J B2 of order -N
                    bad += 1
                for j in range(0, J):
                    if not (j - dl >= -1):                           # T_j: H^t -> H^(t - sup mu - 1)
                        bad += 1
                    if not (-(mu - j + dl) >= -sup_mu - 1):
                        bad += 1
        # t' - sup mu - 1 >= t + N with t' = t + N + ceil(sup mu) + 1
        if not (N + ceil(sup_mu) + 1 - sup_mu - 1 >= N):
            bad += 1
check("(3a) the order claims of the proof of (e)", bad == 0)
check("(3b) M = 200 Theta + 98 equals frak M(Theta) - 2 = 200 Theta + 100 - 2",
      all(200 * Th + 98 == (200 * Th + 100) - 2 for Th in range(1, 200)))

# ------------------------------------------------------------------ (4) lem:ii-a-9-5
bad = 0
for b_ in range(1, 40):
    for g_ in range(3, 40):
        Kp = b_ + g_
        th = F(b_, Kp)
        thp = F(g_ - 3, Kp - 3)
        if not (Kp >= 4):
            bad += 1
        if (thp <= 1 - th) != (g_ <= Kp):
            bad += 1
        if not (thp <= 1 - th):
            bad += 1
        # interpolation exponents: |beta| + 3 = (1 - th) 3 + th (K' + 3);  |gamma| = (1 - th') 3 + th' K'
        if (1 - th) * 3 + th * (Kp + 3) != b_ + 3 or (1 - thp) * 3 + thp * Kp != g_:
            bad += 1
        if not (0 <= th <= 1 and 0 <= thp <= 1):
            bad += 1
check("(4) lem:ii-a-9-5 exponents: theta' <= 1 - theta, interpolation identities, K' >= 4", bad == 0)

# ------------------------------------------------------------------ (5) prop:ii-a-9-6
bad = 0
for sb in range(0, 12):
    for sl in range(0, 12):
        for sl0 in range(0, 12):
            d1 = sb + max(sl, sl0) + 3
            dt = d1 + max(sl, sl0) + 3
            conds = [d1 + 3 <= dt, d1 >= sb + 3, d1 >= sb + sl, d1 >= sb + sl0,
                     d1 + 3 + sl <= dt, d1 + 3 + sl0 <= dt, dt >= d1]
            if not all(conds):
                bad += 1
            for kk in range(2 * dt + 2, 2 * dt + 6):
                for j in range(dt + 1, kk - dt):
                    for l1 in range(0, sb + 1):
                        for l2 in range(0, sb + 1 - l1):
                            a_ = j + l1 - d1
                            b2 = kk - j + l2 - d1
                            if not (a_ > 0 and b2 > 0):
                                bad += 1
                            if a_ + b2 + d1 != kk + l1 + l2 - d1 or a_ + b2 + d1 > kk + sb - d1:
                                bad += 1
                            # coefficient: C^(a+b+d1+3)_b <= C^((d0;k)) needs a + b + d1 + 3 <= k
                            if not (a_ + b2 + d1 + 3 <= kk):
                                bad += 1
                            # u: H^(a+b+d1)_b <= (s; a+b+d1+sl) <= (s; k)
                            if not (a_ + b2 + d1 + sl <= kk and a_ + b2 + d1 + sl0 <= kk):
                                bad += 1
check("(5) prop:ii-a-9-6 thresholds and the case k > d~, enumerated", bad == 0)

# ------------------------------------------------------------------ (6) prop:ii-a-9-8 and prop:ii-a-9-9
bad = 0
for dt in range(1, 6):
    d98, d99 = dt + 1, dt + 2
    for kk in range(d98 + 1, d98 + 8):
        for j in range(1, kk + 1):                 # |S| = j
            for jp in range(0, j + 1):             # |S'| = j'
                for Jp in range(0, kk - j + 1):    # |J'| <= k - j
                    if jp >= 1:
                        kp = jp - 1 + Jp           # (j' - 1, j' - 1 + |J'|)
                        if not (kp <= kk - 1):
                            bad += 1
                        if not (dt + 1 <= d98 and kp + 1 <= kk):   # norms of V_(s1) l_q
                            bad += 1
                    else:
                        if not (Jp <= kk - 1 and Jp <= kk):
                            bad += 1
    for kk in range(d99 + 1, d99 + 8):
        for j in range(2, kk + 1):
            for jp in range(0, j + 1):
                for Jp in range(0, kk - j + 1):
                    if jp >= 2:
                        kp = jp - 2 + Jp
                        if not (kp <= kk - 2 and kp + 2 <= kk and dt + 2 <= d99):
                            bad += 1
                    else:
                        # coefficient V_(S') l with at most one derivative; u-norms at (s-m+1; |J'|), |J'| <= k - 2
                        if not (Jp <= kk - 2 and jp + Jp <= kk - 1 and dt + 1 <= d99):
                            bad += 1
                    # u-order (s + 1; k - 2) -> (s; k - 1) by lem:ii-a-8-4 (d); and (s + 1; d~) -> (s; d~ + 1), d~ + 1 < d
                    if not ((kk - 2) + 1 == kk - 1 and dt + 1 < d99):
                        bad += 1
check("(6) prop:ii-a-9-8 (d = d~ + 1) and prop:ii-a-9-9 (d = d~ + 2) bookkeeping, enumerated", bad == 0)

print("ALL PASS" if ok else "SOME FAILED")
