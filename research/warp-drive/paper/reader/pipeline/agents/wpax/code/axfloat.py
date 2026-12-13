"""WP-AX independent float (FLOAT): M'_m, H'_m, F'_m (def:tl5-hfxi-terms, 87:10052-10072), M^aleph (lem:tl5-hfaleph-level,
87:11880), the couplings A^Xi_(ij') (eq:tl5-hfxi-recursion) and r_0 (87:4488), at points, from the text and not from the
enclosure code.

Arithmetic and route: plain float64, no enclosure; RIG-S1's lie5 engine (real coordinates (u, v, x, phi1, phi2), jets in
(u, v, x), exact trigonometric polynomials on the half phase grid), through WP-CPF's float ffloat.py (37a6b204), which is
NOT the enclosure code: p_K = ad_(Z_1) .. ad_(Z_(m+1)) L^ on the coordinate form of L^ over the real words of Gamma, the
covariant coefficients in the frame, R^D and R^Y from lie5's covariant derivative.  What this file adds, written here from
the text:
  * the R^V weights of lem:tl5-hf-recovery: D^2Psi(A,0) = |T|^-1 v_T(F_A), D^2Psi(A,2+j) = sum_ab c^ab_j v_ab(F_A),
    D^2Psi(A,1) = D^2Psi(1,A) for A != 1 (the C-term is R^Y's), D^2Psi(1,1) = L + D^2Psi(0,0) - sum_j D^2Psi(2+j,2+j)
    (+ R^Y terms); so p^2_K . R^V v = sum_(Z,A) w_(K,Z)[A] v_Z(F_A), a scalar weight times the identity on S_p, and
    ||v_Z -> p^2_K . R^V v|| = |w_(K,Z)|;  p^2_K . R^L L = P_K^11 L;
  * the per-word maxima M', H', F' and M^aleph, at phase 0 and, through the torus action, at any phase (alpha, beta):
    the rotation fixes T, K12, K34 and the frame up to a rotation of span(f_j), and carries (K13, K14, K23, K24) by
    O = R(alpha) (x) R(beta), R(p) = [[cos p, -sin p], [sin p, cos p]] (lie5's field_M tables); so the word K at the
    rotated point has the maps of the word O.K at the first point, multilinearly in the letters (and in the Z slot of R^V);
    the norms are frame invariant.  The rotation is checked against lie5 computed directly at grid phases (check_phase);
  * the family norms M_m (full), H_m, F^D_m, F^Y_m at the point (Route A's ingredients);
  * r_0 = (8/3)||Rcal|| + sqrt2 ||C_(.1)|| with ||Rcal|| the operator norm of Psi -> Rcal Psi on S_p and ||C_(.1)|| the
    norm of Psi -> (C_(A1) Psi)_A, A != 1, from lie5's Riemann tensor.
usage: python3 axfloat.py SEED 't,s,x[;t,s,x...]' MMAX [NGRID]   (prints JSON)"""
import sys, os, json, math, time, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SCR = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
FFDIR = SCR + '/wpcpf/code'
PIN = {FFDIR + '/ffloat.py': '37a6b204c87207624576137e11add844', SCR + '/rig/lie5.py': 'bfdaf417eecb003041cd2ade9c357805',
       SCR + '/g0/sources.py': '44b8cb1b30ab00905fc0fb41abec94b1'}


def _md5(fn):
    import hashlib
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


for _f, _m in PIN.items():
    if _md5(_f) != _m:
        raise SystemExit('axfloat: %s md5 %s, pinned %s' % (_f, _md5(_f), _m))
sys.path.insert(0, FFDIR)
import ffloat as FF                                                     # WP-CPF's float (reused, not the enclosure)
import sources as SR
import lie5 as L5

RL = FF.RL                                     # ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24'] (Gamma, real)
ZR = FF.ZR                                     # first letters with K[pi^Z] != 0: ['T', 'K13', 'K14', 'K23', 'K24']
KAB = ['K12', 'K34', 'K13', 'K14', 'K23', 'K24']
ETA = FF.ETA


def rot4(a, b):
    """O(alpha, beta) on (K13, K14, K23, K24)"""
    Ra = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    Rb = np.array([[math.cos(b), -math.sin(b)], [math.sin(b), math.cos(b)]])
    return np.kron(Ra, Rb)


def rotRL(a, b):
    O = np.eye(7); O[3:, 3:] = rot4(a, b); return O


def rotZR(a, b):
    O = np.eye(5); O[1:, 1:] = rot4(a, b); return O


