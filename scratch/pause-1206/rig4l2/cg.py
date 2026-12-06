"""G0d: the nonlinear constants of P-GRD eq:tl5-hfg-cn, vectorised over points (deduced from the text; computed)."""
import math, itertools, numpy as np
G0C = math.sqrt(5) + 0.25
FB = [1, 1, 3, 13, 75, 541, 4683, 47293, 545835]

def stirling2(k, r):
    return sum((-1) ** i * math.comb(r, i) * (r - i) ** k for i in range(r + 1)) // math.factorial(r)

_COMP = {}
def comps(n, m):
    if (n, m) not in _COMP:
        out = []
        for c in itertools.product(range(n + 1), repeat=m):
            if sum(c) == n:
                mult = math.factorial(n)
                for ci in c:
                    mult //= math.factorial(ci)
                out.append((c, mult))
        _COMP[(n, m)] = out
    return _COMP[(n, m)]

def S(n, m, fac):
    """Sigma^m_n of prod_i fac[i](k_i); fac[i] is a callable or None (weight 1)"""
    acc = 0.0
    for c, mult in comps(n, m):
        t = mult
        for i, k in enumerate(c):
            if fac[i] is not None:
                t = t * fac[i](k)
        acc = acc + t
    return acc

class Bounds:
    def __init__(self, Lk, LR, lam=None):
        """Lk[k] (k = 0..N, Lk[0] = 0), LR[k] (k = 0..N): arrays or numbers"""
        self.Lk, self.LR = Lk, LR
        N = len(Lk) - 1
        if lam is None:
            lam = [1.0] + [sum(math.factorial(r) * stirling2(k, r) * 5 ** ((r + 1) / 2) * Lk[k] ** r for r in range(1, k + 1)) for k in range(1, N + 1)]
        self.lam = lam
        self.lamhat = [math.sqrt(5)] + list(lam[1:])
    def b1(self, k): return 1.0 if k == 0 else 1 + (2 ** (k + 1) - 2) * self.Lk[k]
    def b2(self, k): return 1.0 if k == 0 else 1 + (7 / 3) * (4 ** k - 1) * np.maximum(self.Lk[k], self.Lk[k] ** 2)
    def bg(self, k): return G0C if k == 0 else FB[k] * G0C ** (k + 1) * (self.Lk[k] + 1) ** k
    def bH(self, k): return 1.0 if k == 0 else (2 * k + 1) * self.bg(k)
    def L(self, k): return self.lam[k]
    def Lh(self, k): return self.lamhat[k]
    def R(self, k): return self.LR[k]

def c_g(n, B):
    return (S(n, 2, [B.bH, B.b2]) - 1 + 5 * S(n, 3, [B.bH, B.R, None]) + 16 * S(n, 4, [B.bg, B.bg, B.b1, B.b1]))

def c_Q(n, B):
    return (S(n, 4, [B.L, None, B.L, B.b2]) - 1 + 5 * S(n, 5, [B.L, None, B.L, B.R, None])
            + 16 * S(n, 4, [B.Lh, B.Lh, B.b1, B.b1]))

def c_3(n, B):
    bgl = lambda k: B.bg(k) + B.Lh(k)
    return (S(n, 6, [B.bg, None, B.L, None, B.L, B.b2]) - G0C + 5 * S(n, 7, [B.bg, None, B.L, None, B.L, B.R, None])
            + 16 * S(n, 6, [B.bg, None, B.L, bgl, B.b1, B.b1]))

if __name__ == '__main__':
    one = [0.0] + [1.0] * 6
    B = Bounds(one, [1.0] * 7, lam=[1.0] * 7)
    print('c^g_n (all bounds 1):', ' '.join('%.3g' % c_g(n, B) for n in range(7)))
    print('c^Q_n (all bounds 1):', ' '.join('%.3g' % c_Q(n, B) for n in range(7)))
    print('c^3_n (all bounds 1):', ' '.join('%.3g' % c_3(n, B) for n in range(7)))
    Bs = Bounds([0.0] * 7, [1.0] + [0.0] * 6, lam=[1.0] + [0.0] * 6)
    print('seed c^Q_n (|R| = 1):', ' '.join('%.0f' % c_Q(n, Bs) for n in range(7)), ' (81 + 5)2^n - 1:', ' '.join('%d' % (86 * 2 ** n - 1) for n in range(7)))

class Bounds2(Bounds):
    """Lever estimate (deduced, not proved in P-GRD): each factor L^(B_i) g of the expansion of L^K g^-1 bounded by its own
    letters' Lambda_(|B_i|), with Lambda_a Lambda_b <= Lambda_1 Lambda_(a+b-1) (true for the factorial growth measured):
    (Lambda_k + 1)^k -> (Lambda_k + 1)(Lambda_1 + 1)^(k-1), Lambda_k^r -> Lambda_k Lambda_1^(r-1)."""
    def __init__(self, Lk, LR):
        N = len(Lk) - 1
        lam = [1.0] + [sum(math.factorial(r) * stirling2(k, r) * 5 ** ((r + 1) / 2) * Lk[k] * Lk[1] ** (r - 1) for r in range(1, k + 1)) for k in range(1, N + 1)]
        Bounds.__init__(self, Lk, LR, lam)
    def bg(self, k): return G0C if k == 0 else FB[k] * G0C ** (k + 1) * (self.Lk[k] + 1) * (self.Lk[1] + 1) ** (k - 1)
