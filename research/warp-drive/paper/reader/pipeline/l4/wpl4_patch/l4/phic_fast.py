"""PHI-C (work package C of SCOPE-R): upper bounds over cells of the numbers G^Phi_J(V) and G^Phi_(j')(V) of
lem:tl5-hfphi-residual (chapter 87), in the RIG engine (rig4l2: che's axis-regular chart, order-K Taylor-model jets).

What is bounded, per cell V' = [t] x [sigma] x [x] (global chart of cells.py, x-range inside [-1, 0] or [0, 1]) and per
element chart (t_el = (xi - m_i)/h_i, sigma_el = (v - m'_j)/h'_j), for every real word J in Gamma of length k <= kmax:

    sup over V' x S^3 of (sum_MN (Y^Phi_MN)^2)^(1/2),     Y^Phi_MN = sum_q sum_alpha z_(q,alpha) c^(q,alpha)_MN,

with c^(q,alpha)_MN = |sum_U a^U_alpha (L^(J\\U) W_q)(F^Phi_M, F^Phi_N)| exactly as the text forms it (the sum over U
inside |.|); and for each k the root over the words of length k at the point (G^Phi_(k)).  The sup over cells of an
element domain is G^Phi_J(V) of the text; the max over |J| <= 3 at mu = 1 is G^rho_ij.

How (each step an upper bound, so the result bounds the text's number):
 1. Lie derivatives along the COMPLEX single-mode letters (T, Z++, Z+-, Z-+, Z--) of the eight W_q, and the operator
    coefficients a_alpha of Z_U on functions of (u, v, x), in che's chart (TMK jets of order N = kmax, values order 0).
    A real word is the sum over its complex choices (lie5c's coefficients; K12, K34 as i m at the mode reached); the
    terms of one mode are ADDED (complex), so c^(q,alpha) at a phase is |sum_modes G_m e^(i m.phi)| <= sum_m |G_m|.
 2. The frame: F^Phi = (E+, E-, e_x, e_1, e_2).  In chart A the plane P = span(e_x, e_1) (span(e_x, e_2) in chart B)
    is singular at the axis; it is replaced by the k-unitary pair (eps, epsbar), eps = (e_x - i e_1) e^(-i phi1)/sqrt2,
    regular in che's chart.  For each (q, alpha) and mode the Frobenius norm of the components in a block of the frame
    is basis-independent, so the components of the text in a block with P are bounded by Minkowski's inequality in the
    block: (sum_(M in P) Y_aM^2)^(1/2) <= sum_(q,alpha) z |G(E_a, .)|_P (and likewise for the PP block).  The other
    blocks (E+, E-, e_2 in chart A) are the text's components.
 3. Values over the cell: the TMK values are turned into balls (centre +- spread, cells' range enclosures) and the
    products, the sum over U and the complex combinations are formed in ball arithmetic with the rounding bounded.
    The weights z (functions of (u, v)) enter by their sup over the cell; p^(i) by the sup over the cell's (u, v) times
    the WHOLE x-range (-1, 1), as the text defines it.
 4. J = (): the closed form of (a), interval-evaluated.  Top terms of Delta_i (|alpha| = k): min(a3+1, 2) p^(i)_alpha
    |a_alpha(J)| rho^-1 e^(-2P_i) in the (e_i, e_i) slot, as the proof of (a).
The background is cells.Background(seed) (g0's appC*_R528 approximants): provisional, see NOTES F1."""
import sys, os, math, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'eng'))
import tmk as TK
import ball as BL
from ball import Ball, U as UR, ETA
import bjet as BJ
from bjet import BJet
import cells as CL
import cells3 as C3
import che as CH
from che import Ten, mul, add, smul, tr, charge

SQ2 = math.sqrt(2.0)
SGN = [None, (1, 1), (1, -1), (-1, 1), (-1, -1)]        # complex letters 1..4; 0 = T
LIDX = {(1, 1): 1, (1, -1): 2, (-1, 1): 3, (-1, -1): 4}
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']    # gres5's order of the real letters
CRE = {'K13': np.array([1, 1, 1, 1]) / 4, 'K14': np.array([1, -1, 1, -1]) / 4j,
       'K23': np.array([1, 1, -1, -1]) / 4j, 'K24': np.array([-1, 1, 1, -1]) / 4}   # lie5c / che (exact dyadics)
CIJ = [(i, j) for i in range(5) for j in range(i, 5)]  # frame (E+, E-, eps, epsbar, f) components, M <= N
CPOS = {c: n for n, c in enumerate(CIJ)}
FMODE1 = [0, 0, -1, 1, 0]                               # first mode component of the frame vectors
# blocks: (name, components, multiplicity in sum_MN, weights inside the block)
BLOCKS = [('++', [(0, 0)], 1, [1]), ('--', [(1, 1)], 1, [1]), ('ff', [(4, 4)], 1, [1]),
          ('+-', [(0, 1)], 2, [1]), ('+f', [(0, 4)], 2, [1]), ('-f', [(1, 4)], 2, [1]),
          ('+P', [(0, 2), (0, 3)], 2, [1, 1]), ('-P', [(1, 2), (1, 3)], 2, [1, 1]), ('fP', [(2, 4), (3, 4)], 2, [1, 1]),
          ('PP', [(2, 2), (2, 3), (3, 3)], 1, [1, 2, 1])]
BMULT = np.array([b[2] for b in BLOCKS], float)
BPP, BFF = 9, 2
ADY = os.environ.get('PHIC_ADY', '1') != '0'          # PHI-F: see stage1's adfs


def basisN(N):
    return BJ.basis(N)[0]


def _pick_cells(a, b):
    """PHI-F item 1: two jets a, b (TMK coefficients, the cell on the last axis) that enclose the same function on every
    cell; per cell the one whose Taylor-model remainders, summed over the jet's coefficients, are smaller (ties: b).
    Any per-cell choice of a whole model is an enclosure of the function on that cell.  Returns (jet, took_b (nc,))."""
    if a is None:
        nc = b.c.rad.shape[-1]
        return b, np.ones(nc, bool)
    if b is None:                       # R-PHI-F: the R^-1 form failed on some cell
        nc = a.c.rad.shape[-1]
        return a, np.zeros(nc, bool)
    assert a.N == b.N and a.c.c.shape == b.c.c.shape
    nc = a.c.rad.shape[-1]
    ra = np.asarray(a.c.rad).reshape(-1, nc).sum(axis=0); rb = np.asarray(b.c.rad).reshape(-1, nc).sum(axis=0)
    tb = ~(ra < rb)
    c = np.where(tb, b.c.c, a.c.c); r = np.where(tb, b.c.rad, a.c.rad)
    return BJet(TK.TMK(c, r), a.N), tb


def ball_jet(F):
    """PHI-F item 3: a jet with TMK coefficients -> the jet with Ball coefficients that contain each TMK's range over the
    cell (TMK.to_ball: c_0 +- the inflated spread); jets with Ball coefficients are returned as they are"""
    return BJet(F.c.to_ball(), F.N) if isinstance(F.c, TK.TMK) else F


def ball_ten(A):
    return Ten(A.sl, A.k, {I: ball_jet(F) for I, F in A.c.items()}, A.N)


def tile_jet(F, nc, reps):
    """a jet with Ball coefficients over nc cells -> the same jet repeated reps times along the cell axis (reps * nc)"""
    if reps == 1:
        return F
    c = F.c
    sh = (c.shape[0], nc)
    m = np.broadcast_to(c.mid, sh); r = np.broadcast_to(c.rad, sh)
    return BJet(Ball(np.concatenate([m] * reps, axis=-1), np.concatenate([r] * reps, axis=-1)), F.N)


def stack_ten(As, nc):
    """PHI-F (PHIC_STACKQ): tensors of the same slots, mode and order with Ball coefficients over nc cells, one per q ->
    one tensor over len(As) * nc columns (q-major), its components the union, a component a q lacks being exactly 0"""
    A0 = As[0]
    assert all(A.sl == A0.sl and A.k == A0.k and A.N == A0.N for A in As)
    keys = sorted(set().union(*[set(A.c) for A in As]))
    out = {}
    for I in keys:
        ms, rs = [], []
        L = None
        for A in As:
            F = A.c.get(I)
            if F is not None:
                L = F.c.shape[0]
        for A in As:
            F = A.c.get(I)
            if F is None:
                ms.append(np.zeros((L, nc))); rs.append(np.zeros((L, nc)))
            else:
                assert F.c.shape[0] == L
                ms.append(np.broadcast_to(F.c.mid, (L, nc))); rs.append(np.broadcast_to(F.c.rad, (L, nc)))
        out[I] = BJet(Ball(np.concatenate(ms, axis=-1), np.concatenate(rs, axis=-1)), A0.N)
    return Ten(A0.sl, A0.k, out, A0.N)


class BallView:
    """PHI-F item 3: the quantities of a Side that the Lie derivatives along the letters and the frame contraction use
    (che.Chart.lie / der / tmul / Xpow, Side.frame_comps), each TMK coefficient replaced by the Ball of its range over the
    cell.  Ball arithmetic on these (che's operations are written for any coefficient type) is the natural interval
    extension of the same polynomial operations, so at every point of the cell its results contain the exact values.
    reps > 1 (PHIC_STACKQ): every jet repeated reps times along the cell axis, for tensors stacked by stack_ten."""

    def __init__(self, Sd, reps=1):
        C = Sd.C
        nc = Sd.one.c.c.shape[-1] if hasattr(Sd.one.c, 'c') else Sd.one.c.shape[-1]
        tj = lambda F: tile_jet(ball_jet(F), nc, reps)
        Cb = object.__new__(CH.Chart)
        Cb.N = C.N; Cb.side = C.side; Cb.check = False
        Cb.xp1 = tj(C.xp1)
        Cb.Xp = [None] + [tj(X) for X in C.Xp[1:]]
        self.C = Cb
        self.Y = [Ten(Y.sl, Y.k, {I: tj(F) for I, F in Y.c.items()}, Y.N) for Y in Sd.Y]
        self.dY = [{key: (tj(F), q) for key, (F, q) in d.items()} for d in Sd.dY]
        self.frame0 = [{I: tj(F) for I, F in f.items()} for f in Sd.frame0]
        self.frame = Sd.frame                       # only the modes .k are read
        self.one = tj(Sd.one)


# ------------------------------------------------------------------ chart fields
class Side:
    """the quantities of one chart side on a batch of cells: che.Chart plus the fields, the eight W_q, the frame"""

    def __init__(self, F, Ut, Xt, N, side, mutant=None):
        self.side = side; self.N = N; self.mutant = mutant
        C = CH.Chart(F, Ut, Xt, N, side=side)
        self.C = C
        F = dict(F)
        if side == 'B':
            F = {'R': CH.reflect_x(F['R']), 'm': CH.reflect_x(F['n']), 'n': CH.reflect_x(F['m']), 'W': CH.reflect_x(F['W']),
                 's': -CH.reflect_x(F['s'])}
        R, m, n, W, s = (F[k] for k in ('R', 'm', 'n', 'W', 's'))
        x, xp1, om = C.x, C.xp1, C.om
        P = smul(smul(mul(xp1, m), 2.0) - mul(om, n), 1 / 3)
        Q = smul(smul(mul(om, n), 2.0) - mul(xp1, m), 1 / 3)
        Sf = P + Q
        Rsq = mul(R, R)
        one = CH.const_like(R, 1.0, N)
        # PHI-F item 1: PHIC_IRHO = 'r4' (the adopted copy's form, a TMK reciprocal of R^4), 'rinv4' (R-PHI-C's remedy,
        # sqrt72 (R^-1)^4, the reciprocal taken of R) or 'min' (the default: per cell, the one of the two models of the
        # same function rho^-1 whose remainders are smaller; both enclose rho^-1 on the cell, so either is a bound)
        irho_mode = os.environ.get('PHIC_IRHO', 'min')
        self.irho_pick = None
        if irho_mode == 'rinv4':   # R-PHI-C experiment (F3): rho^-1 = sqrt72 (R^-1)^4, the reciprocal taken of R
            iR = R.recip(); iR2 = mul(iR, iR); irho = smul(mul(iR2, iR2), math.sqrt(72.0))
        elif irho_mode == 'r4':
            irho = smul(mul(Rsq, Rsq).recip(), math.sqrt(72.0))
        elif irho_mode == 'min':
            try:                            # R-PHI-F n: either reciprocal may fail; min fails only if both do
                iR = R.recip(); iR2 = mul(iR, iR); irho_b = smul(mul(iR2, iR2), math.sqrt(72.0))
            except AssertionError:          # the TMK of R reaches 0 on some cell: the R^4 form everywhere
                irho_b = None
            try:
                irho_a = smul(mul(Rsq, Rsq).recip(), math.sqrt(72.0))
            except AssertionError:          # the TMK of R^4 reaches 0 on some cell: the R^-1 form everywhere
                irho_a = None
            if irho_a is None and irho_b is None:
                raise AssertionError('TMK recip: range contains 0 (both forms of rho^-1)')
            irho, self.irho_pick = _pick_cells(irho_a, irho_b)
        else:
            raise ValueError('PHIC_IRHO: r4, rinv4 or min')
        O2 = smul(W, 2.0).exp()
        eS = (-Sf).exp(); e2S = smul(Sf, -2.0).exp()
        w = mul(xp1, om); b = mul(w, s)
        self.one = one; self.irho = irho; self.w = w; self.s = s
        # 1-forms (chart coframe du, dv, dz, dzb, e^f = -i dphi2): dx = 2 (zb dz + z dzb)
        du = {(0,): one}; dv = {(1,): one}
        dx = {(2,): smul(one, 2.0), (3,): smul(one, 2.0)}
        dxb = {(0,): -b, (2,): smul(one, 2.0), (3,): smul(one, 2.0)}

        def sym(a, bb):
            out = {}
            for (i,), Fa in a.items():
                qa = charge('d', 0, (i,))
                for (j,), Fb in bb.items():
                    qb = charge('d', 0, (j,))
                    t = smul(C.tmul(Fa, qa, Fb, qb), 0.5)
                    out[(i, j)] = add(out.get((i, j)), t)
                    out[(j, i)] = add(out.get((j, i)), t)
            return out

        def scale(d, f):
            return {I: mul(f, F_) for I, F_ in d.items()}

        def addd(*ds):
            out = {}
            for d in ds:
                for I, F_ in d.items():
                    out[I] = add(out.get(I), F_)
            return out
        Wq = [None] * 8
        Wq[0] = {(1, 1): irho}
        Wq[1] = scale(sym(du, dv), smul(mul(O2, irho), 4.0))
        Wq[2] = {(0, 0): smul(mul(mul(O2, O2), irho), 4.0)}
        Wq[3] = scale(sym(dv, dxb), mul(mul(R, eS), irho))
        Wq[4] = scale(sym(du, dxb), smul(mul(mul(mul(O2, R), eS), irho), 2.0))
        iom = om.recip()
        g4 = {(2, 2): smul(iom, 2.0), (3, 3): smul(iom, 2.0), (2, 3): mul(3.0 - x, iom), (3, 2): mul(3.0 - x, iom),
              (4, 4): smul(om, -2.0)}                                        # 4 gamma_0
        W5 = addd(g4, scale(sym(du, dx), smul(s, -2.0)), {(0, 0): mul(w, mul(s, s))})
        Wq[5] = scale(W5, smul(mul(mul(Rsq, e2S), irho), 0.25))
        pre = smul(mul(Rsq, irho), 2.0)
        Wz = scale({(2, 2): smul(one, -0.25), (3, 3): smul(one, -0.25), (2, 3): smul(xp1, 0.125), (3, 2): smul(xp1, 0.125)}, pre)
        Wf = scale({(4, 4): smul(mul(om, om), -0.25)}, pre)
        Wq[6], Wq[7] = (Wz, Wf) if side == 'A' else (Wf, Wz)
        if mutant == 'drop_W5':
            Wq[5] = {(0, 0): smul(one, 0.0)}
        self.W = [Ten('dd', (0, 0), {I: F_ for I, F_ in Wq[q].items()}, N) for q in range(8)]
        # the frame (E+, E-, eps, epsbar, f), k-unitary
        r2i = 1 / SQ2
        Ep = {I: smul(add(C.E0.c[I], C.E1.c.get(I)), r2i) for I in C.E0.c}
        Em = {I: smul(add(C.E0.c[I], -C.E1.c[I] if I in C.E1.c else None), r2i) for I in C.E0.c}
        Cc = smul(C.g.c[(2, 2)], 0.25)
        RP = mul(R, P.exp())
        D = mul(RP, RP) + smul(mul(xp1, Cc), 8.0)
        sD = D.sqrt()
        ez = smul(sD.recip() + RP.recip(), r2i)
        ezb = smul(mul(Cc, mul(mul(RP, sD), RP + sD).recip()), -8.0 * SQ2)
        if mutant == 'drop_epszb':
            ezb = smul(ezb, 0.0)
        e2Q = smul(Q, 2.0).exp()
        ef = smul(mul(mul(Rsq, om), e2Q), 0.5).sqrt().recip()
        self.frame = [Ten('u', (0, 0), Ep, N), Ten('u', (0, 0), Em, N), Ten('u', (-1, 0), {(2,): ez, (3,): ezb}, N),
                      Ten('u', (1, 0), {(3,): ez, (2,): ezb}, N), Ten('u', (0, 0), {(4,): ef}, N)]
        self.frame0 = [{I: tr(F_, 0) for I, F_ in V.c.items()} for V in self.frame]
        # the fields of the letters (complex): 0 = T, 1..4 = Z_s; and zeta_r: the coefficients of the letter on mode-0
        # functions of (u, v, x) of the chart: T -> (c, 1, c b) at (u, v, x); Z_s -> Z_s(x) = -4 r2 z^(s1)
        self.Y = [C.T] + [C.field_Z(*SGN[k]) for k in range(1, 5)]
        self.dY = [C.dvec(Y) for Y in self.Y]
        cb = mul(C.c_, b)
        self.zeta = [{0: (C.c_, 0), 1: (one, 0), 2: (cb, 0)}] + \
                    [{2: (smul(C.r2, -4.0), SGN[k][0])} for k in range(1, 5)]
        # scalars for the closed form of J = () and the top terms
        self.T2 = smul(mul(C.c_, O2), 4.0)                                   # |T|^2 = 4 c Omega^2
        self.Xb = smul(xp1, 0.5)                                            # (1+x)/2 = |z|^2

    # tagged contraction of a symmetric 2-tensor's order-0 values with the frame: 15 (F, q)
    def frame_comps(self, A):
        C = self.C
        A0 = {I: tr(F_, 0) for I, F_ in A.c.items()}
        out = []
        cache = {}
        for M in range(5):
            VM = self.frame0[M]; kM = self.frame[M].k
            B = {}
            for (i, j), Fa in A0.items():
                qa = charge('dd', A.k[0], (i, j))
                Fv = VM.get((i,))
                if Fv is None:
                    continue
                qv = charge('u', kM[0], (i,))
                t = C.tmul(Fa, qa, Fv, qv)
                if j in B:
                    assert B[j][1] == qa + qv
                    B[j] = (add(B[j][0], t), B[j][1])
                else:
                    B[j] = (t, qa + qv)
            cache[M] = B
        for (M, N_) in CIJ:
            B = cache[M]; VN = self.frame0[N_]; kN = self.frame[N_].k
            acc = None; qq = None
            for j, (Fb, qb) in B.items():
                Fv = VN.get((j,))
                if Fv is None:
                    continue
                qv = charge('u', kN[0], (j,))
                t = C.tmul(Fb, qb, Fv, qv)
                if acc is None:
                    acc, qq = t, qb + qv
                else:
                    assert qq == qb + qv
                    acc = add(acc, t)
            qexp = A.k[0] + self.frame[M].k[0] + self.frame[N_].k[0]
            if acc is None:
                acc = smul(tr(self.one, 0), 0.0); qq = qexp
            assert qq == qexp, (qq, qexp)
            out.append(acc)
        return out


