"""Room bookkeeping in lem:ii-e-3-3 (exact rationals).

(a) Omega_1 (final time T1) inside Omega_2 with room delta, so Omega_2's final face may be at t = T1 + delta.
    prop:ii-e-3-2 is used with t_- = T0 - w/2, t_+ = T1 + delta/2; its operators have kernels in K x K,
    K a compact neighbourhood of scri+ cap {t_- - w <= t_* <= t_+ + w}.  For G P u~ = G f, K must lie in U_2,
    i.e. strictly below the final face: need t_+ + w < T1 + delta.
(b) Omega_3 has initial face T0 - delta; t_- = T0 - delta/2, t_+ = T1 + w/2; K must lie in V_3, i.e. strictly
    above T0 - delta: need t_- - w > T0 - delta.
Other constraints used in the proof: t_- - w >= 1 - eta0 (so that eq:ii-e-1-2 with 2 delta' holds there, and
>= 1/2), the E_- kernel bound t_- + w/8 = T0 - 3w/8, and w <= 1.
"""
from fractions import Fraction as Fr


def check(rule, delta, eta0, T0=Fr(1) - Fr(1, 2) * Fr(1, 2), T1=Fr(3)):
    w = rule(delta, eta0)
    a_tp = T1 + delta / 2
    a_tm = T0 - w / 2
    b_tm = T0 - delta / 2
    room_a = (T1 + delta) - (a_tp + w)        # must be > 0
    room_b = (b_tm - w) - (T0 - delta)        # must be > 0
    low_a = a_tm - w - (1 - eta0)             # must be >= 0
    low_b = b_tm - w - (1 - eta0)             # must be >= 0 when T0 - delta >= 1 - eta0
    ek = (a_tm + w / 8) - (T0 - Fr(3, 8) * w)  # must be 0
    return w, room_a, room_b, low_a, low_b, ek


printed = lambda d, e: min(d / 2, e / 4)
repaired = lambda d, e: min(d / 4, e / 4)
eta0 = Fr(1, 2)
for delta in [Fr(1, 8), Fr(1, 4), Fr(1, 32), Fr(1)]:
    T0 = Fr(1)
    for name, rule in [("printed  min(delta/2, eta0/4)", printed), ("repaired min(delta/4, eta0/4)", repaired)]:
        w, ra, rb, la, lb, ek = check(rule, delta, eta0, T0=T0)
        # (b) needs T0 - delta >= 1 - eta0 as hypothesis; only report low_b when that holds
        hyp_b = T0 - delta >= 1 - eta0
        print(f"delta={delta} {name}: w={w}  room(a)={ra}  room(b)={rb}  "
              f"t_- - w >= 1-eta0 (a): {la >= 0}  (b): {(lb >= 0) if hyp_b else 'n/a'}  E_- kernel ok: {ek == 0}")
print("printed rule: room is 0 whenever delta <= eta0/2 (both (a) and (b)); repaired rule leaves delta/4.")
