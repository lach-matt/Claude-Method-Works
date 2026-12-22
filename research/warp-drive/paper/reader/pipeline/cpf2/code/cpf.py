"""WP-CPF: per-cell outward enclosures of F_(m,kappa) of def:tl5-hfxi-terms (chapter 87), kappa in {+, -, par, 0},
m = 0..3, and of F^D_m, F^Y_m of lem:tl5-hfxi-couplings (c), from the jets of the background on a (t, sigma, x) cell,
in TMK arithmetic (tmk.py, order K) through the chart engine che.py of WP-D's store and WP-CPL's cpl.py helpers.

  F_(m,kappa) = || (D, Y) -> (p^2_K . (R^D D + R^Y Y) + p^1_K . D + p^0_K . Y)_K ||   on jets with only a kappa-component,
  the words K = (Z_1..Z_(m+1)), Z_i in Gamma, p_K = L_(Z_1)..L_(Z_m) K[pi^(Z_(m+1))].

Method (proved in the WP-CPF report):
  * the operator of every COMPLEX single-mode word (z, w) is carried through the L-recursion of def:tl5-hf-triples in
    the compact tensorial form  p Psi = P^ab D_a D_b Psi + (a^a D_a Psi + B^(ar)_m D_a Psi_(r n) + B^(ar)_n D_a Psi_(m r))
    + (c^r_m Psi_(r n) + c^r_n Psi_(m r) + G^(rs)_(mn) Psi_(rs)), started from K[pi^z] of eq:tl5-hf-k, L_W acting on
    each coefficient tensor (the contraction pattern is built from the identity, which L_W kills) and the correction
    terms of def:tl5-hf-triples with Gamma'[pi^W] and D Gamma'[pi^W] of the single letter W;
  * every tensor is a che.Ten of BJets with TMK coefficients; values at phase (0, 0) in the frame (E0, E1, f1, f2, f3),
    each component pre-signed by the sign of i^(sum of the frame parities) so that the contractions with the
    orthonormal basis of S_p (cpl.EB) are consistent; real words from complex ones through cpl.word_plan, the parity
    rule (odd -> 0, = 2 mod 4 -> sign) applied once per real word;
  * R^D, R^Y of lem:tl5-hf-recovery (H = 0) from D^Z, D^2 Z of T, K13, K23, K12, K34, K14 (the fields with c^ab_j != 0
    at phase 0, where M is diagonal), C_(A1) and Rcal from the frame Riemann tensor;
  * the families' Gram matrices streamed over chunks of real words: Q from the float centre, a = |M q1|^2 as a TMK,
    the rest by Ball products with the symmetric off-diagonal radius (R-WP-CPL M1) and Gershgorin, the 2 x 2 block
    bound and 1/(1 - |Q^T Q - I|) (the bound of cpl.gram_top, streamed)."""
import sys, os, math, time, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, 'eng'), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import ball as BL, tmk as TK, bjet as BJ, che as CH, cpl
import letters as LT
from ball import Ball, U, ETA
from tmk import TMK
from che import Ten, add, smul, charge

PF = cpl.PF
ETAV = cpl.ETAV
EB = cpl.EB
COLS = {'p': slice(0, 15), 'm': slice(15, 30), 'par': slice(30, 75), '0': slice(75, 90)}
KAPPA = ('p', 'm', 'par', '0')


# ------------------------------------------------------------------ che tensor algebra
def cprod(C, A, B, pairs, perm=None, scale=None):
    """contraction of che tensors A, B over pairs (slot of A, slot of B), one 'u' and one 'd' each; output slots: the
    remaining slots of A then of B, re-ordered by perm (new[i] = old[perm[i]]), times scale"""
    sa = [p[0] for p in pairs]; sb = [p[1] for p in pairs]
    for x, y in pairs:
        assert {A.sl[x], B.sl[y]} == {'u', 'd'}, ('contraction of like slots', A.sl, B.sl, pairs)
    ra = [i for i in range(len(A.sl)) if i not in sa]; rb = [i for i in range(len(B.sl)) if i not in sb]
    sl = ''.join(A.sl[i] for i in ra) + ''.join(B.sl[i] for i in rb)
    idx = {}
    for J, Fb in B.c.items():
        idx.setdefault(tuple(J[i] for i in sb), []).append((tuple(J[i] for i in rb), Fb, B.q(J)))
    out = {}
    for I, Fa in A.c.items():
        lst = idx.get(tuple(I[i] for i in sa))
        if not lst:
            continue
        qa = A.q(I); Ir = tuple(I[i] for i in ra)
        for (Jr, Fb, qb) in lst:
            K = Ir + Jr
            out[K] = add(out.get(K), C.tmul(Fa, qa, Fb, qb))
    if perm is not None:
        out = {tuple(K[p] for p in perm): v for K, v in out.items()}
        sl = ''.join(sl[p] for p in perm)
    if scale is not None and scale != 1.0:
        out = {K: smul(v, scale) for K, v in out.items()}
    return Ten(sl, (A.k[0] + B.k[0], A.k[1] + B.k[1]), out, min(A.N, B.N))


