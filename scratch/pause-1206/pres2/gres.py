"""RIG-S1 (computed): the numbers G_J(V) of lem:tl5-hfxi-residual (P-RIG0, eq:tl5-hfxi-residual) on the provisional
approximant, per (u, v) node of a lattice (the cell V taken as the node: floating point), sup over S^3 by the x-nodes of
the lattice and the phases of [0, pi/4]^2 (the symmetries of the word families), and
    G_(j')(mu) = (sum_{|J|=j'} G_J(mu)^2)^1/2, j' <= 4, at the cases' mu  (the conversion C_f = 2 S_0[G], part (c));
    Gmax1 = max_{|J|<=3} G_J(1)  (part (d): rho <= 2 Gmax1 B^Xi, so rho_t needs the factor 2 Gmax1).
Ingredients, all from jets of the background: the eight tensor fields W_q of eq:tl5-hf-residual (divided by rho = R^4/sqrt72),
their Lie derivatives along words in Gamma (lie5c, complex single-mode letters), the coefficients a^U_alpha of Z_U as
derivations of functions of (u, v, x) (the engine on rank-0 jets: a^U_alpha = (Z_U F_alpha)(p)/alpha!, F_alpha = (y - p)^alpha),
the chart factors N_alpha (t(u) = (arsinh((u+1)/a) - xi_a)/h - 1, h' = 3/2) and P^(i)_gamma (derivatives of e^(2P), e^(2Q),
e^(-2S)).  One simplification, an upper bound: sup|a^U_alpha L^(J\\U) W_q| is taken as sup|a^U_alpha| sup|L^(J\\U) W_q|.
usage: gres.py SEED GRID C0 C1 [MUS]   (GRID an npz with tg, sg, xg; chunk = one t-node x BS s-nodes; env GRES_BS, GRES_OUT)"""
import sys, os, time, math, itertools, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S
from jets import Jet, basis
import lie5 as L5, lie5c as LC
from scipy.sparse import csr_matrix

SEED = int(sys.argv[1]); GRID = sys.argv[2]; C0, C1 = int(sys.argv[3]), int(sys.argv[4])
MUS = [float(m) for m in (sys.argv[5] if len(sys.argv) > 5 else '1e-5,3e-5,1e-6,3e-6').split(',')]
BS = int(os.environ.get('GRES_BS', '2')); OUT = os.environ.get('GRES_OUT', 'gres')
NPH = int(os.environ.get('GRES_NPH', '4'))
N0 = 4; KMAX = 4
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
G = np.load(GRID); tg, sg, xg = G['tg'], G['sg'], G['xg']
gname = os.path.splitext(os.path.basename(GRID))[0]
os.makedirs(OUT, exist_ok=True)
nsb = (len(sg) + BS - 1) // BS
chunks = [(it, jb) for it in range(len(tg)) for jb in range(nsb)]
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
HP = (ch.vb - ch.va) / 2
PHA = np.array(LC.phase_samples(NPH))          # [0, pi/4]^2; the per-word sups over the torus are the maxima over the images below
# the isometries z1 -> i z1, z2 -> i z2 and the conjugations fix T, the W_q and functions of (u, v, x), and act on the mixing
# letters, up to sign, by K13 <-> K23, K14 <-> K24 (r1) and K13 <-> K14, K23 <-> K24 (r2); [0, pi/4]^2 is a fundamental domain
_PERM = [dict(), {'K13': 'K23', 'K23': 'K13', 'K14': 'K24', 'K24': 'K14'}, {'K13': 'K14', 'K14': 'K13', 'K23': 'K24', 'K24': 'K23'},
         {'K13': 'K24', 'K24': 'K13', 'K14': 'K23', 'K23': 'K14'}]
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
RW = [w for k in range(KMAX + 1) for w in itertools.product(RL, repeat=k)]           # real words, length <= 4
RWID = {w: i for i, w in enumerate(RW)}
ORB = np.array([[RWID[tuple(pm.get(L_, L_) for L_ in w)] for w in RW] for pm in _PERM])        # (4, n_real): the images
CW = [w for k in range(KMAX + 1) for w in itertools.product(range(5), repeat=k)]      # complex words (T, Z++, Z+-, Z-+, Z--)
CWID = {(0, w): i for i, w in enumerate(CW)}
# the expansion of the real words into the complex ones (the base of mode 0), once
_r, _c, _v, _m1, _m2 = [], [], [], [], []
for r, w in enumerate(RW):
    for (cf, z, wc, m) in LC.RealWords.expand(w, 'T'):
        _r.append(r); _c.append(CWID[(0, wc)]); _v.append(cf); _m1.append(m[0]); _m2.append(m[1])
