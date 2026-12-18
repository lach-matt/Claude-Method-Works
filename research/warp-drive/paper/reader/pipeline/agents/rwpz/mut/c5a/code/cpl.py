"""WP-CPL: per-cell outward enclosures of the couplings of def:tl5-hfxi-terms and of the bulk matrix of
def:tl5-hf-blocks (chapter 87), from the jets of the background on a (t, sigma, x) cell, in TMK arithmetic (tmk.py,
order K) and Ball arithmetic (ball.py), with the chart engine che.py of WP-D's store.

What is enclosed, per cell (upper ends unless stated):
  H_m, m = 0..3                      the coupling H_m = (sum_K |p^2_K . R^L|^2)^(1/2) = (sum_K (pi_K^11)^2)^(1/2)
  M_m_p, M_m_m, M_m_par, M_m         M_(m,+), M_(m,-), M_(m,par) and the full-map norm M_m of lem:tl5-hfxi-couplings (c)
  sqcO3                              sqrt(c) Omega^3
  T_lo, lamM_lo (lower), Krec0       |T|, lambda_M and K_rec^r at h = 0 (the closed form; nondecreasing in |T|^-1, lambda_M^-1)
  per case X: B_k_l_X (k <= l)       2 Omega^2 (b_kl): the text's exact blocks (largest eigenvalue on the diagonal,
                                     operator norm off it), over the jet space of the point
              Eo_k_X, Ei_k_X (lower) the diagonals of E_o, E_i (the evaluator's weights z, zb of final3_s<seed>.json)
WP-Z (2026-12-12): the weights are functions of (u, v) only, z = exp(-e_i log R_s - l_v v + l_v/2 + k_i),
zb = exp(-e_o log R_s - l_u u - 10 l_u + k_o), with R_s(u, v) the seed radius of lem:tl5-seed enclosed by seedr.py
(prodbg's seed_tmk/seed_jets, copied verbatim); then the code's covariant div Z is the remark's formula of
rem:tl5-hf-blocks.  WEIGHTS = 'approx' gives WP-CPL's x-dependent weights on the approximant's R (negative control).
Method (proved in the WP-CPL report):
  * phase reduction: every quantity above is invariant under the T^2 isometries, so it is computed at the points of
    phase (0, 0) of the cell; real words are reconstructed there exactly from the complex single-mode words;
  * the x-direction is re-parametrised by rho = sqrt((1 + x')/2) (x' the chart's x), so that every component z^q F
    of the chart has the polynomial value rho^|q| F at phase 0: the jets' TMKs are composed with
    delta_x = (x(rho) - x_c)/h, rho = rho_c + k delta_rho, over a jet box padded by 2^-30 inside the chart;
  * the frame F = (E0, E1, f1, f2, f3) at phase 0, with the i-parity of each frame vector in the chart's complex frame;
  * the families reduce to at most 20 columns (the coefficients c^ab_j enter only through M^-1, diagonal at phase 0);
  * lambda_max of a family Gram G = M^T M over the cell: Q from the float centre, a = |M q1|^2 as a TMK (first order
    exact), the rest of Q^T G Q by Ball products and Gershgorin, the 2 x 2 block bound, and 1/(1 - |Q^T Q - I|);
  * lambda_max of a symmetric TMK matrix (the blocks of B, and operator norms through the dilation [[0, B], [B^T, 0]])
    the same way with Q^T A Q formed linearly."""
import sys, os, math, time, itertools, json
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, 'eng'), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import ball as BL, tmk as TK, bjet as BJ, cells3 as C3, che as CH
from ball import Ball, U, ETA
from tmk import TMK
import seedr as SR

WEIGHTS = os.environ.get('WPZ_WEIGHTS', 'seed')    # 'seed' (WP-Z) or 'approx' (WP-CPL's, negative control only)
TRACE = None                                        # a list to record divZ and the weights per side and case (checks)

ETAV = np.array([-1.0, 1.0, 1.0, 1.0, 1.0])
XPAD = 2.0 ** -30
PF = (0, 0, 0, 1, 1)                     # i-parity of the frame vectors E0, E1, f1, f2, f3 in the chart's frame
MMAX = 3
FAM = ('par', 'p', 'm', 'full')
CASEKEY = {'A': '-2.00', 'S': '-1.10'}
SYM = [(A, B) for A in range(5) for B in range(A, 5)]


def upr(x):
    x = np.asarray(x, float)
    return x + 2 * U * np.abs(x) + ETA


# ------------------------------------------------------------------ TMK helpers (every radius outward)
def tzeros(shape):
    return TMK(np.zeros((TK.kc(),) + tuple(shape)))


def tstack(lst, axis=0):
    return TMK(np.stack([t.c for t in lst], axis=axis + 1), np.stack([np.broadcast_to(t.rad, t.shape) for t in lst], axis=axis))


