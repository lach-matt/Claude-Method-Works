"""PORT-B copy of tier2g.py (8fe6b2cd) with one added output, dK2 = d_K^2 := sum_(a<b) |D K_ab|^2 (87:11055), the
exact sum over the six rotations: |DK12|^2 + |DK34|^2 + (1/4) sum_s |D Z_s|^2 (the four mixed ones, as in sumDZ2 without
|DT|^2); (upper, lower).  Nothing else is changed.

RIG-S3-A2, item 1: frak z (87:5226) with the four mixed rotations K13, K14, K23, K24 bounded through the Gram matrix of
the complex fields Z_s instead of the triangle inequality of tier2.py (builder A).  Same interface as tier2.cell_bounds
(name -> (upper, lower) arrays), so entry_p0 / cs use it unchanged; tier2.py is not edited.

The bound (validity, against the chapter's definition).  def:tl5-hf-fields (87:3977-3980): K_ab := X_a d_(X_b) - X_b d_(X_a),
Gamma = {T, K12, K34, K13, K14, K23, K24}; frak z := max_(Z in Gamma) (|Z|^2 + 4|D Z|^2)^(1/2) at each point of D-bar (87:5226),
|.| the k-norm (def:tl5-hf-frame 87:3680), a Hermitian form on complexified tensors.  In RIG-LIE's chart (che.py) the
complex fields Z_s, s = (s1, s2) in {+-1}^2, have mode e^(i s.phi), and (checked by hand: each mode part of K13 written
in z1 = z, z2 = r2 e^(i phi2) is (1/2) Z_s)
    K13 = (1/4) sum_s Z_s,  and K14, K23, K24 are K13 rotated by phi = (0, pi/2), (pi/2, 0), (pi/2, pi/2)
(sign patterns s2, s1, -s1 s2 = che.CRE).  So every mixed rotation at every point of the T^2-orbit of (u, v, x) is
K = sum_s w_s Z_s with |w_s| = 1/4 constant, and D K = sum_s w_s D Z_s.  With M_st := <Z_s, Z_t> + 4 <D Z_s, D Z_t>
(a Hermitian positive semidefinite 4 x 4 matrix), |K|^2 + 4|D K|^2 = w^T M conj(w) <= lambda_max(M) sum_s |w_s|^2
= lambda_max(M)/4.  M = D M0 D^* with D = diag(e^(i s.phi)) unitary and M0 its value at phi = 0, so lambda_max(M) =
lambda_max(M0): one bound for all four fields and the whole orbit.  M0_st = rho^|q| F_st with F_st the real function
che stores and q = s1 - t1 in {0, +-2} the charge of the product (rho^2 = (1+x)/2), a real symmetric matrix.
Likewise max |D K| <= (lambda_max(H0)/4)^(1/2), H0_st := <D Z_s, D Z_t>.  And exactly (the four sign patterns are
orthogonal): sum over the four mixed K of |D K|^2 = (1/4) sum_s |D Z_s|^2, likewise |K|^2; with K12, K34 this gives
sum over the six rotations of |K_ab|^2 = tr_(gamma0) gamma-hat = R^2 (e^(-2(P+Q)) + e^(2P) + e^(2Q)) (lem:tl5-hf-fields (a),
Sigma K_ab (x) K_ab = gamma0^-1), checked in val_g.py.
lambda_max(M0) is enclosed per cell: M0's entries are TMK jets (order 0) whose ranges give an interval matrix; mu is
proved >= lambda_max of every symmetric matrix in it by Weyl's inequality about the float midpoint (row sums of the
radii) with lambda_max of the midpoint certified by an outward-rounded interval Cholesky of nu I - mid (lam_max_upper).  Where that fails the
Gershgorin bound is used; the result is min(triangle bound of tier2, Gram bound), both valid upper bounds.
Lower bound: frak z >= its value at the 16 orbit points phi in {0, pi/4, pi/2, 3pi/4}^2 for K13, where every
cos((s - t).phi) is exactly 0 or +-1: (1/16) sum_st cos((s-t).phi) M0_st, outward rounded; and >= the T, K12, K34 terms.

Returned names: NAMES2 of tier2 (zfr now the Gram form; DZmax tightened likewise) plus
  zfr_tri (tier2's triangle upper), zfrK (upper of the mixed-rotation part alone, (lambda_max(M0)/4)^(1/2)),
  zfrK_lo (its lower from the 16 orbit points), DZK (upper of max |D K| over the mixed ones), lamM0_ok (fraction certified),
  sumDZ2 (exact sum over Gamma of |D Z|^2: |DT|^2 + |DK12|^2 + |DK34|^2 + (1/4) sum_s |D Z_s|^2; (upper, lower)),
  sumK2 (sum over the six rotations of |K_ab|^2; (upper, lower)), K2max (upper of max over the six of |K_ab|^2)."""
