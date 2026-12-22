"""PORT-B item aleph2: the counts by kind of eq:tl5-hfaleph-counts (chapter 87 at de68ec5d, line 11755, lem:tl5-hfaleph-kinds
11741), c^D and c^(D,7) of lem:tl5-hfd-words (87:7317-7318), and K^aleph, C_P', K' of eq:tl5-hfaleph-kd
(def:tl5-hfaleph-constants, 87:11917), in outward-rounded Ball arithmetic (ball.py of RIG-S2/RIG-FAST, 379625b6) with the
letters as inputs (float providers, as RIG-S3-A2 has them).

The letters Lambda_1..4, Lambda^R_0..4 are taken as exact inputs; nu' (= mu) and s_flat as Balls containing the decimals.
k3b.Nat (RIG-LIE2, e1793a79) forms lambda^nat, lambda-hat^nat (with sqrt5 at 0), beta_1^nat, beta_2^nat, Lambda^R, b^nat_g
weighted by nu'^(a/2).  Each count is formed DIRECTLY as a sum of products of nonnegative numbers with positive integer
coefficients (the subtracted constants 1 and g0 are cancelled against the terms k = (0,0,0,n) and (0,...,0,n) by hand:
beta_2^nat(n) - 1 and g0 (beta_2^nat(n) - 1) are formed from their positive terms).  So every count is nonnegative and
nondecreasing in every letter, in s_flat and in nu', and an upper bound of the letters on a cell gives an upper bound of the
count there.  K^aleph is a nondecreasing function of the counts, mu, q_(jj'), C_P^0, C_1, C_P, k_A, k_B (all >= 0).

  c^(beta)_n = sum over k in Sigma^4_n with k2 >= N-1, k4 = 0 of  mult lam_(k1) lam_(k3)                  (11748)
  c^(o)_n    = Sigma^4_n lam lam beta2(k4) - 1 - c^(beta)_n + s_flat c^(3nat)_n                         (11752)
  c^(v)_n    = 5 Sigma^5_n lam lam Lambda^R + 16 Sigma^4_n lh lh (beta1(k3) - 1)(beta1(k4) - 1)          (11753)
  c^(delta)_n= 16 Sigma^4_n lh lh (beta1^<=(k3, k4) + beta1^<=(k4, k3))                                  (11754)
  c^(z)_n    = 16 Sigma^4_n lh lh (beta1^>(k3, k4) + beta1^>(k4, k3))                                    (11755)
  beta1^<=(a, b) = 2 sum_(1 <= j <= b, b - j <= a + 1) C(b, j) Lambda_j,  beta1^> the rest                (11745)
  c^D_n      = 16 Sigma^4_n lh(nu') lh(nu');  c^(D,7)_n = 16 Sigma^4_n lh(7nu') lh(7nu') 7^(min(k3,k4)/2) chi(k)  (7317-7318)
  K^aleph    = (sum_(j<=N) (sum_(j'<=j) mu^((j-j')/2) q_(jj') (c^(D,7)_(j') C_P' + 7^(j'/2) (c^(beta)_(j') K
               + (c^(o)_(j') + 1) K' + c^(v)_(j') k_B C_P^0 + c^(delta)_(j') C_P^0 + c^(z)_(j') k_B C_P')))^2)^(1/2)   (11917)
  C_P' = max(C_P^0, C_1),  K' = max(C_P^0 k_A, C_P' k_B),  K = max(C_P^0 k_A, C_P k_B)

usage: aleph.py selftest | aleph.py recorded   (recorded: consistency with the evaluator's recorded P27 statistics)"""
import sys, os, math, json
import numpy as np
from ball import Ball, U, ETA, _up
import k3b as K3

SQ5 = K3.SQ5
G0C = K3.G0C
SQ7 = Ball(np.array(7.0)).sqrt()
N4 = 4


def asb(x, shape=()):
    return Ball(np.asarray(x, float) + np.zeros(shape))


def bmax(a, b):
    """the Ball hull of max(x, y), x in a, y in b"""
    lo = np.maximum(a.lower(), b.lower()); up = np.maximum(a.upper(), b.upper())
    mid = 0.5 * (lo + up)
    return Ball(mid, _up(0.5 * (up - lo) + 2 * U * np.abs(mid), 6))