def tperm(T, perm):
    return Ten(''.join(T.sl[p] for p in perm), T.k, {tuple(K[p] for p in perm): v for K, v in T.c.items()}, T.N)


def tscale(T, s):
    return Ten(T.sl, T.k, {K: smul(v, s) for K, v in T.c.items()}, T.N)


def tlin(*terms):
    """sum of (sign, Ten) of one slot type and mode"""
    out = {}; sl = None; k = None; N = None
    for s, T in terms:
        if T is None:
            continue
        sl = T.sl if sl is None else sl; k = T.k if k is None else k
        assert T.sl == sl and tuple(T.k) == tuple(k), ('tlin', T.sl, sl, T.k, k)
        N = T.N if N is None else min(N, T.N)
        for K, v in T.c.items():
            out[K] = add(out.get(K), v if s > 0 else -v)
    return Ten(sl, k, out, N)


def cself(T, s1, s2):
    """trace of T over slots s1, s2 (one 'u', one 'd')"""
    assert {T.sl[s1], T.sl[s2]} == {'u', 'd'}
    rest = [i for i in range(len(T.sl)) if i not in (s1, s2)]
    out = {}
    for I, v in T.c.items():
        if I[s1] != I[s2]:
            continue
        K = tuple(I[i] for i in rest)
        out[K] = add(out.get(K), v)
    return Ten(''.join(T.sl[i] for i in rest), T.k, out, T.N)


def const_field(C, comps, N):
    """a mode-(0,0) vector field with constant components {index: float}"""
    one = CH.const_like(C.c_, 1.0, N)
    return Ten('u', (0, 0), {(i,): smul(one, v) for i, v in comps.items()}, N)


# ------------------------------------------------------------------ frame values at phase 0
_SG = {}


def presign(r):
    """(sign of i^(sum PF), parity mod 2) over (5,)*r frame indices"""
    if r not in _SG:
        sg = np.zeros((5,) * r); p2 = np.zeros((5,) * r, int)
        for J in itertools.product(range(5), repeat=r):
            e = sum(PF[j] for j in J)
            sg[J] = -1.0 if (e % 4) in (2, 3) else 1.0
            p2[J] = e % 2
        _SG[r] = (sg, p2)
    return _SG[r]


def tsign(T, sg):
    """T times an exact array of +-1 / 0 (broadcast over the cell axis): exact"""
    s = sg[..., None]
    return TMK(T.c * s[None], T.rad * np.abs(s))


def fvals(V0, T, Fm, cof):
    """frame components at phase 0 of a che tensor (contravariant slots with the coframe, covariant with the frame),
    pre-signed: TMK (5,)*r + (nc,)"""
    r = len(T.sl)
    D = V0.dense(T)
    letters = 'abcd'[:r]; up = 'ABCD'[:r]
    cur = D; cs = letters
    for s in range(r):
        ns = cs[:s] + up[s] + cs[s + 1:]
        M = cof if T.sl[s] == 'u' else Fm
        cur = TK.einsum('%sp,%s%sp->%sp' % (cs, up[s], cs[s], ns), cur, M)
        cs = ns
    return tsign(cur, presign(r)[0])


def parity_rule(T, p, r):
    """the reality rule on a pre-signed real combination of overall i-parity p (0 or 1): total p + par2 odd -> 0,
    = 2 -> sign"""
    _, p2 = presign(r)
    e = p + p2
    s = np.where(e % 2 == 1, 0.0, np.where(e == 2, -1.0, 1.0))
    return tsign(T, s)


# ------------------------------------------------------------------ constant weights
def _weights():
    Wk = np.einsum('kMN,lCN->klCM', EB, EB)                         # W[k,l,C,M] = sum_N EB[k,M,N] EB[l,C,N]
    WG = np.einsum('kMN,lCD->klCDMN', EB, EB)                         # (G Psi)_k from Psi_l: G^(CD)_(MN)
    T75 = np.zeros((5, 15, 75))                                        # D (A', l) -> columns (w+, w-, xi1, xi2, xi3)
    for l in range(15):
        T75[0, l, l] = 0.5; T75[1, l, l] = 0.5
        T75[0, l, 15 + l] = 0.5; T75[1, l, 15 + l] = -0.5
        for j in range(3):
            T75[2 + j, l, 30 + 15 * j + l] = 1.0
    Wa = np.einsum('kl,Alc->Akc', np.eye(15), T75)                   # a^A -> (k, col)
    WB = 2.0 * np.einsum('klCM,Alc->ACMkc', Wk, T75)                   # B^(AC)_M -> (k, col)
    # D-basis columns (for F^D): d_A = D(F_A): w+ = d0 + d1, w- = d0 - d1, xi_j = d_(j+1)
    TD = np.zeros((90, 75))
    for l in range(15):
        TD[l, l] = 1.0; TD[l, 15 + l] = 1.0
        TD[15 + l, l] = 1.0; TD[15 + l, 15 + l] = -1.0
        for j in range(3):
            TD[30 + 15 * j + l, 30 + 15 * j + l] = 1.0
    return dict(Wk=Wk, WG=WG, T75=T75, Wa=Wa, WB=WB, TD=TD)