import numpy as np
import cells3 as C3, che as CH, ball as BL, tier2 as T2
from ball import U, ETA

NAMES2 = T2.NAMES2
NAMESG = NAMES2 + ('zfr_tri', 'zfrK', 'zfrK_lo', 'DZK', 'lamM0_ok', 'sumDZ2', 'sumK2', 'K2max', 'dK2')
SGN = CH.SGN


def inner(C, A, B):
    """<A, B> = sum_(IJ) A_I conj(B)_J k^(IJ) for single-mode tensors A, B of one type (che's representation): returns
    (F, q), an order-0 BJet F and the charge q of the product (value z^q F, q >= 0; zb^(-q) F, q < 0)"""
    ku, kd = C.kmetric()
    assert A.sl == B.sl
    cur = {}
    for I, F in B.c.items():
        J = tuple(CH.SW[i] for i in I)
        sgn = -1.0 if (sum(1 for j in J if j == 4) % 2) else 1.0
        cur[J] = (CH.smul(CH.tr(F, 0), sgn), -B.q(I))
    for s_ in range(len(A.sl)):
        P = ku if A.sl[s_] == 'd' else kd
        nxt = {}
        for J, (Fb, qb) in cur.items():
            nu = J[s_]
            for mu in range(5):
                Fp = P.c.get((mu, nu))
                if Fp is None: continue
                qp = P.q((mu, nu))
                K2 = J[:s_] + (mu,) + J[s_ + 1:]
                t = C.tmul(Fp, qp, Fb, qb)
                if K2 in nxt:
                    assert nxt[K2][1] == qp + qb
                    nxt[K2] = (CH.add(nxt[K2][0], t), nxt[K2][1])
                else:
                    nxt[K2] = (t, qp + qb)
        cur = nxt
    S = None; qS = None
    for I, F in A.c.items():
        b = cur.get(I)
        if b is None: continue
        q = A.q(I) + b[1]
        assert qS is None or q == qS, ('charge', q, qS)
        S = CH.add(S, C.tmul(CH.tr(F, 0), A.q(I), b[0], b[1])); qS = q
    return S, qS


def gram0(C, fs):
    """the phi = 0 values M0_st = rho^|q| F_st of <f_s, f_t> as order-0 BJets, s <= t"""
    out = {}
    for i in range(len(fs)):
        for j in range(i, len(fs)):
            F, q = inner(C, fs[i], fs[j])
            assert q in (0, 2, -2), q
            if q:
                F = CH.mul(F, C.Xpow(1, 0))                      # rho^2 = (1 + x)/2
            out[(i, j)] = F
    return out


def _rng(F):
    c = F.c[0]
    return np.asarray(c.lower(), float).ravel(), np.asarray(c.upper(), float).ravel()