def tein(spec, T, W):
    """einsum(spec, T, W) of a TMK T and an exact float array W: coefficients by numpy; radius |W| rad + gamma_n
    |W| sum_q |c_q| (n the number of terms per output entry), rounded up"""
    ins, out = spec.split('->'); a, b = ins.split(',')
    sizes = dict(zip(a, T.shape)); sizes.update(zip(b, W.shape))
    n = 1
    for ch in set(a + b) - set(out):
        n *= sizes[ch]
    c = np.einsum('Z' + a + ',' + b + '->Z' + out, T.c, W, optimize=True)
    aW = np.abs(W)
    r = np.einsum(spec, T.rad, aW, optimize=True) + 2.0 * (n + 1) * U * np.einsum(spec, np.abs(T.c).sum(axis=0), aW, optimize=True)
    return TMK(c, TK.rup(r, n + 4))


def tsum(T, axis):
    n = T.shape[axis]
    r = T.rad.sum(axis=axis) + 2.0 * (n + 1) * U * np.abs(T.c).sum(axis=0).sum(axis=axis)
    return TMK(T.c.sum(axis=axis + 1), TK.rup(r, n + 4))


def tsparse(A, T):
    """A @ T along T's first axis, A a scipy CSR matrix of exact floats"""
    sh = T.shape; kc = TK.kc()
    c = np.moveaxis(T.c, 1, 0).reshape(sh[0], -1)
    cc = np.moveaxis(np.asarray(A @ c).reshape((A.shape[0], kc) + sh[1:]), 0, 1)
    aA = abs(A)
    nmax = max(1, int(np.diff(A.indptr).max()))
    s = np.abs(T.c).sum(axis=0).reshape(sh[0], -1)
    r = np.asarray(aA @ T.rad.reshape(sh[0], -1)) + 2.0 * (nmax + 1) * U * np.asarray(aA @ s)
    return TMK(cc, TK.rup(r.reshape((A.shape[0],) + sh[1:]), nmax + 4))


def subst(T, M):
    """T (TMK in delta_t, delta_s, delta_x) composed with delta_x = X(delta_rho): M is the TMK stack (KC, nc) of the
    monomials delta_t^a delta_s^b X^c in the new variables; T's remainder stays a remainder (X maps [-1,1] into [-1,1])"""
    out = tein('qp,q...p->...p', M, T.c)
    return TMK(out.c, TK.rup(out.rad + T.rad, 2))


# ------------------------------------------------------------------ the cells: jet boxes and the rho parametrisation
def rho_plan(boxes, side):
    """per cell: the padded jet box and (rho_c, k) with [rho_c - k, rho_c + k] covering rho over the cell and mapped by
    x(rho) into the jet box (both checked in exact rational arithmetic)"""
    jb = np.array(boxes, float).copy(); nc = len(jb)
    rc = np.zeros(nc); rk = np.zeros(nc)
    for i in range(nc):
        lo, hi = jb[i, 2]
        if side == 'A':
            Xlo, Xhi = Fr(1 + lo) / 2, Fr(1 + hi) / 2
            plo = lo - XPAD if lo > -1 else -1.0; phi = hi + XPAD
            Plo, Phi = Fr(1 + plo) / 2, Fr(1 + phi) / 2
        else:
            Xlo, Xhi = Fr(1 - hi) / 2, Fr(1 - lo) / 2
            plo = lo - XPAD; phi = hi + XPAD if hi < 1 else 1.0
            Plo, Phi = Fr(1 - phi) / 2, Fr(1 - plo) / 2
        jb[i, 2] = (plo, phi)
        a = 0.0 if Xlo == 0 else np.nextafter(np.nextafter(math.sqrt(float(Xlo)), 0), 0)
        b = np.nextafter(np.nextafter(math.sqrt(float(Xhi)), 2), 2)
        if a == 0.0:
            c = b / 2; k = b / 2
        else:
            c = (a + b) / 2; k = np.nextafter(max(b - c, c - a), 2)
        Lo, Hi = Fr(c) - Fr(k), Fr(c) + Fr(k)
        assert Lo >= 0 and Lo * Lo <= Xlo and Hi * Hi >= Xhi, 'rho cover'
        assert Lo * Lo >= Plo and Hi * Hi <= Phi, 'rho into the jet box'
        rc[i], rk[i] = c, k
    return jb, rc, rk


