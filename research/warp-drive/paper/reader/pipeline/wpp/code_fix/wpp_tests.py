"""WPP selftests (with negative controls), the validation against the evaluator's dump, and the costs.

  python3 wpp.py selftest              all selftests (exact path, evaluator transcription, identities, provider)
  python3 wpp.py validate DUMP.npz     the four-case validation: every quantity of P1-P4 and M4 against the evaluator
  python3 wpp.py costs DUMP.npz        CPU seconds of the proved assembly on the case's points

The exact path (QR, ExactCounts) is a second, independent transcription of the text's formulas in exact arithmetic over
Q(sqrt5, sqrt7) (letters dyadic rationals so that the Ball path receives them exactly, nu' a square of a rational); the
Ball path (wpp.P1, k3b, aleph) must enclose it."""
import sys, os, math, json, time, itertools
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import numpy as np
import wpp as W
from wpp import Ball, U, ETA, fball, asb, bmax, P1, products, qxi, cMq
import k3b as K3
import aleph as AL

getcontext().prec = 80
D5, D7, D35 = Decimal(5).sqrt(), Decimal(7).sqrt(), Decimal(35).sqrt()


# ------------------------------------------------------------------------------------------------ Q(sqrt5, sqrt7)
class QR:
    """a + b sqrt5 + c sqrt7 + d sqrt35, Fraction coordinates"""
    __slots__ = ('a', 'b', 'c', 'd')

    def __init__(self, a=0, b=0, c=0, d=0):
        self.a, self.b, self.c, self.d = Fr(a), Fr(b), Fr(c), Fr(d)

    @staticmethod
    def of(x):
        return x if isinstance(x, QR) else QR(x)

    def __add__(self, o):
        o = QR.of(o); return QR(self.a + o.a, self.b + o.b, self.c + o.c, self.d + o.d)
    __radd__ = __add__

    def __neg__(self):
        return QR(-self.a, -self.b, -self.c, -self.d)

    def __sub__(self, o):
        return self + (-QR.of(o))

    def __rsub__(self, o):
        return QR.of(o) - self

    def __mul__(self, o):
        o = QR.of(o)
        a, b, c, d = self.a, self.b, self.c, self.d
        e, f, g, h = o.a, o.b, o.c, o.d
        return QR(a * e + 5 * b * f + 7 * c * g + 35 * d * h,
                  a * f + b * e + 7 * (c * h + d * g),
                  a * g + c * e + 5 * (b * h + d * f),
                  a * h + d * e + b * g + c * f)
    __rmul__ = __mul__

    def __eq__(self, o):
        o = QR.of(o); return (self.a, self.b, self.c, self.d) == (o.a, o.b, o.c, o.d)

    def dec(self):
        q = lambda F: Decimal(F.numerator) / Decimal(F.denominator)
        return q(self.a) + q(self.b) * D5 + q(self.c) * D7 + q(self.d) * D35


SQ5Q, SQ7Q = QR(0, 1), QR(0, 0, 1)
G0Q = QR(Fr(1, 4), 1)


def comps(n, m):
    return K3.comps(n, m)


def Sigma(n, m, f):
    acc = QR()
    for k, mult in comps(n, m):
        acc = acc + mult * f(k)
    return acc


def compositions(k):
    return K3.compositions(k)


