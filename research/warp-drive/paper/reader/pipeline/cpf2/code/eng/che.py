"""RIG-LIE: the letters of def:tl5-hfg-graded / def:tl5-hfxi-terms in an axis-regular chart, in any arithmetic of the
TMK/Ball/BJet API (BJets in (u, v, x) whose coefficients are TMKs, Balls, or thin Balls at points).

Chart A (x in [-1, 0]): coordinates (u, v, z, zb, phi2) with z = sqrt((1+x)/2) e^{i phi1}, so x = 2 z zb - 1 and the
phi1-axis x = -1 is z = 0, a regular point.  Frame: the coordinate fields (d_u, d_v, d_z, d_zb, e_f := i d_phi2), dual
(du, dv, dz, dzb, e^f = -i dphi2); the frame is holonomic, so Lie derivatives, Christoffel symbols and covariant
derivatives take their coordinate forms.  The background is T^2-invariant, every tensor built from it and the complex
fields Z_s, T is single-mode e^{i k.phi}, and a component A_I of a tensor of mode k = (k1, k2) is
        A_I = z^q e^{i k2 phi2} F_I(u, v, x)      (q >= 0),        zb^(-q) e^{i k2 phi2} F_I       (q < 0),
q = k1 + sum_(contravariant slots) cz(I_s) - sum_(covariant slots) cz(I_s), cz(z) = 1, cz(zb) = -1, else 0; F_I is
smooth in x up to x = -1 (z^q zb^p = z^(q-p) ((1+x)/2)^p) and REAL: sigma = conj o (phi1 -> -phi1) o (phi2 -> -phi2) fixes
every Z_s, T and the metric, and with e_f = i d_phi2 its invariance reads F_I = conj(F_I).  Only F_I is stored.
Derivatives of tagged functions are division-free:
    d_z  (z^q F) = z^(q-1) (q F + (1+x) F_x)  (q >= 1),      d_z (zb^p F) = zb^(p+1) 2 F_x   (p >= 0),
    d_zb (zb^p F) = zb^(p-1) (p F + (1+x) F_x) (p >= 1),     d_zb (z^q F) = z^(q+1) 2 F_x    (q >= 0),
    e_f (A_I) = -k2 A_I;
and products by z^a zb^b = (charge a - b) ((1+x)/2)^min(a, b).  The only special function is Phi1(y) = (e^y - 1)/y.
Chart B (x in [0, 1]) is chart A on the reflected background x' = -x, m' = n, n' = m, s' = -s (R, W, u, v unchanged):
the metric and T keep their form and Z_(s1 s2) = -Z'_(s2 s1), so norms of words are those of the swapped primed words.
Metric of chart A (g = -4e^{2W} du dv + Gx (dx - b du)^2 + g33 dphi1^2 + g44 dphi2^2 rewritten):
    g = Gx b^2 du^2 - 4 e^{2W} du dv - (R^2 e^{-2(P+Q)} s / 2) du dx + R^2 e^{2P} dz dzb + C dx^2 + g44 dphi2^2,
    dx = 2 (zb dz + z dzb),  C = R^2 e^{2P} (1 - 4 m Phi1(-2(1+x) m)) / (8 (1 - x)).
Norms: the k-norm, k^-1 = g^-1 + 2 E0 E0, E0 = T / (2 e^W sqrt c) (= (sqrt c l + n / sqrt c)/2), Hermitian:
|A|^2 = sum_IJ A_I conj(A)_J k^{IJ...}, conj(A)_J = (-1)^{#f in J} conj(A_{Jbar}) (Jbar: z <-> zb)."""
import math, itertools
import numpy as np
import bjet as BJ
from bjet import BJet
import ball as BL
from ball import Ball, U, ETA, _up
import tmk as TK

CZ = (0, 0, 1, -1, 0)
SW = (0, 1, 3, 2, 4)                               # z <-> zb
NM = 'uvzZf'


# ---------------------------------------------------------------- scalar helpers (BJets of possibly different order)
def tr(a, M):
    return a if a.N == M else a.trunc(M)