def jets_rho(bg, boxes, side, N):
    """jets of the five fields on the padded boxes, re-parametrised by rho; returns (F, Ut, Vt, Xt, rho)"""
    jb, rc, rk = rho_plan(boxes, side)
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, jb, N)
    xc = 0.5 * (jb[:, 2, 0] + jb[:, 2, 1]); h = 0.5 * (jb[:, 2, 1] - jb[:, 2, 0])
    rho = TK.var(rc, rk, 2)
    r2 = rho * rho
    ih = 1.0 / h
    ihB = Ball(ih, 2 * U * np.abs(ih))
    if side == 'A':
        X = (r2 * 2.0 - (1.0 + xc)) * ihB             # 1 + xc is exact (grid of 2^-31 below 2)
    else:
        X = ((1.0 - xc) - r2 * 2.0) * ihB
    idx = TK._tables(TK.K)[0]
    dt = TK.var(np.zeros(len(jb)), np.ones(len(jb)), 0); ds = TK.var(np.zeros(len(jb)), np.ones(len(jb)), 1)
    one = TMK.const(np.ones(len(jb)))
    def pw(t, n):
        r = one
        for _ in range(n):
            r = r * t
        return r
    M = tstack([pw(dt, a) * pw(ds, b) * pw(X, cx) for (a, b, cx) in idx], 0)
    F2 = {k: BJ.BJet(subst(v.c, M), v.N) for k, v in F.items()}
    return F2, subst(Ut, M), subst(Vt, M), subst(Xt, M), rho


# ------------------------------------------------------------------ phase-0 values in the chart's frame
class P0:
    """values at phase (0, 0) of the chart's tagged components: A_I = rho^|q| F_I there (z = zb = rho, e^{i k2 phi2} = 1)"""

    def __init__(self, C, rho):
        self.C = C; self.rho = rho; self.rp = [TMK.const(np.ones(rho.shape)), rho]
        self.nc = rho.shape[0]

    def rpow(self, n):
        while len(self.rp) <= n:
            self.rp.append(self.rp[-1] * self.rho)
        return self.rp[n]

    def comp(self, T, I):
        v = T.c[I].c[0]
        q = T.q(I)
        return v if q == 0 else v * self.rpow(abs(q))

    def dense(self, T):
        """the tensor's phase-0 values as a TMK of shape (5,)*rank + (nc,)"""
        r = len(T.sl)
        out = tzeros((5,) * r + (self.nc,))
        for I in T.c:
            out[I] = self.comp(T, I)
        return out


def ipar(p):
    """i^p = s * i^(p mod 2)"""
    return (-1.0 if (p % 4) in (2, 3) else 1.0), p % 2


def frame(C, V0):
    """real parts (5 x 5: frame index, chart index) of E0, E1 (text's: (e4 - c e3)/|T|), f1, f2, f3 at phase 0, the
    metric's values g (5, 5), the lowered frame e^A = eta_A g(F_A, .) (real parts), and |X_j|^2"""
    nc = V0.nc
    g = V0.dense(C.g)
    E0 = V0.dense(C.E0); E1 = -V0.dense(C.E1)
    one = np.ones(nc)
    X = np.zeros((3, 5, nc))
    X[0, 2] = 1; X[0, 3] = 1                                  # X1 = d_z + d_zb
    X[1, 2] = 1; X[1, 3] = -1                                 # X2 = i (d_z - d_zb): real part, parity 1
    X[2, 4] = -1                                              # X3 = -i e_f = d_phi2: real part, parity 1
    sgn = (1.0, -1.0, -1.0)                                   # i^(2p)
    nX2 = [tein('abp,ap->bp', g, X[j]) for j in range(3)]
    nX2 = [tsum(tein('bp,bp->bp', nX2[j], X[j]), 0) * sgn[j] for j in range(3)]
    Fv = [E0, E1] + [TMK.const(X[j]) * nX2[j].sqrt().recip() for j in range(3)]
    Fm = tstack(Fv, 0)                                         # (A, a, nc)
    low = TK.einsum('Aap,abp->Abp', Fm, g)                     # g(F_A, e_b) real parts (parity PF[A])
    cof = tstack([low[A] * ETAV[A] for A in range(5)], 0)
    return Fm, cof, g, nX2


def to_frame(T, mats, pars, V0, pT=0):
    """frame components T(e^A, e^B, ...) (contravariant slots, mats = coframe) or T(F_A, ...) (covariant, mats =
    frame), real parts with the reality rule: total i-parity odd -> exactly 0, = 2 mod 4 -> sign"""
    D = V0.dense(T) if not isinstance(T, TMK) else T
    r = len(D.shape) - 1
    letters = 'abcd'[:r]; up = 'ABCD'[:r]
    cur = D; cs = letters
    for s in range(r):
        ns = cs[:s] + up[s] + cs[s + 1:]
        cur = TK.einsum('%sp,%s%sp->%sp' % (cs, up[s], cs[s], ns), cur, mats[s])
        cs = ns
    out = cur
    for J in itertools.product(range(5), repeat=r):
        sg, odd = ipar(pT + sum(pars[s][J[s]] for s in range(r)))
        if odd:
            out[J] = tzeros((V0.nc,))
        elif sg < 0:
            out[J] = -out[J]
    return out


