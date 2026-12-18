"""WP-G1: ||C_(.0)|| enclosed on chart boxes -- the producer the f port needs and no builder had.

Definition (87:4544, lem:tl5-hf-quasilinear (a)): ||C_(.0)|| is the norm of Psi -> (C(F_M, E_0) Psi)_M on symmetric
2-tensors, with (C_ab h)_mn = -R^r_mab h_rn - R^r_nab h_mr (def:tl5-hf-operators, 87:3716-3717).

Method: PORT-B's order-2 machinery (pb/order2.py, RIG-S3-A2 item 2, which encloses ||C_(.1)|| the same way for
lem:tl5-hf-recovery): order-2 TMK jets of the background on each box (cells3.cell_jets_tmk_shared), the frame Riemann
tensor R_ABCD in the k-orthonormal frame (E0, E1, f1, f2, f3) at phi = 0 (order2.frame_riemann; the norms are
T^2-invariant), the operator Psi -> (C(F_M, F_b) Psi)_(M = 0..4) as a Ball matrix (75 x 15) in the orthonormal basis of
S_p, and its operator norm bounded above by order2.opnorm_bounds.  The one change from order2.op_matrices is the second
slot: frame index 0 (E_0) in place of 1 (E_1).  op_matrices_b(R, b) below is order2.op_matrices' C block with b a
parameter; b = 1 reproduces PORT-B's C1 exactly (checked in the selftest).

API: c0_boxes(boxes, bg=None) -> dict(C0_up, C0_lo, C1_up, C1_lo, frame_dev, R_lo, R_hi) per box (n,); boxes (n, 3, 2)
in (t, sigma, x), none straddling x = 0 (split first: split_x0)."""
import os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'pb'))
import ball as BL                       # noqa: E402
import order2 as O2                     # noqa: E402
import cells as CL                      # noqa: E402
import cells3 as C3                     # noqa: E402
import che as CH                        # noqa: E402


def op_matrices_b(R, b):
    """(n, 75, 15) Ball matrix of Psi -> (C(F_A, F_b) Psi)_(A = 0..4) in order2.EB's basis (order2.op_matrices with b)"""
    eta = O2.ETAV
    EBb = BL.Ball(O2.EB, np.abs(O2.EB) * O2.EBERR)
    Cs = []
    for A in range(5):
        Rc = BL.Ball(R.mid[:, :, :, A, b] * eta[None, :, None], R.rad[:, :, :, A, b].copy())    # R^C_(M A b)
        Lc = -(BL.einsum('pCM,kCN->pkMN', Rc, EBb) + BL.einsum('pCN,kMC->pkMN', Rc, EBb))
        Cs.append(BL.einsum('jMN,pkMN->pjk', EBb, Lc))
    return BL.concatenate(Cs, axis=1)


def split_x0(boxes):
    """boxes straddling x = 0 split in two (both halves keep the parent's index): (boxes', parent index)"""
    b = np.asarray(boxes, float)
    st = (b[:, 2, 0] < 0) & (b[:, 2, 1] > 0)
    out = [b[~st]]; par = [np.nonzero(~st)[0]]
    if st.any():
        lo = b[st].copy(); lo[:, 2, 1] = 0.0
        hi = b[st].copy(); hi[:, 2, 0] = 0.0
        out += [lo, hi]; par += [np.nonzero(st)[0]] * 2
    return np.concatenate(out), np.concatenate(par)


_BG = {}


def background(seed=1):
    if seed not in _BG:
        _BG[seed] = CL.Background(seed)
    return _BG[seed]


def c0_boxes(boxes, seed=1, batch=64):
    bg = background(seed)
    bx, par = split_x0(boxes)
    n0 = len(boxes)
    acc = {k: np.full(n0, -np.inf) for k in ('C0_up', 'C1_up', 'frame_dev', 'R_hi')}
    acc.update({k: np.full(n0, np.inf) for k in ('C0_lo', 'C1_lo', 'R_lo')})
    for s0 in range(0, len(bx), batch):
        B = bx[s0:s0 + batch]; P = par[s0:s0 + batch]
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, B, 2)
        sideA = B[:, 2, 1] <= 0; sideB = B[:, 2, 0] >= 0
        for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
            sel = np.nonzero(msk)[0]
            if len(sel) == 0:
                continue
            Fs = {k: CH.BJet(v.c[:, sel], 2) for k, v in F.items()}
            C = CH.Chart(Fs, Ut[sel], Xt[sel], 2, side=side)
            R, G = O2.frame_riemann(C)
            c0u, c0l, _ = O2.opnorm_bounds(op_matrices_b(R, 0))
            c1u, c1l, _ = O2.opnorm_bounds(op_matrices_b(R, 1))
            nn = len(sel)
            dev = np.max(np.abs(np.asarray((G - BL.Ball(np.broadcast_to(np.diag(O2.ETAV), G.shape).copy(),
                                                        np.zeros(G.shape))).absup(), float)).reshape(nn, -1), axis=1)
            rlo, rhi = O2._rng(Fs['R'])
            pp = P[sel]
            for k, v in (('C0_up', c0u), ('C1_up', c1u), ('frame_dev', dev), ('R_hi', rhi)):
                np.maximum.at(acc[k], pp, np.ravel(v))
            for k, v in (('C0_lo', c0l), ('C1_lo', c1l), ('R_lo', rlo)):
                np.minimum.at(acc[k], pp, np.ravel(v))
    return acc
