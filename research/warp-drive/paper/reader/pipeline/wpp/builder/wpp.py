"""WPP: the products of level four, SCOPE-R section 1.1 rows P1-P4, and the point functions of M4 that SLAB-G takes from its
provider rather than forming (a_o, a_i and the coefficients of rho and eta_0), in outward-rounded Ball arithmetic
(lib/ball.py: RIG-FAST, 379625b6), with the letters, the couplings, the k_1's, the zeroth-order, first-order and recovery
constants, the rate-and-frame factors f_0, f_1, f_2^o, f_2^i and the absorptions x^psi, x^psi_q as INPUTS (provider names).

Chapter: chapters/87-ten-l5.md, md5 134adfed (current); every line number below is of that version.

P1  the counts (eq:tl5-hfs-cn 5634-5637, def:tl5-hfs-bounds 5622-5639; lem:tl5-hfd-words 7356-7371), q_(jj') through the
    recursion of eq:tl5-hfxi-recursion (lem:tl5-hfxi-couplings 10074-10083, (a): q_(jj') <= q^Xi_(jj')), and the g's:
    g_(J,s) (5829), g^l_(rho,t), g^l_(rho,q) (7634-7635) with c^rho (eq:tl5-hfe-rho 7558-7559), g_(rho,q) (6307),
    g_rho^l = min(g^l_(rho,q), g^l_(rho,t)) at N = 4 (7637-7638); c^M q_1, c^M q_2 (eq:tl5-hfq-m 6213-6214), exact.
    The counts are k3b.Nat / k3b.c2, c3 (RIG-LIE, e1793a79) and PORT-B's aleph.Kinds (533039ab): imported, not rebuilt.
P2  the counts by kind (eq:tl5-hfaleph-counts 11807-11810): aleph.Kinds (PORT-B), imported.
P3  k_A = (k_1^mu + 2 x^psi)/(1 - x^psi) (5770 as replaced by lem:tl5-hfy-abs 6578 and def:tl5-hftheta-constants 9828-9829),
    k_B = max(z, g_1) (5770 as replaced by def:tl5-hfv-constants 6433), and the bounds of thm:tl5-hfaleph4 (12010-12016)
    of s_P^0, s_P', P' and P as coefficient triples (of e^(phi/2) Y_s, rho, eta_0).
P4  C_P^0 = max(g_1 C_S^h, C_S^f), C_(P,0)^0 = max(g_1 C_(0,0)^h, C_(0,0)) (def:tl5-hff-constants 7968-7969);
    C_P^v = (1 - x^psi_q)^-1 max(C_P^0, C_1, k_rec), C_(P,rho)^v = (1 - x^psi_q)^-1 max(C_(1,rho), k_rec^rho + k_2),
    C_(P,0)^v = (1 - x^psi_q)^-1 max(C_(P,0)^0, C_(1,0), k_rec^0) (lem:tl5-hfv-rec 6415-6416 with 2C_S -> g_1 C_S (7783)
    -> C_P^0 (7968), 2 -> (1 - x)^-1 (6582) -> (1 - x^psi_q)^-1 (9567)); C_P' = max(C_P^0, C_1) (11967);
    K = max(C_P^0 k_A, C_P^v k_B), K_rho = C_(P,rho) k_B, K_0 = max(C_(P,0)^0 k_A, C_(P,0) k_B) (5831 -> 6433 -> 7783 ->
    7968; 12012), K' = max(C_P^0 k_A, C_P' k_B) (11967); K^D, K^D_rho, K^D_0 (def:tl5-hfd-constants 7413-7418);
    K^aleph (eq:tl5-hfaleph-kd 11970-11972); N^M's coefficients = c^M q_1, c^M q_2 (6213-6214).
M4  a_o = f_0 C_P + f_2^o K^aleph, a_i = f_1 C_P + f_2^i K^aleph, and the coefficients of rho and eta_0 of b_o, b_i:
    f_0 C_(P,rho) + f_2^o K^D_rho, f_0 C_(P,0) + f_2^o K^D_0 (and f_1, f_2^i) (def:tl5-hfs-constants 5832-5834 with
    f_2 -> f_2^o, f_2^i (6432-6433), g_(J,s) K -> K^D (7412) -> K^aleph (11968)).

Every output is a nondecreasing function of every input (all inputs >= 0, x^psi, x^psi_q in [0, 1)), so on a cell the
value at the upper ends of the inputs is an upper bound and the value at the lower ends a lower bound (WPPProvider).

usage: python3 wpp.py selftest | validate DUMP.npz | costs DUMP.npz"""
import sys, os, math, json, time, itertools
from fractions import Fraction as Fr
import numpy as np
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib')
sys.path.insert(0, LIB)
from ball import Ball, U, ETA, _up
import k3b as K3
import aleph as AL