def tball(F):
    """an order-0 BJet with TMK (or Ball) coefficient -> (mid, rad) arrays over the batch"""
    c = F.c[0]
    if isinstance(c, TK.TMK):
        b = c.to_ball()
    else:
        b = c
    return np.asarray(b.mid, float), np.asarray(b.rad, float)


def tlin(F):
    """an order-0 BJet with TMK coefficient -> (mid, lin (3, nc), rad): the first-order Taylor model over the cell in the
    TMK's variables delta in [-1, 1]^3 (t, sigma, x); rad bounds the terms of degree >= 2 and the remainder"""
    c = F.c[0]
    if isinstance(c, TK.TMK):
        cc = np.asarray(c.c, float)
        mid = cc[0].copy()
        lin = cc[1:4].copy() if cc.shape[0] >= 4 else np.zeros((3,) + mid.shape)
        hi = np.abs(cc[4:]).sum(axis=0) + np.asarray(c.rad, float)
        return mid, lin, hi * (1 + 2 * (cc.shape[0] + 2) * UR) + ETA
    b = c
    mid = np.asarray(b.mid, float)
    return mid, np.zeros((3,) + mid.shape), np.asarray(b.rad, float)


# ------------------------------------------------------------------ stage 1: complex words
def complex_words(kmax):
    return {k: list(itertools.product(range(5), repeat=k)) for k in range(kmax + 1)}


def stage1(Sd, kmax, timing, lin=False, deep=None):
    """frame components (balls) of L^w W_q for every complex word w, |w| <= kmax, and the operator coefficients
    a_alpha(v) (balls) for every complex word v, |v| <= kmax.
    PHI-F item 3 (deep = n0, an integer >= 1; None = off, the adopted copy): the words of length >= n0 are not built in
    Taylor-model arithmetic: the word of length n0 - 1 is turned into Balls over the cell (ball_ten) and its Lie
    derivatives along the letters and their frame components are formed in Ball arithmetic (BallView).  Their models
    are then order 0 (mid +- rad, no linear part), which encloses them on the cell (lemma in PHI-F.md)."""
    C = Sd.C; N = Sd.N
    t0 = time.time(); c0 = time.process_time()
    CW = complex_words(kmax)
    nc = Sd.one.c.shape[-1] if not hasattr(Sd.one.c, 'c') else Sd.one.c.c.shape[-1]
    Lmid = {k: np.zeros((len(CW[k]), 8, 15, nc)) for k in CW}
    Lrad = {k: np.zeros((len(CW[k]), 8, 15, nc)) for k in CW}
    Llin = {k: np.zeros((3, len(CW[k]), 8, 15, nc)) for k in CW} if lin else None
    wid = {k: {w: i for i, w in enumerate(CW[k])} for k in CW}
    BV = BallView(Sd) if (deep is not None and deep <= kmax) else None
    stackq = BV is not None and os.environ.get('PHIC_STACKQ', '1') != '0'
    roots = {}
    for q in range(8):
        def dfs(w, A, ball=False):
            k = len(w)
            comps = Side.frame_comps(BV, A) if ball else Sd.frame_comps(A)
            for c, F_ in enumerate(comps):
                if lin and not ball:
                    m_, l_, r_ = tlin(F_)
                    Llin[k][:, wid[k][w], q, c] = l_
                else:
                    m_, r_ = tball(F_)                      # a Ball word: mid +- rad, linear part 0
                Lmid[k][wid[k][w], q, c] = m_; Lrad[k][wid[k][w], q, c] = r_
            if k == kmax:
                return
            if BV is not None and k + 1 >= deep:
                Ab = A if ball else ball_ten(A)
                if stackq and not ball:             # the Ball part for all eight q at once, below
                    roots.setdefault(w, [None] * 8)[q] = Ab
                    return
                for L in range(5):
                    dfs((L,) + w, BV.C.lie(BV.Y[L], Ab, BV.dY[L]), True)
            else:
                for L in range(5):
                    dfs((L,) + w, C.lie(Sd.Y[L], A, Sd.dY[L]))
        dfs((), Sd.W[q])
    if roots:
        # PHIC_STACKQ (the default with deep): the eight q's Ball words in one pass, the tensors of the eight q stacked
        # along the cell axis (stack_ten); Ball arithmetic is elementwise along that axis, so each q's columns are the
        # same operations on the same numbers as alone, except that a component one q lacks takes part as an exact 0
        BVs = BallView(Sd, reps=8)

        def sdfs(w, A):
            k = len(w)
            for c, F_ in enumerate(Side.frame_comps(BVs, A)):
                m_, r_ = tball(F_)
                if Sd.mutant == 'ball_scramble':    # R-PHI-F negative control: the stacked columns read cell-major
                    Lmid[k][wid[k][w], :, c] = np.broadcast_to(m_, (8 * nc,)).reshape(nc, 8).T
                    Lrad[k][wid[k][w], :, c] = np.broadcast_to(r_, (8 * nc,)).reshape(nc, 8).T
                    continue
                Lmid[k][wid[k][w], :, c] = np.broadcast_to(m_, (8 * nc,)).reshape(8, nc)
                Lrad[k][wid[k][w], :, c] = np.broadcast_to(r_, (8 * nc,)).reshape(8, nc)
            if k == kmax:
                return
            for L in range(5):
                sdfs((L,) + w, BVs.C.lie(BVs.Y[L], A, BVs.dY[L]))
        for w, Abs in roots.items():
            assert all(A_ is not None for A_ in Abs)
            As = stack_ten(Abs, nc)
            for L in range(5):
                sdfs((L,) + w, BVs.C.lie(BVs.Y[L], As, BVs.dY[L]))
    t1 = time.time(); c1 = time.process_time()
    # operators: A(v) = {alpha: (F, q)}; A(L v) = Y_L A(v) + sum_r zeta_r(L) A(v)[alpha - e_r]
    idx = basisN(kmax); NA = len(idx); apos = {a: i for i, a in enumerate(idx)}
    Amid = {k: np.zeros((len(CW[k]), NA, nc)) for k in CW}
    Arad = {k: np.zeros((len(CW[k]), NA, nc)) for k in CW}
    Alin = {k: np.zeros((3, len(CW[k]), NA, nc)) for k in CW} if lin else None

    def adfs(v, Av, mode):
        k = len(v)
        for a, (F_, q_) in Av.items():
            if lin:
                m_, l_, r_ = tlin(tr(F_, 0))
                Alin[k][:, wid[k][v], apos[a]] = l_
            else:
                m_, r_ = tball(tr(F_, 0))
            Amid[k][wid[k][v], apos[a]] = m_; Arad[k][wid[k][v], apos[a]] = r_
        if k == kmax:
            return
        for L in range(5):
            mL = (0, 0) if L == 0 else SGN[L]
            mode2 = (mode[0] + mL[0], mode[1] + mL[1])
            new = {}
            for a, (F_, q_) in Av.items():
                if F_.N >= 1:
                    # PHI-F: for a scalar (A.sl = '') che.Chart.lie never reads dY, so passing the letter's stored dY
                    # instead of None (which makes lie recompute dvec(Y) every call) changes no number; PHIC_ADY=0 is the
                    # adopted copy's call
                    T_ = C.lie(Sd.Y[L], Ten('', mode, {(): F_}, F_.N), Sd.dY[L] if ADY else None)
                    G_ = T_.c.get(())
                    if G_ is not None:
                        new[a] = (add(new[a][0], G_), q_ + mL[0]) if a in new else (G_, q_ + mL[0])
                for r, (Fz, qz) in Sd.zeta[L].items():
                    b = list(a); b[r] += 1; b = tuple(b)
                    if sum(b) > kmax:
                        continue
                    t = C.tmul(Fz, qz, F_, q_)
                    if b in new:
                        assert new[b][1] == qz + q_
                        new[b] = (add(new[b][0], t), new[b][1])
                    else:
                        new[b] = (t, qz + q_)
            for a in new:
                assert new[a][1] == mode2[0]
            adfs((L,) + v, new, mode2)
    adfs((), {(0, 0, 0): (Sd.one, 0)}, (0, 0))
    timing['stage1_W'] = t1 - t0; timing['stage1_A'] = time.time() - t1
    timing['cpu_stage1_W'] = c1 - c0; timing['cpu_stage1_A'] = time.process_time() - c1
    return dict(Lmid=Lmid, Lrad=Lrad, Amid=Amid, Arad=Arad, Llin=Llin, Alin=Alin, CW=CW, wid=wid, idx=idx)


# ------------------------------------------------------------------ real words
def expand(word, side):
    """the real word (letters of RL, applied right to left) over the complex choices of the chart side:
    list of (complex coefficient, complex word, mode).  Chart B: Z_(s1 s2) = -Z'_(s2 s1), K12 -> i m'_2, K34 -> i m'_1."""
    terms = [(1 + 0j, (), (0, 0))]
    for L in reversed(word):
        new = []
        for (c, w, m) in terms:
            if L == 'T':
                new.append((c, (0,) + w, m))
            elif L in ('K12', 'K34'):
                ax = (0 if L == 'K12' else 1) if side == 'A' else (1 if L == 'K12' else 0)
                if m[ax]:
                    new.append((c * 1j * m[ax], w, m))
            else:
                for kk in range(4):
                    s = SGN[kk + 1]
                    if side == 'A':
                        cc = CRE[L][kk]; s2 = s
                    else:
                        cc = -CRE[L][kk]; s2 = (s[1], s[0])
                    new.append((c * cc, (LIDX[s2],) + w, (m[0] + s2[0], m[1] + s2[1])))
        terms = new
    return terms


_EXP = {}


def expansion_matrix(k, side):
    """rows (J, mode) for the real words of length k; complex coefficient matrix over the complex words of lengths
    0..k (a Cartan letter is a factor, so a real word of length k expands into complex words of length <= k),
    concatenated by length in itertools.product order"""
    key = (k, side)
    if key in _EXP:
        return _EXP[key]
    CWall = [w for n in range(k + 1) for w in itertools.product(range(5), repeat=n)]
    wid = {w: i for i, w in enumerate(CWall)}
    rows = {}; R_, C_, V_ = [], [], []
    for J, word in enumerate(itertools.product(RL, repeat=k)):
        acc = {}
        for (c, w, m) in expand(word, side):
            r = rows.setdefault((J, m), len(rows))
            acc[(r, wid[w])] = acc.get((r, wid[w]), 0) + c
        for (r, cidx), c in acc.items():
            if c != 0:
                R_.append(r); C_.append(cidx); V_.append(c)
    from scipy.sparse import csr_matrix
    nr = len(rows)
    M = csr_matrix((np.array(V_, complex), (R_, C_)), shape=(nr, len(CWall)))
    rowJ = np.zeros(nr, int); rowm1 = np.zeros(nr, int); rowm2 = np.zeros(nr, int)
    for (J, m), r in rows.items():
        rowJ[r] = J; rowm1[r] = m[0]; rowm2[r] = m[1]
    _EXP[key] = (M, abs(M), rowJ, rowm1, rowm2)
    return _EXP[key]


# ------------------------------------------------------------------ weights
def xi_derivs_ball(ulo, uhi, a=CL.CHART.a):
    """balls of xi^(k)(u), k = 1..4, xi = arsinh((u+1)/a), over [ulo, uhi] (y = u + 1 < 0 here)"""
    y = Ball(0.5 * (ulo + uhi) + 1.0, 0.5 * (uhi - ulo) * (1 + 4 * UR) + 4 * UR * (np.abs(ulo) + np.abs(uhi)) + ETA)
    a2 = a * a
    r = y * y + a2
    ir = r.recip(); sr = r.sqrt(); isr = sr.recip()
    d1 = isr
    d2 = (-y) * isr * ir
    d3 = (y * y * 2.0 - a2) * isr * ir * ir
    d4 = (y * y * y * (-6.0) + y * (9.0 * a2)) * isr * ir * ir * ir
    return [None, d1, d2, d3, d4]


