"""RIG-LIE: sensitivities of k3 (k3b, upper ends) at RIG-S1's sampled letter suprema (rig2/sens.py's lists; the decoupled
supremum), for the two cases RIG-S1 lists (seed 1, D_A and D*).  Floats in; a planning measurement, not a bound."""
import json, numpy as np
import k3b as KB
S1 = {'1A': ([10.84, 44.65, 2220], [3.673, 12.40, 51.49, 2552], [0.1868, 0.751, 1.739]),
      '1S': ([58.59, 699.8, 86169], [17.77, 64.52, 806.0, 98798], [0.997, 7.31, 32.9])}
a = lambda v: np.array([float(v)])
def k3(L, R, H, sb, nu):
    return float(KB.k3(a(L[0]), a(L[1]), a(L[2]), [a(x) for x in R], [a(x) for x in H], sb, nu)[0][0])
out = {}
for cs, (L, R, H) in S1.items():
    sb, nu = KB.case_consts(int(cs[0]), cs[1])
    b = k3(L, R, H, sb, nu)
    rec = {'k3': b, 'letters0': k3([0] * 3, [0] * 4, [0] * 3, sb, nu)}
    rec['L1x1.01'] = k3([L[0] * 1.01] + L[1:], R, H, sb, nu) / b
    rec['LR0x1.01'] = k3(L, [R[0] * 1.01] + R[1:], H, sb, nu) / b
    rec['H0x1.01'] = k3(L, R, [H[0] * 1.01] + H[1:], sb, nu) / b
    for f in (2, 10):
        rec['L1_LR0_H0_x%d' % f] = k3([L[0] * f] + L[1:], [R[0] * f] + R[1:], [H[0] * f] + H[1:], sb, nu) / b
        rec['crude_x%d' % f] = k3([L[0], L[1] * f, L[2] * f], [R[0]] + [x * f for x in R[1:]], [H[0]] + [x * f for x in H[1:]], sb, nu) / b
        rec['all_x%d' % f] = k3([x * f for x in L], [x * f for x in R], [x * f for x in H], sb, nu) / b
    for nm, i in (('L2', 1), ('L3', 2)):
        LL = list(L); LL[i] *= 10; rec[nm + 'x10'] = k3(LL, R, H, sb, nu) / b
    for i in range(1, 4):
        RR = list(R); RR[i] *= 10; rec['LR%dx10' % i] = k3(L, RR, H, sb, nu) / b
    for i in range(1, 3):
        HH = list(H); HH[i] *= 10; rec['H%dx10' % i] = k3(L, R, HH, sb, nu) / b
    out[cs] = rec
    print(cs, json.dumps({k: round(v, 5) for k, v in rec.items()}), flush=True)
json.dump(out, open('sens_s1.json', 'w'), indent=1)
