"""PORT-B: the evaluator's own float inputs at chart nodes (pw.prog extended), and the evaluator's float forms of the
ported quantities, transcribed from S/comb27/levelM_dz.py (38c26247, read only; line numbers of that file).

nodes(seed, tg, sg, xg) -> dict of float arrays over the tensor grid tg x sg x xg (flattened, 'ij' order): the
approximant's values (g0's appC*_R528_264_40_48.npz through sources.approx_from_cheb and pointx.extra, as pw.prog and the
evaluator do), with kap = 0.01 as a float, as there.
Evaluator forms (float, per node):
  kdir_bisect  levelM_dz 304-313 (SD_KDIR before SK_JNT; min over theta_T of max(kappa_T, kappa_R))
  kdir_joint   levelM_dz 327-331 (SK_JNT = 1: _KJ = max(_lA, k_gamma lam_M^-1))
  kap0         levelM_dz 412
  sh_w2_way3   levelM_dz 369-396 (the third way at a given u, SH_ROT path: min over SH_THS of max(E1, EB) / max(E1, E0))
  ways12       levelM_dz 1407-1415 (U_A0 and U_B0: FW_ (way 1), W2f_, W2h_ (way 2))"""
import os, sys, math
import numpy as np

KAP = 0.01
SH_THS = [0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995]
HERE = os.path.dirname(os.path.abspath(__file__))


def nodes(seed, tg, sg, xg):
    for d in ('g0', 'g0c'):
        p = os.path.join(HERE, '..', d)
        if p not in sys.path: sys.path.insert(0, p)
    import sources as S0, pointx as PX
    APP = {1: os.path.join(HERE, '..', 'g0', 'appC_R528_264_40_48.npz'), 2: os.path.join(HERE, '..', 'g0', 'appC2_R528_264_40_48.npz')}[seed]
    Z = np.load(APP); ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    F, U3, V3, X3 = S0.approx_from_cheb({k: Z[k] for k in Z.files}, ch, np.asarray(tg), np.asarray(sg), np.asarray(xg), 2)
    ex = PX.extra(F, U3, V3, X3)
    O2 = np.exp(2 * F['W'].val).ravel(); O = np.sqrt(O2); c = ((1 - U3 ** -2) / 2).ravel(); nX = 2 * np.sqrt(c) * O
    R = ex['R']; x = ex['x']; Pp, Qq = ex['P'], ex['Q']; e2z = ex['e2z']; bb = ex['b']; ss = ex['s']
    lamM = R ** 2 * np.minimum.reduce([np.exp(-2 * (Pp + Qq)), np.exp(2 * Pp), np.exp(2 * Qq)])
    out = dict(O2=O2, O=O, c=c, nX=nX, R=R, x=x, P=Pp, Q=Qq, e2z=e2z, b=bb, s=ss, lamM=lamM,
               u=U3.ravel(), v=V3.ravel())
    for k in ('DT', 'divT', 'frakd', 'C0', 'Ddv', 'Ddu', 'omop'):
        out[k] = np.asarray(ex[k]).ravel()
    # levelM_dz 281-301 (geometry)
    du2 = 2 * O2 / c + bb ** 2 * e2z; dv = np.sqrt(2 * c) * O
    out['dgam_prog'] = dv + KAP * np.sqrt(du2)
    out['SD_KG'] = 1 + KAP / c + KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)
    out['SD_G1'] = O * (c + KAP) / np.sqrt(c)
    out['SD_GL2'] = KAP ** 2 * bb ** 2 * e2z
    out['SD_KE1'] = (1 / c + 1 / KAP) / (4 * O2)
    out['SD_KPAR'] = 1 / ((c + KAP) * O2)
    out['SD_TRM'] = R ** -2 * (np.exp(2 * (Pp + Qq)) + np.exp(-2 * Pp) + np.exp(-2 * Qq))
    out['SD_IT2'] = 1 / nX ** 2; out['SD_IL'] = 1 / lamM
    out['Kmax2'] = (R * np.maximum.reduce([np.exp(-(Pp + Qq)), np.exp(Pp), np.exp(Qq)])) ** 2
    return out


def kdir_bisect(q):
    """levelM_dz 304-313 (SD_KD off): SD_KDIR"""
    A0 = q['SD_IT2'] * q['SD_KG']; a = q['SD_IT2'] * (1 + KAP / q['c']); B0 = q['SD_IL'] * q['SD_KG']
    b = q['SD_IL'] * q['SD_GL2'] * q['SD_KE1'] + q['SD_TRM'] * q['SD_G1'] ** 2 * q['SD_KPAR']
    lo = np.zeros_like(A0); hi = np.ones_like(A0)
    for _ in range(80):
        m = 0.5 * (lo + hi); up = (A0 + a / m) > (B0 + b / (1 - m)); lo = np.where(up, m, lo); hi = np.where(up, hi, m)
    m = 0.5 * (lo + hi)
    return np.maximum(A0 + a / m, B0 + b / (1 - m))