def n_sup(ulo, uhi, h, hv, mu, kmax):
    """sup over the cell's u-range of n_alpha (pointwise in the text), every alpha with |alpha| <= kmax: (NA, nc)"""
    d = xi_derivs_ball(ulo, uhi)
    d = [None] + [d[k] * (1.0 / h) for k in range(1, 5)]
    sq = lambda b: b * b
    tab = {(0, 0): None, (1, 1): d[1], (2, 1): d[2], (2, 2): sq(d[1]), (3, 1): d[3], (3, 2): d[1] * d[2] * 3.0,
           (3, 3): sq(d[1]) * d[1], (4, 1): d[4], (4, 2): sq(d[2]) * 3.0 + d[1] * d[3] * 4.0,
           (4, 3): sq(d[1]) * d[2] * 6.0, (4, 4): sq(sq(d[1]))}
    idx = basisN(kmax)
    out = np.zeros((len(idx), len(ulo)))
    for ia, al in enumerate(idx):
        if al[0] == 0:
            acc = np.ones(len(ulo))
        else:
            acc = np.zeros(len(ulo))
            for b_ in range(1, al[0] + 1):
                acc = acc + mu ** ((al[0] - b_) / 2) * tab[(al[0], b_)].absup()
        out[ia] = acc * (1.0 / abs(hv)) ** al[1]
    return out * (1 + 64 * UR) + ETA


def p_tables(bg, tsboxes, N, npieces=32):
    """for each (t, sigma)-box: sup over the box's (u, v) times x in [-1, 1] of |d^delta e^(2P)|, |d^delta e^(2Q)|,
    |d^delta e^(-2S)|, |delta| <= N (the suprema of p^(i)_gamma, which the text takes over all -1 < x < 1)"""
    xs = np.linspace(-1, 1, npieces + 1)
    cells = []
    for (t0, t1, s0, s1) in tsboxes:
        for i in range(npieces):
            cells.append([[t0, t1], [s0, s1], [xs[i], xs[i + 1]]])
    cells = np.array(cells, float)
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    x = BJet.var(2, Xt, N); xp1 = x + 1.0; om = 1.0 - x
    m, n = F['m'], F['n']
    P = smul(smul(mul(xp1, m), 2.0) - mul(om, n), 1 / 3)
    Q = smul(smul(mul(om, n), 2.0) - mul(xp1, m), 1 / 3)
    e2P = smul(P, 2.0).exp(); e2Q = smul(Q, 2.0).exp(); em2S = smul(P + Q, -2.0).exp()
    idx = basisN(N)
    out = {}
    for name, f in (('P', e2P), ('Q', e2Q), ('S', em2S)):
        arr = np.zeros((len(idx), len(tsboxes)))
        for ia, a in enumerate(idx):
            v = f.deriv_value(a)
            ub = v.absup() if hasattr(v, 'absup') else v.absup()
            arr[ia] = np.asarray(ub).reshape(len(tsboxes), npieces).max(axis=1)
        out[name] = arr
    return out


def p_sup(ptab, nsup, mu, kmax):
    """p^(i)_gamma (i = 1, 2) from the tables and n_gamma' (sups over the cell): (2, NA, nc)"""
    idx = basisN(kmax); pos = {a: i for i, a in enumerate(idx)}
    nc = nsup.shape[1]
    out = np.zeros((2, len(idx), nc))
    for ig, g in enumerate(idx):
        for ip, gp in enumerate(idx):
            if all(gp[r] <= g[r] for r in range(3)):
                dg = (g[0] - gp[0], g[1] - gp[1], g[2] - gp[2])
                cb = math.comb(g[0], gp[0]) * math.comb(g[1], gp[1]) * math.comb(g[2], gp[2])
                f = cb * mu ** (sum(dg) / 2)
                for i_, nm in enumerate('PQ'):
                    out[i_, ig] += f * (ptab[nm][pos[dg]] + ptab['S'][pos[dg]]) * nsup[ip]
    return out * (1 + 64 * UR) + ETA


# ------------------------------------------------------------------ stage 2
def _subsets(k, m):
    return list(itertools.combinations(range(k), m))


def stage2(S1, Sd, kmax, kmin, mu, nsup, psup, timing, Xlo, Xhi, rhoP, mutant=None, keep=None):
    """per cell and per word length k in [kmin, kmax]: Y_b(J) bounds, G_J bounds, G_(k) bound"""
    t0 = time.time()
    Lmid, Lrad, Amid, Arad = S1['Lmid'], S1['Lrad'], S1['Amid'], S1['Arad']
    idx = S1['idx']; NA = len(idx)
    alen = np.array([sum(a) for a in idx]); a3 = np.array([a[2] for a in idx])
    apos = {a: i for i, a in enumerate(idx)}
    aplus = np.array([apos.get((a[0], a[1], a[2] + 1), -1) for a in idx])
    nc = Lmid[0].shape[-1]
    # charges of the frame components for a word of first mode m1: m1 + off_c
    off = np.array([FMODE1[M] + FMODE1[N_] for (M, N_) in CIJ])
    m1w = {k: np.array([sum(SGN[L][0] for L in w if L) for w in itertools.product(range(5), repeat=k)]) for k in range(kmax + 1)}
    Xmax = Xhi
    res = {}
    Xm_n, Xr_n = {}, {}
    for kk in range(0, kmax + 1):
        CWk = list(itertools.product(range(5), repeat=kk))
        nw = len(CWk)
        # X_w^(q,alpha)_c = sum_U a_alpha(w_U) (L^(w\\U) W_q)_c   (balls; per cell), w complex of length kk
        Xm = np.zeros((nw, NA, 8, 15, nc)); Xr = np.zeros((nw, NA, 8, 15, nc)); Xa = np.zeros((nw, NA, 8, 15, nc))
        for m in range(0, kk + 1):
            n = kk - m
            for Us in _subsets(kk, m):
                cpos = [p for p in range(kk) if p not in Us]
                vi = np.array([S1['wid'][m][tuple(w[p] for p in Us)] for w in CWk])
                ui = np.array([S1['wid'][n][tuple(w[p] for p in cpos)] for w in CWk])
                am = Amid[m][vi]; ar = Arad[m][vi]                              # (nw, NA, nc)
                lm = Lmid[n][ui]; lr = Lrad[n][ui]                              # (nw, 8, 15, nc)
                qa = m1w[m][vi]                                                  # (nw,)
                ql = m1w[n][ui][:, None] + off[None, :]                          # (nw, 15)
                # X^min(|qa|,|ql|) where the charges have opposite signs
                ex = np.where(qa[:, None] * ql < 0, np.minimum(np.abs(qa)[:, None], np.abs(ql)), 0)   # (nw, 15)
                fl = Xlo[None, None, :] ** ex[:, :, None]; fh = Xhi[None, None, :] ** ex[:, :, None]
                fm = 0.5 * (fl + fh); fr = 0.5 * (fh - fl) + 8 * UR * fh             # ball of X^e (X >= 0, monotone)
                pm = am[:, :, None, None, :] * lm[:, None, :, :, :]
                pr = np.abs(am)[:, :, None, None, :] * lr[:, None] + ar[:, :, None, None, :] * (np.abs(lm) + lr)[:, None]
                pr = pr + 4 * UR * np.abs(pm)
                # times the X-ball
                pm2 = pm * fm[:, None, None, :, :]
                pr2 = (pr * (fm + fr)[:, None, None, :, :] + np.abs(pm) * fr[:, None, None, :, :]) + 4 * UR * np.abs(pm2)
                Xm += pm2; Xr += pr2; Xa += np.abs(pm2)
        Xr = Xr + 4 * (2 ** kk + 2) * UR * Xa
        Xm_n[kk] = Xm; Xr_n[kk] = Xr
    for k in range(kmin, kmax + 1):
        if k == 0:
            continue
        Xm = np.concatenate([Xm_n[n] for n in range(k + 1)]); Xr = np.concatenate([Xr_n[n] for n in range(k + 1)])
        nw = Xm.shape[0]
        # real words: rows (J, mode); complex combination of the X_w; |.| and blocks; sum over modes and (q, alpha)
        M, Mabs, rowJ, rowm1, rowm2 = expansion_matrix(k, Sd.side)
        nJ = 7 ** k
        # weights z per (alpha, q): q < 6 all alpha <= k; q = 6, 7 only |alpha| < k (lower Delta form)
        Z = np.zeros((NA, 8, nc))
        for ia in range(NA):
            if alen[ia] > k:
                continue
            Z[ia, :6] = mu ** ((k - alen[ia]) / 2) * nsup[ia]
            if alen[ia] < k:
                for i_ in range(2):
                    Z[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2) / (a3[ia] + 1) * psup[i_, aplus[ia]]
        if mutant == 'drop_q5':
            Z[:, 5] = 0.0
        Y = np.zeros((nJ, len(BLOCKS), nc))
        Xm2 = Xm.reshape(nw, -1); Xr2 = Xr.reshape(nw, -1); Xa2 = np.abs(Xm).reshape(nw, -1)
        CH_ = 4096
        for r0 in range(0, M.shape[0], CH_):
            r1 = min(M.shape[0], r0 + CH_)
            Gm = (M[r0:r1] @ Xm2).reshape(r1 - r0, NA, 8, 15, nc)
            Gr = (Mabs[r0:r1] @ Xr2 + (8 * nw + 8) * UR * (Mabs[r0:r1] @ Xa2)).reshape(r1 - r0, NA, 8, 15, nc)
            G = (np.abs(Gm) * (1 + 4 * UR) + Gr)                                  # |G_c| per (row, alpha, q, c, cell)
            # the |z|^|q| = X^(|q|/2) factor of each component (charge = m1 + off_c)
            qc = np.abs(rowm1[r0:r1, None] + off[None, :])                       # (rows, 15)
            zf = Xmax[None, None, :] ** (0.5 * qc[:, :, None])                   # (rows, 15, nc)
            G = G * zf[:, None, None, :, :] * (1 + 8 * UR)
            B = np.zeros((r1 - r0, NA, 8, len(BLOCKS), nc))
            for ib, (nm, comps, mult, wts) in enumerate(BLOCKS):
                if len(comps) == 1:
                    B[:, :, :, ib] = G[:, :, :, CPOS[comps[0]]]
                else:
                    acc = 0.0
                    for c_, wt in zip(comps, wts):
                        acc = acc + wt * G[:, :, :, CPOS[c_]] ** 2
                    B[:, :, :, ib] = np.sqrt(acc * (1 + 16 * UR)) * (1 + 4 * UR)
            contrib = np.einsum('raqbc,aqc->rbc', B, Z) * (1 + 2 * (NA * 8 + 4) * UR)
            np.add.at(Y, rowJ[r0:r1], contrib)
        # the top terms of Delta_i: min(a3+1, 2) p^(i)_alpha |a_alpha(J)| rho^-1 e^(-2P_i), |alpha| = k, U = all
        Am = np.concatenate([Amid[n] for n in range(k + 1)]).reshape(nw, -1)
        Ar = np.concatenate([Arad[n] for n in range(k + 1)]).reshape(nw, -1)
        for r0 in range(0, M.shape[0], CH_):
            r1 = min(M.shape[0], r0 + CH_)
            Gm = (M[r0:r1] @ Am).reshape(r1 - r0, NA, nc)
            Gr = (Mabs[r0:r1] @ Ar + (8 * nw + 8) * UR * (Mabs[r0:r1] @ np.abs(Am))).reshape(r1 - r0, NA, nc)
            G = np.abs(Gm) * (1 + 4 * UR) + Gr
            zf = Xmax[None, :] ** (0.5 * np.abs(rowm1[r0:r1])[:, None])
            G = G * zf[:, None, :]
            for i_ in range(2):
                wt = np.where(alen == k, np.minimum(a3 + 1, 2), 0)[:, None] * psup[i_] * rhoP[i_][None, :]   # (NA, nc)
                t = np.einsum('rac,ac->rc', G, wt) * (1 + 2 * (NA + 4) * UR)
                bi = (BPP if i_ == 0 else BFF) if Sd.side == 'A' else (BFF if i_ == 0 else BPP)
                Yb = np.zeros((nJ, nc))
                np.add.at(Yb, rowJ[r0:r1], t)
                Y[:, bi] += Yb
        Y = Y * (1 + 8 * UR) + ETA
        GJ = np.sqrt(np.einsum('b,jbc->jc', BMULT, Y ** 2) * (1 + 32 * UR)) * (1 + 4 * UR)
        Gw = np.sqrt(np.einsum('b,jbc->c', BMULT, Y ** 2) * (1 + (64 + 2 * nJ) * UR)) * (1 + 4 * UR)
        res[k] = dict(GJ=GJ, Gmax=GJ.max(axis=0), Garg=GJ.argmax(axis=0), Gw=Gw, Y=Y)
        if keep is not None:
            keep[k] = dict(Gm=(M @ Xm.reshape(nw, -1)).reshape(M.shape[0], NA, 8, 15, nc),
                           Am=(M @ np.concatenate([Amid[n] for n in range(k + 1)]).reshape(nw, -1)).reshape(M.shape[0], NA, nc),
                           rowJ=rowJ, rowm1=rowm1, rowm2=rowm2, Z=Z, off=off)
    timing['stage2'] = time.time() - t0
    return res


# ------------------------------------------------------------------ stage 2, phase cover (the text's form per phase)
_PERM = [dict(), {'K13': 'K23', 'K23': 'K13', 'K14': 'K24', 'K24': 'K14'}, {'K13': 'K14', 'K14': 'K13', 'K23': 'K24', 'K24': 'K23'},
         {'K13': 'K24', 'K24': 'K13', 'K14': 'K23', 'K23': 'K14'}]
_ORB = {}


def word_orbits(k):
    """(4, 7^k): the images of each real word of length k under the Klein group of quarter turns (gres5's _PERM)"""
    if k not in _ORB:
        W = list(itertools.product(RL, repeat=k)); wid = {w: i for i, w in enumerate(W)}
        _ORB[k] = np.array([[wid[tuple(pm.get(L, L) for L in w)] for w in W] for pm in _PERM])
    return _ORB[k]


def real_frame_TT():
    """15 x 15 complex: the components in the real frame (E+, E-, e_x, e_1, e_2), M <= N, from those in (E+, E-, eps,
    epsbar, f'), K <= L, at phi1 = 0; for a term of mode m every real component carries e^(i m.phi) (the frame's charges
    cancel against the components'), so the transform is phase-free"""
    r2 = 1 / SQ2
    T0 = np.zeros((5, 5), complex)
    T0[0, 0] = 1; T0[1, 1] = 1
    T0[2, 2] = r2; T0[2, 3] = r2                      # e_x   = (e^(i phi1) eps + e^(-i phi1) epsbar)/sqrt2
    T0[3, 2] = 1j * r2; T0[3, 3] = -1j * r2           # e_1   = i (e^(i phi1) eps - e^(-i phi1) epsbar)/sqrt2
    T0[4, 4] = -1j                                    # e_2   = -i f'
    TT = np.zeros((15, 15), complex)
    for R, (M, N) in enumerate(CIJ):
        for c, (K, L) in enumerate(CIJ):
            v = T0[M, K] * T0[N, L]
            if K != L:
                v += T0[M, L] * T0[N, K]
            TT[R, c] = v
    return TT


TT_RF = real_frame_TT()
CMUL = np.array([1.0 if M == N else 2.0 for (M, N) in CIJ])
C11, C22 = CPOS[(3, 3)], CPOS[(4, 4)]