def overlap(a, b):
    """do the Balls a and b intersect (both enclose the same exact number)?"""
    return np.abs(a.mid - b.mid) <= (a.rad + b.rad) * (1 + 8 * U) + ETA


class Kinds:
    """the counts by kind at level N = 4 for letters Lk[1..4], LR[0..4] (arrays: inputs), s_flat sb and nu' nu (Balls)"""

    def __init__(self, Lk, LR, sb, nu, N=N4):
        sh = np.shape(LR[0])
        self.sh = sh; self.N = N; self.sb = sb; self.nu = nu
        Lkb = [None] + [asb(Lk[a], sh) for a in range(1, N + 1)]
        LRb = [asb(LR[a], sh) for a in range(N + 1)]
        self.B = K3.Nat(Lkb, LRb, sb, nu, N)
        self.B7 = K3.Nat(Lkb, LRb, sb, nu * 7.0, N)
        self.zero = asb(0.0, sh)

    # ---- the pieces, each a sum of nonnegative terms
    def b1m1(self, k):
        B = self.B; acc = self.zero
        for j in range(1, k + 1):
            acc = acc + B.L[j] * float(2 * math.comb(k, j))
        return acc

    def b1le(self, a, b):
        B = self.B; acc = self.zero
        for j in range(1, b + 1):
            if b - j <= a + 1:
                acc = acc + B.L[j] * float(2 * math.comb(b, j))
        return acc

    def b1gt(self, a, b):
        B = self.B; acc = self.zero
        for j in range(1, b + 1):
            if b - j > a + 1:
                acc = acc + B.L[j] * float(2 * math.comb(b, j))
        return acc

    def b2m1(self, k):
        """beta_2^nat(k) - 1 from its positive terms (k3b.Nat.b2 less its leading 1)"""
        B = self.B; acc = self.zero
        for l in range(1, k + 1):
            for j in range(1, l + 1):
                inner = asb(7.0, self.sh)
                for i in range(1, l - j + 1):
                    inner = inner + B.L[i] * float(10 * math.comb(l - j, i))
                acc = acc + B.L[j] * inner * float(math.comb(l - 1, j - 1))
        return acc

    def isbeta(self, c):
        return c[1] >= self.N - 1 and c[3] == 0

    # ---- the counts
    def cB(self, n):
        B = self.B; acc = self.zero
        for c, m in K3.comps(n, 4):
            if self.isbeta(c):
                acc = acc + B.lm(c[0]) * B.lm(c[2]) * float(m)
        return acc

    def c3pos(self, n):
        """c^(3nat)_n with its - g0 cancelled against the term k = (0, ..., 0, n) of its first sum"""
        B = self.B; sh = self.sh
        acc = self.zero
        for c, m in K3.comps(n, 6):
            if c[5] == n:
                acc = acc + G0C * self.b2m1(n)                  # bg(0) lm(0) lm(0) (beta2(n) - 1), bg(0) = g0
            else:
                acc = acc + B.bg(c[0]) * B.lm(c[2]) * B.lm(c[4]) * B.b2(c[5]) * float(m)
        bgl = lambda k: B.bg(k) + B.lh(k)
        acc = acc + K3.Ssum(n, 7, [B.bg, None, B.lm, None, B.lm, B.R, None], sh) * 5.0
        acc = acc + K3.Ssum(n, 6, [B.bg, None, B.lm, bgl, B.b1, B.b1], sh) * 16.0
        return acc

    def cO(self, n, wrong=False):
        """c^(o)_n; wrong=True keeps the c^(beta) terms (negative control: the kinds must then fail to add up)"""
        B = self.B; acc = self.zero
        for c, m in K3.comps(n, 4):
            if self.isbeta(c) and not wrong:
                continue
            if c[3] == n:
                acc = acc + self.b2m1(n)                           # lm(0) lm(0) (beta2(n) - 1)
            else:
                acc = acc + B.lm(c[0]) * B.lm(c[2]) * B.b2(c[3]) * float(m)
        return acc + self.sb * self.c3pos(n)

    def cV(self, n, wrong=False):
        """c^(v)_n; wrong=True takes beta1 beta1 for (beta1 - 1)(beta1 - 1) (negative control)"""
        B = self.B; sh = self.sh
        acc = K3.Ssum(n, 5, [B.lm, None, B.lm, B.R, None], sh) * 5.0
        for c, m in K3.comps(n, 4):
            if wrong:
                f = B.b1(c[2]) * B.b1(c[3])
            else:
                f = self.b1m1(c[2]) * self.b1m1(c[3])
            acc = acc + B.lh(c[0]) * B.lh(c[1]) * f * float(16 * m)
        return acc

    def cd(self, n):
        B = self.B; acc = self.zero
        for c, m in K3.comps(n, 4):
            acc = acc + B.lh(c[0]) * B.lh(c[1]) * (self.b1le(c[2], c[3]) + self.b1le(c[3], c[2])) * float(16 * m)
        return acc

    def cZ(self, n):
        B = self.B; acc = self.zero
        for c, m in K3.comps(n, 4):
            acc = acc + B.lh(c[0]) * B.lh(c[1]) * (self.b1gt(c[2], c[3]) + self.b1gt(c[3], c[2])) * float(16 * m)
        return acc

    def cD(self, n):
        B = self.B; acc = self.zero
        for c, m in K3.comps(n, 4):
            acc = acc + B.lh(c[0]) * B.lh(c[1]) * float(16 * m)
        return acc

    def cD7(self, n):
        B7 = self.B7; acc = self.zero
        for c, m in K3.comps(n, 4):
            if self.N == 4 and c == (0, 0, 2, 2):
                continue                                           # chi(k) = 0
            acc = acc + B7.lh(c[0]) * B7.lh(c[1]) * (SQ7 ** min(c[2], c[3])) * float(16 * m)
        return acc

    def cnat(self, n):
        """c^nat_n = c^(2nat)_n + s_flat c^(3nat)_n in k3b's (difference) form"""
        return K3.c2(n, self.B) + self.sb * K3.c3(n, self.B)

    def all(self):
        out = {k: [] for k in ('cB', 'cO', 'cV', 'cd', 'cZ', 'cD', 'cD7', 'cnat')}
        for n in range(self.N + 1):
            for k in out:
                out[k].append(getattr(self, k)(n))
        return out


