"""RIG-S1: exact Lie derivatives along words in Gamma with complex single-mode letters (computed, floating point).

The mixing rotations are combinations of four complex fields of definite weight under the T^2 action,
    Z_s = e^{i s.phi} (-2 sqrt(1-x^2) d_x - i s1 sqrt((1-x)/(1+x)) d_phi1 + i s2 sqrt((1+x)/(1-x)) d_phi2),  s in {+-1}^2,
    K13 = (Z++ + Z+- + Z-+ + Z--)/4,        K14 = (Z++ - Z+- + Z-+ - Z--)/(4i),
    K23 = (Z++ + Z+- - Z-+ - Z--)/(4i),     K24 = (-Z++ + Z+- + Z-+ - Z--)/4,
and the background is T^2-invariant, so L^W A for a word W in {T, Z_s} applied to a single-mode tensor a e^{i m.phi} is
again single-mode, of mode m + sum s: the phase axis disappears (exact).  K12 = d_phi1 and K34 = d_phi2 act on a
single-mode tensor as multiplication by i m1, i m2.  A real word is the sum over the complex choices of its mixing letters
(and of Z) with the coefficients above and the Cartan factors at the modes where they act; its values at a phase are
reconstructed from the complex words' values (realwords()).

Arrays as in lie5: a[k, i1..ir, 1, p] (complex), the q-axis kept of extent 1."""
import sys, math, itertools, numpy as np
sys.path.insert(0, '../g0')
from jets import basis, Jet
import lie5 as L5
from lie5 import KN, mulmap, dermap, jder

SGN = [(1, 1), (1, -1), (-1, 1), (-1, -1)]                       # complex letters Z++, Z+-, Z-+, Z--
CRE = {'K13': np.array([1, 1, 1, 1]) / 4, 'K14': np.array([1, -1, 1, -1]) / 4j,
       'K23': np.array([1, 1, -1, -1]) / 4j, 'K24': np.array([-1, 1, 1, -1]) / 4}
MIXR = ['K13', 'K14', 'K23', 'K24']


class Ten:
    __slots__ = ('a', 'n', 'sl', 'm')

    def __init__(self, a, n, sl, m):
        self.a, self.n, self.sl, self.m = a, n, sl, m


class Field:
    def __init__(self, kind, comp, der, m, name):
        self.kind, self.comp, self.der, self.m, self.name = kind, comp, der, m, name


def jmul(Y, jl, A, n):
    mm = mulmap(n); Kn = len(mm)
    out = np.zeros((Kn,) + A.shape[1:], dtype=np.result_type(A, Y))
    ex = A.ndim - 3
    for j in jl:
        if j >= Kn:
            continue
        ii, kk = mm[j]
        out[kk] += A[ii] * Y[j].reshape((1,) * (ex + 1) + Y.shape[1:])
    return out


def _take(a, slot, val):
    return a[(slice(None),) * (1 + slot) + (slice(val, val + 1),)]


def _sl(out, slot, val):
    return (slice(None),) * (1 + slot) + (slice(val, val + 1),)


def lie(Y, A):
    n = A.n; no = n - 1; Kn = KN(no)
    m = A.m; At = A.a[:Kn]
    dt = np.complex128 if (np.iscomplexobj(A.a) or Y.kind == 'Z') else np.float64
    out = np.zeros((Kn,) + A.a.shape[1:], dtype=dt)
    for r, (Ya, jl) in Y.comp.items():
        if r < 3:
            dA = jder(A.a, n, r)
        else:
            if m[r - 3] == 0:
                continue
            dA = (1j * m[r - 3]) * At
        out += jmul(Ya, jl, dA, no)
    for s, typ in enumerate(A.sl):
        for (mm_, r), (Da, jl) in Y.der.items():
            if typ == 'd':
                out[_sl(out, s, mm_)] += jmul(Da, jl, _take(At, s, r), no)
            else:
                out[_sl(out, s, r)] -= jmul(Da, jl, _take(At, s, mm_), no)
    return Ten(out, no, A.sl, (m[0] + Y.m[0], m[1] + Y.m[1]))


