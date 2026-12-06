"""RIG-S1: exact Lie derivatives along words in Gamma = {T, K12, K34, K13, K14, K23, K24} on the background (computed,
floating point; no growth model, no rotation proxy).

Tensors are arrays a[k, i1, ..., ir, q, p]: k the Taylor coefficient (jets.py convention, f_alpha/alpha!) of a truncated
jet in (u, v, x) of order n, i1..ir coordinate indices in (u, v, x, phi1, phi2) = 0..4, q a point of the phase grid, p a
spatial point.  The background is T^2-invariant, so a tensor reached from it by Lie derivatives is a trigonometric
polynomial in (phi1, phi2); every one has a parity (e1, e2) (f(phi_i + pi) = (-1)^e_i f) and degree <= 5, and is held
EXACTLY on the half grid phi_i = j pi/6, j = 0..5 (q = 6 j1 + j2), with spectral differentiation through the parity
extension to the 12-point grid (exact for the frequencies that occur: odd <= 5, even <= 4).  A phase-independent tensor
has q-extent 1 and parity None.

Lie derivative:  (L_Y A)^{a..}_{b..} = Y^r d_r A - sum_up A^{..r..} d_r Y^a + sum_down A_{..r..} d_b Y^r, d_r a jet
derivative for r < 3 (order drops by one) and a spectral phase derivative for r = 3, 4.  K12 = d_phi1, K34 = d_phi2 act
componentwise and keep the order.  Covariant derivative D (derivative index first) with the background's Christoffel
symbols as jets.  Norms: the k-norm (Frobenius of the frame components in the frame of def:tl5-hf-frame; up slots with
the dual coframe)."""
import sys, math, itertools, numpy as np
sys.path.insert(0, '../g0')
from jets import basis, Jet

MPH, HPH = 12, 6
PH = np.arange(HPH) * np.pi / HPH
P1G, P2G = [a.ravel() for a in np.meshgrid(PH, PH, indexing='ij')]       # q = 6 j1 + j2
NQ = HPH * HPH


def KN(n):
    return len(basis(n)[0])


_MM = {}
def mulmap(n):
    """for each j in basis(n): (ii, kk) with k = pos[idx[i] + idx[j]] for all i with |i| + |j| <= n"""
    if n in _MM:
        return _MM[n]
    idx, pos, _, _ = basis(n)
    out = []
    for b in idx:
        ii, kk = [], []
        for i, a in enumerate(idx):
            c = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            if sum(c) <= n:
                ii.append(i); kk.append(pos[c])
        out.append((np.array(ii, int), np.array(kk, int)))
    _MM[n] = out
    return out


_DM = {}
def dermap(n, r):
    if (n, r) in _DM:
        return _DM[(n, r)]
    idx, pos, _, _ = basis(n); idx2 = basis(n - 1)[0]
    src, fac = [], []
    for a in idx2:
        b = list(a); b[r] += 1
        src.append(pos[tuple(b)]); fac.append(a[r] + 1.0)
    _DM[(n, r)] = (np.array(src, int), np.array(fac))
    return _DM[(n, r)]


def jder(a, n, r):
    src, fac = dermap(n, r)
    return a[src] * fac.reshape((-1,) + (1,) * (a.ndim - 1))