class ExactCounts:
    """the text's counts, transcribed a second time (def:tl5-hfs-bounds 5622-5639, eq:tl5-hfs-cn 5634-5637,
    lem:tl5-hfd-words 7362-7363, eq:tl5-hfe-rho 7558-7559, lem:tl5-hfaleph-kinds 11798-11810), in Q(sqrt5, sqrt7).
    Lam[1..4], LamR[0..4]: Fractions; r: nu'^(1/2) as a QR; sb: Fraction."""

    def __init__(self, Lam, LamR, r, sb, N=4):
        self.N = N; self.sb = Fr(sb); g1 = 1 + 2 * self.sb
        rp = [QR(1)]
        for a in range(N):
            rp.append(rp[-1] * r)
        L = [None] + [rp[a] * Lam[a] for a in range(1, N + 1)]
        self.L = L
        self.LR = [rp[a] * LamR[a] for a in range(N + 1)]
        self.lam = [QR(1)]; self.bg = [G0Q]
        for k in range(1, N + 1):
            lam = QR(); bg = QR()
            for a in compositions(k):
                mult = math.factorial(k)
                for ai in a:
                    mult //= math.factorial(ai)
                p = QR(1); q = QR(1)
                for ai in a:
                    p = p * L[ai]; q = q * (L[ai] + 1)
                lam = lam + mult * p; bg = bg + mult * g1 ** (len(a) + 1) * q
            self.lam.append(lam); self.bg.append(bg)
        self.lamh = [SQ5Q] + self.lam[1:]

    def b1(self, k):
        return QR(1) + sum((2 * math.comb(k, j) * self.L[j] for j in range(1, k + 1)), QR())

    def b2(self, k):
        acc = QR(1)
        for l in range(1, k + 1):
            for j in range(1, l + 1):
                inner = QR(7) + sum((10 * math.comb(l - j, i) * self.L[i] for i in range(1, l - j + 1)), QR())
                acc = acc + math.comb(l - 1, j - 1) * self.L[j] * inner
        return acc

    def b1le(self, a, b):
        return sum((2 * math.comb(b, j) * self.L[j] for j in range(1, b + 1) if b - j <= a + 1), QR())

    def b1gt(self, a, b):
        return sum((2 * math.comb(b, j) * self.L[j] for j in range(1, b + 1) if b - j > a + 1), QR())

    def c2(self, n):
        lm, lh, b1, b2, R = self.lam, self.lamh, self.b1, self.b2, self.LR
        return (Sigma(n, 4, lambda k: lm[k[0]] * lm[k[2]] * b2(k[3])) - 1 + 5 * Sigma(n, 5, lambda k: lm[k[0]] * lm[k[2]] * R[k[3]])
                + 16 * Sigma(n, 4, lambda k: lh[k[0]] * lh[k[1]] * b1(k[2]) * b1(k[3])))

    def c3(self, n):
        lm, lh, b1, b2, R, bg = self.lam, self.lamh, self.b1, self.b2, self.LR, self.bg
        return (Sigma(n, 6, lambda k: bg[k[0]] * lm[k[2]] * lm[k[4]] * b2(k[5])) - G0Q
                + 5 * Sigma(n, 7, lambda k: bg[k[0]] * lm[k[2]] * lm[k[4]] * R[k[5]])
                + 16 * Sigma(n, 6, lambda k: bg[k[0]] * lm[k[2]] * (bg[k[3]] + lh[k[3]]) * b1(k[4]) * b1(k[5])))

    def cnat(self, n):
        return self.c2(n) + self.sb * self.c3(n)

    def cD(self, n):
        return 16 * Sigma(n, 4, lambda k: self.lamh[k[0]] * self.lamh[k[1]])

    def crho(self, n):
        lm, bg = self.lam, self.bg
        return (Sigma(n, 4, lambda k: lm[k[0]] * lm[k[2]]) - 1
                + self.sb * (Sigma(n, 6, lambda k: bg[k[0]] * lm[k[2]] * lm[k[4]]) - G0Q))

    def cB(self, n):
        acc = QR()
        for k, mult in comps(n, 4):
            if k[1] >= self.N - 1 and k[3] == 0:
                acc = acc + mult * self.lam[k[0]] * self.lam[k[2]] * self.b2(k[3])
        return acc

    def cO(self, n):
        return Sigma(n, 4, lambda k: self.lam[k[0]] * self.lam[k[2]] * self.b2(k[3])) - 1 - self.cB(n) + self.sb * self.c3(n)

    def cV(self, n):
        return (5 * Sigma(n, 5, lambda k: self.lam[k[0]] * self.lam[k[2]] * self.LR[k[3]])
                + 16 * Sigma(n, 4, lambda k: self.lamh[k[0]] * self.lamh[k[1]] * (self.b1(k[2]) - 1) * (self.b1(k[3]) - 1)))

    def cd(self, n):
        return 16 * Sigma(n, 4, lambda k: self.lamh[k[0]] * self.lamh[k[1]] * (self.b1le(k[2], k[3]) + self.b1le(k[3], k[2])))

    def cZ(self, n):
        return 16 * Sigma(n, 4, lambda k: self.lamh[k[0]] * self.lamh[k[1]] * (self.b1gt(k[2], k[3]) + self.b1gt(k[3], k[2])))


def cD7_exact(Lam, LamR, r, sb, n, N=4, chi=True):
    """c^(D,7)_n(nu') = 16 Sigma^4_n lh(7nu') lh(7nu') 7^(min(k3,k4)/2) chi(k) (87:7363)"""
    E7 = ExactCounts(Lam, LamR, r * SQ7Q, sb, N)
    acc = QR()
    for k, mult in comps(n, 4):
        if chi and N == 4 and k == (0, 0, 2, 2):
            continue
        acc = acc + mult * E7.lamh[k[0]] * E7.lamh[k[1]] * SQ7Q_pow(min(k[2], k[3]))
    return 16 * acc


def SQ7Q_pow(e):
    out = QR(1)
    for _ in range(e):
        out = out * SQ7Q
    return out


def contains_dec(b, v, i=None, rel=Decimal('1e-60')):
    """the Ball b (or its entry i) contains the Decimal v (exact up to rel)"""
    m = b.mid if i is None else b.mid[i]; r = b.rad if i is None else b.rad[i]
    m, r = Decimal(float(m)), Decimal(float(r))
    return abs(m - v) <= r * (1 + 8 * Decimal(U)) + Decimal(ETA) + rel * abs(v)


