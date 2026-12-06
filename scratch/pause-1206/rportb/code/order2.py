"""RIG-S3-A2, item 2: the order-2 letter-free quantities of chapter 87 enclosed on cells (order-2 TMK jets, che.py's
axis-regular chart), in the style of tier2g.py (name -> (upper, lower) arrays per cell; lower <= the quantity at every
point of the cell <= upper).

Definitions (chapter 87 at 934494d2 = HEAD's text):
  * max_Z |D^2 Z| over Gamma = {T, K12, K34, K13, K14, K23, K24} (lem:tl5-hf-linfty 87:4487, lem:tl5-hfv-rec 87:6366-6367:
    z_2 := 2 max_Z |D^2 Z|); the four mixed rotations through the Gram matrix of D^2 Z_s as in tier2g.py (K = sum_s w_s
    Z_s, |w_s| = 1/4, so |D^2 K|^2 <= lambda_max(<D^2 Z_s, D^2 Z_t>)/4, attained at the 16 orbit points);
  * z_1' := 3 (sum_Gamma |D Z|^2)^(1/2), z_2' := 2 (sum_Gamma |D^2 Z|^2)^(1/2), z' := (z_1'^2 + z_2'^2)^(1/2)
    (87:6821), the sums exact: sum over the four mixed K of |D^k K|^2 = (1/4) sum_s |D^k Z_s|^2 (the four sign patterns
    of che.CRE are orthogonal);
  * ||Rcal|| and ||C_(.1)||: the operator norms on S_p (symmetric 2-tensors, the k inner product) of
    Rcal h = Riem.h - (Ric o h + h o Ric)/2 (lem:tl5-wg-linear (b) 87:2070) and of Psi -> (C_(M1) Psi)_(M=0..4),
    (C_ab h)_mn = -R^r_mab h_rn - R^r_nab h_mr (def:tl5-hf-operators 87:3715-3718), as in lem:tl5-hf-recovery 87:4218;
    r_0 := (8/3)||Rcal|| + sqrt(2)||C_(.1)|| (87:4485) and r_sharp := 2||Rcal|| + ||C_(.1)|| (87:6584);
  * |D T| (the program's ZT is its supremum, levelJ.py:718) and max_Z |D Z| (the program's DZ1, levelJ.py:18) come from
    tier2g.py at the same cells (order-1 parts of the same jets).

The frame.  The norms are T^2-invariant, so they are formed at phi = 0, where z = zb = rho = ((1+x)/2)^(1/2) and a stored
component z^q F_I (che's convention) has the value rho^|q| F_I.  A k-orthonormal real frame there, in che's basis
(d_u, d_v, d_z, d_zb, e_f = i d_phi2): E0, E1 of che (components u, v, and rho e0z on d_z + d_zb), f1 = (d_z + d_zb)/n1
(= d_X1), f2 = i (d_z - d_zb)/n2 (= d_X2), f3 = d_phi2/n3 = -i e_f/n3, n_i the g-lengths; frame components of a real
covariant tensor are sums of products carrying a phase i^k and a power rho^e: the terms with k odd sum to zero (the
result is real) and are dropped exactly, rho^(2j) is X^j (an exact jet), and an odd power leaves one factor rho, enclosed
from X's range.  The frame's orthonormality (g(F_A, F_B) = eta_AB) is checked in val_o2.py.
Operator norms: A = mid + E, |E| <= rad entrywise (Ball radii), sigma_max(A) <= sigma_max(mid) + sigma_max(rad),
sigma_max(rad) <= (||rad||_1 ||rad||_inf)^(1/2), sigma_max(mid)^2 <= the Weyl/Cholesky bound of tier2g.lam_max_upper on
the Ball enclosure of mid^T mid; lower: ||A v|| >= the lower end of its Ball enclosure, v the top right singular vector
of mid (float), valid for every A in the box."""
import itertools, numpy as np
import cells3 as C3, che as CH, ball as BL, tier2 as T2, tier2g as TG
from ball import U, ETA

NAMES_O2 = ('sumDK2', 'sumDDK2', 'HS', 'nT', 'K2max', 'DDT', 'DDK12', 'DDK34', 'DDZK', 'DDZK_lo', 'DDZmax', 'sumDDZ2', 'z1p', 'z2p', 'zp', 'Rcal', 'C1', 'r0', 'rsharp',
            'DT', 'DZmax', 'sumDZ2', 'zfr', 'frame_dev')
