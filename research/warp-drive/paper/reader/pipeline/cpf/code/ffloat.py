"""WP-CPF validation float (FLOAT): F_(m,kappa) and F^D_m of def:tl5-hfxi-terms at points, written from the text and
independently of cpf.py: different arithmetic (plain floating point, no enclosure), a different engine (RIG-S1's lie5:
real coordinates (u, v, x, phi1, phi2), jets in (u, v, x), exact trigonometric polynomials on the half phase grid) and a
different route to the operators:

  * p_K is computed as ad_(Z_1) .. ad_(Z_(m+1)) L^ with ad_W p := [L_W, p] (def:tl5-hf-triples defines L_W p by
    L_W(p Psi) = p(L_W Psi) + (L_W p) Psi, and K[pi^Z] = L_Z L^ by eq:tl5-hf-comm), on the COORDINATE form
    p Psi_mn = A^ab d_a d_b Psi_mn + o1[a, r, s, m, n] d_a Psi_rs + o0[r, s, m, n] Psi_rs, starting from L^ = box + 2 Rcal
    written out in coordinates; so eq:tl5-hf-k and the L-recursion of the text are not used, only checked;
  * the words are the REAL words over Gamma = {T, K12, K34, K13, K14, K23, K24} (lie5's real fields), at any phase;
  * the covariant coefficients (p^2, p^1, p^0) at the point are read off by substituting the coordinate jets of Psi in
    terms of (D^2 Psi, D^ Psi, Psi), and moved to the frame of geom.frame (lemmaF's);
  * R^D, R^Y of lem:tl5-hf-recovery from D^Z, D^2 Z of the real fields by lie5's covariant derivative, with c^ab_j by
    solving M (all six K_ab, any phase), C_(A1) and Rcal from lie5's coordinate Riemann tensor;
  * the operator norms by an SVD of the stacked family matrices.
usage: python3 ffloat.py SEED t,s,x[;t,s,x...] MMAX [q1,q2,...]   (prints JSON)"""
import sys, os, json, itertools, math, time
import numpy as np
SCR = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
for _p in (SCR + '/rig', SCR + '/g0'):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import sources as SR, geom as Gm
import lie5 as L5

APP = {1: SCR + '/g0/appC_R528_264_40_48.npz', 2: SCR + '/g0/appC2_R528_264_40_48.npz'}
NQ = L5.NQ
KN = L5.KN
ETA = np.array([-1.0, 1, 1, 1, 1])
I5 = np.eye(5)
ZR = ['T', 'K13', 'K14', 'K23', 'K24']
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']


def psum(a, b):
    return ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)


def jein(spec, a, b, n):
    """truncated jet product (order n) of a (K, ..., Q, P) and b (K, ..., Q, P), the middle axes contracted by spec"""
    mm = L5.mulmap(n)
    ins, out = spec.split('->'); sa, sb = ins.split(',')
    res = None
    for j in range(len(mm)):
        ii, kk = mm[j]
        t = np.einsum('i' + sa + 'qp,' + sb + 'qp->i' + out + 'qp', a[ii], b[j])
        if res is None:
            res = np.zeros((len(mm),) + t.shape[1:])
        res[kk] += t
    return res


def jd(a, n, r, par):
    """d_r of the array a (order n) -> order n - 1 (r < 3: jet derivative; r = 3, 4: spectral phase derivative)"""
    if r < 3:
        return L5.jder(a, n, r)
    return L5.dphase(a[:KN(n - 1)], par, r - 3)


def bq(a):
    """broadcast the phase axis (second last) to NQ"""
    if a.shape[-2] == NQ:
        return a
    return np.ascontiguousarray(np.broadcast_to(a, a.shape[:-2] + (NQ, a.shape[-1])))


