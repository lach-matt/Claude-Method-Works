"""R-PHI-G: an independent evaluator of the approximant g-hat, written from proofs/P-APPC2.md (md5 443c510e) and
ch. 87's lem:tl5-seed alone -- it shares NO code with prodbg.py or prodfl.py (own case.txt parser, own layout table
typed from def:appc-layouts, own partition, own seed in the ORIGINAL form of eq:tl5-seed-radius / eq:tl5-seed-lapse,
own Chebyshev sums).  mpmath at DPS digits.  For test use: every number it gives is a high-precision float, not a bound.

  ghat(case, u, v, x)          -> {'R','m','n','W','s'} at one point (eq:appc-seedform with eq:appc-fields)
  fd_jet(case, u, v, x, h)     -> {alpha: {F: (D_h, D_2h)}} central differences of every |alpha| <= 3 in (u, v, x)

Text used:
  xi = arsinh((u + 1)/a), a = 1/500;  t = (xi - m_i)/h_i, sigma = (v - m'_j)/h'_j  (eq:appc-element)
  layout (1, D_A) = (2, D_A): c_1 = -801/100, d = 11/200, xi-boxes [-1821/200, -7891/1000], [-813/100, -3421/500];
  n_v = 2, c'_1 = 2, d' = 3/80, v-boxes [1/2, 21231/10000], [18769/10000, 7171/2000]   (def:appc-layouts)
  Phi(s) = e^(-1/s)/(e^(-1/s) + e^(-1/(1-s))) on (0,1), 0 / 1 outside; Phi_i(xi) = Phi((xi - c_i + d)/(2d)),
  Phi_0 = 1, Phi_n = 0, chi_i = Phi_(i-1) - Phi_i; psi_j likewise                                   (def:appc-pou)
  G^F_ij = sum z_abk 10^-p T_a(t) T_b(sigma) T_k(x)                                                   (eq:appc-fields)
  R = R_s + (v-1/2)^4 sum chi psi G^R, W = W_s + (v-1/2)^4 sum chi psi G^W, F = (v-1/2)^4 sum chi psi G^F (eq:appc-seedform)
  e^(2R) (R-1)/(R+1) = e^(v-2u) (u+1)/(u-1),  R > 0                                                   (eq:tl5-seed-radius)
  e^(2W) = (R+1)^2 u^2 e^(v-2u-2R) / (2 R^2 (u-1)^2)                                                  (eq:tl5-seed-lapse)
case.txt (rule.cpp assemble; P-APPC2 sec. on the rule's output): 'block i j F p N_t N_s M_e', then 'a b z_ab0 .. z_abK'."""
import itertools
from fractions import Fraction as Fr
import mpmath as mp

DPS = 90
FIELDS = ('R', 'm', 'n', 'W', 's')
LAY = {'1A': dict(c=[Fr(-801, 100)], d=Fr(11, 200), xbox=[(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))])}
VC, VD = [Fr(2)], Fr(3, 80)
VBOX = [(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))]


def q(F_):
    return mp.mpf(F_.numerator) / F_.denominator


class MyCase:
    def __init__(self, fn, lay):
        self.blocks = {}
        cur = None
        for line in open(fn):
            w = line.split()
            if not w:
                continue
            if w[0] == 'block':
                cur = dict(i=int(w[1]), j=int(w[2]), F=w[3], p=int(w[4]), Nt=int(w[5]), Ns=int(w[6]), Me=int(w[7]), rows=[])
                assert (cur['i'], cur['j'], cur['F']) not in self.blocks
                self.blocks[(cur['i'], cur['j'], cur['F'])] = cur
            else:
                a, b = int(w[0]), int(w[1])
                zs = [int(z) for z in w[2:]]
                assert 0 <= a <= cur['Nt'] and 0 <= b <= cur['Ns'] and len(zs) <= cur['Me'] + 1
                cur['rows'].append((a, b, zs))
        L = LAY[lay]
        self.c, self.d = L['c'], L['d']
        self.el = {}
        for i, (xl, xh) in enumerate(L['xbox'], 1):
            for j, (vl, vh) in enumerate(VBOX, 1):
                self.el[(i, j)] = dict(m=(xl + xh) / 2, h=(xh - xl) / 2, mv=(vl + vh) / 2, hv=(vh - vl) / 2)
        assert sorted(k[:2] for k in self.blocks) == sorted((i, j) for (i, j) in self.el for _ in FIELDS)
        self._mp = {}

    def zq(self, key):
        """the quotients z 10^-p as mp numbers at the current precision"""
        k2 = (key, mp.mp.dps)
        if k2 not in self._mp:
            b = self.blocks[key]
            ten = mp.mpf(10) ** b['p']
            self._mp[k2] = [(a, bb, [mp.mpf(z) / ten for z in zs]) for (a, bb, zs) in b['rows']]
        return self._mp[k2]


def cheb(n, t):
    T = [mp.mpf(1), t]
    for _ in range(2, n + 1):
        T.append(2 * t * T[-1] - T[-2])
    return T[:n + 1]