SQ5, G0C, SQ7 = K3.SQ5, K3.G0C, AL.SQ7
N4 = 4


# ------------------------------------------------------------------------------------------------ small Ball helpers
def fball(F, shape=()):
    """a Ball containing the rational number F exactly (F a Fraction, int or decimal string)"""
    F = Fr(F)
    m = float(F)
    r = float(abs(Fr(m) - F))
    return Ball(np.full(shape, m), np.full(shape, r * (1 + 4 * U) + (ETA if r else 0.0)))


def asb(x, shape=()):
    return x if isinstance(x, Ball) else Ball(np.asarray(x, float) + np.zeros(shape))


def bmax(*bs):
    out = bs[0]
    for b in bs[1:]:
        out = AL.bmax(out, b)
    return out


def bmin(a, b):
    lo = np.minimum(a.lower(), b.lower()); up = np.minimum(a.upper(), b.upper())
    mid = 0.5 * (lo + up)
    return Ball(mid, _up(0.5 * (up - lo) + 2 * U * np.abs(mid), 6))


def sqrt0(b):
    """the square root of a Ball of nonnegative numbers that may touch 0 (Ball.sqrt asserts a positive lower end)"""
    lo = np.maximum(b.lower(), 0.0); up = b.upper()
    if np.all(lo > 0):
        return b.sqrt()
    slo = np.sqrt(lo) * (1 - 4 * U); sup = np.sqrt(up) * (1 + 4 * U)
    mid = 0.5 * (slo + sup)
    return Ball(mid, _up(0.5 * (sup - slo) + 2 * U * np.abs(mid), 6))


# ------------------------------------------------------------------------------------------------ P1: the counts, q, g's
def crho(n, B, sb):
    """c^rho_n(nu') of eq:tl5-hfe-rho (87:7558-7559), B a k3b.Nat formed with nu'"""
    sh = B.shape
    return (K3.Ssum(n, 4, [B.lm, None, B.lm, None], sh) - 1.0
            + sb * (K3.Ssum(n, 6, [B.bg, None, B.lm, None, B.lm, None], sh) - G0C))


def qxi(H, N=N4, shape=()):
    """q^Xi_(jj') of eq:tl5-hfxi-recursion (87:10080): q^Xi_(jj) = 1, q^Xi_(jj') = sum_(m=0)^(j-1) C(j, m+1) H_m q^Xi_(j-1-m,j')
    for j' < j (0 when j' > j).  H[m], m = 0..N-1: Balls (or arrays) >= 0.  Returns q[j][j'] (j' <= j), Balls."""
    Hb = [asb(h, shape) for h in H]
    sh = Hb[0].shape
    one = Ball(np.ones(sh)); zero = Ball(np.zeros(sh))
    q = [[None] * (N + 1) for _ in range(N + 1)]
    for j in range(N + 1):
        q[j][j] = one
    for j in range(1, N + 1):
        for jj in range(j):
            acc = zero
            for m in range(j):
                j0 = j - 1 - m
                if jj <= j0:
                    acc = acc + Hb[m] * q[j0][jj] * float(math.comb(j, m + 1))
            q[j][jj] = acc
    return q


def cMq(sb):
    """c^M q_1 := 480 + 96 g_1 (g_0 + sqrt5) s_flat, c^M q_2 := 4 + 4 g_1 s_flat (2 + g_1 s_flat) (eq:tl5-hfq-m, 87:6213-6214),
    g_1 = 1 + 2 s_flat, g_0 = sqrt5 + 1/4.  Returns (exact rational part and sqrt5 part of c^M q_1, exact c^M q_2, Balls)."""
    sb = Fr(sb); g1 = 1 + 2 * sb
    a1 = 480 + 96 * g1 * sb / 4; b1 = 192 * g1 * sb                     # c^M q_1 = a1 + b1 sqrt5
    c2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
    return dict(cMq1_exact=(a1, b1), cMq2_exact=c2, cMq1=fball(a1) + fball(b1) * SQ5, cMq2=fball(c2))


