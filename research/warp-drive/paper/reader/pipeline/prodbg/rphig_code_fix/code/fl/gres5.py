"""P-RES2 (computed, floating point): the residual conversion G_J of lem:tl5-hfxi-residual and its sharpenings, per (u, v)
node of a lattice.  Built on RIG-S1's gres.py (same jets, same W_q, same Lie derivatives, same a^U_alpha, same sup over S^3 by
the x-nodes, the phases of [0, pi/4]^2 and their orbit images).  Variants of G_J (each an upper bound of mu^(k/2)|L^J Ric|/B):
  v0  gres.py as is: sum over the terms of sup|a^U_alpha| sup|L^(J\\U) W_q|          (the product of sups)
  v1  the lemma as stated: sum over the terms (q, U, alpha) of sup|a^U_alpha L^(J\\U) W_q|   (the sup of each product)
  v2  the sup over the point of the sum of the products |a^U_alpha| |L^(J\\U) W_q| at the point
  v3  the sup over the point of the frame form: in the k-orthonormal frame (E+, E-, e_x, e_1, e_2), per component the sum
      of |a^U_alpha| |component of L^(J\\U) W_q| times the weights, then the root sum of squares over the components
  v4  v3 with the top terms of Delta_i at the factor 1 for alpha_3 = 0 (2 for alpha_3 >= 1), and the word () exact
Charts: 'g' = the global chart of gres.py (h = 2.2499, h' = 3/2); element charts of Appendix C's layouts ('A' = (1|2, D_A),
'S2' = (2, D*), 'S1' = (1, D*)), t = (xi - m_i)/h_i, sigma = (v - m'_j)/h'_j, one assembly per element whose use interval
contains the node (the cell function takes the largest).
usage: gres2.py SEED GRID C0 C1 [OUTDIR]  (env GRES_BS nodes per chunk, GRES_NPH phases per axis, GRES_LAYOUTS e.g. 'A,S1')"""
import sys, os, time, math, itertools, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S
from jets import Jet, basis
import lie5 as L5, lie5c as LC
from scipy.sparse import csr_matrix

SEED = int(sys.argv[1]); GRID = sys.argv[2]; C0, C1 = int(sys.argv[3]), int(sys.argv[4])
OUT = sys.argv[5] if len(sys.argv) > 5 else 'g2out'
BS = int(os.environ.get('GRES_BS', '2')); NPH = int(os.environ.get('GRES_NPH', '4'))
LAYOUTS = [s for s in os.environ.get('GRES_LAYOUTS', 'A,S1' if SEED == 1 else 'A,S2').split(',') if s]
TMAX = int(os.environ.get('GRES_TMAX', '99'))          # layout A only on t-nodes <= TMAX of the lattice (u <= -2)
N0 = 4; KMAX = 4
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
G = np.load(GRID); tg, sg, xg = G['tg'], G['sg'], G['xg']
gname = os.path.splitext(os.path.basename(GRID))[0]
os.makedirs(OUT, exist_ok=True)
nsb = (len(sg) + BS - 1) // BS
chunks = [(it, jb) for it in range(len(tg)) for jb in range(nsb)]
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
HP = (ch.vb - ch.va) / 2
PHA = np.array(LC.phase_samples(NPH))
_PERM = [dict(), {'K13': 'K23', 'K23': 'K13', 'K14': 'K24', 'K24': 'K14'}, {'K13': 'K14', 'K14': 'K13', 'K23': 'K24', 'K24': 'K23'},
         {'K13': 'K24', 'K24': 'K13', 'K14': 'K23', 'K23': 'K14'}]
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
RW = [w for k in range(KMAX + 1) for w in itertools.product(RL, repeat=k)]
RWID = {w: i for i, w in enumerate(RW)}
ORB = np.array([[RWID[tuple(pm.get(L_, L_) for L_ in w)] for w in RW] for pm in _PERM])
OFF = [sum(7 ** j for j in range(k)) for k in range(KMAX + 2)]                  # words of length k: ids OFF[k] .. OFF[k+1]-1
ORBk = [ORB[:, OFF[k]:OFF[k + 1]] - OFF[k] for k in range(KMAX + 1)]             # (4, 7^k) local ids
CW = [w for k in range(KMAX + 1) for w in itertools.product(range(5), repeat=k)]
CWID = {(0, w): i for i, w in enumerate(CW)}
_r, _c, _v, _m1, _m2 = [], [], [], [], []
for r, w in enumerate(RW):
    for (cf, z, wc, m) in LC.RealWords.expand(w, 'T'):
        _r.append(r); _c.append(CWID[(0, wc)]); _v.append(cf); _m1.append(m[0]); _m2.append(m[1])