WTS = _weights()


# ------------------------------------------------------------------ the stored weights' own rounding
WTHETA = 4.0 * U          # > the relative error of every stored weight entry, which weights_theta() proves <= 2 U


def wtein(spec, T, W):
    """cpl.tein for a stored weight W (Wk, WG, WB, cpl.bulk_weights' WR), whose entries are those of the exact weight
    (cpl.EB with 2^-1/2 exact) up to a relative error below WTHETA, an exact zero stored as 0 (weights_theta): the
    exact contraction lies within WTHETA |W| (S + rad) of the stored one, added to the radius and rounded up"""
    out = cpl.tein(spec, T, W)
    ins, o = spec.split('->'); a, b = ins.split(',')
    sizes = dict(zip(a, T.shape)); sizes.update(zip(b, W.shape))
    n = 1
    for ch in set(a + b) - set(o):
        n *= sizes[ch]
    extra = np.einsum(spec, T.S() + T.rad, np.abs(W), optimize=True) * WTHETA
    return TMK(out.c, TK.rup(out.rad + TK.rup(extra, n + 4), 2))


def _sfac(n):
    """the exact scale of each S_p basis element in cpl.EB: 1 on the diagonal ones, 2^-1/2 on the others"""
    return np.array([0 if A == B else 1 for (A, B) in cpl.SYM])


def weights_theta():
    """PROOF, entry by entry in exact rational arithmetic: every stored weight W~ (Wk, WG, WB, WR) satisfies
    |W~ - W| <= theta |W~| with W the exact weight, and W~ = 0 exactly where W = 0.  The exact weight is bilinear in the
    basis, so W = s_j s_k W' with W' the same formula on the indicator basis E' (entries 0, 1; computed in floats, exact:
    every intermediate is a multiple of 2^-3 below 2^30, checked) and s = 2^-(1/2) per off-diagonal index; 2^-1/2 is
    enclosed by rationals [lo, hi] with lo^2 < 1/2 < hi^2.  Returns {name: theta / U} (a rigorous upper bound)."""
    from fractions import Fraction as Fr
    lo = Fr(7071067811865475244, 10 ** 19); hi = lo + Fr(1, 10 ** 19)
    assert lo * lo < Fr(1, 2) < hi * hi
    Ep = np.zeros((15, 5, 5))
    for k, (A, B) in enumerate(cpl.SYM):
        Ep[k, A, B] = Ep[k, B, A] = 1.0
    saveE, saveC = cpl.EB, EB
    try:
        globals()['EB'] = Ep; cpl.EB = Ep; cpl._BW.clear()
        Wp = _weights(); Wp['WR'] = cpl.bulk_weights()['WR'].copy()
    finally:
        globals()['EB'] = saveC; cpl.EB = saveE; cpl._BW.clear()
    Wt = dict(WTS); Wt['WR'] = cpl.bulk_weights()['WR']
    off = _sfac(15)
    l75 = np.arange(75) % 15
    # which axes carry a basis index: name -> list of (axis, map from that axis' index to the basis index)
    axes = {'Wk': [(0, None), (1, None)], 'WG': [(0, None), (1, None)], 'WB': [(3, None), (4, l75)], 'WR': [(0, None), (1, None)]}
    out = {}
    for nm, ax in axes.items():
        Wf, Wq = Wt[nm], Wp[nm]
        q8 = Wq * 8.0
        assert np.all(q8 == np.round(q8)) and np.all(np.abs(q8) < 2.0 ** 30), nm
        cnt = np.zeros(Wf.shape, int)
        for (a, mp) in ax:
            v = off if mp is None else off[mp]
            sh = [1] * Wf.ndim; sh[a] = Wf.shape[a]
            cnt = cnt + v.reshape(sh)
        assert np.all((Wf == 0) == (Wq == 0)), nm
        worst = Fr(0)
        for idx in zip(*np.nonzero(Wq)):
            wf = Fr(float(Wf[idx])); wq = Fr(float(Wq[idx])); c = int(cnt[idx])
            if c == 0:
                d = abs(wf - wq)
            elif c == 2:
                d = abs(wf - wq / 2)
            else:
                d = max(abs(wf - wq * lo), abs(wf - wq * hi))
            worst = max(worst, d / abs(wf))
        out[nm] = float(worst / Fr(U)) * (1 + 1e-12)
    return out