def phase_boxes(nb, full=False):
    """centres and half-width of the phase boxes: [0, pi/4]^2 (the fundamental domain of D4 x D4) or the whole torus"""
    L = 2 * math.pi if full else math.pi / 4
    n = 8 * nb if full else nb
    d = L / (2 * n)
    c = (np.arange(n) + 0.5) * (L / n)
    return [(a, b) for a in c for b in c], d


def stage2c(S1, Sd, kmax, kmin, mu, nsup, psup, timing, Xlo, Xhi, rhoP, nb=4, full=False, mutant=None, lim=3.0e6):
    """as stage2, but c^(q,alpha)_MN in the REAL frame bounded per phase box (second-order Taylor in the phases with a
    remainder), so the text's Y_MN, G_J and the root over the words are formed per box; no mode triangle, no block
    Minkowski.  Phases: [0, pi/4]^2 (D4 x D4 symmetry of the background and of Gamma), per-word values over the torus as
    the max over the four Klein images"""
    t0 = time.time()
    Lmid, Lrad, Amid, Arad = S1['Lmid'], S1['Lrad'], S1['Amid'], S1['Arad']
    idx = S1['idx']; NA = len(idx)
    alen = np.array([sum(a) for a in idx]); a3 = np.array([a[2] for a in idx])
    apos = {a: i for i, a in enumerate(idx)}
    aplus = np.array([apos.get((a[0], a[1], a[2] + 1), -1) for a in idx])
    nc = Lmid[0].shape[-1]
    off = np.array([FMODE1[M] + FMODE1[N_] for (M, N_) in CIJ])
    m1w = {k: np.array([sum(SGN[L][0] for L in w if L) for w in itertools.product(range(5), repeat=k)]) for k in range(kmax + 1)}
    boxes, d = phase_boxes(nb, full)
    TT = TT_RF; aTT = np.abs(TT)
    slot = (C11, C22) if Sd.side == 'A' else (C22, C11)          # (e_1,e_1) and (e_2,e_2) of the ORIGINAL frame
    res = {}
    Xm_n, Xr_n = {}, {}
    for kk in range(0, kmax + 1):
        CWk = list(itertools.product(range(5), repeat=kk))
        nw = len(CWk)
        Xm = np.zeros((nw, NA, 8, 15, nc)); Xr = np.zeros((nw, NA, 8, 15, nc)); Xa = np.zeros((nw, NA, 8, 15, nc))
        for m in range(0, kk + 1):
            n = kk - m
            for Us in _subsets(kk, m):
                cpos = [p for p in range(kk) if p not in Us]
                vi = np.array([S1['wid'][m][tuple(w[p] for p in Us)] for w in CWk])
                ui = np.array([S1['wid'][n][tuple(w[p] for p in cpos)] for w in CWk])
                am = Amid[m][vi]; ar = Arad[m][vi]
                lm = Lmid[n][ui]; lr = Lrad[n][ui]
                qa = m1w[m][vi]
                ql = m1w[n][ui][:, None] + off[None, :]
                ex = np.where(qa[:, None] * ql < 0, np.minimum(np.abs(qa)[:, None], np.abs(ql)), 0)
                fl = Xlo[None, None, :] ** ex[:, :, None]; fh = Xhi[None, None, :] ** ex[:, :, None]
                fm = 0.5 * (fl + fh); fr = 0.5 * (fh - fl) + 8 * UR * fh
                pm = am[:, :, None, None, :] * lm[:, None, :, :, :]
                pr = np.abs(am)[:, :, None, None, :] * lr[:, None] + ar[:, :, None, None, :] * (np.abs(lm) + lr)[:, None]
                pr = pr + 4 * UR * np.abs(pm)
                pm2 = pm * fm[:, None, None, :, :]
                pr2 = (pr * (fm + fr)[:, None, None, :, :] + np.abs(pm) * fr[:, None, None, :, :]) + 4 * UR * np.abs(pm2)
                Xm += pm2; Xr += pr2; Xa += np.abs(pm2)
        Xr = Xr + 4 * (2 ** kk + 2) * UR * Xa
        Xm_n[kk] = Xm; Xr_n[kk] = Xr
    for k in range(max(kmin, 1), kmax + 1):
        Xm = np.concatenate([Xm_n[n] for n in range(k + 1)]); Xr = np.concatenate([Xr_n[n] for n in range(k + 1)])
        nw = Xm.shape[0]
        Xm2 = Xm.reshape(nw, -1); Xr2 = Xr.reshape(nw, -1); Xa2 = np.abs(Xm).reshape(nw, -1)
        Am_all = np.concatenate([Amid[n] for n in range(k + 1)]).reshape(nw, -1)
        Ar_all = np.concatenate([Arad[n] for n in range(k + 1)]).reshape(nw, -1)
        M, Mabs, rowJ, rowm1, rowm2 = expansion_matrix(k, Sd.side)
        nJ = 7 ** k
        Z = np.zeros((NA, 8, nc))
        for ia in range(NA):
            if alen[ia] > k:
                continue
            Z[ia, :6] = mu ** ((k - alen[ia]) / 2) * nsup[ia]
            if alen[ia] < k:
                for i_ in range(2):
                    Z[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2) / (a3[ia] + 1) * psup[i_, aplus[ia]]
        if mutant == 'drop_q5':
            Z[:, 5] = 0.0
        wtop = [np.where(alen == k, np.minimum(a3 + 1, 2), 0)[:, None] * psup[i_] * rhoP[i_][None, :] for i_ in range(2)]
        assert np.all(np.diff(rowJ) >= 0)
        starts = np.searchsorted(rowJ, np.arange(nJ + 1))
        nrJmax = int(np.diff(starts).max())
        gam = 4 * (nrJmax + 8) * UR
        mL1 = (np.abs(rowm1) + np.abs(rowm2)).astype(float)
        GJb = np.zeros((len(boxes), nJ, nc))
        # J-chunks: contiguous rows
        per_row = NA * 8 * 15 * nc
        Jc = max(1, int(lim / max(1, per_row * (len(rowJ) / nJ))))
        for J0 in range(0, nJ, Jc):
            J1 = min(nJ, J0 + Jc)
            r0, r1 = starts[J0], starts[J1]
            nr = r1 - r0
            Gm = (M[r0:r1] @ Xm2).reshape(nr, NA, 8, 15, nc)
            Gr = (Mabs[r0:r1] @ Xr2 + (8 * nw + 8) * UR * (Mabs[r0:r1] @ Xa2)).reshape(nr, NA, 8, 15, nc)
            # |z|^|m1 + off_c| as a ball over the cell
            e = np.abs(rowm1[r0:r1, None] + off[None, :]).astype(float)               # (nr, 15)
            zl = np.maximum(Xlo, 0.0)[None, None, :] ** (0.5 * e[:, :, None]) * (1 - 8 * UR * (e[:, :, None] + 1))
            zh = Xhi[None, None, :] ** (0.5 * e[:, :, None]) * (1 + 8 * UR * (e[:, :, None] + 1))
            zm = 0.5 * (zl + zh); zr = 0.5 * (zh - zl)
            Pmid = Gm * zm[:, None, None, :, :]
            Prad = Gr * zm[:, None, None, :, :] + zr[:, None, None, :, :] * (np.abs(Gm) + Gr) + 4 * UR * np.abs(Pmid)
            del Gm, Gr
            # the real-frame components (phase-free transform), balls
            Hm = np.einsum('Rc,raqcx->raqRx', TT, Pmid)
            Hr = (np.einsum('Rc,raqcx->raqRx', aTT, Prad + 16 * UR * np.abs(Pmid))) * (1 + 32 * UR)
            del Pmid, Prad
            aH = np.abs(Hm)
            ml = mL1[r0:r1]
            jl = rowJ[r0:r1] - J0
            nJc = J1 - J0
            from scipy.sparse import csr_matrix as _csr
            Sg = _csr((np.ones(nr), (jl, np.arange(nr))), shape=(nJc, nr))
            sh = (nJc, NA, 8, 15, nc)
            # phase-independent per J: d^2/2 sum |m|_1^2 |H| + sum rad + rounding of the three phase sums
            Rem = (Sg @ ((0.5 * d * d * ml ** 2 + gam * (1 + 2 * d * ml))[:, None, None, None, None] * aH + Hr).reshape(nr, -1)).reshape(sh)
            Rem = Rem * (1 + 16 * UR)
            del aH, Hr
            # top terms: the scalars a_alpha(J), |z|^|m1|
            Gam = (M[r0:r1] @ Am_all).reshape(nr, NA, nc)
            Gar = (Mabs[r0:r1] @ Ar_all + (8 * nw + 8) * UR * (Mabs[r0:r1] @ np.abs(Am_all))).reshape(nr, NA, nc)
            ea = np.abs(rowm1[r0:r1]).astype(float)
            al_ = np.maximum(Xlo, 0.0)[None, :] ** (0.5 * ea[:, None]) * (1 - 8 * UR * (ea[:, None] + 1))
            ah_ = Xhi[None, :] ** (0.5 * ea[:, None]) * (1 + 8 * UR * (ea[:, None] + 1))
            am_ = 0.5 * (al_ + ah_); ar_ = 0.5 * (ah_ - al_)
            Qm = Gam * am_[:, None, :]
            Qr = Gar * am_[:, None, :] + ar_[:, None, :] * (np.abs(Gam) + Gar) + 4 * UR * np.abs(Qm)
            aQ = np.abs(Qm)
            shA = (nJc, NA, nc)
            RemA = (0.5 * d * d * (Sg @ (aQ * (ml ** 2)[:, None, None]).reshape(nr, -1)) + Sg @ Qr.reshape(nr, -1)
                    + gam * (Sg @ (aQ * (1 + 2 * d * ml[:, None, None])).reshape(nr, -1))).reshape(shA) * (1 + 16 * UR)
            Hm2 = Hm.reshape(nr, -1); Qm2 = Qm.reshape(nr, -1)
            m1c = rowm1[r0:r1].astype(float); m2c = rowm2[r0:r1].astype(float)
            for ib, (p1, p2) in enumerate(boxes):
                ph = np.exp(1j * (m1c * p1 + m2c * p2))
                E0 = _csr((ph, (jl, np.arange(nr))), shape=(nJc, nr))
                E1 = _csr((1j * m1c * ph, (jl, np.arange(nr))), shape=(nJc, nr))
                E2 = _csr((1j * m2c * ph, (jl, np.arange(nr))), shape=(nJc, nr))
                c = Rem.copy()
                for Ei, w_ in ((E0, 1.0), (E1, d), (E2, d)):
                    c += w_ * np.abs((Ei @ Hm2).real.reshape(sh))
                Y = np.einsum('jaqRx,aqx->jRx', c, Z) * (1 + 2 * (NA * 8 + 4) * UR)
                ca = np.zeros(shA)
                for Ei, w_ in ((E0, 1.0), (E1, d), (E2, d)):
                    ca += w_ * np.abs((Ei @ Qm2).reshape(shA).real)
                ca += RemA
                for i_ in range(2):
                    Y[:, slot[i_]] += np.einsum('jax,ax->jx', ca, wtop[i_]) * (1 + 2 * (NA + 4) * UR)
                Y = Y * (1 + 8 * UR) + ETA
                GJb[ib, J0:J1] = np.sqrt(np.einsum('R,jRx->jx', CMUL, Y ** 2) * (1 + 32 * UR)) * (1 + 4 * UR)
        Gdom = GJb.max(axis=0)                                                       # (nJ, nc) over the domain
        GJ = Gdom if full else Gdom[word_orbits(k)].max(axis=0)
        Gw = np.sqrt(np.max(np.sum(GJb ** 2, axis=1), axis=0) * (1 + (64 + 2 * nJ) * UR)) * (1 + 4 * UR)
        res[k] = dict(GJ=GJ, Gmax=GJ.max(axis=0), Garg=GJ.argmax(axis=0), Gw=Gw, Gbox=GJb.max(axis=1))
    timing['stage2c'] = time.time() - t0
    return res


# ------------------------------------------------------------------ stage 2, first-order models (cell x phase box)
def _tmmul(a0, a1, ar, b0, b1, br):
    """product of two first-order models c0 + c1.delta + [-r, r] (complex c0, c1 with a leading axis of 3, real r),
    delta in [-1, 1]^3: the bilinear term goes to the radius"""
    p0 = a0 * b0
    p1 = a0[None] * b1 + b0[None] * a1
    sa = np.abs(a1).sum(axis=0); sb = np.abs(b1).sum(axis=0)
    aa = np.abs(a0); ab = np.abs(b0)
    pr = sa * sb + ar * (ab + sb + br) + br * (aa + sa) + 8 * UR * (aa * ab + aa * sb + ab * sa)
    return p0, p1, pr


def _powtm(Xc, Xh, Xe, Xlo, Xhi, p):
    """X^p, p >= 0 (array), as a first-order model in delta_x on the cell, X = Xc + Xh delta_x + [-Xe, Xe] in [Xlo, Xhi]:
    (g0, gx, gr); a centred ball where the second derivative is unbounded (X reaching 0 with p < 2, p not 0 or 1)"""
    p = np.asarray(p, float)
    with np.errstate(divide='ignore', invalid='ignore', over='ignore'):
        g0 = np.where(p == 0, 1.0, Xc ** p)
        gx = np.where(p == 0, 0.0, p * np.where(p == 1, 1.0, Xc ** (p - 1)) * Xh)
        q = p - 2
        M2 = np.where(q >= 0, Xhi ** np.maximum(q, 0), np.where(Xlo > 0, np.where(Xlo > 0, Xlo, 1.0) ** np.minimum(q, 0), np.inf))
        M1 = np.where(p >= 1, Xhi ** np.maximum(p - 1, 0), np.where(Xlo > 0, np.where(Xlo > 0, Xlo, 1.0) ** (p - 1), np.inf))
        gr = np.where((p == 0) | (p == 1), 0.0, 0.5 * np.abs(p * (p - 1)) * M2 * Xh ** 2) + np.where(p == 0, 0.0, p * M1 * Xe)
        bad = ~(np.isfinite(g0) & np.isfinite(gx) & np.isfinite(gr))
        lo = np.maximum(Xlo, 0.0) ** p; hi = Xhi ** p
    g0 = np.where(bad, 0.5 * (lo + hi), g0); gx = np.where(bad, 0.0, gx); gr = np.where(bad, 0.5 * (hi - lo), gr)
    gr = gr * (1 + 16 * UR) + 16 * UR * (np.abs(g0) + np.abs(gx)) + ETA
    return g0, gx, gr


def _mulx(p0, p1, pr, g0, gx, gr):
    """a first-order model times one whose linear part is in delta_x only (g broadcast against p0)"""
    q0 = p0 * g0
    q1 = p1 * g0[None]
    q1[2] = q1[2] + p0 * gx
    sp = np.abs(p1).sum(axis=0); ap = np.abs(p0); ag = np.abs(g0); agx = np.abs(gx)
    qr = sp * agx + pr * (ag + agx + gr) + gr * (ap + sp) + 8 * UR * (ap * ag + sp * ag + ap * agx)
    return q0, q1, qr


def _lin_abs(c0, cj, rc):
    """an upper bound of |c(w)| on w in [-1, 1]^5 linear in w: c = c0 + cj.w + [-rc, rc] (cj leading axis 5)"""
    sj = np.abs(cj).sum(axis=0)
    ok = np.abs(c0) > sj + rc
    s = np.sign(c0)
    h0 = np.where(ok, np.abs(c0), np.abs(c0) + sj) + rc
    hj = np.where(ok[None], s[None] * cj, 0.0)
    return h0, hj


_TTNZ = [(R, c, TT_RF[R, c]) for R in range(15) for c in range(15) if abs(TT_RF[R, c]) > 0]