EXR, EXC, EXV, EXM1, EXM2 = [np.array(a) for a in (_r, _c, _v, _m1, _m2)]
IDX4 = basis(N0)[0]
NA = len(IDX4)
AFAC = np.array([math.factorial(a[0]) * math.factorial(a[1]) * math.factorial(a[2]) for a in IDX4], float)
ALEN = np.array([sum(a) for a in IDX4])
A3 = np.array([a[2] for a in IDX4], float)
APLUS = [IDX4.index((a[0], a[1], a[2] + 1)) if sum(a) < N0 else -1 for a in IDX4]
# (J, U) structure in local ids: for each length k and each subset U (bits over the positions), J[U] and J[~U]
PAT = {}
for k in range(KMAX + 1):
    Js = list(itertools.product(range(7), repeat=k)); Us = list(itertools.product((0, 1), repeat=k))
    lst = []
    for U in Us:
        m = sum(U)
        uid = np.array([sum(J[p] * 7 ** (m - 1 - i) for i, p in enumerate([p for p in range(k) if U[p]])) for J in Js], int)
        cpos = [p for p in range(k) if not U[p]]
        cid = np.array([sum(J[p] * 7 ** (k - m - 1 - i) for i, p in enumerate(cpos)) for J in Js], int)
        lst.append((m, uid, cid))
    PAT[k] = lst
# the local ids follow itertools.product order, which is the order of RW within each length: check
for k in range(KMAX + 1):
    assert [RWID[tuple(RL[i] for i in J)] - OFF[k] for J in itertools.product(range(7), repeat=k)] == list(range(7 ** k))
# frame (E0, E1, e_x, e_1, e_2) -> (E+, E-, e_x, e_1, e_2); the 15 components of a symmetric 2-tensor, multiplicities
ROT = np.eye(5); ROT[:2, :2] = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
CIJ = [(i, j) for i in range(5) for j in range(i, 5)]
CMUL = np.array([1.0 if i == j else 2.0 for (i, j) in CIJ])
C11, C22 = CIJ.index((3, 3)), CIJ.index((4, 4))
CII, CJJ = np.array([c[0] for c in CIJ]), np.array([c[1] for c in CIJ])

# Appendix C's layouts (def:appc-layouts): xi-use intervals and boxes; v-use intervals and boxes
XI0 = -math.asinh(4500); XIA = -math.asinh(500); XIS = -math.asinh(50)
VUSE = [(0.5, 2 + 3 / 80), (2 - 3 / 80, 3.5)]; VBOX = [(0.5, 2.1231), (1.8769, 3.5855)]
LAY = {'A': dict(c=[-8.01], d=11 / 200, top=XIA, box=[(-9.105, -7.891), (-8.13, -6.842)]),
       'S2': dict(c=[-6.86], d=14 / 125, top=XIS, box=[(-9.105, -6.616), (-7.105, -4.473)]),
       'S1': dict(c=[-7.61, -6.11], d=3 / 40, top=XIS, box=[(-9.105, -7.447), (-7.777, -5.943), (-6.273, -4.517)])}
for L_ in LAY.values():
    cc = [XI0 + L_['d']] + L_['c'] + [L_['top'] - L_['d']]
    L_['use'] = [(cc[i] - L_['d'], cc[i + 1] + L_['d']) for i in range(len(cc) - 1)]
    L_['use'][0] = (XI0, L_['use'][0][1]); L_['use'][-1] = (L_['use'][-1][0], L_['top'])
    L_['h'] = [(b - a) / 2 for (a, b) in L_['box']]
HV = [(b - a) / 2 for (a, b) in VBOX]


def elements(lay, u, v):
    """the elements (i, j) of the layout whose closed use interval contains (xi(u), v), with h_i, h'_j"""
    xi = math.asinh((u + 1) / S.A_CH); L_ = LAY[lay]; out = []
    for i, (a, b) in enumerate(L_['use']):
        if a - 1e-12 <= xi <= b + 1e-12:
            for j, (c_, d_) in enumerate(VUSE):
                if c_ - 1e-12 <= v <= d_ + 1e-12:
                    out.append((i, j, L_['h'][i], HV[j]))
    return out


# the real words' values grouped by mode: value(phase) = Re sum_modes e^(i m.phase) (Cmat @ V)[word, mode]
_wm = {}
for r_, m1_, m2_ in zip(EXR, EXM1, EXM2):
    _wm.setdefault((int(r_), int(m1_), int(m2_)), len(_wm))
