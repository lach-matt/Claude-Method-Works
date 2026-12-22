#!/usr/bin/env python3
"""RR19 check: supports in prop:iv5-2-1 (2) and the order of the small parameters in the chains of
prop:iv5-7-1 / prop:iv5-7-2.

Part 1. The cut-off of the text, chi(x) = phi(beta - x)/(phi(beta - x) + phi(x - alpha)), phi(x) = e^(-1/x) (x > 0),
with alpha = 1, beta = 3 (chi_K: equal to 1 on [0, 1], supported in [0, 3)). In (2) the a priori symbol is the b_R
of (1) with the weight flipped, rho_K^(alpha_K) chi_K(X rho_K) chi_0 (psi psi'(l(dr) - H_j r))^(1/2): it is nonzero
wherever psi' != 0 and X rho_K < 3, i.e. up to rho_K < 3 delta (delta = 1/X), not only on rho_K <= 2 delta.
Part 2. The chains as printed, written as constraints on (delta_0 = corner delta, delta_s = sink delta, delta'):
  forward (ix): 2 delta' <= delta_0 ;  forward (x): delta_s <= delta'/2      => delta_s <= delta_0/4
  adjoint (ii): 2 delta' <= delta_s ;  adjoint (iii): E at rho_sf <= 2 delta_0 must lie where (ii)'s B_0 lives,
                rho_sf <= delta'  => 2 delta_0 <= delta'                    => delta_0 <= delta_s/4
  With delta_0, delta_s fixed once ("There is delta"), both cannot hold; each proposition must hold for every
  sufficiently small delta (true by its proof: delta := 1/X, any larger X).
  adjoint (vii): E of prop:iv5-2-1 (2) at rho_K up to 3 delta_c (or 2 delta_c as printed) must lie where (iv)'s B_0
  lives, rho_K <= 1/t_2 with t_2 > t_1 >= 2/(delta_0 delta_r)  => delta_c < delta_0 delta_r / 6.
Exact arithmetic where possible (sympy), the cut-off evaluated with mpmath.
"""
import itertools
import mpmath as mp
import sympy as sp

ok = True
mp.mp.dps = 30


def phi(x):
    return mp.e ** (-1 / x) if x > 0 else mp.mpf(0)


def chi(x, a=1, b=3):
    return phi(b - x) / (phi(b - x) + phi(x - a))


for x in [mp.mpf(0), 1, 2, mp.mpf('2.5'), mp.mpf('2.9'), 3]:
    print(f"chi_K({x}) = {mp.nstr(chi(x), 8)}")
ok &= chi(mp.mpf('2.5')) > 0 and chi(mp.mpf('2.9')) > 0 and chi(3) == 0 and chi(1) == 1
# psi' != 0 on (55/50, 60/50) eps_c: psi equal to 1 on |r - r_c| <= 55/50 eps_c, supported in < 60/50 eps_c
psi = lambda y: chi(y, mp.mpf(55) / 50, mp.mpf(60) / 50)     # y = |r - r_c| / eps_c
dpsi = mp.diff(psi, mp.mpf('1.15'))
print("psi'(1.15) =", mp.nstr(dpsi, 8))
ok &= dpsi != 0
print("Part 1: the a priori symbol of (2) is nonzero at rho_K = 2.5 delta, outside the printed set:", ok)

# Part 2: no fixed (delta_0, delta_s) satisfies both chains
d0, ds, dpf, dpa = sp.symbols('delta_0 delta_s deltaprime_fwd deltaprime_adj', positive=True)
fwd = [2 * dpf <= d0, ds <= dpf / 2]
adj = [2 * dpa <= ds, 2 * d0 <= dpa]
# implied: ds <= d0/4 and d0 <= ds/4  => ds <= ds/16 impossible for ds > 0
grid = [sp.Rational(k, 64) for k in range(1, 65)]
found = False
for a, b in itertools.product(grid, grid):
    # forward feasible iff exists dpf with 2dpf <= a, b <= dpf/2  iff 2b <= a/2 iff b <= a/4
    # adjoint feasible iff exists dpa with 2dpa <= b, 2a <= dpa iff 2a <= b/2 iff a <= b/4
    if b <= a / 4 and a <= b / 4:
        found = True
print("Part 2: a pair (delta_0, delta_s) serving both chains exists on the grid:", found)
ok &= not found
# symbolic: combine
print("  forward needs delta_s <= delta_0/4; adjoint needs delta_0 <= delta_s/4; together delta_s <= delta_s/16")
# (vii): delta_c < delta_0 delta_r/6
dr_, dc = sp.symbols('delta_r delta_c', positive=True)
t1 = 2 / (d0 * dr_)
cond = sp.simplify((1 / (3 * dc)) - t1)          # need 1/(3 delta_c) > t_2 > t_1
print("  adjoint (vii): need 1/(3 delta_c) > t_2 > t_1 = 2/(delta_0 delta_r), i.e. delta_c < delta_0 delta_r/6")
print("ALL OK" if ok else "FAIL")
