"""Exact-arithmetic check of the time supports in the repaired prop:ii-d-3-6 (reader's edition, Ch16).

All sets are in t^flat (written T below). Every quantity is affine in (t_minus, omega_0, lambda, eta_0), so the checks
are done with Fractions over a grid, plus the boundary cases lambda = omega_0/8 and lambda -> 0+.
Run: python3 -I supports.py
"""
from fractions import Fraction as F
import itertools

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def sets(tm, w, lam):
    """Return the time sets of the proof as closed intervals or half-lines (lower, upper)."""
    psi_one_from = tm - F(3, 8) * w - lam / 4          # psi_- = 1 for T >= this
    supp_psi_lo = tm - F(3, 8) * w - lam / 2           # psi_- = 0 for T <= this
    e_minus = (tm - F(3, 8) * w - lam / 2, tm - F(3, 8) * w - lam / 4)
    phi_E = (tm - F(3, 8) * w - 3 * lam / 4, tm - F(3, 8) * w - lam / 8)
    gamma_lo = tm - F(3, 8) * w
    return psi_one_from, supp_psi_lo, e_minus, phi_E, gamma_lo


# 1. The statement, any admissible (t_minus, omega_0, eta_0, lambda)
grid_eta = [F(1, 2), F(1, 3), F(1, 10), F(1, 1000)]
grid_w = [F(1), F(1, 2), F(1, 4), F(1, 7), F(1, 100)]
for eta, w in itertools.product(grid_eta, grid_w):
    for tm in [1 - eta + w / 2 + F(1, 10**6), F(1), F(3, 2), F(100)]:
        if not tm - w / 2 > 1 - eta:
            continue
        for lam in [w / 8, w / 16, w / 10**6]:
            psi1, lo, em, ph, g = sets(tm, w, lam)
            # supp Psi inside {T >= tm - 7w/16} and above 1 - eta (collar condition)
            check(lo >= tm - F(7, 16) * w, f"suppPsi lower {tm,w,lam}")
            check(lo > 1 - eta, f"suppPsi above collar {tm,w,lam,eta}")
            # e_- support strictly inside the phi_E time set
            check(ph[0] < em[0] and em[1] < ph[1], f"e_- in phi_E {tm,w,lam}")
            # (1): phi_E set (where E is elliptic) inside {T >= tm - w/2}
            check(ph[0] > tm - w / 2, f"(1) {tm,w,lam}")
            # (4): R-part of the phi_E set inside {T <= tm - w/4}, strictly
            check(ph[1] < tm - w / 4, f"(4) {tm,w,lam}")
            # Gamma = R cap {T >= tm - 3w/8} lies where psi_- = 1, and phi_E set misses Gamma
            check(g > psi1, f"Gamma in psi=1 {tm,w,lam}")
            check(ph[1] < g, f"phi_E misses Gamma {tm,w,lam}")
            # (3): B elliptic at R cap {T >= tm}, since tm >= tm - 3w/8
            check(tm >= g, f"(3) {tm,w,lam}")

# 2. omega_0 = 1 reproduces the old gaps 1/2, 3/8, 1/4, 7/16, 1/8 of the unrepaired statement
w = F(1)
check((w / 2, F(3, 8) * w, w / 4, F(7, 16) * w, w / 8) == (F(1, 2), F(3, 8), F(1, 4), F(7, 16), F(1, 8)), "omega_0=1")

# 3. The uses: t_minus = 1, omega_0 = eta_0/2, lambda <= omega_0/8 = eta_0/16  (eta_0 scaled to 1 by linearity)
eta = F(1)
tm, w = F(1), eta / 2
check(tm - w / 2 > 1 - eta, "condition at t_minus=1")
for lam in [w / 8, w / 16, w / 10**6]:
    psi1, lo, em, ph, g = sets(tm, w, lam)
    check(lo >= 1 - F(7, 32) * eta, f"commutant >= 1 - 7eta/32 ({lam})")
    check(em[1] <= 1 - F(3, 16) * eta, f"e_- set <= 1 - 3eta/16 ({lam})")
    check(ph[0] >= 1 - F(15, 64) * eta, f"phi_E >= 1 - 15eta/64 ({lam})")
    check(ph[1] < 1 - eta / 8, f"WF'(E) cap R <= 1 - eta/8 ({lam})")
    # kernel localisation: base point T <= 1 - 3eta/16, |T - t_*| < eta/32 on K, kernel within eta/32 in t_*
    tstar_base_sup = em[1] + eta / 32 if lam else None
    tstar_base_sup = (1 - F(3, 16) * eta) + eta / 32
    check(tstar_base_sup == 1 - F(5, 32) * eta, "base t_* < 1 - 5eta/32")
    check(tstar_base_sup + eta / 32 == 1 - eta / 8, "kernel t_* < 1 - eta/8")
    check(1 - eta / 8 <= 1, "t^flat <= t_* < 1")

# 4. The remark: room for lowering t_minus in the inductions of sec:ii-d1-7
# (1 - a) - omega_0/2 > 1 - eta_0 with omega_0 = eta_0/2  <=>  a < 3 eta_0/4
for a in [F(0), F(1, 2), F(74, 100), F(3, 4), F(76, 100)]:
    ok = (1 - a) - (eta / 2) / 2 > 1 - eta
    check(ok == (a < F(3, 4) * eta), f"room 3eta/4 at a={a}")
    if ok:  # commutant still above the collar edge, and the e_- set still below 1
        psi1, lo, em, ph, g = sets(1 - a, eta / 2, eta / 16)
        check(lo > 1 - eta and em[1] < 1, f"shifted supports a={a}")

# 5. Threshold arithmetic: delta' = (p1 - 1/2 - alpha)/4; Q >= 4(p1 - 2delta' - 1/2 - alpha) = 8 delta' (collar),
#    4(p1 - delta' - 1/2 - alpha) = 12 delta' (over Omega); c = 4 delta'
for p1, alpha in [(F(0), F(-1)), (F(1, 3), F(-2, 3)), (F(5), F(4))]:
    d = (p1 - F(1, 2) - alpha) / 4
    if d <= 0:
        continue
    check(4 * (p1 - 2 * d - F(1, 2) - alpha) == 8 * d, "8 delta'")
    check(4 * (p1 - d - F(1, 2) - alpha) == 12 * d, "12 delta'")

print("FAIL" if fails else "PASS", len(fails))
for m in fails:
    print("  ", m)
