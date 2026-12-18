"""R2-T check 2 (finding RR42-n1): the integers of prop:uc-data-order (d), exact integers.

In the class of eq:vii-0-1: L_P <= 39, K = 22d + 306 + L_P, d_1 = K - 14, N = K + 3.
In the class E_0^1/2:      L_P <= 44, d_1 = 22d + 292 + L_P, k1 = d_1 + 4.
d <= D_NM of thm:uc-integer. Shows which class each printed bound belongs to.
"""
from fractions import Fraction as Fr

D_NM = 142_555_436_217_695_100_271_475_851_685_218_689_090
printed_K = 3_136_219_596_789_292_205_972_468_737_074_811_160_325
printed_22D = 3_136_219_596_789_292_205_972_468_737_074_811_159_980

assert 22 * D_NM == printed_22D
L0_first, L0_half, J = 23, 28, 8
LP_first, LP_half = L0_first + 2 * J, L0_half + 2 * J
assert (LP_first, LP_half) == (39, 44)

K_first = 306 + LP_first
d1_first = 292 + LP_first
N_first = K_first + 3
d1_half = 292 + LP_half
k1_half = d1_half + 4
print("first class: K <= 22D +", K_first, " d_1 <= 22D +", d1_first, " N <= 22D +", N_first)
print("half class : d_1 <= 22D +", d1_half, " k1 <= 22D +", k1_half)
assert (K_first, d1_first, N_first) == (345, 331, 348)
assert (d1_half, k1_half) == (336, 340)
assert 22 * D_NM + 345 == printed_K and printed_K < Fr(313622, 10**5) * 10**39
# in the half class the printed d_1 bound is not what the proof gives
assert d1_half > d1_first
print("printed 22D_NM + 331 is the first class's d_1 bound; the half class's proof gives 22D_NM + 336")

# the half-class K* bounds of (d), as a cross-check that the half class reads 340
kb = 22 * D_NM + 340
up = 4 * kb**2 + 48 * kb + 109
assert up < Fr(393435, 10**5) * 10**79
print("K* upper bound with kbar = 22D_NM + 340:", f"{float(up):.6e}", "< 3.93435e79")