# ------------------------------------------------------------------ the R^V weights (the text's recovery, written here)
def cab(Pt):
    """c^ab_j (3 x 6, ab over KAB) and lambda_M: sum_ab c^ab_j g(K_ab, f_k) = delta_jk, least norm (lem:tl5-hf-recovery)"""
    E, G = Pt.E, Pt.G
    v = np.array([[Pt.Zv[nm] @ G @ E[2 + j] for j in range(3)] for nm in KAB])
    M = v.T @ v
    return np.linalg.solve(M, v.T), float(np.linalg.eigvalsh(M)[0])


def rv_weights(P, nT, c):
    """w[Z, A] (Z over RL, A frame index): p^2 . R^V v = sum_(Z,A) w[Z, A] v_Z(F_A)"""
    w = np.zeros((7, 5))
    w[0, 0] = (P[0, 0] + P[1, 1]) / nT
    w[0, 1] = (P[1, 0] + P[0, 1]) / nT
    for A in range(2, 5):
        w[0, A] = P[A, 0] / nT
    Wj = np.zeros((5, 3))                                   # coefficient of v_ab(F_A) per unit c^ab_j
    for j in range(3):
        Wj[0, j] = P[0, 2 + j]
        Wj[1, j] = P[1, 2 + j] + P[2 + j, 1]
        for A in range(2, 5):
            Wj[A, j] = P[A, 2 + j] - (P[1, 1] if A == 2 + j else 0.0)
    for i, nm in enumerate(KAB):
        w[RL.index(nm)] = Wj @ c[:, i]
    return w


def fdy(Pt, P, p1f, p0f):
    """the 15 x 90 matrix of (D, Y) -> p^2 (R^D D + R^Y Y) + p^1 D + p^0 Y, D in |D|-orthonormal coordinates (C, l) and Y in
    the orthonormal basis EB of S_p (ffloat.Fmat's two products, taken from the covariant form computed once)"""
    D = np.einsum('AB,ABMNCPQ->MNCPQ', P, Pt.RD) + p1f
    Y = np.einsum('AB,ABMNPQ->MNPQ', P, Pt.RY) + p0f
    Fd = np.einsum('kMN,MNCPQ,lPQ->kCl', FF.EB, D, FF.EB)
    Fy = np.einsum('kMN,MNPQ,lPQ->kl', FF.EB, Y, FF.EB)
    return np.concatenate([Fd[:, C] for C in range(5)] + [Fy], 1)


def r0_parts(Pt):
    """||Rcal|| on S_p and ||C_(.1)|| (Psi -> (C_(A1) Psi)_(A != 1)), from the frame Riemann tensor (as ffloat's recovery)"""
    Rf = Pt.Rf
    Ric = np.einsum('CACB,C->AB', Rf, ETA)
    Rc = np.zeros((5, 5, 5, 5))
    for Mi in range(5):
        for Ni in range(5):
            for Ci in range(5):
                for Di in range(5):
                    Rc[Mi, Ni, Ci, Di] += ETA[Ci] * ETA[Di] * Rf[Mi, Ci, Ni, Di]
                Rc[Mi, Ni, Ci, Ni] -= 0.5 * Ric[Mi, Ci] * ETA[Ci]
                Rc[Mi, Ni, Mi, Ci] -= 0.5 * ETA[Ci] * Ric[Ci, Ni]
    Rm = np.einsum('kMN,MNPQ,lPQ->kl', FF.EB, Rc, FF.EB)
    blocks = []
    for A in range(5):
        if A == 1:
            continue
        Cm = np.zeros((5, 5, 5, 5))
        for Mi in range(5):
            for Ni in range(5):
                for Ci in range(5):
                    Cm[Mi, Ni, Ci, Ni] -= ETA[Ci] * Rf[Ci, Mi, A, 1]
                    Cm[Mi, Ni, Mi, Ci] -= ETA[Ci] * Rf[Ci, Ni, A, 1]
        blocks.append(np.einsum('kMN,MNPQ,lPQ->kl', FF.EB, Cm, FF.EB))
    nR = float(np.linalg.svd(Rm, compute_uv=False)[0]); nC = float(np.linalg.svd(np.concatenate(blocks, 0), compute_uv=False)[0])
    return nR, nC


