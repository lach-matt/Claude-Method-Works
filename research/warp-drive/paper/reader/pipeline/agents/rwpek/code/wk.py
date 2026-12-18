"""WPE-K core (FLOAT throughout unless a function says otherwise; nothing here is a bound of anything the text defines).

Reads WPE's evaluator dumps in place (S/wpe/ev/wpe_s*_4_*.npz, read only) and rebuilds what WPE's code built from them:
  load(case)                the dump plus the chosen pair (as S/wpe/m/wpelib.load)
  provider(case, rates)     the FLOAT stub (as S/wpe/r2/stub.py): provider.GridFloatProvider on the evaluator's nodes,
                            multilinear between them, per-order coupling inputs (mv, P2 + P1, P3 + P0, Q11)
  ray_points(P, pu, pv)     the 21 ray points of the evaluator's slopes at arbitrary points, stub interpolants (as r1m.py)
  PL rates with ARBITRARY knots: interpolation weights, exact-trapezoid integration weights, the WPE_PHI file format
  lp_points(...)            the tau-LP with the tilt (margins.tlp / r1m.tlp_pts) for arbitrary knots and constraint points,
                            built with numpy arrays; switches: margin, smoothness rows, kappa, kappa'
Every new construction sits behind an argument whose default reproduces WPE (knots = the evaluator's nodes, kappa = kappa'
= 1/100, no smoothness rows, margin 1)."""
import sys
sys.dont_write_bytecode = True
import os, math, json, time
import numpy as np
from fractions import Fraction as Fr

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
W = S + '/rwpek/code'
for p_ in (W + '/lib', W):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
from provider import GridFloatProvider
from phi import PLRate

VSTAR = 3.5
CASES = {'1A': (1, -2.0, 1e-05, 0.03), '2A': (2, -2.0, 3e-05, 0.01), '1S': (1, -1.1, 1e-06, 0.1), '2S': (2, -1.1, 3e-06, 0.03)}
NAME = {'1A': '(1, D_A)', '2A': '(2, D_A)', '1S': '(1, D*)', '2S': '(2, D*)'}
MU_EXACT = {'1A': Fr(1, 10 ** 5), '2A': Fr(3, 10 ** 5), '1S': Fr(1, 10 ** 6), '2S': Fr(3, 10 ** 6)}
USTAR = {'1A': Fr(-2), '2A': Fr(-2), '1S': Fr(-11, 10), '2S': Fr(-11, 10)}


def hwm():
    return int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024


def load(case):
    seed, ust, mu, t2 = CASES[case]
    fn = '%s/wpe/ev/wpe_s%d_4_%s_%g.npz' % (S, seed, '%.1f' % ust, mu)
    Z = dict(np.load(fn)); Z['fn'] = fn
    P = [tuple(p) for p in Z['pairs']]
    ks = [k for k, p in enumerate(P) if abs(p[1] - t2) < 1e-12 and abs(p[0] - p[1]) > 1e-12] or [k for k, p in enumerate(P) if abs(p[1] - t2) < 1e-12]
    k = ks[0]; t1, t2 = P[k]
    Z['k'] = k; Z['t1'], Z['t2'] = t1, t2
    Z['a_o'], Z['a_i'] = Z['ro_%d' % k], Z['ri_%d' % k]
    return Z


def r1_rates(case, var='t'):
    """the chosen pair's rates of a WPE rate file S/wpe/r1/phi_<case>_<var>.npz (read only): (uu, a_o, vv, a_i)"""
    Z = load(case)
    r = np.load('%s/wpe/r1/phi_%s_%s.npz' % (S, case, var))
    kk = int(np.argmin(np.abs(r['pairs'][:, 0] - Z['t1']) + np.abs(r['pairs'][:, 1] - Z['t2'])))
    return np.asarray(r['nu'], float), np.asarray(r['tao_%d' % kk], float), np.asarray(r['nv'], float), np.asarray(r['tai_%d' % kk], float)


