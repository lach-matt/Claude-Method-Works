"""WP-E2 task 2: the vertex bound in cpl (SCOPE-P section 7.3 task 2; WP-CPF's P-F7b carried over to cpl's bulk blocks,
operator norms and family Gram matrices).  Proof: S/wpe2/LEMMA.md (Lemma V and its parts V1-V6, every constant below).

A TMK X of shape (r, n) on a cell stands for the functions X(delta) = sum_(|alpha| <= K) c_alpha delta^alpha + e(delta),
|e| <= rad entrywise, delta in [-1, 1]^3 (tmk.py).  Split X = L + H with L(delta) = c_0 + delta_1 c_1 + delta_2 c_2 +
delta_3 c_3 (tmk.py orders the multi-indices by degree, so c[1:4] is the linear block) and |H(delta)| <= N := sum_(|alpha|
>= 2) |c_alpha| + rad on the whole cube.  Then
  * symmetric X (a diagonal block of 2 Omega^2 (b_kl)):  lambda_max X(delta) <= max_s lambda_max L(s) + rho(N)        (V3)
  * any X (an off-diagonal block, a family map):         ||X(delta)||_2  <= max_s ||L(s)||_2 + ||N||_2              (V4)
s over the eight vertices {-1, 1}^3 (convexity, V1), Weyl / the triangle inequality for H, and ||H|| <= ||N|| for |H| <= N
(V2).  Every vertex value is bounded outward: the vertex matrix is formed in floats with |L(s) - fl| <= 8U S1 (V5), its
largest eigenvalue (or that of its Gram matrix) is bounded by lam_up (V6: the float eigenvectors of the vertex matrix
itself, the residual of Q^T V Q bounded by E1, the 2 x 2 compression and Gershgorin, then 1/(1 - |Q^T Q - I|)), and
rho(N) = lambda_max(N) by the same lam_up (V2).  Rounding: tmk.py's E1/E2 and the grid fact R3 (LEMMA.md).

install() replaces cpl.sym_top, cpl.opnorm_top and cpl.gram_top by MODE:
  'min'    (default) min(cpl's own bound, the vertex bound): both hold at every point, so the minimum does;
  'vertex' the vertex bound alone (cheaper; used where it is known to win);
  'std'    cpl's own bound (the frozen a0a5a88b behaviour).
REC, when a list, receives one record per call (kind, shape, std, vertex) for measurement.
Negative controls (selftest only): NEG in {'no_hi', 'no_rad', 'centre', 'no_round'} breaks one ingredient."""
import sys, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CPL0 = os.path.join(HERE, 'cpl0')
for _p in (os.path.join(CPL0, 'eng'), CPL0):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import cpl
import tmk as TK
from tmk import TMK
from ball import U, ETA

MODE = os.environ.get('WPE2_VMODE', 'min')
REC = None
NEG = None                                    # selftest only: one ingredient dropped (must then fail)
SIGNS = np.array(list(itertools.product((-1.0, 1.0), repeat=3)))      # the 8 vertices (8, 3)
upr = cpl.upr


def rup(r, m):
    return TK.rup(r, m)


def _T(X):
    return np.swapaxes(X, -1, -2)


# ------------------------------------------------------------------ V6: eigenvalue bound of a float symmetric matrix
def eps_up(Q):
    """an upper bound of ||Q^T Q - I||_2 per matrix (Q (P, n, n) floats); +inf where a diagonal of fl(Q^T Q) is outside
    [1/2, 2] (then the subtraction of 1 need not be exact and the bound would exceed 1/2 anyway)"""
    P, n, _ = Q.shape
    G = _T(Q) @ Q
    dg = np.diagonal(G, axis1=1, axis2=2)
    Eh = G - np.eye(n)[None]                                       # exact: Sterbenz on the diagonal, -0 elsewhere
    aQ = np.abs(Q)
    F = _T(aQ) @ aQ
    e1 = upr(np.sqrt(rup((Eh * Eh).sum(axis=(1, 2)), n * n + 2)))
    g = 2.0 * n * U * F
    e2 = upr(np.sqrt(rup((g * g).sum(axis=(1, 2)), n * n + 2 * n + 8)))
    eps = upr(e1 + e2)
    ok = np.all((dg >= 0.5) & (dg <= 2.0), axis=1) & np.isfinite(eps)
    return np.where(ok, eps, np.inf)