def mul(a, b):
    M = min(a.N, b.N)
    if M == 0 and a.c.shape[1:] == b.c.shape[1:]:
        # order 0: the jet is its value; the product is the coefficient product (BJet.__mul__'s one pair, no gather)
        return BJet(a.c[:1] * b.c[:1], 0)
    # rig3f's BJet.__mul__ (pruned pairs, the same segsum); the rig3c-era equal-shape fast path is dropped
    return tr(a, M) * tr(b, M)


def add(a, b):
    if a is None: return b
    if b is None: return a
    M = min(a.N, b.N)
    return tr(a, M) + tr(b, M)


def smul(a, s):
    """a times a float s whose intended value lies within relative U of s (a dyadic, an integer, or fl(p/q))"""
    s = float(s)
    c = a.c
    if s == 1.0:
        return a
    if isinstance(c, TK.TMK):
        cc = c.c * s
        return BJet(TK.TMK(cc, _up(c.rad * abs(s) + 3 * U * np.abs(cc).sum(axis=0) + ETA, 4)), a.N)
    m = c.mid * s
    return BJet(Ball(m, _up(c.rad * abs(s) + 3 * U * np.abs(m) + ETA, 4)), a.N)


def neg(a):
    return -a


def const_like(a, v, N):
    return BJet.const(a.c[0].coerce(v) if not np.isscalar(v) else a.c[0].coerce(np.full(a.c.shape[1:], float(v))), N)


def reflect_x(Fj):
    """F(u, v, -x') as a jet in x': coefficients of odd x-order negated (the coefficient functions of the point unchanged)"""
    idx = BJ.basis(Fj.N)[0]
    c = Fj.c.copy() if hasattr(Fj.c, 'copy') else Fj.c
    c = c.copy()
    for i, a in enumerate(idx):
        if a[2] % 2:
            c[i] = -c[i]
    return BJet(c, Fj.N)


# ---------------------------------------------------------------- Phi1(y) = (e^y - 1)/y and its derivatives
def _phi_ball(y, n, J=60):
    """Ball enclosure of Phi1^(n)(y)/n! = sum_j C(j+n, n) y^j/(j+n+1)! at Ball y (series, tail bounded)"""
    y = BL.asball(y)
    s = None; p = BL.asball(np.ones(y.shape))
    ay = np.abs(y.mid) + y.rad
    sabs = np.zeros(y.shape); pa = np.ones(y.shape)
    for j in range(J):
        co = math.comb(j + n, n) / math.factorial(j + n + 1)     # int/int: correctly rounded, relative error <= U
        t = p * co
        s = t if s is None else s + t
        p = p * y
        sabs = sabs + co * pa; pa = pa * ay
    q = ay / (J + n + 2)
    assert np.all(q < 0.5), 'Phi1 series: |y| too large'
    tail = math.comb(J + n, n) / math.factorial(J + n + 1) * ay ** J * 2.0 * (1 + 8 * U)
    co_err = 4 * U * sabs * (1 + 4 * J * U) + ETA                  # RIG-AUD1-style: the coefficients' own rounding, bounded by the series at |y|
    return Ball(s.mid, _up(s.rad + tail + co_err, 8))


def _phi_fun(a, n):
    """Phi1^(n)/n! of a coefficient (TMK or Ball): TMK by its Taylor series of order K with the Lagrange remainder"""
    if isinstance(a, TK.TMK):
        Kk = TK.K
        lo, hi = a._hull()
        co = [_phi_ball(Ball(a.c[0]), n + j) * float(math.comb(n + j, j)) for j in range(Kk + 1)]
        # |g^(K+1)|/(K+1)! with g = Phi1^(n)/n!: C(n+K+1, K+1) |Phi1^(n+K+1)|/(n+K+1)! <= C(n+K+1, K+1) max(1, e^hi)/(n+K+2)!
        fmax = math.comb(n + Kk + 1, Kk + 1) * np.maximum(1.0, np.exp(hi + 2 * U * np.abs(hi) + ETA)) / math.factorial(n + Kk + 2) * (1 + 16 * U)
        return a._series(co, fmax)
    return _phi_ball(a, n)