def Kaleph(mu, qq, C, CP0, C1, CP, kA, kB, N=N4, KD=True):
    """K^aleph (Ball) of eq:tl5-hfaleph-kd and, for comparison, K^D of def:tl5-hfd-constants as the evaluator forms it
    (levelM_dz 2192: (sum_j (aD_j C_P + bD_j K)^2)^(1/2), bD with c^nat - c^D + 1).
    mu: Ball; qq[j][j']: arrays (>= 0, inputs); C: Kinds.all(); CP0, C1, CP, kA, kB: arrays (inputs)."""
    sh = np.shape(CP0)
    b = lambda x: asb(x, sh)
    CP0b, C1b, CPb, kAb, kBb = b(CP0), b(C1), b(CP), b(kA), b(kB)
    CPp = bmax(CP0b, C1b)
    K = bmax(CP0b * kAb, CPb * kBb)
    Kp = bmax(CP0b * kAb, CPp * kBb)
    rm = mu.sqrt()
    pw = lambda e: rm ** e                                        # mu^(e/2), e >= 0 integer
    s7 = [SQ7 ** jj for jj in range(N + 1)]
    sq = b(0.0); sqD = b(0.0)
    for j in range(N + 1):
        t = b(0.0); tD = b(0.0)
        for jj in range(j + 1):
            w = pw(j - jj) * b(qq[j][jj])
            t = t + w * (C['cD7'][jj] * CPp + s7[jj] * (C['cB'][jj] * K + (C['cO'][jj] + 1.0) * Kp + C['cV'][jj] * kBb * CP0b
                                                       + C['cd'][jj] * CP0b + C['cZ'][jj] * kBb * CPp))
            if KD:
                tD = tD + w * (C['cD7'][jj] * CPb + s7[jj] * (C['cnat'][jj] - C['cD'][jj] + 1.0) * K)
        sq = sq + t * t; sqD = sqD + tD * tD
    out = dict(Kaleph=sq.sqrt(), CPp=CPp, Kp=Kp, K=K)
    if KD:
        out['KD'] = sqD.sqrt()
    return out


