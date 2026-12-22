import sys; sys.dont_write_bytecode = True
"""WPE R2: the admissibility test of lem:tl5-hfxi-rates per cell (87:10237-10269), for thm:tl5-hfaleph4 (b) (87:11988):
the rates (1 - th1) a_o, (1 - th2) a_i admissible for (B_N, E_o^N, E_i^N) (def:tl5-hf-rates 87:3878, eq:tl5-hf-bn 87:4268).

Per cell l of a cover of D^kappa (slabg.Cells) and per leaf piece (the provider's x pieces):
  Mbar_l  : eq:tl5-hf-bn formed with upper bounds of the entries of B (names B_k_l), of sqrt(c) Om^3 (sqcO3), of mu^((j-j')/2), and
            with C^Xi_(jj'k) of eq:tl5-hfxi-recursion (87:10083) formed from upper bounds of M_(m,k), F_(m,k), H_m
            (names M_m_k or M_m; F_m_k or FD_m and FY_m; H_m), by lem:tl5-hfxi-rates (c) and lem:tl5-hfxi-couplings (a), (c);
  Ebar    : lower bounds of the diagonal entries of E_o, E_i (Eo_k, Ei_k);
  alpha_l : (1 - th1) min a_o(tau1) over the cell's exact tau1-range (rate_min_exact below: Fractions throughout; phi.PLRate.rate_min
            rounds its arguments to binary64 and is not used), rounded down; beta_l likewise;
  test (a): U_l = (alpha + kap beta) Eo + (beta + kap' alpha) Ei - Mbar PSD, certified by x > 0 with Mbar x <= D x (D the diagonal
            part): X U X is then diagonally dominant with nonpositive off-diagonal entries (Gershgorin), so U is PSD. The number
            lam_l := max_k (Mbar x)_k / (D x)_k, rounded outward, is >= lambda_max(D^-1/2 Mbar D^-1/2) (Collatz-Wielandt) and equal
            to it at the Perron vector; lam_l <= 1 is the pass. Test (b) is the same with kap = kap' = 0 (the allocation of
            lem:tl5-hf-allocation with t_kl = x_l / x_k and theta free: d_k <= alpha Eo_kk + beta Ei_kk).
  cross-check: interval Cholesky (all pivots' lower ends > 0) of the float matrix D_lo - Mbar (diagonal rounded down).
Every operation that produces a bound is rounded outward (np.nextafter after each correctly rounded operation). What the result
is worth is the weakest label of the provider's inputs: with the FLOAT stub (provider.GridFloatProvider on the evaluator's nodes)
nothing here is a bound of anything the text defines."""
import sys, math, time, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code/lib')   # WPE-K: a copy of wpe/lib (byte-identical)
from slabg import IV, rup, rdn, up, down, Domain, Cells, grid_cells, weakest, fr

KAP_LO = down(Fr(1, 100)); KAPP_LO = down(Fr(1, 100))
S2_UP = rup(math.sqrt(0.5))                # 2^(-1/2) rounded up (sqrt correctly rounded, then one step up)


def mu_pows_up(mu_exact, N):
    """upper bounds of mu^(k/2), k = 0..N, for an exact mu (Fraction)"""
    h = rup(math.sqrt(up(mu_exact)))       # >= sqrt(mu)
    out = [1.0]
    for k in range(1, N + 1):
        out.append(rup(out[-1] * h))
    return out


def coupling_names(N, names):
    """which form of the per-order numbers the provider offers"""
    perk_M = all(('M_%d_%d' % (m, k)) in names for m in range(N) for k in range(3))
    perk_F = all(('F_%d_%d' % (m, k)) in names for m in range(N) for k in range(4))
    return perk_M, perk_F


def couplings_up(hi, N, names):
    """C^Xi_(j j' k) by eq:tl5-hfxi-recursion from upper bounds, rounded up; hi(name) -> array (n, m) of upper ends.
    Returns Cx[j][jj] of shape (n, m, 4)."""
    perk_M, perk_F = coupling_names(N, names)
    Mk, Fk, H = [], [], []
    for m in range(N):
        if perk_M:
            a = [hi('M_%d_%d' % (m, k)) for k in range(3)]
        else:
            M = hi('M_%d' % m); a = [rup(M * S2_UP), rup(M * S2_UP), M]
        Mk.append(np.stack(a + [np.zeros_like(a[0])], -1))
        if perk_F:
            b = [hi('F_%d_%d' % (m, k)) for k in range(4)]
        else:
            FD = hi('FD_%d' % m); FY = hi('FY_%d' % m); b = [rup(FD * S2_UP), rup(FD * S2_UP), FD, FY]
        Fk.append(np.stack(b, -1)); H.append(hi('H_%d' % m)[..., None])
    z = np.zeros_like(Mk[0])
    Cx = [[z.copy() for _ in range(N + 1)] for _ in range(N + 1)]
    for j in range(1, N + 1):
        for jj in range(j + 1):
            acc = np.zeros_like(z)
            for m in range(j):
                b = math.comb(j, m + 1); t = np.zeros_like(z)
                if jj == j - m:
                    t = rup(t + Mk[m])
                if jj == j - 1 - m:
                    t = rup(t + Fk[m])
                if jj <= j - 1 - m:
                    t = rup(t + rup(H[m] * Cx[j - 1 - m][jj]))
                acc = rup(acc + rup(b * t))
            Cx[j][jj] = acc
    return Cx


