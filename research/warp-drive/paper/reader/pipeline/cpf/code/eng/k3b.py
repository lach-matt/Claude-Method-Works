"""RIG-LIE: k3 (lem:tl5-hfy-abs at N = 4, the bounds of def:tl5-hfs-bounds / eq:tl5-hfs-cn, the recursion of
eq:tl5-hfxi-recursion) in outward-rounded Ball arithmetic, vectorised over cells, evaluated upward:
    k3^nat(nu) = (8/5) max_(j <= 3) ( c^nat_j(nu) + sum_(j' < j) nu^((j-j')/2) Q^Xi_(j j') (c^nat_(j')(nu) + 1) ),
    Q^Xi_(jj) = 1,  Q^Xi_(jj') = sum_m C(j, m+1) H'_m Q^Xi_(j-1-m, j'),
c^nat_n = c^(2nat)_n + s_flat c^(3nat)_n formed with nu^(a/2) Lambda_a, nu^(a/2) Lambda^R_a (the formulas of g0e/cg2.py and
rig2/sens.py, transcribed with exact constants).  Every term is a sum of products of nonnegative numbers with positive
coefficients, less the constants 1 and g0, so k3 is nondecreasing in each letter: evaluated at upper bounds of the letters
on a cell, the upper end of the result bounds k3 at every point of the cell."""
import math, itertools
import numpy as np
import ball as BL
from ball import Ball, U

SQ5 = Ball(np.array(5.0)).sqrt()
G0C = SQ5 + 0.25


def dec(x):
    """a Ball containing the decimal number written as x (x = fl(decimal), relative error <= U)"""
    x = float(x)
    return Ball(np.array(x), np.array(abs(x) * 2 * U))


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


def Ssum(n, m, fac, shape):
    acc = Ball(np.zeros(shape))
    for c, mult in comps(n, m):
        t = Ball(np.full(shape, float(mult)))
        for i, k in enumerate(c):
            if fac[i] is not None:
                t = t * fac[i](k)
        acc = acc + t
    return acc


class Nat:
    def __init__(self, Lk, LR, sb, nu, N=4):
        """Lk[1..N], LR[0..N]: Balls (arrays); sb, nu: Balls"""
        shape = LR[0].shape
        self.shape = shape
        one = Ball(np.ones(shape))
        nh = [one, nu.sqrt() * one, nu * one, nu * nu.sqrt() * one, nu * nu * one]
        self.L = [None] + [nh[a] * Lk[a] for a in range(1, N + 1)]
        self.LR = [nh[a] * LR[a] for a in range(N + 1)]
        g1 = sb * 2.0 + 1.0
        self.lam = [one]; self.bg_ = [G0C * one]; self.bbar_ = [G0C * one]
        for k in range(1, N + 1):
            lam = Ball(np.zeros(shape)); bg = Ball(np.zeros(shape)); bbar = Ball(np.zeros(shape))
            for a in compositions(k):
                mult = math.factorial(k)
                for ai in a:
                    mult //= math.factorial(ai)
                p = one; q = one
                for ai in a:
                    p = p * self.L[ai]; q = q * (self.L[ai] + 1.0)
                gp = one
                for _ in range(len(a) + 1):
                    gp = gp * g1
                lam = lam + p * float(mult); bg = bg + gp * q * float(mult); bbar = bbar + gp * p * float(mult)
            self.lam.append(lam); self.bg_.append(bg); self.bbar_.append(bbar)
        self.lamhat = [SQ5 * one] + self.lam[1:]
        self.one = one

    def b1(self, k):
        if k == 0: return self.one
        acc = self.one
        for j in range(1, k + 1):
            acc = acc + self.L[j] * float(2 * math.comb(k, j))
        return acc

    def b2(self, k):
        if k == 0: return self.one
        acc = self.one
        for l in range(1, k + 1):
            for j in range(1, l + 1):
                inner = Ball(np.full(self.shape, 7.0))
                for i in range(1, l - j + 1):
                    inner = inner + self.L[i] * float(10 * math.comb(l - j, i))
                acc = acc + self.L[j] * inner * float(math.comb(l - 1, j - 1))
        return acc

    def lm(self, k): return self.lam[k]
    def lh(self, k): return self.lamhat[k]
    def bg(self, k): return self.bg_[k]
    def bbar(self, k): return self.bbar_[k]
    def R(self, k): return self.LR[k]