def zmaps(z, zz, A):
    """the D- and Y-parts of z_(Z,A) (lem:tl5-hf-recovery) as maps on S_p-coordinates: ZD (15, 5, 15) [k, A', l],
    ZY (15, 15); z[A, B] = e^B(D_(F_A) Z), zz[A, M, C] = e^C((D_A D Z)(F_M))"""
    Wk = WTS['Wk']
    nc = z.shape[-1]
    I15 = np.eye(15)
    zd = cpl.tein('Bp,kl->kBlp', z[A], I15)                          # (D_A Z)^B D_B
    t23 = wtein('CMp,klCM->klp', TK.einsum('MCp->CMp', z), Wk) * 2.0   # D(F_A, DZ., .) + D(F_A, ., DZ.)
    zd[:, A] = zd[:, A] + t23
    zy = wtein('MCp,klCM->klp', zz[A], Wk) * 2.0
    return zd, zy


# ------------------------------------------------------------------ the recovery maps R^D, R^Y in the frame
def recovery(C, V0, Fm, cof, nX2, rho):
    """R90[A, B] (TMK (5, 5, 15, 90, nc)): the D- and Y-parts of D^2 Psi(A, B) (lem:tl5-hf-recovery, H = 0, the
    v- and L-parts dropped) in the columns (w+, w-, xi_1..3, Y)"""
    nc = V0.nc
    N = C.N
    def dd(Zt):
        DZ = C.cov(Zt); DDZ = C.cov(DZ)
        return DZ, DDZ
    def real_frame(terms, p):
        z = None; zz = None
        for (r, (DZ, DDZ)) in terms:
            a = fvals(V0, DZ, Fm, cof) * r; b = fvals(V0, DDZ, Fm, cof) * r
            z = a if z is None else z + a; zz = b if zz is None else zz + b
        return parity_rule(z, p, 2), parity_rule(zz, p, 3)
    cplx = [dd(C.field_Z(*CH.SGN[k])) for k in range(4)]
    fld = {}
    fld['T'] = real_frame([(1.0, dd(C.T))], 0)
    for nm in ('K13', 'K14', 'K23'):
        ps = set(p for (_, _, p) in cpl.LETTER[nm]); assert len(ps) == 1
        fld[nm] = real_frame([(r, cplx[k - 1]) for (k, r, p) in cpl.LETTER[nm]], ps.pop())
    fld['K12'] = real_frame([(1.0, dd(const_field(C, {2: 1.0, 3: -1.0}, N)))], 1)   # K12 = i (z d_z - zb d_zb)
    fld['K34'] = real_frame([(1.0, dd(const_field(C, {4: -1.0}, N)))], 1)           # K34 = -i e_f = d_phi2
    # c^ab_j at phase 0 (M diagonal): f1 <- K13; f2 <- K23, K12; f3 <- K34, K14
    r2 = C.r2.c[0]
    nX = [nX2[j].sqrt() for j in range(3)]
    cab = {1: [('K13', (r2 * nX[0]).recip() * -1.0)],
           2: [('K23', r2 * nX[1].recip() * -1.0), ('K12', rho * nX[1].recip())],
           3: [('K34', (r2 * r2) * nX[2].recip()), ('K14', (rho * r2) * nX[2].recip())]}
    zY = {}
    for j, lst in cab.items():
        z = None; zz = None
        for nm, cv in lst:
            a = TK.einsum('ABp,p->ABp', fld[nm][0], cv); b = TK.einsum('AMCp,p->AMCp', fld[nm][1], cv)
            z = a if z is None else z + a; zz = b if zz is None else zz + b
        zY[j] = (z, zz)
    sc = C.sc.c[0]; eW = C.eW.c[0]
    iT = (sc * eW * 2.0).recip()
    RD = cpl.tzeros((5, 5, 15, 5, 15, nc)); RY = cpl.tzeros((5, 5, 15, 15, nc))
    for A in range(5):
        zd, zy = zmaps(fld['T'][0], fld['T'][1], A)
        RD[A, 0] = TK.einsum('kBlp,p->kBlp', zd, iT) * -1.0
        RY[A, 0] = TK.einsum('klp,p->klp', zy, iT) * -1.0
        for j in (1, 2, 3):
            zd, zy = zmaps(zY[j][0], zY[j][1], A)
            RD[A, j + 1] = zd * -1.0; RY[A, j + 1] = zy * -1.0
    # C_(A1) and Rcal from the frame Riemann tensor
    Rf = cpl.to_frame(C.riemann(), [Fm] * 4, [PF] * 4, V0)
    bw = cpl.bulk_weights()
    Rcal = wtein('rp,jkr->jkp', Rf.reshape(625, nc), bw['WR'])
    Wk = WTS['Wk']
    for A in range(5):
        if A == 1:
            continue
        Rc = TK.einsum('CMp,C->CMp', Rf[:, :, A, 1], ETAV)
        CA1 = wtein('CMp,klCM->klp', Rc, Wk) * -2.0
        RD[A, 1] = RD[1, A]
        RY[A, 1] = RY[1, A] + CA1
    RD[1, 1] = RD[0, 0] - RD[2, 2] - RD[3, 3] - RD[4, 4]
    RY[1, 1] = Rcal * -2.0 + RY[0, 0] - RY[2, 2] - RY[3, 3] - RY[4, 4]
    R90 = cpl.tzeros((5, 5, 15, 90, nc))
    R90[:, :, :, :75] = cpl.tein('ABkalp,alc->ABkcp', RD, WTS['T75'])
    R90[:, :, :, 75:] = RY
    return R90