class P1:
    """the counts, q and the g's at one (s_flat, mu, theta).  Lk[1..4], LR[0..4], H[0..3]: arrays of upper bounds (inputs,
    taken exact); sb, mu, theta: exact decimals (str/Fraction).  Kinds (PORT-B) forms B (nu' = mu) and B7 (7 mu)."""

    def __init__(self, Lk, LR, H, sb, mu, theta=None, N=N4, lean=False):
        """lean: form only what products() needs (the counts, q, a^D, b^D and K^aleph's inputs); the g's (g_(J,s),
        g^l_(rho,t), and the theta part g_(rho,q), g^l_(rho,q), g_rho^l with its second count at nu) are skipped"""
        self.N = N; self.lean = lean
        sh = np.shape(LR[0]); self.sh = sh
        self.sbF, self.muF = Fr(sb), Fr(mu)
        self.sb = fball(self.sbF); self.mu = fball(self.muF)
        self.Kd = AL.Kinds([None] + list(Lk[1:N + 1]), LR, self.sb, self.mu, N)
        self.C = self.Kd.all()                                    # cB, cO, cV, cd, cZ, cD, cD7, cnat (P1, P2)
        self.q = qxi(H, N, sh)
        Lkb = [None] + [asb(Lk[a], sh) for a in range(1, N + 1)]
        LRb = [asb(LR[a], sh) for a in range(N + 1)]
        self.Lkb, self.LRb = Lkb, LRb
        B = self.Kd.B
        rm = self.mu.sqrt(); self.rm = rm
        s7 = [SQ7 ** jj for jj in range(N + 1)]; self.s7 = s7
        C = self.C; q = self.q
        # the sums over j' of the products of level four (def:tl5-hfd-constants 7413; aleph's evaluator lines 2137-2138)
        self.aD = [sum((rm ** (j - jj) * q[j][jj] * C['cD7'][jj] for jj in range(j + 1)), Ball(np.zeros(sh))) for j in range(N + 1)]
        self.bD = [sum((rm ** (j - jj) * q[j][jj] * s7[jj] * (C['cnat'][jj] - C['cD'][jj] + 1.0) for jj in range(j + 1)), Ball(np.zeros(sh)))
                   for j in range(N + 1)]
        self.theta = theta
        self.M = cMq(self.sbF)
        if lean:
            return
        self.crm = [crho(n, B, self.sb) for n in range(N + 1)]
        # g_(J,s) (87:5829) and g^l_(rho,t) (7634)
        self.gJs = self._gsum(lambda j, jj: rm ** (j - jj) * q[j][jj] * s7[jj] * (C['cnat'][jj] + 1.0))
        self.grt = self._gsum(lambda j, jj: rm ** (j - jj) * q[j][jj] * s7[jj] * (self.crm[jj] + 1.0)) * rm.recip()
        if theta is not None:
            th = float(theta); assert Fr(th) == Fr(theta), 'theta must be a binary64 number'
            nu = self.mu.pow(th); self.nu = nu
            Bn = K3.Nat(Lkb, LRb, self.sb, nu, N)
            self.csn = [K3.c2(n, Bn) + self.sb * K3.c3(n, Bn) for n in range(N + 1)]
            self.crn = [crho(n, Bn, self.sb) for n in range(N + 1)]
            nh = nu.sqrt(); nhi = nh.recip()
            # mu^((j - theta j')/2) = mu^(j/2) nu^(-j'/2)
            self.grq = self._gsum(lambda j, jj: rm ** j * nhi ** jj * q[j][jj] * s7[jj] * (self.csn[jj] + 1.0)) * nhi     # g_(rho,q) 6307
            self.grql = self._gsum(lambda j, jj: rm ** j * nhi ** jj * q[j][jj] * s7[jj] * (self.crn[jj] + 1.0)) * nhi   # g^l_(rho,q) 7635
            self.grhol = bmin(self.grql, self.grt)                                                                    # 7638

    def _gsum(self, term):
        N = self.N; sq = Ball(np.zeros(self.sh))
        for j in range(N + 1):
            t = Ball(np.zeros(self.sh))
            for jj in range(j + 1):
                t = t + term(j, jj)
            sq = sq + t * t
        return sq.sqrt()

    def KDf(self, CP, K):
        """(sum_j (a^D_j C_P + b^D_j K)^2)^(1/2): K^D, K^D_rho, K^D_0 (def:tl5-hfd-constants 7413-7416)"""
        sq = Ball(np.zeros(self.sh))
        for j in range(self.N + 1):
            t = self.aD[j] * CP + self.bD[j] * K
            sq = sq + t * t
        return sqrt0(sq)

    def Kaleph(self, CP0, CPp, K, Kp, kB):
        """K^aleph of eq:tl5-hfaleph-kd (87:11970-11972), with the kinds of PORT-B"""
        C, q, rm, s7 = self.C, self.q, self.rm, self.s7
        sq = Ball(np.zeros(self.sh))
        for j in range(self.N + 1):
            t = Ball(np.zeros(self.sh))
            for jj in range(j + 1):
                t = t + rm ** (j - jj) * q[j][jj] * (C['cD7'][jj] * CPp + s7[jj] * (C['cB'][jj] * K + (C['cO'][jj] + 1.0) * Kp
                                                                                 + C['cV'][jj] * kB * CP0 + C['cd'][jj] * CP0
                                                                                 + C['cZ'][jj] * kB * CPp))
            sq = sq + t * t
        return sqrt0(sq)