# ------------------------------------------------------------------ the words
LETTER = {'K13': [(1, .25, 0), (2, .25, 0), (3, .25, 0), (4, .25, 0)],
          'K14': [(1, -.25, 1), (2, .25, 1), (3, -.25, 1), (4, .25, 1)],
          'K23': [(1, -.25, 1), (2, -.25, 1), (3, .25, 1), (4, .25, 1)],
          'K24': [(1, -.25, 0), (2, .25, 0), (3, .25, 0), (4, -.25, 0)]}


def expand_exact(word, zr):
    """the real word L_W1 .. L_Wm pi^zr at phase 0 as sum_t r_t i^p (complex word (z, w)): list of (r, z, w) and p"""
    if zr == 'T':
        terms = [(1.0, 0, 0, (), (0, 0))]
    else:
        terms = [(r, p, k, (), CH.SGN[k - 1]) for (k, r, p) in LETTER[zr]]
    for L in reversed(word):
        new = []
        for (r, p, z, w, m) in terms:
            if L == 'T':
                new.append((r, p, z, (0,) + w, m))
            elif L in ('K12', 'K34'):
                f = m[0] if L == 'K12' else m[1]
                if f:
                    new.append((r * f, p + 1, z, w, m))
            else:
                for (k, rr, pp) in LETTER[L]:
                    s = CH.SGN[k - 1]
                    new.append((r * rr, p + pp, z, (k,) + w, (m[0] + s[0], m[1] + s[1])))
        terms = new
    out = []; par = None
    for (r, p, z, w, m) in terms:
        sg, odd = ipar(p)
        assert par is None or par == odd
        par = odd
        out.append((r * sg, z, w))
    return out, (par or 0)


_WPLAN = {}


def word_plan(m):
    """complex words of length m + 1 (all, no orbit reduction), the real words K = (W1..Wm, Z), Z in ZR, and the
    sparse matrix of the reconstruction with each real word's i-parity"""
    if m in _WPLAN:
        return _WPLAN[m]
    import scipy.sparse as sp
    cw = [(z, w) for z in range(5) for mm in range(m + 1) for w in itertools.product(range(5), repeat=mm)]   # K12, K34 add no letter
    pos = {k: i for i, k in enumerate(cw)}
    rows, cols, vals, par, names = [], [], [], [], []
    for word in itertools.product(CH.RL, repeat=m):
        for zr in CH.ZR:
            terms, p = expand_exact(word, zr)
            acc = {}
            for (r, z, w) in terms:
                acc[pos[(z, w)]] = acc.get(pos[(z, w)], 0.0) + r
            k = len(names)
            for j, v in acc.items():
                if v != 0:
                    rows.append(k); cols.append(j); vals.append(v)
            par.append(p); names.append(word + (zr,))
    A = sp.csr_matrix((vals, (rows, cols)), shape=(len(names), len(cw)))
    _WPLAN[m] = (cw, A, np.array(par), names)
    return _WPLAN[m]


def real_words_frame(Wd, cof, V0, m):
    """pi_K^AB (TMK (nK, 5, 5, nc)) for every real word K of length m + 1, the raised Lie derivatives of
    def:tl5-hf-triples (letters.Words kind 'H': raise2(pi^Z), then L_W), in the frame F at phase 0"""
    cw, A, par, names = word_plan(m)
    D = tstack([V0.dense(Wd.get('H', z, w)) for (z, w) in cw], 0)             # (nW, a, b, nc), real at phase 0
    T1 = TK.einsum('wabp,Aap->wAbp', D, cof)
    R = TK.einsum('wAbp,Bbp->wABp', T1, cof)                                  # real parts, i-parity PF[A] + PF[B]
    P = tsparse(A, R)
    sgn = np.zeros((len(names), 5, 5))
    for A_ in range(5):
        for B_ in range(5):
            for p in (0, 1):
                s, odd = ipar(p + PF[A_] + PF[B_])
                sgn[par == p, A_, B_] = 0.0 if odd else s
    return tein('kABp,kAB->kABp', P, sgn), names


# ------------------------------------------------------------------ family columns and the Gram bound
def family_cols(P, iT, sM):
    """columns of the reduced family maps (the c^ab_j through M^-1 = diag(1/M_jj) at phase 0)"""
    nK = P.shape[0]
    def pc(a, b): return P[:, a, b]
    T00 = pc(0, 0) + pc(1, 1)
    out = {}
    tcol = [T00 * iT, pc(0, 1) * iT * 2.0] + [pc(a, 0) * iT for a in (2, 3, 4)]
    W = {}
    for a in range(5):
        for j in range(3):
            if a == 0: w = pc(0, 2 + j)
            elif a == 1: w = pc(1, 2 + j) * 2.0
            else: w = pc(a, 2 + j) - pc(1, 1) if a == 2 + j else pc(a, 2 + j)
            W[a, j] = w * sM[j]
    out['full'] = tstack(tcol + [W[a, j] for a in range(5) for j in range(3)], 1)
    for nm, s in (('p', 1.0), ('m', -1.0)):
        out[nm] = tstack([(T00 + pc(0, 1) * (2.0 * s)) * iT * 0.5] +
                         [(pc(0, 2 + j) + pc(1, 2 + j) * (2.0 * s)) * sM[j] * 0.5 for j in range(3)], 1)
    out['par'] = tstack([pc(a, 0) * iT for a in (2, 3, 4)] + [W[a, j] for a in (2, 3, 4) for j in range(3)], 1)
    return out