# ------------------------------------------------------------------ the operators of the complex words
class Ops:
    """the compact operator (P, a, B, c, G) of every complex word, by the L-recursion"""

    def __init__(self, C, Wd):
        self.C = C; self.Wd = Wd
        self.g = C.g; self.gi = C.gi
        self.Ru = C.riemann_up(); self.R4 = C.riemann()
        self.Ric = cself(self.Ru, 0, 2)
        self.G1 = [Wd.get('G1', W, ()) for W in range(5)]
        self.G2 = [Wd.get('G2', W, ()) for W in range(5)]

    def level0(self, z):
        """K[pi^z] of eq:tl5-hf-k"""
        C, Wd, g, gi = self.C, self.Wd, self.g, self.gi
        pi = Wd.get('P', z, ()); H = Wd.get('H', z, ())
        G1, G2 = self.G1[z], self.G2[z]
        P = tscale(H, -1.0)
        a = cprod(C, gi, G1, [(0, 1), (1, 2)], scale=-1.0)
        B = cprod(C, gi, G1, [(0, 1)], scale=-2.0)                       # (beta, rho, mu)
        cK = cprod(C, gi, G2, [(0, 0), (1, 2)], scale=-1.0)              # (rho, mu)
        # dR^l_(m b n) = D_b G'^l_(n m) - D_n G'^l_(b m)
        dRu = {}
        for (b, l, n, m), v in G2.c.items():
            dRu[(l, m, b, n)] = add(dRu.get((l, m, b, n)), v)
            dRu[(l, m, n, b)] = add(dRu.get((l, m, n, b)), -v)
        dRu = Ten('uddd', G2.k, dRu, G2.N)
        dRic = cself(dRu, 0, 2)                                           # (sigma, nu)
        X1 = cprod(C, gi, dRic, [(1, 0)])                                 # g^(a r) dRic_(r alpha)
        X2 = cprod(C, H, self.Ric, [(1, 0)])                              # pi^(a r) Ric_(r alpha)
        c = tlin((1, cK), (-1, X1), (1, X2))                              # cK + 2 cR, cR = -(X1 - X2)/2
        dRlow = tlin((1, cprod(C, g, dRu, [(1, 0)])), (1, cprod(C, pi, self.Ru, [(1, 0)])))   # (alpha, mu, beta, nu)
        T2 = cprod(C, gi, cprod(C, gi, dRlow, [(0, 1)]), [(0, 3)])       # (b, a, alpha, beta)
        S2 = cprod(C, gi, cprod(C, H, self.R4, [(0, 1)]), [(0, 3)])
        U2 = cprod(C, H, cprod(C, gi, self.R4, [(0, 1)]), [(0, 3)])
        G = tperm(tscale(tlin((1, T2), (-1, S2), (-1, U2)), 2.0), [1, 0, 2, 3])
        return (P, a, B, c, G)

    def step(self, op, W):
        """L_W of the operator op (def:tl5-hf-triples)"""
        C = self.C
        Y = self.Wd.Zf[W]; dY = self.Wd.dZ[W]
        G1, G2 = self.G1[W], self.G2[W]
        P, a, B, c, G = op
        P1 = C.lie(Y, P, dY)
        a1 = tlin((1, C.lie(Y, a, dY)), (-1, cprod(C, P, G1, [(0, 1), (1, 2)])))
        B1 = tlin((1, C.lie(Y, B, dY)), (-1, cprod(C, P, G1, [(0, 1)], scale=2.0)))
        c1 = tlin((1, C.lie(Y, c, dY)), (-1, cprod(C, P, G2, [(0, 0), (1, 2)])), (-1, cprod(C, a, G1, [(0, 1)])),
                  (-1, cprod(C, B, G1, [(0, 1), (1, 2)], perm=[1, 0])))
        Yt = cprod(C, B, G1, [(0, 1)], perm=[0, 2, 1, 3])                 # B^(a r)_m G'^s_(a n) at (r, s, m, n)
        G1n = tlin((1, C.lie(Y, G, dY)), (-1, Yt), (-1, tperm(Yt, [1, 0, 3, 2])))
        return (P1, a1, B1, c1, G1n)


def compact_vals(V0, op, Fm, cof):
    """pre-signed frame values of one complex word's operator: P (5,5), a (5), B (5,5,5), QY (15,15) [c and G]"""
    P, a, B, c, G = op
    Pv = fvals(V0, P, Fm, cof); av = fvals(V0, a, Fm, cof); Bv = fvals(V0, B, Fm, cof)
    cv = fvals(V0, c, Fm, cof); Gv = fvals(V0, G, Fm, cof)
    QY = wtein('CMp,klCM->klp', cv, WTS['Wk']) * 2.0 + wtein('CDMNp,klCDMN->klp', Gv, WTS['WG'])
    return Pv, av, Bv, QY