ETAV = np.array([-1.0, 1, 1, 1, 1])


def _rng(F):
    c = F.c[0]
    return np.asarray(c.lower(), float).ravel(), np.asarray(c.upper(), float).ravel()


def _ball(F):
    lo, hi = _rng(F)
    return BL.from_interval(lo, hi)


def _norm_ud(C, A):
    """(upper, lower) of |A| (k-norm) from che's norm2"""
    return T2._n(C, A, True)


# ---------------------------------------------------------------- the frame at phi = 0, tagged contraction
def frame(C):
    """frame vectors as {index: [(phase k, rho power e, order-0 BJet)]}"""
    g = C.g
    def tr0(F): return CH.tr(F, 0)
    def gval(I):
        F = g.c.get(I)
        if F is None: return None
        q = g.q(I)
        return CH.mul(tr0(F), C.Xpow(abs(q) // 2, 0)) if q else tr0(F)          # charges of g are even
    # n1^2 = g(dX1, dX1) = g_zz + 2 g_zzb + g_zbzb; n2^2 = -(g_zz - 2 g_zzb + g_zbzb); n3^2 = -g_ff
    gzz, gzzb, gzbzb, gff = gval((2, 2)), gval((2, 3)), gval((3, 3)), gval((4, 4))
    n1s = CH.add(CH.add(gzz, CH.smul(gzzb, 2.0)), gzbzb)
    n2s = CH.add(CH.add(CH.smul(gzz, -1.0), CH.smul(gzzb, 2.0)), CH.smul(gzbzb, -1.0))
    n3s = CH.smul(gff, -1.0)
    i1, i2, i3 = n1s.sqrt().recip(), n2s.sqrt().recip(), n3s.sqrt().recip()
    vecs = []
    for V in (C.E0, C.E1):
        d = {}
        for (I,), F in V.c.items():
            q = V.q((I,))
            d[I] = [(0, abs(q), tr0(F))]
        vecs.append(d)
    vecs.append({2: [(0, 0, i1)], 3: [(0, 0, i1)]})
    vecs.append({2: [(1, 0, i2)], 3: [(3, 0, i2)]})
    vecs.append({4: [(3, 0, i3)]})
    return vecs


def contract_cov(C, A, vecs, slots_out=None):
    """frame components of the real covariant tensor A (k = (0, 0)): {(M1..Mr): (S_even, S_odd)} with the value
    S_even + rho S_odd (order-0 BJets or None); slots_out restricts the frame index tuples computed"""
    r = len(A.sl)
    assert A.sl == 'd' * r and A.k == (0, 0)
    cur = {}
    for I, F in A.c.items():
        cur[I] = {(0, abs(A.q(I))): CH.tr(F, 0)}
    for s_ in range(r):
        nxt = {}
        for I, tags in cur.items():
            idx = I[s_]
            for M, V in enumerate(vecs):
                comps = V.get(idx)
                if not comps: continue
                J = I[:s_] + (M,) + I[s_ + 1:]
                acc = nxt.setdefault(J, {})
                for (k, e, G) in comps:
                    for (k0, e0), F in tags.items():
                        key = ((k0 + k) % 4, e0 + e)
                        acc[key] = CH.add(acc.get(key), CH.mul(F, G))
        # merge indices that are now frame indices: J has frame indices in slots <= s_ and coordinate ones after
        cur = nxt
    out = {}
    for J, tags in cur.items():
        if slots_out is not None and J not in slots_out: continue
        Se = None; So = None
        for (k, e), F in tags.items():
            if k % 2: continue                                    # imaginary part: sums to zero exactly
            sg = 1.0 if k == 0 else -1.0
            t = CH.smul(F, sg)
            if e // 2: t = CH.mul(t, C.Xpow(e // 2, 0))
            if e % 2: So = CH.add(So, t)
            else: Se = CH.add(Se, t)
        out[J] = (Se, So)
    return out


def rho_ball(C):
    lo, hi = np.asarray(C.Xval.lower(), float).ravel(), np.asarray(C.Xval.upper(), float).ravel()
    return BL.from_interval(np.sqrt(np.maximum(lo, 0.0)) * (1 - 2 * U), np.sqrt(np.maximum(hi, 0.0)) * (1 + 2 * U))


def to_ball(pair, rho, n):
    Se, So = pair
    b = BL.Ball(np.zeros(n), np.zeros(n))
    if Se is not None: b = b + _ball(Se)
    if So is not None: b = b + rho * _ball(So)
    return b


def frame_riemann(C):
    """R_ABCD (Ball, (n, 5, 5, 5, 5)) and the frame metric g_AB (Ball, (n, 5, 5)) for the check"""
    vecs = frame(C)
    n = np.size(C.Xval.lower())
    rho = rho_ball(C)
    gf = contract_cov(C, C.g, vecs)
    G = BL.zeros((n, 5, 5))
    for (A, B), pr in gf.items():
        G[:, A, B] = to_ball(pr, rho, n)
    Rm = C.riemann()
    rf = contract_cov(C, Rm, vecs)
    R = BL.zeros((n, 5, 5, 5, 5))
    for J, pr in rf.items():
        R[(slice(None),) + J] = to_ball(pr, rho, n)
    return R, G


# ---------------------------------------------------------------- operators on S_p
SYM = [(a, b) for a in range(5) for b in range(a, 5)]
EB = np.zeros((15, 5, 5))
for _k, (_a, _b) in enumerate(SYM):
    if _a == _b: EB[_k, _a, _a] = 1.0
    else: EB[_k, _a, _b] = EB[_k, _b, _a] = 2 ** -0.5          # rounded; the error is carried below (EBERR)
EBERR = 2 * U                                                  # relative error of the entry 2^-1/2


def op_matrices(R):
    """Ball matrices (n, 15, 15) of Rcal and (n, 75, 15) of (C_(M1))_M in the orthonormal basis EB of S_p"""
    eta = ETAV
    Rme = BL.Ball(R.mid * eta[None, None, :, None, None] * eta[None, None, None, None, :], R.rad.copy())
    Ric = BL.einsum('pCACB->pAB', BL.Ball(R.mid * eta[None, :, None, None, None], R.rad.copy()))          # Ric_AB
    Ric_e = BL.Ball(Ric.mid * eta[None, None, :], Ric.rad.copy())                                          # Ric_A^C
    EBb = BL.Ball(EB, np.abs(EB) * EBERR)
    Lr = BL.einsum('pMCND,kCD->pkMN', Rme, EBb)
    Lr = Lr - (BL.einsum('pMC,kCN->pkMN', Ric_e, EBb) + BL.einsum('kMC,pNC->pkMN', EBb, Ric_e)) * 0.5
    Rcal = BL.einsum('jMN,pkMN->pjk', EBb, Lr)
    Cs = []
    for A in range(5):
        Rc = BL.Ball(R.mid[:, :, :, A, 1] * eta[None, :, None], R.rad[:, :, :, A, 1].copy())               # R^C_(M A 1)
        Lc = -(BL.einsum('pCM,kCN->pkMN', Rc, EBb) + BL.einsum('pCN,kMC->pkMN', Rc, EBb))
        Cs.append(BL.einsum('jMN,pkMN->pjk', EBb, Lc))
    return Rcal, BL.concatenate(Cs, axis=1)


def opnorm_bounds(A):
    """A: Ball (n, m, k).  (upper, lower) of sigma_max over every matrix in the box"""
    mid, rad = A.mid, A.rad
    n, m, k = mid.shape
    Mb = BL.einsum('pji,pjl->pil', BL.Ball(mid, np.zeros_like(mid)), BL.Ball(mid, np.zeros_like(mid)))
    lo, hi = np.asarray(Mb.lower(), float), np.asarray(Mb.upper(), float)
    lam, ok = TG.lam_max_upper(lo, hi)
    smid = np.sqrt(np.maximum(lam, 0.0)) * (1 + 2 * U) + ETA
    r1 = rad.sum(axis=1).max(axis=1); ri = rad.sum(axis=2).max(axis=1)
    srad = np.sqrt(r1 * ri * (1 + 4 * max(m, k) * U)) * (1 + 2 * U) + ETA
    up = (smid + srad) * (1 + 2 * U) + ETA
    # lower: ||A v||, v the top right singular vector of mid
    _, _, vt = np.linalg.svd(mid)
    v = vt[:, 0, :]
    Av = BL.einsum('pjk,pk->pj', A, BL.Ball(v, np.zeros_like(v)))
    a_lo = np.asarray(Av.abslo(), float)
    vn = np.sqrt(np.sum(v * v, axis=1)) * (1 + (k + 2) * U)
    low = np.sqrt(np.sum(a_lo ** 2, axis=1) * (1 - 2 * (m + 2) * U)) * (1 - 2 * U) / vn
    return up, np.maximum(low, 0.0), ok


# ---------------------------------------------------------------- the side computation
def side_bounds2(C):
    out = {}
    n = np.size(C.Xval.lower())
    # order one (tier2g, the same chart)
    ob = TG.side_bounds(C)
    for k in ('DT', 'DZmax', 'sumDZ2', 'zfr'):
        out[k] = ob[k]
    # order two: T, K12, K34 exactly
    T = C.T
    DDT = C.cov(C.cov(T))
    out['DDT'] = _norm_ud(C, DDT)
    K12 = CH.Ten('u', (0, 0), {(2,): CH.const_like(C.c_, -1.0, C.N), (3,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    K34 = CH.Ten('u', (0, 0), {(4,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    dmax_up = out['DDT'][0]; dmax_lo = out['DDT'][1]
    s_up = out['DDT'][0] ** 2; s_lo = out['DDT'][1] ** 2
    for nm, K in (('DDK12', K12), ('DDK34', K34)):
        out[nm] = _norm_ud(C, C.cov(C.cov(K)))
        dmax_up = np.maximum(dmax_up, out[nm][0]); dmax_lo = np.maximum(dmax_lo, out[nm][1])
        s_up = s_up + out[nm][0] ** 2; s_lo = s_lo + out[nm][1] ** 2
    # the mixed rotations: Gram matrix of D^2 Z_s at phi = 0
    Zs = [C.field_Z(s1, s2) for (s1, s2) in TG.SGN]
    DD = [C.cov(C.cov(Z)) for Z in Zs]
    H = TG.gram0(C, DD)
    Hlo = np.zeros((n, 4, 4)); Hhi = np.zeros((n, 4, 4))
    for (i, j), F in H.items():
        Hlo[:, i, j], Hhi[:, i, j] = _rng(F)
    iu = np.triu_indices(4, 1)
    for X in (Hlo, Hhi):
        X[:, iu[1], iu[0]] = X[:, iu[0], iu[1]]
    lamH, okH = TG.lam_max_upper(Hlo, Hhi)
    dK = np.sqrt(np.maximum(lamH, 0.0) * 0.25 * (1 + 2 * U)) * (1 + 2 * U) + ETA
    kl = np.full(n, -np.inf)
    for c in TG.ORBIT:
        v = np.zeros(n)
        for i in range(4):
            for j in range(4):
                if c[i, j] > 0: v = v + Hlo[:, i, j]
                elif c[i, j] < 0: v = v - Hhi[:, i, j]
        v = v / 16.0 - (16 * U) * np.sum(np.maximum(np.abs(Hlo), np.abs(Hhi)), axis=(1, 2)) / 16.0 - ETA
        kl = np.maximum(kl, v)
    dKl = np.sqrt(np.maximum(kl, 0.0) * (1 - 4 * U)) * (1 - 2 * U)
    out['DDZK'] = (dK, np.zeros(n)); out['DDZK_lo'] = (dKl, np.zeros(n))
    out['DDZmax'] = ((np.maximum(dmax_up, dK)) * (1 + 2 * U) + ETA, np.maximum(dmax_lo, dKl))
    trlo = sum(Hlo[:, i, i] for i in range(4)); trhi = sum(Hhi[:, i, i] for i in range(4))
    out['sumDDK2'] = ((out['DDK12'][0] ** 2 + out['DDK34'][0] ** 2 + 0.25 * trhi) * (1 + 8 * U) + ETA,
                      np.maximum((out['DDK12'][1] ** 2 + out['DDK34'][1] ** 2 + 0.25 * np.maximum(trlo, 0)) * (1 - 8 * U) - ETA, 0.0))
    # the rotations' first derivatives alone: |D K12|^2 + |D K34|^2 + (1/4) sum_s |D Z_s|^2 (exact sum, as tier2g's sumDZ2)
    su = 0.0; sl = 0.0
    for K in (K12, K34):
        a_, b_ = _norm_ud(C, C.cov(K)); su = su + a_ ** 2; sl = sl + b_ ** 2
    for Z in Zs:
        a_, b_ = _norm_ud(C, C.cov(Z)); su = su + 0.25 * a_ ** 2; sl = sl + 0.25 * b_ ** 2
    out['sumDK2'] = (su * (1 + 8 * U) + ETA, np.maximum(sl * (1 - 8 * U) - ETA, 0.0))
    out['nT'] = ob['nT']; out['K2max'] = ob['K2max']
    out['sumDDZ2'] = ((s_up + 0.25 * trhi) * (1 + 8 * U) + ETA, np.maximum((s_lo + 0.25 * np.maximum(trlo, 0)) * (1 - 8 * U) - ETA, 0.0))
    out['z1p'] = (3 * np.sqrt(out['sumDZ2'][0]) * (1 + 2 * U) + ETA, 3 * np.sqrt(out['sumDZ2'][1]) * (1 - 2 * U))
    out['z2p'] = (2 * np.sqrt(out['sumDDZ2'][0]) * (1 + 2 * U) + ETA, 2 * np.sqrt(out['sumDDZ2'][1]) * (1 - 2 * U))
    out['zp'] = (np.sqrt((9 * out['sumDZ2'][0] + 4 * out['sumDDZ2'][0]) * (1 + 4 * U)) * (1 + 2 * U) + ETA,
                 np.sqrt((9 * out['sumDZ2'][1] + 4 * out['sumDDZ2'][1]) * (1 - 4 * U)) * (1 - 2 * U))
    # curvature operators
    R, G = frame_riemann(C)
    Rcal, Cst = op_matrices(R)
    rc_up, rc_lo, _ = opnorm_bounds(Rcal)
    c1_up, c1_lo, _ = opnorm_bounds(Cst)
    out['Rcal'] = (rc_up, rc_lo); out['C1'] = (c1_up, c1_lo)
    out['HS'] = (np.sqrt(np.sum(np.asarray(R.absup(), float).reshape(n, -1) ** 2, axis=1) * (1 + 2 * (625 + 2) * U)) * (1 + 2 * U) + ETA,
                 np.sqrt(np.sum(np.asarray(R.abslo(), float).reshape(n, -1) ** 2, axis=1) * (1 - 2 * (625 + 2) * U)) * (1 - 2 * U))
    out['r0'] = ((8 / 3 * rc_up + np.sqrt(2) * (1 + U) * c1_up) * (1 + 4 * U) + ETA, np.maximum((8 / 3 * rc_lo + np.sqrt(2) * (1 - U) * c1_lo) * (1 - 4 * U), 0.0))
    out['rsharp'] = ((2 * rc_up + c1_up) * (1 + 2 * U) + ETA, (2 * rc_lo + c1_lo) * (1 - 2 * U))
    # frame check: max |g(F_A, F_B) - eta_AB| (upper)
    dev = np.max(np.abs(np.asarray((G - BL.Ball(np.broadcast_to(np.diag(ETAV), G.shape).copy(), np.zeros(G.shape))).absup(), float)).reshape(n, -1), axis=1)
    out['frame_dev'] = (dev, np.zeros(n))
    out['_R'] = R; out['_Rcal'] = Rcal; out['_C'] = Cst
    return out


def cell_bounds2(bg, boxes, F=None, names=NAMES_O2, keep=False):
    """boxes (n, 3, 2) in (t, sigma, x), none straddling x = 0; order-2 jets; name -> (upper, lower) arrays (n,)"""
    n = len(boxes); N = 2
    if F is None:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, N)
    else:
        F, (Ut, Vt, Xt) = F
    sideA = boxes[:, 2, 1] <= 0; sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    res = {k: (np.zeros(n), np.zeros(n)) for k in names}
    extra = {}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], N, side=side)
        ob = side_bounds2(C)
        for k in names:
            res[k][0][sel] = np.ravel(ob[k][0]); res[k][1][sel] = np.ravel(ob[k][1])
        if keep:
            extra[side] = (sel, ob)
    if keep:
        res['_extra'] = extra
    return res
