"""RIG-S1 (computed): the terms of one commutator of def:tl5-hfxi-terms (P-RIG0) whose operators are the leading
coefficients p^2_K, exactly, per order m = 0..3, at the nodes of a lattice:
    M_(m,k) (k = +, -, par) and M_m: operator norms of v -> (p^2_K . R^V v)_K over the words K of length m + 1;
    M'_m = max_K sum_Z |v_Z -> p^2_K . R^V v|;  H_m = |(p^2_K . R^L)_K| = (sum_K |pi_K^11|^2)^1/2;  H'_m = max_K |pi_K^11|;
with p^2_K the contraction with -L_(Z1)..L_(Zm) (pi^(Z_(m+1)))^(ab) (the (2,0) tensor: L_W p^2 = L_W of it,
def:tl5-hf-triples), R^V and R^L the parts of the recovery map of lem:tl5-hf-recovery (as g0c/exactm.py builds them: the
second derivatives through 1/|T| and the coefficients c^ab_j of lem:tl5-hf-fields (a)), the sup over the phases of [0, pi/4]^2
(the symmetries of the families), real words reconstructed from complex single-mode ones (lie5c).  m = 0 is G0c's exactm over the
torus instead of three phases.  The other terms (F_(m,k), F'_m: the coefficients p^1_K, p^0_K and the parts R^D, R^Y) are not
computed here.  usage: mexact.py SEED GRID C0 C1   (env MEX_BS, MEX_OUT, MEX_NPH)"""
import sys, os, time, itertools, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S, geom as Gm
from jets import Jet
import lie5 as L5, lie5c as LC

SEED = int(sys.argv[1]); GRID = sys.argv[2]; C0, C1 = int(sys.argv[3]), int(sys.argv[4])
BS = int(os.environ.get('MEX_BS', '5')); OUT = os.environ.get('MEX_OUT', 'mexact'); NPH = int(os.environ.get('MEX_NPH', '4'))
N0 = 4; MMAX = 3
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
G = np.load(GRID); tg, sg, xg = G['tg'], G['sg'], G['xg']
gname = os.path.splitext(os.path.basename(GRID))[0]
os.makedirs(OUT, exist_ok=True)
nsb = (len(sg) + BS - 1) // BS
chunks = [(it, jb) for it in range(len(tg)) for jb in range(nsb)]
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
PHA = np.array(LC.phase_samples(NPH))
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
ZR = ['T', 'K13', 'K14', 'K23', 'K24']
ETA = np.diag(Gm.ETA)


def coef_at(B, p1, p2):
    """the recovery's V-part as exactm.py: coef[p, Z, A, B, a] (Z over T, K12, K34, K13, K14, K23, K24)"""
    P = B.P; Gv = B.G.a[0][:, :, 0, :].transpose(2, 0, 1); E = B.E; nX = B.nX; X = B.X
    c1, s1, c2, s2 = np.cos(p1), np.sin(p1), np.cos(p2), np.sin(p2)
    r = np.sqrt(1 - X ** 2); ta = np.sqrt((1 - X) / (1 + X)); ct = np.sqrt((1 + X) / (1 - X))
    trig = {'13': (c1 * c2, s1 * c2, -c1 * s2), '14': (c1 * s2, s1 * s2, c1 * c2), '23': (s1 * c2, -c1 * c2, -s1 * s2), '24': (s1 * s2, -c1 * s2, s1 * c2)}
    Zs = {'12': np.stack([0 * X, 0 * X, 0 * X, 1 + 0 * X, 0 * X], 1), '34': np.stack([0 * X, 0 * X, 0 * X, 0 * X, 1 + 0 * X], 1)}
    for nm, tr in trig.items():
        Zs[nm] = np.stack([0 * X, 0 * X, -2 * tr[0] * r, ta * tr[1], ct * tr[2]], 1)
    names = ['12', '34', '13', '14', '23', '24']
    vecs = np.stack([np.einsum('pAm,pmn,pn->pA', E, Gv, Zs[nm])[:, 2:] for nm in names], 1)      # (P, 6, 3)
    Mjl = np.einsum('pij,pik->pjk', vecs, vecs)
    cab = np.linalg.solve(Mjl, vecs.transpose(0, 2, 1))                                            # (P, 3, 6)
    coef = np.zeros((P, 7, 5, 5, 5)); iT = 1 / nX
    for A in range(5):
        for Bb in range(5):
            if A != 1 and Bb != 1:
                if Bb == 0:
                    coef[:, 0, A, Bb, A] += iT
                else:
                    coef[:, 1:, A, Bb, A] += cab[:, Bb - 2]
            elif A != 1 or Bb != 1:
                o = A if Bb == 1 else Bb
                if o == 0:
                    coef[:, 0, A, Bb, 1] += iT
                else:
                    coef[:, 1:, A, Bb, 1] += cab[:, o - 2]
            else:
                coef[:, 0, 1, 1, 0] += iT
                for jj in range(3):
                    coef[:, 1:, 1, 1, jj + 2] -= cab[:, jj]
    return coef