def _tt_apply(P, absval=False):
    """the real-frame transform on the component axis (axis -2) by its nonzeros"""
    out = np.zeros(P.shape, float if absval else complex)
    for R, c, v in _TTNZ:
        if absval:
            out[..., R, :] += abs(v) * P[..., c, :]
        else:
            out[..., R, :] += v * P[..., c, :]
    return out


def stage2t(S1, Sd, kmax, kmin, mu, nsup, psup, timing, Xm3, rhoP, nb=4, full=False, mutant=None, lim=2.0e6, mu_cut=1e-2):
    """the cover of stage2c with first-order models in w = (theta1, theta2, delta_t, delta_sigma, delta_x) in [-1, 1]^5
    (phase box phi0 + d theta, cell centre + half-widths delta): c^(q,alpha)_MN(w) = c0 + cj.w + [-rc, rc]; |c| bounded by
    a linear function where c has one sign on the box (else by its sup); Y_MN linear; G_J^2 = sum_MN Y^2 and the root
    over the words bounded on the box by the quadratic form (Q0 + 2 sum_j |sum Y0 Y_j| + sum (sum_j |Y_j|)^2).
    Terms (q, alpha) whose weight's power of mu is at most mu_cut (only when mu < 1) are bounded without the phases:
    c <= sum over the word's complex expansion of |coefficient| (|X0| + sum|X1| + Xr), |z|^e <= 1."""
    t0 = time.time(); tX = tP = tB = 0.0; c0 = time.process_time(); cP = cB = 0.0
    Lmid, Lrad, Amid, Arad, Llin, Alin = S1['Lmid'], S1['Lrad'], S1['Amid'], S1['Arad'], S1['Llin'], S1['Alin']
    idx = S1['idx']; NA = len(idx)
    alen = np.array([sum(a) for a in idx]); a3 = np.array([a[2] for a in idx])
    apos = {a: i for i, a in enumerate(idx)}
    aplus = np.array([apos.get((a[0], a[1], a[2] + 1), -1) for a in idx])
    nc = Lmid[0].shape[-1]
    off = np.array([FMODE1[M] + FMODE1[N_] for (M, N_) in CIJ])
    m1w = {k: np.array([sum(SGN[L][0] for L in w if L) for w in itertools.product(range(5), repeat=k)]) for k in range(kmax + 1)}
    boxes, d = phase_boxes(nb, full)
    slot = (C11, C22) if Sd.side == 'A' else (C22, C11)
    Xc, Xlin, Xe = Xm3
    Xh = Xlin[2]
    Xe = Xe + np.abs(Xlin[0]) + np.abs(Xlin[1])
    Xlo = Xc - np.abs(Xh) - Xe; Xhi = Xc + np.abs(Xh) + Xe
    Xlo = Xlo * (1 - 4 * UR) - ETA; Xhi = Xhi * (1 + 4 * UR) + ETA
    from scipy.sparse import csr_matrix as _csr
    res = {}
    X0n, X1n, Xrn = {}, {}, {}
    for kk in range(0, kmax + 1):
        CWk = list(itertools.product(range(5), repeat=kk))
        nw = len(CWk)
        X0 = np.zeros((nw, NA, 8, 15, nc), complex); X1 = np.zeros((3, nw, NA, 8, 15, nc), complex)
        Xr = np.zeros((nw, NA, 8, 15, nc)); Xa = np.zeros((nw, NA, 8, 15, nc))
        for m in range(0, kk + 1):
            n = kk - m
            for Us in _subsets(kk, m):
                cpos = [p_ for p_ in range(kk) if p_ not in Us]
                vi = np.array([S1['wid'][m][tuple(w[p_] for p_ in Us)] for w in CWk])
                ui = np.array([S1['wid'][n][tuple(w[p_] for p_ in cpos)] for w in CWk])
                qa = m1w[m][vi]; ql = m1w[n][ui][:, None] + off[None, :]
                ex = np.where(qa[:, None] * ql < 0, np.minimum(np.abs(qa)[:, None], np.abs(ql)), 0)
                am_ = alen <= m                                                   # a_alpha(v) = 0 for |alpha| > |v|
                a0 = Amid[m][vi][:, am_, None, None, :]; a1 = Alin[m][:, vi][:, :, am_, None, None, :]; ar = Arad[m][vi][:, am_, None, None, :]
                l0 = Lmid[n][ui][:, None]; l1 = Llin[n][:, ui][:, :, None]; lr = Lrad[n][ui][:, None]
                p0, p1, pr = _tmmul(a0, a1, ar, l0, l1, lr)
                g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :],
                                    ex[:, :, None])
                q0, q1, qr = _mulx(p0, p1, pr, g0[:, None, None], gx[:, None, None], gr[:, None, None])
                X0[:, am_] += q0; X1[:, :, am_] += q1; Xr[:, am_] += qr; Xa[:, am_] += np.abs(q0) + np.abs(q1).sum(axis=0)
                del p0, p1, pr, q0, q1, qr
        Xr = Xr + 4 * (2 ** kk + 2) * UR * Xa
        X0n[kk] = X0; X1n[kk] = X1; Xrn[kk] = Xr
    tX = time.time() - t0; cX = time.process_time() - c0
    for k in range(max(kmin, 1), kmax + 1):
        nJ = 7 ** k
        Z = np.zeros((NA, 8, nc)); P8 = np.zeros((NA, 8))                       # weights and their powers of mu
        for ia in range(NA):
            if alen[ia] > k:
                continue
            Z[ia, :6] = mu ** ((k - alen[ia]) / 2) * nsup[ia]; P8[ia, :6] = mu ** ((k - alen[ia]) / 2)
            if alen[ia] < k:
                for i_ in range(2):
                    Z[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2) / (a3[ia] + 1) * psup[i_, aplus[ia]]
                    P8[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2)
        if mutant == 'drop_q5':
            Z[:, 5] = 0.0
        live = (Z.reshape(NA * 8, nc) > 0).any(axis=1)
        boxc = np.nonzero(live & ((P8.reshape(-1) > mu_cut) | (mu >= 1.0)))[0]
        lowc = np.nonzero(live & ~((P8.reshape(-1) > mu_cut) | (mu >= 1.0)))[0]
        NB, NL = len(boxc), len(lowc)
        ZB = Z.reshape(NA * 8, nc)[boxc]; ZL = Z.reshape(NA * 8, nc)[lowc]
        X0 = np.concatenate([X0n[n] for n in range(k + 1)]); nw = X0.shape[0]
        X0 = X0.reshape(nw, NA * 8, 15 * nc)
        X1 = np.concatenate([X1n[n] for n in range(k + 1)], axis=1).reshape(3, nw, NA * 8, 15 * nc)
        Xr = np.concatenate([Xrn[n] for n in range(k + 1)]).reshape(nw, NA * 8, 15 * nc)
        X0b = np.ascontiguousarray(X0[:, boxc]).reshape(nw, -1); X1b = np.ascontiguousarray(X1[:, :, boxc]).reshape(3, nw, -1)
        Xrb = np.ascontiguousarray(Xr[:, boxc]).reshape(nw, -1)
        Xab = np.abs(X0b) + np.abs(X1b).sum(axis=0)
        XL = None
        if NL:
            XL = (np.abs(X0[:, lowc]) + np.abs(X1[:, :, lowc]).sum(axis=0) + Xr[:, lowc]).reshape(nw, -1)
        del X0, X1, Xr
        A0 = np.concatenate([Amid[n] for n in range(k + 1)]).reshape(nw, -1)
        A1 = np.concatenate([Alin[n] for n in range(k + 1)], axis=1).reshape(3, nw, -1)
        Ar = np.concatenate([Arad[n] for n in range(k + 1)]).reshape(nw, -1)
        Aa = np.abs(A0) + np.abs(A1).sum(axis=0)
        M, Mabs, rowJ, rowm1, rowm2 = expansion_matrix(k, Sd.side)
        wtop = [np.where(alen == k, np.minimum(a3 + 1, 2), 0)[:, None] * psup[i_] * rhoP[i_][None, :] for i_ in range(2)]
        assert np.all(np.diff(rowJ) >= 0)
        starts = np.searchsorted(rowJ, np.arange(nJ + 1))
        nrJmax = int(np.diff(starts).max())
        gam = 4 * (nrJmax + 8) * UR
        mL1 = (np.abs(rowm1) + np.abs(rowm2)).astype(float)
        GJb = np.zeros((len(boxes), nJ, nc))
        W0 = np.zeros((len(boxes), nc)); Wj = np.zeros((len(boxes), 5, nc)); W2 = np.zeros((len(boxes), nc))
        per_row = max(1, NB) * 15 * nc
        Jc = max(1, int(lim / (per_row * (len(rowJ) / nJ))))
        cols = NB * 15 * nc
        for J0 in range(0, nJ, Jc):
            tp0 = time.time(); cp0 = time.process_time()
            J1 = min(nJ, J0 + Jc)
            r0, r1 = starts[J0], starts[J1]
            nr = r1 - r0
            nJc = J1 - J0
            sh = (nJc, NB, 15, nc)
            if nr == 0:
                GJb[:, J0:J1] = ETA
                continue
            Mr = M[r0:r1]; Mar = Mabs[r0:r1]
            jl = rowJ[r0:r1] - J0
            Sg = _csr((np.ones(nr), (jl, np.arange(nr))), shape=(nJc, nr))
            # the low terms: phase-free, |z|^e <= 1
            YL = np.zeros((nJc, 15, nc))
            if NL:
                CL_ = ((Sg @ Mar) @ XL).reshape(nJc, NL, 15, nc) * (1 + (8 * nw + 16) * UR)
                YL = np.einsum('jbRx,bx->jRx', _tt_apply(CL_, absval=True), ZL) * (1 + 2 * (NL + 4) * UR)
            G0 = (Mr @ X0b).reshape(nr, NB, 15, nc)
            G1 = np.stack([(Mr @ X1b[i]) for i in range(3)]).reshape(3, nr, NB, 15, nc)
            Gr = (Mar @ Xrb + (8 * nw + 8) * UR * (Mar @ Xab)).reshape(nr, NB, 15, nc)
            e = 0.5 * np.abs(rowm1[r0:r1, None] + off[None, :]).astype(float)
            g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :], e[:, :, None])
            P0, P1, Pr = _mulx(G0, G1, Gr, g0[:, None], gx[:, None], gr[:, None])
            del G0, G1, Gr
            H0 = _tt_apply(P0)
            H1 = np.stack([_tt_apply(P1[i]) for i in range(3)])
            Hr = _tt_apply(Pr + 16 * UR * (np.abs(P0) + np.abs(P1).sum(axis=0)), absval=True) * (1 + 32 * UR)
            del P0, P1, Pr
            aH0 = np.abs(H0); sH1 = np.abs(H1).sum(axis=0)
            ml = mL1[r0:r1][:, None, None, None]
            remrow = (0.5 * d * d * ml ** 2) * aH0 + (d * ml + 0.5 * d * d * ml ** 2) * sH1 + Hr + gam * (1 + 2 * d * ml) * (aH0 + sH1)
            Rem = (Sg @ remrow.reshape(nr, -1)).reshape(sh) * (1 + 16 * UR)
            del remrow, aH0, sH1, Hr
            HH = np.concatenate([H0.reshape(nr, -1)] + [H1[i].reshape(nr, -1) for i in range(3)], axis=1)
            H0f = H0.reshape(nr, -1)
            del H1
            Q0 = (Mr @ A0).reshape(nr, NA, nc); Q1 = np.stack([(Mr @ A1[i]) for i in range(3)]).reshape(3, nr, NA, nc)
            Qr = (Mar @ Ar + (8 * nw + 8) * UR * (Mar @ Aa)).reshape(nr, NA, nc)
            ea = 0.5 * np.abs(rowm1[r0:r1]).astype(float)
            h0, hx, hr = _powtm(Xc[None, :], Xh[None, :], Xe[None, :], Xlo[None, :], Xhi[None, :], ea[:, None])
            Q0, Q1, Qr = _mulx(Q0, Q1, Qr, h0[:, None], hx[:, None], hr[:, None])
            aQ0 = np.abs(Q0); sQ1 = np.abs(Q1).sum(axis=0); mla = mL1[r0:r1][:, None, None]
            shA = (nJc, NA, nc)
            RemA = (Sg @ ((0.5 * d * d * mla ** 2) * aQ0 + (d * mla + 0.5 * d * d * mla ** 2) * sQ1 + Qr
                          + gam * (1 + 2 * d * mla) * (aQ0 + sQ1)).reshape(nr, -1)).reshape(shA) * (1 + 16 * UR)
            QQ = np.concatenate([Q0.reshape(nr, -1)] + [Q1[i].reshape(nr, -1) for i in range(3)], axis=1)
            Q0f = Q0.reshape(nr, -1)
            del Q1, Qr, aQ0, sQ1
            m1c = rowm1[r0:r1].astype(float); m2c = rowm2[r0:r1].astype(float); ar_ = np.arange(nr)
            colsA = NA * nc
            tp1 = time.time(); tP += tp1 - tp0; cp1 = time.process_time(); cP += cp1 - cp0
            for ib, (p1_, p2_) in enumerate(boxes):
                ph = np.exp(1j * (m1c * p1_ + m2c * p2_))
                E0 = _csr((ph, (jl, ar_)), shape=(nJc, nr))
                E1 = _csr((1j * d * m1c * ph, (jl, ar_)), shape=(nJc, nr))
                E2 = _csr((1j * d * m2c * ph, (jl, ar_)), shape=(nJc, nr))
                F = (E0 @ HH).real
                cj = np.empty((5,) + sh)
                cj[0] = (E1 @ H0f).real.reshape(sh); cj[1] = (E2 @ H0f).real.reshape(sh)
                for i in range(3):
                    cj[2 + i] = F[:, (i + 1) * cols:(i + 2) * cols].reshape(sh)
                h0_, hj_ = _lin_abs(F[:, :cols].reshape(sh), cj, Rem)
                Y0 = np.einsum('jbRx,bx->jRx', h0_, ZB) + YL
                Yj = np.einsum('ljbRx,bx->ljRx', hj_, ZB)
                FA = (E0 @ QQ).real
                caj = np.empty((5,) + shA)
                caj[0] = (E1 @ Q0f).real.reshape(shA); caj[1] = (E2 @ Q0f).real.reshape(shA)
                for i in range(3):
                    caj[2 + i] = FA[:, (i + 1) * colsA:(i + 2) * colsA].reshape(shA)
                a0_, aj_ = _lin_abs(FA[:, :colsA].reshape(shA), caj, RemA)
                for i_ in range(2):
                    Y0[:, slot[i_]] += np.einsum('jax,ax->jx', a0_, wtop[i_])
                    Yj[:, :, slot[i_]] += np.einsum('ljax,ax->ljx', aj_, wtop[i_])
                Y0 = Y0 * (1 + 2 * (NA * 8 + 8) * UR) + ETA
                Yj_abs = np.abs(Yj).sum(axis=0) * (1 + 2 * (NA * 8 + 8) * UR)
                q0 = np.einsum('R,jRx->jx', CMUL, Y0 ** 2)
                qj = np.einsum('R,jRx,ljRx->ljx', CMUL, Y0, Yj)
                q2 = np.einsum('R,jRx->jx', CMUL, Yj_abs ** 2)
                junk = 64 * UR * (q0 + q2 + np.einsum('R,jRx->jx', CMUL, Y0 * Yj_abs))
                GJ2 = q0 + 2 * np.abs(qj).sum(axis=0) + q2 + junk
                GJb[ib, J0:J1] = np.sqrt(GJ2 * (1 + 8 * UR)) * (1 + 4 * UR)
                W0[ib] += q0.sum(axis=0) + junk.sum(axis=0)
                Wj[ib] += qj.sum(axis=1)
                W2[ib] += q2.sum(axis=0)
            tB += time.time() - tp1; cB += time.process_time() - cp1
            del HH, H0, H0f, QQ, Q0, Q0f, Rem, RemA
        Gdom = GJb.max(axis=0)
        GJ = Gdom if full else Gdom[word_orbits(k)].max(axis=0)
        Gw2 = W0 + 2 * np.abs(Wj).sum(axis=1) + W2
        Gw = np.sqrt(Gw2.max(axis=0) * (1 + (64 + 2 * nJ) * UR)) * (1 + 4 * UR)
        res[k] = dict(GJ=GJ, Gmax=GJ.max(axis=0), Garg=GJ.argmax(axis=0), Gw=Gw, Gbox=GJb.max(axis=1), Gwbox=np.sqrt(Gw2),
                      NB=NB, NL=NL)
    timing['stage2t'] = time.time() - t0; timing['stage2t_X'] = tX; timing['stage2t_prep'] = tP; timing['stage2t_boxes'] = tB
    timing['cpu_stage2t'] = time.process_time() - c0; timing['cpu_stage2t_X'] = cX; timing['cpu_stage2t_prep'] = cP
    timing['cpu_stage2t_boxes'] = cB
    return res


