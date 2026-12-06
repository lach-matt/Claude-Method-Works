"""G0e: the constants of P-GRD2 def:tl5-hfs-bounds and eq:tl5-hfs-cn, vectorised (deduced from the text; computed)."""
import math, itertools, numpy as np
import sys; sys.path.insert(0, '../g0d')
from cg import S
G0C = math.sqrt(5) + 0.25

def compositions(k):
    out = []
    for cuts in itertools.product((0, 1), repeat=k - 1):
        a, cur = [], 1
        for c in cuts:
            if c:
                a.append(cur); cur = 1
            else:
                cur += 1
        a.append(cur); out.append(tuple(a))
    return out

class Nat:
    """Lk[a], LR[a] (a = 0..N; Lk[0] unused) -> lambda^nat, b^nat_g, beta1^nat, beta2^nat, weighted by nu^(a/2)"""
    def __init__(self, Lk, LR, sb, nu=1.0):
        N = len(Lk) - 1
        self.L = [Lk[0]] + [nu ** (a / 2) * Lk[a] for a in range(1, N + 1)]
        self.LR = [nu ** (a / 2) * LR[a] for a in range(N + 1)]
        g1 = 1 + 2 * sb
        self.lam = [1.0]; self.bg_ = [G0C]
        for k in range(1, N + 1):
            lam = 0.0; bg = 0.0
            for a in compositions(k):
                mult = math.factorial(k)
                for ai in a:
                    mult //= math.factorial(ai)
                p = 1.0; q = 1.0
                for ai in a:
                    p = p * self.L[ai]; q = q * (self.L[ai] + 1)
                lam = lam + mult * p; bg = bg + mult * g1 ** (len(a) + 1) * q
            self.lam.append(lam); self.bg_.append(bg)
        self.lamhat = [math.sqrt(5)] + self.lam[1:]
    def b1(self, k):
        return 1.0 if k == 0 else 1 + 2 * sum(math.comb(k, j) * self.L[j] for j in range(1, k + 1))
    def b2(self, k):
        if k == 0:
            return 1.0
        acc = 1.0
        for l in range(1, k + 1):
            for j in range(1, l + 1):
                inner = 7 + 10 * sum(math.comb(l - j, i) * self.L[i] for i in range(1, l - j + 1)) if l - j >= 1 else 7.0
                acc = acc + math.comb(l - 1, j - 1) * self.L[j] * inner
        return acc
    def lm(self, k): return self.lam[k]
    def lh(self, k): return self.lamhat[k]
    def bg(self, k): return self.bg_[k]
    def R(self, k): return self.LR[k]

def c2(n, B):
    return (S(n, 4, [B.lm, None, B.lm, B.b2]) - 1 + 5 * S(n, 5, [B.lm, None, B.lm, B.R, None])
            + 16 * S(n, 4, [B.lh, B.lh, B.b1, B.b1]))

def c3(n, B):
    bgl = lambda k: B.bg(k) + B.lh(k)
    return (S(n, 6, [B.bg, None, B.lm, None, B.lm, B.b2]) - G0C + 5 * S(n, 7, [B.bg, None, B.lm, None, B.lm, B.R, None])
            + 16 * S(n, 6, [B.bg, None, B.lm, bgl, B.b1, B.b1]))

if __name__ == '__main__':
    B = Nat([0.0] + [1.0] * 6, [1.0] * 7, sb=0.125)
    print('c^(2nat)_n at Lambda = 1:', ' '.join('%.3g' % c2(n, B) for n in range(7)), '| lambda^nat_k:', B.lam)
    for LR0 in (10.0, 1.0):
        Lk = [0.0] + [10.0 ** (a + 1) for a in range(1, 7)]; LR = [LR0] + [10.0 ** (a + 1) for a in range(1, 7)]
        print('illustration (Lambda_a = 10^(a+1), LR_0 = %g): c2_6(1e-5) = %.3g, c2_6 = %.3g' % (LR0, c2(6, Nat(Lk, LR, 0.125, 1e-5)), c2(6, Nat(Lk, LR, 0.125))))