def run_chunk(ci):
    it, jb = chunks[ci]
    fn = '%s/s%d_%s_c%04d.npz' % (OUT, SEED, gname, ci)
    if os.path.exists(fn):
        return
    t0 = time.time()
    js = np.arange(jb * BS, min(len(sg), (jb + 1) * BS))
    F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, tg[[it]], sg[js], xg, N0)
    B = LC.Background(F, U, X, N0); P = B.P
    cf = B.cfields(); GC = B.ten(B.G); Gi = B.Gi.a
    def raise2(T_):
        """pi_ab -> pi^ab = g^ac g^bd pi_cd (jets)"""
        n = T_.n; K = L5.KN(n); a = T_.a
        t1 = np.zeros_like(a)
        for c_ in range(5):
            for r_ in range(5):
                if np.any(Gi[:, r_, c_]):
                    t1[:, r_] += LC.jmul(Gi[:K, r_, c_], list(range(K)), a[:, c_:c_ + 1], n)[:, 0]
        t2 = np.zeros_like(a)
        for c_ in range(5):
            for r_ in range(5):
                if np.any(Gi[:, r_, c_]):
                    t2[:, :, r_] += LC.jmul(Gi[:K, r_, c_], list(range(K)), t1[:, :, c_:c_ + 1], n)[:, :, 0]
        return LC.Ten(t2, n, 'uu', T_.m)
    cv = {}
    for z, Y in enumerate(cf):
        piu = raise2(LC.lie(Y, GC))
        def rec(w, T_, d):
            cv[(z, w)] = B.frame_vals(T_)                                                # pi^AB in the frame (contravariant)
            if d == MMAX:
                return
            for k_, Yl in enumerate(cf):
                rec((k_,) + w, LC.lie(Yl, T_), d + 1)
        rec((), piu, 0)
    t1 = time.time()
    RWo = LC.RealWords(cv, None)
    NF = len(PHA)
    COEF = np.stack([coef_at(B, p1, p2) for (p1, p2) in PHA])                         # (NF, P, 7, 5, 5, 5)
    out = {k: np.zeros((MMAX + 1, P)) for k in ('Mf', 'Mp', 'Mm', 'Mpar', 'Mpr', 'H', 'Hpr')}
    for m in range(MMAX + 1):
        Gf = np.zeros((NF, P, 35, 35)); Gp = np.zeros((NF, P, 7, 7)); Gm_ = np.zeros((NF, P, 7, 7)); Gpar = np.zeros((NF, P, 21, 21))
        h2 = np.zeros((NF, P)); hpr = np.zeros((NF, P)); mpr = np.zeros((NF, P))
        for word in itertools.product(RL, repeat=m):
            for z in ZR:
                acc = RWo.value_modes(word, z)
                if not acc:
                    continue
                ms = list(acc.keys()); Vv = np.stack([acc[mm] for mm in ms])               # (Nm, 5, 5, P)
                th = PHA[:, :1] * np.array([mm[0] for mm in ms])[None] + PHA[:, 1:] * np.array([mm[1] for mm in ms])[None]
                piK = (np.tensordot(np.cos(th), Vv.real, axes=(1, 0)) - np.tensordot(np.sin(th), Vv.imag, axes=(1, 0)))   # (NF, 5, 5, P)
                mK = np.einsum('fABp,fpZABa->fpZa', piK, COEF)                               # (NF, P, 7, 5)
                m35 = mK.reshape(NF, P, 35)
                Gf += np.einsum('fpi,fpj->fpij', m35, m35)
                a_ = (mK[..., 0] + mK[..., 1]) / 2; Gp += np.einsum('fpi,fpj->fpij', a_, a_)
                b_ = (mK[..., 0] - mK[..., 1]) / 2; Gm_ += np.einsum('fpi,fpj->fpij', b_, b_)
                c_ = mK[..., 2:].reshape(NF, P, 21); Gpar += np.einsum('fpi,fpj->fpij', c_, c_)
                h2 += piK[:, 1, 1] ** 2; hpr = np.maximum(hpr, np.abs(piK[:, 1, 1]))
                mpr = np.maximum(mpr, np.sqrt(np.sum(mK ** 2, axis=3)).sum(axis=2))
        for k_, Gx in (('Mf', Gf), ('Mp', Gp), ('Mm', Gm_), ('Mpar', Gpar)):
            out[k_][m] = np.sqrt(np.maximum(np.linalg.eigvalsh(Gx)[..., -1], 0)).max(axis=0)
        out['H'][m] = np.sqrt(h2).max(axis=0); out['Hpr'][m] = hpr.max(axis=0); out['Mpr'][m] = mpr.max(axis=0)
    np.savez_compressed(fn, it=it, js=js, U=U.ravel(), V=V.ravel(), X=X.ravel(), **out, t=np.array([t1 - t0, time.time() - t1]))
    print('[s%d] mexact chunk %d (t %d, s %d..%d): P %d; words %.0f s, families %.0f s; max Mf %s H %s' % (SEED, ci, it, js[0], js[-1], P, t1 - t0,
          time.time() - t1, np.round(out['Mf'].max(1), 3), np.round(out['H'].max(1), 3)), flush=True)


for ci in range(C0, min(C1, len(chunks))):
    run_chunk(ci)