def unscale_up(lam, eps):
    """lambda_max(V) from lam >= lambda_max(Q^T V Q) and eps >= ||Q^T Q - I||_2 (V6 (d)): lam (1 + 2 eps) rounded up for
    lam >= 0, -(|lam| (1 - eps)) rounded toward zero for lam < 0; +inf unless eps < 1/2"""
    lam = np.asarray(lam, float); eps = np.asarray(eps, float)
    with np.errstate(invalid='ignore', over='ignore'):
        pos = rup(np.abs(lam) * (1.0 + 2.0 * eps), 3)
        neg = -((np.abs(lam) * (1.0 - eps)) * (1.0 - 4.0 * U)) + ETA
        out = np.where(lam >= 0, pos, neg)
    if NEG == 'no_round':
        out = lam
    return np.where((eps < 0.5) & np.isfinite(out), out, np.inf)


def lam_up(Vh, E):
    """an upper bound of lambda_max(V) for every symmetric V with |V - Vh| <= E entrywise (Vh (P, n, n) exactly
    symmetric floats, E (P, n, n) >= 0); +inf where an input is not finite (V6)"""
    Vh = np.asarray(Vh, float); E = np.broadcast_to(np.asarray(E, float), Vh.shape)
    P, n, _ = Vh.shape
    fin = np.isfinite(Vh).all(axis=(1, 2)) & np.isfinite(E).all(axis=(1, 2))
    if not fin.all():
        Vh = np.where(fin[:, None, None], Vh, 0.0); E = np.where(fin[:, None, None], E, 0.0)
    if NEG == 'no_round':
        out = np.linalg.eigvalsh(Vh)[:, -1]
        return np.where(fin, out, np.inf)
    if n == 1:
        out = upr(Vh[:, 0, 0] + E[:, 0, 0])
        return np.where(fin, out, np.inf)
    w, Q = np.linalg.eigh(Vh)
    Q = np.ascontiguousarray(Q[:, :, ::-1])                       # q_1 the top eigenvector
    Y = Vh @ Q
    Mh = _T(Q) @ Y                                                # fl(Q^T fl(Vh Q))
    aQ = np.abs(Q); aQt = _T(aQ)
    Err = rup(2.0 * n * U * (aQt @ np.abs(Y) + aQt @ (np.abs(Vh) @ aQ)) + aQt @ E @ aQ, 4 * n + 8)
    Ab = rup(np.abs(Mh) + Err, 1)                                 # |(Q^T V Q)_jk| <= Ab
    dM = np.diagonal(Mh, axis1=1, axis2=2); dE = np.diagonal(Err, axis1=1, axis2=2)
    a = upr(dM[:, 0] + dE[:, 0])
    beta = upr(np.sqrt(rup((Ab[:, 0, 1:] ** 2).sum(axis=1), n + 4)))
    off = Ab[:, 1:, 1:].copy()
    idx = np.arange(n - 1)
    off[:, idx, idx] = 0.0
    dj = rup(dE[:, 1:] + off.sum(axis=2), n + 2)
    c = upr(dM[:, 1:] + dj).max(axis=1)
    out = unscale_up(cpl.top2(a, c, beta), eps_up(Q))
    return np.where(fin, out, np.inf)


# ------------------------------------------------------------------ V2: Perron root of a nonnegative symmetric matrix
def perron_up(N):
    """an upper bound of rho(N) = ||N||_2 for nonnegative symmetric N (P, n, n).  rho(N) is the largest eigenvalue of
    N (Perron-Frobenius; N symmetric), so lam_up(N, 0) bounds it (V6), cluster-aware and exact up to rounding even
    where N is reducible; the row-sum bound (Collatz-Wielandt with x = 1) is taken as well and the smaller kept"""
    N = np.asarray(N, float)
    P, n, _ = N.shape
    fin = np.isfinite(N).all(axis=(1, 2))
    N = np.where(fin[:, None, None], N, 0.0)
    rs = rup(N.sum(axis=2), n + 1).max(axis=1)
    if NEG == 'no_round' or n == 1:
        out = rs if n == 1 else np.linalg.eigvalsh(N)[:, -1]
    else:
        out = np.minimum(rs, lam_up(N, np.zeros_like(N)))
    return np.where(fin, out, np.inf)