def c2(n, B):
    sh = B.shape
    return (Ssum(n, 4, [B.lm, None, B.lm, B.b2], sh) - 1.0 + Ssum(n, 5, [B.lm, None, B.lm, B.R, None], sh) * 5.0
            + Ssum(n, 4, [B.lh, B.lh, B.b1, B.b1], sh) * 16.0)


def c3(n, B):
    sh = B.shape
    bgl = lambda k: B.bg(k) + B.lh(k)
    return (Ssum(n, 6, [B.bg, None, B.lm, None, B.lm, B.b2], sh) - G0C + Ssum(n, 7, [B.bg, None, B.lm, None, B.lm, B.R, None], sh) * 5.0
            + Ssum(n, 6, [B.bg, None, B.lm, bgl, B.b1, B.b1], sh) * 16.0)



def cH(n, B, sb):
    """c^(H)_n(nu') of eq:tl5-hfpsi-count, B formed with nu'"""
    sh = B.shape
    return Ssum(n, 3, [B.lm, B.lm, None], sh) - 1.0 + sb * (Ssum(n, 4, [B.bbar, B.lm, B.lm, None], sh) - G0C)


def _Qmat(Hb, zero, asb, N):
    Q = [[None] * N for _ in range(N)]
    for j in range(N):
        Q[j][j] = asb(1.0)
    for j in range(1, N):
        for jj in range(j):
            acc = zero
            for m in range(j):
                j0 = j - 1 - m
                if jj <= j0:
                    acc = acc + Hb[m] * Q[j0][jj] * float(math.comb(j, m + 1))
            Q[j][jj] = acc
    return Q


def k3psi(L1, L2, L3, LR, H, sb, nup, N=4):
    """k3^psi(nu') of eq:tl5-hfpsi-x / lem:tl5-hfpsi-point at level four (nu' = mu: k3^psi; nu' = nu: k3^psi(nu)):
        c^psi_n = nu'^(1/2) c^nat_n(nu') + (1 - nu'^(1/2)) c^(H)_n(nu'),
        k3^psi(nu') = (8/5) max_(j <= N-1) (c^psi_j + sum_(j' < j) nu'^((j-j')/2) Q_(jj') (c^psi_(j') + 1)),
    with the norms ||Q_CJ|| summed by length as in k3 (eq:tl5-hfxi-recursion).  Every part is nondecreasing in each letter
    (1 - nu'^(1/2) > 0; the subtracted constants cancel the letter-free monomials), so upper bounds in give an upper bound.
    Returns (upper, lower) arrays."""
    sh = np.shape(L1)
    asb = lambda a: Ball(np.asarray(a, float) + np.zeros(sh))
    zero = asb(0.0)
    Lk = [None, asb(L1), asb(L2), asb(L3), zero]
    LRb = [asb(LR[0]), asb(LR[1]), asb(LR[2]), asb(LR[3]), zero]
    Hb = [asb(H[0]), asb(H[1]), asb(H[2])]
    B = Nat(Lk, LRb, sb, nup, N)
    rn = nup.sqrt()
    cs = [rn * (c2(n, B) + sb * c3(n, B)) + (1.0 - rn) * cH(n, B, sb) for n in range(N)]
    Q = _Qmat(Hb, zero, asb, N)
    nh = [asb(1.0), rn, nup, nup * rn]
    terms = []
    for j in range(N):
        t = cs[j]
        for jj in range(j):
            t = t + nh[j - jj] * Q[j][jj] * (cs[jj] + 1.0)
        terms.append(t)
    up = np.maximum.reduce([t.upper() for t in terms]) * 1.6 * (1 + 4 * U)
    lo = np.maximum.reduce([t.lower() for t in terms]) * 1.6 * (1 - 4 * U)
    return up, lo


def case_mu(seed, dom):
    return dec(CASES[(str(seed), dom)]['mu'])