def lam_max_upper(lo, hi):
    """lo, hi: (n, m, m) entrywise bounds of symmetric matrices (only i <= j used).  Returns (mu, ok): mu >= lambda_max of
    every symmetric matrix in the box.  Weyl: M = mid + E with mid the float midpoint and |E_ij| <= rad_ij (rounded up),
    so lambda_max(M) <= lambda_max(mid) + ||E||_2 <= lambda_max(mid) + max_i sum_j rad_ij (E symmetric); lambda_max(mid)
    < nu is proved by an outward-rounded interval Cholesky of the point matrix nu I - mid with every pivot's lower end > 0.
    ok where that certificate held; else the Gershgorin bound of the box (always valid).  [v2: v1 ran the interval
    Cholesky on mu I - [lo, hi] itself, valid but failing on 12-38 % of small cells through the dependency problem,
    which then fell back to Gershgorin; v1 is kept as tier2g_v1.py.]"""
    n, m, _ = lo.shape
    lo = np.where(np.triu(np.ones((m, m), bool)), lo, np.swapaxes(lo, 1, 2))
    hi = np.where(np.triu(np.ones((m, m), bool)), hi, np.swapaxes(hi, 1, 2))
    mid = 0.5 * (lo + hi)
    rad = np.maximum(hi - mid, mid - lo) * (1 + 2 * U) + ETA
    r = rad.sum(axis=2).max(axis=1) * (1 + 2 * m * U) + ETA
    ab = np.maximum(np.abs(lo), np.abs(hi))
    gersh = np.max(np.diagonal(hi, axis1=1, axis2=2) + ab.sum(axis=2) - np.diagonal(ab, axis1=1, axis2=2), axis=1)
    gersh = gersh * (1 + 4 * m * U) + ETA
    ev = np.linalg.eigvalsh(mid)[:, -1]
    scale = np.max(np.abs(mid), axis=(1, 2))
    best = gersh.copy(); ok = np.zeros(n, bool)
    for fac in (1e-13, 1e-10, 1e-7, 1e-4):
        nu = ev + fac * scale + ETA
        good = _chol_pd(nu, mid, mid)
        mu = nu + r; mu = mu + 2 * U * np.abs(mu) + ETA
        upd = good & (mu < best)
        best[upd] = mu[upd]; ok |= good
        if ok.all(): break
    return best, ok


def _chol_pd(mu, lo, hi):
    """True where the outward-rounded interval Cholesky of mu I - [lo, hi] has every pivot's lower end > 0"""
    n, m, _ = lo.shape
    A = [[None] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1):
            a = BL.from_interval(-hi[:, i, j], -lo[:, i, j])
            if i == j:
                a = a + BL.Ball(mu, np.zeros(n))
            A[i][j] = a
    L = [[None] * m for _ in range(m)]
    good = np.ones(n, bool)
    for j in range(m):
        s = A[j][j]
        for k in range(j):
            s = s - L[j][k] * L[j][k]
        slo = np.asarray(s.lower(), float)
        good &= slo > 0
        s = BL.from_interval(np.where(good, np.maximum(slo, 1e-300), 1.0), np.where(good, np.asarray(s.upper(), float), 1.0))
        L[j][j] = s.sqrt()
        for i in range(j + 1, m):
            t = A[i][j]
            for k in range(j):
                t = t - L[i][k] * L[j][k]
            L[i][j] = t / L[j][j]
    return good


# the 16 orbit points phi in {0, pi/4, pi/2, 3pi/4}^2: cos((s - t).phi) in {0, +-1} exactly
def _orbit_coeffs():
    out = []
    for a in range(4):
        for b in range(4):
            c = np.zeros((4, 4))
            for i, s in enumerate(SGN):
                for j, t in enumerate(SGN):
                    k = ((s[0] - t[0]) * a + (s[1] - t[1]) * b) % 8          # angle in units of pi/4
                    c[i, j] = {0: 1.0, 2: 0.0, 4: -1.0, 6: 0.0}[k]
            out.append(c)
    return out


ORBIT = _orbit_coeffs()