# ------------------------------------------------------------------------------------------------ selftests
def t_exact_counts(nset=12, seed=5):
    """T1, T2: Ball counts (k3b / aleph / wpp.crho) enclose the exact counts; the add-up identity holds EXACTLY in
    Q(sqrt5, sqrt7); 0 <= c^(D,7)_n <= 7^(n/2) c^D_n, c^D_n <= c^(2nat)_n; negative controls"""
    rng = np.random.default_rng(seed)
    res = dict(sets=0, checks=0)
    for it in range(nset):
        muF = [Fr(1, 16), Fr(1, 256), Fr(1)][it % 3]; r = QR([Fr(1, 4), Fr(1, 16), Fr(1)][it % 3])
        sbF = [Fr(3, 10000), Fr(1, 1000), Fr(1, 8), Fr(1, 10000)][it % 4]
        Lam = [None] + [Fr(int(rng.integers(0, 2 ** 12)), 2 ** int(rng.integers(0, 8))) for _ in range(4)]
        LamR = [Fr(int(rng.integers(0, 2 ** 10)), 2 ** int(rng.integers(0, 8))) for _ in range(5)]
        if it == 0:
            Lam = [None, Fr(0), Fr(0), Fr(0), Fr(0)]; LamR = [Fr(0)] * 5      # the letter-free floor
        E = ExactCounts(Lam, LamR, r, sbF)
        Lk = [None] + [np.array([float(Lam[a])]) for a in range(1, 5)]
        LR = [np.array([float(LamR[a])]) for a in range(5)]
        H = [np.array([0.5 * (m + 1)]) for m in range(4)]
        p = P1(Lk, LR, H, sbF, muF, 0.5)
        for n in range(5):
            ex = dict(cnat=E.cnat(n), cD=E.cD(n), cD7=cD7_exact(Lam, LamR, r, sbF, n), cB=E.cB(n), cO=E.cO(n), cV=E.cV(n),
                      cd=E.cd(n), cZ=E.cZ(n))
            for k, v in ex.items():
                assert contains_dec(p.C[k][n], v.dec(), 0), ('count', it, k, n)
                res['checks'] += 1
            assert contains_dec(p.crm[n], E.crho(n).dec(), 0), ('crho', it, n)
            # c^nat(nu) with nu = mu^(1/2): the exact counts with nu'^(1/2) = mu^(1/4)
            rn = QR({Fr(1, 16): Fr(1, 2), Fr(1, 256): Fr(1, 4), Fr(1): Fr(1)}[muF])
            En = ExactCounts(Lam, LamR, rn, sbF)
            assert contains_dec(p.csn[n], En.cnat(n).dec(), 0), ('cnat(nu)', it, n)
            assert contains_dec(p.crn[n], En.crho(n).dec(), 0), ('crho(nu)', it, n)
            res['checks'] += 3
            # (b) of lem:tl5-hfaleph-kinds, exactly
            assert ex['cB'] + ex['cO'] + ex['cV'] + ex['cd'] + ex['cZ'] == ex['cnat'] - ex['cD'], ('add-up exact', it, n)
            # the closed values of c^(beta) (11802-11803)
            want = {0: QR(0), 1: QR(0), 2: QR(0), 3: QR(1), 4: 1 + 8 * E.lam[1]}[n]
            assert ex['cB'] == want, ('c^beta closed', it, n)
            # 7328-7371: c^D <= c^(2nat), c^(D,7) <= 7^(n/2) c^D
            assert ex['cD'].dec() <= E.c2(n).dec() and ex['cD7'].dec() <= (SQ7Q_pow(n) * ex['cD']).dec()
            for k in ('cB', 'cO', 'cV', 'cd', 'cZ', 'cD', 'cD7'):
                assert ex[k].dec() >= 0, ('nonneg', k)
        # the g's and K's exactly at these points (q from H): g_(J,s) through Decimal
        q = [[None] * 5 for _ in range(5)]
        Hf = [Fr(1, 2) * (m + 1) for m in range(4)]
        for j in range(5):
            q[j][j] = Fr(1)
        for j in range(1, 5):
            for jj in range(j):
                q[j][jj] = sum((math.comb(j, m + 1) * Hf[m] * q[j - 1 - m][jj] for m in range(j) if jj <= j - 1 - m), Fr(0))
        for j in range(5):
            for jj in range(j + 1):
                assert contains_dec(p.q[j][jj], Decimal(q[j][jj].numerator) / Decimal(q[j][jj].denominator), 0)
        rmu = {Fr(1, 16): Fr(1, 4), Fr(1, 256): Fr(1, 16), Fr(1): Fr(1)}[muF]
        g2 = QR()
        for j in range(5):
            t = QR()
            for jj in range(j + 1):
                t = t + rmu ** (j - jj) * q[j][jj] * SQ7Q_pow(jj) * (E.cnat(jj) + 1)
            g2 = g2 + t * t
        assert contains_dec(p.gJs, g2.dec().sqrt(), 0), ('g_(J,s)', it)
        res['checks'] += 16
        res['sets'] += 1
    # negative controls: chi ignored (c^(D,7)_4 must change, n = 4 only), beta_2's inner 7 -> 8, c^(beta) with k4 <= 1
    Lam = [None, Fr(3, 2), Fr(5, 4), Fr(7, 8), Fr(9, 16)]; LamR = [Fr(1), Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 16)]
    r = QR(Fr(1, 4)); sbF = Fr(3, 10000)
    Lk = [None] + [np.array([float(Lam[a])]) for a in range(1, 5)]; LR = [np.array([float(LamR[a])]) for a in range(5)]
    p = P1(Lk, LR, [np.array([1.0])] * 4, sbF, Fr(1, 16), 0.5)
    neg = {}
    neg['chi_ignored'] = not contains_dec(p.C['cD7'][4], cD7_exact(Lam, LamR, r, sbF, 4, chi=False).dec(), 0)
    neg['chi_ignored_n3_same'] = contains_dec(p.C['cD7'][3], cD7_exact(Lam, LamR, r, sbF, 3, chi=False).dec(), 0)
    E = ExactCounts(Lam, LamR, r, sbF)
    b2w = E.b2
    def b2wrong(k):
        acc = QR(1)
        for l in range(1, k + 1):
            for j in range(1, l + 1):
                inner = QR(8) + sum((10 * math.comb(l - j, i) * E.L[i] for i in range(1, l - j + 1)), QR())
                acc = acc + math.comb(l - 1, j - 1) * E.L[j] * inner
        return acc
    E.b2 = b2wrong
    neg['beta2_inner_8'] = not contains_dec(p.C['cnat'][2], E.cnat(2).dec(), 0)
    E.b2 = b2w
    cBw = QR()
    for k, mult in comps(4, 4):
        if k[1] >= 3 and k[3] <= 1:
            cBw = cBw + mult * E.lam[k[0]] * E.lam[k[2]] * E.b2(k[3])
    neg['cbeta_k4_le_1_addup'] = not (cBw + E.cO(4) + E.cV(4) + E.cd(4) + E.cZ(4) == E.cnat(4) - E.cD(4))
    assert neg['chi_ignored'] and neg['chi_ignored_n3_same'] and neg['beta2_inner_8'] and neg['cbeta_k4_le_1_addup'], neg
    res['negative_controls'] = neg
    return res