class Background(L5.Background):
    def field_Z(self, k):
        s1, s2 = SGN[k]
        N0, P = self.N0, self.P
        Xj = self.Xj
        w = [(-2) * (1 - Xj * Xj).sqrt(), ((1 - Xj) / (1 + Xj)).sqrt(), ((1 + Xj) / (1 - Xj)).sqrt()]
        cst = [1.0, -1j * s1, 1j * s2]
        idx = basis(N0)[0]
        xonly = [kk for kk, a in enumerate(idx) if a[0] == 0 and a[1] == 0]
        def mk(J, c):
            full = np.zeros((KN(N0), 1, P), complex); full[:J.c.shape[0]] = c * J.c.reshape(J.c.shape[0], 1, P)
            return full
        comp, der = {}, {}
        for i, r in enumerate((2, 3, 4)):
            comp[r] = (mk(w[i], cst[i]), xonly)
            der[(2, r)] = (mk(w[i].d(2), cst[i]), xonly)
            der[(3, r)] = (mk(w[i], 1j * s1 * cst[i]), xonly)
            der[(4, r)] = (mk(w[i], 1j * s2 * cst[i]), xonly)
        return Field('Z', comp, der, (s1, s2), 'Z%s%s' % ('+' if s1 > 0 else '-', '+' if s2 > 0 else '-'))

    def field_Tc(self):
        F = self.field_T()
        return Field('T', F.comp, F.der, (0, 0), 'T')

    def cfields(self):
        return [self.field_Tc()] + [self.field_Z(k) for k in range(4)]

    def ten(self, T5):
        """a real phase-independent lie5 tensor -> Ten of mode (0, 0)"""
        return Ten(T5.a, T5.n, T5.sl, (0, 0))

    def cov(self, A):
        n = A.n; no = n - 1; Kn = KN(no); m = A.m
        At = A.a[:Kn]
        out = np.zeros((Kn, 5) + A.a.shape[1:], dtype=A.a.dtype if np.iscomplexobj(A.a) else np.float64)
        for c in range(5):
            if c < 3:
                out[:, c] += jder(A.a, n, c)
            elif m[c - 3] != 0:
                out = out.astype(complex) if not np.iscomplexobj(out) else out
                out[:, c] += (1j * m[c - 3]) * At
        for (r, c, l) in self.gamnz:
            Ga = self.Gam[:, r, c, l]; jl = self.gam_jl[(r, c, l)]
            for s, typ in enumerate(A.sl):
                if typ == 'u':
                    t = jmul(Ga, jl, _take(At, s, l), no)
                    out[(slice(None), c) + (slice(None),) * s + (slice(r, r + 1),)] += t
                else:
                    t = jmul(Ga, jl, _take(At, s, r), no)
                    out[(slice(None), c) + (slice(None),) * s + (slice(l, l + 1),)] -= t
        return Ten(out, no, 'd' + A.sl, m)

    def gprime(self, h):
        Dh = self.cov(h)
        n = Dh.n; Kn = KN(n); a = Dh.a
        low = 0.5 * (np.einsum('kasb...->ksab...', a) + np.einsum('kbsa...->ksab...', a) - a)
        out = np.zeros_like(low)
        Gi = self.Gi.a
        for r in range(5):
            for s in range(5):
                if not np.any(Gi[:, r, s]):
                    continue
                jl = [k for k in range(Kn) if np.any(Gi[k, r, s])]
                out[:, r] += jmul(Gi[:Kn, r, s], jl, low[:, s], n)
        return Ten(out, n, 'udd', h.m)

    def riemann_c(self):
        return self.ten(self.riemann())

    def frame_vals(self, A):
        """frame components of the values: (5,)*r + (P,) complex"""
        v = A.a[0][..., 0, :]
        for s, typ in enumerate(A.sl):
            M = self.E if typ == 'd' else self.Einv                          # [p, A, mu]
            v = np.moveaxis(v, s, -2)                                       # (..., mu, p)
            sh = v.shape
            vv = np.moveaxis(v.reshape(-1, 5, sh[-1]), -1, 0)               # (p, rest, mu)
            vv = np.einsum('prm,pAm->prA', vv, M)
            v = np.moveaxis(vv, 0, -1).reshape(sh)                          # (..., A, p)
            v = np.moveaxis(v, -2, s)
        return v

    def hnorm(self, A):
        """Hermitian k-norm of the complex single-mode tensor (phase-independent modulus)"""
        v = self.frame_vals(A)
        return np.sqrt(np.sum(np.abs(v.reshape(-1, v.shape[-1])) ** 2, axis=0))


def phase_samples(n):
    """samples of [0, pi/4]^2 (the quarter-period and reflection symmetries of the family of real words)"""
    g = np.linspace(0, np.pi / 4, n)
    return [(a, b) for a in g for b in g]


class RealWords:
    """values of the real words from the complex ones.  cv[(z, w)] = frame values (comps..., P) of L^w pi^{Zc_z}, z in
    0..4 (T, Z++, Z+-, Z-+, Z--), w a tuple of complex letters in 0..4 (T, Z++, ..); a real word is a tuple of real letters
    in ('T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24'), applied right to left (the last letter acts first)."""
    def __init__(self, cv, phases):
        self.cv = cv; self.ph = phases

    @staticmethod
    def expand(word, zreal):
        """list of (coef, zc, wc, mode) over the complex choices, the Cartan factors included"""
        zch = [(1.0, 0, (0, 0))] if zreal == 'T' else [(CRE[zreal][k], k + 1, SGN[k]) for k in range(4)]
        terms = [(c, z, (), m) for (c, z, m) in zch]
        for L in reversed(word):                                             # the last letter acts first
            new = []
            for (c, z, w, m) in terms:
                if L == 'T':
                    new.append((c, z, (0,) + w, m))
                elif L == 'K12':
                    if m[0] != 0:
                        new.append((c * 1j * m[0], z, w, m))
                elif L == 'K34':
                    if m[1] != 0:
                        new.append((c * 1j * m[1], z, w, m))
                else:
                    for k in range(4):
                        s = SGN[k]
                        new.append((c * CRE[L][k], z, (k + 1,) + w, (m[0] + s[0], m[1] + s[1])))
            terms = new
        return terms

    def value_modes(self, word, zreal):
        """dict mode -> summed complex frame values"""
        acc = {}
        for (c, z, w, m) in self.expand(word, zreal):
            v = self.cv.get((z, w))
            if v is None:
                continue
            acc[m] = acc[m] + c * v if m in acc else c * v
        return acc

    def norms(self, word, zreal):
        """|real word| at every phase sample: (Nph, P)"""
        acc = self.value_modes(word, zreal)
        if not acc:
            return None
        out = []
        for (p1, p2) in self.ph:
            tot = None
            for m, v in acc.items():
                t = v * np.exp(1j * (m[0] * p1 + m[1] * p2))
                tot = t if tot is None else tot + t
            re = tot.real
            out.append(np.sqrt(np.sum(re.reshape(-1, re.shape[-1]) ** 2, axis=0)))
        return np.array(out)