def _row_len(k, side):
    """PHI-F: the complex word length of each row of expansion_matrix(k, side), -1 for a row with no coefficient left.
    All complex words of a row (J, m) have the same length (the letters of J other than K12 and K34), asserted here."""
    key = ('len', k, side)
    if key in _EXP:
        return _EXP[key]
    M = expansion_matrix(k, side)[0]
    lens = np.array([n for n in range(k + 1) for w in itertools.product(range(5), repeat=n)])
    cnt = np.diff(M.indptr)
    out = np.full(M.shape[0], -1)
    out[cnt > 0] = lens[M.indices[M.indptr[:-1][cnt > 0]]]
    assert np.all(lens[M.indices] == np.repeat(out, cnt))
    _EXP[key] = out
    return out


def stage2r(S1, Sd, kmax, kmin, mu, nsup, psup, timing, Xm3, rhoP, nb=4, full=False, mutant=None, lim=2.0e6, mu_cut=1e-2):
    """PHI-F (PHIC_S2ROWS, the default; 0 = stage2t, the adopted copy): stage2t with every phase-box column and the top
    terms restricted to the rows on which they can be nonzero.  All complex words of a row (J, m) have the length k minus
    the number of Cartan letters of J (_row_len); X^(q,alpha)_w = sum over U with |U| >= |alpha| vanishes identically
    when |w| < |alpha| (stage 1 never writes a_alpha(v) for |alpha| > |v|), so the columns of order a = |alpha| take only
    the rows of length >= a, and only the words J that have such rows; the rows and words left out give exact zeros in
    stage2t (F, its slopes and Rem all 0, so |c| is bounded by 0).  The top terms likewise take only |alpha| = k and the
    rows of length k.  What changes is the order of the floating sums over the columns, which stage2t's rounding factors
    cover in any order.
    stage2t: the cover of stage2c with first-order models in w = (theta1, theta2, delta_t, delta_sigma, delta_x) in [-1, 1]^5
    (phase box phi0 + d theta, cell centre + half-widths delta): c^(q,alpha)_MN(w) = c0 + cj.w + [-rc, rc]; |c| bounded by
    a linear function where c has one sign on the box (else by its sup); Y_MN linear; G_J^2 = sum_MN Y^2 and the root
    over the words bounded on the box by the quadratic form (Q0 + 2 sum_j |sum Y0 Y_j| + sum (sum_j |Y_j|)^2).
    Terms (q, alpha) whose weight's power of mu is at most mu_cut (only when mu < 1) are bounded without the phases:
    c <= sum over the word's complex expansion of |coefficient| (|X0| + sum|X1| + Xr), |z|^e <= 1."""
    t0 = time.time(); tX = tP = tB = 0.0; c0 = time.process_time(); cP = cB = 0.0
    Lmid, Lrad, Amid, Arad, Llin, Alin = S1['Lmid'], S1['Lrad'], S1['Amid'], S1['Arad'], S1['Llin'], S1['Alin']
    idx = S1['idx']; NA = len(idx)
    alen = np.array([sum(a) for a in idx]); a3 = np.array([a[2] for a in idx])
    apos = {a: i for i, a in enumerate(idx)}
    aplus = np.array([apos.get((a[0], a[1], a[2] + 1), -1) for a in idx])
    nc = Lmid[0].shape[-1]
    off = np.array([FMODE1[M] + FMODE1[N_] for (M, N_) in CIJ])
    m1w = {k: np.array([sum(SGN[L][0] for L in w if L) for w in itertools.product(range(5), repeat=k)]) for k in range(kmax + 1)}
    boxes, d = phase_boxes(nb, full)
    slot = (C11, C22) if Sd.side == 'A' else (C22, C11)
    Xc, Xlin, Xe = Xm3
    Xh = Xlin[2]
    Xe = Xe + np.abs(Xlin[0]) + np.abs(Xlin[1])
    Xlo = Xc - np.abs(Xh) - Xe; Xhi = Xc + np.abs(Xh) + Xe
    Xlo = Xlo * (1 - 4 * UR) - ETA; Xhi = Xhi * (1 + 4 * UR) + ETA
    from scipy.sparse import csr_matrix as _csr
    res = {}
    X0n, X1n, Xrn = {}, {}, {}
    for kk in range(0, kmax + 1):
        CWk = list(itertools.product(range(5), repeat=kk))
        nw = len(CWk)
        X0 = np.zeros((nw, NA, 8, 15, nc), complex); X1 = np.zeros((3, nw, NA, 8, 15, nc), complex)
        Xr = np.zeros((nw, NA, 8, 15, nc)); Xa = np.zeros((nw, NA, 8, 15, nc))
        for m in range(0, kk + 1):
            n = kk - m
            for Us in _subsets(kk, m):
                cpos = [p_ for p_ in range(kk) if p_ not in Us]
                vi = np.array([S1['wid'][m][tuple(w[p_] for p_ in Us)] for w in CWk])
                ui = np.array([S1['wid'][n][tuple(w[p_] for p_ in cpos)] for w in CWk])
                qa = m1w[m][vi]; ql = m1w[n][ui][:, None] + off[None, :]
                ex = np.where(qa[:, None] * ql < 0, np.minimum(np.abs(qa)[:, None], np.abs(ql)), 0)
                am_ = alen <= m                                                   # a_alpha(v) = 0 for |alpha| > |v|
                a0 = Amid[m][vi][:, am_, None, None, :]; a1 = Alin[m][:, vi][:, :, am_, None, None, :]; ar = Arad[m][vi][:, am_, None, None, :]
                l0 = Lmid[n][ui][:, None]; l1 = Llin[n][:, ui][:, :, None]; lr = Lrad[n][ui][:, None]
                p0, p1, pr = _tmmul(a0, a1, ar, l0, l1, lr)
                g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :],
                                    ex[:, :, None])
                q0, q1, qr = _mulx(p0, p1, pr, g0[:, None, None], gx[:, None, None], gr[:, None, None])
                X0[:, am_] += q0; X1[:, :, am_] += q1; Xr[:, am_] += qr; Xa[:, am_] += np.abs(q0) + np.abs(q1).sum(axis=0)
                del p0, p1, pr, q0, q1, qr
        Xr = Xr + 4 * (2 ** kk + 2) * UR * Xa
        X0n[kk] = X0; X1n[kk] = X1; Xrn[kk] = Xr
    tX = time.time() - t0; cX = time.process_time() - c0
    for k in range(max(kmin, 1), kmax + 1):
        nJ = 7 ** k
        Z = np.zeros((NA, 8, nc)); P8 = np.zeros((NA, 8))                       # weights and their powers of mu
        for ia in range(NA):
            if alen[ia] > k:
                continue
            Z[ia, :6] = mu ** ((k - alen[ia]) / 2) * nsup[ia]; P8[ia, :6] = mu ** ((k - alen[ia]) / 2)
            if alen[ia] < k:
                for i_ in range(2):
                    Z[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2) / (a3[ia] + 1) * psup[i_, aplus[ia]]
                    P8[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2)
        if mutant == 'drop_q5':
            Z[:, 5] = 0.0
        live = (Z.reshape(NA * 8, nc) > 0).any(axis=1)
        boxc = np.nonzero(live & ((P8.reshape(-1) > mu_cut) | (mu >= 1.0)))[0]
        lowc = np.nonzero(live & ~((P8.reshape(-1) > mu_cut) | (mu >= 1.0)))[0]
        NB, NL = len(boxc), len(lowc)
        ZB = Z.reshape(NA * 8, nc)[boxc]; ZL = Z.reshape(NA * 8, nc)[lowc]
        X0 = np.concatenate([X0n[n] for n in range(k + 1)]); nw = X0.shape[0]
        X0 = X0.reshape(nw, NA * 8, 15 * nc)
        X1 = np.concatenate([X1n[n] for n in range(k + 1)], axis=1).reshape(3, nw, NA * 8, 15 * nc)
        Xr = np.concatenate([Xrn[n] for n in range(k + 1)]).reshape(nw, NA * 8, 15 * nc)
        rlen = _row_len(k, Sd.side)
        bia = boxc // 8
        grp = []
        for a_ in sorted(set(alen[bia].tolist())):
            cg = boxc[alen[bia] == a_]
            g = dict(a=a_, nb=len(cg), ZB=Z.reshape(NA * 8, nc)[cg])
            g['X0b'] = np.ascontiguousarray(X0[:, cg]).reshape(nw, -1)
            g['X1b'] = np.ascontiguousarray(X1[:, :, cg]).reshape(3, nw, -1)
            g['Xrb'] = np.ascontiguousarray(Xr[:, cg]).reshape(nw, -1)
            g['Xab'] = np.abs(g['X0b']) + np.abs(g['X1b']).sum(axis=0)
            grp.append(g)
        XL = None
        if NL:
            XL = (np.abs(X0[:, lowc]) + np.abs(X1[:, :, lowc]).sum(axis=0) + Xr[:, lowc]).reshape(nw, -1)
        del X0, X1, Xr
        ak = np.nonzero(alen == k)[0]; NAk = len(ak)
        A0 = np.concatenate([Amid[n] for n in range(k + 1)])[:, ak].reshape(nw, -1)
        A1 = np.concatenate([Alin[n] for n in range(k + 1)], axis=1)[:, :, ak].reshape(3, nw, -1)
        Ar = np.concatenate([Arad[n] for n in range(k + 1)])[:, ak].reshape(nw, -1)
        Aa = np.abs(A0) + np.abs(A1).sum(axis=0)
        M, Mabs, rowJ, rowm1, rowm2 = expansion_matrix(k, Sd.side)
        wtop = [(np.where(alen == k, np.minimum(a3 + 1, 2), 0)[:, None] * psup[i_] * rhoP[i_][None, :])[ak] for i_ in range(2)]
        assert np.all(np.diff(rowJ) >= 0)
        starts = np.searchsorted(rowJ, np.arange(nJ + 1))
        nrJmax = int(np.diff(starts).max())
        gam = 4 * (nrJmax + 8) * UR
        mL1 = (np.abs(rowm1) + np.abs(rowm2)).astype(float)
        GJb = np.zeros((len(boxes), nJ, nc))
        W0 = np.zeros((len(boxes), nc)); Wj = np.zeros((len(boxes), 5, nc)); W2 = np.zeros((len(boxes), nc))
        per_row = max(1, NB) * 15 * nc
        Jc = max(1, int(lim / (per_row * (len(rowJ) / nJ))))
        for J0 in range(0, nJ, Jc):
            tp0 = time.time(); cp0 = time.process_time()
            J1 = min(nJ, J0 + Jc)
            r0, r1 = starts[J0], starts[J1]
            nr = r1 - r0
            nJc = J1 - J0
            if nr == 0:
                GJb[:, J0:J1] = ETA
                continue
            Mr = M[r0:r1]; Mar = Mabs[r0:r1]
            jl = rowJ[r0:r1] - J0
            rl = rlen[r0:r1]
            Sg = _csr((np.ones(nr), (jl, np.arange(nr))), shape=(nJc, nr))
            # the low terms: phase-free, |z|^e <= 1
            YL = np.zeros((nJc, 15, nc))
            if NL:
                CL_ = ((Sg @ Mar) @ XL).reshape(nJc, NL, 15, nc) * (1 + (8 * nw + 16) * UR)
                YL = np.einsum('jbRx,bx->jRx', _tt_apply(CL_, absval=True), ZL) * (1 + 2 * (NL + 4) * UR)
            live_g = []
            for g in grp:
                sel = np.nonzero(rl >= g['a'])[0]
                if len(sel) == 0:
                    continue
                Ju, jinv = np.unique(jl[sel], return_inverse=True)
                nrg = len(sel); nJg = len(Ju); NBg = g['nb']; shg = (nJg, NBg, 15, nc)
                Sgg = _csr((np.ones(nrg), (jinv, np.arange(nrg))), shape=(nJg, nrg))
                Mg = Mr[sel]; Mag = Mar[sel]
                G0 = (Mg @ g['X0b']).reshape(nrg, NBg, 15, nc)
                G1 = np.stack([(Mg @ g['X1b'][i]) for i in range(3)]).reshape(3, nrg, NBg, 15, nc)
                Gr = (Mag @ g['Xrb'] + (8 * nw + 8) * UR * (Mag @ g['Xab'])).reshape(nrg, NBg, 15, nc)
                e = 0.5 * np.abs(rowm1[r0:r1][sel, None] + off[None, :]).astype(float)
                g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :], e[:, :, None])
                P0, P1, Pr = _mulx(G0, G1, Gr, g0[:, None], gx[:, None], gr[:, None])
                del G0, G1, Gr
                H0 = _tt_apply(P0)
                H1 = np.stack([_tt_apply(P1[i]) for i in range(3)])
                Hr = _tt_apply(Pr + 16 * UR * (np.abs(P0) + np.abs(P1).sum(axis=0)), absval=True) * (1 + 32 * UR)
                del P0, P1, Pr
                aH0 = np.abs(H0); sH1 = np.abs(H1).sum(axis=0)
                ml = mL1[r0:r1][sel][:, None, None, None]
                remrow = (0.5 * d * d * ml ** 2) * aH0 + (d * ml + 0.5 * d * d * ml ** 2) * sH1 + Hr + gam * (1 + 2 * d * ml) * (aH0 + sH1)
                Rem = (Sgg @ remrow.reshape(nrg, -1)).reshape(shg) * (1 + 16 * UR)
                del remrow, aH0, sH1, Hr
                HH = np.concatenate([H0.reshape(nrg, -1)] + [H1[i].reshape(nrg, -1) for i in range(3)], axis=1)
                del H1
                live_g.append(dict(Ju=Ju, jinv=jinv, nrg=nrg, shg=shg, cols=NBg * 15 * nc, HH=HH, H0f=H0.reshape(nrg, -1), Rem=Rem,
                                   m1=rowm1[r0:r1][sel].astype(float), m2=rowm2[r0:r1][sel].astype(float), ZB=g['ZB']))
                del H0
            selt = np.nonzero(rl >= k)[0]
            top = None
            if len(selt) and NAk:
                Jut, jinvt = np.unique(jl[selt], return_inverse=True)
                nrt = len(selt); nJt = len(Jut)
                Mt = Mr[selt]; Mat = Mar[selt]
                Q0 = (Mt @ A0).reshape(nrt, NAk, nc); Q1 = np.stack([(Mt @ A1[i]) for i in range(3)]).reshape(3, nrt, NAk, nc)
                Qr = (Mat @ Ar + (8 * nw + 8) * UR * (Mat @ Aa)).reshape(nrt, NAk, nc)
                ea = 0.5 * np.abs(rowm1[r0:r1][selt]).astype(float)
                h0, hx, hr = _powtm(Xc[None, :], Xh[None, :], Xe[None, :], Xlo[None, :], Xhi[None, :], ea[:, None])
                Q0, Q1, Qr = _mulx(Q0, Q1, Qr, h0[:, None], hx[:, None], hr[:, None])
                aQ0 = np.abs(Q0); sQ1 = np.abs(Q1).sum(axis=0); mla = mL1[r0:r1][selt][:, None, None]
                shA = (nJt, NAk, nc)
                Sgt = _csr((np.ones(nrt), (jinvt, np.arange(nrt))), shape=(nJt, nrt))
                RemA = (Sgt @ ((0.5 * d * d * mla ** 2) * aQ0 + (d * mla + 0.5 * d * d * mla ** 2) * sQ1 + Qr
                               + gam * (1 + 2 * d * mla) * (aQ0 + sQ1)).reshape(nrt, -1)).reshape(shA) * (1 + 16 * UR)
                QQ = np.concatenate([Q0.reshape(nrt, -1)] + [Q1[i].reshape(nrt, -1) for i in range(3)], axis=1)
                top = dict(Ju=Jut, jinv=jinvt, nrg=nrt, shA=shA, colsA=NAk * nc, QQ=QQ, Q0f=Q0.reshape(nrt, -1), RemA=RemA,
                           m1=rowm1[r0:r1][selt].astype(float), m2=rowm2[r0:r1][selt].astype(float))
                del Q0, Q1, Qr, aQ0, sQ1
            tp1 = time.time(); tP += tp1 - tp0; cp1 = time.process_time(); cP += cp1 - cp0
            for ib, (p1_, p2_) in enumerate(boxes):
                Y0 = YL.copy()
                Yj = np.zeros((5, nJc, 15, nc))
                for g in live_g:
                    ph = np.exp(1j * (g['m1'] * p1_ + g['m2'] * p2_)); ar_ = np.arange(g['nrg']); nJg = len(g['Ju'])
                    E0 = _csr((ph, (g['jinv'], ar_)), shape=(nJg, g['nrg']))
                    E1 = _csr((1j * d * g['m1'] * ph, (g['jinv'], ar_)), shape=(nJg, g['nrg']))
                    E2 = _csr((1j * d * g['m2'] * ph, (g['jinv'], ar_)), shape=(nJg, g['nrg']))
                    F = (E0 @ g['HH']).real
                    sh = g['shg']; cols = g['cols']
                    cj = np.empty((5,) + sh)
                    cj[0] = (E1 @ g['H0f']).real.reshape(sh); cj[1] = (E2 @ g['H0f']).real.reshape(sh)
                    for i in range(3):
                        cj[2 + i] = F[:, (i + 1) * cols:(i + 2) * cols].reshape(sh)
                    h0_, hj_ = _lin_abs(F[:, :cols].reshape(sh), cj, g['Rem'])
                    Y0[g['Ju']] += np.einsum('jbRx,bx->jRx', h0_, g['ZB'])
                    Yj[:, g['Ju']] += np.einsum('ljbRx,bx->ljRx', hj_, g['ZB'])
                if top is not None:
                    t_ = top
                    ph = np.exp(1j * (t_['m1'] * p1_ + t_['m2'] * p2_)); ar_ = np.arange(t_['nrg']); nJt = len(t_['Ju'])
                    E0 = _csr((ph, (t_['jinv'], ar_)), shape=(nJt, t_['nrg']))
                    E1 = _csr((1j * d * t_['m1'] * ph, (t_['jinv'], ar_)), shape=(nJt, t_['nrg']))
                    E2 = _csr((1j * d * t_['m2'] * ph, (t_['jinv'], ar_)), shape=(nJt, t_['nrg']))
                    FA = (E0 @ t_['QQ']).real
                    shA = t_['shA']; colsA = t_['colsA']
                    caj = np.empty((5,) + shA)
                    caj[0] = (E1 @ t_['Q0f']).real.reshape(shA); caj[1] = (E2 @ t_['Q0f']).real.reshape(shA)
                    for i in range(3):
                        caj[2 + i] = FA[:, (i + 1) * colsA:(i + 2) * colsA].reshape(shA)
                    a0_, aj_ = _lin_abs(FA[:, :colsA].reshape(shA), caj, t_['RemA'])
                    for i_ in range(2):
                        Y0[t_['Ju'], slot[i_]] += np.einsum('jax,ax->jx', a0_, wtop[i_])
                        Yj[:, t_['Ju'], slot[i_]] += np.einsum('ljax,ax->ljx', aj_, wtop[i_])
                Y0 = Y0 * (1 + 2 * (NA * 8 + 8) * UR) + ETA
                Yj_abs = np.abs(Yj).sum(axis=0) * (1 + 2 * (NA * 8 + 8) * UR)
                q0 = np.einsum('R,jRx->jx', CMUL, Y0 ** 2)
                qj = np.einsum('R,jRx,ljRx->ljx', CMUL, Y0, Yj)
                q2 = np.einsum('R,jRx->jx', CMUL, Yj_abs ** 2)
                junk = 64 * UR * (q0 + q2 + np.einsum('R,jRx->jx', CMUL, Y0 * Yj_abs))
                GJ2 = q0 + 2 * np.abs(qj).sum(axis=0) + q2 + junk
                GJb[ib, J0:J1] = np.sqrt(GJ2 * (1 + 8 * UR)) * (1 + 4 * UR)
                W0[ib] += q0.sum(axis=0) + junk.sum(axis=0)
                Wj[ib] += qj.sum(axis=1)
                W2[ib] += q2.sum(axis=0)
            tB += time.time() - tp1; cB += time.process_time() - cp1
            del live_g, top
        Gdom = GJb.max(axis=0)
        GJ = Gdom if full else Gdom[word_orbits(k)].max(axis=0)
        Gw2 = W0 + 2 * np.abs(Wj).sum(axis=1) + W2
        Gw = np.sqrt(Gw2.max(axis=0) * (1 + (64 + 2 * nJ) * UR)) * (1 + 4 * UR)
        res[k] = dict(GJ=GJ, Gmax=GJ.max(axis=0), Garg=GJ.argmax(axis=0), Gw=Gw, Gbox=GJb.max(axis=1), Gwbox=np.sqrt(Gw2),
                      NB=NB, NL=NL)
    timing['stage2t'] = time.time() - t0; timing['stage2t_X'] = tX; timing['stage2t_prep'] = tP; timing['stage2t_boxes'] = tB
    timing['cpu_stage2t'] = time.process_time() - c0; timing['cpu_stage2t_X'] = cX; timing['cpu_stage2t_prep'] = cP
    timing['cpu_stage2t_boxes'] = cB; timing['stage2'] = 'stage2r'
    return res




