"""C_(E,r)^2 of eq:tl5-hft-ce (P-GRD3 lem:tl5-hft-leaf), computed: multiplicities e_j(r) of spin j in (2[0] + [1])^(x r)
by Clebsch-Gordan, m_(j1 j2)(r), and the series summed to 2 j1 < JMAX with the tail estimated from the last decade."""
import math, numpy as np
def mult(r):
    e = {0: 1}
    for _ in range(r):
        ne = {}
        for j, m in e.items():
            ne[j] = ne.get(j, 0) + 2 * m                      # 2[0]
            for jj in range(abs(j - 1), j + 2):               # [1] x [j]
                if j == 0 and jj != 1: continue
                ne[jj] = ne.get(jj, 0) + m
        e = ne
    return [e.get(j, 0) for j in range(max(e) + 1)]
def CE2(r, J2MAX=20000):
    e = mult(r); jmax = len(e) - 1
    # sum over n1 = 2 j1, n2 = 2 j2, n1 + n2 even, |j1 - j2| <= r (m vanishes otherwise)
    tot = 0.0; part = []
    for n1 in range(0, J2MAX):
        j1 = n1 / 2
        for n2 in range(max(0, n1 - 2 * jmax), n1 + 2 * jmax + 1):
            if (n1 + n2) % 2: continue
            j2 = n2 / 2
            lo, hi = abs(j1 - j2), j1 + j2
            m = sum(e[j] for j in range(int(lo), min(int(hi), jmax) + 1)) if lo <= jmax else 0
            if m == 0: continue
            tot += (n1 + 1) * (n2 + 1) * m / (1 + 2 * j1 * (j1 + 1) + 2 * j2 * (j2 + 1)) ** 2
        if n1 in (J2MAX // 2 - 1, J2MAX - 1): part.append(tot)
    # tail ~ C / n1: estimate C from the last half
    s1, s2 = part; n_a, n_b = J2MAX // 2, J2MAX
    Ct = (s2 - s1) / (1 / n_a - 1 / n_b)
    return e, tot / (2 * math.pi ** 2), (tot + Ct / n_b) / (2 * math.pi ** 2), (part[0]) / (2 * math.pi ** 2)
if __name__ == '__main__':
    for r in range(5):
        e, s, st, s3000 = CE2(r, 6000)
        print('r=%d e_j=%s  C_E^2 (2j1<6000) %.4f  with tail %.4f  (2j1<3000: %.4f)' % (r, e, s, st, s3000))
    print('merged C_(S3)^2 p_r:', 2353 / 12, 11773 / 12, 37057 / 12)