# ------------------------------------------------------------------------------------------------ P3, P4, M4
INPUTS = ('k1mu', 'xpsi', 'xpsiq', 'zfr', 'C1', 'krec', 'C1r', 'krecr', 'k2', 'C10', 'krec0', 'f0', 'f1', 'f2o', 'f2i')
ZEROTH_TEXT = ('CSh', 'CSf', 'C00h', 'C00')            # C_S^h, C_S^f, C_(0,0)^h, C_(0,0) (lem:tl5-hff-zero)
ZEROTH_DIRECT = ('CP0', 'CP00')                       # C_P^0, C_(P,0)^0 given directly (the evaluator's CP0v, CP00v)


def products(I, p1, kA_form='theta'):
    """the products of level four at the points of p1 (a P1): I a dict of Balls (or arrays, taken exact) with INPUTS and
    either ZEROTH_TEXT (C_P^0 formed with the text's g_1 = 1 + 2 s_flat) or ZEROTH_DIRECT.  Returns a dict of Balls."""
    sh = p1.sh
    g = lambda k: asb(I[k], sh)
    g1 = fball(1 + 2 * p1.sbF)
    o = {}
    x = g('xpsi')
    assert np.all(x.upper() < 1) and np.all(x.mid - x.rad >= 0), 'x^psi must lie in [0, 1)'
    if kA_form == 'theta':                            # (k_1^mu + 2 x^psi)/(1 - x^psi): 6578 with x^psi (9828-9829)
        o['kA'] = (g('k1mu') + x * 2.0) / (1.0 - x)
    else:                                             # 2 k_1^mu + 2 (87:5770), the first form
        o['kA'] = g('k1mu') * 2.0 + 2.0
    o['kB'] = bmax(g('zfr'), g1 * Ball(np.ones(sh)))  # max(z, g_1) (6433)
    if all(k in I for k in ZEROTH_DIRECT):
        o['CP0'], o['CP00'] = g('CP0'), g('CP00')
    else:
        o['CP0'] = bmax(g1 * g('CSh'), g('CSf'))         # 7968
        o['CP00'] = bmax(g1 * g('C00h'), g('C00'))       # 7969
    xq = g('xpsiq')
    assert np.all(xq.upper() < 1) and np.all(xq.mid - xq.rad >= 0), 'x^psi_q must lie in [0, 1)'
    fx = (1.0 - xq).recip(); o['fx'] = fx
    o['CPv'] = fx * bmax(o['CP0'], g('C1'), g('krec'))                  # C_P^v
    o['CPr'] = fx * bmax(g('C1r'), g('krecr') + g('k2'))                # C_(P,rho)^v
    o['CPz'] = fx * bmax(o['CP00'], g('C10'), g('krec0'))               # C_(P,0)^v
    o['CPp'] = bmax(o['CP0'], g('C1'))                                  # C_P' (11967)
    kA, kB = o['kA'], o['kB']
    o['K'] = bmax(o['CP0'] * kA, o['CPv'] * kB)
    o['Kp'] = bmax(o['CP0'] * kA, o['CPp'] * kB)
    o['Kr'] = o['CPr'] * kB
    o['K0'] = bmax(o['CP00'] * kA, o['CPz'] * kB)
    o['KD'] = p1.KDf(o['CPv'], o['K'])
    o['KDr'] = p1.KDf(o['CPr'], o['Kr'])
    o['KD0'] = p1.KDf(o['CPz'], o['K0'])
    o['Kal'] = p1.Kaleph(o['CP0'], o['CPp'], o['K'], o['Kp'], kB)
    f0, f1, f2o, f2i = g('f0'), g('f1'), g('f2o'), g('f2i')
    o['ao'] = f0 * o['CPv'] + f2o * o['Kal']; o['ai'] = f1 * o['CPv'] + f2i * o['Kal']
    o['bro'] = f0 * o['CPr'] + f2o * o['KDr']; o['bri'] = f1 * o['CPr'] + f2i * o['KDr']
    o['b0o'] = f0 * o['CPz'] + f2o * o['KD0']; o['b0i'] = f1 * o['CPz'] + f2i * o['KD0']
    # P3: the bounds of thm:tl5-hfaleph4 (12010-12016), coefficients of (e^(phi/2) Y_s, rho, eta_0)
    z = Ball(np.zeros(sh))
    o['sP0'] = (o['CP0'], z, o['CP00'])
    o['sPp'] = (o['CPp'], o['CPr'], o['CPz'])
    o['Pp'] = (o['Kp'], o['Kr'], o['K0'])
    o['P'] = (o['K'], o['Kr'], o['K0'])
    o['kBsP0'] = (kB * o['CP0'], z, o['K0'])
    o['kBsPp'] = (kB * o['CPp'], o['Kr'], o['K0'])
    return o


