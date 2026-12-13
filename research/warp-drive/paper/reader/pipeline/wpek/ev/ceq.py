"""C_(E,r)(y)^2 of lem:tl5-hfp-leaf (P-GRD10), computed: (1/(2 pi^2)) sum d/(y0 + y1 c + c^2), c = 2j1(j1+1) + 2j2(j2+1),
d = (2j1+1)(2j2+1) m_(j1j2)(r); multiplicities as in g0f/ce.py; summed to 2 j1 < J2MAX with the tail ~ C/n1 estimated
from the last half (as ce.py). C_(E,r)(1,1)^2 is C^sharp^2; with y0 = y1 = 1 and c^2 + 2c + 1 the code reproduces ce.py."""
import math, numpy as np
from functools import lru_cache
def mult(r):
    e = {0: 1}
    for _ in range(r):
        ne = {}
        for j, m in e.items():
            ne[j] = ne.get(j, 0) + 2 * m
            for jj in range(abs(j - 1), j + 2):
                if j == 0 and jj != 1: continue
                ne[jj] = ne.get(jj, 0) + m
        e = ne
    return [e.get(j, 0) for j in range(max(e) + 1)]
@lru_cache(maxsize=None)
def terms(r, J2MAX):
    e = mult(r); jmax = len(e) - 1; N1, D, C = [], [], []
    for n1 in range(0, J2MAX):
        j1 = n1 / 2
        for n2 in range(max(0, n1 - 2 * jmax), n1 + 2 * jmax + 1):
            if (n1 + n2) % 2: continue
            j2 = n2 / 2; lo, hi = abs(j1 - j2), j1 + j2
            m = sum(e[j] for j in range(int(lo), min(int(hi), jmax) + 1)) if lo <= jmax else 0
            if m == 0: continue
            N1.append(n1); D.append((n1 + 1) * (n2 + 1) * m); C.append(2 * j1 * (j1 + 1) + 2 * j2 * (j2 + 1))
    return np.array(N1), np.array(D, float), np.array(C, float)
def C2(r, y0, y1, J2MAX=40000, old=False):
    n1, d, c = terms(r, J2MAX)
    den = (1 + c) ** 2 if old else (y0 + y1 * c + c * c)
    t = d / den
    s2 = t.sum(); s1 = t[n1 < J2MAX // 2].sum()
    Ct = (s2 - s1) / (1 / (J2MAX // 2) - 1 / J2MAX)
    return (s2 + Ct / J2MAX) / (2 * math.pi ** 2)
if __name__ == '__main__':
    for r in range(5):
        o = 6 * C2(r, 1, 1, old=True); s = C2(r, 1, 1)
        print('r=%d  6C_(E,r)^2 %.4f  C^sharp^2 %.4f  ratio of constants %.4f' % (r, o, s, math.sqrt(s / o)))
    for mu in (1e-4, 1e-5, 3e-6):
        for s_ in (1.0, 0.5):
            y0, y1 = mu ** (-2 * s_), mu ** (-s_)
            print('mu %g s %.2f: q3 %.4f q2 %.4f' % (mu, s_, math.sqrt(C2(3, y0, y1) / C2(3, 1, 1)), math.sqrt(C2(2, y0, y1) / C2(2, 1, 1))))