def qtq_eps(Q):
    """an upper bound of |Q^T Q - I|_2 per cell (Q: (nc, n, n) floats)"""
    n = Q.shape[-1]
    E = np.einsum('pki,pkj->pij', Q, Q) - np.eye(n)[None]
    return np.sqrt((E ** 2).sum(axis=(1, 2))) * (1 + 8 * U) + 4.0 * (n + 2) * n * U


def top2(a, c, beta):
    """an upper bound of lambda_max [[a, beta], [beta, c]] (nondecreasing in a, c, |beta|), rounded up"""
    t = upr(upr(a + c) * 0.5)
    d = upr(np.abs(a - c)) * 0.5
    r = upr(np.sqrt(upr(upr(d * d) + upr(beta * beta))))
    return upr(t + r)


def unscale(lam, eps):
    """lambda_max(A) from lambda' >= lambda_max(Q^T A Q): x = Q y gives (1 - eps)|y|^2 <= |x|^2 <= (1 + eps)|y|^2, so
    lambda_max(A) <= lambda'/(1 - eps) when lambda' >= 0 and <= lambda'/(1 + eps) when lambda' < 0 (+inf if eps >= 1/2)"""
    out = np.where(lam >= 0, upr(lam / np.maximum(1 - eps, 0.5)), upr(lam / (1 + eps)))
    return np.where(eps < 0.5, out, np.inf)


def gram_top(M):
    """upper bound over the cell of lambda_max(M^T M), M a TMK (nK, n, nc)"""
    nK, n, nc = M.shape
    Mc = M.c[0]
    G = np.einsum('kip,kjp->pij', Mc, Mc)
    w, Q = np.linalg.eigh(G)
    Q = np.ascontiguousarray(Q[:, :, ::-1])
    Y = tein('kip,pij->kjp', M, Q)
    y1 = Y[:, 0]
    a = tsum(y1 * y1, 0).upper()
    if n == 1:
        return unscale(a, qtq_eps(Q))
    m = Y.c[0]; r = Y.spread()
    am = np.abs(m)
    Gm = np.einsum('kip,kjp->ijp', m, m)
    # |Y_ki Y_kj - m_ki m_kj| <= |m_ki| r_kj + r_ki |m_kj| + r_ki r_kj (R-WP-CPL: 2 |m_ki| r_kj alone fails off the diagonal)
    Gr = (np.einsum('kip,kjp->ijp', am, r) + np.einsum('kip,kjp->ijp', r, am) + np.einsum('kip,kjp->ijp', r, r)
          + 2.0 * (nK + 1) * U * np.einsum('kip,kjp->ijp', am, am))
    Gr = TK.rup(Gr, nK + 6)
    Gabs = upr(np.abs(Gm) + Gr)
    beta = upr(np.sqrt(upr((Gabs[0, 1:] ** 2).sum(axis=0))))
    off = Gabs[1:, 1:].copy()
    for j in range(n - 1):
        off[j, j] = 0
    c = upr(upr(Gm[1:, 1:][range(n - 1), range(n - 1)] + Gr[1:, 1:][range(n - 1), range(n - 1)]) + upr(off.sum(axis=1)))
    c = c.max(axis=0)
    return unscale(top2(a, c, beta), qtq_eps(Q))


def sym_top(A):
    """upper bound over the cell of lambda_max of the symmetric TMK matrix A (n, n, nc)"""
    n, _, nc = A.shape
    Ac = A.c[0]
    w, Q = np.linalg.eigh(0.5 * (Ac + Ac.transpose(1, 0, 2)).transpose(2, 0, 1))
    Q = np.ascontiguousarray(Q[:, :, ::-1])
    B1 = tein('ijp,pia->ajp', A, Q)
    Ap = tein('ajp,pjb->abp', B1, Q)
    a = Ap[0, 0].upper()
    if n == 1:
        return unscale(a, qtq_eps(Q))
    ab = Ap.absup()
    beta = upr(np.sqrt(upr((ab[0, 1:] ** 2).sum(axis=0))))
    up = np.stack([Ap[j, j].upper() for j in range(1, n)])
    off = ab[1:, 1:].copy()
    for j in range(n - 1):
        off[j, j] = 0
    c = upr(up + upr(off.sum(axis=1))).max(axis=0)
    return unscale(top2(a, c, beta), qtq_eps(Q))