def evaluator_qq(Q11, N=4):
    """levelM_dz 147-162 (the qq part), transcribed: qq[j][jj] += comb(j, s+1) Q11_s qq[j-1-s][jj]"""
    n = np.size(Q11[0])
    qq = [[np.zeros(n) for _ in range(N + 1)] for _ in range(N + 1)]
    for j in range(N + 1):
        qq[j][j] = np.ones(n)
    for j in range(1, N + 1):
        for s in range(j):
            m = math.comb(j, s + 1); j0 = j - 1 - s
            for jj in range(j0 + 1):
                qq[j][jj] += m * Q11[s] * qq[j0][jj]
    return qq


def t_q(n=4000, seed=7):
    """T3: q^Xi in Ball encloses the evaluator's float recursion; hand values; negative control C(j, m) for C(j, m+1)"""
    rng = np.random.default_rng(seed)
    H = [np.exp(rng.uniform(-4, 6, n)) for _ in range(4)]
    qb = qxi(H); qf = evaluator_qq(H)
    worst = 0.0
    for j in range(5):
        for jj in range(j + 1):
            ok = qb[j][jj].contains(qf[j][jj]) | (np.abs(qf[j][jj] - qb[j][jj].mid) <= 1e-14 * np.abs(qf[j][jj]))
            assert np.all(ok), (j, jj)
            worst = max(worst, float(np.max(np.abs(qf[j][jj] - qb[j][jj].mid) / np.maximum(qf[j][jj], 1e-300))))
    # hand values: q_10 = H0, q_21 = 2 H0, q_20 = 2 H0^2 + H1, q_32 = 3 H0, q_31 = 6 H0^2 + 3 H1
    h = [Fr(3, 2), Fr(5, 4), Fr(7, 8), Fr(9, 16)]
    qe = qxi([np.array([float(x)]) for x in h])
    hand = {(1, 0): h[0], (2, 1): 2 * h[0], (2, 0): 2 * h[0] ** 2 + h[1], (3, 2): 3 * h[0], (3, 1): 6 * h[0] ** 2 + 3 * h[1]}
    for (j, jj), v in hand.items():
        assert contains_dec(qe[j][jj], Decimal(v.numerator) / Decimal(v.denominator), 0), (j, jj)
    # negative control: C(j, m) in place of C(j, m + 1)
    def qwrong(H):
        q = [[np.zeros(n) for _ in range(5)] for _ in range(5)]
        for j in range(5):
            q[j][j] = np.ones(n)
        for j in range(1, 5):
            for jj in range(j):
                q[j][jj] = sum(math.comb(j, m) * H[m] * q[j - 1 - m][jj] for m in range(j) if jj <= j - 1 - m)
        return q
    qw = qwrong(H)
    bad = sum(int(np.sum(~qb[j][jj].contains(qw[j][jj]))) for j in range(5) for jj in range(j))
    assert bad > 0
    return dict(points=n, max_rel_dev_float=worst, hand='q_10, q_21, q_20, q_32, q_31 exact values enclosed',
                negative='C(j, m) for C(j, m+1): %d entries fall outside' % bad)


def t_cMq():
    """T4: c^M q_1, c^M q_2 exact (eq:tl5-hfq-m) against the evaluator's floats (levelM_dz 2130)"""
    out = {}
    for s in ('0.01', '1e-3', '3e-4', '1e-4', '1e-6'):
        M = cMq(s); sb = float(s); g1 = 1 + 2 * sb
        f1 = 480 + 96 * g1 * (math.sqrt(5) + 0.25 + math.sqrt(5)) * sb; f2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
        a1, b1 = M['cMq1_exact']
        ex1 = Decimal(a1.numerator) / Decimal(a1.denominator) + Decimal(b1.numerator) / Decimal(b1.denominator) * D5
        ex2 = Decimal(M['cMq2_exact'].numerator) / Decimal(M['cMq2_exact'].denominator)
        assert contains_dec(M['cMq1'], ex1) and contains_dec(M['cMq2'], ex2)
        out[s] = dict(cMq1=str(ex1)[:22], cMq1_eval_minus_text=float(Decimal(f1) - ex1), cMq2=str(M['cMq2_exact']),
                      cMq2_eval_minus_text=float(Decimal(f2) - ex2))
        assert abs(Decimal(f1) - ex1) <= Decimal(1e-12) * ex1 and abs(Decimal(f2) - ex2) <= Decimal(1e-12) * ex2
    # negative control: g_0 + sqrt5 read as g_0 alone (the coefficient 96 g_1 g_0 s_flat) moves c^M q_1 out of the Ball
    M = cMq('0.01'); g1 = 1.02
    assert not M['cMq1'].contains(480 + 96 * g1 * (math.sqrt(5) + 0.25) * 0.01)
    out['negative'] = 'g_0 for g_0 + sqrt5: outside the Ball'
    return out