def Phi(s):
    if s <= 0:
        return mp.mpf(0)
    if s >= 1:
        return mp.mpf(1)
    A = mp.exp(-1 / s); B = mp.exp(-1 / (1 - s))
    return A / (A + B)


def seed(u, v):
    """R_s and W_s from eq:tl5-seed-radius and eq:tl5-seed-lapse (u < -1, so R > 1)"""
    H = v - 2 * u + mp.log((u + 1) / (u - 1))
    # 2R + log((R-1)/(R+1)) = H: increasing in R on (1, inf); bracket, then Newton to full precision
    lo, hi = mp.mpf(1) + mp.mpf(10) ** -12, mp.mpf(2)
    g = lambda R: 2 * R + mp.log((R - 1) / (R + 1)) - H
    while g(hi) < 0:
        hi *= 2
    while g(lo) > 0:
        lo = 1 + (lo - 1) / 1000
    for _ in range(60):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            hi = mid
        else:
            lo = mid
    R = (lo + hi) / 2
    tol = mp.mpf(10) ** (-(mp.mp.dps - 4))
    for _ in range(100):
        st = g(R) * (R * R - 1) / (2 * R * R)
        R -= st
        if abs(st) < tol * R:
            break
    else:
        raise RuntimeError('Newton')
    W = mp.log((R + 1) ** 2 * u ** 2 * mp.exp(v - 2 * u - 2 * R) / (2 * R ** 2 * (u - 1) ** 2)) / 2
    return R, W


def ghat(C, u, v, x):
    u, v, x = mp.mpf(u), mp.mpf(v), mp.mpf(x)
    xi = mp.asinh((u + 1) * 500)
    nxi = len(C.c) + 1; nv = len(VC) + 1
    Px = [mp.mpf(1)] + [Phi((xi - q(c) + q(C.d)) / (2 * q(C.d))) for c in C.c] + [mp.mpf(0)]
    Pv = [mp.mpf(1)] + [Phi((v - q(c) + q(VD)) / (2 * q(VD))) for c in VC] + [mp.mpf(0)]
    chi = [Px[i - 1] - Px[i] for i in range(1, nxi + 1)]
    psi = [Pv[j - 1] - Pv[j] for j in range(1, nv + 1)]
    S = {F: mp.mpf(0) for F in FIELDS}
    for (i, j), E in C.el.items():
        w = chi[i - 1] * psi[j - 1]
        if w == 0:
            continue
        t = (xi - q(E['m'])) / q(E['h']); sg = (v - q(E['mv'])) / q(E['hv'])
        b0 = C.blocks[(i, j, 'R')]
        Tt = cheb(b0['Nt'], t); Ts = cheb(b0['Ns'], sg); Tx = cheb(max(C.blocks[(i, j, F)]['Me'] for F in FIELDS), x)
        for F in FIELDS:
            acc = mp.mpf(0)
            for (a, b, zs) in C.zq((i, j, F)):
                acc += Tt[a] * Ts[b] * mp.fsum(z * Tx[k] for k, z in enumerate(zs))
            S[F] += w * acc
    Rs, Ws = seed(u, v)
    e4 = (v - mp.mpf(1) / 2) ** 4
    return {'R': Rs + e4 * S['R'], 'W': Ws + e4 * S['W'], 'm': e4 * S['m'], 'n': e4 * S['n'], 's': e4 * S['s']}


def alphas(N=3):
    return [a for n in range(N + 1) for a in itertools.product(range(n + 1), repeat=3) if sum(a) == n]


_W = {0: [(0, 1)], 1: [(-1, -0.5), (1, 0.5)], 2: [(-1, 1), (0, -2), (1, 1)], 3: [(-2, -0.5), (-1, 1), (1, -1), (2, 0.5)]}


def fd_jet(C, u, v, x, h='1e-18', N=3):
    """central differences (error O(h^2)) at steps h and 2h of every d^alpha F, |alpha| <= N, alpha = (a_u, a_v, a_x)"""
    out = {}
    with mp.workdps(DPS):
        u, v, x, hh = mp.mpf(u), mp.mpf(v), mp.mpf(x), mp.mpf(h)
        cache = {}

        def val(e, st):
            key = (e, st)
            if key not in cache:
                cache[key] = ghat(C, u + e[0] * st, v + e[1] * st, x + e[2] * st)
            return cache[key]
        for al in alphas(N):
            res = {F: [] for F in FIELDS}
            for st in (hh, 2 * hh):
                acc = {F: mp.mpf(0) for F in FIELDS}
                for (i0, w0), (i1, w1), (i2, w2) in itertools.product(*[_W[al[k]] for k in range(3)]):
                    f = val((i0, i1, i2), st)
                    for F in FIELDS:
                        acc[F] += mp.mpf(w0) * w1 * w2 * f[F]
                for F in FIELDS:
                    res[F].append(acc[F] / st ** sum(al))
            out[al] = res
    return out