EXR, EXC, EXV, EXM1, EXM2 = [np.array(a) for a in (_r, _c, _v, _m1, _m2)]
IDX4 = basis(N0)[0]
AFAC = np.array([math.factorial(a[0]) * math.factorial(a[1]) * math.factorial(a[2]) for a in IDX4], float)
ALEN = np.array([sum(a) for a in IDX4])
APLUS = [IDX4.index((a[0], a[1], a[2] + 1)) if sum(a) < N0 else -1 for a in IDX4]
# the (J, U) structure: for each length k, each real word J and each subset U of its positions, the ids of J[U] and J[~U]
JU = {}
for k in range(KMAX + 1):
    Js = list(itertools.product(RL, repeat=k)); Us = list(itertools.product((0, 1), repeat=k))
    uid = np.zeros((len(Js), len(Us)), int); cid = np.zeros((len(Js), len(Us)), int); cl = np.zeros(len(Us), int)
    for i, J in enumerate(Js):
        for jU, U in enumerate(Us):
            uid[i, jU] = RWID[tuple(J[p] for p in range(k) if U[p])]; cid[i, jU] = RWID[tuple(J[p] for p in range(k) if not U[p])]
    for jU, U in enumerate(Us):
        cl[jU] = k - sum(U)
    JU[k] = (uid, cid, cl)
RWLEN = np.array([len(w) for w in RW])