def evaluator_products(I, aD, bD, bK27, g1, N=4):
    """levelM_dz 1737, 1832-1835, 2084, 2099, 2192-2203, 2210: the evaluator's float assembly, transcribed (x R22 = xpsi,
    x R22Q = xpsiq); aD, bD, bK27 the evaluator's own sums (aleph.evaluator_block forms them from its cg/cg2)"""
    fx = 1 / (1 - I['xpsiq'])
    kA = (I['k1mu'] + 2 * I['xpsi']) / (1 - I['xpsi'])
    kB = np.maximum(I['zfr'], g1)
    CP0v, CP00v = I['CP0'], I['CP00']
    CP = fx * np.maximum.reduce([CP0v, I['C1'], I['krec']]); CPr = fx * np.maximum(I['C1r'], I['krecr'] + I['k2'])
    CPp = np.maximum(CP0v, I['C1']); CP0 = fx * np.maximum.reduce([CP00v, I['C10'], I['krec0']])
    KK = np.maximum(CP0v * kA, CP * kB); KKr = CPr * kB; KK0 = np.maximum(CP00v * kA, CP0 * kB)
    KDf = lambda Cp, Kk: np.sqrt(sum((aD[j] * Cp + bD[j] * Kk) ** 2 for j in range(N + 1)))
    KDr = np.sqrt(sum((aD[j] + bD[j] * kB) ** 2 for j in range(N + 1)))
    KD = KDf(CP, KK); KD0 = KDf(CP0, KK0)
    KKp_ = np.maximum(CP0v * kA, CPp * kB)
    KDn_ = np.sqrt(sum((aD[j] * CPp + bK27['B'][j] * KK + bK27['R'][j] * KKp_
                        + (bK27['V'][j] * kB * CP0v + bK27['O'][j] * CP0v + bK27['Z'][j] * kB * CPp)) ** 2 for j in range(N + 1)))
    ao = I['f0'] * CP + I['f2o'] * KDn_; ai = I['f1'] * CP + I['f2i'] * KDn_
    return dict(fx=fx, kA=kA, kB=kB, CPv=CP, CPr=CPr, CPp=CPp, CPz=CP0, K=KK, Kr=KKr, K0=KK0, Kp=KKp_, KD=KD, KD0=KD0,
                KDr_ratio=KDr, KDr=KDr * CPr, Kal=KDn_, ao=ao, ai=ai, bro=(I['f0'] + I['f2o'] * KDr) * CPr,
                b0o=I['f0'] * CP0 + I['f2o'] * KD0)


def evaluator_sums(Lk, LR, sb, mu, qq, N=4):
    """aD, bD (levelM_dz 2137-2138) and bK27 (2156-2158) in float from the evaluator's cg/cg2"""
    import cg as CG, cg2 as C2
    Bm = C2.Nat(Lk, LR, sb, mu); Bm7 = C2.Nat(Lk, LR, sb, 7 * mu)
    csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
    cD = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
    cD7 = [16 * sum(m_ * Bm7.lh(c_[0]) * Bm7.lh(c_[1]) * 7 ** (min(c_[2], c_[3]) / 2) * (0 if (N == 4 and c_ == (0, 0, 2, 2)) else 1)
                    for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
    aD = [sum(mu ** ((j - jj) / 2) * qq[j][jj] * cD7[jj] for jj in range(j + 1)) for j in range(N + 1)]
    bD = [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] - cD[jj] + 1) for jj in range(j + 1)) for j in range(N + 1)]
    E = AL.evaluator_block(Lk, LR, sb, mu, qq, *(np.ones_like(LR[0]) for _ in range(5)))
    w727 = lambda cc_: [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * cc_[jj] for jj in range(j + 1)) for j in range(N + 1)]
    bK27 = dict(B=w727(E['cB']), R=w727([E['cO'][n] + 1 for n in range(N + 1)]), V=w727(E['cV']), O=w727(E['cd']), Z=w727(E['cZ']))
    return aD, bD, bK27


def random_products_inputs(n, seed, scale='S'):
    rng = np.random.default_rng(seed)
    Lk, LR, qq, CP0, C1, CP, kA, kB = AL.random_inputs(n, seed, 1e-6, scale)
    H = [np.exp(rng.uniform(-3, 3, n)) for _ in range(4)]
    I = dict(k1mu=np.exp(rng.uniform(0, 2, n)), xpsi=rng.uniform(0, 0.6, n), xpsiq=rng.uniform(0, 0.6, n),
             zfr=np.exp(rng.uniform(-2, 1.5, n)), C1=C1, krec=np.exp(rng.uniform(-2, 3, n)), C1r=np.exp(rng.uniform(-2, 2, n)),
             krecr=np.exp(rng.uniform(-2, 2, n)), k2=np.exp(rng.uniform(-1, 1, n)), C10=np.exp(rng.uniform(-2, 3, n)),
             krec0=np.exp(rng.uniform(-2, 3, n)), f0=np.exp(rng.uniform(-3, 1, n)), f1=np.exp(rng.uniform(-3, 1, n)),
             f2o=np.exp(rng.uniform(-3, 1, n)), f2i=np.exp(rng.uniform(-3, 1, n)), CP0=CP0, CP00=np.exp(rng.uniform(-2, 3, n)),
             CSh=CP0 * np.exp(rng.uniform(-1, 0, n)), CSf=CP0 * np.exp(rng.uniform(-1, 0, n)),
             C00h=np.exp(rng.uniform(-2, 3, n)), C00=np.exp(rng.uniform(-2, 3, n)))
    xq = np.maximum(I['xpsi'], I['xpsiq']); I['xpsiq'] = xq          # x^psi <= x^psi_q (lem:tl5-hfpsi-point)
    q = qxi(H)
    qq = [[None if jj > j else q[j][jj].mid for jj in range(5)] for j in range(5)]   # exact inputs for the float side
    return Lk, LR, H, qq, I