# ------------------------------------------------------------------ the words at a point
def word_data(seed, pt, mmax, qs=(0,)):
    """per level m: arrays over the real words (z in ZR, L_1..L_m in RL), at each lie5 grid phase q in qs:
       P11 (5, 7, .., 7), W (.., 7, 5) and F (.., 15, 90)"""
    N0 = mmax + 3
    Zc = np.load(FF.APP[seed]); ch = SR.Chart(-10.0, -1.1, 0.5, 3.5)
    t, s, x = pt
    Fj, Uu, V, X = SR.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, np.array([t]), np.array([s]), np.array([x]), N0)
    B = L5.Background(Fj, Uu, X, N0)
    flds = FF.fields(B)
    Lh = FF.lhat(B)
    Pts = {q: FF.Point(B, flds, q, 0) for q in qs}
    aux = {}
    for q, Pt in Pts.items():
        c, lam = cab(Pt)
        aux[q] = dict(c=c, lamM=lam, nT=float(Pt.nT), r0=r0_parts(Pt))
    out = {q: {m: dict(P11=np.zeros((5,) + (7,) * m), W=np.zeros((5,) + (7,) * m + (7, 5)),
                        F=np.zeros((5,) + (7,) * m + (15, 90))) for m in range(mmax + 1)} for q in qs}

    def rec(op, idx):
        m = len(idx) - 1
        for q, Pt in Pts.items():
            P, p1f, p0f = Pt.covariant(op)
            o = out[q][m]
            o['P11'][idx] = P[1, 1]
            o['W'][idx] = rv_weights(P, aux[q]['nT'], aux[q]['c'])
            o['F'][idx] = fdy(Pt, P, p1f, p0f)
        if m < mmax:
            for i, L in enumerate(RL):
                rec(FF.ad(op, flds[L]), idx + (i,))
    for i, z in enumerate(ZR):
        rec(FF.ad(Lh, flds[z]), (i,))
    return out, aux


def rotate(arr, m, a, b, zslot=False):
    """the word family at the point rotated by (alpha, beta): every letter slot (and the Z slot if zslot) by O"""
    OZ, OL = rotZR(a, b), rotRL(a, b)
    y = np.tensordot(OZ, arr, axes=(1, 0))
    for k in range(m):
        y = np.moveaxis(np.tensordot(OL, y, axes=(1, k + 1)), 0, k + 1)
    if zslot:
        y = np.moveaxis(np.tensordot(OL, y, axes=(1, m + 1)), 0, m + 1)
    return y


def sig1(F):
    """largest singular value of each matrix of a stack (..., 15, 90)"""
    G = np.einsum('...ij,...kj->...ik', F, F)
    return np.sqrt(np.maximum(np.linalg.eigvalsh(G)[..., -1], 0.0))


def primes(lev, m, a=0.0, b=0.0):
    """M'_m, H'_m, F'_m (and M^aleph for m = 0) of the word family lev[m] rotated by (alpha, beta)"""
    W = rotate(lev[m]['W'], m, a, b, zslot=True)
    P11 = rotate(lev[m]['P11'], m, a, b)
    F = rotate(lev[m]['F'], m, a, b)
    wn = np.sqrt(np.sum(W * W, -1))                                 # |w_(K,Z)|, shape (words.., 7)
    r = dict(Mp=float(np.max(np.sum(wn, -1))), Hp=float(np.max(np.abs(P11))), Fp=float(np.max(sig1(F))))
    if m == 0:
        r['Maleph'] = float(np.max(np.sqrt(np.sum(wn * wn, -1))))
    return r


def family(lev, m):
    """the Euclidean family norms (phase invariant): M_m (full), H_m, F^D_m, F^Y_m, and the joint (D, Y) family norm"""
    W = lev[m]['W'].reshape(-1, 35); F = lev[m]['F'].reshape(-1, 90)
    return dict(M=float(np.linalg.svd(W, compute_uv=False)[0]), H=float(np.sqrt(np.sum(lev[m]['P11'] ** 2))),
                FD=float(np.linalg.svd(F[:, :75], compute_uv=False)[0]), FY=float(np.linalg.svd(F[:, 75:], compute_uv=False)[0]),
                FDY=float(np.linalg.svd(F, compute_uv=False)[0]))


def phase_sup(lev, mmax, ngrid=24, refine=2):
    """max over a (alpha, beta) grid on [0, pi)^2 (the norms have period pi in each) of each prime, then a finer local grid
    around the best point (FLOAT estimate of the supremum over the torus)"""
    res = {}
    for m in range(mmax + 1):
        best = {}
        for ia in range(ngrid):
            for ib in range(ngrid):
                a, b = math.pi * ia / ngrid, math.pi * ib / ngrid
                for k, v in primes(lev, m, a, b).items():
                    if k not in best or v > best[k][0]:
                        best[k] = (v, a, b)
        for k in list(best):
            v, a0, b0 = best[k]; h = math.pi / ngrid
            for _ in range(refine):
                for da in np.linspace(-h, h, 7):
                    for db in np.linspace(-h, h, 7):
                        vv = primes(lev, m, a0 + da, b0 + db)[k]
                        if vv > v:
                            v, a1, b1 = vv, a0 + da, b0 + db
                if v > best[k][0]:
                    best[k] = (v, a1, b1); a0, b0 = a1, b1
                h /= 3.0
        res[m] = {k: dict(sup=v[0], alpha=v[1], beta=v[2]) for k, v in best.items()}
    return res