def phi1(y):
    """the jet of Phi1(y) for a jet y"""
    a = y.c[0]
    co = [_phi_fun(a, k) for k in range(y.N + 1)]
    return y._series(co)


# ---------------------------------------------------------------- tensors
class Ten:
    __slots__ = ('sl', 'k', 'c', 'N', '_d')

    def __init__(self, sl, k, c, N):
        self.sl, self.k, self.c, self.N = sl, tuple(k), c, N
        self._d = {}

    def q(self, I):
        return charge(self.sl, self.k[0], I)

    def ncomp(self):
        return len(self.c)


def charge(sl, k1, I):
    q = k1
    for t, i in zip(sl, I):
        q += CZ[i] if t == 'u' else -CZ[i]
    return q


class Chart:
    """the background on a batch: F dict of BJets (order N) of R, m, n, W, s; Uv, Xv coefficient values of u and x"""

    def __init__(self, F, Uv, Xv, N, side='A', check=False):
        self.N = N; self.side = side; self.check = check
        F = dict(F)
        if side == 'B':
            F = {'R': reflect_x(F['R']), 'm': reflect_x(F['n']), 'n': reflect_x(F['m']), 'W': reflect_x(F['W']),
                 's': -reflect_x(F['s'])}
            Xv = -Xv
        R, m, n, W, s = (F[k] for k in ('R', 'm', 'n', 'W', 's'))
        x = BJet.var(2, Xv, N)
        u = BJet.var(0, Uv, N)
        self.x = x
        self.xp1 = x + 1.0                                     # 1 + x
        self.om = 1.0 - x                                      # 1 - x
        X = smul(self.xp1, 0.5)                                # (1+x)/2 = z zb
        self.Xp = [None, X]
        self.Xval = X.c[0]
        P = smul(smul(mul(self.xp1, m), 2.0) - mul(self.om, n), 1 / 3)
        Q = smul(smul(mul(self.om, n), 2.0) - mul(self.xp1, m), 1 / 3)
        Rsq = mul(R, R)
        iR2 = Rsq.recip()
        e2W = smul(W, 2.0).exp(); em2W = smul(W, -2.0).exp()
        e2P = smul(P, 2.0).exp(); em2P = smul(P, -2.0).exp()
        e2Q = smul(Q, 2.0).exp()
        em2PQ = smul(P + Q, -2.0).exp(); e2PQ = smul(P + Q, 2.0).exp()
        eW = W.exp(); emW = (-W).exp()
        c = smul(1.0 - mul(u, u).recip(), 0.5)                 # c = (1 - u^-2)/2
        sc = c.sqrt(); isc = sc.recip()
        w = mul(self.xp1, self.om)
        # Phi1 terms
        y1 = smul(mul(self.xp1, m), -2.0)                      # -2(1+x)m
        y2 = smul(mul(self.xp1, m), 2.0)                       # 2(1+x)m
        Cc = smul(mul(mul(Rsq, e2P), 1.0 - smul(mul(m, phi1(y1)), 4.0)), 1 / 8) / self.om
        # metric, chart A frame (u, v, z, zb, f)
        g = {}
        g[(0, 0)] = smul(mul(mul(mul(Rsq, em2PQ), w), mul(s, s)), 0.25)
        g[(0, 1)] = g[(1, 0)] = smul(e2W, -2.0)
        guz = smul(mul(mul(Rsq, em2PQ), s), -0.5)
        g[(0, 2)] = g[(2, 0)] = guz; g[(0, 3)] = g[(3, 0)] = guz
        g[(2, 2)] = smul(Cc, 4.0); g[(3, 3)] = smul(Cc, 4.0)
        g[(2, 3)] = g[(3, 2)] = smul(mul(Rsq, e2P), 0.5) + smul(mul(Cc, self.xp1), 2.0)
        g[(4, 4)] = smul(mul(mul(Rsq, self.om), e2Q), -0.5)
        self.g = Ten('dd', (0, 0), g, N)
        # inverse metric
        gi = {}
        gi[(0, 1)] = gi[(1, 0)] = smul(em2W, -0.5)
        gvz = smul(mul(mul(self.om, s), em2W), -0.25)
        gi[(1, 2)] = gi[(2, 1)] = gvz; gi[(1, 3)] = gi[(3, 1)] = gvz
        fzz = mul(mul(em2P, smul(mul(mul(m, self.om), phi1(y2)), 2.0) - 1.0), iR2)
        gi[(2, 2)] = fzz; gi[(3, 3)] = fzz
        gi[(2, 3)] = gi[(3, 2)] = smul(mul(mul(self.om, e2PQ) + smul(em2P, 2.0), iR2), 0.5)
        gi[(4, 4)] = smul(mul(mul(iR2, (-smul(Q, 2.0)).exp()), self.om.recip()), -2.0)
        self.gi = Ten('uu', (0, 0), gi, N)
        # T, E0 = T / (2 e^W sqrt c)
        self.c_ = c; self.sc = sc; self.isc = isc; self.eW = eW; self.emW = emW
        cb2 = smul(mul(mul(c, self.om), s), 0.5)                # c (1-x) s / 2: T^z = z cb2, T^zb = zb cb2
        self.T = Ten('u', (0, 0), {(0,): c, (1,): const_like(c, 1.0, N), (2,): cb2, (3,): cb2}, N)
        e0 = {}
        e0[(0,)] = smul(mul(sc, emW), 0.5)
        e0[(1,)] = smul(mul(isc, emW), 0.5)
        e0z = smul(mul(mul(mul(sc, self.om), s), emW), 0.25)
        e0[(2,)] = e0z; e0[(3,)] = e0z
        self.E0 = Ten('u', (0, 0), e0, N)
        e1 = {}
        e1[(0,)] = e0[(0,)]; e1[(1,)] = -e0[(1,)]; e1[(2,)] = e0z; e1[(3,)] = e0z
        self.E1 = Ten('u', (0, 0), e1, N)                       # E1 = (sqrt c l - n/sqrt c)/2
        self.r2 = smul(self.om, 0.5).sqrt(); self.ir2 = self.r2.recip()
        self.Gam = None
        self._kmet = None

    # -------------------------------------------------------- tagged products and derivatives
    def Xpow(self, n, M):
        while len(self.Xp) <= n:
            self.Xp.append(mul(self.Xp[-1], self.Xp[1]))
        return tr(self.Xp[n], M) if n else None

    def tmul(self, Fa, qa, Fb, qb):
        p = mul(Fa, Fb)
        if qa * qb < 0:
            n = min(abs(qa), abs(qb))
            p = mul(p, self.Xpow(n, p.N))
        return p

    def der(self, F, q, r, k2):
        """e_r of the component z^q F (charge q); returns (F', q') or None"""
        if r == 0: return F.d(0), q
        if r == 1: return F.d(1), q
        if r == 2:
            if q >= 1: return add(smul(tr(F, F.N - 1), q), mul(self.xp1, F.d(2))), q - 1
            return smul(F.d(2), 2.0), q - 1
        if r == 3:
            if q <= -1: return add(smul(tr(F, F.N - 1), -q), mul(self.xp1, F.d(2))), q + 1
            return smul(F.d(2), 2.0), q + 1
        if k2 == 0:
            return None
        return smul(tr(F, F.N - 1), -k2), q

    def dA(self, A, I, r):
        """e_r of the component A_I, cached on A"""
        key = (I, r)
        if key not in A._d:
            A._d[key] = self.der(A.c[I], A.q(I), r, A.k[1])
        return A._d[key]

    def _chk(self, T, I, q):
        if self.check:
            assert charge(T.sl, T.k[0], I) == q, ('charge', T.sl, T.k, I, q)

    # -------------------------------------------------------- operations
    def christoffel(self):
        if self.Gam is not None:
            return self.Gam
        g, gi = self.g, self.gi
        dg = {}
        for I, F in g.c.items():
            qI = g.q(I)
            for r in range(4):
                d = self.der(F, qI, r, 0)
                if d is not None:
                    dg[(r,) + I] = d
        low = {}
        for s_ in range(5):
            for mu in range(5):
                for nu in range(mu, 5):
                    acc = None; qq = None
                    for (a, b, c_, sgn) in ((mu, s_, nu, 1), (nu, mu, s_, 1), (s_, mu, nu, -1)):
                        d = dg.get((a, b, c_))
                        if d is None: continue
                        t = d[0] if sgn > 0 else -d[0]
                        acc = add(acc, t); qq = d[1]
                    if acc is not None:
                        low[(s_, mu, nu)] = (smul(acc, 0.5), qq)
        Gc = {}
        for (lam, s_), Fi in gi.c.items():
            qi = gi.q((lam, s_))
            for mu in range(5):
                for nu in range(mu, 5):
                    lw = low.get((s_, mu, nu))
                    if lw is None: continue
                    t = self.tmul(Fi, qi, lw[0], lw[1])
                    Gc[(lam, mu, nu)] = add(Gc.get((lam, mu, nu)), t)
        for (lam, mu, nu) in list(Gc):
            if mu != nu:
                Gc[(lam, nu, mu)] = Gc[(lam, mu, nu)]
        self.Gam = Ten('udd', (0, 0), Gc, self.N - 1)
        self._gam_by_up = {}; self._gam_by_lo = {}
        for (lam, mu, nu), Fv in Gc.items():
            qg = self.Gam.q((lam, mu, nu))
            self._gam_by_up.setdefault(lam, []).append((mu, nu, Fv, qg))
            self._gam_by_lo.setdefault(nu, []).append((lam, mu, Fv, qg))
        return self.Gam

    def lie(self, Y, A, dY=None):
        k = (A.k[0] + Y.k[0], A.k[1] + Y.k[1])
        out = {}
        if dY is None:
            dY = self.dvec(Y)
        for I, F in A.c.items():
            qI = A.q(I)
            for (rho,), Fy in Y.c.items():
                qY = Y.q((rho,))
                d = self.dA(A, I, rho)
                if d is None: continue
                out[I] = add(out.get(I), self.tmul(Fy, qY, d[0], d[1]))
            for s_, t in enumerate(A.sl):
                rho = I[s_]
                if t == 'd':
                    for mu in range(5):
                        dy = dY.get((mu, rho))
                        if dy is None: continue
                        J = I[:s_] + (mu,) + I[s_ + 1:]
                        out[J] = add(out.get(J), self.tmul(F, qI, dy[0], dy[1]))
                else:
                    for mu in range(5):
                        dy = dY.get((rho, mu))
                        if dy is None: continue
                        J = I[:s_] + (mu,) + I[s_ + 1:]
                        out[J] = add(out.get(J), -self.tmul(F, qI, dy[0], dy[1]))
        T = Ten(A.sl, k, out, A.N - 1)
        return T

    def dvec(self, Y):
        """e_mu(Y^rho) -> {(mu, rho): (F, q)}"""
        out = {}
        for (rho,), Fy in Y.c.items():
            qY = Y.q((rho,))
            for mu in range(5):
                d = self.der(Fy, qY, mu, Y.k[1])
                if d is not None:
                    out[(mu, rho)] = d
        return out

    def cov(self, A):
        """(nabla A)_(mu I): the derivative slot first"""
        self.christoffel()
        out = {}
        for I, F in A.c.items():
            qI = A.q(I)
            for mu in range(5):
                d = self.dA(A, I, mu)
                if d is None: continue
                out[(mu,) + I] = add(out.get((mu,) + I), d[0])
            for s_, t in enumerate(A.sl):
                rho = I[s_]
                if t == 'd':
                    # - Gam^rho_(mu sig) A_(.. rho ..) -> slot value sig
                    for (mu, sig, G, qg) in self._gam_by_up.get(rho, ()):
                        J = (mu,) + I[:s_] + (sig,) + I[s_ + 1:]
                        out[J] = add(out.get(J), -self.tmul(G, qg, F, qI))
                else:
                    # + Gam^lam_(mu rho) A^(.. rho ..) -> slot value lam
                    for (lam, mu, G, qg) in self._gam_by_lo.get(rho, ()):
                        J = (mu,) + I[:s_] + (lam,) + I[s_ + 1:]
                        out[J] = add(out.get(J), self.tmul(G, qg, F, qI))
        return Ten('d' + A.sl, A.k, out, A.N - 1)

    def gprime(self, h, Dh=None):
        """Gamma'[h]^l_(mn) = 1/2 g^(ls) (nabla_m h_sn + nabla_n h_ms - nabla_s h_mn)"""
        Dh = self.cov(h) if Dh is None else Dh
        low = {}
        for s_ in range(5):
            for m_ in range(5):
                for n_ in range(m_, 5):
                    acc = None
                    for (key, sgn) in (((m_, s_, n_), 1), ((n_, m_, s_), 1), ((s_, m_, n_), -1)):
                        v = Dh.c.get(key)
                        if v is None: continue
                        acc = add(acc, v if sgn > 0 else -v)
                    if acc is not None:
                        low[(s_, m_, n_)] = smul(acc, 0.5)
        out = {}
        for (l_, s_), Fi in self.gi.c.items():
            qi = self.gi.q((l_, s_))
            for m_ in range(5):
                for n_ in range(m_, 5):
                    lw = low.get((s_, m_, n_))
                    if lw is None: continue
                    ql = charge('ddd', h.k[0], (s_, m_, n_))
                    out[(l_, m_, n_)] = add(out.get((l_, m_, n_)), self.tmul(Fi, qi, lw, ql))
        for (l_, m_, n_) in list(out):
            if m_ != n_:
                out[(l_, n_, m_)] = out[(l_, m_, n_)]
        return Ten('udd', h.k, out, Dh.N)

    def riemann_up(self):
        """the chapter's R^ (87: R^^rho_(sigma mu nu) V^sigma = [D^_mu, D^_nu] V^rho, the (1,3) tensor that 2c(H)h of
        eq:tl5-hf-n contracts, so the tensor whose Lie derivatives L^B R^ the letters Lambda^R_k bound):
        R^e_(bcd) = e_c Gam^e_db - e_d Gam^e_cb + Gam^e_cf Gam^f_db - Gam^e_df Gam^f_cb, slots u d d d"""
        if getattr(self, '_Ru', None) is None:
            self._Ru = Ten('uddd', (0, 0), self._riemann_ud(), self.N - 2)
        return self._Ru

    def riemann(self):
        """R_(abcd) = g_ae R^e_(bcd) (all slots down; its k-norm equals that of R^e_(bcd), the k-metric being g with the
        sign of E0 E0 reversed, but its Lie derivatives differ from those of R^e_(bcd) by pi^Z . R)"""
        Ru = self.riemann_up().c
        out = {}
        for (a, e), Fg in self.g.c.items():
            qg = self.g.q((a, e))
            for (e2, b, c_, d_), Fr in Ru.items():
                if e2 != e: continue
                qr = charge('uddd', 0, (e, b, c_, d_))
                out[(a, b, c_, d_)] = add(out.get((a, b, c_, d_)), self.tmul(Fg, qg, Fr, qr))
        return Ten('dddd', (0, 0), out, self.N - 2)

    def _riemann_ud(self):
        G = self.christoffel()
        dG = {}
        for I, F in G.c.items():
            qI = G.q(I)
            for r in range(4):
                d = self.der(F, qI, r, 0)
                if d is not None:
                    dG[(r,) + I] = d
        Ru = {}
        for e in range(5):
            for b in range(5):
                for c_ in range(5):
                    for d_ in range(c_ + 1, 5):
                        acc = None
                        t1 = dG.get((c_, e, d_, b)); t2 = dG.get((d_, e, c_, b))
                        if t1 is not None: acc = add(acc, t1[0])
                        if t2 is not None: acc = add(acc, -t2[0])
                        for f in range(5):
                            a1 = G.c.get((e, c_, f)); a2 = G.c.get((f, d_, b))
                            if a1 is not None and a2 is not None:
                                acc = add(acc, self.tmul(a1, G.q((e, c_, f)), a2, G.q((f, d_, b))))
                            a1 = G.c.get((e, d_, f)); a2 = G.c.get((f, c_, b))
                            if a1 is not None and a2 is not None:
                                acc = add(acc, -self.tmul(a1, G.q((e, d_, f)), a2, G.q((f, c_, b))))
                        if acc is not None:
                            Ru[(e, b, c_, d_)] = acc
                            Ru[(e, b, d_, c_)] = -acc
        return Ru

    def raise2(self, h):
        """h_ab -> h^ab"""
        gi = self.gi
        t1 = {}
        for (a, c_), Fi in gi.c.items():
            qi = gi.q((a, c_))
            for (c2, b), Fh in h.c.items():
                if c2 != c_: continue
                t1[(a, b)] = add(t1.get((a, b)), self.tmul(Fi, qi, Fh, h.q((c2, b))))
        T1 = Ten('ud', h.k, t1, h.N)
        t2 = {}
        for (b, d_), Fi in gi.c.items():
            qi = gi.q((b, d_))
            for (a, d2), Ft in t1.items():
                if d2 != d_: continue
                t2[(a, b)] = add(t2.get((a, b)), self.tmul(Fi, qi, Ft, T1.q((a, d2))))
        return Ten('uu', h.k, t2, h.N)

    def contract_vec(self, A, V):
        """A(V, V) for a (2,0)... here: A^ab Vf_a Vf_b with Vf = g(V, .): returns (F, q)"""
        Vf = {}
        for (a, b), Fg in self.g.c.items():
            Fv = V.c.get((b,))
            if Fv is None: continue
            Vf[a] = add(Vf.get(a), self.tmul(Fg, self.g.q((a, b)), Fv, V.q((b,))))
        qVf = {a: charge('d', 0, (a,)) for a in Vf}
        acc = None; qq = None
        for (a, b), Fa in A.c.items():
            if a not in Vf or b not in Vf: continue
            qa = A.q((a, b))
            t = self.tmul(Fa, qa, Vf[a], qVf[a]); q1 = qa + qVf[a]
            t = self.tmul(t, q1, Vf[b], qVf[b]); q2 = q1 + qVf[b]
            acc = add(acc, t); qq = q2
        return acc, qq

    # -------------------------------------------------------- the k-metric and norms
    def kmetric(self):
        if self._kmet is not None:
            return self._kmet
        g, gi, E0 = self.g, self.gi, self.E0
        ku = {}
        for I, F in gi.c.items():
            ku[I] = tr(F, 0)
        for (a,), Fa in E0.c.items():
            for (b,), Fb in E0.c.items():
                t = smul(self.tmul(tr(Fa, 0), E0.q((a,)), tr(Fb, 0), E0.q((b,))), 2.0)
                ku[(a, b)] = add(ku.get((a, b)), t)
        E0f = {}
        for (a, b), Fg in g.c.items():
            Fv = E0.c.get((b,))
            if Fv is None: continue
            E0f[a] = add(E0f.get(a), self.tmul(tr(Fg, 0), g.q((a, b)), tr(Fv, 0), E0.q((b,))))
        kd = {}
        for I, F in g.c.items():
            kd[I] = tr(F, 0)
        for a, Fa in E0f.items():
            for b, Fb in E0f.items():
                t = smul(self.tmul(Fa, charge('d', 0, (a,)), Fb, charge('d', 0, (b,))), 2.0)
                kd[(a, b)] = add(kd.get((a, b)), t)
        self._kmet = (Ten('uu', (0, 0), ku, 0), Ten('dd', (0, 0), kd, 0))
        return self._kmet

    def norm2(self, A):
        """|A|_k^2 (an order-0 BJet: its coefficient is the value) for a single-mode complex tensor A"""
        ku, kd = self.kmetric()
        r = len(A.sl)
        # B = conj(A): components B_J = (-1)^{#f(J)} F_A(Jbar), charge -q_A(Jbar)
        cur = {}
        for I, F in A.c.items():
            J = tuple(SW[i] for i in I)
            sgn = -1.0 if (sum(1 for j in J if j == 4) % 2) else 1.0
            cur[J] = (smul(tr(F, 0), sgn), -A.q(I))
        sl = list(A.sl)
        for s_ in range(r):
            P = ku if sl[s_] == 'd' else kd
            nxt = {}
            for J, (Fb, qb) in cur.items():
                nu = J[s_]
                for mu in range(5):
                    Fp = P.c.get((mu, nu))
                    if Fp is None: continue
                    qp = P.q((mu, nu))
                    K2 = J[:s_] + (mu,) + J[s_ + 1:]
                    t = self.tmul(Fp, qp, Fb, qb)
                    if K2 in nxt:
                        nxt[K2] = (add(nxt[K2][0], t), nxt[K2][1])
                    else:
                        nxt[K2] = (t, qp + qb)
            cur = nxt
        S = None
        for I, F in A.c.items():
            b = cur.get(I)
            if b is None: continue
            S = add(S, self.tmul(tr(F, 0), A.q(I), b[0], b[1]))
        return S

    def field_Z(self, s1, s2):
        """Z_(s1 s2) in chart A (mode (s1, s2)): s1 = +1: Z^zb = -2 r2, Z^f = s2 z / r2; s1 = -1: Z^z = -2 r2, Z^f = s2 zb / r2"""
        c = {}
        c[(3,) if s1 > 0 else (2,)] = smul(self.r2, -2.0)
        c[(4,)] = smul(self.ir2, float(s2))
        return Ten('u', (s1, s2), c, self.N)