def t_products(n=3000):
    """T5: the Ball assembly encloses the evaluator's float transcription (direct C_P^0 mode); the text's identities
    (C_P' <= C_P^v, K' <= K, K^aleph <= K^D, k_B >= 1, the triples of thm:tl5-hfaleph4 nested); negative controls"""
    out = {}
    for nm, seed, sbs, mus, sc in (('1S', 21, '3e-4', '1e-6', 'S'), ('2A', 22, '1e-4', '3e-5', 'A')):
        Lk, LR, H, qq, I = random_products_inputs(n, seed, sc)
        p = P1(Lk, LR, H, sbs, mus, 0.75)
        Ib = {k: v for k, v in I.items() if k not in W.ZEROTH_TEXT}
        o = products(Ib, p)
        sb, mu = float(sbs), float(mus)
        aD, bD, bK27 = evaluator_sums(Lk, LR, sb, mu, [[q_ if q_ is not None else None for q_ in r] for r in qq])
        E = evaluator_products(I, aD, bD, bK27, 1 + 2 * sb)
        worst = {}
        for k in ('fx', 'kA', 'kB', 'CPv', 'CPr', 'CPp', 'CPz', 'K', 'Kr', 'K0', 'Kp', 'KD', 'KD0', 'KDr', 'Kal', 'ao', 'ai', 'bro', 'b0o'):
            f = E[k]; b = o[k]
            rel = np.abs(f - b.mid) / np.maximum(np.abs(f), 1e-300)
            ok = b.contains(f) | (rel <= 1e-12)
            assert np.all(ok), (nm, k, float(rel.max()))
            worst[k] = float(rel.max())
        # identities
        assert np.all(o['CPp'].lower() <= o['CPv'].upper()) and np.all(o['Kp'].lower() <= o['K'].upper())
        assert np.all(o['kB'].lower() >= 1 - 1e-15)
        assert np.all(o['Kal'].lower() <= o['KD'].upper() * (1 + 1e-12))
        for a, b in (('sP0', 'sPp'), ('Pp', 'P')):
            for t in range(3):
                assert np.all(o[a][t].lower() <= o[b][t].upper() * (1 + 1e-12)), (a, b, t)
        out[nm] = dict(max_rel_dev=max(worst.values()), Kal_over_KD_med=float(np.median(o['Kal'].mid / o['KD'].mid)))
    # negative control 1: x^psi_q < 0 (outside [0, 1)) would make the factor < 1; with the assertion off C_P' > C_P^v
    Lk, LR, H, qq, I = random_products_inputs(n, 23)
    p = P1(Lk, LR, H, '3e-4', '1e-6', 0.75)
    Ib = {k: v for k, v in I.items() if k not in W.ZEROTH_TEXT}
    Ib['xpsiq'] = np.full(n, -0.9)
    refused = False
    try:
        products(Ib, p)
    except AssertionError as e_:
        refused = 'x^psi_q must lie' in str(e_)
    assert refused, 'x^psi_q < 0 accepted'
    fxw = 1 / (1 + 0.9)
    CPvw = fxw * np.maximum.reduce([I['CP0'], I['C1'], I['krec']])
    bad = int(np.sum(np.maximum(I['CP0'], I['C1']) > CPvw))
    assert bad > 0
    # negative control 2: k_B < 1 breaks K^aleph <= K^D somewhere (PORT-B's control, through this module)
    Ib = {k: v for k, v in I.items() if k not in W.ZEROTH_TEXT}
    Ib['zfr'] = np.full(n, 1e-3)
    o = products(Ib, p)
    oB = dict(o)
    kBw = asb(np.full(n, 1e-3)); kAw = asb(np.full(n, 1e-3))
    Kw = bmax(o['CP0'] * kAw, o['CPv'] * kBw); Kpw = bmax(o['CP0'] * kAw, o['CPp'] * kBw)
    Kalw = p.Kaleph(o['CP0'], o['CPp'], Kw, Kpw, kBw); KDw = p.KDf(o['CPv'], Kw)
    badK = int(np.sum(Kalw.lower() > KDw.upper()))
    assert badK > 0
    out['negative'] = dict(xpsiq_negative='refused by the assertion; with the factor 1/1.9, C_P\' > C_P^v at %d of %d' % (bad, n),
                           kB_below_1='k_A = k_B = 1e-3: K^aleph > K^D at %d of %d' % (badK, n))
    # the first form of k_A (87:5770) at x^psi = 0: (k_1 + 0)/1 <= 2 k_1 + 2
    Ib = {k: v for k, v in I.items() if k not in W.ZEROTH_TEXT}; Ib['xpsi'] = np.zeros(n)
    o0 = products(Ib, p); o1 = products(Ib, p, kA_form='s')
    assert np.all(o0['kA'].upper() <= o1['kA'].lower())
    out['kA_forms'] = 'k_A of Theta at x^psi = 0 is below 2 k_1^mu + 2 everywhere'
    return out