def all_words(C, V0, Fm, cof, mmax, timing=None):
    """compact frame values of every complex word (z, w), |w| <= mmax, depth first"""
    Wd = LT.Words(C)
    O = Ops(C, Wd)
    vals = {}
    def rec(z, w, op, lev):
        vals[(z, w)] = compact_vals(V0, op, Fm, cof)
        if lev < mmax:
            for W in range(5):
                rec(z, (W,) + w, O.step(op, W), lev + 1)
    for z in range(5):
        rec(z, (), O.level0(z), 0)
    return vals


# ------------------------------------------------------------------ real words and the streamed Gram bound
def _sgnmask(par, p2):
    """per real word parity p (nK,) and entry parity p2 (array): the reality rule"""
    e = par.reshape((-1,) + (1,) * p2.ndim) + p2[None]
    return np.where(e % 2 == 1, 0.0, np.where(e == 2, -1.0, 1.0))


def _entry_par():
    sgP, pP = presign(2)
    _, pa = presign(1)
    _, pB = presign(3)
    pk = np.array([(PF[A] + PF[B]) % 2 for (A, B) in cpl.SYM])        # parity of an S_p basis element
    pQY = (pk[:, None] + pk[None, :]) % 2
    return pP, pa, pB, pQY


class GramAcc:
    """lambda_max of M^T M over the cell, M streamed by row blocks (cpl.gram_top's bound): pass 1 the float centre Gram,
    pass 2 a = |M q1|^2 (TMK) and the Ball parts"""

    def __init__(self, n, nc):
        self.n, self.nc = n, nc
        self.G0 = np.zeros((nc, n, n)); self.Q = None
        self.rows = 0

    def centre(self, Mc):                         # Mc (rows, n, nc) floats
        self.G0 += np.einsum('kip,kjp->pij', Mc, Mc)

    def fix(self):
        w, Q = np.linalg.eigh(self.G0)
        self.Q = np.ascontiguousarray(Q[:, :, ::-1])
        n, nc = self.n, self.nc
        self.a = None
        self.Gm = np.zeros((n, n, nc)); self.Gr1 = np.zeros((n, n, nc)); self.Gr3 = np.zeros((n, n, nc))
        self.Gaa = np.zeros((n, n, nc))

    def add(self, M):                             # M TMK (rows, n, nc)
        Y = cpl.tein('kip,pij->kjp', M, self.Q)
        y1 = Y[:, 0]
        s = cpl.tsum(y1 * y1, 0)
        self.a = s if self.a is None else self.a + s
        m = Y.c[0]; r = Y.spread(); am = np.abs(m)
        self.Gm += np.einsum('kip,kjp->ijp', m, m)
        g1 = np.einsum('kip,kjp->ijp', am, r)
        self.Gr1 += g1 + g1.transpose(1, 0, 2)
        self.Gr3 += np.einsum('kip,kjp->ijp', r, r)
        self.Gaa += np.einsum('kip,kjp->ijp', am, am)
        self.rows += M.shape[0]

    def bound(self):
        n = self.n; nK = self.rows
        a = self.a.upper()
        eps = cpl.qtq_eps(self.Q)
        if n == 1:
            return cpl.unscale(a, eps)
        Gm = self.Gm
        Gr = TK.rup(self.Gr1 + self.Gr3 + 2.0 * (nK + 1) * U * self.Gaa, nK + 6 + 2 * n)
        upr = cpl.upr
        Gabs = upr(np.abs(Gm) + Gr)
        beta = upr(np.sqrt(upr((Gabs[0, 1:] ** 2).sum(axis=0))))
        off = Gabs[1:, 1:].copy()
        for j in range(n - 1):
            off[j, j] = 0
        c = upr(upr(Gm[1:, 1:][range(n - 1), range(n - 1)] + Gr[1:, 1:][range(n - 1), range(n - 1)]) + upr(off.sum(axis=1)))
        c = c.max(axis=0)
        return cpl.unscale(cpl.top2(a, c, beta), eps)


SIGNS = [(a, b, e) for a in (1.0, -1.0) for b in (1.0, -1.0) for e in (1.0, -1.0)]
DIAG = False                                      # True: family_bounds also returns each family's two bounds (k_g, k_v)