class Fld:
    """a real vector field: v (K(N0), 5, Q, P) and its derivative arrays d1 [a, l], d2 [a, b, l], d3 [a, b, c, l]"""

    def __init__(self, v, N0, par, name):
        self.v, self.N0, self.par, self.name = v, N0, par, name
        self.nz = [r for r in range(5) if np.any(v[:, r])]
        d1 = np.stack([jd(v, N0, a, par) for a in range(5)], 1)                       # (K, a, l, Q, P)
        d2 = np.stack([jd(d1, N0 - 1, b, par) for b in range(5)], 1)                  # (K, b, a, l)
        d3 = np.stack([jd(d2, N0 - 2, c, par) for c in range(5)], 1)                  # (K, c, b, a, l)
        self.d1, self.d2, self.d3 = d1, d2, d3


def fields(B):
    N0, P = B.N0, B.P
    out = {}
    T = B.field_T()
    v = np.zeros((KN(N0), 5, NQ, P))
    for r, (a, jl) in T.comp.items():
        v[:, r] = bq(a)
    out['T'] = Fld(v, N0, (0, 0), 'T')
    for nm, r in (('K12', 3), ('K34', 4)):
        v = np.zeros((KN(N0), 5, NQ, P)); v[0, r] = 1.0
        out[nm] = Fld(v, N0, (0, 0), nm)
    for nm in ('13', '14', '23', '24'):
        Fm = B.field_M(nm)
        v = np.zeros((KN(N0), 5, NQ, P))
        for r, (a, jl) in Fm.comp.items():
            v[:, r] = a
        out['K' + nm] = Fld(v, N0, (1, 1), 'K' + nm)
    return out


# ------------------------------------------------------------------ L^ in coordinates, and ad_W
def lhat(B):
    """A (order N0), o1 (N0 - 1), o0 (N0 - 2) of L^ = box + 2 Rcal in coordinates"""
    N0 = B.N0
    G = B.G.a; Gi = B.Gi.a; Gam = B.Gam                                   # Q = 1
    n1, n2 = N0 - 1, N0 - 2
    A = bq(Gi[:, :, :, :, :])
    Gi1 = Gi[:KN(n1)]
    o1 = np.zeros((KN(n1), 5, 5, 5, 5, 5, 1, B.P))
    t = jein('gb,rbm->grm', Gi1, Gam, n1)                                 # g^(gb) Gam^r_(bm)
    tr = jein('ab,gab->g', Gi1, Gam, n1)                                  # g^(ab) Gam^g_(ab)
    o1 -= 2 * np.einsum('Kgrmqp,sn->Kgrsmnqp', t, I5)
    o1 -= 2 * np.einsum('Kgsnqp,rm->Kgrsmnqp', t, I5)
    o1 -= np.einsum('Kgqp,rm,sn->Kgrsmnqp', tr, I5, I5)
    Gi2 = Gi[:KN(n2)]; Gam2 = Gam[:KN(n2)]
    dGam = np.zeros((KN(n2), 5, 5, 5, 5, 1, B.P))                          # [a, r, b, m] = d_a Gam^r_(bm)
    for a in range(3):
        dGam[:, a] = L5.jder(Gam, n1, a)
    o0 = np.zeros((KN(n2), 5, 5, 5, 5, 1, B.P))
    t = jein('ab,arbm->rm', Gi2, dGam, n2)                                # g^(ab) d_a Gam^r_(bm)
    o0 -= np.einsum('Krmqp,sn->Krsmnqp', t, I5) + np.einsum('Ksnqp,rm->Krsmnqp', t, I5)
    trl = jein('ab,lab->l', Gi2, Gam2, n2)                                # g^(ab) Gam^l_(ab)
    t = jein('l,rlm->rm', trl, Gam2, n2)
    o0 += np.einsum('Krmqp,sn->Krsmnqp', t, I5) + np.einsum('Ksnqp,rm->Krsmnqp', t, I5)
    gG = jein('ab,lam->blm', Gi2, Gam2, n2)                               # g^(ab) Gam^l_(am)
    t = jein('blm,rbl->rm', gG, Gam2, n2)                                 # g^(ab) Gam^l_(am) Gam^r_(bl)
    o0 += np.einsum('Krmqp,sn->Krsmnqp', t, I5) + np.einsum('Ksnqp,rm->Krsmnqp', t, I5)
    gG2 = jein('ab,ram->brm', Gi2, Gam2, n2)                              # g^(ab) Gam^r_(am)
    t = jein('brm,sbn->rsmn', gG2, Gam2, n2)                              # g^(ab) Gam^r_(am) Gam^s_(bn)
    o0 += t + np.einsum('Ksrnmqp->Krsmnqp', t)
    Ru = B.riemann().a                                                    # R^r_(s m n), order N0 - 2
    Rl = jein('ml,lanb->manb', G[:KN(n2)], Ru, n2)                         # R_(m a n b)
    Rgg = jein('manb,ar->mrnb', Rl, Gi2, n2)
    Rgg = jein('mrnb,bs->rsmn', Rgg, Gi2, n2)
    o0 += 2 * Rgg
    Ric = np.einsum('Klmla...->Kma...', Ru)                               # Ric_(m a) = R^l_(m l a)
    t = jein('ma,ar->mr', Ric, Gi2, n2)                                   # Ric_(m a) g^(a r)
    o0 -= np.einsum('Kmrqp,sn->Krsmnqp', t, I5) + np.einsum('Knsqp,rm->Krsmnqp', t, I5)
    return dict(A=A, o1=bq(o1), o0=bq(o0), n=n2, par=(0, 0))