# ------------------------------------------------------------------ the split X = L + H (V5)
def _parts(X, symmetric):
    """(finite mask (nc,), c (KC, r, n, nc), S1-based vertex error E (r, n, nc), majorant N (r, n, nc)) of a TMK X
    (r, n, nc).  symmetric: the represented functions are symmetric; inexactly symmetric coefficients are averaged and
    the averaging error goes into N"""
    f = TK._ft(TK.K)
    assert TK.K >= 1 and f.DST[1] == 1 and f.DST[2] == 4, 'tmk.py basis: c[0] constant, c[1:4] linear'
    c = np.asarray(X.c, float)
    rad = np.broadcast_to(np.asarray(X.rad, float), c.shape[1:])
    fin = np.isfinite(c).all(axis=(0, 1, 2)) & np.isfinite(rad).all(axis=(0, 1))
    if not fin.all():
        c = np.where(fin, c, 0.0); rad = np.where(fin, rad, 0.0)
    extra = 0.0
    if symmetric:
        cT = c.transpose(0, 2, 1, 3)
        if not (np.array_equal(c, cT) and np.array_equal(rad, rad.transpose(1, 0, 2))):
            c = 0.5 * (c + cT)                                    # exactly symmetric floats
            extra = rup((2.0 * U * np.abs(c) + ETA).sum(axis=0), f.KC + 2)
            rad = np.maximum(rad, rad.transpose(1, 0, 2))
    S1 = np.abs(c[0]) + np.abs(c[1]) + np.abs(c[2]) + np.abs(c[3])
    E = rup(8.0 * U * S1, 4)                                       # |L(s) - fl(L(s))| <= gamma_4 S1 (E1)
    hi = np.abs(c[4:]).sum(axis=0) if c.shape[0] > 4 else np.zeros(c.shape[1:])
    if NEG == 'no_hi':
        hi = np.zeros_like(hi)
    radu = np.zeros_like(rad) if NEG == 'no_rad' else rad
    N = rup(hi + radu + extra, f.KC + 4)
    if NEG == 'no_round':
        E = np.zeros_like(E)
    return fin, c, E, N


def _vertices(c):
    """the eight float vertex matrices fl(fl(fl(c0 + s1 c1) + s2 c2) + s3 c3): (nc, 8, r, n)"""
    c0, c1, c2, c3 = (np.moveaxis(c[q], -1, 0) for q in range(4))            # (nc, r, n)
    if NEG == 'centre':
        return np.repeat(c0[:, None], 8, axis=1)
    out = np.empty((c0.shape[0], 8) + c0.shape[1:])
    for i, (s1, s2, s3) in enumerate(SIGNS):
        out[:, i] = c0 + s1 * c1 + s2 * c2 + s3 * c3
    return out


def sym_vertex(A):
    """V3: an upper bound over the cell of lambda_max of the symmetric functions in the TMK A (n, n, nc)"""
    n = A.shape[0]
    fin, c, E, N = _parts(A, True)
    nc = c.shape[-1]
    V = _vertices(c).reshape(nc * 8, n, n)
    Ev = np.repeat(np.moveaxis(E, -1, 0)[:, None], 8, axis=1).reshape(nc * 8, n, n)
    lv = lam_up(V, Ev).reshape(nc, 8).max(axis=1)
    Ns = np.moveaxis(np.maximum(N, N.transpose(1, 0, 2)), -1, 0)
    pr = perron_up(Ns)
    out = upr(lv + pr)
    return np.where(fin & np.isfinite(out), out, np.inf)