def opnorm_top(B):
    """upper bound over the cell of the operator norm of the TMK matrix B (m, n, nc) through the dilation"""
    m, n, nc = B.shape
    H = tzeros((m + n, m + n, nc))
    H[:m, m:] = B
    H[m:, :m] = TK.einsum('ijp->jip', B)
    return np.maximum(sym_top(H), 0.0)


# ------------------------------------------------------------------ the bulk matrix: constant weights
def _eb():
    E = np.zeros((15, 5, 5))
    for k, (A, B) in enumerate(SYM):
        if A == B: E[k, A, A] = 1.0
        else: E[k, A, B] = E[k, B, A] = 1 / math.sqrt(2)
    return E


EB = _eb()


def _dmat():
    out = []
    for i in range(1, 5):
        M = np.zeros((15, 15))
        for j in range(15):
            for k in range(15):
                A, B = EB[j], EB[k]
                M[j, k] = 4 * np.sum(A[i] * B[0] + A[0] * B[i])
        out.append(M)
    return np.array(out)


DMAT = _dmat()
_BW = {}


def bulk_weights():
    """float weight tensors: Rcal and C_A0 (A = 1..4) as 15 x 15 linear images of the 625 frame components of Riemann
    (geom.sym_ops, lemmaF's), and the first-order 75 x 75 form in (w+, w-, xi_1..3) from (pi_frame (25), |T| omega (20))"""
    if _BW:
        return _BW
    eta = ETAV
    WR = np.zeros((15, 15, 625)); WC = np.zeros((4, 15, 15, 625))
    for r in range(625):
        Rf = np.zeros(625); Rf[r] = 1.0; Rf = Rf.reshape(5, 5, 5, 5)
        Ric = np.einsum('CACB,C->AB', Rf, eta)
        Rme = Rf * eta[None, :, None, None] * eta[None, None, None, :]
        Ric_e = Ric * eta[None, :]
        for k in range(15):
            h = EB[k]
            L = np.einsum('MCND,CD->MN', Rme, h) - 0.5 * (Ric_e @ h + h @ Ric_e.T)
            WR[:, k, r] = np.einsum('jMN,MN->j', EB, L)
            for A in range(1, 5):
                Rc = Rf[:, :, A, 0] * eta[:, None]
                Lc = -(np.einsum('CM,CN->MN', Rc, h) + np.einsum('CN,MC->MN', Rc, h))
                WC[A - 1, :, k, r] = np.einsum('jMN,MN->j', EB, Lc)
    # first-order part: y = Tm w (y = D_0..D_4, w = (w+, w-, xi1, xi2, xi3)); form sum S5_MN <y_M, y_N> + |T| Q(omega)
    Tm = np.zeros((5, 5)); Tm[0, 0] = Tm[0, 1] = Tm[1, 0] = 0.5; Tm[1, 1] = -0.5
    for j in range(2, 5): Tm[j, j] = 1.0
    WF = np.zeros((75, 75, 45))
    I15 = np.eye(15)
    for MN in range(25):
        M_, N_ = divmod(MN, 5)
        # S5 = -1/2 (eta_M eta_N pi_MN - 1/2 tr_eta(pi) eta_MN), tr_eta pi = sum_A eta_A pi_AA
        S = np.zeros((5, 5)); S[M_, N_] += -0.5 * eta[M_] * eta[N_]
        if M_ == N_:
            S += 0.25 * eta[M_] * np.diag(eta)
        Sp = Tm.T @ S @ Tm
        WF[:, :, MN] = np.kron(Sp, I15)
    for i in range(4):
        for M_ in range(5):
            Q = np.zeros((5, 5, 15, 15))
            if M_ == 0:
                Q[0, 0] += 0.5 * DMAT[i]
                for N_ in range(1, 5): Q[N_, N_] += 0.5 * DMAT[i]
            else:
                Q[M_, 0] += -0.5 * DMAT[i]; Q[0, M_] += -0.5 * DMAT[i]
            Qy = Q.transpose(0, 2, 1, 3).reshape(75, 75)
            Tk = np.kron(Tm, I15)
            WF[:, :, 25 + i * 5 + M_] = Tk.T @ Qy @ Tk
    _BW.update(WR=WR, WC=WC, WF=WF)
    return _BW