# ------------------------------------------------------------------ the per-cell interface
def _slice_s1(S1, bs):
    """stage 1's data for the cells bs (a slice of the last axis)"""
    out = dict(S1)
    for key in ('Lmid', 'Lrad', 'Amid', 'Arad', 'Llin', 'Alin'):
        if S1.get(key) is not None:
            out[key] = {k: v[..., bs] for k, v in S1[key].items()}
    return out


def side_of(cells):
    sideA = cells[:, 2, 1] <= 0
    sideB = cells[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    return np.where(sideA, 'A', 'B')


def ts_box_ids(cells):
    boxes = {}
    ids = np.zeros(len(cells), int)
    for i, c in enumerate(cells):
        key = (c[0, 0], c[0, 1], c[1, 0], c[1, 1])
        ids[i] = boxes.setdefault(key, len(boxes))
    return list(boxes.keys()), ids


def resolve_deep(deep, mu, mu_cut=1e-2):
    """PHI-F item 3: the length n0 from which words are bounded in Ball arithmetic (None: every word in Taylor models,
    the adopted copy).  'auto' (the default): n0 = 2 when mu < 1 and mu^(1/2) <= mu_cut, i.e. when every word of length
    >= 2 enters Y only through the columns stage2t bounds without phases (their weight's power of mu is <= mu_cut),
    else None.  The environment variable PHIC_DEEP ('off', 'auto' or an integer) replaces the argument 'auto' (an
    explicit argument wins)."""
    env = os.environ.get('PHIC_DEEP')
    if env is not None and deep == 'auto':
        deep = None if env == 'off' else (env if env == 'auto' else int(env))
    if deep == 'auto':
        return 2 if (mu < 1.0 and mu ** 0.5 <= mu_cut) else None
    return deep


def gphi_cells(bg, cells, chart_h, chart_hv, mu, kmax, kmin=0, K=3, mutant=None, ptab=None, verbose=False, method='tm', nb=4,
               full=False, jets=None, deep='auto', s2batch=None):
    """upper bounds over each cell (global-chart (t, sigma, x) boxes, (nc, 3, 2)) of G^Phi_J for every real word of
    length kmin..kmax, the element chart given by h_i (chart_h) and h'_j (chart_hv), at the given mu.
    jets: the cells' jets (F, (Ut, Vt, Xt)) as C3.cell_jets_tmk_shared returns them, of any order N' >= kmax (the letters'
    order-four or order-five jets); they are truncated to order kmax (the basis is ordered by total degree).
    deep (PHI-F item 3): see resolve_deep; None or PHIC_DEEP=off is the adopted copy.
    s2batch (PHI-F): stage 2 (method 'tm') in sub-batches of this many cells; None (the adopted copy) = the whole batch.
    Returns dict k -> {'GJ': (7^k, nc), 'Gmax', 'Garg', 'Gw': G^Phi_(k) bound (nc,)}, timing."""
    TK.set_order(K)
    timing = {}
    s2fun = stage2r if os.environ.get('PHIC_S2ROWS', '1') != '0' else stage2t     # PHI-F; 0 = the adopted stage2t
    deep = resolve_deep(deep, mu)
    timing['deep'] = deep
    t0 = time.time()
    cells = np.asarray(cells, float)
    nc = len(cells)
    N = kmax
    if jets is None:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    else:
        Fj, (Ut, Vt, Xt) = jets
        nidx = len(BJ.basis(N)[0])
        assert all(v.N >= N for v in Fj.values()), 'jets of order below kmax'
        assert all(v.c.c.shape[0] == TK.kc() for v in Fj.values()), 'jets of another Taylor-model order than K'   # R-PHI-C n8
        F = {k_: (v if v.N == N else BJet(v.c[:nidx], N)) for k_, v in Fj.items()}
    timing['jets'] = time.time() - t0
    # the p-tables over the full x-range for the cells' (t, sigma)-boxes
    t1 = time.time()
    boxes, bid = ts_box_ids(cells)
    if ptab is None:
        ptab = p_tables(bg, boxes, N)
    pt = {k_: v[:, bid] for k_, v in ptab.items()}
    timing['ptab'] = time.time() - t1
    ub = Ut.to_ball(); ulo = ub.mid - ub.rad; uhi = ub.mid + ub.rad
    nsup = n_sup(ulo, uhi, chart_h, chart_hv, mu, kmax)
    psup = p_sup(pt, nsup, mu, kmax)
    out = {k: dict(GJ=np.zeros((7 ** k, nc)), Gmax=np.zeros(nc), Garg=np.zeros(nc, int), Gw=np.zeros(nc)) for k in range(kmin, kmax + 1)}
    sides = side_of(cells)
    for side in ('A', 'B'):
        sel = np.nonzero(sides == side)[0]
        if len(sel) == 0:
            continue
        ts = time.time()
        Fs = {k_: BJet(v.c[:, sel], N) for k_, v in F.items()}
        Sd = Side(Fs, Ut[sel], Xt[sel], N, side, mutant=mutant)
        # rho^-1 e^(-2P_i) from the ORIGINAL fields (P_1 = P, P_2 = Q): in chart B the chart's P is Q and vice versa
        xb = Sd.Xb.c[0].to_ball() if isinstance(Sd.Xb.c[0], TK.TMK) else Sd.Xb.c[0]
        Xlo = np.maximum(xb.mid - xb.rad, 0.0); Xhi = xb.mid + xb.rad
        Xlo = np.maximum(Xlo * (1 - 4 * UR) - ETA, 0.0); Xhi = Xhi * (1 + 4 * UR) + ETA
        R = Fs['R']; xo = BJet.var(2, Xt[sel], N)
        P = smul(smul(mul(xo + 1.0, Fs['m']), 2.0) - mul(1.0 - xo, Fs['n']), 1 / 3)
        Q = smul(smul(mul(1.0 - xo, Fs['n']), 2.0) - mul(xo + 1.0, Fs['m']), 1 / 3)
        rhoP = [tr(mul(Sd.irho, smul(P, -2.0).exp()), 0).c[0].absup(),          # R-PHI-C n5: the two branches were equal
                tr(mul(Sd.irho, smul(Q, -2.0).exp()), 0).c[0].absup()]
        rhoP = [np.asarray(r_) * (1 + 16 * UR) for r_ in rhoP]
        tm = {}
        if kmin == 0:
            T2 = tr(Sd.T2, 0); w0 = tr(Sd.w, 0)
            iT2 = T2.recip()
            ex = smul(mul(iT2, iT2), 4.0) + smul(mul(T2, T2), 0.25) + mul(w0, smul(iT2, 4.0) + T2) + 5.0
            g0 = mul(tr(Sd.irho, 0), ex.sqrt())
            G0 = np.asarray(g0.c[0].absup()) * (1 + 16 * UR)
            out[0]['GJ'][0, sel] = G0; out[0]['Gmax'][sel] = G0; out[0]['Gw'][sel] = G0
        if Sd.irho_pick is not None:
            tm['irho_rinv4_cells'] = int(np.sum(Sd.irho_pick)); tm['irho_pick'] = [int(v) for v in np.ravel(Sd.irho_pick)]
        if kmax >= 1:
            S1 = stage1(Sd, kmax, tm, lin=(method == 'tm'), deep=deep)
            if method == 'tm' and (s2batch is None or s2batch >= len(sel)):
                xl = tlin(Sd.Xb)
                res = s2fun(S1, Sd, kmax, max(kmin, 1), mu, nsup[:, sel], psup[:, :, sel], tm, xl, rhoP, nb=nb, full=full,
                              mutant=mutant)
            elif method == 'tm':
                # PHI-F: stage 1 on the whole batch (its cost is mostly per operation, not per cell), stage 2 in
                # sub-batches of s2batch cells (its cost and memory are per cell); every step of stage 2 is cellwise
                xl = tlin(Sd.Xb)
                res = {}
                for b0 in range(0, len(sel), s2batch):
                    bs = slice(b0, b0 + s2batch)
                    tmb = {}
                    rb = s2fun(_slice_s1(S1, bs), Sd, kmax, max(kmin, 1), mu, nsup[:, sel][:, bs], psup[:, :, sel][:, :, bs], tmb,
                                 (xl[0][bs], xl[1][:, bs], xl[2][bs]), [r_[bs] for r_ in rhoP], nb=nb, full=full, mutant=mutant)
                    for k_, v_ in tmb.items():        # times add up over the sub-batches; labels are copied
                        tm[k_] = (tm.get(k_, 0.0) + v_) if isinstance(v_, (int, float)) else v_
                    for k, r in rb.items():
                        if k not in res:
                            res[k] = {f: r[f] for f in ('GJ', 'Gmax', 'Garg', 'Gw')}
                        else:
                            res[k]['GJ'] = np.concatenate([res[k]['GJ'], r['GJ']], axis=1)
                            for f in ('Gmax', 'Garg', 'Gw'):
                                res[k][f] = np.concatenate([res[k][f], r[f]])
            elif method == 'cover':
                res = stage2c(S1, Sd, kmax, max(kmin, 1), mu, nsup[:, sel], psup[:, :, sel], tm, Xlo, Xhi, rhoP, nb=nb, full=full,
                              mutant=mutant)
            else:
                res = stage2(S1, Sd, kmax, max(kmin, 1), mu, nsup[:, sel], psup[:, :, sel], tm, Xlo, Xhi, rhoP, mutant=mutant)
            for k, r in res.items():
                out[k]['GJ'][:, sel] = r['GJ']; out[k]['Gmax'][sel] = r['Gmax']; out[k]['Garg'][sel] = r['Garg']
                out[k]['Gw'][sel] = r['Gw']
        timing['side' + side] = tm
        timing['side' + side + '_total'] = time.time() - ts
    timing['total'] = time.time() - t0
    return out, timing


# ------------------------------------------------------------------ elements (Appendix C's layouts)
XI0 = -math.asinh(4500); XIA = -math.asinh(500); XIS = -math.asinh(50)
VUSE = [(0.5, 2 + 3 / 80), (2 - 3 / 80, 3.5)]; VBOX = [(0.5, 2.1231), (1.8769, 3.5855)]
LAY = {'A': dict(c=[-8.01], d=11 / 200, top=XIA, box=[(-9.105, -7.891), (-8.13, -6.842)]),
       'S2': dict(c=[-6.86], d=14 / 125, top=XIS, box=[(-9.105, -6.616), (-7.105, -4.473)]),
       'S1': dict(c=[-7.61, -6.11], d=3 / 40, top=XIS, box=[(-9.105, -7.447), (-7.777, -5.943), (-6.273, -4.517)])}
for _L in LAY.values():
    _cc = [XI0 + _L['d']] + _L['c'] + [_L['top'] - _L['d']]
    _L['use'] = [(_cc[i] - _L['d'], _cc[i + 1] + _L['d']) for i in range(len(_cc) - 1)]
    _L['use'][0] = (XI0, _L['use'][0][1]); _L['use'][-1] = (_L['use'][-1][0], _L['top'])
    _L['h'] = [(b - a) / 2 for (a, b) in _L['box']]
HV = [(b - a) / 2 for (a, b) in VBOX]


def xi_to_t(xi):
    return (xi - CL.CHART.xa) / CL.CHART.h - 1.0


def v_to_s(v):
    return (2 * v - CL.CHART.va - CL.CHART.vb) / (CL.CHART.vb - CL.CHART.va)


def element_cells(lay, i, j, nt, ns, nxh):
    """a cover of the use box U_ij (xi x v) by nt x ns x (2 nxh) global-chart cells, endpoints on the 2^-24 grid,
    rounded outward"""
    xa, xb = LAY[lay]['use'][i]; va, vb = VUSE[j]
    ta, tb = xi_to_t(xa), xi_to_t(xb); sa, sb = v_to_s(va), v_to_s(vb)
    g = 2.0 ** -24
    tg = np.linspace(ta, tb, nt + 1); sg = np.linspace(sa, sb, ns + 1)
    tg = np.round(tg / g) * g; sg = np.round(sg / g) * g
    tg[0] = math.floor(ta / g) * g; tg[-1] = math.ceil(tb / g) * g
    sg[0] = math.floor(sa / g) * g; sg[-1] = math.ceil(sb / g) * g
    xg = np.linspace(-1, 1, 2 * nxh + 1)
    cells = [[[tg[a], tg[a + 1]], [sg[b], sg[b + 1]], [xg[c], xg[c + 1]]] for a in range(nt) for b in range(ns) for c in range(2 * nxh)]
    return np.array(cells, float)


def element_grid(lay, i, j, ht=2.0 ** -5, hs=2.0 ** -4, hx=2.0 ** -4):
    """(nt, ns, nxh) whose cells have global-chart half-widths at most (ht, hs, hx): the widths measured to hold the
    enclosure (t: 2^-4 falls off a cliff, x150 at k = 3 at A(1,0); sigma and x wider than 2^-4 untested, and at 0.25 / 0.5
    the frame's TMK enclosure fails outright)"""
    xa, xb = LAY[lay]['use'][i]; va, vb = VUSE[j]
    dt = xi_to_t(xb) - xi_to_t(xa); ds = v_to_s(vb) - v_to_s(va)
    return (math.ceil(dt / (2 * ht)), math.ceil(ds / (2 * hs)), math.ceil(1.0 / (2 * hx)))


def gphi_element(bg, lay, i, j, mu, kmax, grid=None, nb=4, batch=12, method='tm', K=3, log=None, cells=None, deep='auto', s2batch=None):
    """upper bounds of the numbers G^Phi_J(V), |J| <= kmax, on V = int U_ij of element (i, j) of layout lay (element chart
    h_i, h'_j), at mu: the max over a cover of the closed use box U_ij by global-chart cells (grid = nt x ns x (2 nxh),
    endpoints on the 2^-24 grid, rounded outward; default element_grid(), half-widths (2^-5, 2^-4, 2^-4); or the given
    cells, which must cover U_ij x [-1, 1] for the result to be the element's).  Returns per k: GJ (7^k,), Gmax, Garg, Gw
    (G^Phi_(k)), and G^rho = max over k <= kmax of Gmax (with mu = 1, kmax = 3: the number of eq:appc-target)."""
    if cells is None:
        cells = element_cells(lay, i, j, *(grid if grid is not None else element_grid(lay, i, j)))
    sides = side_of(cells)
    acc = {k: dict(GJ=np.zeros(7 ** k), Gw=0.0) for k in range(kmax + 1)}
    percell = {k: np.zeros((len(cells), 2)) for k in range(kmax + 1)}
    t0 = time.time(); tms = []
    batches = [ids[b0:b0 + batch] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), batch)]
    done = 0
    for sel in batches:
        out, tm = gphi_cells(bg, cells[sel], LAY[lay]['h'][i], HV[j], mu, kmax, 0, K=K, method=method, nb=nb, deep=deep, s2batch=s2batch)
        tms.append(tm)
        for k in out:
            acc[k]['GJ'] = np.maximum(acc[k]['GJ'], out[k]['GJ'].max(axis=1))
            acc[k]['Gw'] = max(acc[k]['Gw'], float(out[k]['Gw'].max()))
            percell[k][sel, 0] = out[k]['Gmax']; percell[k][sel, 1] = out[k]['Gw']
        done += len(sel)
        if log:
            print('  element %s(%d,%d) mu %g: cells %d/%d, %.0f s' % (lay, i, j, mu, done, len(cells), time.time() - t0), file=log, flush=True)
    res = {}
    for k in acc:
        res[k] = dict(GJ=acc[k]['GJ'], Gmax=float(acc[k]['GJ'].max()), Garg=int(acc[k]['GJ'].argmax()), Gw=acc[k]['Gw'])
    res['Grho'] = max(res[k]['Gmax'] for k in range(kmax + 1))
    res['percell'] = percell; res['cells'] = cells; res['time'] = time.time() - t0; res['timing'] = tms
    return res