# ------------------------------------------------------------------------------------------------ the FLOAT stub
def arrays_from(Z, gam=1.0):
    N = Z['C'].shape[0] - 1
    A = {}
    for k in range(4):
        for l in range(k, 4):
            A['B_%d_%d' % (k, l)] = Z['B4'][:, k, l]
        A['Eo_%d' % k] = Z['Eo4'][:, k]; A['Ei_%d' % k] = Z['Ei4'][:, k]
    A['sqcO3'] = np.sqrt(Z['c']) * Z['O2'] ** 1.5
    for m in range(N):
        for k in range(3):
            A['M_%d_%d' % (m, k)] = gam * Z['mv_%d' % m][:, k]
        A['FD_%d' % m] = gam * (Z['P2_%d' % m] + Z['P1_%d' % m]); A['FY_%d' % m] = gam * (Z['P3_%d' % m] + Z['P0_%d' % m])
        A['H_%d' % m] = Z['Q11_%d' % m]
    return A


def provider(case, rates='evaluator', leaf='nodes', Z=None):
    """rates: 'evaluator' or (knots_o, a_o, knots_i, a_i); the rates as phi.PLRate (exact Fractions of the floats)"""
    Z = load(case) if Z is None else Z
    if isinstance(rates, str):
        ko, ao, ki, ai = Z['uu'], Z['a_o'], Z['vv'], Z['a_i']
    else:
        ko, ao, ki, ai = rates
    R = (PLRate(ko, ao, -10), PLRate(ki, ai, 0.5))
    P = GridFloatProvider(Z['uu'], Z['vv'], arrays_from(Z), {}, R, label='FLOAT', leaf=leaf)
    return P, Z


def interp_points(P, pu, pv):
    uu, vv = P.uu, P.vv
    i = np.clip(np.searchsorted(uu, pu, side='right') - 1, 0, len(uu) - 2); wu = np.clip((pu - uu[i]) / (uu[i + 1] - uu[i]), 0, 1)
    j = np.clip(np.searchsorted(vv, pv, side='right') - 1, 0, len(vv) - 2); wv = np.clip((pv - vv[j]) / (vv[j + 1] - vv[j]), 0, 1)
    out = {}
    for k, a in P.A.items():
        out[k] = ((1 - wu) * (1 - wv))[:, None] * a[i, j] + (wu * (1 - wv))[:, None] * a[i + 1, j] \
            + ((1 - wu) * wv)[:, None] * a[i, j + 1] + (wu * wv)[:, None] * a[i + 1, j + 1]
    return out