def side_bounds(C):
    out = {}
    dv = T2._vec(C, {1: 1.0}); du = T2._vec(C, {0: 1.0})
    Ddv = C.cov(dv); Ddu = C.cov(du)
    dgk = CH.Ten('u', (0, 0), {(0,): CH.const_like(C.c_, -T2.KAPD, C.N), (1,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    Ddgk = C.cov(dgk)
    nu_up, nu_lo = T2._n(C, Ddu, True)
    a_up, a_lo = T2._n(C, Ddgk, True)
    out['Ddg'] = (a_up + T2.KAP_ERR * nu_up * (1 + U), np.maximum(a_lo - T2.KAP_ERR * nu_up * (1 + U), 0.0))
    nv_up = T2._n(C, Ddv)
    out['Ddg_prog'] = (nv_up + (T2.KAPD + T2.KAP_ERR) * nu_up * (1 + 2 * U), np.zeros_like(nv_up))
    T = C.T
    out['nT'] = T2._n(C, T, True)
    DT = C.cov(T)
    out['DT'] = T2._n(C, DT, True)
    zf2 = out['nT'][0] ** 2 + 4 * out['DT'][0] ** 2
    zl2 = out['nT'][1] ** 2 + 4 * out['DT'][1] ** 2
    dz = out['DT'][0]
    sD_up = out['DT'][0] ** 2; sD_lo = out['DT'][1] ** 2
    K12 = CH.Ten('u', (0, 0), {(2,): CH.const_like(C.c_, -1.0, C.N), (3,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    K34 = CH.Ten('u', (0, 0), {(4,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    sK_up = 0.0; sK_lo = 0.0; K2max = 0.0; dK_up = 0.0; dK_lo = 0.0
    for K in (K12, K34):
        nk, nkl = T2._n(C, K, True); dk, dkl = T2._n(C, C.cov(K), True)
        zf2 = np.maximum(zf2, nk ** 2 + 4 * dk ** 2); dz = np.maximum(dz, dk)
        zl2 = np.maximum(zl2, nkl ** 2 + 4 * dkl ** 2)
        sD_up = sD_up + dk ** 2; sD_lo = sD_lo + dkl ** 2; dK_up = dK_up + dk ** 2; dK_lo = dK_lo + dkl ** 2
        sK_up = sK_up + nk ** 2; sK_lo = sK_lo + nkl ** 2; K2max = np.maximum(K2max, nk ** 2)
    out['zfr3'] = (np.sqrt(zf2 * (1 + 4 * U)) * (1 + 2 * U) + ETA, np.zeros_like(zf2))
    Zs = [C.field_Z(s1, s2) for (s1, s2) in SGN]
    DZs = [C.cov(Z) for Z in Zs]
    # triangle bound (tier2), for the record and as a fallback
    sZ = 0.0; sDZ = 0.0
    for Z, DZ in zip(Zs, DZs):
        sZ = sZ + T2._n(C, Z); sDZ = sDZ + T2._n(C, DZ)
    kz = 0.25 * sZ * (1 + 4 * U); kdz = 0.25 * sDZ * (1 + 4 * U)
    zf2_tri = np.maximum(zf2, kz ** 2 + 4 * kdz ** 2)
    # Gram matrices at phi = 0
    G = gram0(C, Zs); H = gram0(C, DZs)
    n = np.size(out['nT'][0])
    Mlo = np.zeros((n, 4, 4)); Mhi = np.zeros((n, 4, 4)); Hlo = np.zeros((n, 4, 4)); Hhi = np.zeros((n, 4, 4))
    Glo = np.zeros((n, 4, 4)); Ghi = np.zeros((n, 4, 4))
    for (i, j), Fg in G.items():
        Fh = H[(i, j)]
        Fm = CH.add(Fg, CH.smul(Fh, 4.0))
        Mlo[:, i, j], Mhi[:, i, j] = _rng(Fm); Hlo[:, i, j], Hhi[:, i, j] = _rng(Fh); Glo[:, i, j], Ghi[:, i, j] = _rng(Fg)
    for X in (Mlo, Mhi, Hlo, Hhi, Glo, Ghi):
        iu = np.triu_indices(4, 1)
        X[:, iu[1], iu[0]] = X[:, iu[0], iu[1]]
    lamM, okM = lam_max_upper(Mlo, Mhi)
    lamH, okH = lam_max_upper(Hlo, Hhi)
    zK2 = np.maximum(lamM, 0.0) * 0.25 * (1 + 2 * U) + ETA                # (|K|^2 + 4|D K|^2) <= lambda_max(M0)/4
    dK = np.sqrt(np.maximum(lamH, 0.0) * 0.25 * (1 + 2 * U)) * (1 + 2 * U) + ETA
    zf2_g = np.maximum(zf2, np.minimum(zK2, kz ** 2 + 4 * kdz ** 2))
    out['zfr_tri'] = (np.sqrt(zf2_tri * (1 + 4 * U)) * (1 + 2 * U) + ETA, np.zeros_like(zf2))
    # lower bound from the 16 orbit points of K13 (exact coefficients 0, +-1; sum of 16 terms, outward rounded)
    kl = np.full(n, -np.inf)
    for c in ORBIT:
        v = np.zeros(n)
        for i in range(4):
            for j in range(4):
                if c[i, j] > 0: v = v + Mlo[:, i, j]
                elif c[i, j] < 0: v = v - Mhi[:, i, j]
        v = v / 16.0
        v = v - (16 * U) * np.sum(np.maximum(np.abs(Mlo), np.abs(Mhi)), axis=(1, 2)) / 16.0 - ETA
        kl = np.maximum(kl, v)
    kl = np.maximum(kl, 0.0)
    zl2 = np.maximum(zl2, kl)
    out['zfr'] = (np.sqrt(zf2_g * (1 + 4 * U)) * (1 + 2 * U) + ETA,
                  np.maximum(np.sqrt(zl2 * (1 - 4 * U)) * (1 - 2 * U) - ETA, 0.0))
    out['zfrK'] = (np.sqrt(zK2 * (1 + 4 * U)) * (1 + 2 * U) + ETA, np.zeros(n))
    out['zfrK_lo'] = (np.sqrt(kl * (1 - 4 * U)) * (1 - 2 * U), np.zeros(n))
    out['DZK'] = (np.minimum(dK, kdz), np.zeros(n))
    out['DZmax'] = (np.maximum(dz, np.minimum(dK, kdz)), np.zeros(n))
    out['lamM0_ok'] = (okM.astype(float), okH.astype(float))
    # exact sums: (1/4) sum_s |D Z_s|^2 and (1/4) sum_s |Z_s|^2 (the traces of H0 and G0)
    trH_lo = sum(Hlo[:, i, i] for i in range(4)); trH_hi = sum(Hhi[:, i, i] for i in range(4))
    trG_lo = sum(Glo[:, i, i] for i in range(4)); trG_hi = sum(Ghi[:, i, i] for i in range(4))
    out['sumDZ2'] = ((sD_up + 0.25 * trH_hi) * (1 + 8 * U) + ETA, np.maximum((sD_lo + 0.25 * trH_lo) * (1 - 8 * U) - ETA, 0.0))
    out['sumK2'] = ((sK_up + 0.25 * trG_hi) * (1 + 8 * U) + ETA, np.maximum((sK_lo + 0.25 * np.maximum(trG_lo, 0)) * (1 - 8 * U) - ETA, 0.0))
    out['dK2'] = ((dK_up + 0.25 * trH_hi) * (1 + 8 * U) + ETA, np.maximum((dK_lo + 0.25 * np.maximum(trH_lo, 0)) * (1 - 8 * U) - ETA, 0.0))
    lamG, _ = lam_max_upper(Glo, Ghi)
    out['K2max'] = (np.maximum(K2max, 0.25 * lamG * (1 + 2 * U)) + ETA, np.zeros(n))
    return out


def cell_bounds(bg, boxes, N=1, F=None, names=NAMES2):
    """boxes (n, 3, 2) in (t, sigma, x), none straddling x = 0; returns name -> (upper, lower) arrays (n,)"""
    n = len(boxes)
    if F is None:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, N)
    else:
        F, (Ut, Vt, Xt) = F
    sideA = boxes[:, 2, 1] <= 0; sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    res = {k: (np.zeros(n), np.zeros(n)) for k in names}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], N, side=side)
        ob = side_bounds(C)
        for k in names:
            res[k][0][sel] = np.ravel(ob[k][0]); res[k][1][sel] = np.ravel(ob[k][1])
    return res


def cell_bounds_all(bg, boxes, N=1, F=None):
    return cell_bounds(bg, boxes, N, F, names=NAMESG)