def ad(op, W):
    """[L_W, p] for the coordinate operator p (orders: A n + 2, o1 n + 1, o0 n) -> orders lowered by one"""
    n = op['n']; par = op['par']
    A, o1, o0 = op['A'], op['o1'], op['o0']
    nA, n1, n0 = n + 1, n, n - 1
    def wdot(X, nx):
        out = None
        for r in W.nz:
            t = jein(',' + 'abcdefg'[:X.ndim - 3] + '->' + 'abcdefg'[:X.ndim - 3], W.v[:, r], jd(X, nx, r, par), nx - 1)
            out = t if out is None else out + t
        return out
    d1, d2, d3 = W.d1, W.d2, W.d3
    A1 = wdot(A, n + 2) - jein('lb,la->ab', A, d1, nA) - jein('al,lb->ab', A, d1, nA)
    o = wdot(o1, n + 1)
    o += jein('ml,arsln->arsmn', d1, o1, n1) + jein('nl,arsml->arsmn', d1, o1, n1)
    o -= jein('ka,krsmn->arsmn', d1, o1, n1) + jein('kr,aksmn->arsmn', d1, o1, n1) + jein('ks,arkmn->arsmn', d1, o1, n1)
    t = jein('bg,bga->a', A, d2, n1)
    o -= np.einsum('Kaqp,rm,sn->Karsmnqp', t, I5, I5)
    t2 = jein('ba,bmr->amr', A, d2, n1)
    o -= 2 * np.einsum('Kamrqp,sn->Karsmnqp', t2, I5) + 2 * np.einsum('Kansqp,rm->Karsmnqp', t2, I5)
    z = wdot(o0, n)
    z += jein('ml,rsln->rsmn', d1, o0, n0) + jein('nl,rsml->rsmn', d1, o0, n0)
    z -= jein('kr,ksmn->rsmn', d1, o0, n0) + jein('ks,rkmn->rsmn', d1, o0, n0)
    t3 = jein('bg,bgmr->mr', A, d3, n0)
    z -= np.einsum('Kmrqp,sn->Krsmnqp', t3, I5) + np.einsum('Knsqp,rm->Krsmnqp', t3, I5)
    z -= jein('akr,aksmn->rsmn', d2, o1, n0) + jein('aks,arkmn->rsmn', d2, o1, n0)
    return dict(A=A1, o1=o, o0=z, n=n0, par=psum(par, W.par))