def ray_points(P, pu, pv, N, mu_exact, RTS, blk=400):
    """arate[t, p] = max over the x nodes of lambda_max(D^-1/2 Mbar D^-1/2), D = Eo + t Ei, on the stub's interpolants"""
    from ratetest import mbar
    names = set(P.names()); out = np.zeros((len(RTS), len(pu)))
    for s0 in range(0, len(pu), blk):
        sl = slice(s0, min(len(pu), s0 + blk))
        A = interp_points(P, pu[sl], pv[sl])
        Mb = mbar(lambda nm: A[nm], N, names, mu_exact)
        Eo = np.concatenate([np.stack([A['Eo_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([A['Ei_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        for q, t in enumerate(RTS):
            s = 1 / np.sqrt(Eo + t * Ei)
            w = np.linalg.eigvalsh(s[..., :, None] * Mb * s[..., None, :])[..., -1]
            out[q, sl] = np.maximum(w, 0).max(axis=1)
        del Mb, Eo, Ei, A
    return out


# ------------------------------------------------------------------------------------------------ PL rates, any knots
def pl_weights(knots, tau):
    """(k, w): the rate at tau is (1 - w) a[k] + w a[k + 1] (constant outside the knots); vectorised"""
    tau = np.asarray(tau, float)
    k = np.clip(np.searchsorted(knots, tau, side='right') - 1, 0, len(knots) - 2)
    w = np.clip((tau - knots[k]) / (knots[k + 1] - knots[k]), 0.0, 1.0)
    return k, w


def pl_eval(knots, vals, tau):
    k, w = pl_weights(knots, tau)
    return (1 - w) * vals[k] + w * vals[k + 1]


def int_weights(knots, lo, hi):
    """weights c with int_lo^hi a = c . a for the PL function through the knots, constant outside (exact for floats up to
    rounding); used for the LP objective (the Phi ends)"""
    knots = np.asarray(knots, float); n = len(knots); c = np.zeros(n)
    # constant continuation below the first knot and above the last
    if lo < knots[0]:
        c[0] += min(hi, knots[0]) - lo
    if hi > knots[-1]:
        c[-1] += hi - max(lo, knots[-1])
    for k in range(n - 1):
        a, b = max(lo, knots[k]), min(hi, knots[k + 1])
        if b <= a:
            continue
        h = knots[k + 1] - knots[k]
        # int_a^b of (1 - s) a_k + s a_(k+1), s = (t - t_k)/h
        s0, s1 = (a - knots[k]) / h, (b - knots[k]) / h
        c[k] += h * ((s1 - s1 * s1 / 2) - (s0 - s0 * s0 / 2))
        c[k + 1] += h * (s1 * s1 / 2 - s0 * s0 / 2)
    return c


def phi_file(case, ko, ao, ki, ai, fn):
    """the WPE_PHI format with every pair carrying the SAME hat rates (r1/mkpairs.py's rule): ao, ai are the rates that enter phi
    for the chosen pair (hat rates / (1 - t))"""
    Z = load(case); P = Z['pairs']; k0 = Z['k']
    d = dict(pairs=P, nu=np.asarray(ko, float), nv=np.asarray(ki, float))
    for k in range(len(P)):
        d['tao_%d' % k] = np.asarray(ao, float) * (1 - P[k0, 0]) / (1 - P[k, 0])
        d['tai_%d' % k] = np.asarray(ai, float) * (1 - P[k0, 1]) / (1 - P[k, 1])
    np.savez(fn, **d)
    return fn


def phi_ends(Z, ko, ao, ki, ai):
    """Phi ends as WPE reports them: int_(-10)^(u_N) a_o and int_(1/2)^(v*) a_i (u_N the last u node of the evaluator's grid)"""
    return float(int_weights(ko, -10.0, float(Z['uu'][-1])) @ ao), float(int_weights(ki, 0.5, VSTAR) @ ai)


# ------------------------------------------------------------------------------------------------ the polygon rows
def polygon(Arow, ts):
    """the inner polygon of the ray points (A_q, t_q A_q) as lemmaF/margins.tlp build it: list of (a, b), A increasing, B decreasing"""
    A = Arow; Bv = ts * A
    order = np.argsort(A, kind='stable'); A, Bv = A[order], Bv[order]
    pts = [(A[0], Bv[0])]
    for a, b in zip(A[1:], Bv[1:]):
        if b < pts[-1][1] - 1e-15:
            pts.append((a, b))
    return pts


def lp_points(arate, ts, pu, pv, ko, ki, kap, kapp, co, ci, margin=1.0, smooth=None, extra_rows=None, method='highs', poly='inner', cuts=None):
    """the tau-LP with the tilt: at each point p, (A_o + kap A_i, A_i + kap' A_o), A_o = a_o(tau1(p)), A_i = a_i(tau2(p)) read from
    the PL knots (ko, ki), above margin x the inner polygon of the ray points arate[:, p].  Objective co . a_o + ci . a_i.
    smooth: None, or ('nolocmin', eps) -> every interior knot of a_i at least (1 - eps) x min of its two neighbours ... see
    smooth_rows.  Returns (a_o, a_i, nrows, res)."""
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    nu, nv = len(ko), len(ki)
    t1 = pu + kapp * (pv - 0.5); t2 = pv + kap * (pu + 10)
    ko_, wo_ = pl_weights(ko, t1); ki_, wi_ = pl_weights(ki, t2)
    R, Cc, V, B = [], [], [], []; r = 0
    for p in range(len(pu)):
        io = (ko_[p], ko_[p] + 1); wo = (1 - wo_[p], wo_[p])
        ii = (nu + ki_[p], nu + ki_[p] + 1); wi = (1 - wi_[p], wi_[p])
        if poly == 'tangent':
            # WPE-K: the supporting cuts of rays_cuts (valid for every admissible pair): a relaxation, its value a lower bound
            rows = tangent_rows(cuts[:, p] * np.array([1.0, 1.0, margin]), kap, kapp)
        else:
            if poly == 'inner':
                pts = polygon(arate[:, p] * margin, ts)
            else:
                # WPE-K: the outer polygon (outer_vertices): the program is then a relaxation, its value a lower bound
                pts = outer_vertices(arate[:, p] * margin, ts)
                if not pts:
                    continue
            # alpha' = A_o + kap A_i >= a_min ; beta' = A_i + kap' A_o >= b_min ; sl alpha' - beta' <= -b0 + sl a0
            rows = [(-1.0, -kap, -pts[0][0]), (-kapp, -1.0, -pts[-1][1])]
            for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
                if a1 - a0 < 1e-14:
                    continue
                sl = (b1 - b0) / (a1 - a0)
                rows.append((sl - kapp, sl * kap - 1, -b0 + sl * a0))
        for (cfo, cfi, rhs) in rows:
            R += [r, r, r, r]; Cc += [io[0], io[1], ii[0], ii[1]]; V += [cfo * wo[0], cfo * wo[1], cfi * wi[0], cfi * wi[1]]
            B.append(rhs); r += 1
    if smooth is not None:
        r = smooth_rows(smooth, ko, ki, R, Cc, V, B, r)
    if extra_rows is not None:
        r = extra_rows(R, Cc, V, B, r)
    Aub = csr_matrix((np.array(V), (np.array(R, dtype=np.int64), np.array(Cc, dtype=np.int64))), shape=(r, nu + nv))
    res = linprog(np.concatenate([co, ci]), A_ub=Aub, b_ub=np.array(B), bounds=[(0, None)] * (nu + nv), method=method)
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nu], res.x[nu:], r, res


def smooth_rows(spec, ko, ki, R, Cc, V, B, r):
    """smoothness rows on a_i (index offset len(ko)); spec = (kind, eps):
       'chord'  : a_i[k] >= (1 - eps) x the chord of its neighbours at knot k (no knot pushed below its neighbours' chord by more
                  than eps); eps = 1 forbids nothing, eps = 0 makes a_i concave on its knots
       'nolocmin': a_i[k] >= (1 - eps) min(a_i[k-1], a_i[k+1]) is not linear; we use a_i[k] >= (1 - eps) x the smaller-weight ...
                  (not used)"""
    kind, eps = spec
    nu = len(ko)
    if kind == 'chord':
        for k in range(1, len(ki) - 1):
            h0, h1 = ki[k] - ki[k - 1], ki[k + 1] - ki[k]
            wl, wr = h1 / (h0 + h1), h0 / (h0 + h1)          # chord value at ki[k] = wl a[k-1] + wr a[k+1]
            # -(a[k]) + (1 - eps)(wl a[k-1] + wr a[k+1]) <= 0
            R += [r, r, r]; Cc += [nu + k, nu + k - 1, nu + k + 1]; V += [-1.0, (1 - eps) * wl, (1 - eps) * wr]; B.append(0.0); r += 1
    else:
        raise ValueError(kind)
    return r


# ------------------------------------------------------------------------------------------------ the node set and lam
def bulkN(Z):
    B4, C, O2, c, mu = Z['B4'], Z['C'], Z['O2'], Z['c'], float(Z['mu'][0])
    N = C.shape[0] - 1; npts = len(O2)
    M = np.zeros((npts, 4 * (N + 1), 4 * (N + 1)))
    for j in range(N + 1):
        M[:, 4 * j:4 * j + 4, 4 * j:4 * j + 4] = B4
    pre = np.sqrt(c) * O2 ** 1.5
    O = np.zeros_like(M)
    for j in range(1, N + 1):
        for jj in range(j + 1):
            for sg in (0, 1):
                O[:, 4 * j + sg, 4 * jj:4 * jj + 4] += (pre * mu ** ((j - jj) / 2))[:, None] * C[j][jj]
    return M + O + O.transpose(0, 2, 1)


def node_lam(Z, ko, ao, ki, ai, kap=None, kapp=None, Bn=None):
    """lambda_max(D^-1/2 B_N D^-1/2) at every node of D^kappa (tau <= bound + 1e-12, as margins.py), D the hat rates read at tau
    with the tilt; returns (lam per (u, v) node [nan outside], max)"""
    kap = float(Z['KAP'][0]) if kap is None else kap; kapp = kap if kapp is None else kapp
    uu, vv = Z['uu'], Z['vv']; nu, nv, nx = [int(a) for a in Z['sh']]; N = Z['C'].shape[0] - 1
    U2, V2 = np.meshgrid(uu, vv, indexing='ij')
    t1 = U2 + kapp * (V2 - 0.5); t2 = V2 + kap * (U2 + 10)
    ins = (t1 <= float(Z['ust'][0]) + 1e-12) & (t2 <= VSTAR + 1e-12)
    bo = (1 - Z['t1']) * pl_eval(ko, np.asarray(ao, float), t1); bi = (1 - Z['t2']) * pl_eval(ki, np.asarray(ai, float), t2)
    Ao = np.repeat((bo + kap * bi).reshape(-1), nx); Ai = np.repeat((bi + kapp * bo).reshape(-1), nx)
    Bn = bulkN(Z) if Bn is None else Bn
    Do = np.tile(Z['Eo4'], (1, N + 1)); Di = np.tile(Z['Ei4'], (1, N + 1))
    lam = np.zeros(len(Ao))
    for s0 in range(0, len(Ao), 3000):
        sl = slice(s0, s0 + 3000)
        D = Ao[sl, None] * Do[sl] + Ai[sl, None] * Di[sl]; s = 1 / np.sqrt(D)
        lam[sl] = np.linalg.eigvalsh(s[:, :, None] * Bn[sl] * s[:, None, :])[:, -1]
    L = np.where(ins, lam.reshape(nu, nv, nx).max(axis=2), np.nan)
    return L, float(np.nanmax(L)), ins


# ------------------------------------------------------------------------------------------------ WPE-K: the outer polygon
def outer_vertices(lam, ts):
    """vertices (A ascending, B descending) of a convex polygonal region O with K inside the upward closure of O, for a convex,
    upward-closed K in the (alpha', beta') quadrant whose boundary meets the ray of slope ts[q] at lam[q] (1, ts[q]) (ts ascending,
    lam > 0).  Proof in WPE-K.md (lem: outer polygon): in the cone between rays q and q+1, K lies above the line through p_(q-1),
    p_q and above the line through p_(q+1), p_(q+2); beyond the last ray above the line through the last two points (and inside
    the quadrant).  O = the upward closure of the convex hull of the vertices of that envelope.  Returns [] when some lam <= 0
    (then K contains the origin and O is the whole quadrant)."""
    lam = np.asarray(lam, float); ts = np.asarray(ts, float); n = len(ts)
    if np.any(lam <= 0):
        return []
    P = np.stack([lam, lam * ts], 1)                      # t ascending: A descending, B ascending
    def line(p, q):
        # a x + b y = c with K on the side a x + b y >= c; (a, b) the normal pointing away from the origin
        a, b = q[1] - p[1], p[0] - q[0]                    # normal of the segment p -> q
        c = a * p[0] + b * p[1]
        if c < 0:
            a, b, c = -a, -b, -c
        return a, b, c
    def s_on(Ln, t):
        a, b, c = Ln
        den = a + b * t
        return c / den if den > 0 else np.inf            # radial threshold along (1, t); inf: the line does not cut the ray
    V = [tuple(P[q]) for q in range(n)]
    for q in range(n - 1):
        Ls = []
        if q - 1 >= 0:
            Ls.append(line(P[q - 1], P[q]))
        if q + 2 <= n - 1:
            Ls.append(line(P[q + 1], P[q + 2]))
        # inside the cone the envelope is the larger of the lines' radial thresholds: its vertices are its values on the two
        # bounding rays (p_q and p_(q+1) themselves when the chain is convex; never above them) and the crossing of the two lines
        # when that falls strictly inside the cone
        if len(Ls) == 2:
            (a1, b1, c1), (a2, b2, c2) = Ls
            den = c2 * b1 - c1 * b2
            if abs(den) > 0:
                t = (c1 * a2 - c2 * a1) / den
                if ts[q] < t < ts[q + 1]:
                    s = max(s_on(Ls[0], t), s_on(Ls[1], t))
                    if np.isfinite(s):
                        V.append((s, s * t))
        for qq in (q, q + 1):
            s = min(lam[qq], max(s_on(Ln, ts[qq]) for Ln in Ls))
            if s < lam[qq]:
                V.append((s, s * ts[qq]))
    # tails: beyond the first ray (slopes below ts[0]) above the line p_1 p_0, down to the axis beta' = 0; beyond the last ray
    # above the line p_(n-2) p_(n-1), out to alpha' = 0
    a, b, c = line(P[1], P[0])
    V.append((c / a, 0.0) if a > 0 else (np.inf, 0.0))
    a, b, c = line(P[n - 2], P[n - 1])
    V.append((0.0, c / b) if b > 0 else (0.0, np.inf))
    V = [v for v in V if np.isfinite(v[0]) and np.isfinite(v[1])]
    V = sorted(set(V))
    # lower-left convex hull of the upward closure: lower hull (monotone chain), then the part from the leftmost point down to
    # the lowest
    H = []
    for p in V:
        while len(H) >= 2 and (H[-1][0] - H[-2][0]) * (p[1] - H[-2][1]) - (H[-1][1] - H[-2][1]) * (p[0] - H[-2][0]) <= 0:
            H.pop()
        H.append(p)
    out = [H[0]]
    for p in H[1:]:
        if p[1] < out[-1][1]:
            out.append(p)
        else:
            break
    return out


# ------------------------------------------------------------------------------------------------ WPE-K: tangent cuts
def rays_cuts(Mb, Eo, Ei, RTS):
    """ray points and supporting cuts.  Mb: (n, m, d, d) upper-bound matrices (m pieces), Eo, Ei: (n, m, d) nonnegative diagonals.
    For each slope t: lam[t, i] = max over the pieces of lambda_max(D^-1/2 Mb D^-1/2), D = Eo + t Ei, and the cut (e_o, e_i, mm) of
    that piece's top eigenvector x = D^-1/2 y:  e_o = x' Eo x, e_i = x' Ei x, mm = x' Mb x.  For ANY vector x and every (A, B) with
    A Eo + B Ei - Mb PSD, A e_o + B e_i >= mm (lem: tangent cuts in WPE-K.md), with equality at the ray point when x is exact: the
    cut supports the admissible set there.  Returns lam (T, n), cuts (T, n, 3)."""
    n = Mb.shape[0]; T = len(RTS)
    lam = np.zeros((T, n)); cuts = np.zeros((T, n, 3))
    for q, t in enumerate(RTS):
        s = 1 / np.sqrt(Eo + t * Ei)
        w, v = np.linalg.eigh(s[..., :, None] * Mb * s[..., None, :])
        top = w[..., -1]                                   # (n, m)
        k = np.argmax(top, axis=1)
        y = v[np.arange(n), k, :, -1]                      # (n, d)
        x = y * s[np.arange(n), k]
        Mk = Mb[np.arange(n), k]
        e_o = np.sum(Eo[np.arange(n), k] * x * x, -1); e_i = np.sum(Ei[np.arange(n), k] * x * x, -1)
        mm = np.einsum('nd,nde,ne->n', x, Mk, x)
        nrm = e_o + e_i
        cuts[q] = np.stack([e_o / nrm, e_i / nrm, mm / nrm], -1)
        lam[q] = np.maximum(top[np.arange(n), k], 0)
    return lam, cuts


def ray_points_cuts(P, pu, pv, N, mu_exact, RTS, blk=300):
    """ray_points with the tangent cuts (rays_cuts), on the stub's interpolants at points (one piece per x node)"""
    from ratetest import mbar
    names = set(P.names()); L = np.zeros((len(RTS), len(pu))); Cu = np.zeros((len(RTS), len(pu), 3))
    for s0 in range(0, len(pu), blk):
        sl = slice(s0, min(len(pu), s0 + blk))
        A = interp_points(P, pu[sl], pv[sl])
        Mb = mbar(lambda nm: A[nm], N, names, mu_exact)
        Eo = np.concatenate([np.stack([A['Eo_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([A['Ei_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        L[:, sl], Cu[:, sl] = rays_cuts(Mb, Eo, Ei, RTS)
        del Mb, Eo, Ei, A
    return L, Cu


def point_cuts_at(P, pu, pv, N, mu_exact, Ao, Ai, kap, kapp, blk=300):
    """WPE-K: at each point, lam = max over the x nodes of lambda_max(D^-1/2 M D^-1/2) on the stub's interpolants with
    D = (Ao + kap Ai) Eo + (Ai + kap' Ao) Ei (hat rates Ao, Ai read at the point), and the cut (e_o, e_i, mm)/(e_o + e_i) of
    the maximising node's top eigenvector: valid for every admissible pair at the point (tangent-cut lemma), violated by
    (Ao, Ai) where lam > 1.  Returns lam (n,), cuts (n, 3)."""
    from ratetest import mbar
    names = set(P.names()); lam = np.zeros(len(pu)); cu = np.zeros((len(pu), 3))
    for s0 in range(0, len(pu), blk):
        sl = slice(s0, min(len(pu), s0 + blk)); n = sl.stop - sl.start
        A = interp_points(P, pu[sl], pv[sl])
        Mb = mbar(lambda nm: A[nm], N, names, mu_exact)
        Eo = np.concatenate([np.stack([A['Eo_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        Ei = np.concatenate([np.stack([A['Ei_%d' % k] for k in range(4)], -1)] * (N + 1), -1)
        D = np.maximum((Ao[sl] + kap * Ai[sl])[:, None, None] * Eo + (Ai[sl] + kapp * Ao[sl])[:, None, None] * Ei, 1e-300)
        s = 1 / np.sqrt(D)
        w, v = np.linalg.eigh(s[..., :, None] * Mb * s[..., None, :])
        top = w[..., -1]; k = np.argmax(top, axis=1); r = np.arange(n)
        x = v[r, k, :, -1] * s[r, k]
        e_o = np.sum(Eo[r, k] * x * x, -1); e_i = np.sum(Ei[r, k] * x * x, -1)
        mm = np.einsum('nd,nde,ne->n', x, Mb[r, k], x); nrm = e_o + e_i
        cu[sl] = np.stack([e_o / nrm, e_i / nrm, mm / nrm], -1); lam[sl] = np.maximum(top[r, k], 0)
        del Mb, Eo, Ei, D, A
    return lam, cu


def tangent_rows(cuts_p, kap, kapp):
    """the rows (cfo, cfi, rhs) of 'cfo A_o + cfi A_i <= rhs' for one point or cell: -(e_o + kap' e_i) A_o - (kap e_o + e_i) A_i <= -mm"""
    out = []
    for e_o, e_i, mm in cuts_p:
        if mm <= 0:
            continue
        out.append((-(e_o + kapp * e_i), -(kap * e_o + e_i), -mm))
    return out