# ------------------------------------------------------------------------------------------------ the provider wrapper
class WPPProvider:
    """SLAB-G's provider interface (lib/provider.py, section 2.4) over a base provider: names() adds the outputs of
    products() (and P1's g's); cell(name, C, ids) forms them from the base's cell enclosures at their lower and upper
    ends (every output is nondecreasing in every input), so IV(lower at the lower ends, upper at the upper ends) encloses
    the output on each cell.  The letters Lk1..Lk4, LR0..LR4 and couplings H0..H3 are point functions of the base; s_flat,
    mu, theta are exact decimals.  Its label is the base's (a stub stays a stub: FLOAT in, FLOAT out)."""
    OUT = ('kA', 'kB', 'CP0', 'CP00', 'fx', 'CPv', 'CPr', 'CPz', 'CPp', 'K', 'Kp', 'Kr', 'K0', 'KD', 'KDr', 'KD0', 'Kal',
           'ao', 'ai', 'bro', 'bri', 'b0o', 'b0i', 'gJs', 'grt', 'grq', 'grql', 'grhol')

    KEEP = ('ao', 'ai', 'bro', 'bri', 'b0o', 'b0i')        # the names SLAB-G takes from its provider (S_F, r_w)

    def __init__(self, base, sb, mu, theta, zeroth='text', N=N4, idcache=True, keep=None, chunk=2000):
        from slabg import IV
        self.IV = IV; self.base = base; self.sb, self.mu, self.theta, self.N = sb, mu, theta, N
        self.idcache = idcache; self.keep = tuple(keep) if keep is not None else self.KEEP; self.chunk = chunk
        # the store's builds skip the g's when none is kept (the theta part forms a second count at nu)
        self.lean = not (set(self.keep) & set(self.G_NAMES))
        self._ic = {}
        self.stats = dict(builds=0, built_cells=0, calls=0, hits=0)
        self.zeroth = ZEROTH_TEXT if zeroth == 'text' else ZEROTH_DIRECT
        self.label = base.label
        self.labels = dict(base.labels)
        for k in self.OUT:
            self.labels[k] = base.label
        for k in ('cMq1', 'cMq2'):
            self.labels[k] = 'PROVED'
        self.M = cMq(sb)
        self._cache = {}

    def names(self):
        return sorted(set(self.base.names()) | set(self.OUT))

    def _key(self, C, ids, end):
        # [R-WPP m2] the ids themselves, not their hash, and the entry keeps C (see _hit): a hash collision or an id(C)
        # reused by a later Cells object can no longer return another request's values
        ids = np.asarray(ids)
        return (id(C), end, ids.dtype.str, ids.shape, ids.tobytes())

    def _hit(self, key, C):
        e = self._cache.get(key)
        return e[1] if (e is not None and e[0] is C) else None

    def _put(self, key, C, o):
        if len(self._cache) > 8:
            self._cache.clear()
        self._cache[key] = (C, o)       # holding C keeps id(C) from being reused while the entry lives

    def _eval(self, C, ids, end):
        """all outputs at one end of the cells (cached: SLAB-G asks for ao, ai, bro, ... one name at a time)"""
        key = self._key(C, ids, end)
        o = self._hit(key, C)
        if o is not None:
            return o
        o = self._eval1(C, ids, end)
        self._put(key, C, o)
        return o

    G_NAMES = ('gJs', 'grt', 'grq', 'grql', 'grhol')

    def _forms(self, src, lean=False):
        """P1 and products from point values src(name) (arrays of one shape); lean: without the g's (P1(lean=True))"""
        N = self.N
        Lk = [None] + [src('Lk%d' % a) for a in range(1, N + 1)]
        LR = [src('LR%d' % a) for a in range(N + 1)]
        H = [src('H%d' % m) for m in range(N)]
        I = {k: src(k) for k in INPUTS + self.zeroth}
        shp = np.broadcast_shapes(*[np.shape(a) for a in Lk[1:] + LR + H + list(I.values())])
        bc = lambda a: np.array(np.broadcast_to(a, shp), float)
        Lk = [None] + [bc(a) for a in Lk[1:]]; LR = [bc(a) for a in LR]; H = [bc(a) for a in H]
        I = {k: bc(v) for k, v in I.items()}
        p1 = P1(Lk, LR, H, self.sb, self.mu, self.theta, N, lean=lean)
        o = products(I, p1)
        if not lean:
            for k in self.G_NAMES:
                o[k] = getattr(p1, k)
        return o

    def _eval1(self, C, ids, end):
        pick = lambda k: (lambda iv: np.maximum(iv.lo, 0.0) if end == 'lo' else iv.hi)(self.base.cell(k, C, ids))
        return self._forms(pick)

    # ---- the per-cell-id store (SLAB-G's Cells: append-only, a cell's box never changes once added)
    def _needed(self):
        N = self.N
        return (['Lk%d' % a for a in range(1, N + 1)] + ['LR%d' % a for a in range(N + 1)] + ['H%d' % m for m in range(N)]
                + list(INPUTS) + list(self.zeroth))

    def _ic_fill(self, C):
        """evaluate every cell of C added since the last fill, in ONE build of P1 and the products per chunk: the lower
        ends, the upper ends and the corners of the inputs are flattened and concatenated, and the forms are elementwise,
        so the concatenation changes no value.  Only the names in self.keep are stored."""
        st = self._ic.get(id(C))
        if st is None or st['C'] is not C:
            st = self._ic[id(C)] = dict(C=C, n=0, cap=0, lo={}, hi={}, cor={})
        n0, n1 = st['n'], len(C)
        for c0 in range(n0, n1, self.chunk):
            new = np.arange(c0, min(n1, c0 + self.chunk)); n = len(new)
            raw = {}
            for k in self._needed():
                iv = self.base.cell(k, C, new)
                raw[k] = (np.maximum(np.asarray(iv.lo, float), 0.0), np.asarray(iv.hi, float),
                          np.asarray(self.base.corners(k, C, new), float))
            Tc = np.broadcast_shapes(*[np.shape(v[0])[1:] for v in raw.values()] + [np.shape(v[1])[1:] for v in raw.values()])
            Tr = np.broadcast_shapes(*[np.shape(v[2])[1:] for v in raw.values()])
            nc, nr = n * int(np.prod(Tc, dtype=int)), n * int(np.prod(Tr, dtype=int))
            flat = {k: np.concatenate([np.broadcast_to(v[0], (n,) + Tc).reshape(-1), np.broadcast_to(v[1], (n,) + Tc).reshape(-1),
                                       np.broadcast_to(v[2], (n,) + Tr).reshape(-1)]) for k, v in raw.items()}
            o = self._forms(lambda k: flat[k], lean=self.lean)
            self.stats['builds'] += 1; self.stats['built_cells'] += n
            if st['cap'] < c0 + n:
                cap = max(2 * st['cap'], c0 + n, 1024)
                for d, T in (('lo', Tc), ('hi', Tc), ('cor', Tr)):
                    for k in self.keep:
                        old = st[d].get(k); a = np.zeros((cap,) + T)
                        if old is not None:
                            a[:st['n']] = old[:st['n']]
                        st[d][k] = a
                st['cap'] = cap
            for k in self.keep:
                st['lo'][k][c0:c0 + n] = np.maximum(o[k].lower()[:nc], 0.0).reshape((n,) + Tc)
                st['hi'][k][c0:c0 + n] = o[k].upper()[nc:2 * nc].reshape((n,) + Tc)
                st['cor'][k][c0:c0 + n] = o[k].mid[2 * nc:].reshape((n,) + Tr)
            st['n'] = c0 + n
        return st

    def _ic_get(self, C, ids, d, name):
        ids = np.asarray(ids, int)
        self.stats['calls'] += 1
        st = self._ic.get(id(C))
        if st is None or st['C'] is not C or (ids.size and ids.max() >= st['n']):
            st = self._ic_fill(C)
        else:
            self.stats['hits'] += 1
        return st[d][name][ids]

    def _use_ic(self, name, C):
        return self.idcache and name in self.keep and hasattr(C, 'kids') and hasattr(C, '__len__')

    def cell(self, name, C, ids):
        if name not in self.OUT:
            return self.base.cell(name, C, ids)
        if self._use_ic(name, C):
            return self.IV(self._ic_get(C, ids, 'lo', name), self._ic_get(C, ids, 'hi', name))
        lo = self._eval(C, ids, 'lo')[name]; hi = self._eval(C, ids, 'hi')[name]
        return self.IV(np.maximum(lo.lower(), 0.0), hi.upper())

    def corners(self, name, C, ids):
        """point values for refinement only (never a bound): the outputs formed from the base's corner values, mids"""
        if name not in self.OUT:
            return self.base.corners(name, C, ids)
        if self._use_ic(name, C):
            return self._ic_get(C, ids, 'cor', name)
        key = self._key(C, ids, 'corners')
        o = self._hit(key, C)
        if o is None:
            vals = {}
            def src(k):
                if k not in vals:
                    vals[k] = np.asarray(self.base.corners(k, C, ids), float)
                return vals[k]
            o = self._forms(src)
            self._put(key, C, o)
        return o[name].mid

    def scalar(self, name):
        """cMq1, cMq2: PROVED (eq:tl5-hfq-m).  cA, cB: SLAB-G's names for the coefficients of S_M; its FLOAT stub folds the
        evaluator's q3u, q4u (QY: the reading of the remaining factor of the X's at the level t) into them.  When the base
        provides q3u, q4u, cA = cMq1 q3u and cB = cMq2 q4u (label: the base's for q3u, q4u); otherwise the base's cA, cB are
        returned unchanged (never relabelled)."""
        if name in ('cMq1', 'cMq2'):
            b = self.M[name]; return self.IV(float(b.lower()), float(b.upper())), 'PROVED'
        if name in ('cA', 'cB'):
            qn = 'q3u' if name == 'cA' else 'q4u'
            try:
                qiv, ql = self.base.scalar(qn)
            except Exception:
                return self.base.scalar(name)
            b = self.M['cMq1' if name == 'cA' else 'cMq2']
            from slabg import rup, rdn
            return self.IV(rdn(float(b.lower()) * float(qiv.lo)), rup(float(b.upper()) * float(qiv.hi))), ql
        return self.base.scalar(name)

    def rates(self):
        return self.base.rates()


if __name__ == '__main__':
    import wpp_tests as T
    T.main(sys.argv[1:])