# ------------------------------------------------------------------ the evaluator's block, transcribed (float)
def evaluator_block(Lk, LR, sb, mu, qq, CP0v, C1, CP, kA, kB, N=N4):
    """levelM_dz 2109-2110, 2133-2154 (P27_ON, P27_S2 = 1, N = 4), 2192, 2201-2203 verbatim in substance, with the
    evaluator's cg2 (a5736a32) and cg (62a40396); Lk[0] is the evaluator's zero array.  Returns the float counts, K^D, K^aleph"""
    import cg as CG, cg2 as C2
    Bm = C2.Nat(Lk, LR, sb, mu)
    csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
    Bm7 = C2.Nat(Lk, LR, sb, 7 * mu)
    cD = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
    cD7 = [16 * sum(m_ * Bm7.lh(c_[0]) * Bm7.lh(c_[1]) * 7 ** (min(c_[2], c_[3]) / 2) * (0 if (N == 4 and c_ == (0, 0, 2, 2)) else 1)
                    for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
    aD = [sum(mu ** ((j - jj) / 2) * qq[j][jj] * cD7[jj] for jj in range(j + 1)) for j in range(N + 1)]
    bD = [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] - cD[jj] + 1) for jj in range(j + 1)) for j in range(N + 1)]
    mP27 = min(1, N - 4); L27 = Bm.L
    b1le = lambda ka, kb: (0.0 if kb == 0 else 2 * sum(math.comb(kb, j_) * L27[j_] for j_ in range(1, kb + 1) if kb - j_ <= ka + 1))
    b1gt = lambda ka, kb: (0.0 if kb == 0 else 2 * sum(math.comb(kb, j_) * L27[j_] for j_ in range(1, kb + 1) if kb - j_ > ka + 1))
    cB27 = [sum(m_ * Bm.lm(c_[0]) * Bm.lm(c_[2]) for c_, m_ in CG.comps(n, 4) if c_[1] >= N - 1 and c_[3] <= mP27) + 0 * L27[1] for n in range(N + 1)]
    cF27 = [CG.S(n, 4, [Bm.lm, None, Bm.lm, Bm.b2]) - 1 for n in range(N + 1)]
    cC27 = [sb * C2.c3(n, Bm) for n in range(N + 1)]
    cV27 = [5 * CG.S(n, 5, [Bm.lm, None, Bm.lm, Bm.R, None])
            + 16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (Bm.b1(c_[2]) - 1) * (Bm.b1(c_[3]) - 1) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
    cO27 = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (b1le(c_[2], c_[3]) + b1le(c_[3], c_[2])) for c_, m_ in CG.comps(n, 4)) + 0 * L27[1] for n in range(N + 1)]
    cZ27 = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (b1gt(c_[2], c_[3]) + b1gt(c_[3], c_[2])) for c_, m_ in CG.comps(n, 4)) + 0 * L27[1] for n in range(N + 1)]
    cR27 = [cF27[n] - cB27[n] + cC27[n] for n in range(N + 1)]
    err27 = max(float(np.max(np.abs(cB27[n] + cR27[n] + cV27[n] + cO27[n] + cZ27[n] - (csm[n] - cD[n])) / np.maximum(np.abs(csm[n] - cD[n]), 1e-300))) for n in range(N + 1))
    assert err27 < 1e-9, ('P27 kinds do not add up', err27)
    w727 = lambda cc_: [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * cc_[jj] for jj in range(j + 1)) for j in range(N + 1)]
    bK27 = dict(B=w727(cB27), R=w727([cR27[n] + 1 for n in range(N + 1)]), V=w727(cV27), O=w727(cO27), Z=w727(cZ27))
    KK = np.maximum(CP0v * kA, CP * kB)
    KD = np.sqrt(sum((aD[j] * CP + bD[j] * KK) ** 2 for j in range(N + 1)))
    CPp_ = np.maximum(CP0v, C1); KKp_ = np.maximum(CP0v * kA, CPp_ * kB)
    KDn_ = np.sqrt(sum((aD[j] * CPp_ + bK27['B'][j] * KK + bK27['R'][j] * KKp_
                        + (bK27['V'][j] * kB * CP0v + bK27['O'][j] * CP0v + bK27['Z'][j] * kB * CPp_)) ** 2 for j in range(N + 1)))
    return dict(cB=cB27, cO=cR27, cV=cV27, cd=cO27, cZ=cZ27, cD=cD, cD7=cD7, cnat=csm, err27=err27, KD=KD, Kaleph=KDn_)