# ------------------------------------------------------------------ covariant form in the frame, at a point
class Point:
    """the frame, Christoffel symbols, Riemann tensor and the recovery maps at (phase q, point p)"""

    def __init__(self, B, flds, q, p):
        self.q, self.p = q, p
        Gam = B.Gam
        self.G = B.G.a[0, :, :, 0, p]; self.Gi = B.Gi.a[0, :, :, 0, p]
        self.Gam = Gam[0, :, :, :, 0, p]
        self.dGam = np.zeros((5, 5, 5, 5))
        for a in range(3):
            self.dGam[a] = L5.jder(Gam, B.nG, a)[0, :, :, :, 0, p]
        self.E = B.E[p]; self.nT = B.nX[p]
        self.Einv = np.einsum('R,ab,Rb->Ra', ETA, self.G, self.E)
        Ru = B.riemann().a[0, :, :, :, :, 0, p]
        Rl = np.einsum('al,lbcd->abcd', self.G, Ru)
        E = self.E
        self.Rf = np.einsum('abcd,Aa,Bb,Cc,Dd->ABCD', Rl, E, E, E, E)
        # D^Z, D^2 Z of the fields at (q, p), in the frame: z[A, B] = e^B(D_A Z), zz[A, M, C] = e^C((D_A D Z)(F_M))
        self.z = {}; self.Zv = {}
        for nm, W in flds.items():
            T1 = L5.Ten(W.v.copy(), W.N0, 'u', W.par)
            D1 = B.cov(T1); D2 = B.cov(D1)
            dz = D1.a[0][..., q, p]; ddz = D2.a[0][..., q, p]
            z = np.einsum('Aa,Bl,al->AB', E, self.Einv, dz)
            zz = np.einsum('Ab,Ma,Cl,bal->AMC', E, E, self.Einv, ddz)
            self.z[nm] = (z, zz)
            self.Zv[nm] = W.v[0, :, q, p]
        self.recovery()

    def recovery(self):
        E, G = self.E, self.G
        names = ['K12', 'K34', 'K13', 'K14', 'K23', 'K24']
        v = np.array([[self.Zv[nm] @ G @ E[2 + j] for j in range(3)] for nm in names])       # (6, 3): g(K_ab, f_j)
        M = v.T @ v
        c = np.linalg.solve(M, v.T)                                                          # (3, 6): c^ab_j
        self.lamM = np.linalg.eigvalsh(M)[0]
        zY = []
        for j in range(3):
            z = sum(c[j, i] * self.z[nm][0] for i, nm in enumerate(names))
            zz = sum(c[j, i] * self.z[nm][1] for i, nm in enumerate(names))
            zY.append((z, zz))
        def zeta(z, zz, A):
            """the D- and Y-parts of z_(Z,A) as arrays [M, N, B, P, Q] (on D_BPQ) and [M, N, P, Q] (on Y_PQ)"""
            ZD = np.zeros((5, 5, 5, 5, 5)); ZY = np.zeros((5, 5, 5, 5))
            for Mi in range(5):
                for Ni in range(5):
                    for Bi in range(5):
                        ZD[Mi, Ni, Bi, Mi, Ni] += z[A, Bi]                 # (D_A Z)^B D_B
                    for Ci in range(5):
                        ZD[Mi, Ni, A, Ci, Ni] += z[Mi, Ci]                 # D(F_A, D_(F_M) Z, F_N)
                        ZD[Mi, Ni, A, Mi, Ci] += z[Ni, Ci]                 # D(F_A, F_M, D_(F_N) Z)
                        ZY[Mi, Ni, Ci, Ni] += zz[A, Mi, Ci]
                        ZY[Mi, Ni, Mi, Ci] += zz[A, Ni, Ci]
            return ZD, ZY
        RD = np.zeros((5, 5, 5, 5, 5, 5, 5)); RY = np.zeros((5, 5, 5, 5, 5, 5))
        zT = self.z['T']
        for A in range(5):
            ZD, ZY = zeta(zT[0], zT[1], A)
            RD[A, 0] = -ZD / self.nT; RY[A, 0] = -ZY / self.nT
            for j in range(3):
                ZD, ZY = zeta(zY[j][0], zY[j][1], A)
                RD[A, 2 + j] = -ZD; RY[A, 2 + j] = -ZY
        Rf = self.Rf
        for A in range(5):
            if A == 1:
                continue
            Cm = np.zeros((5, 5, 5, 5))
            for Mi in range(5):
                for Ni in range(5):
                    for Ci in range(5):
                        Cm[Mi, Ni, Ci, Ni] -= ETA[Ci] * Rf[Ci, Mi, A, 1]
                        Cm[Mi, Ni, Mi, Ci] -= ETA[Ci] * Rf[Ci, Ni, A, 1]
            RD[A, 1] = RD[1, A]; RY[A, 1] = RY[1, A] + Cm
        Ric = np.einsum('CACB,C->AB', Rf, ETA)
        Rc = np.zeros((5, 5, 5, 5))
        for Mi in range(5):
            for Ni in range(5):
                for Ci in range(5):
                    for Di in range(5):
                        Rc[Mi, Ni, Ci, Di] += ETA[Ci] * ETA[Di] * Rf[Mi, Ci, Ni, Di]
                    Rc[Mi, Ni, Ci, Ni] -= 0.5 * Ric[Mi, Ci] * ETA[Ci]
                    Rc[Mi, Ni, Mi, Ci] -= 0.5 * ETA[Ci] * Ric[Ci, Ni]
        RD[1, 1] = RD[0, 0] - RD[2, 2] - RD[3, 3] - RD[4, 4]
        RY[1, 1] = -2 * Rc + RY[0, 0] - RY[2, 2] - RY[3, 3] - RY[4, 4]
        self.RD, self.RY = RD, RY

    def covariant(self, op):
        """(P^AB, p1 [M, N, C, P, Q] on D_CPQ, p0 [M, N, P, Q] on Y_PQ) in the frame at (q, p)"""
        q, p = self.q, self.p
        A = op['A'][0, :, :, q, p]; o1 = op['o1'][0, ..., q, p]; o0 = op['o0'][0, ..., q, p]
        Gm_, dG = self.Gam, self.dGam
        # -Fir as a first-order coefficient on d_g Psi_rs (A symmetric)
        a1 = 2 * np.einsum('gb,rbm,sn->grsmn', A, Gm_, I5) + 2 * np.einsum('gb,sbn,rm->grsmn', A, Gm_, I5) \
            + np.einsum('ab,gab,rm,sn->grsmn', A, Gm_, I5, I5)
        p1 = o1 + a1
        # p0 = o0 + p1 o (Gamma insertion) + A . (-Zer)
        p0 = o0 + np.einsum('akSmn,rak->rSmn', p1, Gm_) + np.einsum('arkmn,sak->rsmn', p1, Gm_)
        z = np.einsum('ab,akbm,sn->ksmn', A, dG, I5) + np.einsum('ab,akbn,rm->rkmn', A, dG, I5)
        tl = np.einsum('ab,lab->l', A, Gm_)
        z -= np.einsum('l,klm,sn->ksmn', tl, Gm_, I5) + np.einsum('l,kln,rm->rkmn', tl, Gm_, I5)
        z -= np.einsum('ab,lam,kbl,sn->ksmn', A, Gm_, Gm_, I5) + np.einsum('ab,lam,kbn->lkmn', A, Gm_, Gm_)
        z -= np.einsum('ab,lan,kbm->klmn', A, Gm_, Gm_) + np.einsum('ab,lan,kbl,rm->rkmn', A, Gm_, Gm_, I5)
        p0 = p0 + z
        E, Ei = self.E, self.Einv
        P = np.einsum('Aa,Bb,ab->AB', Ei, Ei, A)
        p1f = np.einsum('Mm,Nn,Cg,Pr,Qs,grsmn->MNCPQ', E, E, Ei, Ei, Ei, p1, optimize=True)
        p0f = np.einsum('Mm,Nn,Pr,Qs,rsmn->MNPQ', E, E, Ei, Ei, p0, optimize=True)
        return P, p1f, p0f

    def Fmat(self, op):
        """the 15 x 90 matrix of the word in the S_p coordinates: columns (w+, w-, xi_1..3, Y)"""
        P, p1f, p0f = self.covariant(op)
        D = np.einsum('AB,ABMNCPQ->MNCPQ', P, self.RD) + p1f
        Y = np.einsum('AB,ABMNPQ->MNPQ', P, self.RY) + p0f
        Fd = np.einsum('kMN,MNCPQ,lPQ->kCl', EB, D, EB)                    # on D(F_C) in coordinates l
        Fy = np.einsum('kMN,MNPQ,lPQ->kl', EB, Y, EB)
        out = np.zeros((15, 90))
        out[:, 0:15] = 0.5 * (Fd[:, 0] + Fd[:, 1]); out[:, 15:30] = 0.5 * (Fd[:, 0] - Fd[:, 1])
        for j in range(3):
            out[:, 30 + 15 * j:45 + 15 * j] = Fd[:, 2 + j]
        out[:, 75:] = Fy
        FD = np.concatenate([Fd[:, C] for C in range(5)], 1)               # on D (|D| Frobenius)
        return out, FD