def k3(L1, L2, L3, LR, H, sb, nu, N=4):
    """L1..L3, LR[0..3], H[0..2]: arrays of upper bounds (floats, >= 0); sb, nu: Balls.  Returns (k3 Ball, terms)"""
    sh = np.shape(L1)
    asb = lambda a: Ball(np.asarray(a, float) + np.zeros(sh))
    zero = asb(0.0)
    Lk = [None, asb(L1), asb(L2), asb(L3), zero]
    LRb = [asb(LR[0]), asb(LR[1]), asb(LR[2]), asb(LR[3]), zero]
    Hb = [asb(H[0]), asb(H[1]), asb(H[2])]
    B = Nat(Lk, LRb, sb, nu, N)
    cs = [c2(n, B) + sb * c3(n, B) for n in range(N)]
    Q = [[None] * N for _ in range(N)]
    for j in range(N):
        Q[j][j] = asb(1.0)
    for j in range(1, N):
        for jj in range(j):
            acc = zero
            for m in range(j):
                j0 = j - 1 - m
                if jj <= j0:
                    acc = acc + Hb[m] * Q[j0][jj] * float(math.comb(j, m + 1))
            Q[j][jj] = acc
    nh = [asb(1.0), nu.sqrt(), nu, nu * nu.sqrt()]
    terms = []
    for j in range(N):
        t = cs[j]
        for jj in range(j):
            t = t + nh[j - jj] * Q[j][jj] * (cs[jj] + 1.0)
        terms.append(t)
    up = np.maximum.reduce([t.upper() for t in terms])
    lo = np.maximum.reduce([t.lower() for t in terms])
    k3.lower = lo * 1.6 * (1 - 4 * U)
    return up * 1.6 * (1 + 4 * U), [t.upper() for t in terms], [c.upper() for c in cs]


CASES = {('1', 'A'): dict(sb='1e-4', theta=(11, 16), mu='1e-5', cap=7.499894532733134e-05, cap_name='s_thTh'),
         ('2', 'A'): dict(sb='1e-4', theta=(11, 16), mu='3e-5', cap=2.24996835981994e-05, cap_name='s_thTh'),
         ('1', 'S'): dict(sb='3e-4', theta=(3, 4), mu='1e-6', cap=1.7355358832e-04, cap_name='cap'),
         ('2', 'S'): dict(sb='1e-4', theta=(13, 16), mu='3e-6', cap=5.2066076496e-05, cap_name='cap')}


def case_consts(seed, dom):
    d = CASES[(str(seed), dom)]
    sb = dec(d['sb']); mu = dec(d['mu'])
    th = d['theta'][0] / d['theta'][1]                       # exact dyadic
    nu = mu.pow(th)
    return sb, nu


if __name__ == '__main__':
    import sys
    sys.path.insert(0, '../g0e'); sys.path.insert(0, '../g0d'); sys.path.insert(0, '../rig2')
    # check against rig2/sens.py's float k3 on its two illustrative cases
    import importlib.util
    spec = importlib.util.spec_from_file_location('cg2', '../g0e/cg2.py'); cg2 = importlib.util.module_from_spec(spec)
    sys.argv = sys.argv[:1]
    spec.loader.exec_module(cg2)
    def k3f(Lk, LR, H, sb, nu, N=4):
        Bn = cg2.Nat(Lk, LR, sb, nu)
        cs = [cg2.c2(n, Bn) + sb * cg2.c3(n, Bn) for n in range(N + 1)]
        Q = [[0.0] * (N + 1) for _ in range(N + 1)]
        for j in range(N + 1): Q[j][j] = 1.0
        for j in range(1, N + 1):
            for s in range(j):
                m = math.comb(j, s + 1); j0 = j - 1 - s
                for jj in range(j0 + 1): Q[j][jj] += m * H[s] * Q[j0][jj]
        terms = [cs[j] + sum(nu ** ((j - jj) / 2) * Q[j][jj] * (cs[jj] + 1) for jj in range(j)) for j in range(N)]
        return 1.6 * max(terms)
    for nm, (Lk, LR, H, sbf, nuf) in {'1A': ([0, 10.84, 44.65, 2220, 2.5e5], [3.673, 12.40, 51.49, 2552, 2.9e5], [0.1868, 0.751, 1.739, 20.4], 1e-4, 1e-5 ** (11 / 16)),
                                      '1S': ([0, 58.59, 699.8, 86169, 1.3e7], [17.77, 64.52, 806.0, 98798, 1.4e7], [0.997, 7.31, 32.9, 417], 3e-4, 1e-6 ** 0.75)}.items():
        kf = k3f(Lk, LR, H, sbf, nuf)
        sb, nu = case_consts(nm[0], nm[1])
        kb, _, _ = k3(np.array([Lk[1]]), np.array([Lk[2]]), np.array([Lk[3]]), [np.array([v]) for v in LR[:4]], [np.array([v]) for v in H[:3]], sb, nu)
        print(nm, 'float k3 %.10g  ball upper %.10g  rel %.2e' % (kf, kb[0], kb[0] / kf - 1))