# ---------------------------------------------------------------- complex words, canonical forms, real-word bounds
SGN = [(1, 1), (1, -1), (-1, 1), (-1, -1)]          # complex letters 1..4 = Z++, Z+-, Z-+, Z--; 0 = T
LIDX = {(1, 1): 1, (1, -1): 2, (-1, 1): 3, (-1, -1): 4}
CRE = {'K13': [1, 1, 1, 1], 'K14': [1, -1, 1, -1], 'K23': [1, 1, -1, -1], 'K24': [-1, 1, 1, -1]}   # |coef| = 1/4 each
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
ZR = ['T', 'K13', 'K14', 'K23', 'K24']


def canon(z, w, swap=False):
    """canonical representative of the complex word (z, w) (w applied right to left on z) under the reflections
    s1 -> -s1, s2 -> -s2 of all letters; swap: chart B (s1 <-> s2)"""
    letters = [z] + list(reversed(w))
    if swap:
        letters = [0 if L == 0 else LIDX[(SGN[L - 1][1], SGN[L - 1][0])] for L in letters]
    f1 = f2 = 1
    for L in letters:
        if L:
            f1, f2 = SGN[L - 1][0], SGN[L - 1][1]
            break
    out = [0 if L == 0 else LIDX[(SGN[L - 1][0] * f1, SGN[L - 1][1] * f2)] for L in letters]
    return out[0], tuple(reversed(out[1:]))


def expand_abs(word, zreal):
    """the real word over the complex choices: list of (|coef| * |Cartan factors|, z, w)"""
    if zreal == 'T':
        terms = [(1.0, 0, (), (0, 0))]
    else:
        terms = [(0.25, k + 1, (), SGN[k]) for k in range(4)]
    for L in reversed(word):
        new = []
        for (c, z, w, m) in terms:
            if L == 'T':
                new.append((c, z, (0,) + w, m))
            elif L == 'K12':
                if m[0]: new.append((c * abs(m[0]), z, w, m))
            elif L == 'K34':
                if m[1]: new.append((c * abs(m[1]), z, w, m))
            else:
                for k in range(4):
                    s = SGN[k]
                    new.append((c * 0.25, z, (k + 1,) + w, (m[0] + s[0], m[1] + s[1])))
        terms = new
    return [(c, z, w) for (c, z, w, m) in terms]