def norm_vertex(M):
    """V4: an upper bound over the cell of ||M(delta)||_2 for the TMK M (r, n, nc), through the n x n Gram matrices of
    the vertex matrices"""
    r, n = M.shape[0], M.shape[1]
    fin, c, E, N = _parts(M, False)
    nc = c.shape[-1]
    V = _vertices(c)                                                          # (nc, 8, r, n)
    Ev = np.moveaxis(E, -1, 0)[:, None]                                       # (nc, 1, r, n)
    G = np.einsum('psri,psrj->psij', V, V)
    iu = np.triu_indices(n, 1)
    G[..., iu[1], iu[0]] = G[..., iu[0], iu[1]]                               # mirror: exactly symmetric
    aV = np.abs(V)
    EtV = np.einsum('psri,psrj->psij', np.broadcast_to(Ev, V.shape), aV)
    EG = rup(2.0 * r * U * np.einsum('psri,psrj->psij', aV, aV) + EtV + _T(EtV)
             + np.einsum('psri,psrj->psij', np.broadcast_to(Ev, V.shape), np.broadcast_to(Ev, V.shape)), 2 * r + 6)
    lv = lam_up(G.reshape(nc * 8, n, n), EG.reshape(nc * 8, n, n)).reshape(nc, 8).max(axis=1)
    Nm = np.moveaxis(N, -1, 0)                                                # (nc, r, n)
    NN = rup(np.einsum('pri,prj->pij', Nm, Nm), r + 2)
    NN = np.maximum(NN, _T(NN))
    pr = perron_up(NN)
    out = upr(upr(np.sqrt(np.maximum(lv, 0.0))) + upr(np.sqrt(pr)))
    return np.where(fin & np.isfinite(out), out, np.inf)


def opnorm_vertex(B):
    """the operator norm of the TMK B (m, n, nc): Gram on the smaller side (||B|| = ||B^T||, the transpose exact)"""
    m, n = B.shape[0], B.shape[1]
    if m < n:
        B = TK.einsum('ijp->jip', B)
    return norm_vertex(B)


def gram_vertex(M):
    """lambda_max(M^T M) over the cell, M a TMK (nK, n, nc): the square of norm_vertex, rounded up"""
    b = norm_vertex(M)
    return np.where(np.isfinite(b), rup(b * b, 1), np.inf)


# ------------------------------------------------------------------ cpl's own bounds (frozen a0a5a88b), kept for 'min'
_std_sym = cpl.sym_top
_std_gram = cpl.gram_top


def _std_opnorm(B):
    """cpl.opnorm_top verbatim, bound to cpl's own sym_top (not the patched one)"""
    m, n, nc = B.shape
    H = cpl.tzeros((m + n, m + n, nc))
    H[:m, m:] = B
    H[m:, :m] = TK.einsum('ijp->jip', B)
    return np.maximum(_std_sym(H), 0.0)


def _pick(kind, X, std, vtx):
    if MODE == 'std':
        return std(X)
    if MODE == 'vertex':
        v = vtx(X)
        if REC is not None:
            REC.append(dict(kind=kind, shape=tuple(X.shape[:2]), std=None, vtx=np.array(v)))
        return v
    s = std(X); v = vtx(X)
    if REC is not None:
        REC.append(dict(kind=kind, shape=tuple(X.shape[:2]), std=np.array(s), vtx=np.array(v)))
    return np.minimum(s, v)


def sym_top(A):
    return _pick('sym', A, _std_sym, sym_vertex)


def opnorm_top(B):
    return _pick('op', B, _std_opnorm, opnorm_vertex)


def gram_top(M):
    return _pick('gram', M, _std_gram, gram_vertex)


def install(mode=None):
    """route cpl's three bounds through this module (side_quantities looks them up in cpl's namespace at call time)"""
    global MODE
    if mode is not None:
        MODE = mode
    cpl.sym_top = sym_top
    cpl.opnorm_top = opnorm_top
    cpl.gram_top = gram_top
    return MODE


def uninstall():
    cpl.sym_top = _std_sym
    cpl.gram_top = _std_gram
    cpl.opnorm_top = _ORIG_OPNORM


_ORIG_OPNORM = cpl.opnorm_top