class _Cells:
    """a stand-in for SLAB-G's Cells: boxes(ids) -> (u0, u1, v0, v1)"""
    def __init__(self, n, rng):
        self.u0 = rng.uniform(-10, -2.5, n); self.u1 = self.u0 + rng.uniform(0.01, 0.5, n)
        self.v0 = rng.uniform(0.5, 5, n); self.v1 = self.v0 + rng.uniform(0.01, 0.5, n)

    def boxes(self, ids):
        return self.u0[ids], self.u1[ids], self.v0[ids], self.v1[ids]


def t_provider(n=200, seed=31):
    """T6: WPPProvider over a FuncProvider of monotone closed forms encloses the products at sampled points of each cell;
    negative control: the reading at the cell's centre does not."""
    rng = np.random.default_rng(seed)
    fp = _t6_base(); base = fp.F
    wp = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875)
    C = _Cells(n, rng); ids = np.arange(n)
    names = ('kA', 'CPv', 'K', 'Kal', 'KD0', 'ao', 'b0o', 'gJs', 'grhol')
    return _t6_rest(wp, C, ids, names, base, rng, n)


def _t6_base():
    """T6's base: monotone closed forms (increasing in u and in v), a FuncProvider (exact enclosures)"""
    from provider import FuncProvider
    base = {}
    mono = {}
    def add(k, f):
        base[k] = f; mono[k] = (1, 1)
    sc = {'Lk1': 30.0, 'Lk2': 300.0, 'Lk3': 3e4, 'Lk4': 3e6}
    for a in range(1, 5):
        add('Lk%d' % a, (lambda s: (lambda u, v: s * np.exp(0.1 * u) * (1 + 0.1 * v)))(sc['Lk%d' % a]))
    for a in range(5):
        add('LR%d' % a, (lambda a: (lambda u, v: (a + 1) * np.exp(0.05 * u) * (1 + 0.05 * v)))(a))
    for m in range(4):
        add('H%d' % m, (lambda m: (lambda u, v: (m + 1) * 2.0 * np.exp(0.02 * u) * (1 + 0.02 * v)))(m))
    lin = lambda s, a=0.05: (lambda u, v: s * np.exp(a * u) * (1 + a * v))
    for k, s in (('k1mu', 2.0), ('zfr', 1.5), ('C1', 3.0), ('krec', 4.0), ('C1r', 1.0), ('krecr', 1.0), ('k2', 1.0), ('C10', 2.0),
                 ('krec0', 3.0), ('f0', 0.3), ('f1', 0.2), ('f2o', 0.5), ('f2i', 0.4), ('CSh', 2.0), ('CSf', 2.5), ('C00h', 1.0), ('C00', 1.2)):
        add(k, lin(s))
    add('xpsi', lambda u, v: 0.1 + 0.01 * (u + 10) + 0.001 * v)
    add('xpsiq', lambda u, v: 0.2 + 0.01 * (u + 10) + 0.001 * v)
    return FuncProvider(base, mono, {}, (None, None), label='PROVED')


def _t6_rest(wp, C, ids, names, base, rng, n):
    enc = {k: wp.cell(k, C, ids) for k in names}
    worst_cov = 0; miss_mid = 0
    for s in range(6):
        wu, wv = rng.uniform(0, 1, n), rng.uniform(0, 1, n)
        u = C.u0 + wu * (C.u1 - C.u0); v = C.v0 + wv * (C.v1 - C.v0)
        I = {k: f(u, v) for k, f in base.items()}
        p = P1([None] + [I['Lk%d' % a] for a in range(1, 5)], [I['LR%d' % a] for a in range(5)], [I['H%d' % m] for m in range(4)],
               '3e-4', '1e-5', 0.6875)
        o = products({k: I[k] for k in W.INPUTS + W.ZEROTH_TEXT}, p)
        for k in ('gJs', 'grhol'):
            o[k] = getattr(p, k)
        for k in names:
            assert np.all((o[k].mid >= enc[k].lo) & (o[k].mid <= enc[k].hi)), ('provider enclosure', k)
        # the centre reading (negative control)
        uc, vc = 0.5 * (C.u0 + C.u1), 0.5 * (C.v0 + C.v1)
        Ic = {k: f(uc, vc) for k, f in base.items()}
        pc = P1([None] + [Ic['Lk%d' % a] for a in range(1, 5)], [Ic['LR%d' % a] for a in range(5)], [Ic['H%d' % m] for m in range(4)],
                '3e-4', '1e-5', 0.6875)
        oc = products({k: Ic[k] for k in W.INPUTS + W.ZEROTH_TEXT}, pc)
        miss_mid += int(np.sum(o['Kal'].mid > oc['Kal'].upper()))
    assert miss_mid > 0
    lab = wp.labels['Kal']
    sc1, l1 = wp.scalar('cMq1')
    return dict(cells=n, samples=6 * n, enclosed='every sampled value of %s inside its cell enclosure' % ', '.join(names),
                negative='centre reading: K^aleph exceeded at %d of %d samples' % (miss_mid, 6 * n), label=lab,
                cMq1=[float(sc1.lo), float(sc1.hi), l1])