def mbar(hi, N, names, mu_exact):
    """the upper-bound matrix of eq:tl5-hf-bn: (n, m, 4(N+1), 4(N+1))"""
    B = np.zeros(hi('B_0_0').shape + (4, 4))
    for k in range(4):
        for l in range(k, 4):
            B[..., k, l] = hi('B_%d_%d' % (k, l)); B[..., l, k] = B[..., k, l]
    off = B.copy(); idx = np.arange(4); off[..., idx, idx] = 0
    assert np.all(off >= 0), 'off-diagonal entries of B must be nonnegative'
    n4 = 4 * (N + 1)
    Mb = np.zeros(B.shape[:-2] + (n4, n4))
    for j in range(N + 1):
        Mb[..., 4 * j:4 * j + 4, 4 * j:4 * j + 4] = B
    if N >= 1:
        Cx = couplings_up(hi, N, names); pre = hi('sqcO3'); mp = mu_pows_up(mu_exact, N)
        O = np.zeros_like(Mb)
        for j in range(1, N + 1):
            for jj in range(j + 1):
                w = rup(rup(pre * mp[j - jj])[..., None] * Cx[j][jj])
                for sg in (0, 1):
                    O[..., 4 * j + sg, 4 * jj:4 * jj + 4] = rup(O[..., 4 * j + sg, 4 * jj:4 * jj + 4] + w)
        Mb = rup(rup(Mb + O) + np.swapaxes(O, -1, -2))
    return Mb


def diag_lo(lo, N, alpha, beta, tilt=True):
    """lower bounds of the diagonal (alpha + kap beta) E_o + (beta + kap' alpha) E_i, per cell piece: (n, m, 4(N+1))"""
    ka, kb = (KAP_LO, KAPP_LO) if tilt else (0.0, 0.0)
    A = rdn(alpha + rdn(ka * beta)); Bt = rdn(beta + rdn(kb * alpha))          # (n,)
    Eo = np.stack([lo('Eo_%d' % k) for k in range(4)], -1); Ei = np.stack([lo('Ei_%d' % k) for k in range(4)], -1)
    Eo = np.maximum(Eo, 0.0); Ei = np.maximum(Ei, 0.0)      # E_o, E_i are nonnegative (def:tl5-hf-rates): 0 is a lower bound
    d = rdn(rdn(A[:, None, None] * Eo) + rdn(Bt[:, None, None] * Ei))
    return np.concatenate([d] * (N + 1), -1)


def certify(Mb, D, eps=1e-9):
    """lam = max_k (Mb x)_k / (D x)_k rounded up, x from the float Perron vector of D^-1/2 Mb D^-1/2 (made strictly positive).
    Returns lam (shape Mb.shape[:-2]); inf where some D_k <= 0."""
    sh = Mb.shape[:-2]; n = Mb.shape[-1]
    Mf = Mb.reshape(-1, n, n); Df = D.reshape(-1, n)
    lam = np.full(Mf.shape[0], np.inf)
    ok = np.all(Df > 0, axis=1)
    if ok.any():
        M = Mf[ok]; Dd = Df[ok]
        s = 1 / np.sqrt(Dd)
        w, v = np.linalg.eigh(s[:, :, None] * M * s[:, None, :])
        y = np.abs(v[:, :, -1]); y = y + eps * y.max(axis=1, keepdims=True)
        x = y * s
        num = np.zeros_like(x)
        for k in range(n):
            num = rup(num + rup(M[:, :, k] * x[:, k:k + 1]))
        den = rdn(Dd * x)
        r = np.where(num >= 0, rup(num / den), 0.0)          # a row with (Mb x)_k < 0 passes; 0 bounds its ratio from above
        lam[ok] = r.max(axis=1)
    return lam.reshape(sh)


def chol_iv(Mb, D):
    """interval Cholesky of U' = D_lo - Mbar (diagonal rounded down): True where every pivot's lower end is > 0"""
    n = Mb.shape[-1]; sh = Mb.shape[:-2]
    A = -Mb.reshape(-1, n, n).copy(); Df = D.reshape(-1, n)
    idx = np.arange(n); A[:, idx, idx] = rdn(Df + A[:, idx, idx])
    L = [[None] * n for _ in range(n)]
    good = np.ones(A.shape[0], bool)
    for k in range(n):
        d = IV(A[:, k, k])
        for p in range(k):
            d = d + (L[k][p].sq() * IV(-1.0))
        good &= d.lo > 0
        dd = IV(np.where(good, d.lo, 1.0), np.where(good, d.hi, 1.0)).sqrt()
        L[k][k] = dd
        for i in range(k + 1, n):
            t = IV(A[:, i, k])
            for p in range(k):
                t = t + (L[i][p] * L[k][p]) * IV(-1.0)
            L[i][k] = t / dd
    return good.reshape(sh)