# ------------------------------------------------------------------ one side of x = 0
def side_quantities(bg, boxes, side, cases, N=4, mmax=MMAX, want=('M', 'B'), timing=None):
    t0 = time.process_time()
    F, Ut, Vt, Xt, rho = jets_rho(bg, boxes, side, N)
    tj = time.process_time()
    C = CH.Chart(F, Ut, Xt, N, side=side)
    V0 = P0(C, rho)
    nc = V0.nc
    Fm, cof, g, nX2 = frame(C, V0)
    out = {}
    sc = C.sc.c[0]; eW = C.eW.c[0]; cval = C.c_.c[0]
    O2 = eW * eW
    nT = sc * eW * 2.0                                   # |T| = 2 sqrt(c) Omega
    iT = nT.recip()
    out['sqcO3'] = (sc * O2 * eW).upper()
    out['T_lo'] = nT.lower()
    # lambda_M = R^2 min(e^{-2(P+Q)}, e^{2P}, e^{2Q}) on the chart's own fields (chart B: reflected)
    Fs = dict(F)
    if side == 'B':
        Fs = {'R': CH.reflect_x(F['R']), 'm': CH.reflect_x(F['n']), 'n': CH.reflect_x(F['m'])}
    xv = (rho * rho) * 2.0 - 1.0
    Rv, mv, nv = Fs['R'].c[0], Fs['m'].c[0], Fs['n'].c[0]
    Pv = ((xv + 1.0) * mv * 2.0 - (1.0 - xv) * nv) * Ball(1 / 3, U / 3)
    Qv = ((1.0 - xv) * nv * 2.0 - (xv + 1.0) * mv) * Ball(1 / 3, U / 3)
    R2 = Rv * Rv
    lamM = np.minimum.reduce([(R2 * ((Pv + Qv) * -2.0).exp()).lower(), (R2 * (Pv * 2.0).exp()).lower(), (R2 * (Qv * 2.0).exp()).lower()])
    out['lamM_lo'] = lamM
    a = upr(1 / np.maximum(out['T_lo'], 1e-300) ** 2); b = upr(1 / np.maximum(lamM, 1e-300))
    out['Krec0'] = upr(np.sqrt(upr(upr(a + 2 * b) + upr(np.sqrt(np.maximum(upr(upr(a * a + 4 * b * b) - a * b * (1 - 4 * U)), 0))))))
    if 'M' in want:
        Wd = __import__('letters').Words(C)
        r2 = C.r2.c[0]
        sM = [(r2 * r2 * nX2[0]).sqrt().recip(), nX2[1].sqrt().recip(), (nX2[2] * (r2 * r2).recip()).sqrt().recip()]
        for m in range(mmax + 1):
            P, names = real_words_frame(Wd, cof, V0, m)
            h2 = tsum(P[:, 1, 1] * P[:, 1, 1], 0).upper()
            out['H_%d' % m] = upr(np.sqrt(np.maximum(h2, 0)))
            cols = family_cols(P, iT, sM)
            for nm in FAM:
                lam = gram_top(cols[nm])
                key = 'M_%d' % m if nm == 'full' else 'M_%d_%s' % (m, nm)
                out[key] = upr(np.sqrt(np.maximum(lam, 0)))
            del P, cols
        del Wd
    tm = time.process_time()
    if 'B' in want:
        bw = bulk_weights()
        Wd = __import__('letters').Words(C)
        piT = to_frame(Wd.get('P', 0, ()), [Fm, Fm], [PF, PF], V0)               # pi(F_M, F_N)
        Rf = to_frame(C.riemann(), [Fm] * 4, [PF] * 4, V0)                        # R(F_A, F_B, F_C, F_D)
        C.christoffel()
        DE0 = V0.dense(C.cov(C.E0))                                              # (nabla_mu E0)^rho, slots (mu, rho)
        lowF = TK.einsum('Aap,abp->Abp', Fm, g)                                  # (F_i)_b real parts
        om = TK.einsum('Mmp,mrp->Mrp', Fm, DE0)
        om = TK.einsum('Mrp,irp->Mip', om, lowF)                                 # omega_i(F_M) = g(D_{F_M} E0, F_i)
        for M_ in range(5):
            for i in range(5):
                s, odd = ipar(PF[M_] + PF[i])
                if odd: om[M_, i] = tzeros((nc,))
                elif s < 0: om[M_, i] = -om[M_, i]
        om = om[:, 1:]                                                           # i = 1..4
        Rflat = Rf.reshape(625, nc)
        Rcal = tein('rp,jkr->jkp', Rflat, bw['WR'])
        CA0 = tein('rp,ajkr->ajkp', Rflat, bw['WC'])
        O2t = O2 * 2.0                                                           # 2 Omega^2
        X45 = tstack([piT[M_, N_] for M_ in range(5) for N_ in range(5)] +
                     [om[M_, i] * nT for i in range(4) for M_ in range(5)], 0)
        FO = tein('xp,abx->abp', X45, bw['WF'])                                  # 75 x 75 first-order form
        half = nT * 0.5
        Ib = np.eye(15)
        # the weights z, zb of each case: functions of (u, v) only (WP-Z, author's ruling 2026-12-12), built on the seed
        # radius R_s(u, v) of lem:tl5-seed, enclosed by seedr (prodbg's seed_tmk/seed_jets); WEIGHTS = 'approx' restores
        # the WP-CPL weights on the approximant's R (x-dependent), kept only as the negative control
        uj = BJ.BJet.var(0, Ut, N); vj = BJ.BJet.var(1, Vt, N)
        if WEIGHTS == 'seed':
            Rj = SR.seed_jets(Ut, Vt, uj, N)[0] * (1.0 + 1e-9)
        elif WEIGHTS == 'approx':
            Rj = Fs['R'] if side == 'B' else F['R']
        else:
            raise ValueError('WEIGHTS must be seed or approx')
        lR = Rj.log()
        for case in cases:
            par = case_par(case)
            k_i, k_o, e_i, e_o, l_v, l_u = par
            zj = (lR * (-e_i) + vj * (-l_v) + 0.5 * l_v + k_i).exp()
            zbj = (lR * (-e_o) + uj * (-l_u) + (-10.0 * l_u) + k_o).exp()
            zv, zbv = zj.c[0], zbj.c[0]
            Zt = CH.Ten('u', (0, 0), {(0,): zbj, (1,): zj, (2,): zbj * C.T.c[(2,)] * C.c_.recip(),
                                      (3,): zbj * C.T.c[(3,)] * C.c_.recip()}, N)
            DZ = C.cov(Zt)
            divZ = None
            for mu in range(5):
                if (mu, mu) in DZ.c:
                    v = V0.comp(DZ, (mu, mu))
                    divZ = v if divZ is None else divZ + v
            if TRACE is not None:
                TRACE.append(dict(side=side, case=case, divZ=divZ, z=zv, zb=zbv, zj=zj, zbj=zbj, Rj=Rj, C=C, V0=V0,
                                  Ut=Ut, Vt=Vt, rho=rho))
            e4 = sc * eW; e3 = eW * sc.recip()
            omZ = [(om[0, i] + om[1, i]) * e4 * zv + (om[0, i] - om[1, i]) * e3 * zbv for i in range(4)]
            B00 = tein('ip,ijk->jkp', tstack(omZ, 0), DMAT) + tein('p,jk->jkp', divZ, Ib)
            Bp0 = (Rcal - CA0[0] * 0.5) * half + tein('p,jk->jkp', zv * sc * eW, Ib)
            Bm0 = (Rcal + CA0[0] * 0.5) * half + tein('p,jk->jkp', zbv * eW * sc.recip(), Ib)
            Bq0 = tstack([CA0[j] * half * -1.0 for j in (1, 2, 3)], 0).reshape(45, 15, nc)
            full = tzeros((90, 90, nc))
            full[:75, :75] = FO
            full[:15, 75:] = Bp0; full[15:30, 75:] = Bm0; full[30:75, 75:] = Bq0
            full[75:, 75:] = B00
            full = full * O2t
            sl = [slice(0, 15), slice(15, 30), slice(30, 75), slice(75, 90)]
            for k in range(4):
                for l in range(k, 4):
                    blk = full[sl[k], sl[l]]
                    if k == l:
                        blk = (blk + TK.einsum('ijp->jip', blk)) * 0.5
                        out['B_%d_%d_%s' % (k, l, case)] = sym_top(blk)
                    else:
                        out['B_%d_%d_%s' % (k, l, case)] = opnorm_top(blk)
            out['Eo_0_%s' % case] = (cval * O2).lower(); out['Eo_2_%s' % case] = out['Eo_0_%s' % case]
            out['Eo_3_%s' % case] = (O2t * zbv).lower()
            out['Ei_1_%s' % case] = O2.lower(); out['Ei_2_%s' % case] = out['Ei_1_%s' % case]
            out['Ei_3_%s' % case] = (O2t * zv).lower()
        del Wd
    if timing is not None:
        timing.update(jets=tj - t0, M=tm - tj, B=time.process_time() - tm)
    return out


_PAR = {}


def case_par(case):
    """the evaluator's weight parameters (k_i, k_o, e_i, e_o, l_v, l_u) of a case '1A', '1S', '2A', '2S'"""
    if case not in _PAR:
        J = json.load(open(os.path.join(HERE, 'ref', 'final3_s%s.json' % case[0])))
        _PAR[case] = [float(x) for x in J[CASEKEY[case[1]]]['par']]
    return _PAR[case]


def cell_quantities(bg, boxes, cases, N=4, mmax=MMAX, want=('M', 'B'), batch=8, timing=None):
    """every quantity on every cell (boxes (n, 3, 2) in (t, sigma, x), none straddling x = 0); dict of (n,) arrays"""
    boxes = np.asarray(boxes, float)
    n = len(boxes)
    sideA = boxes[:, 2, 1] <= 0
    sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    res = {}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        for b0 in range(0, len(sel), batch):
            ids = sel[b0:b0 + batch]
            o = side_quantities(bg, boxes[ids], side, cases, N, mmax, want, timing)
            for k, v in o.items():
                if k not in res:
                    res[k] = np.full(n, np.nan)
                res[k][ids] = v
    return res