def kdir_joint(q, sign=-1.0):
    """levelM_dz 327-331 with SK_JNT = '1': _KJ.  sign = -1 is the evaluator (1 - kap/c); +1 is a wrong variant (negative
    control only)"""
    kt = 1 + KAP / q['c']; mx = q['R'] ** -2 * np.exp(2 * (q['P'] + q['Q']))
    klp = q['SD_KE1'] * q['SD_GL2'] * mx + kt * q['SD_TRM']
    a11 = q['SD_IT2'] * q['SD_KG']; a12 = q['SD_IT2'] * (1 + sign * KAP / q['c']); a22 = q['SD_IT2'] * kt + klp
    lA = (a11 + a22) / 2 + np.sqrt((a11 - a22) ** 2 / 4 + a12 ** 2)
    return np.maximum(lA, q['SD_KG'] * q['SD_IL'])


def kap0(q):
    """levelM_dz 412 (G0C = sqrt5 + 1/4, line 37)"""
    G0C = math.sqrt(5) + 0.25
    return (math.sqrt(5) + 0.5) * q['nX'] * G0C ** 2 + q['DT'] + 0.5 * np.abs(q['divT']) + (math.sqrt(5) + 0.5) * q['frakd'] * q['nX']


def sh_lamtop(q, b_, l_):
    """levelM_dz 355-358"""
    T_ = b_ * q['SD_KG'] + l_ * q['SD_KPAR']; D_ = b_ * l_ * (1 + KAP / q['c']) * q['SD_KPAR']
    return T_ / 2 + np.sqrt(np.maximum(T_ * T_ / 4 - D_, 0.0))


def way3(q, u, Dd, XSv, mu, t, DD2, ths=SH_THS, L=0.0):
    """levelM_dz 369-405 (SH_ROT, not SH_JNT, SK_THC off), the minimum over theta only (SH_KEEP applied by the caller):
    returns (way3_f, way3_h) at the weight u; al = u + 4 Dd + L, be = 1/u (U_A0 and U_B0, levelM_dz 1407-1408);
    DD2 stands where the evaluator has 6 DZ1^2 SH_DDF (the text: d_K^2); XSv = k_0^j (P20K0 = 1)"""
    a_ = u + 4 * Dd + L; b_ = 1.0 / u
    LAM = q['Kmax2']; KL = q['SD_KPAR']; KT = 1 + q['c'] / KAP; DT2 = 4 * q['DT'] ** 2
    bf = bh = None
    for th in ths:
        lr = mu * a_ * LAM / th; z0 = mu * a_ * DD2 * 4 / (1 - th) * XSv
        E1 = np.maximum(sh_lamtop(q, b_, lr), z0)
        EB = mu * a_ * np.maximum(np.maximum(LAM * KL, KT) / th, (4 * DD2 + DT2) / (1 - th) * XSv)
        E0 = np.maximum(sh_lamtop(q, t * b_, lr), t * a_ * XSv + z0)
        mf = np.maximum(E1, EB); mh = np.maximum(E1, E0)
        bf = mf if bf is None else np.minimum(bf, mf); bh = mh if bh is None else np.minimum(bh, mh)
    return bf, bh


def ways12(q, u, Dd, XSv, k2p, kmv, mz, t, L=0.0):
    """levelM_dz 1407-1415 with U_A0, U_B0 (kk1 = SD_KG, SD_K1 = 1): (way1, way2_f, way2_h); mz = mu frak z^2"""
    a_ = u + 4 * Dd + L; b_ = 1.0 / u
    FW = np.maximum(a_ * XSv, b_ * q['SD_KG'])
    W2f = np.maximum(b_ * q['SD_KG'] + 6 * mz * k2p * a_, 7 * mz * kmv * a_)
    W2h = np.maximum(b_ * q['SD_KG'] + 6 * mz * k2p * a_, 6 * mz * kmv * a_ + t * FW)
    return FW, W2f, W2h


def cell_nodes(bx, n=3):
    """the n x n x n tensor nodes of a cell (t, sigma, x), snapped to the chart's dyadics as cells.snap does"""
    import cells as CL
    return [CL.snap(np.linspace(bx[a, 0], bx[a, 1], n)) for a in range(3)]


# ------------------------------------------------------------------ the evaluator's own grid (levelM_dz 13, 74)
NT, NS, NX = 48, 37, 15


def egrid():
    """the evaluator's grid: tg, sg Chebyshev-Lobatto (evalapp.nodes), xg Gauss (evalapp.gauss), as levelM_dz line 74"""
    nodes_ = lambda n: np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
    gauss_ = lambda n: np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
    return nodes_(NT), nodes_(NS), gauss_(NX)


def cell_grid(bx, tg, sg, xg):
    """for each cell (n, 3, 2) the flat indices ('ij' order over tg x sg x xg) of the grid nodes it contains (closed box)"""
    out = []
    ax = (tg, sg, xg)
    for b in bx:
        r = []
        for a in range(3):
            v = ax[a]
            r.append(np.nonzero((v >= b[a, 0]) & (v <= b[a, 1]))[0])
        if any(len(z) == 0 for z in r):
            out.append(np.zeros(0, int)); continue
        I, J, K = np.meshgrid(*r, indexing='ij')
        out.append(((I * len(sg) + J) * len(xg) + K).ravel())
    return out
