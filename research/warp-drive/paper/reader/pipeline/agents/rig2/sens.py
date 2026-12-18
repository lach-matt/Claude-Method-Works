import sys, math, numpy as np
sys.path.insert(0, '../g0d'); sys.path.insert(0, '../g0e')
import cg2 as C2
def k3(Lk, LR, H, sb, nu, N=4):
    B = C2.Nat(Lk, LR, sb, nu)
    cs = [C2.c2(n, B) + sb * C2.c3(n, B) for n in range(N + 1)]
    Q = [[0.0] * (N + 1) for _ in range(N + 1)]
    for j in range(N + 1): Q[j][j] = 1.0
    for j in range(1, N + 1):
        for s in range(j):
            m = math.comb(j, s + 1); j0 = j - 1 - s
            for jj in range(j0 + 1): Q[j][jj] += m * H[s] * Q[j0][jj]
    terms = [cs[j] + sum(nu ** ((j - jj) / 2) * Q[j][jj] * (cs[jj] + 1) for jj in range(j)) for j in range(N)]
    return 1.6 * max(terms), cs, terms
cases = {'1A': ([0, 10.84, 44.65, 2220, 2.5e5], [3.673, 12.40, 51.49, 2552, 2.9e5], [0.1868, 0.751, 1.739, 20.4], 1e-4, 1e-5 ** (11 / 16)),
         '1S': ([0, 58.59, 699.8, 86169, 1.3e7], [17.77, 64.52, 806.0, 98798, 1.4e7], [0.997, 7.31, 32.9, 417], 3e-4, 1e-6 ** 0.75)}
for nm, (Lk, LR, H, sb, nu) in cases.items():
    K, cs, terms = k3(Lk, LR, H, sb, nu)
    print(nm, 'K3 %.2f' % K, 'cs', ['%.1f' % c for c in cs], 'terms', ['%.1f' % t for t in terms])
    print('  floor (Lam=0,H=0): %.2f' % k3([0] * 5, [0] * 5, [0] * 4, sb, nu)[0])
    for i in range(1, 4):
        L2 = list(Lk); L2[i] *= 10; print('  Lam_%d x10: %.2f' % (i, k3(L2, LR, H, sb, nu)[0]), end='')
        L2 = list(Lk); L2[i] *= 2; print('  x2: %.2f' % k3(L2, LR, H, sb, nu)[0])
    for i in range(0, 4):
        L2 = list(LR); L2[i] *= 10; print('  LR_%d x10: %.2f' % (i, k3(Lk, L2, H, sb, nu)[0]), end='')
        L2 = list(LR); L2[i] *= 2; print('  x2: %.2f' % k3(Lk, L2, H, sb, nu)[0], end='')
        L2 = list(LR); L2[i] *= 1.01; print('  x1.01: %.3f' % k3(Lk, L2, H, sb, nu)[0])
    for i in range(0, 3):
        L2 = list(H); L2[i] *= 10; print('  H_%d x10: %.2f' % (i, k3(Lk, LR, L2, sb, nu)[0]), end='')
        L2 = list(H); L2[i] *= 2; print('  x2: %.2f' % k3(Lk, LR, L2, sb, nu)[0])