WMR = np.array([k_[0] for k_ in _wm]); WMM1 = np.array([k_[1] for k_ in _wm]); WMM2 = np.array([k_[2] for k_ in _wm])
_wmi = np.array([_wm[(int(r_), int(m1_), int(m2_))] for r_, m1_, m2_ in zip(EXR, EXM1, EXM2)])
CMAT = None


def cmat(nc):
    global CMAT
    if CMAT is None:
        CMAT = csr_matrix((EXV, (_wmi, EXC)), shape=(len(_wm), nc))
    return CMAT


def phase_mat(p1, p2, nc):
    return csr_matrix((np.exp(1j * (WMM1 * p1 + WMM2 * p2)), (WMR, np.arange(len(WMR)))), shape=(len(RW), len(WMR)))


# the pattern sums: for each k and m, the sparse map from the (J[U], J~U) outer products (|U| = m) to the words J
PS = {}
for k in range(KMAX + 1):
    rows, cols = {}, {}
    for (m, uid, cid) in PAT[k]:
        rows.setdefault(m, []).append(np.arange(7 ** k)); cols.setdefault(m, []).append(uid * 7 ** (k - m) + cid)
    for m in rows:
        r_ = np.concatenate(rows[m]); c_ = np.concatenate(cols[m])
        PS[(k, m)] = csr_matrix((np.ones(len(r_)), (r_, c_)), shape=(7 ** k, 7 ** k))
DO_V1 = os.environ.get('GRES_V1', '0') == '1'
K5 = int(os.environ.get('GRES_K5', '3'))