# ------------------------------------------------------------------ inputs for the tests
def random_inputs(n, seed, mu=1e-6, scale='S'):
    """letters spanning the ranges the evaluator recorded (Lambda_1 sqrt(mu) up to ~1e-2 from its c^(beta)_4, the
    illustrative 1A/1S sets of rig2/sens.py for the higher letters), nondecreasing in k as the evaluator's Lk are; q_(jj')
    lower triangular; C_P >= C_P' = max(C_P^0, C_1); k_B >= 1"""
    rng = np.random.default_rng(seed)
    top = {'S': [58.59, 699.8, 86169, 1.3e7], 'A': [10.84, 44.65, 2220, 2.5e5]}[scale]
    Lk = [np.zeros(n)]
    for a in range(1, 5):
        v = top[a - 1] * np.exp(rng.uniform(-6, 2.5, n))
        Lk.append(np.maximum(Lk[-1], v))
    LR = [np.exp(rng.uniform(-3, 3, n))] + [Lk[a] * np.exp(rng.uniform(-1, 1, n)) for a in range(1, 5)]
    qq = [[np.zeros(n) for _ in range(5)] for _ in range(5)]
    for j in range(5):
        qq[j][j] = np.ones(n)
        for jj in range(j):
            qq[j][jj] = np.exp(rng.uniform(-3, 4, n)) * (j - jj)
    CP0 = np.exp(rng.uniform(-2, 3, n)); C1 = np.exp(rng.uniform(-2, 3, n))
    CP = np.maximum(CP0, C1) * np.exp(rng.uniform(0, 2, n))
    kA = np.exp(rng.uniform(0, 4, n)); kB = 1 + np.exp(rng.uniform(-6, 2, n))
    return Lk, LR, qq, CP0, C1, CP, kA, kB


def dec(x):
    return K3.dec(x)