def p_tables_x(bg, t, s, xnodes, N, eps=2.0 ** -24):
    """p-table maxima over thin cells at the x-nodes of one (t, sigma) point (gres5's sup over its x-nodes, D2): (NA,)"""
    cells = np.array([[[t - eps, t + eps], [s - eps, s + eps], [xn - eps, xn + eps]] for xn in xnodes])
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    x = BJet.var(2, Xt, N); xp1 = x + 1.0; om = 1.0 - x
    P = smul(smul(mul(xp1, F['m']), 2.0) - mul(om, F['n']), 1 / 3)
    Q = smul(smul(mul(om, F['n']), 2.0) - mul(xp1, F['m']), 1 / 3)
    fs = (('P', smul(P, 2.0).exp()), ('Q', smul(Q, 2.0).exp()), ('S', smul(P + Q, -2.0).exp()))
    return {nm: np.array([np.asarray(f.deriv_value(a).absup()).max() for a in basisN(N)]) for nm, f in fs}


# the float fixture: gres5 (P-RES2's program, fl/gres5.py md5 1b280829) variant v5 at the lattice node
# (t, sigma) = (-0.18798625, 0.17333335), seed 1, layout A element (1, 1), mu = 1, max over x in {-0.25, -0.1875, -0.125}
# and its phases, p^(i) as gres takes it (sup over those x-nodes): (Gmax, Gw) per k
FIX_NODE = (-0.18798625, 0.17333335, (-0.25, -0.1875, -0.125))
FIX = {0: (0.23619843, 0.23619843), 1: (1.35574848, 1.60389028), 2: (3.28824951, 6.85686516), 3: (12.37603478, 31.0785838)}


def _gram_check(bg, mutant=None, tol=1e-10):
    """the complex frame (E+, E-, eps, epsbar, f') against k = g + 2 E0 E0 at thin cells on both sides: k(E+-, E+-) = 1,
    k(eps, epsbar) = 1, k(f', f') = -1, every other component 0.  Returns the largest deviation (beyond the balls' radii)."""
    TK.set_order(3)
    eps = 2.0 ** -24
    worst = 0.0
    for xs, side in (((-0.25, -0.6), 'A'), ((0.25, 0.6), 'B')):
        cells = np.array([[[FIX_NODE[0] - eps, FIX_NODE[0] + eps], [FIX_NODE[1] - eps, FIX_NODE[1] + eps], [x - eps, x + eps]] for x in xs])
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, 1)
        Sd = Side(F, Ut, Xt, 1, side, mutant=mutant)
        kd = Sd.C.kmetric()[1]
        comps = Sd.frame_comps(Ten('dd', (0, 0), kd.c, 0))
        expect = {(0, 0): 1.0, (1, 1): 1.0, (2, 3): 1.0, (4, 4): -1.0}
        for c_, (M, N_) in enumerate(CIJ):
            m_, r_ = tball(comps[c_])
            dev = np.maximum(np.abs(m_ - expect.get((M, N_), 0.0)) - r_, 0.0).max()
            worst = max(worst, float(dev))
    return worst


def selftest(verbose=True):
    """(1) the frame's Gram matrix (a mutant without eps's zb-component must fail); (2) the enclosure at thin cells at
    FIX_NODE with p as gres takes it contains gres5's floats and is within x1.2 (Gmax) / x1.3 (Gw) of them, k <= 3;
    (3) NEGATIVE CONTROL: the same with the W5 term dropped (mutant drop_q5) must fall below a float, i.e. the check
    in (2) must reject it; (4) the phase domain [0, pi/4]^2 with the Klein images equals the whole torus, every word, k <= 2."""
    say = (lambda *a: print(*a, flush=True)) if verbose else (lambda *a: None)
    T0 = time.time()
    bg = CL.Background(1)
    ok = True
    g = _gram_check(bg); gm = _gram_check(bg, mutant='drop_epszb')
    say('gram: deviation %.2e (want <= 1e-10); mutant drop_epszb %.2e (want > 1e-3)' % (g, gm))
    ok &= g <= 1e-10 and gm > 1e-3
    t, s_, xs = FIX_NODE; eps = 2.0 ** -24
    pt = p_tables_x(bg, t, s_, xs, 3)
    cells = np.array([[[t - eps, t + eps], [s_ - eps, s_ + eps], [x - eps, x + eps]] for x in xs])

    def run(mutant, kmax=3, **kw):
        out, tm = gphi_cells(bg, cells, LAY['A']['h'][1], HV[1], 1.0, kmax, 0, K=3, ptab={k_: v[:, None] for k_, v in pt.items()},
                             method=kw.get('method', 'tm'), nb=kw.get('nb', 4), full=kw.get('full', False), mutant=mutant,
                             deep=kw.get('deep', 'auto'))
        return out

    def contains(out, kmax=3, say_=True):
        good = True; tight = True
        for k in range(kmax + 1):
            gm_, gw_ = float(out[k]['Gmax'].max()), float(out[k]['Gw'].max())
            fm, fw = FIX[k]
            good &= gm_ >= fm and gw_ >= fw
            tight &= gm_ <= 1.2 * fm and gw_ <= 1.3 * fw
            if say_:
                say('  k %d: Gmax %.6g / float %.6g = %.4f   Gw %.6g / float %.6g = %.4f' % (k, gm_, fm, gm_ / fm, gw_, fw, gw_ / fw))
        return good, tight
    say('enclosure at FIX_NODE (method tm, nb 4):')
    full_ = run(None)
    good, tight = contains(full_)
    say('  contains the floats: %s; within x1.2 / x1.3: %s' % (good, tight))
    ok &= good and tight
    say('negative control (mutant drop_q5, must be rejected):')
    goodm, _ = contains(run('drop_q5'))
    say('  rejected: %s' % (not goodm))
    ok &= not goodm
    say('phase domain [0, pi/4]^2 + Klein images vs the whole torus (nb 1, k <= 2):')
    a = run(None, kmax=2, nb=1); b = run(None, kmax=2, nb=1, full=True)
    # words whose Lie derivative vanishes identically (K12, K34 on the U(1)^2-invariant fields) give 0 in both
    rel = lambda x, y: float(np.max(np.where(y > 0, np.abs(x - y) / np.where(y > 0, y, 1.0), np.where(x == 0, 0.0, np.inf))))
    dmax = max(rel(a[k]['GJ'], b[k]['GJ']) for k in (1, 2))
    dw = max(rel(a[k]['Gw'], b[k]['Gw']) for k in (1, 2))
    nz = sum(int(np.sum(b[k]['GJ'] == 0)) for k in (1, 2))
    say('  largest relative difference: words %.2e, root over the words %.2e (want <= 1e-12); %d word-cell values are 0 in both'
        % (dmax, dw, nz))
    ok &= dmax <= 1e-12 and dw <= 1e-12
    if os.environ.get('PHIC_DEEP', 'auto') != 'off':
        # PHI-F item 3: the Ball words forced (deep = 2) at mu = 1, where they also enter the phase boxes: the same
        # containment and tightness, the same negative control, and the ratio to the full computation above
        say('PHI-F: words of length >= 2 in Ball arithmetic (deep = 2, forced at mu = 1), at FIX_NODE:')
        fast = run(None, deep=2)
        goodf, tightf = contains(fast)
        rat = [float(fast[k]['Gmax'].max() / full_[k]['Gmax'].max()) for k in range(4)]
        ratw = [float(fast[k]['Gw'].max() / full_[k]['Gw'].max()) for k in range(4)]
        say('  contains the floats: %s; within x1.2 / x1.3: %s; fast / full Gmax %s, Gw %s'
            % (goodf, tightf, ' '.join('%.6f' % r for r in rat), ' '.join('%.6f' % r for r in ratw)))
        ok &= goodf and tightf
        # R-PHI-F m: the one figure that sees a fault in the Ball path itself is fast / full; at these thin cells it is
        # within 4e-6 of 1 (the lemma orders neither way), so require it within 1e-3 at every k
        near = max(abs(r - 1.0) for r in rat + ratw) <= 1e-3
        say('  fast / full within 1e-3 of 1 at every k: %s' % near)
        ok &= near
        say('  negative control (drop_q5, deep = 2, must be rejected):')
        goodfm, _ = contains(run('drop_q5', deep=2))
        say('  rejected: %s' % (not goodfm))
        ok &= not goodfm
        # R-PHI-F m: a control in the new path (drop_q5 acts in stage 2 and is decided at k1, where no Ball word enters):
        # the stacked Ball words stored cell-major instead of q-major must be rejected
        say('  negative control (ball_scramble, deep = 2, must be rejected):')
        scr = run('ball_scramble', deep=2)
        goods, tights = contains(scr)
        rs = [float(scr[k]['Gmax'].max() / full_[k]['Gmax'].max()) for k in range(4)] + \
             [float(scr[k]['Gw'].max() / full_[k]['Gw'].max()) for k in range(4)]
        nears = max(abs(r - 1.0) for r in rs) <= 1e-3
        say('  scrambled / full Gmax %s, Gw %s; rejected: %s' % (' '.join('%.6f' % r for r in rs[:4]),
                                                             ' '.join('%.6f' % r for r in rs[4:]),
                                                             not (goods and tights and nears)))
        ok &= not (goods and tights and nears)
    say('SELFTEST', 'PASS' if ok else 'FAIL', '(%.0f s)' % (time.time() - T0))
    return ok


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest() else 1)