def couplings(Mp, Fp, Hp, N=4):
    """A^Xi_(jj') by eq:tl5-hfxi-recursion: A_jj' = sum_(m=0)^(j-1) C(j, m+1) (d_(j',j-m) M'_m + d_(j',j-1-m) F'_m
       + H'_m A_(j-1-m, j')), A_00 = 0 (a dict of rows j < N)"""
    A = {(0, 0): 0.0}
    for j in range(1, N):
        for jp in range(0, j + 1):
            s = 0.0
            for m in range(j):
                C = math.comb(j, m + 1)
                t = 0.0
                if jp == j - m:
                    t += Mp[m]
                if jp == j - 1 - m:
                    t += Fp[m]
                if jp <= j - 1 - m:
                    t += Hp[m] * A[(j - 1 - m, jp)]
                s += C * t
            A[(j, jp)] = s
    return A


def point_ax(seed, pt, mmax=2, ngrid=24, check_q=()):
    c0 = time.process_time()
    qs = (0,) + tuple(check_q)
    out, aux = word_data(seed, pt, mmax, qs)
    lev = out[0]
    r = dict(point=list(pt), lamM=aux[0]['lamM'], nT=aux[0]['nT'], nRcal=aux[0]['r0'][0], nC1=aux[0]['r0'][1])
    r['r0'] = (8.0 / 3.0) * r['nRcal'] + math.sqrt(2.0) * r['nC1']
    r['rsharp'] = 2.0 * r['nRcal'] + r['nC1']
    r['phase0'] = {m: primes(lev, m) for m in range(mmax + 1)}
    r['family'] = {m: family(lev, m) for m in range(mmax + 1)}
    r['sup'] = phase_sup(lev, mmax, ngrid)
    # the rotation model against lie5 at grid phases (alpha, beta) = (PH[q // 6], PH[q % 6]), both signs of the action
    chk = {}
    for q in check_q:
        a, b = L5.PH[q // L5.HPH], L5.PH[q % L5.HPH]
        d = {m: primes(out[q], m) for m in range(mmax + 1)}
        rp = {m: primes(lev, m, a, b) for m in range(mmax + 1)}
        rm = {m: primes(lev, m, -a, -b) for m in range(mmax + 1)}
        dev = lambda R: max(abs(R[m][k] / d[m][k] - 1) for m in d for k in d[m] if d[m][k] != 0)
        fam = {m: family(out[q], m) for m in range(mmax + 1)}
        fdev = max(abs(fam[m][k] / r['family'][m][k] - 1) for m in fam for k in fam[m] if fam[m][k] != 0)
        chk[q] = dict(alpha=a, beta=b, direct=d, rel_dev_plus=dev(rp), rel_dev_minus=dev(rm), family_rel_dev=fdev)
    r['check'] = chk
    Mp = [r['sup'][m]['Mp']['sup'] for m in range(mmax + 1)]
    Fp = [r['sup'][m]['Fp']['sup'] for m in range(mmax + 1)]
    Hp = [r['sup'][m]['Hp']['sup'] for m in range(mmax + 1)]
    N = mmax + 2
    r['A_sup'] = {'%d%d' % k: v for k, v in couplings(Mp, Fp, Hp, N).items()}
    Mp0 = [r['phase0'][m]['Mp'] for m in range(mmax + 1)]; Fp0 = [r['phase0'][m]['Fp'] for m in range(mmax + 1)]
    Hp0 = [r['phase0'][m]['Hp'] for m in range(mmax + 1)]
    r['A_phase0'] = {'%d%d' % k: v for k, v in couplings(Mp0, Fp0, Hp0, N).items()}
    # Route A: the phase-invariant bounds from the family norms
    MA = [math.sqrt(7.0) * r['family'][m]['M'] for m in range(mmax + 1)]
    FA = [math.hypot(r['family'][m]['FD'], r['family'][m]['FY']) for m in range(mmax + 1)]
    HA = [r['family'][m]['H'] for m in range(mmax + 1)]
    r['routeA'] = dict(Mp=MA, Fp=FA, Hp=HA, Maleph=r['family'][0]['M'],
                       A={'%d%d' % k: v for k, v in couplings(MA, FA, HA, N).items()})
    r['cpu'] = time.process_time() - c0
    return r


if __name__ == '__main__':
    seed = int(sys.argv[1])
    pts = [tuple(float(v) for v in s.split(',')) for s in sys.argv[2].split(';')]
    mmax = int(sys.argv[3]); ngrid = int(sys.argv[4]) if len(sys.argv) > 4 else 24
    chk = tuple(int(v) for v in sys.argv[5].split(',')) if len(sys.argv) > 5 else ()
    res = [point_ax(seed, p, mmax, ngrid, chk) for p in pts]
    res.append(dict(vmhwm_kB=int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])))
    print(json.dumps(res, default=float))