def _eb():
    E = np.zeros((15, 5, 5)); k = 0
    for A in range(5):
        for B in range(A, 5):
            if A == B: E[k, A, A] = 1.0
            else: E[k, A, B] = E[k, B, A] = 1 / math.sqrt(2)
            k += 1
    return E


EB = _eb()
COLS = {'p': slice(0, 15), 'm': slice(15, 30), 'par': slice(30, 75), '0': slice(75, 90)}


def point_F(seed, pts, mmax, phases=(0,)):
    """{(point index, q): {name: value}} with name F_m_k and FD_m"""
    N0 = mmax + 3
    Zc = np.load(APP[seed]); ch = SR.Chart(-10.0, -1.1, 0.5, 3.5)
    out = {}
    for ip, (t, s, x) in enumerate(pts):
        F, Uu, V, X = SR.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, np.array([t]), np.array([s]), np.array([x]), N0)
        B = L5.Background(F, Uu, X, N0)
        flds = fields(B)
        Lh = lhat(B)
        pts_ = [Point(B, flds, q, 0) for q in phases]
        mats = {q: {m: [] for m in range(mmax + 1)} for q in phases}
        def rec(op, depth):
            for q, Pt in zip(phases, pts_):
                Fk, FDk = Pt.Fmat(op)
                mats[q][depth].append((Fk, FDk))
            if depth < mmax:
                for L in RL:
                    rec(ad(op, flds[L]), depth + 1)
        for z in ZR:
            rec(ad(Lh, flds[z]), 0)
        for q in phases:
            res = {}
            for m in range(mmax + 1):
                Fs = np.stack([a for a, b in mats[q][m]]); FDs = np.stack([b for a, b in mats[q][m]])
                for k, sl in COLS.items():
                    Mk = Fs[:, :, sl].reshape(-1, sl.stop - sl.start)
                    res['F_%d_%s' % (m, k)] = float(np.linalg.svd(Mk, compute_uv=False)[0])
                res['FD_%d' % m] = float(np.linalg.svd(FDs.reshape(-1, 75), compute_uv=False)[0])
                res['nwords_%d' % m] = len(mats[q][m])
            res['lamM'] = float(pts_[phases.index(q)].lamM); res['nT'] = float(pts_[0].nT)
            out['%d_%d' % (ip, q)] = res
    return out


if __name__ == '__main__':
    seed = int(sys.argv[1])
    pts = [tuple(float(v) for v in s.split(',')) for s in sys.argv[2].split(';')]
    mmax = int(sys.argv[3])
    phases = tuple(int(v) for v in sys.argv[4].split(',')) if len(sys.argv) > 4 else (0,)
    c0 = time.process_time()
    r = point_F(seed, pts, mmax, phases)
    r['cpu'] = time.process_time() - c0
    r['vmhwm_kB'] = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])
    print(json.dumps(r))
