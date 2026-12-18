"""W-NS04 c04: orders, the Step 1/Step 2 bookkeeping, and the Ch 71 (D5) ranges and increments, in exact rationals.

A: orders of ups, q_eps = abar^2 ups, q_eps*l, T_eps = A* Op(ups) A L and Op(ups)* A, symbolically in s, m, delta.
B: Step 2: |<Op(ups) A L v, A v>| <= ||A L v||_((1-m)/2) ||Op(ups)* A v||_((m-1)/2) <= C(...) ||v||_(s-1+delta),
   absorbed by (c) of Step 2 when s - 1 + delta <= s - 1/2 + delta0, i.e. delta <= 1/2 + delta0.
   Step 1: Op(ups)* bounded on H^((m-1)/2) when -1 + delta <= 0.
C: Ch 71 (D5): the new symbol orders and the new Sobolev order lie in the box at every parameter of lem:fwd-box.
D: increments: g~ has d0 - 2 derivatives -> increment 2; D_0 <= M(100) + 4 = 20,104; d = 20,180.
Controls: a q one order higher is not absorbed; delta = 1 is not absorbed; sigma_* = 36 leaves the box [-71, 71];
an increment of 5 would move D_0 and d.
"""
import sympy as sp
from fractions import Fraction as Fr

res = []
def chk(name, cond):
    res.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

s, m, dl, d0 = sp.symbols('s m delta delta0', real=True)
k = s - (m - 1) / 2
o_ups = -1 + dl
o_q = 2 * k + o_ups
o_ql = o_q + m
o_T = k + o_ups + k + m
o_UA = o_ups + k
chk('A1 order(q_eps) = 2s - m + delta', sp.simplify(o_q - (2 * s - m + dl)) == 0)
chk('A2 order(q_eps*l) = order(T_eps) = 2s + delta', sp.simplify(o_ql - (2 * s + dl)) == 0 and sp.simplify(o_T - o_ql) == 0)
chk('A3 Op(ups)*A maps H^(s-1+delta) to H^((m-1)/2): (s - 1 + delta) - order = (m-1)/2',
    sp.simplify((s - 1 + dl) - o_UA - (m - 1) / 2) == 0)
chk('A4 Op(q_eps l) - T_eps has order 2s - 1 + delta (one below 2s + delta)', sp.simplify(o_T - 1 - (2 * s - 1 + dl)) == 0)
# B
absorb = lambda delta, delta0: Fr(-1) + delta <= Fr(-1, 2) + delta0      # (s - 1 + delta) <= (s - 1/2 + delta0)
chk('B1 absorbed for delta <= 1/2 (delta0 in (0, 1/4])', all(absorb(Fr(a, 8), Fr(b, 8)) for a in range(0, 5) for b in (1, 2)))
chk('B2 control: delta = 1 with delta0 = 1/4 is not absorbed', not absorb(Fr(1), Fr(1, 4)))
# a q one order higher (2s - m + 1 + delta) leaves ||v||_(s + delta) in the bound
chk('B3 control: q one order higher needs ||v||_(s+delta), not <= s - 1/2 + delta0',
    not (Fr(0) + Fr(1, 8) <= Fr(-1, 2) + Fr(1, 4)))
chk('B4 Step 1: Op(ups)* has order -1 + delta <= 0 for delta <= 1', all(Fr(-1) + Fr(a, 8) <= 0 for a in range(0, 9)))
# C: parameters of lem:fwd-box at which (D5) is used: (m, N, s_plus, sigma_star)
params = [(2, 13, 12, 34, 'G,B (2, s+1, 13)'), (2, 13, 11, 34, 'G,B (2, s, 13)'), (2, 11, 12, 32, 'Sv Step 2'),
          (2, 12, 12, 33, 'Sv Step 4'), (2, 0, 13, 13, 'Sv Step 3'), (2, 9, 13, 13, '(i) s=-9'),
          (2, 11, 13, 13, '(i) s=-11'), (2, 12, 13, 13, '(i) s=-12'), (2, 13, 13, 13, '(i) s=-13'),
          (2, 9, 13, 30, 'Sv s+2 Step 2'), (2, 9, 13, 31, 'Sv s+2 Step 4'), (2, 0, 13, 13, 'Sv s+2 Step 3'),
          (2, 13, 13, 13, '(R)')]