def sup_vals(V, per_comp=False):
    """V: (n_complex, C, P) complex values of the complex words of one base -> sup over the phases of the real words'
    norms (n_real, P), or of each component's modulus (n_real, C, P)"""
    nc, C, P = V.shape
    Vr = V.reshape(nc, C * P)
    out = np.zeros((len(RW), C, P)) if per_comp else np.zeros((len(RW), P))
    for (p1, p2) in PHA:
        M = csr_matrix((EXV * np.exp(1j * (EXM1 * p1 + EXM2 * p2)), (EXR, EXC)), shape=(len(RW), nc))
        R = (M @ Vr).real.reshape(len(RW), C, P)
        out = np.maximum(out, np.abs(R) if per_comp else np.sqrt(np.sum(R ** 2, axis=1)))
    return np.max(out[ORB], axis=0)                                                     # the sup over the whole torus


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
    Wq = [ten([((1, 1), irho)]),                                                           # f_ll dv^2
          ten([((0, 1), 2 * O2 * irho)]),                                                  # f_ln 4 Omega^2 du dv
          ten([((0, 0), 4 * O2 * O2 * irho)]),                                             # f_nn 4 Omega^4 du^2
          ten([((1, 2), 0.5 * R * eS * irho), ((0, 1), -0.5 * b * R * eS * irho)]),        # f_lx R e^-S dv (dx - b du)
          ten([((0, 2), O2 * R * eS * irho), ((0, 0), -2 * b * O2 * R * eS * irho)]),      # f_nx 2 Omega^2 R e^-S du (dx - b du)
          ten([((2, 2), R * R * e2S * w.recip() * irho * 0.25), ((3, 3), R * R * e2S * (1 + Xj) * irho * 0.5),
               ((4, 4), R * R * e2S * (1 - Xj) * irho * 0.5), ((0, 2), -0.25 * R * R * e2S * s_ * irho),
               ((0, 0), 0.25 * R * R * e2S * w * s_ * s_ * irho)]),                        # f_xx (R^2 e^-2S/4)(4 g0 - 2 s du dx + w s^2 du^2)
          ten([((3, 3), 0.5 * R * R * (1 + Xj) * (1 + Xj) * irho)]),                       # Delta_1/(1+x): 2 R^2 (K12b)^2
          ten([((4, 4), 0.5 * R * R * (1 - Xj) * (1 - Xj) * irho)])]                       # Delta_2/(1-x): 2 R^2 (K34b)^2
    # the norms of the last two against their closed form rho^-1 (1 -+ x) e^-2P, e^-2Q (a check)
    chkD = max(np.abs(B.hnorm(Wq[6]) / (fl(irho * (1 + Xj) * (-2 * Pf).exp())[0]) - 1).max(),
               np.abs(B.hnorm(Wq[7]) / (fl(irho * (1 - Xj) * (-2 * Qf).exp())[0]) - 1).max())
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
    Nq = np.stack([sup_vals(walk(Wq[q])) for q in range(8)])                            # (8, n_real, P)
    t1 = time.time()
    # a^U_alpha: the derivations on F_alpha = (y - p)^alpha
    aF = np.zeros((K0, len(IDX4), 1, P)); aF[np.arange(len(IDX4)), np.arange(len(IDX4))] = 1.0
    Fa = LC.Ten(aF, N0, '', (0, 0))
    Ah = sup_vals(walk(Fa), per_comp=True) / AFAC[None, :, None]                        # (n_real, 35, P): sup |a^U_alpha|
    t2 = time.time()
    # chart factors
    u = U.ravel(); uj = Jet.var(0, U, N0)
    tj = (S.asinh_jet((uj + 1) / ch.a) - ch.xa) / ch.h - 1
    d = [None] + [tj.deriv_value(tuple([k_, 0, 0])).ravel() for k_ in range(1, 5)]
    tab = {(0, 0): np.ones(P), (1, 1): d[1], (2, 1): d[2], (2, 2): d[1] ** 2, (3, 1): d[3], (3, 2): 3 * d[1] * d[2], (3, 3): d[1] ** 3,
           (4, 1): d[4], (4, 2): 3 * d[2] ** 2 + 4 * d[1] * d[3], (4, 3): 6 * d[1] ** 2 * d[2], (4, 4): d[1] ** 4}
    def Nal(mu):
        out = np.zeros((len(IDX4), P))
        for ia, a in enumerate(IDX4):
            acc = sum(mu ** ((a[0] - b_) / 2) * np.abs(tab[(a[0], b_)]) for b_ in range(0 if a[0] == 0 else 1, a[0] + 1))
            out[ia] = acc * HP ** (-a[1])
        return out
    e2P = (2 * Pf).exp(); e2Q = (2 * Qf).exp(); em2S = (-2 * Sf).exp()
    der = lambda J_: np.stack([J_.deriv_value(a).ravel() for a in IDX4])               # (35, P)
    dP, dQ, dS = der(e2P), der(e2Q), der(em2S)
    def Pal(mu, dPi, Nv):
        """P^(i)_gamma, the sup over x taken per (u, v): (35, nv)"""
        sx = lambda a_: np.abs(a_).reshape(-1, nv, nx).max(axis=2)
        out = np.zeros((len(IDX4), nv))
        for ig, g in enumerate(IDX4):
            acc = 0.0
            for ip, gp in enumerate(IDX4):
                if all(gp[q_] <= g[q_] for q_ in range(3)):
                    dg = (g[0] - gp[0], g[1] - gp[1], g[2] - gp[2]); idg = IDX4.index(dg)
                    cb = math.comb(g[0], gp[0]) * math.comb(g[1], gp[1]) * math.comb(g[2], gp[2])
                    acc = acc + cb * mu ** (sum(dg) / 2) * (sx(dPi[idg]) + sx(dS[idg])) * Nv[ip].reshape(nv, nx)[:, 0]
            out[ig] = acc
        return out
    # per (u, v): sups over x
    supx = lambda a_: a_.reshape(a_.shape[:-1] + (nv, nx)).max(axis=-1)
    Nq_v = supx(Nq); Ah_v = supx(Ah)                                                     # (8, nr, nv), (nr, 35, nv)
    rhoP = [supx(fl(irho * (-2 * Pf).exp())[0]), supx(fl(irho * (-2 * Qf).exp())[0])]
    N6 = Nq_v[:6].sum(axis=0)                                                           # (nr, nv)
    res = {}
    for mu in sorted(set(MUS + [1.0])):
        Nv = Nal(mu); Na = Nv.reshape(len(IDX4), nv, nx)[:, :, 0]                          # N_alpha depends on u only
        Pi = [Pal(mu, dP, Nv), Pal(mu, dQ, Nv)]
        ulen = RWLEN[:, None, None]
        pw6 = mu ** ((ulen - ALEN[None, :, None]) / 2.0)
        G6 = np.sum(pw6 * Ah_v * Na[None], axis=1)                                          # (nr, nv)
        lt = (ALEN[None, :, None] < ulen); eq = (ALEN[None, :, None] == ulen)
        pwD = mu ** ((ulen - ALEN[None, :, None] - 1) / 2.0)
        a3 = np.array([a[2] for a in IDX4], float)[None, :, None]
        GDA, GDB, GDC = [], [], []
        for i_ in range(2):
            Pp = np.stack([Pi[i_][APLUS[ia]] if APLUS[ia] >= 0 else np.zeros(nv) for ia in range(len(IDX4))])   # P^(i)_(alpha+)
            base = Ah_v * Pp[None] / (a3 + 1)
            GDA.append(np.sum(np.where(lt, pwD * base, 0.0), axis=1))
            GDB.append(np.sum(np.where(eq, mu ** -0.5 * base, 0.0), axis=1))
            GDC.append(np.sum(np.where(eq, 2 * Ah_v * Pi[i_][None] * rhoP[i_][None], 0.0), axis=1))
        Gk = {}
        for k in range(KMAX + 1):
            uid, cid, cl = JU[k]
            cwe = (cl == 0)[None, :, None]; pc = (mu ** (cl / 2.0))[None, :, None]
            term = pc * (G6[uid] * N6[cid] + sum((GDA[i_][uid] + np.where(cwe, 0.0, GDB[i_][uid])) * Nq_v[6 + i_][cid] for i_ in range(2)))
            term = term + np.where(cwe, sum(GDC[i_][uid] for i_ in range(2)), 0.0)
            Gk[k] = term.sum(axis=1)                                                         # (7^k, nv): G_J
        res[mu] = dict(Gq=np.array([np.sqrt(np.sum(Gk[k] ** 2, axis=0)) for k in range(KMAX + 1)]),
                       Gmax=np.array([Gk[k].max(axis=0) for k in range(KMAX + 1)]),
                       Gargmax=np.array([Gk[k].argmax(axis=0) for k in range(KMAX + 1)]))
    t3 = time.time()
    Uv = U.reshape(nv, nx)[:, 0]; Vv = V.reshape(nv, nx)[:, 0]
    np.savez_compressed(fn, it=it, js=js, U=Uv, V=Vv, mus=np.array(sorted(res)), Gq=np.stack([res[m]['Gq'] for m in sorted(res)]),
                        Gmax=np.stack([res[m]['Gmax'] for m in sorted(res)]), Gargmax=np.stack([res[m]['Gargmax'] for m in sorted(res)]),
                        Wn=supx(Nq[:, 0]), chkD=chkD, ric=supx(fl(irho)[0] * 2 * math.sqrt(15)), t=np.array([t1 - t0, t2 - t1, t3 - t2]))
    print('[s%d] gres chunk %d (t %d, s %s): W words %.0f s, a words %.0f s, assembly %.0f s; check |W_D| %.1e; G_j(mu=1) max %s'
          % (SEED, ci, it, list(js), t1 - t0, t2 - t1, t3 - t2, chkD, np.round(np.log10(res[1.0]['Gq'].max(axis=1)), 2)), flush=True)


for ci in range(C0, min(C1, len(chunks))):
    run_chunk(ci)