def rate_min_exact(r, lo, hi):
    """R-WPE fix: the exact minimum of the PL rate r (phi.PLRate: Fraction nodes and values, constant outside its nodes) over the
    exact interval [lo, hi].  phi.PLRate.rate_min converts lo and hi to binary64 first (_fr(x) = Fr(float(x))), so for a cell
    whose tau-end is not a binary64 number it minimises over a rounded interval and can return more than the minimum."""
    lo = lo if isinstance(lo, Fr) else Fr(lo); hi = hi if isinstance(hi, Fr) else Fr(hi)
    assert lo <= hi
    cand = [r.value(lo), r.value(hi)] + [ak for tk, ak in zip(r.t, r.a) if lo < tk < hi]
    return min(cand)


class RateTest:
    def __init__(self, prov, N, mu_exact, th1, th2, ustar, vstar=Fr(7, 2)):
        self.p = prov; self.N = N; self.mu = Fr(mu_exact); self.th1 = Fr(th1); self.th2 = Fr(th2)
        self.dom = Domain(ustar, vstar)
        self.ao, self.ai, self.rlab = prov.rates()
        self.names = set(prov.names())
        self.cache = {}

    def rates_on(self, C, ids):
        """alpha_l, beta_l: (1 - th) times the exact minimum of the rate over the cell's exact tau-range, rounded down"""
        al = np.array([down((1 - self.th1) * rate_min_exact(self.ao, *C.t1[i])) for i in ids])
        be = np.array([down((1 - self.th2) * rate_min_exact(self.ai, *C.t2[i])) for i in ids])
        return al, be

    def test(self, C, ids, scale=1.0, tilt=True, chol=False, blk=250):
        """lam_l per cell (max over the leaf pieces), in blocks of blk cells (memory: blk x pieces x (4N+4)^2 floats a few times)"""
        ids = list(ids); lam = np.empty(len(ids)); ch = np.empty(len(ids), bool); AL = np.empty(len(ids)); BE = np.empty(len(ids))
        for s0 in range(0, len(ids), blk):
            sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub))
            hi = lambda nm: self.p.cell(nm, C, sub).hi
            lo = lambda nm: self.p.cell(nm, C, sub).lo
            Mb = mbar(hi, self.N, self.names, self.mu)
            al, be = self.rates_on(C, sub)
            if scale != 1.0:
                al = rdn(al * scale); be = rdn(be * scale)
            D = diag_lo(lo, self.N, al, be, tilt)
            lam[sl] = certify(Mb, D).max(axis=1); AL[sl] = al; BE[sl] = be
            if chol:
                ch[sl] = chol_iv(Mb, D).all(axis=1)
            del Mb, D
        out = dict(lam=lam, alpha=AL, beta=BE)
        if chol:
            out['chol'] = ch
        return out

    def cover(self, C, ids, target=1.0, dmax=6, tilt=True, chol=False, maxcells=200000, scale=1.0):
        """test, refine the cells whose lam exceeds target (Cells.children), up to depth dmax; returns the leaves and their lam.
        scale multiplies alpha_l, beta_l (rounded down): the rates raised by that factor"""
        leaves, lams, chols = [], [], []
        todo = list(ids); depth_stats = []
        while todo:
            r = self.test(C, todo, scale=scale, tilt=tilt, chol=chol)
            nxt = []
            for k, i in enumerate(todo):
                if r['lam'][k] > target and C.depth[i] < dmax and C.splittable(i) and len(C) < maxcells:
                    nxt.extend(C.children(i))
                else:
                    leaves.append(i); lams.append(r['lam'][k])
                    if chol: chols.append(bool(r['chol'][k]))
            depth_stats.append((len(todo), int(np.sum(r['lam'] > target))))
            todo = nxt
        return dict(leaves=leaves, lam=np.array(lams), chol=np.array(chols) if chol else None, depth_stats=depth_stats)


# --------------------------------------------------------------------------------------------- WPE-K: the kappa switch
def set_kappa(kap=Fr(1, 100), kapp=Fr(1, 100)):
    """WPE-K: the tilt kappa, kappa' for the cell geometry (slabg's tau1, tau2, Domain, Cells read slabg.KAP, slabg.KAPP at call
    time) and for the test's diagonal (KAP_LO, KAPP_LO, rounded down).  The default (1/100, 1/100) is WPE's and R-WPE's setting.
    Call before building any Cells."""
    import slabg
    global KAP_LO, KAPP_LO
    slabg.KAP = Fr(kap); slabg.KAPP = Fr(kapp); slabg.DET = 1 - slabg.KAP * slabg.KAPP
    KAP_LO = down(Fr(kap)); KAPP_LO = down(Fr(kapp))