def t_idcache(seed=37):
    """T7: the per-cell-id store of WPPProvider (one build per fill, ends and corners concatenated) returns the values of
    the per-request path on SLAB-G's own Cells (lib/slabg.py), for base cells and for children added later; negative
    control: a store indexed by position in the request instead of by cell id is caught."""
    from provider import FuncProvider
    import slabg as SG
    from fractions import Fraction as Fr
    fp = _t6_base()
    dom = SG.Domain(Fr(-2))
    C = SG.Cells(dom)
    ue = np.linspace(-10, -2, 7); ve = np.linspace(0.5, 3.5, 6)
    for i in range(6):
        for j in range(5):
            C.add(ue[i], ue[i + 1], ve[j], ve[j + 1])
    w1 = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875, idcache=True)
    w0 = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875, idcache=False)
    rng = np.random.default_rng(seed)
    worst = 0.0; nreq = 0

    def cmp(ids):
        nonlocal worst, nreq
        for k in W.WPPProvider.KEEP:
            a, b = w1.cell(k, C, ids), w0.cell(k, C, ids)
            ca, cb = w1.corners(k, C, ids), w0.corners(k, C, ids)
            assert np.shape(a.hi) == np.shape(b.hi) and np.shape(ca) == np.shape(cb), ('shape', k)
            for x, y in ((a.lo, b.lo), (a.hi, b.hi), (ca, cb)):
                d = np.max(np.abs(np.asarray(x) - np.asarray(y)) / np.maximum(np.abs(np.asarray(y)), 1e-300))
                worst = max(worst, float(d))
        nreq += 1
    n0 = len(C)
    for r in range(4):
        cmp(rng.choice(n0, size=rng.integers(1, 6), replace=False))
    grown = 0
    for r in range(6):
        i = int(rng.integers(0, len(C)))
        if C.splittable(i):
            kid = C.children(i); grown += len(kid)
            cmp(np.array(kid)); cmp(np.array([kid[0], i]))
    assert worst <= 1e-13, worst
    # the store is lean (no g's kept): a g asked of it is formed by the full per-request path and equals w0's
    assert w1.lean and not w0.idcache
    ids = np.array([0, 5, len(C) - 1])
    for k in ('gJs', 'grhol'):
        a, b = w1.cell(k, C, ids), w0.cell(k, C, ids)
        assert np.array_equal(a.lo, b.lo) and np.array_equal(a.hi, b.hi), ('g through the lean provider', k)
    pl = W.P1([None] + [np.ones(2)] * 4, [np.ones(2)] * 5, [np.ones(2)] * 4, '3e-4', '1e-5', 0.6875, lean=True)
    assert not hasattr(pl, 'gJs') and not hasattr(pl, 'grhol'), 'lean P1 formed the g\'s'
    st = w1.stats
    # negative control: values looked up by position in the request, not by cell id
    w2 = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875, idcache=True)
    w2._ic_get = (lambda f: (lambda C, ids, d, name: f(C, np.arange(len(np.atleast_1d(ids))), d, name)))(w2._ic_get)
    ids = np.array([len(C) - 1, 3, 17]); bad = 0
    for k in W.WPPProvider.KEEP:
        bad += int(np.any(np.abs(w2.cell(k, C, ids).hi - w0.cell(k, C, ids).hi) > 1e-12 * np.abs(w0.cell(k, C, ids).hi)))
    assert bad > 0
    return dict(base_cells=n0, children_added=grown, requests=nreq, max_rel_dev=worst, lean_store=w1.lean,
                g_through_lean='gJs, grhol from the full path, equal', builds=st['builds'],
                built_cells=st['built_cells'], calls=st['calls'], hits=st['hits'],
                negative='position-indexed store: %d of %d names differ' % (bad, len(W.WPPProvider.KEEP)))


def selftest():
    out = {}
    t0 = time.process_time()
    out['T1_T2_exact_counts'] = t_exact_counts(); out['T1_T2_cpu_s'] = round(time.process_time() - t0, 2)
    t0 = time.process_time()
    out['T3_q'] = t_q(); out['T4_cMq'] = t_cMq(); out['T3_T4_cpu_s'] = round(time.process_time() - t0, 2)
    t0 = time.process_time()
    out['T5_products'] = t_products(); out['T5_cpu_s'] = round(time.process_time() - t0, 2)
    t0 = time.process_time()
    out['T6_provider'] = t_provider(); out['T6_cpu_s'] = round(time.process_time() - t0, 2)
    t0 = time.process_time()
    out['T7_idcache'] = t_idcache(); out['T7_cpu_s'] = round(time.process_time() - t0, 2)
    t0 = time.process_time()
    out['portb_aleph'] = AL.selftest(int(os.environ.get('ALEPH_N', '1000'))); out['portb_cpu_s'] = round(time.process_time() - t0, 2)
    return out


def main(argv):
    if argv[0] == 'selftest':
        print(json.dumps(selftest(), indent=1, default=str))
    elif argv[0] == 'validate':
        import wpp_validate as V
        print(json.dumps(V.validate(argv[1]), indent=1, default=str))
    elif argv[0] == 'costs':
        import wpp_validate as V
        print(json.dumps(V.costs(argv[1]), indent=1, default=str))