class VertexAcc:
    """sup over the cell of ||M||_2, M streamed by row blocks, by convexity (P-F7b).  A TMK M(delta) = L(delta) + E(delta)
    with L(delta) = c_0 + sum_i delta_i c_i (the degree-1 block) affine and |E(delta)| <= hi := sum_(|alpha| >= 2) |c_alpha|
    + rad entrywise on [-1, 1]^3.  delta -> ||L(delta)|| is convex, so its maximum over the cube sits at one of the eight
    vertices; ||E(delta)|| <= || hi ||_2 (a nonnegative matrix dominates every matrix it bounds entrywise).  So
        sup ||M|| <= max_eps ||L~_eps|| + ||r||_F + ||hi||_2,
    L~_eps the computed vertex matrix (three roundings: |L(eps) - L~_eps| <= gamma_3 S1 <= 4U S1 =: r, S1 = sum_(|alpha|<=1)
    |c_alpha|).  ||L~_eps||^2 = lambda_max(L~^T L~): the Gram is accumulated in floats (E1: |G - G~| <= gamma_R
    sum|L~||L~|) and bounded by cpl.sym_top on the constant TMK (G~, that radius); ||hi||_2^2 = lambda_max(hi^T hi),
    accumulated from nonnegative floats (E2) and bounded the same way.  The excess over the true supremum is of second
    order in the cell (the degree >= 2 terms and the remainder), where the Gram bound's is of first order when the top
    eigenvalues of M^T M are close."""

    def __init__(self, n, nc):
        self.n, self.nc = n, nc
        self.G = np.zeros((8, nc, n, n)); self.A = np.zeros((8, nc, n, n)); self.NG = np.zeros((nc, n, n))
        self.r2 = np.zeros(nc); self.rows = 0; self.nadd = 0

    def add(self, M):                             # M TMK (rows, n, nc)
        f = TK._ft(TK.K)
        assert TK.K >= 1 and f.DST[1] == 1 and f.DST[2] == 4
        c = M.c
        S1 = np.abs(c[0]) + np.abs(c[1]) + np.abs(c[2]) + np.abs(c[3])
        hi = TK.rup(np.abs(c[4:]).sum(axis=0) + M.rad, f.KC + 2)
        hi = np.where(np.isnan(hi), np.inf, hi)
        r = TK.rup(4.0 * U * S1, 3)
        self.r2 += TK.rup((r * r).sum(axis=(0, 1)), r.shape[0] * r.shape[1] + 2)
        for i, (e0, e1, e2) in enumerate(SIGNS):
            L = c[0] + e0 * c[1] + e1 * c[2] + e2 * c[3]
            self.G[i] += np.einsum('kip,kjp->pij', L, L)
            aL = np.abs(L)
            self.A[i] += np.einsum('kip,kjp->pij', aL, aL)
        self.NG += np.einsum('kip,kjp->pij', hi, hi)
        self.rows += M.shape[0]; self.nadd += 1

    def bound(self):
        R = self.rows; n, nc = self.n, self.nc
        kc = TK.kc()
        def lam(G0, rad):
            c = np.zeros((kc, n, n, nc)); c[0] = G0.transpose(1, 2, 0)
            return cpl.sym_top(TMK(c, rad.transpose(1, 2, 0)))
        lv = np.full(nc, -np.inf)
        for i in range(8):
            lv = np.maximum(lv, lam(self.G[i], TK.rup(2.0 * (R + 1) * U * self.A[i], R + 4)))
        lh = lam(TK.rup(self.NG, R + 3), np.zeros_like(self.NG))
        sv = cpl.upr(np.sqrt(np.maximum(lv, 0.0)))
        sh = cpl.upr(np.sqrt(np.maximum(lh, 0.0)))
        sr = cpl.upr(np.sqrt(TK.rup(self.r2, self.nadd + 2)))     # the partial sums added across blocks (E2)
        out = cpl.upr(cpl.upr(sv + sr) + sh)
        return np.where(np.isfinite(out), out, np.inf)