def selftest(n=int(os.environ.get('ALEPH_N', '4000'))):
    out = {}
    cases = [('1S', 1e-6, '3e-4', 'S'), ('1A', 1e-5, '1e-4', 'A'), ('2S', 3e-6, '1e-4', 'S'), ('2A', 3e-5, '1e-4', 'A'),
             ('sb0.01', 1e-6, '0.01', 'S')]
    for nm, muf, sbs, sc in cases:
        Lk, LR, qq, CP0, C1, CP, kA, kB = random_inputs(n, 1 + [c[0] for c in cases].index(nm), muf, sc)
        mu = dec(muf); sb = dec(sbs)
        Kd = Kinds([None] + Lk[1:], LR, sb, mu)
        C = Kd.all()
        r = {}
        # (1) the text's closed values of c^(beta) (11749): 0 for n <= 2, 1 at n = 3, 1 + 8 nu'^(1/2) lambda_1 at n = 4
        cb4 = Ball(np.ones(n)) + mu.sqrt() * asb(Lk[1]) * 8.0
        assert all(np.all(C['cB'][k].contains(0.0)) for k in range(3)) and np.all(C['cB'][3].contains(1.0))
        assert np.all(overlap(C['cB'][4], cb4))
        # (2) the add-up identity (b): c^(beta) + c^(o) + c^(v) + c^(delta) + c^(z) = c^nat - c^D (direct sums against k3b's
        # difference form): the two Balls enclose one number
        for k in range(5):
            lhs = C['cB'][k] + C['cO'][k] + C['cV'][k] + C['cd'][k] + C['cZ'][k]
            rhs = C['cnat'][k] - C['cD'][k]
            assert np.all(overlap(lhs, rhs)), ('add-up', nm, k)
        r['addup'] = 'holds (Ball overlap) at n = 0..4, %d inputs' % n
        # (3) nonnegativity of every count (direct forms)
        for key in ('cB', 'cO', 'cV', 'cd', 'cZ', 'cD', 'cD7'):
            for k in range(5):
                assert np.all(C[key][k].mid - C[key][k].rad >= -1e-290), (key, k)
        # (4) c^(z)_n = 0 for n <= 2 and c^(delta)_0 = 0 (the evaluator records these zeros); c^(D,7) <= 7^(n/2) c^D (7328)
        assert all(np.all(C['cZ'][k].contains(0.0)) for k in range(3)) and np.all(C['cd'][0].contains(0.0))
        for k in range(5):
            assert np.all(C['cD7'][k].lower() <= (SQ7 ** k * C['cD'][k]).upper())
        # (5) the evaluator's float block contains in the Balls (its own lines, its cg2/cg) at the same inputs
        E = evaluator_block(Lk, LR, float(sbs), muf, qq, CP0, C1, CP, kA, kB)
        Kb = Kaleph(mu, qq, C, CP0, C1, CP, kA, kB)
        worst = 0.0
        for key in ('cB', 'cO', 'cV', 'cd', 'cZ', 'cD', 'cD7', 'cnat'):
            for k in range(5):
                f = np.asarray(E[key][k], float) + np.zeros(n)
                ok = C[key][k].contains(f, slack=0.0) | (np.abs(f - C[key][k].mid) <= 1e-13 * np.abs(f) + 1e-300)
                assert np.all(ok), (nm, key, k, float(np.max(np.abs(f - C[key][k].mid) / np.maximum(np.abs(f), 1e-300))))
                worst = max(worst, float(np.max(np.abs(f - C[key][k].mid) / np.maximum(np.abs(f), 1e-300))))
        for key in ('Kaleph', 'KD'):
            f = E[key]
            assert np.all((f <= Kb[key].upper() * (1 + 1e-13)) & (f >= Kb[key].lower() * (1 - 1e-13))), key
        r['evaluator_contained'] = 'counts, K^D, K^aleph: all %d contained; max rel dev of a count %.2e; rel width of K^aleph <= %.2e' % (
            n, worst, float(np.max((Kb['Kaleph'].upper() - Kb['Kaleph'].lower()) / Kb['Kaleph'].upper())))
        r['err27'] = E['err27']
        # (6) K^aleph <= K^D (thm:tl5-hfaleph4; k_B >= 1, C_P >= C_P')
        rat = Kb['Kaleph'].upper() / Kb['KD'].lower()
        assert np.all(rat <= 1 + 1e-12)
        r['Kaleph_over_KD'] = [float(rat.min()), float(np.median(rat)), float(rat.max())]
        # (7) monotonicity: raising each letter by 10 % raises every count's lower end above the old upper end or keeps it
        for a in range(1, 5):
            Lk2 = [x.copy() for x in Lk]; Lk2[a] = Lk2[a] * 1.1
            C2_ = Kinds([None] + Lk2[1:], LR, sb, mu).all()
            for key in ('cB', 'cO', 'cV', 'cd', 'cZ', 'cD', 'cD7'):
                for k in range(5):
                    assert np.all(C2_[key][k].upper() >= C[key][k].lower()), ('monotone', a, key, k)
        out[nm] = r
    # negative controls: a wrong kind must fail the add-up
    Lk, LR, qq, CP0, C1, CP, kA, kB = random_inputs(n, 11, 1e-6, 'S')
    Kd = Kinds([None] + Lk[1:], LR, dec('3e-4'), dec(1e-6))
    bad1 = bad2 = 0
    for k in range(3, 5):
        lhs = Kd.cB(k) + Kd.cO(k, wrong=True) + Kd.cV(k) + Kd.cd(k) + Kd.cZ(k)
        bad1 += int(np.sum(~overlap(lhs, Kd.cnat(k) - Kd.cD(k))))
    for k in range(1, 5):
        lhs = Kd.cB(k) + Kd.cO(k) + Kd.cV(k, wrong=True) + Kd.cd(k) + Kd.cZ(k)
        bad2 += int(np.sum(~overlap(lhs, Kd.cnat(k) - Kd.cD(k))))
    assert bad1 > 0 and bad2 > 0
    out['neg_kinds'] = 'c^(o) keeping c^(beta): add-up fails at %d; beta1 beta1 for (beta1-1)(beta1-1): fails at %d' % (bad1, bad2)
    # negative control: with k_A = k_B = 1e-3 (outside 1 <= k_B, k_A) K^aleph <= K^D must fail somewhere (the bound of
    # c^(delta) C_P^0 by K' rests on k_B >= 1 or k_A >= 1)
    C = Kd.all()
    kBw = np.full(n, 1e-3)
    Kw = Kaleph(dec(1e-6), qq, C, CP0, C1, CP, kBw, kBw)
    badK = int(np.sum(Kw['Kaleph'].lower() > Kw['KD'].upper()))
    assert badK > 0
    out['neg_kB'] = 'k_A = k_B = 1e-3 (< 1): K^aleph > K^D at %d of %d inputs (must be > 0)' % (badK, n)
    # the split threshold: beta1^> vanishes when b <= a + 2, and beta1^<= + beta1^> = beta1 - 1 (11745-11746)
    for a_ in range(5):
        for b_ in range(5):
            s = Kd.b1le(a_, b_) + Kd.b1gt(a_, b_)
            assert np.all(overlap(s, Kd.b1m1(b_)))
            if b_ <= a_ + 2:
                assert np.all(Kd.b1gt(a_, b_).contains(0.0))
    out['split'] = 'beta1^<= + beta1^> = beta1 - 1 and beta1^> = 0 for b <= a + 2, a, b <= 4'
    return out