delta = Fr(1, 4)
ok_sym = ok_sob = ok_box = True
for (mm, N, sp_, sig, name) in params:
    lo_s, hi_s = Fr(-sig), Fr(min(sp_, sig))       # s_j in [s^- - tau, s^+], |.| <= sigma_*
    Kp = sig + mm + 2
    sym_lo, sym_hi = -2 * sig - mm - 1, 2 * sig + mm + 1
    new_sym = [Fr(-1) + delta, 2 * lo_s - mm + delta, 2 * hi_s - mm + delta, 2 * lo_s + delta, 2 * hi_s + delta]
    new_sob = [lo_s - 1 + delta, hi_s - 1 + delta]
    ok_sym &= all(sym_lo <= o <= sym_hi for o in new_sym)
    ok_sob &= all(-sig - N - mm - 2 <= o <= Kp for o in new_sob)
    ok_box &= all(-71 <= o <= 71 for o in new_sym) and all(-51 <= o <= 38 for o in new_sob)
chk('C1 new symbol orders in [-2 sigma_* - m - 1, 2 sigma_* + m + 1] at every parameter', ok_sym)
chk('C2 new Sobolev order s_j - 1 + delta in [-sigma_* - N - m - 2, K\'] at every parameter', ok_sob)
chk('C3 all inside the box of lem:fwd-box: symbols [-71, 71], Sobolev [-51, 38]', ok_box)
# the largest site explicitly
sig = 34; mm = 2
q_rng = (2 * (-34) - mm, 2 * 12 - mm); T_rng = (2 * (-34), 2 * 12)
print('   at (2, s+1, 13): q_eps orders', q_rng, '+ delta; T_eps orders', T_rng, '+ delta; Sobolev s_j - 1 + delta in',
      (-35, 11), '+ delta')
chk('C4 at the largest site q_eps in [-70, 22] + delta and T_eps in [-68, 24] + delta', q_rng == (-70, 22) and T_rng == (-68, 24))
chk('C5 control: sigma_* = 36 puts 2s_j + delta below -71', 2 * Fr(-36) + delta < -71 or 2 * Fr(-36) - 2 + delta < -71)
# the lower Sobolev bound needs N + m + 1 >= 0: true at every parameter (N >= 0), and a control where it fails
chk('C6 the tacit condition N >= -m - 1 holds at every parameter', all(N >= -mm - 1 for (mm, N, *_r) in params))
chk('C7 control: at N = -4, m = 2 the order s_j - 1 + delta falls below -sigma_* - N - m - 2',
    not (Fr(-13) - 1 + delta >= -13 - (-4) - 2 - 2))
# D: increments
M100 = 200 * 100 + 100
chk('D1 M(100) = 20,100', M100 == 20100)
D0 = max(M100 + 2, M100 + 4)              # (D5) with g~ at d0 - 2, and (Gamma) at 4
chk('D2 D_0 = M(100) + 4 = 20,104 with (D5) at 2', D0 == 20104)
chk('D3 a conservative count of 3 for (D5) leaves D_0 = 20,104', max(M100 + 3, M100 + 4) == 20104)
d = D0 + 49 + 10 + 11 + 1 + 5
chk('D4 d = 20,180', d == 20180)
chk('D5 control: an increment of 5 would give D_0 = 20,105 and d = 20,181',
    max(M100 + 5, M100 + 4) == 20105 and max(M100 + 5, M100 + 4) + 76 == 20181)
n_fail = sum(1 for _, ok in res if not ok)
print(f'{len(res) - n_fail} PASS, {n_fail} FAIL')
raise SystemExit(1 if n_fail else 0)