def family_bounds(vals, R90, m, nc, chunk=24, want_FD=True, centres_only=False):
    """upper ends over the cell of F_(m,kappa), kappa in KAPPA, and F^D_m: dict name -> (nc,) array; with
    centres_only, the float values at the cell centre (the centre polynomial coefficients) instead"""
    cw, A, par, names = cpl.word_plan(m)
    nK = len(names)
    def stack(i):
        return cpl.tstack([vals[w][i] for w in cw], 0)
    Pw, aw, Bw, QYw = stack(0), stack(1), stack(2), stack(3)
    pP, pa, pB, pQY = _entry_par()
    Wa, WB, TD = WTS['Wa'], WTS['WB'], WTS['TD']
    fams = {k: COLS[k] for k in KAPPA}
    if want_FD:
        fams['D'] = None
    accs = {k: GramAcc(15 if k in ('p', 'm', '0') else (45 if k == 'par' else 75), nc) for k in fams}
    vaccs = {k: VertexAcc(accs[k].n, nc) for k in fams}
    def chunk_F(r0, r1, centre):
        Ar = A[r0:r1]; pr = par[r0:r1]
        if centre:
            P = np.einsum('kw,wABp->kABp', Ar.toarray(), Pw.c[0]) * _sgnmask(pr, pP)[..., None]
            a = np.einsum('kw,wAp->kAp', Ar.toarray(), aw.c[0]) * _sgnmask(pr, pa)[..., None]
            B = np.einsum('kw,wACMp->kACMp', Ar.toarray(), Bw.c[0]) * _sgnmask(pr, pB)[..., None]
            QY = np.einsum('Kw,wklp->Kklp', Ar.toarray(), QYw.c[0]) * _sgnmask(pr, pQY)[..., None]
            F = np.einsum('KABp,ABocp->Kocp', P, R90.c[0])
            F[:, :, :75] += np.einsum('KAp,Akc->Kkcp', a, Wa) + np.einsum('KACMp,ACMkc->Kkcp', B, WB)
            F[:, :, 75:] += QY
            return F
        P = tsign(cpl.tsparse(Ar, Pw), _sgnmask(pr, pP))
        a = tsign(cpl.tsparse(Ar, aw), _sgnmask(pr, pa))
        B = tsign(cpl.tsparse(Ar, Bw), _sgnmask(pr, pB))
        QY = tsign(cpl.tsparse(Ar, QYw), _sgnmask(pr, pQY))
        F = TK.einsum('KABp,ABocp->Kocp', P, R90)
        QD = cpl.tein('KAp,Akc->Kkcp', a, Wa) + wtein('KACMp,ACMkc->Kkcp', B, WB)
        F[:, :, :75] = F[:, :, :75] + QD
        F[:, :, 75:] = F[:, :, 75:] + QY
        return F
    def fam_cols(F, k, centre):
        if k == 'D':
            if centre:
                return np.einsum('Kocp,cd->Kodp', F[:, :, :75], TD[:75])
            return cpl.tein('Kocp,cd->Kodp', F[:, :, :75], TD[:75])
        return F[:, :, fams[k]]
    if centres_only:
        out = {}
        Fall = np.concatenate([chunk_F(r0, min(nK, r0 + chunk), True) for r0 in range(0, nK, chunk)], 0)
        for k in fams:
            Mc = fam_cols(Fall, k, True)
            Mc = Mc.reshape((-1,) + Mc.shape[2:])
            G = np.einsum('kip,kjp->pij', Mc, Mc)
            out[k] = np.sqrt(np.maximum(np.linalg.eigvalsh(G)[:, -1], 0))
        return out
    for r0 in range(0, nK, chunk):
        F = chunk_F(r0, min(nK, r0 + chunk), True)
        for k in fams:
            Mc = fam_cols(F, k, True)
            accs[k].centre(Mc.reshape((-1,) + Mc.shape[2:]))
    for k in fams:
        accs[k].fix()
    for r0 in range(0, nK, chunk):
        F = chunk_F(r0, min(nK, r0 + chunk), False)
        for k in fams:
            M = fam_cols(F, k, False)
            sh = M.shape
            Mf = M.reshape(sh[0] * sh[1], *sh[2:])
            accs[k].add(Mf)
            vaccs[k].add(Mf)
        del F
    out = {}
    for k in fams:                                # two upper ends, both valid at every point (P-F7, P-F7b): the smaller
        g = cpl.upr(np.sqrt(np.maximum(accs[k].bound(), 0.0)))
        v = vaccs[k].bound()
        out[k] = np.minimum(g, v)
        if DIAG:
            out[k + '_g'] = g; out[k + '_v'] = v
    return out


# ------------------------------------------------------------------ one side, all cells
def side_F(bg, boxes, side, mmax=2, N=None, want_FD=True, timing=None, centres=False):
    t0 = time.process_time()
    N = N if N is not None else max(5, mmax + 3)
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, boxes, side, N)
    tj = time.process_time()
    C = CH.Chart(F, Ut, Xt, N, side=side)
    V0 = cpl.P0(C, rho)
    nc = V0.nc
    Fm, cof, g, nX2 = cpl.frame(C, V0)
    R90 = recovery(C, V0, Fm, cof, nX2, rho)
    tr = time.process_time()
    vals = all_words(C, V0, Fm, cof, mmax)
    tw = time.process_time()
    out = {}
    for m in range(mmax + 1):
        res = family_bounds(vals, R90, m, nc, want_FD=want_FD, centres_only=centres)
        for k, v in res.items():
            out[('F_%d_%s' % (m, k)) if k != 'D' else 'FD_%d' % m] = v
    if timing is not None:
        timing.update(jets=tj - t0, rec=tr - tj, words=tw - tr, gram=time.process_time() - tw)
    return out


def cell_F(bg, boxes, mmax=2, N=None, batch=8, want_FD=True, timing=None, centres=False):
    """F_(m,kappa) (and F^D_m) on every cell (boxes (n, 3, 2) in (t, sigma, x), none straddling x = 0)"""
    boxes = np.asarray(boxes, float)
    n = len(boxes)
    sideA = boxes[:, 2, 1] <= 0
    sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    res = {}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        for b0 in range(0, len(sel), batch):
            ids = sel[b0:b0 + batch]
            o = side_F(bg, boxes[ids], side, mmax, N, want_FD, timing, centres)
            for k, v in o.items():
                if k not in res:
                    res[k] = np.full(n, np.nan)
                res[k][ids] = v
    return res