def run_chunk(ci):
    it, jb = chunks[ci]
    fn = '%s/%s_%s_c%04d.npz' % (OUT, 's%d' % SEED, gname, ci)
    if os.path.exists(fn):
        return
    t0 = time.time()
    js = np.arange(jb * BS, min(len(sg), (jb + 1) * BS))
    F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, tg[[it]], sg[js], xg, N0)
    B = LC.Background(F, U, X, N0); P = B.P; nv, nx = len(js), len(xg)
    cf = B.cfields()
    Xj = Jet.var(2, X, N0)
    R, W_, s_, m_, n_ = F['R'], F['W'], F['s'], F['m'], F['n']
    Pf = (2 * (1 + Xj) * m_ - (1 - Xj) * n_) * (1 / 3.0); Qf = (2 * (1 - Xj) * n_ - (1 + Xj) * m_) * (1 / 3.0); Sf = Pf + Qf
    w = 1 - Xj * Xj; b = w * s_; O2 = (2 * W_).exp(); irho = (R * R * R * R).recip() * math.sqrt(72)
    eS = (-1 * Sf).exp(); e2S = (-2 * Sf).exp()
    K0 = L5.KN(N0); fl = lambda J_: J_.c.reshape(J_.c.shape[0], P)
    def ten(entries):
        a = np.zeros((K0, 5, 5, 1, P))
        for (i, j), J_ in entries:
            a[:, i, j, 0] += fl(J_)
            if i != j:
                a[:, j, i, 0] += fl(J_)
        return LC.Ten(a, N0, 'dd', (0, 0))
    Wq = [ten([((1, 1), irho)]),
          ten([((0, 1), 2 * O2 * irho)]),
          ten([((0, 0), 4 * O2 * O2 * irho)]),
          ten([((1, 2), 0.5 * R * eS * irho), ((0, 1), -0.5 * b * R * eS * irho)]),
          ten([((0, 2), O2 * R * eS * irho), ((0, 0), -2 * b * O2 * R * eS * irho)]),
          ten([((2, 2), R * R * e2S * w.recip() * irho * 0.25), ((3, 3), R * R * e2S * (1 + Xj) * irho * 0.5),
               ((4, 4), R * R * e2S * (1 - Xj) * irho * 0.5), ((0, 2), -0.25 * R * R * e2S * s_ * irho),
               ((0, 0), 0.25 * R * R * e2S * w * s_ * s_ * irho)]),
          ten([((3, 3), 0.5 * R * R * (1 + Xj) * (1 + Xj) * irho)]),
          ten([((4, 4), 0.5 * R * R * (1 - Xj) * (1 - Xj) * irho)])]
    def walk(A):
        vals = {}
        def rec(wc, T_, d):
            vals[wc] = B.frame_vals(T_)
            if d == KMAX:
                return
            for k_, Y in enumerate(cf):
                rec((k_,) + wc, LC.lie(Y, T_), d + 1)
        rec((), A, 0)
        return np.stack([vals[wc].reshape(-1, P) for wc in CW])
    VW = [walk(Wq[q]) for q in range(8)]                                                # (nc, 25, P) complex each
    nc0 = VW[0].shape[0]; CM = cmat(nc0)
    VW = [CM @ VW[q].reshape(nc0, -1) for q in range(8)]                                 # (n_wm, 25 P): grouped by mode
    t1 = time.time()
    aF = np.zeros((K0, NA, 1, P)); aF[np.arange(NA), np.arange(NA)] = 1.0
    VA = walk(LC.Ten(aF, N0, '', (0, 0)))                                               # (nc, 35, P)
    VA = CM @ VA.reshape(nc0, -1)
    t2 = time.time()
    nc = len(CW)
    # pointwise scalars
    irv = fl(irho)[0].reshape(nv, nx)
    rhoPpt = [fl(irho * (-2 * Pf).exp())[0].reshape(nv, nx), fl(irho * (-2 * Qf).exp())[0].reshape(nv, nx)]
    lam2 = fl(2 * B.cj * O2)[0].reshape(nv, nx)                                          # 2 c Omega^2 = |T|^2/2
    wv = fl(w)[0].reshape(nv, nx)
    # ---- the phase loop: running maxima ----
    NQ = 10                                                                              # 8 W_q and two pseudo (rho^-1 e^-2P_i)
    W0max = np.zeros((8, len(RW), P)); A0max = np.zeros((len(RW), NA, P))               # v0: sup over the phases, per point
    S1 = {}                                                                             # v1: (m, n) -> (7^m, NA, NQ, 7^n, nv)
    for m in range(KMAX + 1):
        for n in range(KMAX + 1 - m):
            S1[(m, n)] = np.zeros((7 ** m, NA, NQ, 7 ** n, nv)) if DO_V1 else None
    # assemblies for v2-v4: list of dicts (chart, mu, weights per node, node mask)
    u0 = float(U.reshape(nv, nx)[0, 0]); vv_ = V.reshape(nv, nx)[:, 0]
    uj = Jet.var(0, U, N0)
    xij = S.asinh_jet((uj + 1) / ch.a)
    dxi = [None] + [xij.deriv_value(tuple([k_, 0, 0])).ravel().reshape(nv, nx)[:, 0] for k_ in range(1, 5)]
    e2P = (2 * Pf).exp(); e2Q = (2 * Qf).exp(); em2S = (-2 * Sf).exp()
    der = lambda J_: np.stack([J_.deriv_value(a).ravel() for a in IDX4])
    dP, dQ, dS = der(e2P), der(e2Q), der(em2S)
    def Nal(mu, h, hv):
        d = [None] + [dxi[k_] / h for k_ in range(1, 5)]
        tab = {(0, 0): np.ones(nv), (1, 1): d[1], (2, 1): d[2], (2, 2): d[1] ** 2, (3, 1): d[3], (3, 2): 3 * d[1] * d[2],
               (3, 3): d[1] ** 3, (4, 1): d[4], (4, 2): 3 * d[2] ** 2 + 4 * d[1] * d[3], (4, 3): 6 * d[1] ** 2 * d[2], (4, 4): d[1] ** 4}
        out = np.zeros((NA, nv))
        for ia, a in enumerate(IDX4):
            acc = sum(mu ** ((a[0] - b_) / 2) * np.abs(tab[(a[0], b_)]) for b_ in range(0 if a[0] == 0 else 1, a[0] + 1))
            out[ia] = acc * hv ** (-a[1])
        return out
    def Pal(mu, dPi, Na):
        sx = lambda a_: np.abs(a_).reshape(-1, nv, nx).max(axis=2)
        out = np.zeros((NA, nv))
        for ig, g in enumerate(IDX4):
            acc = 0.0
            for ip, gp in enumerate(IDX4):
                if all(gp[q_] <= g[q_] for q_ in range(3)):
                    dg = (g[0] - gp[0], g[1] - gp[1], g[2] - gp[2]); idg = IDX4.index(dg)
                    cb = math.comb(g[0], gp[0]) * math.comb(g[1], gp[1]) * math.comb(g[2], gp[2])
                    acc = acc + cb * mu ** (sum(dg) / 2) * (sx(dPi[idg]) + sx(dS[idg])) * Na[ip]
            out[ig] = acc
        return out
    hv_g = np.full(nv, HP)
    ASM = []                                                                            # assemblies
    MUS_G = [1e-5, 1e-6, 1.0] if SEED == 1 else [3e-5, 3e-6, 1.0]
    if os.environ.get('GRES_NOG'):                                                      # no global-chart assemblies
        MUS_G = []
    for mu in MUS_G:
        ASM.append(dict(chart='g', el=None, mu=mu, mask=np.ones(nv, bool), h=ch.h, hv=hv_g))
    MU_L = {'A': 1e-5 if SEED == 1 else 3e-5, 'S1': 1e-6, 'S2': 3e-6}
    for lay in LAYOUTS:
        if lay == 'A' and it > TMAX:
            continue
        els = {}
        for jv, v_ in enumerate(vv_):
            elist = elements(lay, u0, v_)
            if not elist and lay == 'A':                                               # beyond the region: the last element's chart
                elist = [(len(LAY['A']['use']) - 1, (0 if v_ < 2 else 1), LAY['A']['h'][-1], HV[0 if v_ < 2 else 1])]
            for (i, j, h, hv) in elist:
                els.setdefault((i, j, h, hv), np.zeros(nv, bool))[jv] = True
        for (i, j, h, hv), msk in els.items():
            for mu in (MU_L[lay], 1.0):
                ASM.append(dict(chart=lay, el=(i, j), mu=mu, mask=msk, h=h, hv=np.full(nv, hv)))
    for a_ in ASM:
        mu = a_['mu']
        a_['Na'] = Nal(mu, a_['h'], a_['hv'])
        a_['Pi'] = [Pal(mu, dP, a_['Na']), Pal(mu, dQ, a_['Na'])]
        a_['kmax'] = 3 if mu == 1.0 else KMAX
        a_['M2'] = {k: np.zeros((7 ** k, nv)) for k in range(a_['kmax'] + 1)}
        a_['M3'] = {k: np.zeros((7 ** k, nv)) for k in range(a_['kmax'] + 1)}
        a_['M4'] = {k: np.zeros((7 ** k, nv)) for k in range(a_['kmax'] + 1)}
        a_['W5'] = {k: np.zeros(nv) for k in range(min(K5, a_['kmax']) + 1)}
        a_['W4'] = {k: np.zeros(nv) for k in range(a_['kmax'] + 1)}                  # v4, all words of length k at one point
        a_['M5'] = {k: np.zeros((7 ** k, nv)) for k in range(min(K5, a_['kmax']) + 1)}
        # per word-length weights over alpha (alpha axis, nodes)
        wt = {}
        Pp = [np.stack([a_['Pi'][i_][APLUS[ia]] if APLUS[ia] >= 0 else np.zeros(nv) for ia in range(NA)]) for i_ in range(2)]
        for m in range(KMAX + 1):
            le = (ALEN <= m)[:, None]; lt = (ALEN < m)[:, None]; eq = (ALEN == m)[:, None]
            wt[('6', m)] = np.where(le, mu ** ((m - ALEN[:, None]) / 2.0) * a_['Na'], 0.0)
            for i_ in range(2):
                base = Pp[i_] / (A3[:, None] + 1)
                wt[('A', i_, m)] = np.where(lt, mu ** ((m - ALEN[:, None] - 1) / 2.0) * base, 0.0)
                wt[('B', i_, m)] = np.where(eq, mu ** (-0.5) * base, 0.0)
                wt[('C3', i_, m)] = np.where(eq, 2.0 * a_['Pi'][i_], 0.0)
                wt[('C4', i_, m)] = np.where(eq, np.where(A3[:, None] >= 1, 2.0, 1.0) * a_['Pi'][i_], 0.0)
        a_['wt'] = wt
    for (p1, p2) in PHA:
        Mp = phase_mat(p1, p2, nc)
        Wr = np.stack([(Mp @ VW[q]).real.reshape(len(RW), 5, 5, P) for q in range(8)])   # (8, nr, 5, 5, P)
        Ar = np.abs((Mp @ VA).real.reshape(len(RW), NA, P)) / AFAC[None, :, None]      # |a^U_alpha|
        Wn = np.sqrt(np.sum(Wr ** 2, axis=(2, 3)))                                                     # (8, nr, P)
        r2 = 1 / math.sqrt(2)
        Wf = Wr.copy()
        Wf[:, :, 0] = (Wr[:, :, 0] + Wr[:, :, 1]) * r2; Wf[:, :, 1] = (Wr[:, :, 0] - Wr[:, :, 1]) * r2
        Wg = Wf.copy()
        Wg[:, :, :, 0] = (Wf[:, :, :, 0] + Wf[:, :, :, 1]) * r2; Wg[:, :, :, 1] = (Wf[:, :, :, 0] - Wf[:, :, :, 1]) * r2
        Wcs = Wg[:, :, CII, CJJ, :]                                                                    # signed (8, nr, 15, P)
        Wc = np.abs(Wcs)
        Ars = (Mp @ VA).real.reshape(len(RW), NA, P) / AFAC[None, :, None]                             # signed a^U_alpha
        del Wr, Wf, Wg
        np.maximum(W0max, Wn, out=W0max); np.maximum(A0max, Ar, out=A0max)
        # v1: the sup of each product
        Wn10 = np.zeros((NQ, len(RW), P)); Wn10[:8] = Wn; Wn10[8, 0] = rhoPpt[0].ravel(); Wn10[9, 0] = rhoPpt[1].ravel()
        for (m, n), acc in (S1.items() if DO_V1 else []):
            Am = Ar[OFF[m]:OFF[m + 1]]; Wnn = Wn10[:, OFF[n]:OFF[n + 1]]
            pr = (Am[:, :, None, None, :] * Wnn[None, None, :, :, :]).reshape(7 ** m, NA, NQ, 7 ** n, nv, nx).max(axis=-1)
            np.maximum(acc, pr, out=acc)
        # v2-v4 at the points
        Ab = [Ar[OFF[m]:OFF[m + 1]].reshape(7 ** m, NA, nv, nx) for m in range(KMAX + 1)]
        N6n = [Wn[:6, OFF[n]:OFF[n + 1]].sum(axis=0).reshape(7 ** n, nv, nx) for n in range(KMAX + 1)]
        NDn = [[Wn[6 + i_, OFF[n]:OFF[n + 1]].reshape(7 ** n, nv, nx) for i_ in range(2)] for n in range(KMAX + 1)]
        N6c = [Wc[:6, OFF[n]:OFF[n + 1]].sum(axis=0).reshape(7 ** n, 15, nv, nx) for n in range(KMAX + 1)]
        NDc = [[Wc[6 + i_, OFF[n]:OFF[n + 1]].reshape(7 ** n, 15, nv, nx) for i_ in range(2)] for n in range(KMAX + 1)]
        for a_ in ASM:
            mu = a_['mu']; wt = a_['wt']; km = a_['kmax']
            G6 = [np.einsum('uavx,av->uvx', Ab[m], wt[('6', m)]) for m in range(km + 1)]
            GA = [[np.einsum('uavx,av->uvx', Ab[m], wt[('A', i_, m)]) for i_ in range(2)] for m in range(km + 1)]
            GB = [[np.einsum('uavx,av->uvx', Ab[m], wt[('B', i_, m)]) for i_ in range(2)] for m in range(km + 1)]
            GC3 = [[np.einsum('uavx,av->uvx', Ab[m], wt[('C3', i_, m)]) * rhoPpt[i_][None] for i_ in range(2)] for m in range(km + 1)]
            GC4 = [[np.einsum('uavx,av->uvx', Ab[m], wt[('C4', i_, m)]) * rhoPpt[i_][None] for i_ in range(2)] for m in range(km + 1)]
            for k in range(km + 1):
                s2 = np.zeros((7 ** k, P)); c3 = np.zeros((7 ** k, 15 * P))
                for m in range(k + 1):
                    n = k - m; pc = mu ** (n / 2.0)
                    Gs = np.stack([G6[m], GA[m][0] + (GB[m][0] if m < k else 0.0), GA[m][1] + (GB[m][1] if m < k else 0.0)]).reshape(3, 7 ** m, P)
                    Ns = np.stack([N6n[n], NDn[n][0], NDn[n][1]]).reshape(3, 7 ** n, P)
                    Ncs = np.stack([N6c[n], NDc[n][0], NDc[n][1]]).reshape(3, 7 ** n, 15, P)
                    OP2 = np.einsum('tup,twp->uwp', Gs, Ns).reshape(7 ** k, P)
                    OP3 = np.einsum('tup,twcp->uwcp', Gs, Ncs).reshape(7 ** k, 15 * P)
                    s2 += pc * (PS[(k, m)] @ OP2); c3 += pc * (PS[(k, m)] @ OP3)
                s2 = s2.reshape(7 ** k, nv, nx); c3 = c3.reshape(7 ** k, 15, nv, nx)
                c4 = c3.copy()
                s2 += GC3[k][0] + GC3[k][1]
                c3[:, C11] += GC3[k][0]; c3[:, C22] += GC3[k][1]
                c4[:, C11] += GC4[k][0]; c4[:, C22] += GC4[k][1]
                if k == 0:                                                    # the word (): exact, f_11 and f_22 directly
                    c4[:, C11] = irv[None]; c4[:, C22] = irv[None]
                f3 = np.sqrt(np.einsum('c,jcvx->jvx', CMUL, c3 ** 2)); f4 = np.sqrt(np.einsum('c,jcvx->jvx', CMUL, c4 ** 2))
                np.maximum(a_['M2'][k], s2.max(axis=-1), out=a_['M2'][k])
                np.maximum(a_['M3'][k], f3.max(axis=-1), out=a_['M3'][k])
                np.maximum(a_['M4'][k], f4.max(axis=-1), out=a_['M4'][k])
                np.maximum(a_['W4'][k], np.sqrt(np.sum(f4 ** 2, axis=0)).max(axis=-1), out=a_['W4'][k])
            # v5: v4 with the terms of one (q, alpha) added before the absolute value (k <= K5)
            for k in range(min(K5, km) + 1):
                Y5 = np.zeros((7 ** k, 15, P))
                for q in range(8):
                    T = np.zeros((7 ** k, NA, 15, P))
                    for m in range(k + 1):
                        n = k - m
                        Am = Ars[OFF[m]:OFF[m + 1]].copy(); Am[:, ALEN > m] = 0.0
                        Wn_ = Wcs[q, OFF[n]:OFF[n + 1]]
                        OP = np.einsum('uap,wcp->uwacp', Am, Wn_).reshape(7 ** k, NA * 15 * P)
                        T += (PS[(k, m)] @ OP).reshape(7 ** k, NA, 15, P)
                    if q < 6:
                        z = np.where((ALEN <= k)[:, None], mu ** ((k - ALEN[:, None]) / 2.0) * a_['Na'], 0.0)
                    else:
                        i_ = q - 6
                        Ppq = np.stack([a_['Pi'][i_][APLUS[ia]] if APLUS[ia] >= 0 else np.zeros(nv) for ia in range(NA)])
                        z = np.where((ALEN < k)[:, None], mu ** ((k - ALEN[:, None] - 1) / 2.0) * Ppq / (A3[:, None] + 1), 0.0)
                    zP = np.repeat(z[:, :, None], nx, axis=2).reshape(NA, P)
                    Y5 += np.einsum('jacp,ap->jcp', np.abs(T), zP)
                Y5 = Y5.reshape(7 ** k, 15, nv, nx)
                Y5[:, C11] += GC4[k][0]; Y5[:, C22] += GC4[k][1]
                if k == 0:
                    Y5[:, C11] = irv[None]; Y5[:, C22] = irv[None]
                f5 = np.sqrt(np.einsum('c,jcvx->jvx', CMUL, Y5 ** 2))
                np.maximum(a_['M5'][k], f5.max(axis=-1), out=a_['M5'][k])
                np.maximum(a_['W5'][k], np.sqrt(np.sum(f5 ** 2, axis=0)).max(axis=-1), out=a_['W5'][k])
    t3 = time.time()
    # ---- orbit images: the sup over the whole torus ----
    Nq = np.max(W0max[:, ORB], axis=1)                                                   # (8, nr, P)
    Ah = np.max(A0max[ORB], axis=0)                                                       # (nr, NA, P)
    for (m, n) in (list(S1) if DO_V1 else []):
        acc = S1[(m, n)]
        S1[(m, n)] = np.max(np.stack([acc[ORBk[m][g]][:, :, :, ORBk[n][g]] for g in range(4)]), axis=0)
    for a_ in ASM:
        for key in ('M2', 'M3', 'M4', 'M5'):
            for k in a_[key]:
                a_[key][k] = np.max(a_[key][k][ORBk[k]], axis=0)
    # ---- v0 (gres.py) and v1 assembled per assembly ----
    supx = lambda a_: a_.reshape(a_.shape[:-1] + (nv, nx)).max(axis=-1)
    Nq_v = supx(Nq); Ah_v = supx(Ah)
    rhoP = [rhoPpt[0].max(axis=1), rhoPpt[1].max(axis=1)]
    RWLEN = np.array([len(w_) for w_ in RW])
    res = []
    for a_ in ASM:
        mu = a_['mu']; km = a_['kmax']; Na = a_['Na']; Pi = a_['Pi']; wt = a_['wt']
        # v0, as gres.py
        ulen = RWLEN[:, None, None]
        pw6 = mu ** ((ulen - ALEN[None, :, None]) / 2.0)
        G6v = np.sum(np.where(ALEN[None, :, None] <= ulen, pw6, 0.0) * Ah_v * Na[None], axis=1)
        lt = (ALEN[None, :, None] < ulen); eq = (ALEN[None, :, None] == ulen)
        pwD = mu ** ((ulen - ALEN[None, :, None] - 1) / 2.0)
        GDA, GDB, GDC = [], [], []
        for i_ in range(2):
            Pp = np.stack([Pi[i_][APLUS[ia]] if APLUS[ia] >= 0 else np.zeros(nv) for ia in range(NA)])
            base = Ah_v * Pp[None] / (A3[None, :, None] + 1)
            GDA.append(np.sum(np.where(lt, pwD * base, 0.0), axis=1))
            GDB.append(np.sum(np.where(eq, mu ** -0.5 * base, 0.0), axis=1))
            GDC.append(np.sum(np.where(eq, 2 * Ah_v * Pi[i_][None] * rhoP[i_][None], 0.0), axis=1))
        N6 = Nq_v[:6].sum(axis=0)
        G0 = {}
        for k in range(KMAX + 1):
            acc = np.zeros((7 ** k, nv))
            for (m, uid, cid) in PAT[k]:
                n = k - m; pc = mu ** (n / 2.0); U_ = OFF[m] + uid; C_ = OFF[n] + cid
                acc += pc * (G6v[U_] * N6[C_] + sum((GDA[i_][U_] + (GDB[i_][U_] if m < k else 0.0)) * Nq_v[6 + i_][C_] for i_ in range(2)))
                if m == k:
                    acc += sum(GDC[i_][U_] for i_ in range(2))
            G0[k] = acc
        # v1: weights over (alpha, q) per (m, n), contracted with the sups of the products
        G1 = {}
        for k in (range(km + 1) if DO_V1 else []):
            acc = np.zeros((7 ** k, nv))
            for (m, uid, cid) in PAT[k]:
                n = k - m; pc = mu ** (n / 2.0)
                Wt = np.zeros((NA, NQ, nv))
                Wt[:, :6] = (pc * wt[('6', m)])[:, None, :]
                for i_ in range(2):
                    Wt[:, 6 + i_] = pc * (wt[('A', i_, m)] + (wt[('B', i_, m)] if m < k else 0.0))
                    if m == k:
                        Wt[:, 8 + i_] = wt[('C3', i_, m)]
                T_ = np.einsum('uaqwv,aqv->uwv', S1[(m, n)], Wt)                           # (7^m, 7^n, nv)
                acc += T_[uid, cid]
            G1[k] = acc
        G = {'v0': G0, 'v1': G1, 'v2': a_['M2'], 'v3': a_['M3'], 'v4': a_['M4'], 'v5': a_['M5']}
        if not DO_V1:
            G['v1'] = {}
        out = dict(chart=a_['chart'], el=a_['el'], mu=mu, mask=a_['mask'], h=a_['h'], hv=a_['hv'][0])
        for vn, Gv in G.items():
            out[vn + '_Gq'] = np.array([np.sqrt(np.sum(Gv[k] ** 2, axis=0)) if k in Gv else np.full(nv, np.nan) for k in range(KMAX + 1)])
            out[vn + '_Gmax'] = np.array([Gv[k].max(axis=0) if k in Gv else np.full(nv, np.nan) for k in range(KMAX + 1)])
            out[vn + '_Garg'] = np.array([Gv[k].argmax(axis=0) if k in Gv else np.full(nv, -1) for k in range(KMAX + 1)])
        out['v5_Gw'] = np.array([a_['W5'][k] if k in a_['W5'] else np.full(nv, np.nan) for k in range(KMAX + 1)])
        out['v4_Gw'] = np.array([a_['W4'][k] if k in a_['W4'] else np.full(nv, np.nan) for k in range(KMAX + 1)])
        res.append(out)
    t4 = time.time()
    Uv = U.reshape(nv, nx)[:, 0]; Vv = V.reshape(nv, nx)[:, 0]
    np.savez_compressed(fn, it=it, js=js, U=Uv, V=Vv, res=np.array(res, dtype=object), ric=supx(fl(irho)[0] * 2 * math.sqrt(15)),
                        Wn0=supx(Nq[:, 0]), irho_max=irv.max(axis=1), lam2_min=lam2.min(axis=1), lam2_max=lam2.max(axis=1),
                        t=np.array([t1 - t0, t2 - t1, t3 - t2, t4 - t3]))
    g1 = [r_ for r_ in res if r_['mu'] == 1.0][0]
    print('[s%d] chunk %d (t %d, u %.4f, s %s): W %.0f s, a %.0f s, phases %.0f s, assembly %.0f s; %d assemblies; '
          'log10 max_(|J|<=3) G_J(1), g chart, v0..v4: %s' % (SEED, ci, it, u0, list(js), t1 - t0, t2 - t1, t3 - t2, t4 - t3, len(ASM),
          [round(float(np.log10(np.nanmax(g1[v + '_Gmax'][:4]))), 3) for v in ('v0', 'v1', 'v2', 'v3', 'v4', 'v5')]), flush=True)


for ci in range(C0, min(C1, len(chunks))):
    run_chunk(ci)