def _dmat(e, M=MPH):
    H = M // 2
    k = np.fft.fftfreq(M, 1.0 / M); ik = 1j * k; ik[M // 2] = 0
    D = np.zeros((H, H))
    for j in range(H):
        f = np.zeros(M); f[j] = 1.0; f[j + H] = (-1) ** e
        D[:, j] = np.real(np.fft.ifft(ik * np.fft.fft(f)))[:H]
    return D


def _imat(e, fac, M=MPH):
    """interpolation from the half grid (M/2 points) to the half grid with fac times the points (parity e)"""
    H = M // 2; M2 = M * fac; H2 = M2 // 2
    I = np.zeros((H2, H))
    for j in range(H):
        f = np.zeros(M); f[j] = 1.0; f[j + H] = (-1) ** e
        F = np.fft.fft(f); G = np.zeros(M2, complex)
        G[:M // 2] = F[:M // 2]; G[-(M // 2) + 1:] = F[-(M // 2) + 1:]
        G[M // 2] = F[M // 2] / 2; G[-(M // 2)] = F[M // 2] / 2
        I[:, j] = np.real(np.fft.ifft(G))[:H2] * fac
    return I


DPH = {0: _dmat(0), 1: _dmat(1)}


def dphase(a, par, i):
    """d/dphi_i (i = 0, 1) of an array (..., NQ, P) with parity par"""
    sh = a.shape
    b = a.reshape(sh[:-2] + (HPH, HPH, sh[-1]))
    if i == 0:
        b = np.einsum('ij,...jkp->...ikp', DPH[par[0]], b)
    else:
        b = np.einsum('ij,...kjp->...kip', DPH[par[1]], b)
    return b.reshape(sh)


class Ten:
    """a: (K(n),) + (5,)*r + (Q, P); sl: slot types 'u'/'d'; par: None (phase independent) or (e1, e2)"""
    __slots__ = ('a', 'n', 'sl', 'par')

    def __init__(self, a, n, sl, par):
        self.a, self.n, self.sl, self.par = a, n, sl, par

    def trunc(self, m):
        return Ten(self.a[:KN(m)], m, self.sl, self.par)


class Field:
    """a vector field: comp r -> (jet array (K, Q, P), jl), and der (m, r) -> (jet array, jl) for d_m Z^r; par None or
    (1, 1) (the mixing rotations); kind 'T', 'C1', 'C2' (the Cartan fields d_phi), 'M' (mixing)"""
    def __init__(self, kind, comp, der, par, name):
        self.kind, self.comp, self.der, self.par, self.name = kind, comp, der, par, name


def jmul(Y, jl, A, n, Qo):
    """truncated product of the scalar jet Y (K, Qy, P) with the array A (K', ..., Qa, P), order n, q-extent Qo"""
    mm = mulmap(n); Kn = len(mm)
    out = np.zeros((Kn,) + A.shape[1:-2] + (Qo, A.shape[-1]))
    ex = A.ndim - 3
    for j in jl:
        if j >= Kn:
            continue
        ii, kk = mm[j]
        out[kk] += A[ii] * Y[j].reshape((1,) * (ex + 1) + Y.shape[1:])
    return out


def _parsum(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    return ((p1[0] + p2[0]) % 2, (p1[1] + p2[1]) % 2)


def _take(a, slot, val):
    """a[:, ..., val (at comp slot), ...] keeping dims"""
    return np.take(a, [val], axis=1 + slot)


def _add_slot(out, slot, val, arr):
    idx = [slice(None)] * out.ndim; idx[1 + slot] = slice(val, val + 1)
    out[tuple(idx)] += arr


def lie(Y, A):
    """L_Y A; None for an identically zero result (a Cartan field on a phase-independent tensor)"""
    if A is None:
        return None
    if Y.kind in ('C1', 'C2'):
        if A.par is None:
            return None
        return Ten(dphase(A.a, A.par, 0 if Y.kind == 'C1' else 1), A.n, A.sl, A.par)
    n = A.n; no = n - 1; Kn = KN(no)
    parY = Y.par; par = _parsum(A.par, parY)
    Qo = NQ if par is not None else 1
    At = A.a[:Kn]
    out = np.zeros((Kn,) + A.a.shape[1:-2] + (Qo, A.a.shape[-1]))
    for r, (Ya, jl) in Y.comp.items():
        if r < 3:
            dA = jder(A.a, n, r)
        else:
            if A.par is None:
                continue
            dA = dphase(At, A.par, r - 3)
        out += jmul(Ya, jl, dA, no, Qo)
    for s, typ in enumerate(A.sl):
        for (m, r), (Da, jl) in Y.der.items():
            if typ == 'd':
                _add_slot(out, s, m, jmul(Da, jl, _take(At, s, r), no, Qo))
            else:
                _add_slot(out, s, r, -jmul(Da, jl, _take(At, s, m), no, Qo))
    return Ten(out, no, A.sl, par)


class Background:
    """metric, inverse, Christoffel symbols and frame on a set of points, from field jets of order N0"""
    def __init__(self, F, U, X, N0, cfun=None):
        import geom as Gm, lemmaF as LF
        self.N0 = N0
        P = U.size; self.P = P
        Xj = Jet.var(2, X, N0)
        gj, bj, E2Wj = Gm.metric_jets(F, Xj, N0)
        cj = LF.c_jet(U, N0)
        flat = lambda J: J.c.reshape(J.c.shape[0], P)
        K0 = KN(N0)
        G = np.zeros((K0, 5, 5, 1, P))
        for (m, n_), J in gj.items():
            G[:, m, n_, 0] = flat(J); G[:, n_, m, 0] = flat(J)
        self.G = Ten(G, N0, 'dd', None)
        g00, g01, g02, g22, g33, g44 = gj[(0, 0)], gj[(0, 1)], gj[(0, 2)], gj[(2, 2)], gj[(3, 3)], gj[(4, 4)]
        i01 = g01.recip(); i22 = g22.recip()
        inv = {(0, 1): i01, (1, 2): -1 * g02 * i01 * i22, (2, 2): i22, (3, 3): g33.recip(), (4, 4): g44.recip(),
               (1, 1): (g00 * g22 - g02 * g02) * (-1 * i01 * i01 * i22)}
        Gi = np.zeros((K0, 5, 5, 1, P))
        for (m, n_), J in inv.items():
            Gi[:, m, n_, 0] = flat(J); Gi[:, n_, m, 0] = flat(J)
        self.Gi = Ten(Gi, N0, 'uu', None)
        # Christoffel Gamma^r_{ab}, order N0 - 1
        n1 = N0 - 1; K1 = KN(n1)
        dG = np.zeros((K1, 5, 5, 5, 1, P))                                  # dG[k, c, a, b] = d_c g_ab
        for c in range(3):
            dG[:, c] = jder(G, N0, c)
        low = 0.5 * (np.einsum('kasb...->ksab...', dG) + np.einsum('kbsa...->ksab...', dG) - dG)
        Gam = np.zeros((K1, 5, 5, 5, 1, P))
        alljl = list(range(K1))
        for r in range(5):
            for s in range(5):
                if not np.any(Gi[:, r, s]):
                    continue
                Gam[:, r] += jmul(Gi[:K1, r, s], alljl, low[:, s], n1, 1)
        self.Gam = Gam; self.nG = n1
        self.gamnz = [(r, c, l) for r in range(5) for c in range(5) for l in range(5) if np.any(Gam[:, r, c, l])]
        self.gam_jl = {}
        for (r, c, l) in self.gamnz:
            self.gam_jl[(r, c, l)] = [k for k in range(K1) if np.any(Gam[k, r, c, l])]
        # frame (values)
        G0v = G[0, :, :, 0].transpose(2, 0, 1)
        self.E, self.nX = Gm.frame(G0v, flat(cj)[0], flat(bj)[0], flat(E2Wj)[0])
        self.Einv = np.einsum('R,pab,pRb->pRa', np.diag(Gm.ETA), G0v, self.E)
        self.cj, self.bj, self.Xj = cj, bj, Xj
        self.X = X.ravel(); self.U = U.ravel()

    # ---- the fields ----
    def field_T(self):
        N0, P = self.N0, self.P
        cb = self.cj * self.bj
        flat = lambda J: J.c.reshape(J.c.shape[0], 1, P)
        one = np.zeros((KN(N0), 1, P)); one[0] = 1.0
        nzj = lambda a: [k for k in range(a.shape[0]) if np.any(a[k])]
        comp = {0: flat(self.cj), 1: one, 2: flat(cb)}
        comp = {r: (a, nzj(a)) for r, a in comp.items()}
        der = {}
        for (m, r, J) in ((0, 0, self.cj), (0, 2, cb), (1, 2, cb), (2, 2, cb)):
            d = J.d(m)
            a = np.zeros((KN(N0), 1, P)); a[:KN(N0 - 1)] = d.c.reshape(d.c.shape[0], 1, P)
            der[(m, r)] = (a, nzj(a))
        return Field('T', comp, der, None, 'T')

    def field_C(self, i):
        return Field('C1' if i == 1 else 'C2', {}, {}, None, 'K12' if i == 1 else 'K34')

    def field_M(self, name):
        """K13, K14, K23, K24: (x, phi1, phi2) components f_r(x) h_r(phi1, phi2)"""
        N0, P = self.N0, self.P
        Xj = self.Xj
        f = [(-2) * (1 - Xj * Xj).sqrt(), ((1 - Xj) / (1 + Xj)).sqrt(), ((1 + Xj) / (1 - Xj)).sqrt()]
        c1, s1, c2, s2 = np.cos(P1G), np.sin(P1G), np.cos(P2G), np.sin(P2G)
        # (h, d h/d phi1, d h/d phi2) for the three components
        tab = {'13': [(c1 * c2, -s1 * c2, -c1 * s2), (s1 * c2, c1 * c2, -s1 * s2), (-c1 * s2, s1 * s2, -c1 * c2)],
               '14': [(c1 * s2, -s1 * s2, c1 * c2), (s1 * s2, c1 * s2, s1 * c2), (c1 * c2, -s1 * c2, -c1 * s2)],
               '23': [(s1 * c2, c1 * c2, -s1 * s2), (-c1 * c2, s1 * c2, c1 * s2), (-s1 * s2, -c1 * s2, -s1 * c2)],
               '24': [(s1 * s2, c1 * s2, s1 * c2), (-c1 * s2, s1 * s2, -c1 * c2), (s1 * c2, c1 * c2, -s1 * s2)]}[name]
        idx = basis(N0)[0]
        xonly = [k for k, a in enumerate(idx) if a[0] == 0 and a[1] == 0]
        def mk(J, h):
            a = J.c.reshape(J.c.shape[0], 1, P) * h.reshape(1, NQ, 1)
            full = np.zeros((KN(N0), NQ, P)); full[:a.shape[0]] = a
            return full
        comp, der = {}, {}
        for i, r in enumerate((2, 3, 4)):
            h, h1, h2 = tab[i]
            comp[r] = (mk(f[i], h), xonly)
            df = f[i].d(2)
            der[(2, r)] = (mk(df, h), xonly)
            der[(3, r)] = (mk(f[i], h1), xonly)
            der[(4, r)] = (mk(f[i], h2), xonly)
        return Field('M', comp, der, (1, 1), 'K' + name)

    def fields(self):
        return [self.field_T(), self.field_C(1), self.field_C(2)] + [self.field_M(nm) for nm in ('13', '14', '23', '24')]

    # ---- covariant derivative (derivative slot first) ----
    def cov(self, A):
        n = A.n; no = n - 1; Kn = KN(no)
        par = A.par; Qo = NQ if par is not None else 1
        At = A.a[:Kn]
        r_ = len(A.sl)
        out = np.zeros((Kn, 5) + A.a.shape[1:-2] + (Qo, A.a.shape[-1]))
        for c in range(5):
            if c < 3:
                dA = jder(A.a, n, c)
            elif par is not None:
                dA = dphase(At, par, c - 3)
            else:
                dA = None
            if dA is not None:
                out[:, c] += dA if dA.shape[-2] == Qo else np.broadcast_to(dA, dA.shape[:-2] + (Qo, dA.shape[-1]))
        for (r, c, l) in self.gamnz:
            Ga = self.Gam[:, r, c, l]; jl = self.gam_jl[(r, c, l)]
            for s, typ in enumerate(A.sl):
                if typ == 'u':
                    # + Gamma^r_{cl} A^{..l..} -> slot value r
                    t = jmul(Ga, jl, _take(At, s, l), no, Qo)
                    idx = [slice(None)] * (out.ndim); idx[1] = c; idx[2 + s] = slice(r, r + 1)
                    out[tuple(idx)] += t
                else:
                    # - Gamma^l_{c a} A_{..l..} with (r -> l_sum, l -> a): here Gamma^r_{c l}: index r is the summed one, l = a
                    t = jmul(Ga, jl, _take(At, s, r), no, Qo)
                    idx = [slice(None)] * (out.ndim); idx[1] = c; idx[2 + s] = slice(l, l + 1)
                    out[tuple(idx)] -= t
        return Ten(out, no, 'd' + A.sl, par)

    def gprime(self, h):
        """Gamma'[h]^r_{ab} = 1/2 g^{rs}(D_a h_sb + D_b h_sa - D_s h_ab), h a symmetric (0,2) tensor"""
        Dh = self.cov(h)                                                    # [k, c, a, b] = D_c h_ab
        n = Dh.n; Kn = KN(n); a = Dh.a
        low = 0.5 * (np.einsum('kasb...->ksab...', a) + np.einsum('kbsa...->ksab...', a) - a)   # low[s, a, b]
        Qo = a.shape[-2]
        out = np.zeros_like(low)
        Gi = self.Gi.a
        for r in range(5):
            for s in range(5):
                if not np.any(Gi[:, r, s]):
                    continue
                jl = [k for k in range(Kn) if np.any(Gi[k, r, s])]
                out[:, r] += jmul(Gi[:Kn, r, s], jl, low[:, s], n, Qo)
        return Ten(out, n, 'udd', h.par)

    def riemann(self):
        """R^r_{s m n} = d_m Gam^r_{ns} - d_n Gam^r_{ms} + Gam^r_{ml} Gam^l_{ns} - Gam^r_{nl} Gam^l_{ms}; slots u d d d"""
        n1 = self.nG; n2 = n1 - 1; K2 = KN(n2); P = self.P
        Gam = self.Gam
        dGam = np.zeros((K2, 5, 5, 5, 5, 1, P))                             # [k, c, r, m, n] = d_c Gam^r_{mn}
        for c in range(3):
            dGam[:, c] = jder(Gam, n1, c)
        R = np.einsum('kmrns...->krsmn...', dGam) - np.einsum('knrms...->krsmn...', dGam)
        alljl = list(range(K2))
        for (r, m, l) in self.gamnz:
            Ga = Gam[:K2, r, m, l]
            # + Gam^r_{ml} Gam^l_{ns}  (all n, s)
            t = jmul(Ga, alljl, Gam[:K2, l], n2, 1)                          # [k, n, s]
            R[:, r, :, m, :] += np.einsum('kns...->ksn...', t)
            # - Gam^r_{nl} Gam^l_{ms}: here (r, n=m_, l): the slot n is this m
            R[:, r, :, :, m] -= np.einsum('kms...->ksm...', t)
        return Ten(R, n2, 'uddd', None)

    # ---- norms ----
    def norm(self, A, ref=1):
        """k-norm of the values of A at every phase-grid point and point: (Q', P); ref > 1 refines the phase grid"""
        v = A.a[0]                                                          # (5,)*r + (Q, P)
        if ref > 1 and A.par is not None:
            I1, I2 = _imat(A.par[0], ref), _imat(A.par[1], ref)
            sh = v.shape
            b = v.reshape(sh[:-2] + (HPH, HPH, sh[-1]))
            b = np.einsum('ij,...jkp->...ikp', I1, b); b = np.einsum('ij,...kjp->...kip', I2, b)
            v = b.reshape(sh[:-2] + (b.shape[-3] * b.shape[-2], sh[-1]))
        r = len(A.sl)
        letters = 'abcdefgh'
        for s, typ in enumerate(A.sl):
            M = self.E if typ == 'd' else self.Einv                          # [p, A, mu]
            # contract slot s
            v = np.moveaxis(v, s, 0)
            v = np.einsum('pAm,m...p->A...p', M, v)
            v = np.moveaxis(v, 0, s)
        return np.sqrt(np.sum(v.reshape((-1,) + v.shape[-2:]) ** 2, axis=0))