# ------------------------------------------------------------------ the evaluator's recorded statistics
def recorded():
    """c^(beta)_4, c^D_1 and c^(D,7)_1 each depend on the letters only through s = mu^(1/2) Lambda_1, monotonically:
    c^(beta)_4 = 1 + 8 s, c^D_1 = 160 + 32 sqrt5 s, c^(D,7)_1 = 160 + 32 sqrt35 s (this module's forms).  The evaluator
    records min/median/max over its grid of each (levelV json, p27.stat.kinds and cD); s from its c^(beta)_4 must reproduce
    its c^D_1 and c^(D,7)_1 (min and max exactly; the median up to the even-count average)."""
    D = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/comb27/'
    res = {}
    for s_, u_ in (('1', '-1.1'), ('2', '-1.1'), ('1', '-2.0'), ('2', '-2.0')):
        fn = D + 'levelV_s%s_4_%s_vq_dDK_XSC.json' % (s_, u_)
        if not os.path.exists(fn): continue
        J = json.load(open(fn))
        def find(o, key):
            if isinstance(o, dict):
                if key in o: return o[key]
                for v in o.values():
                    r = find(v, key)
                    if r is not None: return r
        st = find(J, 'p27')['stat']; cDrow = find(J, 'cD')['4']
        rr = {}
        for k, v in st['kinds'].items():
            cb4 = np.array(v['cB'][4]); s = (cb4 - 1) / 8
            pD1 = 160 + 32 * math.sqrt(5) * s; pD7 = 160 + 32 * math.sqrt(35) * s
            rD1 = np.array(v['cD'][1])
            med7 = cDrow[k]['cD7'][1]
            rr[k] = dict(err27=v['err'], s=[float(x) for x in s], cD1_pred_over_rec=[float(x) for x in pD1 / rD1],
                         cD7_1_med_pred_over_rec=float(pD7[1] / med7),
                         zeros=dict(cZ_n_le_2=[v['cZ'][n] for n in range(3)], cO_0=v['cO'][0], cB_le_3=[v['cB'][n] for n in range(4)]))
        res['s%s %s' % (s_, u_)] = rr
    return res


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        print(json.dumps(selftest(), indent=1))
    elif sys.argv[1] == 'recorded':
        print(json.dumps(recorded(), indent=1))
