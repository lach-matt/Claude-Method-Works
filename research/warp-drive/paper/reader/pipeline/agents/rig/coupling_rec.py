"""RIG-S1: the coupling recursion of levelG.py's couplings() (lines 82-130), isolated so that it can be replaced by the
lemma P-RIG0 drafts.  Two parts:
  per_order_inputs(): the per-order, per-letter quantities d[s] (s = 0..N-1) the recursion consumes: same-level column
      bound cs, exact per-component same-level norms mv (P-HF's frak C_jj), the commutator operator norms P1, P0, the
      second-commutator principal terms P2, P3, the norm of pi_11 (Q11), and their sup-over-words versions (_x);
      at order s each is the order-0 per-letter quantity times the growth ratio of the order-s words (g = GQr[s] in
      quadrature over the words, gx = GXr[s] the sup over the words) -- the ratios come from the growth model
      (levelG) or from the exact Lie derivatives (lamexc.py);
  recursion(): the DP over the levels (deduced from eq:tl5-hf-system and lem:tl5-hf-recovery in the record):
      C[j][j'] (npts, 4) per component (+, -, par, 0), qq[j][j'], a[j], b[j], al[j][j'], bl[j][j'].
couplings() of levelG == recursion(N, per_order_inputs(...)) exactly (checked by check_coupling_rec.py)."""
import math, numpy as np
SQ = math.sqrt
LAST = {}                     # log10 exact/program of the replaced inputs, per order (median, max over the nodes)


def per_order_inputs(N, q, ex, geo, GQr, GXr, DZ1, DZ2=None, exact=None):
    """exact: None, or per-order arrays (mexact.py) of def:tl5-hfxi-terms: Mp, Mm, Mpar (M_(m,+-par)), H (H_m), Hpr (H'_m),
    Mpr (M'_m), which then replace mv, Q11, X11 and sqrt7 cs_x"""
    O2, c, nX = geo['O2'], geo['c'], geo['nX']
    Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
    RC = (SQ(3) + 8 / 3) * Krec
    r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
    if DZ2 is None:
        Kmax = ex['R'] * np.maximum.reduce([np.exp(-(ex['P'] + ex['Q'])), np.exp(ex['P']), np.exp(ex['Q'])])
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)                     # estimate: D^2 Z = Riem(Z, .) for a Killing field
    lam0 = q['pitot']; xp0 = np.maximum(q['pi_T'], q['pi_E'])
    rm = q['ex_mfull'] / np.maximum(q['cs'], 1e-30)
    csup0 = np.maximum(q['cs_T'], q['cs_E']) * rm
    mvec = np.stack([q['ex_mp'], q['ex_mm'], q['ex_mpar'], 0 * q['ex_mp']], -1)
    per = []
    for s in range(N):
        g, gx = GQr[s], GXr[s]
        Lq = lam0 * g; Lx = xp0 * gx
        d = dict(cs=q['cs'] * g, mv=mvec * g[:, None], P1=q['P1'] * g, P0=q['P0'] * g, P2=Lq * RC * SQ(7) * 3 * DZ1,
                 P3=Lq * (RC * SQ(7) * 2 * DZ2 + r0), Q11=q['ex_pi11'] * g,
                 cs_x=csup0 * gx, P1_x=np.maximum(q['P1_T'], q['P1_E']) * gx, P0_x=np.maximum(q['P0_T'], q['P0_E']) * gx,
                 P2_x=Lx * RC * SQ(7) * 3 * DZ1, P3_x=Lx * (RC * SQ(7) * 2 * DZ2 + r0), X11=q['ex_pi11'] * gx)
        if exact is not None and s < len(exact['H']):
            r_ = lambda a_, b_: [float(np.median(np.log10(np.maximum(a_, 1e-300) / np.maximum(b_, 1e-300)))), float(np.max(np.log10(np.maximum(a_, 1e-300) / np.maximum(b_, 1e-300)))),
                                 float(np.log10(np.max(a_) / np.max(b_)))]
            LAST[s] = dict(Mp=r_(exact['Mp'][s], d['mv'][:, 0]), Mm=r_(exact['Mm'][s], d['mv'][:, 1]), Mpar=r_(exact['Mpar'][s], d['mv'][:, 2]),
                           H=r_(exact['H'][s], d['Q11']), Hpr=r_(exact['Hpr'][s], d['X11']), Mpr=r_(exact['Mpr'][s], SQ(7) * d['cs_x']))
            if s >= 1:                # m = 0: the program's exactm values at the nodes are already the torus max (mexact check)
                d['mv'] = np.stack([exact['Mp'][s], exact['Mm'][s], exact['Mpar'][s], 0 * exact['Mp'][s]], -1)
                d['Q11'] = exact['H'][s]
                d['X11'] = exact['Hpr'][s]  # (m = 0 keeps the quadrature, an upper bound of H'_0)
            d['cs_x'] = exact['Mpr'][s] / SQ(7)
        per.append(d)
    return per


def recursion(N, per, npts, MULT1=False):
    z4 = np.zeros((npts, 4))
    C = [[z4.copy() for _ in range(N + 1)] for _ in range(N + 1)]
    qq = [[np.zeros(npts) for _ in range(N + 1)] for _ in range(N + 1)]
    a = [np.zeros(npts) for _ in range(N + 1)]; b = [np.ones(npts) for _ in range(N + 1)]
    al = [[np.zeros(npts) for _ in range(N + 1)] for _ in range(N + 1)]
    bl = [[np.zeros(npts) for _ in range(N + 1)] for _ in range(N + 1)]
    for j in range(N + 1):
        qq[j][j] = np.ones(npts); bl[j][j] = np.ones(npts)
    w = np.array([1 / SQ(2), 1 / SQ(2), 1.0, 0.0])
    for j in range(1, N + 1):
        for s in range(j):
            m = math.comb(j, s + 1); d = per[s]; j1, j0 = j - s, j - 1 - s
            C[j][j1] += (1 if (MULT1 and s == 0) else m) * d['mv']
            C[j][j0] += m * (d['P2'] + d['P1'])[:, None] * w[None]
            C[j][j0][:, 3] += m * (d['P3'] + d['P0'])
            for jj in range(j0 + 1):
                C[j][jj] += m * d['Q11'][:, None] * C[j0][jj]
                qq[j][jj] += m * d['Q11'] * qq[j0][jj]
                bl[j][jj] += m * d['X11'] * bl[j0][jj]
            a[j] += m * (SQ(7) * d['cs_x'] + d['P2_x'] + d['P1_x'] + d['P3_x'] + d['P0_x'] + d['X11'] * a[j0])
            al[j][j1] += m * SQ(7) * d['cs_x']
            al[j][j0] += m * (d['P2_x'] + d['P1_x'] + d['P3_x'] + d['P0_x'])
            for jj in range(j0 + 1):
                al[j][jj] += m * d['X11'] * al[j0][jj]
            b[j] += m * d['X11'] * b[j0]
    return C, qq, a, b, bl, al
