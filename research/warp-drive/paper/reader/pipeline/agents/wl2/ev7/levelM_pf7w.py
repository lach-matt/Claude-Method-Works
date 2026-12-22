"""G0k: P-GRD8 (absorption with x = s_1^v sup k_3) on the G0j head. G0j: P-GRD7 (C_1^x) on the G0i head. G0i: P-GRD6 (rho coefficient times 8 s_1^v) on the G0h head. G0h: P-GRD5 (fifth sharpening, levels 4 and 6) on the G0g head. G0g: P-GRD4 (fourth sharpening, level 4) on the G0f head. G0f: P-GRD3 (third sharpening) on top of G0e/G0d heads. G0d: the sharpened closing of thm:tl5-hfg / thm:tl5-hf4g (proofs/P-GRD.md) at level N; derived from G0c levelN.py. Original doc: the closing of thm:tl5-hf (proofs/P-HF.md) at level N, evaluated in floating point on G0/G0b's provisional
approximants (computed), with the couplings bounded from G0b's careful per-letter data and the growth model of
growthmodel.py (estimates, labelled in the report).  usage: levelN.py SEED NLIST USTARS MUS [scale]"""
import sys, os, json, time, math, numpy as np
SK_NOCL = os.environ.get('SK_NOCL', '0') == '1'   # SCOPE-K P11: drop the closing (diagnostic)
SK_NOSM = os.environ.get('SK_NOSM', '0') == '1'   # SCOPE-K P12: drop the S_M family (diagnostic)
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c'); sys.path.insert(0, '../g0d'); sys.path.insert(0, '../g0e'); sys.path.insert(0, '../g0f'); sys.path.insert(0, '../g0g'); sys.path.insert(0, '../g0h'); sys.path.insert(0, '../g0i'); sys.path.insert(0, '../g0j'); sys.path.insert(0, '../g0k')
import sources as S, lemmaF as LF, evalapp as EA, drive0 as D0, final as FN
import pointx as PX, growthmodel as GM, gconst, glob, cg as CG, cg2 as C2

SEED = int(sys.argv[1]); NLIST = [int(a) for a in sys.argv[2].split(',')]
USTARS = [float(a) for a in sys.argv[3].split(',')]; MUS = [float(a) for a in sys.argv[4].split(',')]
SCALE = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
MULT1 = len(sys.argv) > 6 and sys.argv[6] == 'm1'     # G0b's same-level count (one term per word) for the attribution
_sl = os.environ.get('SL_DG', ''); SL_DG = tuple(float(v_) for v_ in _sl.split(',')) if _sl else None   # SCOPE-L P13
SL_AAS = float(os.environ.get('SL_AAS', '1')); SL_AAC = float(os.environ.get('SL_AAC', '1')); SL_SCH = int(os.environ.get('SL_SCH', '0'))
SL_K1L2 = os.environ.get('SL_K1L2', '0') == '1'; SL_KRS = float(os.environ.get('SL_KRS', '1')); SL_NWF = os.environ.get('SL_NWF', '0') == '1'
P27_S4 = os.environ.get('P27_S4', '0') == '1'; P27_S2 = os.environ.get('P27_S2', '0') == '1'; P27_ON = P27_S4 or P27_S2; P27STAT = {}   # P-GRD27
SLSB = {}
TAG = 's%d' % SEED
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
NT, NS, NX = 48, 37, 15
THETA = 0.01                  # vartheta of def:tl5-hf-constants (rates enter with (1 - theta)^-1)
KAP = float(os.environ.get('G0H_KAP', '0.01'))   # kappa = kappa' (tilt); fixed by def:tl5-wg-domains; priced only as a formula-level estimate
DZ1 = {1: 2.19, 2: 1.78}[SEED]  # max_Z |D Z| (G0b gradZ.py, record)
# ---- DZ-FIX (dzfix/dzpatch.py): the inputs that are not bounds made valid, by switch (DZ_PATCH; empty = as before) ----
DZ_PATCH = set(a_ for a_ in os.environ.get('DZ_PATCH', '').split(',') if a_)
assert DZ_PATCH <= {'dz1', 'dz1pt', 'dz1grid', 'zt', 'ztpt', 'ztgrid', 'dz2', 'dz2max', 'zfr', 'zfrmax'}, DZ_PATCH
assert all(len(DZ_PATCH & g_) <= 1 for g_ in ({'dz1', 'dz1pt', 'dz1grid'}, {'zt', 'ztpt', 'ztgrid'}, {'dz2', 'dz2max'}, {'zfr', 'zfrmax'})), DZ_PATCH
DZ1_REC = DZ1
DZ1_PRV = {(1, 'A'): 2.13993383686261, (2, 'A'): 1.9582448999488973, (1, 'S'): 2.516179038081249, (2, 'S'): 2.1794841225226826}  # PROVED U
ZT_PRV = {(1, 'A'): 0.3252310331511883, (2, 'A'): 0.19211815934722232, (1, 'S'): 1.3278979831576658, (2, 'S'): 0.9245150431171034}  # PROVED U
DZ_D1 = bool(DZ_PATCH & {'dz1', 'dz1pt', 'dz1grid'}); DZ_PTZ = bool(DZ_PATCH & {'dz1pt', 'ztpt'})
DZ_PT = bool(DZ_PATCH & {'dz2', 'dz2max', 'zfr', 'zfrmax', 'dz1pt', 'dz1grid', 'ztpt', 'ztgrid'})
DZ_ENCL = os.environ.get('DZ_ENCL', os.path.join('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/comb27', 'encl_s%d.npz' % SEED))
CS3SQ = 1.0 / 12              # C_(S^3)^2 = sum (n+1)^2/(2 pi^2 (n+1)^4) = 1/12 exactly
G0C = math.sqrt(5) + 0.25     # frak g_0
P2, P3 = 2353.0, 11773.0
SQ = math.sqrt
FBELL = [1, 1, 3, 13, 75, 541, 4683, 47293, 545835, 7087261, 102247563]
RTS = np.exp(np.linspace(np.log(1e-4), np.log(1e4), 21))

def frakc(n, Lam, Lk=None):
    """c_n of eq:tl5-hf-cn, vectorised in Lam.  With Lk (list of order-resolved bounds Lam_k), the graded variant (a
    lever, not P-HF): a factor carrying k letters is bounded by Lam_(k-1) (one coefficient), Lam_(k-1) Lam_0 (two),
    (Lam_(k-1) + 1)(Lam_0 + 1)^(k-1) (the expansion of g^-1), and the curvature term by Lam_n."""
    L = np.asarray(Lam, float)
    if Lk is None:
        b1 = lambda k: 1 + (2 ** (k + 1) - 2) * L
        b2 = lambda k: 1 + (7 / 3) * (4 ** k - 1) * L ** 2
        bg = lambda k: G0C if k == 0 else FBELL[k] * G0C ** (k + 1) * (L + 1) ** k
        bH = lambda k: 1.0 if k == 0 else (2 * k + 1) * FBELL[k] * G0C ** (k + 1) * (L + 1) ** k
    else:
        L = Lk[n]
        b1 = lambda k: 1 + (2 ** (k + 1) - 2) * (Lk[k - 1] if k else 0)
        b2 = lambda k: 1 + (7 / 3) * (4 ** k - 1) * ((Lk[k - 1] * Lk[0]) if k else 0)
        bg = lambda k: G0C if k == 0 else FBELL[k] * G0C ** (k + 1) * (Lk[k - 1] + 1) * (Lk[0] + 1) ** (k - 1)
        bH = lambda k: 1.0 if k == 0 else (2 * k + 1) * FBELL[k] * G0C ** (k + 1) * (Lk[k - 1] + 1) * (Lk[0] + 1) ** (k - 1)
    out = b2(n) - 1
    for k in range(1, n + 1):
        out = out + math.comb(n, k) * bH(k) * b2(n - k)
    out = out + 5 * L * sum(math.comb(n, k) * 2 ** (n - k) * bH(k) for k in range(n + 1))
    acc = 0.0
    for k1 in range(n + 1):
        for k2 in range(n + 1 - k1):
            for k3 in range(n + 1 - k1 - k2):
                k4 = n - k1 - k2 - k3
                mult = math.factorial(n) / (math.factorial(k1) * math.factorial(k2) * math.factorial(k3) * math.factorial(k4))
                acc = acc + mult * bg(k1) * bg(k2) * b1(k3) * b1(k4)
    return out + 16 * acc

t0 = time.time()
Z = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
tg, sg, xg = EA.nodes(NT), EA.nodes(NS), EA.gauss(NX)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg, sg, xg, 3)
geo_all = LF.pointwise(F, U, V, X, N=2, full=True)
ex_all = PX.extra(F, U, V, X)
DZ_MAP = {}
if DZ_PT:                                                     # DZ-FIX: thin-box enclosures at the grid points (encl.py)
    _E = np.load(DZ_ENCL)
    assert U.shape == (NT, NS, NX) and int(_E['done']) == U.size == len(_E['P']), (U.shape, int(_E['done']))
    _P = np.array([[t_, s_, x_] for t_ in tg for s_ in sg for x_ in xg])
    assert np.all(_E['boxes'][:, :, 0] <= _P) and np.all(_P <= _E['boxes'][:, :, 1]), 'grid point outside its box'
    _Km2 = (ex_all['R'] * np.maximum.reduce([np.exp(-(ex_all['P'] + ex_all['Q'])), np.exp(ex_all['P']), np.exp(ex_all['Q'])])) ** 2
    for nm_, v_, k_ in (('nT', geo_all['nX'], 'nT'), ('DT', ex_all['DT'], 'DT'), ('K2max', _Km2, 'K2max')):
        v_ = np.ravel(v_); up_, lo_ = _E[k_ + '_up'], _E[k_ + '_lo']
        DZ_MAP[nm_] = dict(n=int(v_.size), in_up=float(np.mean(v_ <= up_ * (1 + 1e-9))), in_lo=float(np.mean(v_ >= lo_ * (1 - 1e-9))),
                           rel_dev_up_max=float(np.max(v_ / up_ - 1)))
    print('[DZ] mapping check %s' % DZ_MAP, flush=True)
    # K2max is diagnostic only: the program's Kmax^2 is S-RIG's lambda-bar_M (max over the whole rotation orbit), tier2g's
    # K2max the max over the six rotations K12, K34 only; the mapping is carried by |T| and |D T| (both directions)
    assert all(DZ_MAP[k_]['in_up'] == 1.0 and DZ_MAP[k_]['in_lo'] == 1.0 for k_ in ('nT', 'DT')), DZ_MAP
    assert np.all(np.isfinite(_E['DDZmax_up'])) and np.all(np.isfinite(_E['zfr_up']))
    assert np.all(np.isfinite(_E['DZmax_up'])) and np.all(np.isfinite(_E['DT_up']))
    ex_all['DZ2P'] = np.array(_E['DDZmax_up'], float).reshape(U.shape); ex_all['ZFRP'] = np.array(_E['zfr_up'], float).reshape(U.shape)
    ex_all['DZ2L'] = np.array(_E['DDZmax_lo'], float).reshape(U.shape); ex_all['DZMP'] = np.array(_E['DZmax_up'], float).reshape(U.shape)
    ex_all['DTP'] = np.array(_E['DT_up'], float).reshape(U.shape)
    for k_ in ('mayA', 'sureA', 'mayS', 'sureS'): ex_all['F_' + k_] = np.array(_E[k_], float).reshape(U.shape)
    if os.environ.get('DZ_EXIT') == '1': sys.exit(0)                    # mapping check only
cdb_all = dict(np.load('../g0/cdb_%s.npz' % TAG))
for k_, v_ in np.load('../g0c/exactm_%s.npz' % TAG).items():
    cdb_all['ex_' + k_] = v_       # exact per-letter same-level norms (exactm.py)
Fs = S.seed(U, V, X, 2)
SMAX = max(NLIST) + 3
GQ, GX, _ = GM.to_fine('../g0c/growth_%s.npz' % TAG, tg, sg, xg, SMAX, SCALE)
def _res2_load(_spec):                                     # PREFLIGHT (b): copied from pres2/levelS.py _res2_load
    _gp, _gg = _spec.split('|'); _G = np.load(_gg); _gt, _gs = _G['tg'], _G['sg']
    _Gq = None; _Gm = None; _Uu = np.full((len(_gt), len(_gs)), np.nan)
    for _fn in sorted(glob.glob(_gp)):
        _Z = np.load(_fn); _it, _js = int(_Z['it']), _Z['js']; _mus = list(_Z['mus'])
        if _Gq is None: _Gq = np.full((len(_mus), _Z['Gq'].shape[1], len(_gt), len(_gs)), np.nan); _Gm = np.full((len(_mus), _Z['Gmax'].shape[1], len(_gt), len(_gs)), np.nan)
        _Gq[:, :, _it, _js] = _Z['Gq'] / (_Z['ric'][None, None, :] / 2 * 7 ** (np.arange(_Z['Gq'].shape[1])[None, :, None] / 2)); _Gm[:, :, _it, _js] = _Z['Gmax']; _Uu[_it, _js] = _Z['U']
    assert not np.isnan(_Gq).any(), 'gres lattice incomplete'
    from scipy.interpolate import RegularGridInterpolator as _RGI
    _P2 = np.stack(np.meshgrid(np.clip(tg, _gt.min(), _gt.max()), np.clip(sg, _gs.min(), _gs.max()), indexing='ij'), -1).reshape(-1, 2)
    RIG_GRESD = dict(mus=_mus, Gq={}, Gm1=_Gm[_mus.index(1.0), :4].max(axis=0), Uu=_Uu)
    for _im, _mu in enumerate(_mus):
        RIG_GRESD['Gq'][_mu] = [np.repeat(np.exp(_RGI((_gt, _gs), np.log(_Gq[_im, _j]))(_P2)).reshape(len(tg), len(sg))[:, :, None], len(xg), axis=2).ravel() for _j in range(_Gq.shape[1])]
    return RIG_GRESD
PF_GRESD = _res2_load(os.environ['PF_GRES']) if os.environ.get('PF_GRES') else None
if PF_GRESD is not None:
    print('[pflt] residual conversion from %s: G_j at mu %s' % (os.environ['PF_GRES'], PF_GRESD['mus']), flush=True)
PF_K3T = json.load(open(os.environ['PF_K3T']))['table'] if os.environ.get('PF_K3T') else None   # PREFLIGHT (a): L(theta, s_b)
PF_K3FAC = float(os.environ.get('PF_K3FAC', '1'))
PF_HCAP = os.environ.get('PF_HCAP', '0') == '1'                                                  # PREFLIGHT (c): s1 <= HMAX
PF_REC = {}
print('[%s] geometry, extras, growth %.0f s' % (TAG, time.time() - t0), flush=True)
u = U[:, 0, 0]; v = V[0, :, 0]
pars = json.load(open('../g0/final3_%s.json' % TAG))

def merge4(B5):
    """G0's 5-block bulk (+, -, 2, c, 0) -> P-HF's 4 blocks (+, -, par, 0): exact block norms given the sub-blocks"""
    n = B5.shape[0]; B = np.zeros((n, 4, 4))
    B[:, 0, 0] = B5[:, 0, 0]; B[:, 1, 1] = B5[:, 1, 1]; B[:, 3, 3] = B5[:, 4, 4]
    B[:, 2, 2] = np.maximum(B5[:, 2, 2], B5[:, 3, 3])
    B[:, 0, 1] = B5[:, 0, 1]
    B[:, 0, 2] = np.hypot(B5[:, 0, 2], B5[:, 0, 3]); B[:, 1, 2] = np.hypot(B5[:, 1, 2], B5[:, 1, 3])
    B[:, 0, 3] = B5[:, 0, 4]; B[:, 1, 3] = B5[:, 1, 4]; B[:, 2, 3] = np.hypot(B5[:, 2, 4], B5[:, 3, 4])
    return np.triu(B) + np.triu(B, 1).transpose(0, 2, 1)

COUPL_AL = [None]
def couplings(N, q, ex, geo, GQr, GXr):
    """DP over levels (deduced from eq:tl5-hf-system and lem:tl5-hf-recovery; estimates per order from the growth model).
    Returns C[j][j'] (npts, 4) per component (+, -, par, 0), qq[j][j'], a (sum of norms) per level, b, bl."""
    O2, c, nX = geo['O2'], geo['c'], geo['nX']
    Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
    RC = (SQ(3) + 8 / 3) * Krec
    r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
    Kmax = ex['R'] * np.maximum.reduce([np.exp(-(ex['P'] + ex['Q'])), np.exp(ex['P']), np.exp(ex['Q'])])
    DZ2 = ex['HS'] * np.maximum(nX, Kmax)                     # estimate: D^2 Z = Riem(Z, .) for a Killing field
    if 'dz2' in DZ_PATCH: DZ2 = ex['DZ2P']                    # DZ-FIX: PROVED upper bound at the point
    elif 'dz2max' in DZ_PATCH: DZ2 = np.maximum(ex['DZ2P'], DZ2)
    lam0 = q['pitot']; xp0 = np.maximum(q['pi_T'], q['pi_E'])
    rm = q['ex_mfull'] / np.maximum(q['cs'], 1e-30)          # exact per-letter norm against G0b's column bound
    csup0 = np.maximum(q['cs_T'], q['cs_E']) * rm
    mvec = np.stack([q['ex_mp'], q['ex_mm'], q['ex_mpar'], 0 * q['ex_mp']], -1)   # exact per-component (P-HF's frak C_jj)
    per = []
    for s in range(N):
        g, gx = GQr[s], GXr[s]
        Lq = lam0 * g; Lx = xp0 * gx
        d = dict(cs=q['cs'] * g, mv=mvec * g[:, None], P1=q['P1'] * g, P0=q['P0'] * g, P2=Lq * RC * SQ(7) * 3 * DZ1,
                 P3=Lq * (RC * SQ(7) * 2 * DZ2 + r0), Q11=q['ex_pi11'] * g,
                 cs_x=csup0 * gx, P1_x=np.maximum(q['P1_T'], q['P1_E']) * gx, P0_x=np.maximum(q['P0_T'], q['P0_E']) * gx,
                 P2_x=Lx * RC * SQ(7) * 3 * DZ1, P3_x=Lx * (RC * SQ(7) * 2 * DZ2 + r0), X11=q['ex_pi11'] * gx)
        per.append(d)
    npts = len(O2); z4 = np.zeros((npts, 4))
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
    if SL_AAS != 1.0:                                                     # SCOPE-L P14
        a = [SL_AAS * a_ for a_ in a]; al = [[SL_AAS * x_ for x_ in r_] for r_ in al]
    COUPL_AL[0] = al
    return C, qq, a, b, bl

def bulkN(N, B4, C, mu, geo, cross=True):
    O2, c = geo['O2'], geo['c']
    npts = len(O2); M = np.zeros((npts, 4 * (N + 1), 4 * (N + 1)))
    for j in range(N + 1):
        M[:, 4 * j:4 * j + 4, 4 * j:4 * j + 4] = B4
    pre = np.sqrt(c) * O2 ** 1.5
    O = np.zeros_like(M)
    for j in range(1, N + 1):
        for jj in range(j + 1):
            if jj < j and not cross:
                continue
            for sg_ in (0, 1):
                O[:, 4 * j + sg_, 4 * jj:4 * jj + 4] += (pre * mu ** ((j - jj) / 2))[:, None] * C[j][jj]
    return (M + O + O.transpose(0, 2, 1)) / (1 - THETA)

def lp_level(Bn, Eo4, Ei4, N, shape, uu, vv):
    EoN = np.tile(Eo4, (1, N + 1)); EiN = np.tile(Ei4, (1, N + 1))
    ar = LF.ray_rates(Bn, EoN, EiN, RTS).reshape((len(RTS),) + shape).max(axis=3)
    return LF.lp_rates(ar, RTS, uu, vv)

def logtrap(ly, x):
    m = ly.max(); return m + math.log(np.trapezoid(np.exp(ly - m), x))

def logadd(a, b):
    m = max(a, b); return m + math.log(math.exp(a - m) + math.exp(b - m))

PF_TAU = set(a_ for a_ in os.environ.get('PF_TAU', '').split(',') if a_)     # PREFLIGHT (item 5): step, tau, opt, strip
assert PF_TAU <= {'step', 'tau', 'opt', 'strip', 'corner', 'tauw'}, PF_TAU
_WL2_Z = {}
def wl2_rates(t1, t2, uu, vv):
    """W-L2: the PL rates of WPE's npz (pairs, nu, nv, tao_k, tai_k: the rates that enter phi, after the division by (1 - t))
    for the pair (t1, t2), on the evaluator's own node grids (asserted equal, so Phi_o, Phi_i below are the same trapezoid
    sums as for the evaluator's rates; nu[0] = -10 and nv[0] = 1/2, so WPE's start offsets vanish). pf7c's phi is then
    formed and used as for its own rates (u-form at the nodes; the text's tau-form through PF_TAU tauw)."""
    if 'Z' not in _WL2_Z:
        _WL2_Z['Z'] = dict(np.load(os.environ['WPE_PHI']))
    Z_ = _WL2_Z['Z']; P_ = Z_['pairs']
    k_ = int(np.argmin(np.abs(P_[:, 0] - t1) + np.abs(P_[:, 1] - t2)))
    assert abs(P_[k_, 0] - t1) < 1e-12 and abs(P_[k_, 1] - t2) < 1e-12, (t1, t2, P_)
    assert np.array_equal(np.asarray(Z_['nu'], float), np.asarray(uu, float)), 'WPE_PHI: u grid differs'
    assert np.array_equal(np.asarray(Z_['nv'], float), np.asarray(vv, float)), 'WPE_PHI: v grid differs'
    return np.asarray(Z_['tao_%d' % k_], float), np.asarray(Z_['tai_%d' % k_], float)
PF_W = {}                                                                        # R-PREFLIGHT: (Phi_o, Phi_i, a_o, a_i) of the pair
PF_SLABM = int(os.environ.get('PF_SLABM', '4'))
PF_CELLF = float(os.environ.get('PF_CELLF', '1'))    # PREFLIGHT (item 7): a per-cell over-estimate of every face integral and of W
PF_TSTAT = {}

def pf_edges(x, m):
    """each cell of the nodes x split into m slabs: the slab edges"""
    e_ = [x[0]]
    for i_ in range(len(x) - 1):
        for k_ in range(1, m + 1):
            e_.append(x[i_] + (x[i_ + 1] - x[i_]) * k_ / m)
    return np.array(e_)

def pf_interp(xs, G, T):
    """G (..., n) at increasing nodes xs, piecewise linear, at points T inside [xs[0], xs[-1]]"""
    i_ = np.clip(np.searchsorted(xs, T, side='right'), 1, len(xs) - 1)
    w_ = np.clip((T - xs[i_ - 1]) / (xs[i_] - xs[i_ - 1]), 0.0, 1.0)
    return G[..., i_ - 1] * (1 - w_) + G[..., i_] * w_

def pf_ext(xs, G, x_end):
    """G (..., n) extended linearly past xs[-1] to x_end (an estimate, not a value at a node)"""
    if x_end <= xs[-1] + 1e-12:
        return xs, G
    sl_ = (G[..., -1] - G[..., -2]) / (xs[-1] - xs[-2])
    return np.append(xs, x_end), np.concatenate([G, (G[..., -1] + sl_ * (x_end - xs[-1]))[..., None]], axis=-1)

def pf_logsum(M, w):
    """log sum_k w_k exp(M_k)"""
    m_ = float(np.max(M)); return m_ + math.log(float(np.sum(w * np.exp(M - m_))))

def pf_windowmax(xs, G, edges, d):
    """per slab [e_k, e_(k+1)]: max of G (..., n), piecewise linear on xs, over [e_k - d, e_(k+1)] within the nodes"""
    lo_ = np.maximum(edges[:-1] - d, xs[0]); hi_ = np.minimum(edges[1:], xs[-1])
    T_ = np.unique(np.concatenate([xs, lo_, hi_]))
    E_ = pf_interp(xs, np.maximum(G, -700.0), T_)
    il_ = np.searchsorted(T_, lo_ - 1e-13); ih_ = np.searchsorted(T_, hi_ + 1e-13, side='right')
    return np.stack([E_[..., il_[k_]:ih_[k_]].max(axis=-1) for k_ in range(len(lo_))], axis=-1)

def pf_taumax(xs, A, shifts, xmax, edges):
    """A (ncol, n): log values along x per column c, whose points lie at tau = x + shifts[c], x in [xs[0], xmax[c]];
    per slab [e_k, e_(k+1)] of tau: max over the columns of A_c (piecewise linear) on the part of the slab they reach"""
    T_ = [edges]
    for c_ in range(A.shape[0]):
        if xmax[c_] >= xs[0]:
            T_.append(xs[xs <= xmax[c_]] + shifts[c_]); T_.append(np.array([xmax[c_] + shifts[c_]]))
    T_ = np.unique(np.concatenate(T_))
    E_ = np.full(len(T_), -np.inf)
    for c_ in range(A.shape[0]):
        if xmax[c_] < xs[0]:
            continue
        x_ = T_ - shifts[c_]; ok_ = (x_ >= xs[0] - 1e-12) & (x_ <= xmax[c_] + 1e-12)
        if ok_.any():
            E_[ok_] = np.maximum(E_[ok_], pf_interp(xs, np.maximum(A[c_], -700.0), np.clip(x_[ok_], xs[0], xs[-1])))
    il_ = np.searchsorted(T_, edges[:-1] - 1e-13); ih_ = np.searchsorted(T_, edges[1:] + 1e-13, side='right')
    return np.array([E_[il_[k_]:ih_[k_]].max() for k_ in range(len(edges) - 1)])

def cummax_v(a3):
    """a3 (nu, nv, nx): sup over the past part of the outgoing face (v' <= v, all x) at each (u, v)"""
    return np.maximum.accumulate(a3.max(axis=2), axis=1)


# rates cache from G0c (same bulk matrix, same LP): (N, u*, mu) -> (a_o, a_i)

class W7:
    """hypothetical (P-GRD3 item 3 (i)): each letter on a slot of the Leibniz sums other than the free (energy) factors
    keeps sqrt(7); the word count 7^(j'/2) is then dropped from g_J (a model, deduced)"""
    def __init__(self, B): self.B = B
    def lm(self, k): return 7 ** (k / 2) * self.B.lm(k)
    def lh(self, k): return 7 ** (k / 2) * self.B.lh(k)
    def b1(self, k): return 7 ** (k / 2) * self.B.b1(k)
    def b2(self, k): return 7 ** (k / 2) * self.B.b2(k)
    def bg(self, k): return 7 ** (k / 2) * self.B.bg(k)
    def R(self, k): return 7 ** (k / 2) * self.B.R(k)

def _w7(f):
    return lambda k: 7 ** (k / 2) * f(k)
def c2pt(n, B):
    """item 3 (i) model: sqrt(7) per letter on every factor but the energy factor; the energy factor is a None slot
    (Psi in the energies) and, in the term quadratic in D-hat h, one of the two beta_1 slots (a model, deduced)"""
    w = _w7
    return (S_(n, 4, [w(B.lm), None, w(B.lm), w(B.b2)]) - 1 + 5 * S_(n, 5, [w(B.lm), None, w(B.lm), w(B.R), None])
            + 16 * S_(n, 4, [w(B.lh), w(B.lh), B.b1, w(B.b1)]))
def c3pt(n, B):
    w = _w7; bgl = lambda k: B.bg(k) + B.lh(k)
    return (S_(n, 6, [w(B.bg), None, w(B.lm), None, w(B.lm), w(B.b2)]) - G0C + 5 * S_(n, 7, [w(B.bg), None, w(B.lm), None, w(B.lm), w(B.R), None])
            + 16 * S_(n, 6, [w(B.bg), None, w(B.lm), w(bgl), B.b1, w(B.b1)]))
from cg import S as S_

SBLIST = [0.125, 1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12]
DIAG = os.environ.get('G0D_DIAG') == '1'
RC = {}
for fn in glob.glob('../g0c/levelN_s%d_*.json' % SEED) + []:
    if '_cs' in fn or '_m1' in fn or 'sc0' in fn:
        continue
    try:
        J = json.load(open(fn))
    except Exception:
        continue
    for us_, rw in J.items():
        for N_, rows in rw.get('levels', {}).items():
            for k_, d_ in rows.items():
                if k_.startswith('x') and 'a_o' in d_:
                    RC[(int(N_), us_, float(d_['mu']))] = (d_['a_o'], d_['a_i'])
print('[%s] cached rates: %d' % (TAG, len(RC)), flush=True)
res = {}
for ust in USTARS:
    DZ_DOM = 'A' if ust < -1.5 else 'S'
    DZ1 = DZ1_PRV[(SEED, DZ_DOM)] if 'dz1' in DZ_PATCH else DZ1_REC                      # DZ-FIX
    DZ1C = DZ1_PRV[(SEED, DZ_DOM)] if DZ_D1 else DZ1_REC        # the constant of the SH candidate list (a choice)
    iu = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v))
    geo = FN.restrict(geo_all, iu, jv); sh = (len(iu), len(jv), NX)
    sub = lambda d: {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) and val.size == U.size else val) for k, val in d.items()}
    q, ex = sub(cdb_all), sub(ex_all)
    rr_ = lambda a_: np.asarray(a_).reshape(U.shape)[np.ix_(iu, jv)].ravel()   # PREFLIGHT (b)
    if 'dz1pt' in DZ_PATCH: DZ1 = ex['DZMP']                    # DZ-FIX2: PROVED enclosure at each point of the set
    elif 'dz1grid' in DZ_PATCH: DZ1 = float(np.max(ex['DZMP']))   # DZ-FIX2: max of those over the set (sampled sup)
    DZ_ZT = (ZT_PRV[(SEED, DZ_DOM)] if 'zt' in DZ_PATCH else ex['DTP'] if 'ztpt' in DZ_PATCH
             else float(np.max(ex['DTP'])) if 'ztgrid' in DZ_PATCH else None)
    GQr = GQ.reshape((GQ.shape[0],) + U.shape)[:, iu][:, :, jv].reshape(GQ.shape[0], -1)
    GXr = GX.reshape((GX.shape[0],) + U.shape)[:, iu][:, :, jv].reshape(GX.shape[0], -1)
    Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
    Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
    p = np.array(pars['%.2f' % ust]['par']) if '%.2f' % ust in pars else np.array(pars['-2.00' if ust < -2 else '-1.20']['par'])
    zL, zLb = D0.weights(p, Ur, Vr, Rs); k_i, k_o, e_i, e_o, l_v, l_u = p
    B5, Eo5, Ei5 = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=True)
    B4 = merge4(B5)
    Eo4 = Eo5[:, [0, 1, 2, 4]]; Ei4 = Ei5[:, [0, 1, 2, 4]]
    O2, c, nX = geo['O2'], geo['c'], geo['nX']; O = np.sqrt(O2); zl, zlb = zL.ravel(), zLb.ravel()
    uu, vv = u[iu], v
    row = {}
    def pf_sf(L3o, L3i, weighted=False):                                                   # PREFLIGHT (item 5): S_F's two face integrals, log
        A_ = L3o.max(axis=2); B_ = L3i.max(axis=2)                          # (nu, nv), log, phi/2 included
        tau_ = 'tau' in PF_TAU; u_end = ust if 'strip' in PF_TAU else uu[-1]; vst_ = vv[-1]
        if weighted and 'tauw' in PF_TAU:                                   # R-PREFLIGHT: the text's phi(tau_1, tau_2)
            Po_, Pi_, ao_, ai_ = PF_W['phi']
            T1_ = uu[:, None] + KAP * (vv[None, :] - 0.5); T2_ = vv[None, :] + KAP * (uu[:, None] + 10)
            ex_ = lambda xs, F, a, T: np.where(T <= xs[-1], np.interp(T, xs, F), F[-1] + a[-1] * (T - xs[-1]))
            dph_ = (ex_(uu, Po_, ao_, T1_) + ex_(vv, Pi_, ai_, T2_) - (Po_[:, None] + Pi_[None, :])) / 2
            A_ = A_ + dph_; B_ = B_ + dph_
        xs_, Ae_ = pf_ext(uu, A_.T, u_end)                                  # columns v_j along u
        if tau_:
            sho_ = KAP * (vv - 0.5); xmo_ = np.minimum(u_end, (vst_ - vv) / KAP - 10)
        else:
            sho_ = np.zeros(len(vv)); xmo_ = np.full(len(vv), u_end)
        edo_ = pf_edges(xs_, PF_SLABM); Mo_ = pf_taumax(xs_, Ae_, sho_, xmo_, edo_)
        us_, Bu_ = pf_ext(uu, B_.T, u_end)
        if 'corner' in PF_TAU and tau_:                                     # R-PREFLIGHT: rows through the face's corner u* - k(v - 1/2)
            i0_ = max(int(np.searchsorted(us_, ust - KAP * (vst_ - 0.5))) - 1, 0)
            nus_ = np.unique(np.concatenate([us_, np.arange(us_[i0_], us_[-1], 5e-4)])); Bu_ = pf_interp(us_, Bu_, nus_); us_ = nus_
        Bc_ = Bu_.T                       # columns u_i (and u* when 'strip') along v
        if tau_:
            shi_ = KAP * (us_ + 10); xmi_ = np.minimum(vst_, 0.5 + (ust - us_) / KAP)
        else:
            shi_ = np.zeros(len(us_)); xmi_ = np.full(len(us_), vst_)
        edi_ = pf_edges(vv, PF_SLABM); Mi_ = pf_taumax(vv, Bc_, shi_, xmi_, edi_)
        return logadd(pf_logsum(Mo_, np.diff(edo_)), pf_logsum(Mi_, np.diff(edi_)))
    def pf_uon(eU, dd_, q3u, q4u, rmn, Tq, ephi_t, mu):                    # PREFLIGHT (item 5): S_M^u, r_M^u, eps_M^u on slabs
        d_ = KAP * (vv[-1] - 0.5) if 'tau' in PF_TAU else 0.0
        t_end = ust if 'strip' in PF_TAU else uu[-1]
        nf = len(uu); B = lambda a_: np.broadcast_to(np.asarray(a_, float), (nf,)); lg = lambda a_: np.log(np.maximum(a_, 1e-300))
        SM1 = B(q4u * eU['SMu'][1]); RR1 = B(q4u * Tq * rmn ** 2 * eU['RMRu'][1])
        if 'opt' in PF_TAU:
            Y_ = dd_['PF_OPT']['Y']; Yp_ = dd_['PF_OPT']['Yp']
            Af_ = B(eU['SMu'][0]) / B(dd_['Y1u']); Bf_ = B(eU['RMRu'][0]) / B(dd_['Y1pu'])
            GSM = ephi_t + lg(q3u * Af_ * Y_ + SM1); GRR = ephi_t + lg(q3u * rmn ** 1.5 * Bf_ * Yp_ + RR1)
        else:
            GSM = (ephi_t + lg(q3u * B(eU['SMu'][0]) + SM1))[None]; GRR = (ephi_t + lg(q3u * rmn ** 1.5 * B(eU['RMRu'][0]) + RR1))[None]
        G0 = (ephi_t + lg(q3u * B(eU['RM0u'][0]) + q4u * B(eU['RM0u'][1])))[None]; GE = (ephi_t + lg(B(eU['EMu'])))[None]
        xs_, GSM = pf_ext(uu, GSM, t_end); GRR = pf_ext(uu, GRR, t_end)[1]; G0 = pf_ext(uu, G0, t_end)[1]; GE = pf_ext(uu, GE, t_end)[1]
        ed_ = pf_edges(xs_, PF_SLABM); w_ = np.diff(ed_); sel_ = np.arange(len(w_))
        MSM = pf_windowmax(xs_, GSM, ed_, d_); ko_ = np.argmin(MSM, axis=0)     # the old option (row 0) wins ties, then the least weight
        MR = pf_windowmax(xs_, GRR, ed_, d_); MR = MR[ko_, sel_] if MR.shape[0] > 1 else MR[0]
        M0 = pf_windowmax(xs_, G0, ed_, d_)[0]; ME = pf_windowmax(xs_, GE, ed_, d_)[0]
        ost_ = dict(n_slab=len(w_), old_share=float(np.mean(ko_ == 0)), n_opts=int(MSM.shape[0])) if MSM.shape[0] > 1 else dict(n_slab=len(w_))
        return (-1.5 * math.log(mu) + pf_logsum(MSM[ko_, sel_], w_), mu ** -1.5 * math.exp(pf_logsum(MR, w_)),
                math.exp(pf_logsum(M0, w_)), q4u * Tq * rmn ** 2 * math.exp(pf_logsum(ME, w_)), ost_)
    row['dzfix'] = dict(patch=sorted(DZ_PATCH), dom=DZ_DOM, DZ1=float(np.max(DZ1)), DZ1_rec=DZ1_REC,
                        ZT=(float(np.max(DZ_ZT)) if DZ_ZT is not None else {1: 1.41, 2: 0.93}[SEED]),
                        encl=(DZ_ENCL if DZ_PT else None), mapping=DZ_MAP)
    if DZ_PATCH & {'dz1pt', 'dz1grid', 'ztpt', 'ztgrid'}:
        row['dzfix']['pt'] = dict(DZ1_min=float(np.min(DZ1)), DZ1_max=float(np.max(DZ1)), ZT_min=float(np.min(DZ_ZT)) if DZ_ZT is not None else None,
                                  ZT_max=float(np.max(DZ_ZT)) if DZ_ZT is not None else None, n=int(np.size(ex['DZMP'])), DZ1C=DZ1C)
    # geometry for the Sobolev constants (lem:tl5-hf-sobolev, lem:tl5-hf-linfty)
    R = ex['R']; x = ex['x']; Pp, Qq = ex['P'], ex['Q']; e2z = ex['e2z']; bb = ex['b']; ss = ex['s']
    du2 = 2 * O2 / c + bb ** 2 * e2z; dv = np.sqrt(2 * c) * O
    dgam = dv + KAP * np.sqrt(du2); Ddg = ex['Ddv'] + KAP * ex['Ddu']
    v2 = du2 + dv ** 2 + R ** 2 * (np.exp(-2 * (Pp + Qq)) + np.exp(2 * Pp) + np.exp(2 * Qq))
    w2 = 2 * (1 + c ** 2) / nX ** 2 + c ** 2 * (1 - x ** 2) * ss ** 2 / (2 * nX ** 2) + R ** -2 * (np.exp(2 * (Pp + Qq)) + np.exp(-2 * Pp) + np.exp(-2 * Qq))
    kk1 = 3 * np.maximum.reduce([np.ones_like(c), KAP / c, KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)])
    # ---- SCOPE-D: the direction-resolved first-order step (geometry; no effect unless an SD_* switch is set) ----
    SD_KG = 1 + KAP / c + KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)          # k_gamma: |D_dg Psi|^2 <= k_gamma P_1 (C-S, P_1's weights)
    assert np.all(SD_KG <= kk1 * (1 + 1e-12)), 'k_gamma > frak k_1'
    SD_KK1 = kk1.copy()
    SD_G1 = O * (c + KAP) / np.sqrt(c)                                            # |dg^1|, the E_1 component of dg = e4 - k' e3 + k' b dx
    SD_RHO = os.environ.get('SD_RHO', os.environ.get('SD_DIR', '0')) == '1'
    SD_RR = float(np.max(SD_G1 / dgam)); SD_RRF = SD_RR if SD_RHO else 1.0      # sup |dg^1|/|dg|: the scale of C_(1,rho)
    if os.environ.get('SD_K1', '0') == '1': kk1 = SD_KG                          # lever K: frak k_1 -> k_gamma wherever it enters
    SD_GT = O * np.sqrt(2 * (c ** 2 + KAP ** 2) / c)                              # |dg~|, dg~ := dg^1 E0 + dg^0 E1 = e4 + k' e3
    SD_GL2 = KAP ** 2 * bb ** 2 * e2z                                            # |dg^par|^2, the leaf part (the shift)
    SD_KE1 = (1 / c + 1 / KAP) / (4 * O2)                                         # |D_E1 Psi|^2 <= SD_KE1 P_1
    SD_KPAR = 1 / ((c + KAP) * O2)                                                # |nabla Psi|^2 <= SD_KPAR P_1
    SD_TRM = R ** -2 * (np.exp(2 * (Pp + Qq)) + np.exp(-2 * Pp) + np.exp(-2 * Qq))   # tr M^-1 (eigenvalues of M, eq:tl5-hf-lambda)
    SD_IT2 = 1 / nX ** 2; SD_IL = 1 / q['lamM']
    assert np.all(SD_TRM >= SD_IL * (1 - 1e-6)) and np.all(SD_TRM <= 3 * SD_IL * (1 + 1e-6)), 'tr M^-1 against lambda_M'
    if os.environ.get('SD_KD', '0') == '1':
        SD_KGd = SD_KK1; SD_KGTd = 2 * np.maximum(1.0, KAP / c)
    else:
        SD_KGd = SD_KG; SD_KGTd = 1 + KAP / c                                     # |D_dg~ Psi|^2 <= (1 + k'/c) P_1
    _A0 = SD_IT2 * SD_KGd; _a = SD_IT2 * SD_KGTd; _B0 = SD_IL * SD_KGd; _b = SD_IL * SD_GL2 * SD_KE1 + SD_TRM * SD_G1 ** 2 * SD_KPAR
    _lo = np.zeros_like(_A0); _hi = np.ones_like(_A0)
    for _i in range(80):                                                          # min over theta_T of max(kappa_T, kappa_R)
        _m = 0.5 * (_lo + _hi); _up = (_A0 + _a / _m) > (_B0 + _b / (1 - _m)); _lo = np.where(_up, _m, _lo); _hi = np.where(_up, _hi, _m)
    _m = 0.5 * (_lo + _hi); SD_KDIR = np.maximum(_A0 + _a / _m, _B0 + _b / (1 - _m)); SD_PT = _m
    _al = np.sqrt(SD_IT2) * SD_GT; _be = np.sqrt(SD_IL * SD_GL2 + SD_TRM * SD_G1 ** 2)
    _m11 = SD_IT2 * dgam ** 2 + _al ** 2; _m22 = SD_IL * dgam ** 2 + _be ** 2; _m12 = _al * _be
    SD_LZ = np.sqrt((_m11 + _m22) / 2 + np.sqrt((_m11 - _m22) ** 2 / 4 + _m12 ** 2))   # operator norm of L_gamma (the terms w)
    SD_GEO = dict(kg_over_k1=[float(np.quantile(SD_KG / SD_KK1, p_)) for p_ in (0, 0.5, 1)], RR=SD_RR,
                  kdir_T_share=float(np.mean(_A0 + _a / _m >= _B0 + _b / (1 - _m) - 1e-12)), pT=[float(np.quantile(SD_PT, p_)) for p_ in (0, 0.5, 1)],
                  kdir_over_dg2k2p_Krec2=[float(np.quantile(SD_KDIR / (dgam ** 2 * np.maximum(1 / nX, 1 / np.sqrt(q['lamM'])) ** 2 * np.maximum(1 / c, 1 / KAP) / (2 * O2)), p_)) for p_ in (0, 0.1, 0.5, 0.9, 1)])
    print('[SD] geometry %s' % SD_GEO, flush=True)
    # ---- SCOPE-H: the zeroth-order step, rotation-resolved (no effect unless an SH_* switch is set) ----
    SH_ROT = os.environ.get('SH_ROT', '0') == '1'; SH_JNT = os.environ.get('SH_JNT', '0') == '1'
    SH_KEEP = os.environ.get('SH_KEEP', '1') == '1'
    SH_THS = [float(a_) for a_ in os.environ.get('SH_THS', '0.3,0.5,0.7,0.8,0.9,0.95,0.98,0.995').split(',')]
    SH_DDF = float(os.environ.get('SH_DDF', '1'))                                  # d^2 = 6 max|DZ|^2 times this (1: the bound)
    SK_THC = os.environ.get('SK_THC', '0') == '1'                                  # SCOPE-K: theta per transfer in the third way
    SH_STAT = {}
    SK_JNT = os.environ.get('SK_JNT', '0'); SK_STAT = {}; SH_STAT['sk'] = SK_STAT   # SCOPE-K
    SKA = {}
    if SK_JNT != '0':
        assert os.environ.get('SD_KD', '0') != '1', 'SK_JNT is formed with k_gamma and k~_gamma'
        _kt = 1 + KAP / c; _mx = R ** -2 * np.exp(2 * (Pp + Qq))                   # M^-1 along dx: dx is the eigendirection R^2 e^(-2(P+Q))
        assert np.all(_mx <= SD_IL * (1 + 1e-9)), 'M^-1 along dx > lambda_M^-1'
        _klp = SD_KE1 * SD_GL2 * (_mx if SK_JNT == '1' else SD_IL) + _kt * SD_TRM      # k_l' (exact dg^par . M^-1 dg^par), or k_l (SK_JNT=2)
        _a11 = SD_IT2 * SD_KG; _a12 = SD_IT2 * (1 - KAP / c); _a22 = SD_IT2 * _kt + _klp   # k(dg,dg), k(dg,dg~), k(dg~,dg~) + sum_ab k(v_ab,v_ab)
        _lA = (_a11 + _a22) / 2 + np.sqrt((_a11 - _a22) ** 2 / 4 + _a12 ** 2)
        _KJ = np.maximum(_lA, SD_KG * SD_IL)                                        # the block {f_j}: k_gamma M^-1; k(dg, v_ab) = 0, so no coupling
        _rJ = _KJ / SD_KDIR; _q = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0, 0.01, 0.1, 0.5, 0.9, 1)]
        SK_STAT.update(jnt=SK_JNT, joint_over_text=_q(_rJ), frac_gt1=float(np.mean(_rJ > 1 + 1e-12)), Rblock_leads=float(np.mean(SD_KG * SD_IL >= _lA)),
                       klp_over_kl=_q(_klp / (SD_KE1 * SD_GL2 * SD_IL + _kt * SD_TRM)), kap_over_c=_q(KAP / c * np.ones_like(c)))
        print('[SK] joint k_dir / text: %s; > 1 at %.4f; R block leads at %.4f' % (SK_STAT['joint_over_text'], SK_STAT['frac_gt1'], SK_STAT['Rblock_leads']), flush=True)
        try:
            _tq = lambda a_: [float(np.quantile(np.broadcast_to(a_, SD_KDIR.shape), p_)) for p_ in (0, 0.5, 1)]
            SK_STAT.update(kG_q=_tq(SD_KG), kt_q=_tq(_kt), T2kG_q=_tq(SD_IT2 * SD_KG), Rb_q=_tq(SD_KG * SD_IL), a22_q=_tq(_a22), klp_q=_tq(_klp), cross_q=_tq(_a12))
            print('[SK] k_l/k_l_text %s; kappa/c %s; k_gamma %s; |T|^-2 k_g %s; k_g/lam_M %s; a22 %s; k_l %s; a12 %s' % (SK_STAT['klp_over_kl'], SK_STAT['kap_over_c'],
                  SK_STAT['kG_q'], SK_STAT['T2kG_q'], SK_STAT['Rb_q'], SK_STAT['a22_q'], SK_STAT['klp_q'], SK_STAT['cross_q']), flush=True)
        except Exception as e__:
            SK_STAT['print_err'] = repr(e__)
        SD_KDIR = np.minimum(SD_KDIR, _KJ); SKA['rJ'] = _rJ
    SH_SM = os.environ.get('SH_SM', '0') == '1'                                    # level four: the products with no factor at a point
    SH_SMR = os.environ.get('SH_SMR', '0') == '1'                                  # ... route B: each part against its own energy (k_2', k_0, k_gamma, k_mu)
    SH_YCOL = os.environ.get('SH_YCOL', '0') == '1'                                # ... the column of the second derivatives in Y_1 (k_dir)
    SH_EX1 = os.environ.get('SH_EX1', '0') == '1'                                  # the exact count of E_1's column (x^Pi, no (1 - h)^-1)
    SH_UGS = np.exp(np.linspace(math.log(0.01), math.log(1e5), 97))
    if SH_ROT or SH_JNT:
        assert os.environ.get('SD_K1', '0') == '1', 'SH_ROT / SH_JNT need k_gamma (SD_K1=1)'
    def sh_lamtop(b_, l_, KL_):
        # largest eigenvalue of b |D_dg Psi|^2 + l |nabla-slash Psi|^2 against P_1 (the weights c, k', c + k' times O^2)
        T_ = b_ * SD_KG + l_ * KL_; D_ = b_ * l_ * (1 + KAP / c) * KL_
        return T_ / 2 + np.sqrt(np.maximum(T_ * T_ / 4 - D_, 0.0))
    def sh_jnt(b_, g_):
        # largest eigenvalue of b |D_dg Psi|^2 + g |D Psi|^2 against P_1: |D Psi|^2 = |w+|^2/2 + |w-|^2/2 + |nabla Psi|^2
        # weighted diag (1/(2c), 1/(2k'), 1/(c+k'))/O^2; dg = (1, -sqrt(k'/c), s e_x) in weighted coordinates (3 x 3 secular)
        d1 = g_ / (2 * c * O2); d2 = g_ / (2 * KAP * O2); d3 = g_ / ((c + KAP) * O2)
        v1 = b_ * 1.0; v2 = b_ * KAP / c; v3 = b_ * KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)
        lo_ = np.maximum.reduce([d1, d2, d3, b_ * SD_KG]); hi_ = np.maximum.reduce([d1, d2, d3]) + b_ * SD_KG
        for _i in range(60):                                                        # root of 1 = sum v_i/(lam - d_i) above max d_i
            m_ = 0.5 * (lo_ + hi_)
            f_ = v1 / np.maximum(m_ - d1, 1e-300) + v2 / np.maximum(m_ - d2, 1e-300) + v3 / np.maximum(m_ - d3, 1e-300)
            up_ = f_ > 1; lo_ = np.where(up_, m_, lo_); hi_ = np.where(up_, hi_, m_)
        return hi_
    def sh_w2(al_, be_, XSv, kmv, mu_, t_, W2f_o, W2h_o):
        LAM_ = Kmax ** 2; KL_ = SD_KPAR; DD2_ = 6 * DZ1 ** 2 * SH_DDF; KT_ = 1 + c / KAP; DT2_ = 4 * ex['DT'] ** 2
        mz_ = mu_ * zfr ** 2
        if SH_JNT and not SH_ROT:
            def W2f_(u_):
                a_ = al_(u_); b_ = be_(u_)
                nw_ = np.maximum(sh_jnt(b_, 6 * mz_ * a_), 7 * mz_ * kmv * a_)
                return np.minimum(nw_, W2f_o(u_))
            def W2h_(u_):
                a_ = al_(u_); b_ = be_(u_)
                nw_ = np.maximum(sh_jnt(b_, 6 * mz_ * a_), np.maximum(6 * mz_ * XSv * a_ + t_ * a_ * XSv, sh_jnt(t_ * b_, 6 * mz_ * a_)))
                return np.minimum(nw_, W2h_o(u_))
            return W2f_, W2h_
        def W2f_(u_):
            a_ = al_(u_); b_ = be_(u_); best_ = None
            for th_ in SH_THS:
                lr_ = mu_ * a_ * LAM_ / th_; z0_ = mu_ * a_ * DD2_ * 4 / (1 - th_) * XSv
                E1_ = np.maximum(sh_lamtop(b_, lr_, KL_), z0_)
                EB_ = mu_ * a_ * np.maximum(np.maximum(LAM_ * KL_, KT_) / th_, (4 * DD2_ + DT2_) / (1 - th_) * XSv)
                m_ = np.maximum(E1_, EB_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
                if SK_THC:
                    bE1_ = E1_ if th_ == SH_THS[0] else np.minimum(bE1_, E1_); bE2_ = EB_ if th_ == SH_THS[0] else np.minimum(bE2_, EB_)
            if SK_THC:
                best_ = np.minimum(best_, np.maximum(bE1_, bE2_))
            return np.minimum(best_, W2f_o(u_)) if SH_KEEP else best_
        def W2h_(u_):
            a_ = al_(u_); b_ = be_(u_); best_ = None
            for th_ in SH_THS:
                lr_ = mu_ * a_ * LAM_ / th_; z0_ = mu_ * a_ * DD2_ * 4 / (1 - th_) * XSv
                E1_ = np.maximum(sh_lamtop(b_, lr_, KL_), z0_)
                E0_ = np.maximum(sh_lamtop(t_ * b_, lr_, KL_), t_ * a_ * XSv + z0_)
                m_ = np.maximum(E1_, E0_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
                if SK_THC:
                    bE1_ = E1_ if th_ == SH_THS[0] else np.minimum(bE1_, E1_); bE2_ = E0_ if th_ == SH_THS[0] else np.minimum(bE2_, E0_)
            if SK_THC:
                best_ = np.minimum(best_, np.maximum(bE1_, bE2_))
            return np.minimum(best_, W2h_o(u_)) if SH_KEEP else best_
        return W2f_, W2h_
    kk2 = (1 / zlb + np.maximum(1 / c, 1 / KAP)) / (2 * O2)
    CSface = cummax_v((v2 ** 2 * R ** -3 * ((1 + 8 * Ddg ** 2) / (2 * O2 * zlb) + 2 * kk1)).reshape(sh))
    CS = np.sqrt(6 * CS3SQ * P2 * w2.reshape(sh) ** 2 * CSface[:, :, None]).ravel()
    kap0 = (SQ(5) + 0.5) * nX * G0C ** 2 + ex['DT'] + 0.5 * np.abs(ex['divT']) + (SQ(5) + 0.5) * ex['frakd'] * nX
    Rmax3 = (R ** 3).reshape(sh).max(axis=2)
    facearea = np.concatenate([np.zeros((sh[0], 1)), np.cumsum(0.5 * (Rmax3[:, 1:] + Rmax3[:, :-1]) * np.diff(vv)[None], axis=1)], axis=1) * 2 * np.pi ** 2
    Rmin = R.min()
    CS3R = np.sqrt(gconst.S_of_R(R) / (np.pi ** 2 * R ** 3))
    KrecG = np.sqrt(np.maximum(4 / nX ** 2, 8 / q['lamM']))
    CSG = np.sqrt(2) * CS3R * (1 + KrecG + KrecG ** 2) * (1 + np.sqrt(3) / q['lamM']) * np.maximum(1, (2 * O2 * zlb) ** -0.5)
    lfuG = np.log((O / np.sqrt(c) * CSG).reshape(sh).max(axis=2)); lfvG = np.log((np.sqrt(c) * O * CSG).reshape(sh).max(axis=2))
    row['levels'] = {}

    # ---------------- G0d: the sharpened constants of P-GRD ----------------
    Kmax = R * np.maximum.reduce([np.exp(-(Pp + Qq)), np.exp(Pp), np.exp(Qq)])
    zfr = np.maximum(np.sqrt(nX ** 2 + 4 * ex['DT'] ** 2), np.sqrt(Kmax ** 2 + 4 * DZ1 ** 2))      # frak z
    if DZ_PT:
        row['dzfix']['zfr_old_over_gram'] = [float(a_) for a_ in np.quantile(zfr / ex['ZFRP'], [0, 0.01, 0.5, 0.99, 1])]
        row['dzfix']['dz2_old_over_prv'] = [float(a_) for a_ in np.quantile(ex['HS'] * np.maximum(nX, Kmax) / ex['DZ2P'], [0, 0.01, 0.5, 0.99, 1])]
        row['dzfix']['dz2_prv_max'] = float(np.max(ex['DZ2P'])); row['dzfix']['zfr_gram_max'] = float(np.max(ex['ZFRP']))
        _dz2o = ex['HS'] * np.maximum(nX, Kmax); _may = ex['F_may' + DZ_DOM] > 0; _sure = ex['F_sure' + DZ_DOM] > 0
        row['dzfix']['grid'] = dict(n=int(_may.size), may=int(_may.sum()), sure=int(_sure.sum()),
            dzmax_pt_max=float(ex['DZMP'].max()), dzmax_pt_max_may=float(ex['DZMP'][_may].max()), dt_pt_max=float(ex['DTP'].max()),
            dt_pt_max_may=float(ex['DTP'][_may].max()), dz1_prv=DZ1_PRV[(SEED, DZ_DOM)], zt_prv=ZT_PRV[(SEED, DZ_DOM)],
            n_dzmax_above_dz1rec=int(np.sum(ex['DZMP'] > DZ1_REC)), n_dzmax_above_dz1prv=int(np.sum(ex['DZMP'] > DZ1_PRV[(SEED, DZ_DOM)])),
            n_dt_above_ztprv=int(np.sum(ex['DTP'] > ZT_PRV[(SEED, DZ_DOM)])),
            n_dz2old_below_prvlo=int(np.sum(_dz2o < ex['DZ2L'])), n_dz2old_below_prvup=int(np.sum(_dz2o < ex['DZ2P'])),
            n_zfrold_below_gram=int(np.sum(zfr < ex['ZFRP'])))
        print('[DZ] grid %s' % row['dzfix']['grid'], flush=True)
    if 'zfr' in DZ_PATCH: zfr = ex['ZFRP']                                                   # DZ-FIX: PROVED Gram bound
    elif 'zfrmax' in DZ_PATCH: zfr = np.maximum(ex['ZFRP'], zfr)
    print('[DZ] u* %.2f patch %s DZ1 %.6g zfr max %.6g' % (ust, sorted(DZ_PATCH), float(np.max(DZ1)), float(np.max(zfr))), flush=True)
    CS0sq = 6 * CS3SQ * P2 * w2.reshape(sh) ** 2 * (v2 ** 2).reshape(sh)[:, 0, :].max(axis=1)[:, None, None]
    C00 = np.sqrt(86 * np.pi ** 2 * CS0sq).ravel()
    s_th = THETA / ((SQ(2) + 0.5) * np.max(np.maximum((c + KAP) / np.minimum(c, KAP), (1 + KAP * c) / (KAP * c))))
    cstar = c.min()
    SH_CST = os.environ.get('SH_CSTAR'); cstar_grid = cstar                       # SCOPE-H: c_* at u* (RIG-S2)
    ric = 2 * SQ(15) * SQ(72) / R ** 4
    def Snorm(sfun, wt):
        so = (2 * O2 * sfun).reshape(sh); si = (2 * np.sqrt(c) * O2 * sfun).reshape(sh)
        Ro = (2 * np.pi ** 2 * R ** 3).reshape(sh).max(axis=2)
        No = np.sqrt(np.trapezoid(wt * so.max(axis=2) ** 2 * Ro, vv, axis=1)); Ni = np.sqrt(np.trapezoid(wt * si.max(axis=2) ** 2 * Ro, uu, axis=0))
        return np.trapezoid(No, uu) + np.trapezoid(Ni, vv)
    one2 = np.ones((sh[0], sh[1]))
    face = lambda f: f.reshape(sh).max(axis=(1, 2))           # [f]_t over Sigma_1(t, v*)
    P20TIP = os.environ.get('P20TIP', '0') == '1'      # P-GRD20 check: every past face replaced by its last leaf
    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)
    P20L = float(os.environ.get('P20L', '0'))
    _wl = lambda k_, b_, sl_: (-(P20L * (vv[b_] - vv[sl_])) if (P20L > 0 and k_ == 6) else 0.0)

    # ---------------- G0f: the intrinsic Sobolev choice E of P-GRD3 (lem:tl5-hft-leaf, lem:tl5-hft-face) ----------------
    CE = {2: 0.8942, 3: 3.6375, 4: 15.710}       # C_(E,r)^2, series with tail (ce.py); the file prints the 2j1<3000 sums
    RS_ = lambda f: np.asarray(f).reshape(sh)
    DU2 = RS_(du2); DV2 = RS_(2 * c * O2); RXX = RS_(R ** 2 * np.exp(-2 * (Pp + Qq))); BR2 = RS_(bb ** 2 * e2z * R ** 2 * np.exp(-2 * (Pp + Qq)))
    M11 = RS_(R ** 2 * np.exp(2 * Pp)); M22 = RS_(R ** 2 * np.exp(2 * Qq))
    SEED1 = RS_(np.log(2 * O2 / (c * R ** 2))); SEED2 = RS_(np.log(2 * c * O2 / R ** 2))
    P21NL = float(os.environ.get('P21NL', '1')); P21S = os.environ.get('P21S', '0') == '1'; P21PT = os.environ.get('P21PT', '0') == '1'
    def _ptv(t1a, t2a):
        aa_ = DU2 / np.exp(t1a); dd_ = RXX; off2_ = BR2 / np.exp(t1a); vq_ = DV2 / np.exp(t2a)
        hm_ = 0.5 * (aa_ + dd_); disc_ = np.sqrt((0.5 * (aa_ - dd_)) ** 2 + off2_); lo_ = np.maximum(hm_ - disc_, 1e-300)
        return (np.log(np.maximum(np.maximum(hm_ + disc_, vq_), np.maximum(M11, M22))),
                np.log(np.minimum(np.minimum(lo_, vq_), np.minimum(M11, M22))))
    LR2_ = RS_(np.log(R ** 2))
    LMXS_, LMNS_ = _ptv(SEED1, SEED2); LMXS_ = LMXS_ - LR2_; LMNS_ = LMNS_ - LR2_
    XG_ = RS_(x)[0, 0, :]
    P21XM = os.environ.get('P21X', '0'); P21X = P21XM in ('1', '2')
    D1_ = SEED1 - SEED1.mean(axis=2, keepdims=True); D2_ = SEED2 - SEED2.mean(axis=2, keepdims=True); D3_ = (LR2_ - LR2_.mean(axis=2, keepdims=True)) if P21XM == '1' else 0.0 * LR2_
    if P21X:
        LA_ = 0.5 * D1_; LB_ = 0.5 * D2_; LRo_ = 0.5 * D3_
    else:
        LA_ = RS_(0.5 * np.log(2 * O2 / c)); LB_ = RS_(0.5 * np.log(2 * c * O2)); LRo_ = RS_(np.log(R))
    _dx = lambda F_: np.gradient(F_, XG_, axis=2)
    S1x_ = 4 * (1 - XG_ ** 2); S2x_ = -16 * XG_ * (1 - XG_ ** 2); S3x_ = 16 * (1 + XG_ ** 2)
    lw2_ = 0.0; lww2_ = 0.0
    for F_ in (LA_, LB_, LRo_):
        f1_ = _dx(F_); f2_ = _dx(f1_)
        lw2_ = lw2_ + S1x_ * f1_ ** 2
        lww2_ = lww2_ + f2_ ** 2 * S1x_ ** 2 + 2 * f2_ * f1_ * S2x_ + f1_ ** 2 * S3x_
    LWo_ = np.sqrt(lw2_); LWWo_ = np.sqrt(np.maximum(lww2_, 0.0))
    def p21fac(r_, mu_, y0f=1.0):
        y0_ = y0f * mu_ ** -2; y1_ = 1.0 / mu_
        e_ = np.sqrt(r_ ** 2 * LWo_ ** 2 * (y1_ / y0_ + 4 / y1_) + (r_ * LWWo_ + r_ ** 2 * LWo_ ** 2) ** 2 / y0_)
        return 1 + e_.max(axis=2)
    _dg = lambda F_: np.gradient(F_, vv, axis=1) - KAP * np.gradient(F_, uu, axis=0)
    LGAM_ = np.maximum(0.0, np.maximum.reduce([-_dg(LA_), -_dg(LB_), -_dg(LRo_)]))
    _q = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.5, 0.9, 1.0)]
    P21LG = (LGAM_.ravel() if os.environ.get('P21LGPT', '1') == '1' else float(LGAM_.max())) if (P21S or P21X) else 0.0
    if P21PT:
        DK_ = None
        for d1_ in np.arange(-3, 3.001, 0.1):
            for d2_ in np.arange(-3, 3.001, 0.1):
                X_, N_ = _ptv(SEED1 + d1_, SEED2 + d2_); D_ = X_ - N_
                DK_ = D_ if DK_ is None else np.minimum(DK_, D_)
        DKOPT_ = DK_.ravel()
        row['p21pt'] = dict(kap_opt=_q(np.exp(0.5 * DK_)), kap_seed=_q(np.exp(0.5 * (LMXS_ - LMNS_))))
        print('[%s] u* %.2f P21 pt: %s' % (TAG, ust, row['p21pt']), flush=True)
    row['p21'] = dict(lw=_q(LWo_), lww=_q(LWWo_), lgam=_q(LGAM_), lgam_pos=float((LGAM_ > 1e-12).mean()),
                      kap_pt=_q(np.exp(0.5 * (LMXS_ - LMNS_))), lmx=_q(LMXS_), lmn=_q(LMNS_),
                      fac3={'%g' % m_: float(p21fac(3, m_).max()) for m_ in MUS}, fac2={'%g' % m_: float(p21fac(2, m_).max()) for m_ in MUS},
                      fac2h={'%g|%g' % (m_, t_): float(p21fac(2, m_, t_).max()) for m_ in MUS for t_ in (0.03, 0.01, 0.003, 1e-3)},
                      dLA_dx=_q(np.abs(_dx(LA_))), dLR_dx=_q(np.abs(_dx(LRo_))), xg=[float(z_) for z_ in XG_])
    print('[%s] u* %.2f P21 diag: %s' % (TAG, ust, row['p21']), flush=True)
    def mvals(t1, t2, a, vsl=slice(None), pt=True):
        if P21S and pt:
            n_ = np.size(t1); X_ = LMXS_[a][vsl]; N_ = LMNS_[a][vsl]
            return np.broadcast_to(X_[None], (n_,) + X_.shape), np.broadcast_to(N_[None], (n_,) + N_.shape)
        if P21X and pt:
            A2 = np.exp(t1)[:, None, None] * np.exp(D1_[a][vsl])[None]; B2 = np.exp(t2)[:, None, None] * np.exp(D2_[a][vsl])[None]; E3 = np.exp(D3_[a][vsl])[None]
            aa = DU2[a][vsl][None] / A2; dd = RXX[a][vsl][None] / E3; off2 = BR2[a][vsl][None] / (A2 * E3)
            vq = DV2[a][vsl][None] / B2; mm1 = M11[a][vsl][None] / E3; mm2 = M22[a][vsl][None] / E3
            hm = 0.5 * (aa + dd); disc = np.sqrt((0.5 * (aa - dd)) ** 2 + off2)
            lo = np.maximum(hm - disc, 1e-300)
            lmax = np.maximum(np.maximum(hm + disc, vq), np.maximum(mm1, mm2))
            lmin = np.minimum(np.minimum(lo, vq), np.minimum(mm1, mm2))
            return np.log(lmax), np.log(lmin)
        A2 = np.exp(t1)[:, None, None]; B2 = np.exp(t2)[:, None, None]
        aa = DU2[a][vsl][None] / A2; dd = RXX[a][vsl][None]; off2 = BR2[a][vsl][None] / A2
        vq = DV2[a][vsl][None] / B2; mm1 = M11[a][vsl][None]; mm2 = M22[a][vsl][None]
        hm = 0.5 * (aa + dd); disc = np.sqrt((0.5 * (aa - dd)) ** 2 + off2)
        lo = np.maximum(hm - disc, 1e-300)
        lmax = np.maximum(np.maximum(hm + disc, vq), np.maximum(mm1, mm2))
        lmin = np.minimum(np.minimum(lo, vq), np.minimum(mm1, mm2))
        return np.log(lmax), np.log(lmin)
    GC = np.arange(-6, 6.001, 0.25); GT1, GT2 = [x.ravel() for x in np.meshgrid(GC, GC, indexing='ij')]
    GF = np.arange(-0.25, 0.2501, 0.05); GF1, GF2 = [x.ravel() for x in np.meshgrid(GF, GF, indexing='ij')]
    FACE_LAST = [None]                                                       # G0t: the (t1, t2) chosen per face by the last faceopt
    def faceopt(k, LG, ftype, extra=(), wL=None):
        """per face Sigma_1(a, b): (alpha, beta, rho = 1) minimising max_x w0(p)^k * sup_face v0^k g; returns per-point
        log w0^k, per-face log sup v0^k g (and for each extra weight), the log face condition number and edge flags"""
        nu, nv, nx = sh
        LW_ = (P20L if k == 6 else 0.0) if wL is None else float(wL)
        lW = np.zeros(sh); lF = np.zeros((nu, nv)); lFx = [np.zeros((nu, nv)) for _ in extra]; lkf = np.zeros((nu, nv)); edge = 0; TSEL = np.zeros((nu, nv, 2))
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            lmx, lmn = mvals(c1 + GT1, c2 + GT2, a)
            lw = -(k / 2) * lmn.min(axis=2)
            if ftype == 'past':
                lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else (np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2) + (LW_ * vv[None, :]), axis=1) - (LW_ * vv[None, :])))
            else:
                lf = np.broadcast_to(((k / 2) * lmx[:, 0, :] + LG[a][0][None]).max(axis=1)[:, None], lw.shape)
            ib = np.argmin(lw + lf, axis=0)
            for b in range(nv):
                t1 = c1 + GT1[ib[b]] + GF1; t2 = c2 + GT2[ib[b]] + GF2
                vs = slice(0, b + 1) if ftype == 'past' else slice(None)
                lmx2, lmn2 = mvals(t1, t2, a)
                lwb = -(k / 2) * lmn2[:, b, :].min(axis=1)
                if ftype == 'past':
                    lfb = ((k / 2) * lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1] + np.reshape(-(LW_ * (vv[b] - vv[_lo(b):b + 1])), (1, -1, 1))).max(axis=(1, 2))
                else:
                    lfb = ((k / 2) * lmx2[:, 0, :] + LG[a][0][None]).max(axis=1)
                j = int(np.argmin(lwb + lfb)); TSEL[a, b, 0] = t1[j]; TSEL[a, b, 1] = t2[j]
                if abs(GT1[ib[b]]) >= 5.99 or abs(GT2[ib[b]]) >= 5.99:
                    edge += 1
                lW[a, b] = -(k / 2) * lmn2[j, b, :]
                lF[a, b] = lfb[j]
                for e_, LGx in enumerate(extra):
                    lFx[e_][a, b] = (((k / 2) * lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1] + np.reshape(-(LW_ * (vv[b] - vv[_lo(b):b + 1])), (-1, 1))).max() if ftype == 'past'
                                     else ((k / 2) * lmx2[j, 0, :] + LGx[a][0]).max())
                fs = slice(0, b + 1)
                lkf[a, b] = 0.5 * (lmx2[j, fs, :].max() - lmn2[j, fs, :].min())
        FACE_LAST[0] = TSEL
        return lW.ravel(), lF, lFx, lkf, edge
    def face4opt():
        """level 4, face Sigma_1(t, v*): minimise [w0^6 R^1.5]_t [v0^6 R^-3]_t^(1/2) [v0^6 R^-3 max(..)]_t^(1/2), scaled so w0 >= 1"""
        nu, nv, nx = sh
        R3 = RS_(R ** -3); R15 = RS_(R ** 1.5); mx3 = RS_(np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2)); mx2 = RS_(np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2))
        out = {k_: np.zeros(nu) for k_ in ('x3', 'x4', 'mt', 't3', 't2', 'v6', 'v4', 'kf', 't30', 't31')}
        A30 = RS_(1 + 18 * Ddg ** 2); A31 = RS_(2 * dgam ** 2)
        out['m_nodes'] = np.zeros(sh); out['v6R3'] = np.zeros(sh); out['v4R3'] = np.zeros(sh)    # SCOPE-H: v4R3
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            def obj(t1, t2):
                lmx, lmn = mvals(t1, t2, a, pt=False)
                o = ((-3 * lmn + np.log(R15[a])[None]).max(axis=(1, 2)) + 0.5 * (3 * lmx + np.log(R3[a])[None]).max(axis=(1, 2))
                     + 0.5 * (3 * lmx + np.log(R3[a] * mx3[a])[None]).max(axis=(1, 2)))
                return o, lmx, lmn
            o, _, _ = obj(c1 + GT1, c2 + GT2); i = int(np.argmin(o))
            o2, lmx, lmn = obj(c1 + GT1[i] + GF1, c2 + GT2[i] + GF2); j = int(np.argmin(o2))
            lmx, lmn = lmx[j], lmn[j]
            sc = lmn.max(); lmx = lmx - sc; lmn = lmn - sc                       # w0 >= 1 on the face
            out['x3'][a] = np.exp((3 * lmx + np.log(R3[a])).max()); out['x4'][a] = np.exp((4 * lmx + np.log(R3[a])).max())
            out['mt'][a] = np.exp((-3 * lmn + np.log(R15[a])).max()); out['m_nodes'][a] = np.exp(-3 * lmn + np.log(R15[a])); out['v6R3'][a] = np.exp(3 * lmx + np.log(R3[a]))
            out['t3'][a] = np.exp((3 * lmx + np.log(R3[a] * mx3[a])).max()); out['t2'][a] = np.exp((2 * lmx + np.log(R3[a] * mx2[a])).max())
            out['v6'][a] = np.exp(3 * lmx.max()); out['v4'][a] = np.exp(2 * lmx.max()); out['kf'][a] = np.exp(0.5 * (lmx.max() - lmn.min()))
            out['t30'][a] = np.exp((3 * lmx + np.log(R3[a] * A30[a])).max()); out['t31'][a] = np.exp((3 * lmx + np.log(R3[a] * A31[a])).max())
            out['v4R3'][a] = np.exp(2 * lmx + np.log(R3[a]))                                  # SCOPE-H
        return out
    def famLM(TS_, k_):
        """G0v: per face (a, b) its form TS_[a, b]: LM[a, b, q, x] = (k/2) log lmax at the leaf q, LWp[a, b, x] = -(k/2) log lmin at the leaf b"""
        nu_, nv_, nx_ = sh; LM_ = np.empty((nu_, nv_, nv_, nx_)); LWp_ = np.empty((nu_, nv_, nx_)); ib_ = np.arange(nv_)
        for a_ in range(nu_):
            lmx_, lmn_ = mvals(TS_[a_, :, 0], TS_[a_, :, 1], a_)
            LM_[a_] = (k_ / 2) * lmx_; LWp_[a_] = -(k_ / 2) * lmn_[ib_, ib_, :]
        return LM_, LWp_
    t0f = time.time()
    gS = RS_(np.log(R ** -3 * ((1 + 8 * Ddg ** 2) / (2 * O2 * zlb) + 2 * kk1)))
    lW_CS, lF_CS, _, lkf_CS, ed1 = faceopt(4, gS, 'past')
    CS_E = np.sqrt(6 * CE[2] * np.exp(lW_CS + np.repeat(lF_CS[:, :, None], sh[2], axis=2).ravel()))
    lW_S0, lF_S0, _, _, ed2 = faceopt(4, np.zeros(sh), 'Sa')
    C00_E = np.sqrt(86 * np.pi ** 2 * 6 * CE[2] * np.exp(lW_S0 + np.repeat(lF_S0[:, :, None], sh[2], axis=2).ravel()))
    F4 = face4opt()
    lW_p, lF_p, _, lkf_p, _ = faceopt(4, np.zeros(sh), 'past')
    # seed condition numbers (computed): pointwise at the point's own seed, and over the face with the seed at its tip
    lmx_s = []; lkseed = np.zeros(sh)
    for a in range(sh[0]):
        for b in range(sh[1]):
            lmx_, lmn_ = mvals(SEED1[a, b], SEED2[a, b], a, pt=False)
            lkseed[a, b] = 0.5 * (lmx_[0, b] - lmn_[0, b])
    lkfseed = np.zeros(sh[:2])
    for a in range(sh[0]):
        for b in range(sh[1]):
            lmx_, lmn_ = mvals(np.array([np.median(SEED1[a, b])]), np.array([np.median(SEED2[a, b])]), a, pt=False)
            lkfseed[a, b] = 0.5 * (lmx_[0, :b + 1].max() - lmn_[0, :b + 1].min())
    KAPPA = dict(point_seed_max=float(np.exp(lkseed.max())), point_seed_med=float(np.exp(np.median(lkseed))),
                 face_seed_max=float(np.exp(lkfseed.max())), face_seed_med=float(np.exp(np.median(lkfseed))),
                 face_opt_CS_max=float(np.exp(lkf_CS.max())), face_opt_CS_med=float(np.exp(np.median(lkf_CS))), face_opt_pure_max=float(np.exp(lkf_p.max())), face_opt_pure_med=float(np.exp(np.median(lkf_p))),
                 face4_max=float(F4['kf'].max()), face4_med=float(np.median(F4['kf'])), edges=ed1 + ed2,
                 merged_w4v4_max=float(np.log10((w2.reshape(sh) ** 2 * cummax_v((v2 ** 2).reshape(sh))[:, :, None]).max())),
                 E_w4v4_max=float(np.log10(np.exp(lW_p.reshape(sh) + np.repeat(lF_p[:, :, None], sh[2], axis=2)).max())),
                 merged_w4v4_med=float(np.log10(np.median(w2.reshape(sh) ** 2 * cummax_v((v2 ** 2).reshape(sh))[:, :, None]))),
                 E_w4v4_med=float(np.log10(np.median(np.exp(lW_p.reshape(sh) + np.repeat(lF_p[:, :, None], sh[2], axis=2))))),
                 CS_ratio=float(np.log10(np.max(CS_E) / np.max(CS))), C00_ratio=float(np.log10(np.max(C00_E) / np.max(C00))))
    print('[%s] u* %.2f E faces %.0f s: kappa %s' % (TAG, ust, time.time() - t0f, {k_: round(v_, 3) for k_, v_ in KAPPA.items()}), flush=True)
    row['kappa'] = KAPPA
    if os.environ.get('P21DIAG') == '1':
        print('P21DIAG exit', flush=True); sys.exit(0)

    # ---------------- G0h: P-GRD5 (sec:tl5-hfv) ----------------
    THETAS = [float(x) for x in os.environ.get('G0H_THETAS', '0,0.25,0.5,0.75,1').split(',')]
    TH2 = [float(x) for x in os.environ.get('G0H_TH2', '0.003,0.01,0.03,0.1,0.2,0.3,0.5').split(',')]
    RBUD = [float(x) for x in os.environ.get('G0H_R', '0.01,0.03,0.1,0.2').split(',')]
    HYPS = os.environ.get('G0H_HYPS', ',nw').split(',')
    SQ2h = SQ(2) + 0.5
    c1coef = float((np.minimum(c, KAP) / (c + KAP)).min()) / SQ2h          # cap on Sigma_1 per unit vartheta_1
    c2coef = float((KAP * c / (1 + KAP * c)).min()) / SQ2h                # cap on Sigma_2 per unit vartheta_2
    if os.environ.get('P23TH', '0') == '1':                                # P-GRD23: the sharp constant of the quasilinear term
        c1coef = float((2 * c * KAP / (c ** 2 + KAP ** 2)).min()); c2coef = float((2 * KAP * c / (1 + (KAP * c) ** 2)).min())
    PAIRS = []
    for t2 in TH2:
        t1m = max(float(os.environ.get('G0L_T1F', '1e-3')), min(0.95, t2 * c2coef / c1coef))
        PAIRS.append((t1m, t2)); PAIRS.append((t2, t2))
    PAIRS = sorted(set(PAIRS))
    if SH_CST is not None:                                                         # SCOPE-H: the caps with c_* at u*, after PAIRS
        cstar = min(cstar, float(SH_CST)); cs_ = cstar
        if os.environ.get('P23TH', '0') == '1':
            c1coef = min(c1coef, 2 * cs_ * KAP / (cs_ ** 2 + KAP ** 2)); c2coef = min(c2coef, 2 * KAP * cs_ / (1 + (KAP * cs_) ** 2))
        else:
            c1coef = min(c1coef, min(cs_, KAP) / (cs_ + KAP) / SQ2h); c2coef = min(c2coef, KAP * cs_ / (1 + KAP * cs_) / SQ2h)
        print('[SH] SH_CSTAR: c_* %.10g (grid %.10g); Sigma_1 %.10e Sigma_2 %.10e; c_* kappa/2 %.10e' % (cstar, cstar_grid, c1coef, c2coef, cstar * KAP / 2), flush=True)
    Aco = 1 / zlb + 1 / c
    f2old = 2 * O * np.sqrt(1 + Aco)
    f2mask = (c / zlb ** 2 + 1 / zlb) <= 2                                  # lem:tl5-hfv-conv as fixed (c3506861): split only there
    f2o = np.where(f2mask, SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)), f2old); f2i = np.where(f2mask, SQ(2) * O * np.sqrt(1 / Aco + c), f2old)
    P20TH = os.environ.get('P20CONV')                     # P-GRD20 check: the conversion through the parts of the densities
    if P20TH is not None:
        th_ = float(P20TH)
        Ao_ = np.maximum(1 / c, th_ / zlb); Ai_ = np.maximum(1.0, (1 - th_) / zl); s_ = np.sqrt(1 / Ao_ + c / Ai_)
        fo_n = SQ(2) * O * Ao_ * s_; fi_n = SQ(2) * O * Ai_ * s_
        dom_ = (fo_n <= f2o) & (fi_n <= f2i)
        print('[p20] conv theta %g: dominated %.4f; log10 fo/f2o med %.3f min %.3f max %.3f; fi/f2i med %.3f min %.3f max %.3f' % (th_, dom_.mean(),
              np.median(np.log10(fo_n / f2o)), np.log10(fo_n / f2o).min(), np.log10(fo_n / f2o).max(), np.median(np.log10(fi_n / f2i)), np.log10(fi_n / f2i).min(), np.log10(fi_n / f2i).max()), flush=True)
        f2o = np.where(dom_, fo_n, f2o); f2i = np.where(dom_, fi_n, f2i)
    G0V_NW = os.environ.get('G0V_NW')                    # G0v: n per point (lem:tl5-hfj-conv), the rule of weight w
    if G0V_NW is not None:
        w_ = float(G0V_NW)
        NG_ = [0.0, 0.005, 0.01, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
        cand_ = [np.full_like(zl, t_) for t_ in NG_] + [np.clip(zlb / c, 0.0, 1.0)]
        bestJ_ = (np.zeros_like(zl) if SL_NWF else np.full_like(zl, np.inf)); fo_b = f2o.copy(); fi_b = f2i.copy(); nsel_ = np.full_like(zl, -1.0)
        for n_ in cand_:
            Ao_ = np.maximum(1 / c, n_ / zlb); Ai_ = np.maximum(1.0, (1 - n_) / zl); s_ = np.sqrt(1 / Ao_ + c / Ai_)
            fo_n = SQ(2) * O * Ao_ * s_; fi_n = SQ(2) * O * Ai_ * s_
            dom_ = (fo_n <= f2o) & (fi_n <= f2i)
            J_ = (1 - w_) * np.log(fo_n / f2o) + w_ * np.log(fi_n / f2i)
            m_ = (J_ < bestJ_) if SL_NWF else (dom_ & (J_ < bestJ_))
            bestJ_ = np.where(m_, J_, bestJ_); fo_b = np.where(m_, fo_n, fo_b); fi_b = np.where(m_, fi_n, fi_b); nsel_ = np.where(m_, n_, nsel_)
        qq9_ = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)]
        NREC = dict(w=w_, dom_frac=float((nsel_ >= 0).mean()), n_q=qq9_(np.where(nsel_ >= 0, nsel_, np.nan)[nsel_ >= 0]) if (nsel_ >= 0).any() else None,
                    fo_fall_q=qq9_(np.log10(fo_b / f2o)), fi_fall_q=qq9_(np.log10(fi_b / f2i)))
        print('[G0v] n rule w %g: dominated %.4f; n quantiles %s; log10 fo/f2o %s; fi/f2i %s' % (w_, NREC['dom_frac'], NREC['n_q'],
              ' '.join('%.3f' % z_ for z_ in NREC['fo_fall_q']), ' '.join('%.3f' % z_ for z_ in NREC['fi_fall_q'])), flush=True)
        f2o = fo_b; f2i = fi_b
    if os.environ.get('G0V_KBSPLIT', '0') == '1':        # G0v price (hypothetical upper figure): every monomial of K^D through D_g alone:
        # 2 O^2 D_g^2 <= (1/c) e_o + e_i, so the Cauchy-Schwarz pairs with k_o = 1/c and any k_i' in [1, 1/z]; per point the best by the
        # rule's objective (with the n rule's pair among the candidates), taken where both entries are at most the old pair
        wS_ = float(G0V_NW) if G0V_NW is not None else 0.0; f2o0_ = SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)) * 0 + np.where(f2mask, SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)), f2old); f2i0_ = np.where(f2mask, SQ(2) * O * np.sqrt(1 / Aco + c), f2old)
        JS_ = (1 - wS_) * np.log(f2o / f2o0_) + wS_ * np.log(f2i / f2i0_); nS_ = 0
        for q_ in np.linspace(0.0, 1.0, 21):
            ki_ = np.maximum(1.0, 1 / zl) ** q_; s_ = np.sqrt(c + c / ki_); fo_s = SQ(2) * O * (1 / c) * s_; fi_s = SQ(2) * O * ki_ * s_
            dom_s = (fo_s <= f2o0_) & (fi_s <= f2i0_); J_ = (1 - wS_) * np.log(fo_s / f2o0_) + wS_ * np.log(fi_s / f2i0_); m_ = dom_s & (J_ < JS_)
            JS_ = np.where(m_, J_, JS_); f2o = np.where(m_, fo_s, f2o); f2i = np.where(m_, fi_s, f2i); nS_ = nS_ + int(m_.sum())
        print('[G0v] k_B split price (w %g): updates %d; log10 fi/f2i_old median %.3f, fo/f2o_old median %.3f' % (wS_, nS_, np.median(np.log10(f2i / f2i0_)), np.median(np.log10(f2o / f2o0_))), flush=True)
    if G0V_NW is not None: row['nrule'] = NREC
    row['caps'] = dict(c1coef=c1coef, c2coef=c2coef, cstar_kap_half=float(cstar * KAP / 2), pairs=PAIRS, f2mask_frac=float(f2mask.mean()),
                       f2o_ratio_max=float(np.log10((f2o / f2old).max())), f2o_ratio_min=float(np.log10((f2o / f2old).min())), f2i_ratio_min=float(np.log10((f2i / f2old).min())))
    print('[%s] u* %.2f: cap per unit vartheta: Sigma_1 %.3e Sigma_2 %.3e; c_* kappa/2 %.2e; %d pairs' % (TAG, ust, c1coef, c2coef, cstar * KAP / 2, len(PAIRS)), flush=True)
    RULE = os.environ.get('G0H_RULE') == '1'
    WSHARP = os.environ.get('G0I_W', '1') == '1'
    CRS = [float(x) for x in os.environ.get('G0H_CR', '1,0.1,0.01,0.001').split(',')]
    SPLITS = [float(x) for x in os.environ.get('G0H_SPLIT', '0.5,0.3,0.1,0.03,0.01,0.003,0.001').split(',')]
    RBEST, RBEST2 = {}, {}
    PFRONT = []                                                   # PREFLIGHT patch 7
    def _pf_prune(L_):
        L_.sort(key=lambda p: (-p[0], -p[1])); o_ = []; b_ = -1e300
        for p in L_:
            if p[1] > b_ + 1e-12: o_.append(p); b_ = p[1]
        return o_
    XFIX = float(os.environ['G0K_XFIX']) if os.environ.get('G0K_XFIX') else None
    ZON = os.environ.get('G0L_Z', '1') == '1'                     # thm:tl5-hfz (else thm:tl5-hfy, G0k)
    REOPT = os.environ.get('G0L_REOPT', '1') == '1'               # also the face weights optimised for C_1^z (per face the better)
    W301 = os.environ.get('G0L_W301', '0') == '1'                 # hypothetical: sqrt 301 x^z, sqrt 7 only on rho and eta0 parts of krec
    NL2 = os.environ.get('G0L_NL2', '0') == '1'                   # hypothetical: the nonlinear part absorbed in l2 over the words
    AAF = float(os.environ.get('G0L_AA', repr(SQ(43 / 2))))       # a_A <= AAF alpha (sqrt(43/2) proved; 1 the hypothetical floor)
    # ---- G0m: P-GRD10 (sec:tl5-hfp) ----
    PON = os.environ.get('G0M_P', '1') == '1'
    SBLIST = [float(x_) for x_ in os.environ['G0M_SB'].split(',')] if os.environ.get('G0M_SB') else SBLIST
    SHARP = PON and os.environ.get('G0M_SHARP', '1') == '1'       # C^sharp^2 in place of 6 C_(E,r)^2
    FAM = PON and os.environ.get('G0M_FAM', '1') == '1'           # the seven fields (and the words of each length) as one family
    SPLITC = PON and os.environ.get('G0M_SPLITC', '1') == '1'     # C_1 = min(C_1^U, C_1^D + C_1^J)
    ZPR = PON and os.environ.get('G0M_ZP', '1') == '1'            # z' through l2 sums over the fields
    MU1 = (not PON) or os.environ.get('G0M_MU1', '0') == '1'      # (1 + w'^1/2)^2 in place of (mu^1/2 + w'^1/2)^2 (G0l)
    TT = PON and os.environ.get('G0M_TT', '1') == '1'             # the factor T(y) on the parts with rho and eta0
    TLIN = os.environ.get('G0M_TLIN', '0') == '1'                 # reading: the bootstrap's rho/eta0 parts at level 4 under lem:tl5-hfs-linfty
    SMQ = os.environ.get('G0M_SMQ', '0') == '1'                   # hypothetical: S_M with the weighted constants as well (its E_g part x q)
    UON = PON and os.environ.get('G0N_U', '1') == '1'             # thm:tl5-hfu (P-GRD11): S_M^u, r_M^u, eps_M^u
    CAPF = float(os.environ.get('G0N_CAPF', '1'))                 # hypothetical: the cap s_(theta,v) times CAPF
    YS = [float(s_) for s_ in os.environ.get('G0M_YS', '0,0.25,0.5,0.625,0.75,0.875,1').split(',')] if PON else [0.0]
    import ceq
    DON = PON and os.environ.get('G0O_D', '1') == '1'             # lem:tl5-hfd-leaf: C_(E,0)(y) for every rank
    DWS = PON and os.environ.get('G0O_W', '1') == '1'             # lem:tl5-hfd-words: the type-D monomials summed over the words
    RK = (lambda r_: 0) if DON else (lambda r_: r_)
    LON = PON and os.environ.get('G0P_L', '1') == '1'             # thm:tl5-hfe (P-GRD13)
    U0ON = LON and os.environ.get('G0P_U0', '1') == '1'           # u_0 in C_S
    U1ON = LON and os.environ.get('G0P_U1', '1') == '1'           # u_1 in the first-order steps
    UMON = LON and os.environ.get('G0P_UM', '1') == '1'           # u_M in the Y_1 step of S_M
    RHON = LON and os.environ.get('G0P_RHO', '1') == '1'          # c^rho in epsilon's coefficient of rho
    UFAM = int(os.environ.get('G0P_U1N', '7'))                    # the family whose bracket sets u_1
    U1S = float(os.environ.get('G0P_U1S', '1'))                   # u_1 scaled (a check that the pointwise choice is the best)
    CON1 = LON and os.environ.get('G0Q_Y', '1') == '1'             # lem:tl5-hfc-cont: s_* with Y_c
    CON2 = LON and os.environ.get('G0Q_G1', '1') == '1'            # lem:tl5-hfc-h: g1 C_S, g1 C_(0,0)
    KRC1 = float(os.environ.get('G0Q_KRC1', '1'))                  # hypothetical: the term k_sharp K_rec C_1^Gamma of k_rec^p scaled
    RF_ZERO = LON and os.environ.get('G0R_ZERO', '1') == '1'       # lem:tl5-hff-zero: C_S^f through the shorter words
    RF_H = LON and os.environ.get('G0R_H', '1') == '1'             # lem:tl5-hff-zero: C_S^h with its own leaf weight y0^h (else y0^h = y0)
    RF_ROUTE = LON and os.environ.get('G0R_ROUTE', '1') == '1'     # lem:tl5-hff-rho: route (r) at N >= 6, option (b)
    RF_MPC1 = float(os.environ.get('G0R_MPC1', '1')); RF_MPCS = float(os.environ.get('G0R_MPCS', '1'))   # hypothetical: M_p's parts scaled
    N17 = LON and os.environ.get('G0S_N17', '1') == '1'             # G0s: P-GRD17 (sec:tl5-hfn) at N >= 6
    S_C1K = float(os.environ.get('G0S_C1K', '1')); S_KS = float(os.environ.get('G0S_KS', '1')); S_C1E = float(os.environ.get('G0S_C1E', '1'))
    S_K3S = float(os.environ.get('G0S_K3S', '1')); S_S1M = float(os.environ.get('G0S_S1M', '1')); S_K1W = os.environ.get('G0S_K1W', '0') == '1'
    _dg = os.environ.get('G0S_DG', '')
    S_DG = tuple(float(v_) for v_ in _dg.split(',')) if _dg else None   # (t1, t2, x): the full round-17 diagnostic at that pair and level
    T_FACE = LON and os.environ.get('G0T_FACE', '1') == '1'          # G0t switch 1: K_rec^r at the face points (lem:tl5-hfr-face)
    T_SPLIT = LON and os.environ.get('G0T_SPLIT', '1') == '1'        # G0t switch 2: the split at p (lem:tl5-hfr-fam, -low, eq:tl5-hfr-krec)
    T_UFIX = float(os.environ['G0T_UFIX']) if os.environ.get('G0T_UFIX') else None
    T_UMODE = os.environ.get('G0T_UMODE', 'min')
    T_UDV = int(os.environ.get('G0T_UDV', '24'))
    T_CP0S = float(os.environ.get('G0T_CP0S', '1'))                  # hypothetical: C_P^0 scaled wherever it enters (its price)
    T_UWIDE = os.environ.get('G0T_UWIDE', '0') == '1'                # hypothetical: upsilon in [7^-3, 7^3] at N >= 6 (the price of the range [1/7, 7])
    T_U1R = os.environ.get('G0T_U1R', '0') == '1'                    # variant: u_1 := (Y/X)^(1/2) of the bracket with index r
    _ua = os.environ.get('G0U_A', '1'); _ub = os.environ.get('G0U_B', '1')
    U_A1 = LON and os.environ.get('G0U_A1', _ua) == '1'; U_A0 = LON and os.environ.get('G0U_A0', _ua) == '1'    # G0u route A: transport through the product
    U_B1 = LON and os.environ.get('G0U_B1', _ub) == '1'; U_B0 = LON and os.environ.get('G0U_B0', _ub) == '1'    # G0u route B: the two parts of the densities
    U_W1 = os.environ.get('G0U_W1', 'reb'); U_W0 = os.environ.get('G0U_W0', 'reb')
    U_W1F = None if U_W1 == 'reb' else float(U_W1); U_W0F = None if U_W0 == 'reb' else float(U_W0)
    U_U1RF = os.environ.get('G0U_U1RF', '1') == '1'
    U_GEN = os.environ.get('G0U_GEN', '0') == '1'
    U_SFS = float(os.environ.get('G0U_SFS', '1'))                    # hypothetical: S_F scaled in the closing (its price)
    U_KAP1 = float(os.environ.get('G0U_KAP1', '1')); U_KAP0 = float(os.environ.get('G0U_KAP0', '1'))   # hypothetical: the per-leaf condition factor
    U_EXACT = (not U_A1) and (not U_B1) and U_W1F == 1.0 and not U_GEN          # first order exactly G0t's code path
    U_EXACT0 = (not U_A0) and (not U_B0) and U_W0F == 1.0 and not U_GEN         # zeroth order exactly G0t's code path
    print('[G0u] A1 %s A0 %s B1 %s B0 %s W1 %s W0 %s U1RF %s GEN %s SFS %g KAP %g/%g exact %s/%s' % (U_A1, U_A0, U_B1, U_B0, U_W1, U_W0, U_U1RF, U_GEN, U_SFS,
          U_KAP1, U_KAP0, U_EXACT, U_EXACT0), flush=True)
    assert not (T_SPLIT and S_K1W)
    TGH = [float(x_) for x_ in os.environ.get('G0R_TGH', '1,0.5,0.3,0.2,0.1,0.05,0.03,0.02,0.01,3e-3,1e-3,1e-4,1e-6,1e-8').split(',')]
    def rf_u(XS_, D2_, kk1_, m_, t_, cc_, mode):
        # G0r: the brackets of C_S^f and C_S^h (without R^-3) at one u_0 per point. mode 'mm': u_0 minimising
        # max(g_f, cc g_h) on a log grid, refined, with the old u_0 and the C_S^f optimum among the candidates;
        # 'u1': the old u_0 = (Y/X)^(1/2); 'f' / 'h': each bracket at its own optimum (diagnostic only)
        a1 = XS_; b1 = 8 * D2_ * XS_ + 2 * kk1_
        W1 = lambda u_: a1 * u_ + b1 / u_
        W2f = lambda u_: np.maximum(6 * m_ * u_ + (48 * m_ * D2_ + 2 * kk1_) / u_, 7 * m_ * u_ + 56 * m_ * D2_ / u_)
        W2h = lambda u_: np.maximum(6 * m_ * u_ + (48 * m_ * D2_ + 2 * kk1_) / u_, (6 * m_ + t_ * a1) * u_ + (48 * m_ * D2_ + t_ * b1) / u_)
        gf = (lambda u_: np.minimum(W1(u_), W2f(u_))) if RF_ZERO else W1
        gh = (lambda u_: np.minimum(W1(u_), W2h(u_))) if RF_H else W1
        u1 = np.sqrt(b1 / a1)
        if mode == 'u1':
            return u1, gf(u1), gh(u1)
        obj = {'mm': lambda u_: np.maximum(gf(u_), cc_ * gh(u_)), 'f': gf, 'h': gh}[mode]
        u2 = np.sqrt((48 * m_ * D2_ + 2 * kk1_) / (6 * m_))
        best = obj(u1); bl = np.log(u1)
        o_ = obj(u2); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, np.log(u2), bl)
        lo = np.log(np.minimum(u1, u2)) - 2.0; hi = np.log(np.maximum(u1, u2)) + 2.0; n_ = 121
        for i_ in range(n_):
            lu = lo + (hi - lo) * i_ / (n_ - 1); o_ = obj(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
        st = (hi - lo) / (n_ - 1); bl0 = bl.copy()
        for i_ in range(41):
            lu = bl0 + st * (i_ - 20) / 20; o_ = obj(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
        u_ = np.exp(bl)
        return u_, gf(u_), gh(u_)
    def W1old(u_, XS_, D2_, kk1_):
        return XS_ * u_ + (8 * D2_ * XS_ + 2 * kk1_) / u_
    def bestface(cands):
        M_ = np.stack([np.asarray(c_).reshape(sh) for c_ in cands])
        k_ = np.argmin(M_.max(axis=3), axis=0)
        return np.take_along_axis(M_, k_[None, :, :, None], axis=0)[0].ravel(), np.bincount(k_.ravel(), minlength=len(cands)) / k_.size
    CSH = {r_: ceq.C2(RK(r_), 1.0, 1.0, 80000) for r_ in (2, 3, 4)}
    FR = {r_: (math.sqrt(CSH[r_] / (6 * CE[r_])) if SHARP else 1.0) for r_ in (2, 3, 4)}
    QY = {}
    for mu_ in MUS:
        for s_ in YS:
            y0_, y1_ = mu_ ** (-2 * s_), mu_ ** (-s_)
            QY[(mu_, s_)] = (math.sqrt(ceq.C2(RK(2), y0_, y1_, 80000) / CSH[2]), math.sqrt(ceq.C2(RK(3), y0_, y1_, 80000) / CSH[3]),
                             math.sqrt(ceq.C2(RK(4), y0_, y1_, 80000) / CSH[4]))
    if P21S or P21X:
        P21F3 = float(p21fac(3, max(MUS)).max()); P21F2 = float(p21fac(2, max(MUS)).max())
        CSH = {2: CSH[2] * P21F2 ** 2, 3: CSH[3] * P21F3 ** 2, 4: CSH[4] * P21F3 ** 2}
        FR = {r_: (math.sqrt(CSH[r_] / (6 * CE[r_])) if SHARP else 1.0) for r_ in (2, 3, 4)}
        P21HF = lambda t_: float(p21fac(2, max(MUS), t_).max()) / P21F2
        row['p21f'] = dict(F3=P21F3, F2=P21F2)
    row['qy'] = {'%g|%g' % k_: v_ for k_, v_ in QY.items()}; row['fr'] = FR
    ZT = {1: 1.41, 2: 0.93}[SEED]                                  # sup |nabla T| (G0b gradZ.py); the six rotations at DZ1
    if DZ_ZT is not None: ZT = DZ_ZT                                                          # DZ-FIX: PROVED (zt, ztpt) or sampled (ztgrid)
    TLEV = np.exp(np.linspace(math.log(1e-3), math.log(1e4), 57))
    def tidx(arr, t_):
        k_ = int(np.searchsorted(TLEV, t_ * (1 - 1e-12)))
        return arr[k_] if k_ < len(TLEV) else arr[-1] * t_ / TLEV[-1]
    def tidxl(arr, t_):
        k_ = int(np.searchsorted(TLEV, t_ * (1 - 1e-12)))
        return arr[k_] if k_ < len(TLEV) else arr[-1] + math.log(t_ / TLEV[-1])
    def YQ(mu_, nu_, s_):
        q2_, q3_ = QY[(mu_, s_)][:2]; y0_, y1_ = mu_ ** (-2 * s_), mu_ ** (-s_)
        T_ = math.sqrt((nu_ ** 2 * y0_ + 6 * nu_ * y1_ + 36) / 43) if TT else 1.0
        Tl = math.sqrt((y0_ + 6 * y1_ + 36) / 43) if (TT and TLIN) else T_
        qm = max(q2_, q3_)
        return qm, q3_ * Tl, qm * Tl, q3_ * T_, qm * T_
    for N in NLIST:
        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)
        al = COUPL_AL[0]
        Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)
        if 'dz2' in DZ_PATCH: DZ2 = ex['DZ2P']                                               # DZ-FIX
        elif 'dz2max' in DZ_PATCH: DZ2 = np.maximum(ex['DZ2P'], DZ2)
        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
        K0 = (SQ(3) + 8 / 3) * Krec
        Kz = K0 * SQ(7) * (3 * DZ1 + 2 * DZ2)
        alph = [SQ(2) * np.max(np.array(a[:j + 1]), axis=0) for j in range(N)]
        k1j_old = [1.2 * (K0 + Kz + r0 + (4 / 3) * alph[j]) for j in range(N)]
        # ---- G0l: P-GRD9 (sec:tl5-hfz) ----
        HMAX = min(float(cstar * KAP / 2), max(min(t1_ * c1coef, t2_ * c2coef) for (t1_, t2_) in PAIRS))   # >= s1^v in every row
        PF_REC['HMAX_list'] = HMAX
        if os.environ.get('PF_HMAX'): HMAX = float(os.environ['PF_HMAX'])                     # PREFLIGHT (c)
        PF_REC['HMAX'] = HMAX
        if ZON:
            KS = math.sqrt(1 + (2 + SQ(2) * HMAX) ** 2 / (1 - HMAX) ** 2); FH = 1 / (1 - HMAX)          # k_sharp(h), (1 - h)^-1
            RS = FH * (2 * ex['Rc'] + ex['C1']); FA = FH; F2 = FH; CRC = 2.0                         # r_sharp/(1 - h); 2 (k2^z)^2
        else:
            KS = 1.2 * (SQ(3) + 8 / 3); RS = 1.2 * r0; FA = 1.6; F2 = 1.6; CRC = 8.0
        KSK = KS * Krec; DZf = SQ(7) * (3 * DZ1 + 2 * DZ2)
        KT2R = (1 + HMAX / SQ(2)) / (1 - HMAX) ** 2                                     # k_tr^2
        aT8 = (KS ** 2 - 3 * KT2R) / nX ** 2; bR8 = (KS ** 2 - KT2R) / q['lamM']
        KRR = np.sqrt((aT8 + bR8) / 2 + np.sqrt((aT8 - bR8) ** 2 / 4 + 3 * KT2R ** 2 / (nX ** 2 * q['lamM'])))    # K_rec^r (closed form)
        if T_FACE or T_SPLIT:
            assert ZON and np.all(KRR <= KSK * (1 + 1e-12)), 'K_rec^r > k_sharp K_rec'
        row.setdefault('krr', {})['%d' % N] = dict(med=float(np.median(KRR / KSK)), min=float((KRR / KSK).min()), max=float((KRR / KSK).max()),
                                                   T_frac=float((1 / nX >= 1 / np.sqrt(q['lamM'])).mean()), HMAX=HMAX, KS=KS, KT2=KT2R)
        z1p = 3 * (np.sqrt if DZ_PTZ else math.sqrt)(ZT ** 2 + 6 * DZ1 ** 2) if ZPR else SQ(7) * 3 * DZ1         # frak z_1'
        z2p = SQ(7) * 2 * DZ2                                                          # frak z_2' (no per-field D^2 Z: the sqrt 7 bound)
        DZP = np.sqrt(z1p ** 2 + z2p ** 2) if ZPR else DZf                              # frak z'
        k1j = [KSK * (1 + DZP) + RS + FA * alph[j] for j in range(N)]
        k1 = k1j[N - 1]
        q1 = np.max(np.array(b[:N]), axis=0); k2 = F2 * q1
        xp0 = np.maximum(q['pi_T'], q['pi_E'])
        rD = np.clip(q['dpi'] / np.maximum(q['pitot'] * GQr[1], 1e-30), 0.3, 3.0)
        X_ = lambda s: xp0 * GXr[s]
        Lk = [np.zeros_like(c)]
        for k in range(1, N + 1):
            Lk.append(np.maximum(Lk[-1], np.maximum.reduce([X_(k - 1), 1.5 * rD * X_(k), 1.5 * rD ** 2 * X_(k + 1)])))
        LR = [ex['HS']] + [3 * rD ** 2 * X_(k + 1) + 2 * ex['HS'] * X_(k - 1) for k in range(1, N + 1)]
        L2 = Lk[2]
        Mm = lambda m: sum(7 ** j for j in range(m + 2))
        mP = min(1, N - 4)
        f0 = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c); f1 = kap0 + 0.5 * nX * ex['C0']
        thl = THETAS if N == 4 else ([1.0] if PON else [0.0, 1.0])   # N >= 6: options (a), (b) of def:tl5-hft-constants (P: (b) only)
        NUS = sorted(set([mu ** th for mu in MUS for th in thl] + list(MUS)))
        def k1weighted(nu):
            sq = math.sqrt(nu); alphm = []; alphk = []
            for j in range(N):
                cand = [sum(nu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
                if SL_K1L2:                                                   # SCOPE-L: the same-level part of one row in l^2 over Z
                    candk = [c_ - (1 - 1 / SQ(7)) * nu ** 0.5 * al[jp][jp] for jp, c_ in enumerate(cand)]
                    alphk.append(SQ(2) * np.max(np.array(candk), axis=0))
            ALM[nu] = alphm[N - 1]; ALM2[nu] = alphm[min(2, N - 1)]
            for jm_, DT_, DL_ in ((N - 1, SLT, SLL), (min(2, N - 1), SLT2, SLL2)):   # SCOPE-L: same-level part per row length; the rest
                DT_[nu] = [nu ** 0.5 * al[jp][jp] for jp in range(jm_ + 1)]
                DL_[nu] = np.max(np.array([sum((nu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp)), 0 * al[0][0]) for jp in range(jm_ + 1)]), axis=0)
            if SL_K1L2:
                alphm = alphk
            return [KSK * (1 + sq * DZP) + sq * RS + FA * alphm[j] for j in range(N)]
        def k1weighted_old(nu):
            sq = math.sqrt(nu)
            return 1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * ALM[nu])
        ALM = {}; ALM2 = {}; SLT = {}; SLL = {}; SLT2 = {}; SLL2 = {}
        K1M = {nu: k1weighted(nu) for nu in NUS}
        SLA = {}
        def aAf(mu_, n_, fam2=False):                                     # SCOPE-L P15: a_A of a family (n words; fam2: V_2)
            if fam2:
                old_ = SQ(49 / 2) * ALM2[mu_]; DT_, DL_, nn_, mt_ = SLT2[mu_], SLL2[mu_], 49, 14
            else:
                old_ = SQ(43 * n_ / 2) * ALM[mu_]; DT_, DL_, nn_ = SLT[mu_], SLL[mu_], 43 * n_
                b_ = int(round(math.log(n_) / math.log(7))) if n_ > 1 else 1
                mt_ = 12 + (N - 3) if n_ == 1 else 12 + 7 * b_          # one word: k in B at most |B| <= N - 3 times (repeated letters)
            if SL_SCH == 0:
                return SL_AAC * old_
            if SL_SCH == 1:
                top_ = SQ(mt_) * np.max(np.array(DT_), axis=0)
            else:
                top_ = np.max(np.array([DT_[jp] * SQ(mt_ / (7 * jp)) for jp in range(1, len(DT_))]), axis=0)
            new_ = np.minimum(old_, top_ + SQ(nn_) * DL_)
            k_ = (mu_, n_, fam2)
            if k_ not in SLA:
                SLA[k_] = dict(new_over_old_max=float(np.max(new_ / old_)), new_over_old_med=float(np.median(new_ / old_)), top_share_med=float(np.median(SQ(nn_) * np.max(np.array(DT_), axis=0) / old_)))
            return SL_AAC * new_
        K1O = {nu: k1weighted_old(nu) for nu in NUS}
        L2M = {nu: np.maximum(nu * Lk[1], nu ** 1.5 * Lk[2]) for nu in NUS}
        P22NL = os.environ.get('P22NL', '0') == '1'; P22F = os.environ.get('P22F', '1') == '1'; P22NLS = float(os.environ.get('P22NLS', '1'))
        R22 = {}; R22REC = {}; R22Q = {}
        for mu_ in MUS:
            rmax_ = 0.0
            for sb_ in SBLIST:
                Bm_ = C2.Nat(Lk, LR, sb_, mu_); B0_ = C2.Nat(Lk, LR, sb_, 0.0)
                csm_ = [C2.c2(n_, Bm_) + sb_ * C2.c3(n_, Bm_) for n_ in range(N + 1)]
                cs0_ = [C2.c2(n_, B0_) + sb_ * C2.c3(n_, B0_) for n_ in range(N + 1)]
                g1_ = 1 + 2 * sb_
                def bgbar_(k_, B_=Bm_, g1_=g1_):
                    if k_ == 0:
                        return C2.G0C
                    acc_ = 0.0
                    for a_ in C2.compositions(k_):
                        m_ = math.factorial(k_)
                        for ai_ in a_:
                            m_ //= math.factorial(ai_)
                        p_ = 1.0
                        for ai_ in a_:
                            p_ = p_ * B_.L[ai_]
                        acc_ = acc_ + m_ * g1_ ** (len(a_) + 1) * p_
                    return acc_
                cE_ = [(CG.S(n_, 3, [Bm_.lm, Bm_.lm, None]) - 1) + sb_ * (CG.S(n_, 4, [bgbar_, Bm_.lm, Bm_.lm, None]) - C2.G0C) for n_ in range(N + 1)]
                if P22F:
                    cb_ = [math.sqrt(mu_) * csm_[n_] + (1 - math.sqrt(mu_)) * cE_[n_] for n_ in range(N + 1)]
                    partA_ = [1.6 * math.sqrt(mu_) * csm_[j_] for j_ in range(N)]
                    partB_ = [1.6 * (1 - math.sqrt(mu_)) * cE_[j_] for j_ in range(N)]
                else:
                    cb_ = [csm_[n_] - (1 - math.sqrt(mu_)) * cs0_[n_] for n_ in range(N + 1)]
                    partA_ = [1.6 * math.sqrt(mu_) * cs0_[j_] for j_ in range(N)]
                    partB_ = [1.6 * (csm_[j_] - cs0_[j_]) for j_ in range(N)]
                partQ_ = [1.6 * sum(mu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (cb_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]
                k3b_ = np.max(np.array([partA_[j_] + partB_[j_] + partQ_[j_] for j_ in range(N)]), axis=0)
                for th_ in thl:
                    if N == 4:
                        nu_ = mu_ ** th_; Bn_ = C2.Nat(Lk, LR, sb_, nu_)
                        csn_ = [C2.c2(n_, Bn_) + sb_ * C2.c3(n_, Bn_) for n_ in range(N + 1)]
                        k3c_ = 1.6 * np.max(np.array([csn_[j_] + sum(nu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (csn_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                    elif th_ == 0.0:
                        B1_ = C2.Nat(Lk, LR, sb_, 1.0); cs1_ = [C2.c2(n_, B1_) + sb_ * C2.c3(n_, B1_) for n_ in range(N + 1)]
                        k3c_ = 1.6 * np.max(np.array([cs1_[j_] + sum(bl[j_][jj_] * (cs1_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                    else:
                        k3c_ = 1.6 * np.max(np.array([csm_[j_] + sum(mu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (csm_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                    rat_ = float(k3b_.max() / k3c_.max()); rmax_ = max(rmax_, rat_)
                    if N == 4:
                        cEq_ = [(CG.S(n_, 3, [Bn_.lm, Bn_.lm, None]) - 1) + sb_ * (CG.S(n_, 4, [lambda k_, B_=Bn_: bgbar_(k_, B_), Bn_.lm, Bn_.lm, None]) - C2.G0C) for n_ in range(N + 1)]
                        cbq_ = [math.sqrt(nu_) * csn_[n_] + (1 - math.sqrt(nu_)) * cEq_[n_] for n_ in range(N + 1)]
                        k3bq_ = 1.6 * np.max(np.array([cbq_[j_] + sum(nu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (cbq_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                        rq_ = float(k3bq_.max() / k3c_.max()); R22Q[mu_] = max(R22Q.get(mu_, 0.0), rq_)
                    ipb_ = int(np.argmax(k3b_)); jb_ = int(np.argmax(np.array([partA_[j_] + partB_[j_] + partQ_[j_] for j_ in range(N)])[:, ipb_]))
                    R22REC['%g|%g|%g' % (mu_, sb_, th_)] = dict(k3=float(k3c_.max()), k3b=float(k3b_.max()), ratio=rat_, j_at=jb_,
                        A=float(partA_[jb_][ipb_]), B=float(partB_[jb_][ipb_]), Q=float(partQ_[jb_][ipb_]),
                        cs0=[float(np.max(c_)) for c_ in cs0_], cE=[float(np.max(c_)) for c_ in cE_], fine=P22F, csm=[float(np.max(c_)) for c_ in csm_],
                        Qplus1=float(1.6 * sum(mu_ ** ((jb_ - jj_) / 2) * bl[jb_][jj_][ipb_] for jj_ in range(jb_))))
            R22[mu_] = rmax_
        row.setdefault('p22', {})['%d' % N] = dict(R22={'%g' % m_: v_ for m_, v_ in R22.items()}, R22Q={'%g' % m_: v_ for m_, v_ in R22Q.items()}, rec=R22REC, on=P22NL, nls=P22NLS)
        PF_REC['R22_list'] = {'%g' % m_: v_ for m_, v_ in R22.items()}; PF_REC['R22Q_list'] = {'%g' % m_: v_ for m_, v_ in R22Q.items()}
        if os.environ.get('PF_R22'):                                                           # PREFLIGHT (c)
            for m__ in list(R22): R22[m__] = float(os.environ['PF_R22'])
        if os.environ.get('PF_R22Q'):
            for m__ in list(R22Q): R22Q[m__] = float(os.environ['PF_R22Q'])
        R22T3 = (R22Q if N == 4 else R22)
        if os.environ.get('G0W_XZ', '0') == '1':                          # G0w: the containment check (x^z for x^psi, x^psi_q)
            for m__ in list(R22): R22[m__] = 1.0
            for m__ in list(R22Q): R22Q[m__] = 1.0
        print('[%s] P22 R22 %s' % (TAG, {'%g' % m_: round(v_, 5) for m_, v_ in R22.items()}), flush=True)
        R22F = (lambda mu__: P22NLS * (R22[mu__] if P22NL else 1.0))
        g1f = lambda L2_, k1_: R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2_) ** 2 + 4 * dgam ** 2 * (72 * L2_ ** 2 + 8 * (k1_ + 1) ** 2))
        RSr = lambda f: np.asarray(f).reshape(sh)
        rep = lambda F2d: np.repeat(F2d[:, :, None], sh[2], axis=2).ravel()
        t0n = time.time()
        # P-GRD7 (lem:tl5-hfx-c1): C_1^x^2 = 6 C_E3^2 w0^6 sup v0^6 R^-3 k2 ((1 + 18|D dg|^2)(1 + sqrt(w'))^2 + 4|dg|^2 (2 sqrt43 (k1mu + 1) + sqrt(2 w'))^2)
        def wpr(mu):
            return 6 * (2 * mu * Lk[1]) ** 2 + 36 * (4 * mu * Lk[1] + 2 * mu ** 1.5 * Lk[2]) ** 2
        def g1x(mu, k1_):
            wp = wpr(mu)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 4 * dgam ** 2 * (2 * SQ(43) * (k1_ + 1) + np.sqrt(2 * wp)) ** 2)
        XL = sorted(set([float(s_) for s_ in os.environ.get('G0L_XL', '0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.25').split(',')] + ([XFIX] if XFIX is not None else [])))
        L2REC = os.environ.get('G0K_L2', '0') == '1'
        def g1y(mu, k1_, x):
            wp = wpr(mu)
            term = (k1_ + 2 * SQ(43) * x) / (1 - x) if L2REC else SQ(43) * (k1_ + 2 * x) / (1 - x)    # lem:tl5-hfy-abs (or the l2 hypothetical)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 4 * dgam ** 2 * (term + np.sqrt(2 * wp)) ** 2)
        def ell_z(mu, x, nw):
            l0 = K1M[mu][N - 1] + (AAF - 1) * FA * ALM[mu]                      # l0: a_A <= AAF alpha_A^(N-1,mu) (lem:tl5-hfz-words (a))
            if NL2:
                return (l0 + 2 * SQ(nw) * x) / (1 - x)                           # hypothetical: the nonlinear part absorbed over the words
            return l0 + SQ(nw) * x * (K1M[mu][N - 1] + 2) / (1 - x)
        def g1z(mu, x, nw=43):
            wp = wpr(mu); ell = ell_z(mu, x, nw)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 2 * dgam ** 2 * (ell + np.sqrt(2 * wp)) ** 2)
        def g1yold(mu, x):
            wp = wpr(mu); term = SQ(43) * (K1O[mu] + 2 * x) / (1 - x)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 4 * dgam ** 2 * (term + np.sqrt(2 * wp)) ** 2)
        gC1 = (lambda mu, x, nw=43: g1z(mu, x, nw)) if ZON else (lambda mu, x, nw=43: g1y(mu, K1M[mu][N - 1], x))
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS] + [RSr(np.log(g1x(mu, K1M[mu][N - 1]))) for mu in MUS]
        YIDX, YIDX3, YIDXo = {}, {}, {}
        XD = min(XL, key=lambda x_: abs(x_ - 0.05))                               # diagnostic level
        k2p_ = np.maximum(1 / c, 1 / KAP) / (2 * O2)                                 # frak k2' (lem:tl5-hfp-c1)
        def lDJ(mu, x, n, s2=1.0, s3=1.0, rf=False):
            kp = K1M[mu][N - 1]
            K_ = KSK
            if rf:                                                            # G0t: k_1^(D,r) = K_rec^r, k_1^r = K_rec^r (1 + mu^1/2 z') + the rest
                K_ = KRR; kp = kp - KSK * (1 + math.sqrt(mu) * DZP) + KRR * (1 + math.sqrt(mu) * DZP)
            xd_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x      # P-GRD23: 1 - x^psi in the J-parts
            lD = K_ * (1 + P21NL * R22F(mu) * s2 * SQ(43 * n) * x / (1 - xd_))
            lJ = math.sqrt(mu) * (K_ * DZP + RS) + s3 * FA * aAf(mu, n) + P21NL * R22F(mu) * s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - xd_)
            return lD, lJ
        U1C = {}
        def u1w(mu, x):                                                  # u_1 := (Y/X)^(1/2) of the bracket of C_1^(U,l)(family UFAM), >= 1
            if (mu, x) not in U1C:
                wp = wpr(mu); lD, lJ = lDJ(mu, x, UFAM, rf=(T_FACE and T_U1R)); X_ = (math.sqrt(mu) + np.sqrt(wp)) ** 2
                Y_ = 18 * Ddg ** 2 * X_ + 2 * dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2
                U1C[(mu, x)] = np.maximum(1.0, U1S * np.sqrt(Y_ / X_))
            return U1C[(mu, x)]
        def gUDJ(mu, x, n, s2=1.0, s3=1.0, rf=False):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3, rf); m1 = 1.0 if MU1 else math.sqrt(mu)
            u = u1w(mu, x) if U1ON else 1.0
            gU = R ** -3 * kk2 * ((u + 18 * Ddg ** 2 / u) * (m1 + np.sqrt(wp)) ** 2 + 2 * dgam ** 2 / u * (lD + lJ + np.sqrt(2 * wp)) ** 2)
            gD = R ** -3 * k2p_ * (mu * (u + 18 * Ddg ** 2 / u) + 2 * dgam ** 2 / u * lD ** 2)
            gJ = R ** -3 * kk2 * ((u + 18 * Ddg ** 2 / u) * wp + 2 * dgam ** 2 / u * (lJ + np.sqrt(2 * wp)) ** 2)
            return gU, gD, gJ
        k0u_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); kmu_ = np.maximum(k0u_, k2p_)
        WOLD = os.environ.get('G0V_WOLD', '0') == '1'; kmuW_ = np.maximum(1 / (2 * O2 * zlb), k2p_) if WOLD else kmu_                       # G0u: frak k_0, frak k_2^a = max(k_0, k_2') (lem:tl5-hfa-face (c))
        SD_DIR = os.environ.get('SD_DIR', '0') == '1'; SD_U1 = os.environ.get('SD_U1', '1') == '1'
        SD_LEAD = float(os.environ.get('SD_LEAD', '1'))
        assert (not SD_DIR) or (U_B1 and not U_EXACT), 'SD_DIR acts on the route-B integrand'
        SDREC = {}; SDG = dict(max_new_over_old=0.0, ncalls=0)
        def sdY(mu, x, n, s2, s3, rf, wp, km_):
            # SCOPE-D: (k_dir^1/2 + l_D^g k_2'^1/2 + l_J^g (k_2^j)^1/2)^2, the transport term of the direction-resolved step
            kp = K1M[mu][N - 1]; K_ = KSK
            if rf:
                K_ = KRR; kp = kp - KSK * (1 + math.sqrt(mu) * DZP) + KRR * (1 + math.sqrt(mu) * DZP)
            xr_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x      # P-GRD24: X^Theta (lem:tl5-hftheta-rec)
            nl_ = P21NL * s2 * SQ(43 * n) / (1 - xr_)
            if SH_EX1:                                                       # SCOPE-H: x^Pi = x^psi + h (1 - x^psi), no (1 - h)^-1 (r_sharp, couplings)
                lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX * (1 - xr_))
                lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS * (1 - HMAX)) + SD_G1 * s3 * aAf(mu, n)
                       + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (1 - xr_) * (kp - K_)) + dgam * np.sqrt(2 * wp))
            else:
                lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX)
                lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS) + SD_G1 * s3 * FA * aAf(mu, n)
                       + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (kp - K_ + 2 * xr_)) + dgam * np.sqrt(2 * wp))
            a_ = np.sqrt(SD_LEAD * SD_KDIR); b_ = lDg * np.sqrt(k2p_); c_ = lJg * np.sqrt(km_)
            return (a_ + b_ + c_) ** 2, (a_, b_, c_)
        U1N = {}
        def u1n(mu, x):                                                  # G0u: the weight u_1 of the new constants
            if (mu, x) not in U1N:
                if U_W1F is not None:
                    U1N[(mu, x)] = U_W1F * (u1w(mu, x) if U1ON else 1.0)
                else:
                    wp = wpr(mu); lD, lJ = lDJ(mu, x, UFAM, rf=(T_FACE if U_U1RF else (T_FACE and T_U1R))); m1 = 1.0 if MU1 else math.sqrt(mu)
                    if U_B1:
                        X_ = (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmuW_)) ** 2; Y_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmuW_)) ** 2
                        if SD_DIR and SD_U1:
                            Y_ = np.minimum(Y_, sdY(mu, x, UFAM, 1.0, 1.0, (T_FACE if U_U1RF else (T_FACE and T_U1R)), wp, kmuW_)[0])
                    else:
                        X_ = (m1 + np.sqrt(wp)) ** 2; Y_ = dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2
                    v_ = np.sqrt(Y_ / X_) if U_A1 else np.sqrt((18 * Ddg ** 2 * X_ + 2 * Y_) / X_)
                    U1N[(mu, x)] = np.maximum(0.5 if U_A1 else 1.0, U1S * v_)
            return U1N[(mu, x)]
        def gNEW(mu, x, n, s2=1.0, s3=1.0, rf=False):
            # G0u: the first-order integrand with index a (lem:tl5-hfa-c1, eq:tl5-hfa-c1): route B gives one integrand (returned alone),
            # otherwise (U, D, J) as before; route A changes the transport coefficients
            if U_EXACT:
                return gUDJ(mu, x, n, s2, s3, rf)
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3, rf); m1 = 1.0 if MU1 else math.sqrt(mu)
            u = u1n(mu, x)
            cX = ((u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u)) + float(os.environ.get('P20L', '0')) + 6 * P21LG; cY = (1 / u) if U_A1 else (2 / u)
            if U_B1:
                YI_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmu_)) ** 2
                if SD_DIR:
                    YN_, pr_ = sdY(mu, x, n, s2, s3, rf, wp, kmu_)
                    if n == 7 and s2 == 1.0 and s3 == 1.0 and abs(x - XD) < 1e-12 and rf == T_FACE and mu not in SDREC:
                        q_ = lambda a__: [float(np.quantile(a__, p__)) for p__ in (0, 0.1, 0.5, 0.9, 1)]
                        SDREC[mu] = dict(x=x, l10_new_over_old=q_(0.5 * np.log10(YN_ / YI_)), frac_new=float(np.mean(YN_ < YI_)),
                                         lead=q_(pr_[0] / np.sqrt(YN_)), lD=q_(pr_[1] / np.sqrt(YN_)), lJ=q_(pr_[2] / np.sqrt(YN_)),
                                         old_lead=q_(dgam * KRR * np.sqrt(k2p_) / np.sqrt(YI_)))
                    SDG['max_new_over_old'] = max(SDG['max_new_over_old'], float(np.max(YN_ / YI_))); SDG['ncalls'] += 1
                    YI_ = np.minimum(YI_, YN_)
                gQ = R ** -3 * (cX * (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmu_)) ** 2 + cY * YI_)
                return gQ, None, None
            gU = R ** -3 * kk2 * (cX * (m1 + np.sqrt(wp)) ** 2 + cY * dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2)
            gD = R ** -3 * k2p_ * (mu * cX + cY * dgam ** 2 * lD ** 2)
            gJ = R ** -3 * kk2 * (cX * wp + cY * dgam ** 2 * (lJ + np.sqrt(2 * wp)) ** 2)
            return gU, gD, gJ
        NW = ([1, 7] if N == 4 else [1, 7, 49, 343]) if FAM else [1]
        PIDX = {}
        if PON:
            for mu in MUS:
                for x in XL:
                    for n in NW:
                        for kind, g_ in zip('UDJ', gNEW(mu, x, n, rf=T_FACE)):
                            if g_ is None:                                            # G0u: one integrand; D + J = 2 U, so min(U, D + J) = U
                                PIDX[(mu, x, n, kind)] = PIDX[(mu, x, n, 'U')]; continue
                            PIDX[(mu, x, n, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))
            if not U_EXACT:
                row.setdefault('u1n', {})['%d' % N] = {'%g' % mu_: dict(med=float(np.median(u1n(mu_, XD))), min=float(np.min(u1n(mu_, XD))), max=float(np.max(u1n(mu_, XD))),
                                                                        ratio_med=float(np.median(u1n(mu_, XD) / u1w(mu_, XD))), floor_frac=float(np.mean(u1n(mu_, XD) <= 0.5 + 1e-12)))
                                                      for mu_ in MUS}
        PIDX2 = {}; C1W2 = {}
        A2D = {}; XDG6 = {XD, min(XL, key=lambda x_: abs(x_ - float(os.environ.get('G0R_XDG', repr(XD)))))}
        K16 = os.environ.get('G0R_K16', '0') == '1'
        XGD = min(XL, key=lambda x_: abs(x_ - S_DG[2])) if S_DG is not None else None
        OMG = sorted([float(w_) for w_ in os.environ.get('G0R_OMG', '0.8,0.7,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378').split(',')], reverse=True)
        if PON and FAM and (N == 4 or (N >= 6 and N17)):
            for mu in MUS:
                tags_ = [(XD, (k_, s_)) for k_ in ('s2', 's3') for s_ in (0.99, 0.5)] + ([(x, ('w', w_)) for x in XL for w_ in OMG] if (K16 if N == 4 else N17) else [])
                if S_DG is not None and T_SPLIT:                               # G0t: the kinds at the dg level x, at every grid omega (and 1)
                    tags_ += [(XGD, (k_, w_)) for k_ in ('e2', 'e3') for w_ in OMG + [1.0]]
                for x, tg_ in tags_:
                    s2_ = tg_[1] if tg_[0] in ('s2', 'w') else 1.0; s3_ = tg_[1] if tg_[0] in ('s3', 'w') else 1.0
                    if tg_[0] == 'e2': s2_, s3_ = 0.99 * tg_[1], tg_[1]
                    if tg_[0] == 'e3': s2_, s3_ = tg_[1], 0.99 * tg_[1]
                    for kind, g_ in zip('UDJ', gNEW(mu, x, 7, s2_, s3_, rf=T_FACE)):
                        if g_ is None:
                            PIDX2[(mu, x, tg_, kind)] = PIDX2[(mu, x, tg_, 'U')]; continue
                        PIDX2[(mu, x, tg_, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))
        for mu in MUS:
            for x in (XL if not PON else [XD]):
                YIDX[(mu, x)] = len(ex1); ex1.append(RSr(np.log(gC1(mu, x))))
                if W301:
                    YIDX3[(mu, x)] = len(ex1); ex1.append(RSr(np.log(gC1(mu, x, 301))))
            xo = min(0.25, 1.6 * (1 - HMAX) * XD)
            YIDXo[mu] = len(ex1); ex1.append(RSr(np.log(g1yold(mu, xo))))
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        TSW = {0: FACE_LAST[0]}; TS2 = {}
        C1S = float(os.environ.get('G0I_C1S', '1'))
        def c1pick(i_, alt):
            A_ = np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i_])))
            if alt is None:
                return A_
            lWb, lFxb = alt
            B_ = np.sqrt(6 * CE[3] * np.exp(lWb + rep(lFxb[i_])))
            m_ = A_.reshape(sh).max(axis=2) <= B_.reshape(sh).max(axis=2)           # per face, the better of the two weight choices
            return np.where(m_[:, :, None], A_.reshape(sh), B_.reshape(sh)).ravel()
        ALT = None
        if (ZON and REOPT) or os.environ.get('G0L_REOPT_OLD') == '1':      # (the latter: the same weight freedom for thm:tl5-hfy, a fair baseline)
            mref = sorted(MUS)[len(MUS) // 2]
            lWb, _, lFxb, _, _ = faceopt(6, RSr(np.log(gUDJ(mref, XD, 1)[0] if PON else gC1(mref, XD))), 'past', ex1)   # weights optimised for C_1 itself
            ALT = (lWb, lFxb); TSW[1] = FACE_LAST[0]
        C1Y = {k_: C1S * c1pick(i_, ALT) for k_, i_ in YIDX.items()}
        C1Y3 = {k_: C1S * c1pick(i_, ALT) for k_, i_ in YIDX3.items()}
        C1Yo = {mu: c1pick(i_, None) for mu, i_ in YIDXo.items()}
        CSH3 = CSH[3] if SHARP else 6 * CE[3]
        def parr(i_, alt):
            if alt is None:
                return np.sqrt(CSH3 * np.exp(lW_C1 + rep(lFx_C1[i_]))).reshape(sh)
            return np.sqrt(CSH3 * np.exp(alt[0] + rep(alt[1][i_]))).reshape(sh)
        def perface(A_, B_):
            m_ = A_.max(axis=2) <= B_.max(axis=2)
            return np.where(m_[:, :, None], A_, B_)
        C1W, SPF, SPU = {}, {}, {}; SEL8 = {}
        ALTM = {}
        if LON and REOPT and os.environ.get('G0P_REOM', '1') == '1':
            for mu_ in MUS:
                idx_ = sorted(set([PIDX[k_] for k_ in PIDX if k_[0] == mu_] + [PIDX2[k_] for k_ in PIDX2 if k_[0] == mu_]))
                lWm, _, lFxm, _, _ = faceopt(6, RSr(np.log(gUDJ(mu_, XD, UFAM)[0])), 'past', [ex1[i_] for i_ in idx_])
                ALTM[mu_] = (lWm, {i_: lFxm[j_] for j_, i_ in enumerate(idx_)}); TS2[mu_] = FACE_LAST[0]
        if PON:
            for (mu_, x_, n_, kind) in PIDX:
                if kind != 'U': continue
                iU, iD, iJ = PIDX[(mu_, x_, n_, 'U')], PIDX[(mu_, x_, n_, 'D')], PIDX[(mu_, x_, n_, 'J')]
                U_ = parr(iU, None); DJ_ = parr(iD, None) + parr(iJ, None)
                if ALT is not None:
                    U_ = perface(U_, parr(iU, ALT)); DJ_ = perface(DJ_, parr(iD, ALT) + parr(iJ, ALT))   # D and J share one weight choice
                if mu_ in ALTM:
                    lWm, lFm = ALTM[mu_]
                    pm_ = lambda i_: np.sqrt(CSH3 * np.exp(lWm + rep(lFm[i_]))).reshape(sh)
                    U_ = perface(U_, pm_(iU)); DJ_ = perface(DJ_, pm_(iD) + pm_(iJ))
                W_ = np.minimum(U_, DJ_) if SPLITC else U_
                C1W[(mu_, x_, n_)] = C1S * U_KAP1 * W_.ravel()
                if S_DG is not None and XGD is not None and abs(x_ - XGD) < 1e-12:      # G0t: which weight set and kind give C_1 here
                    try:
                        pmz_ = (lambda i_: np.sqrt(CSH3 * np.exp(ALTM[mu_][0] + rep(ALTM[mu_][1][i_]))).reshape(sh)) if mu_ in ALTM else None
                        cU_ = [parr(iU, None), parr(iU, ALT) if ALT is not None else None, pmz_(iU) if pmz_ else None]
                        cDJ_ = [parr(iD, None) + parr(iJ, None), (parr(iD, ALT) + parr(iJ, ALT)) if ALT is not None else None, (pmz_(iD) + pmz_(iJ)) if pmz_ else None]
                        def selseq_(c_):
                            cur_ = c_[0]; sel_ = np.zeros(sh[:2], int)
                            for k_ in (1, 2):
                                if c_[k_] is None: continue
                                m_ = cur_.max(axis=2) <= c_[k_].max(axis=2); cur_ = np.where(m_[:, :, None], cur_, c_[k_]); sel_ = np.where(m_, sel_, k_)
                            return sel_, cur_
                        sU_, UU_ = selseq_(cU_); sDJ_, DD_ = selseq_(cDJ_)
                        SEL8[(mu_, x_, n_)] = (sU_, sDJ_, ((DD_ < UU_) if SPLITC else np.zeros(sh, bool)).ravel(), (iU, iD, iJ))
                    except Exception as e_:
                        SEL8['err'] = repr(e_)
                SPF[(mu_, x_, n_)] = float((DJ_ < U_).mean()) if SPLITC else 0.0
                SPU[(mu_, x_, n_)] = (float(np.log10(DJ_.max() / U_.max())), float(np.median(np.log10(DJ_ / U_))), float(np.median(np.log10(np.sqrt(k2p_ / kk2)))))
            for (mu_, x_, tg_, kind) in PIDX2:                                    # G0r additions: the scaled C_1^(Gamma,l), as C1W
                if kind != 'U': continue
                iU, iD, iJ = PIDX2[(mu_, x_, tg_, 'U')], PIDX2[(mu_, x_, tg_, 'D')], PIDX2[(mu_, x_, tg_, 'J')]
                U_ = parr(iU, None); DJ_ = parr(iD, None) + parr(iJ, None)
                if ALT is not None:
                    U_ = perface(U_, parr(iU, ALT)); DJ_ = perface(DJ_, parr(iD, ALT) + parr(iJ, ALT))
                if mu_ in ALTM:
                    lWm, lFm = ALTM[mu_]
                    pm_ = lambda i_: np.sqrt(CSH3 * np.exp(lWm + rep(lFm[i_]))).reshape(sh)
                    U_ = perface(U_, pm_(iU)); DJ_ = perface(DJ_, pm_(iD) + pm_(iJ))
                C1W2[(mu_, x_, tg_)] = C1S * U_KAP1 * (np.minimum(U_, DJ_) if SPLITC else U_).ravel()
                if S_DG is not None and XGD is not None and abs(x_ - XGD) < 1e-12:      # G0t: which weight set and kind give C_1 here
                    try:
                        pmz_ = (lambda i_: np.sqrt(CSH3 * np.exp(ALTM[mu_][0] + rep(ALTM[mu_][1][i_]))).reshape(sh)) if mu_ in ALTM else None
                        cU_ = [parr(iU, None), parr(iU, ALT) if ALT is not None else None, pmz_(iU) if pmz_ else None]
                        cDJ_ = [parr(iD, None) + parr(iJ, None), (parr(iD, ALT) + parr(iJ, ALT)) if ALT is not None else None, (pmz_(iD) + pmz_(iJ)) if pmz_ else None]
                        def selseq_(c_):
                            cur_ = c_[0]; sel_ = np.zeros(sh[:2], int)
                            for k_ in (1, 2):
                                if c_[k_] is None: continue
                                m_ = cur_.max(axis=2) <= c_[k_].max(axis=2); cur_ = np.where(m_[:, :, None], cur_, c_[k_]); sel_ = np.where(m_, sel_, k_)
                            return sel_, cur_
                        sU_, UU_ = selseq_(cU_); sDJ_, DD_ = selseq_(cDJ_)
                        SEL8[(mu_, x_, tg_)] = (sU_, sDJ_, ((DD_ < UU_) if SPLITC else np.zeros(sh, bool)).ravel(), (iU, iD, iJ))
                    except Exception as e_:
                        SEL8['err'] = repr(e_)
        NPT = int(np.prod(sh)); AR8 = np.arange(NPT); OMGA = sorted(OMG)
        row.setdefault('c1sup', {})['%d' % N] = {'%g|%g|%s' % (k_[0], k_[1], k_[2]): float(np.log10(np.max(v_))) for k_, v_ in C1W.items() if k_[1] in (XD, 0.1, 0.14, 0.17, 0.03, 0.06)}
        bc8 = lambda a_: np.broadcast_to(a_, (NPT,))
        nXb, lMb, DZ2b, KSKb, KRRb = bc8(nX), bc8(q['lamM']), bc8(DZ2), bc8(KSK), bc8(KRR)
        kG1b = np.sqrt(1 / nXb ** 2 + 6 / lMb); OM1 = kG1b / (SQ(7) * bc8(Krec))
        if T_UFIX is not None:
            UGR = [T_UFIX]
        elif N == 4:
            UGR = [math.exp(k_ * math.log(7) / T_UDV) for k_ in range(-3 * T_UDV, 3 * T_UDV + 1)]       # 7^-3 ... 7^3, 1 included
        else:
            UGR = [math.exp(k_ * math.log(7) / T_UDV) for k_ in (range(-T_UDV, T_UDV + 1) if not T_UWIDE else range(-3 * T_UDV, 3 * T_UDV + 1))]   # [1/7, 7] (hypothetical: [7^-3, 7^3])
            if os.environ.get('SK_ULO'):                                    # SCOPE-K: upsilon in [SK_ULO, 7]
                _ulo = float(os.environ['SK_ULO']); _k0 = int(math.floor(math.log(_ulo) / math.log(7) * T_UDV))
                UGR = sorted(set([_ulo] + [math.exp(k_ * math.log(7) / T_UDV) for k_ in range(_k0 + 1, T_UDV + 1)]))
        UPRE = []
        if T_SPLIT and PON and FAM:
            for ups_ in UGR:
                kT2_ = KS ** 2 - 3 * (1 - ups_) * KT2R; kR2_ = KS ** 2 + (1 / ups_ - 1) * KT2R
                Ku_ = np.maximum(math.sqrt(kT2_) / nXb, np.sqrt(kR2_ / lMb)); kGu_ = np.sqrt(kT2_ / nXb ** 2 + 6 * kR2_ / lMb)
                omu_ = kGu_ / (SQ(7) * Ku_)
                UPRE.append(dict(u=ups_, K=Ku_, kG=kGu_, om=omu_, iw=np.searchsorted(OMGA, omu_ / (1 + 1e-12), side='left'),
                                 z1=3 * np.sqrt(kT2_ * ZT ** 2 / nXb ** 2 + 6 * kR2_ * DZ1 ** 2 / lMb), z2=2 * DZ2b * kGu_,
                                 cap=kGu_ <= KS * kG1b * (1 + 1e-12)))
            assert max(float(U_['om'].max()) for U_ in UPRE) <= 1 + 1e-9
        def usplit(mu, x, C1v, CSh_, CSf_, keep=False):
            # G0t: per point the best upsilon of the grid; N = 4: least k_rec^r ('min') or the same among the upsilon with
            # k_Gamma^u <= k_sharp k_Gamma ('cap'); N >= 6: least max(k_rec^r(empty), k_rec^r(B)), |B| >= 1
            ST_ = np.stack([bc8(C1W2[(mu, x, ('w', w_))]) for w_ in OMGA] + [bc8(C1W[(mu, x, 7)])])
            sq_ = math.sqrt(mu); C1b_, CShb_, CSfb_ = bc8(C1v), bc8(CSh_), bc8(CSf_)
            best_ = np.full(NPT, np.inf); ib_ = np.zeros(NPT, int); EH_ = np.zeros(NPT); EF_ = np.zeros(NPT); GG_ = np.zeros(NPT); ALL_ = []
            for k_, U_ in enumerate(UPRE):
                G_ = ST_[U_['iw'], AR8]
                eh_ = S_KS * (S_C1K * U_['K'] * G_ + U_['z1'] * sq_ * C1b_ + U_['z2'] * mu * CShb_) + mu * RS * CShb_
                if N == 4:
                    ef_ = eh_; obj_ = eh_ if T_UMODE == 'min' else np.where(U_['cap'], eh_, np.inf)
                else:
                    ef_ = S_KS * (S_C1K * U_['K'] * G_ + U_['z1'] * sq_ * C1b_ + U_['z2'] * mu * CSfb_) + mu * RS * CSfb_
                    obj_ = np.maximum(eh_, ef_)
                if keep: ALL_.append(np.where(np.isfinite(obj_), obj_, np.nan))
                m_ = obj_ < best_
                best_ = np.where(m_, obj_, best_); ib_ = np.where(m_, k_, ib_); EH_ = np.where(m_, eh_, EH_); EF_ = np.where(m_, ef_, EF_); GG_ = np.where(m_, G_, GG_)
            assert np.all(np.isfinite(best_))
            pk_ = lambda f_: np.stack([U_[f_] for U_ in UPRE])[ib_, AR8]
            out_ = dict(obj=best_, eh=EH_, ef=EF_, ib=ib_, G=GG_, K=pk_('K'), kG=pk_('kG'), om=pk_('om'), z1=pk_('z1'), z2=pk_('z2'),
                        ups=np.array(UGR)[ib_], C1v=C1b_, CSh=CShb_, CSf=CSfb_)
            if keep: out_['ALL'] = np.stack(ALL_)
            return out_
        def u18rec(mu, x, r18, entk, d):
            try:
                ek_ = bc8(entk); ob_ = r18['obj']; ip_ = int(np.argmax(ob_)); ipk_ = int(np.argmax(ek_)); ib_ = r18['ib']
                rec_ = dict(ent_over_k_sup=float(np.log10(ob_.max() / ek_.max())), ent_over_k_med=float(np.median(np.log10(ob_ / ek_))),
                            ent_over_k_max=float((ob_ / ek_).max()), ups_med=float(np.median(r18['ups'])), ups_at_sup=float(r18['ups'][ip_]),
                            ups_lo_frac=float((ib_ == 0).mean()), ups_hi_frac=float((ib_ == len(UGR) - 1).mean()), ups_one_frac=float((np.abs(r18['ups'] - 1) < 1e-12).mean()),
                            K_over_KS_at_sup=float(r18['K'][ip_] / KSKb[ip_]), kG_over_KSkG_at_sup=float(r18['kG'][ip_] / (KS * kG1b[ip_])),
                            om_at_sup=float(r18['om'][ip_]), om1_at_sup=float(OM1[ip_]), KRR_over_KS_at_sup=float(KRRb[ip_] / KSKb[ip_]),
                            T_leads_at_sup=bool(1 / nXb[ip_] >= 1 / math.sqrt(lMb[ip_])), Tinv_at_sup=float(1 / nXb[ip_]), lmh_at_sup=float(1 / math.sqrt(lMb[ip_])),
                            ent_over_k_at_ksup=float(ob_[ipk_] / ek_[ipk_]), cap_frac=float(np.mean(r18['kG'] <= KS * kG1b * (1 + 1e-12))))
                PATT.setdefault(mu, {}).setdefault('n18', {})['%g' % x] = rec_
                if S_DG is not None and XGD is not None and abs(x - XGD) < 1e-12:
                    d['n18'] = dict(r18, entk=ek_)
            except Exception as e_:
                PATT.setdefault(mu, {})['n18_err'] = repr(e_)
        def fdiag(mu_, x_, key_, ip_):
            if not U_EXACT: return None
            # G0t: the face point where C_1(key) at the point ip_ is attained (its weight set and kind), K_rec^r/(k_sharp K_rec) there,
            # the share of the bracket carried by k_1 (k_1^D and the k_sharp K_rec part of k_1^p), the bracket term's share, the integrand's fall
            sel_ = SEL8.get((mu_, x_, key_))
            if sel_ is None: return None
            sU_, sDJ_, djm_, (iU_, iD_, iJ_) = sel_
            a_, b_, i_ = np.unravel_index(ip_, sh)
            n_, s2_, s3_ = (key_, 1.0, 1.0) if not isinstance(key_, tuple) else (7, key_[1], key_[1])
            kinds_ = [('D', iD_, int(sDJ_[a_, b_])), ('J', iJ_, int(sDJ_[a_, b_]))] if bool(djm_[ip_]) else [('U', iU_, int(sU_[a_, b_]))]
            wp_ = bc8(wpr(mu_)); uu_ = bc8(u1w(mu_, x_) if U1ON else 1.0); m1_ = 1.0 if MU1 else math.sqrt(mu_)
            lDo, lJo = [bc8(z_) for z_ in lDJ(mu_, x_, n_, s2_, s3_, False)]; lDn, lJn = [bc8(z_) for z_ in lDJ(mu_, x_, n_, s2_, s3_, True)]
            fac_ = 1 + s2_ * SQ(43 * n_) * x_ / (1 - x_); DZPb = bc8(DZP); A1 = bc8(uu_ + 18 * Ddg ** 2 / uu_); A2 = bc8(2 * dgam ** 2 / uu_)
            out_ = dict(kind=''.join(k_[0] for k_ in kinds_), p=[int(a_), int(b_), int(i_)])
            for kn_, ie_, st_ in kinds_:
                TS_ = TSW.get(st_) if st_ < 2 else TS2.get(mu_)
                lfx_ = {0: lambda j_: lFx_C1[j_][a_, b_], 1: lambda j_: ALT[1][j_][a_, b_], 2: lambda j_: ALTM[mu_][1][j_][a_, b_]}[st_]
                t1_, t2_ = TS_[a_, b_]
                lmx_, _ = mvals(np.array([t1_]), np.array([t2_]), a_)
                val_ = 3 * lmx_[0, :b_ + 1, :] + ex1[ie_].reshape(sh)[a_][:b_ + 1]
                bq_, iq_ = np.unravel_index(int(np.argmax(val_)), val_.shape); qf_ = int(np.ravel_multi_index((a_, bq_, iq_), sh))
                kc_o = KSKb[qf_] * (1 + 0 * fac_) ; kz_ = math.sqrt(mu_) * DZPb[qf_] * fac_
                if kn_ == 'U':
                    Bo = lDo[qf_] + lJo[qf_] + math.sqrt(2 * wp_[qf_]); Bn = lDn[qf_] + lJn[qf_] + math.sqrt(2 * wp_[qf_])
                    kco = lDo[qf_] + KSKb[qf_] * kz_; Tw = A1[qf_] * (m1_ + math.sqrt(wp_[qf_])) ** 2
                elif kn_ == 'D':
                    Bo = lDo[qf_]; Bn = lDn[qf_]; kco = lDo[qf_]; Tw = mu_ * A1[qf_]
                else:
                    Bo = lJo[qf_] + math.sqrt(2 * wp_[qf_]); Bn = lJn[qf_] + math.sqrt(2 * wp_[qf_]); kco = KSKb[qf_] * kz_; Tw = A1[qf_] * wp_[qf_]
                Tko = A2[qf_] * Bo ** 2; Tkn = A2[qf_] * Bn ** 2
                out_[kn_] = dict(set=st_, q=[int(a_), int(bq_), int(iq_)], same_point=bool(qf_ == ip_), val_check=float(val_.max() - lfx_(ie_)),
                                 KRR_over_KS=float(KRRb[qf_] / KSKb[qf_]), k1_share_of_bracket=float(kco / Bo), bracket_share_of_integrand=float(Tko / (Tw + Tko)),
                                 fall_root=float(0.5 * math.log10((Tw + Tkn) / (Tw + Tko))), T_leads=bool(1 / nXb[qf_] >= 1 / math.sqrt(lMb[qf_])),
                                 Tinv_over_lmh=float(math.log10(math.sqrt(lMb[qf_]) / nXb[qf_])))
            return out_
        ZATT = {}
        for mu in MUS:
            wp = wpr(mu); ell = ell_z(mu, XD, 43)
            Tw = (1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2; Tk = 2 * dgam ** 2 * (ell + np.sqrt(2 * wp)) ** 2; Tk0 = 2 * dgam ** 2 * ell ** 2
            itg = R ** -3 * kk2 * (Tw + Tk) * v2 ** 3
            ip = int(np.argmax(itg))
            ZATT[mu] = dict(C1z_over_C1x_max=float(np.log10(C1Y[(mu, XD)].max() / C1Yo[mu].max())), C1z_over_C1x_med=float(np.median(np.log10(C1Y[(mu, XD)] / C1Yo[mu]))),
                            C1z_over_CS=float(np.log10(C1Y[(mu, XD)].max() / CS_E.max())), share_k=float(Tk[ip] / (Tw[ip] + Tk[ip])), share_k0=float(Tk0[ip] / (Tw[ip] + Tk[ip])),
                            ell=float(ell[ip]), ell_max=float(ell.max()), k1z=float(K1M[mu][N - 1][ip]), k1old=float(K1O[mu][ip]), alpha=float(ALM[mu][ip]), alpha_max=float(ALM[mu].max()),
                            wp=float(wp[ip]), x=XD, KS=KS, FH=FA, HMAX=HMAX,
                            C1_301_over_43=(float(np.log10(C1Y3[(mu, XD)].max() / C1Y[(mu, XD)].max())) if W301 else None),
                            reopt_gain=(float(np.log10(C1Y[(mu, XD)].max() / np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[YIDX[(mu, XD)]]))).max())) if ALT is not None else None))
        row.setdefault('zatt', {})['%d' % N] = {'%g' % m: v for m, v in ZATT.items()}
        print('[%s] u* %.2f N %d: C1^z/C1^x at x %.3g: %s; share_k %s; ell %s; k1z %s' % (TAG, ust, N, XD, ' '.join('%.2f' % ZATT[m]['C1z_over_C1x_max'] for m in MUS),
              ' '.join('%.2f' % ZATT[m]['share_k'] for m in MUS), ' '.join('%.2f' % ZATT[m]['ell'] for m in MUS), ' '.join('%.3f' % ZATT[m]['k1z'] for m in MUS)), flush=True)
        C1g_E = np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lF_C1)))
        C1n_E = {mu: np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i]))) for i, mu in enumerate(MUS)}
        C1x_E = {mu: np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[len(MUS) + i]))) for i, mu in enumerate(MUS)}
        XATT = {}
        for mu in MUS:
            wp = wpr(mu); k1_ = K1M[mu][N - 1]
            Tw = (1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2; Tk = 4 * dgam ** 2 * (2 * SQ(43) * (k1_ + 1) + np.sqrt(2 * wp)) ** 2
            Tk0 = 4 * dgam ** 2 * (2 * SQ(43) * (k1_ + 1)) ** 2
            itg = R ** -3 * kk2 * (Tw + Tk) * v2 ** 3
            ip = int(np.argmax(itg))
            XATT[mu] = dict(ratio_max=float(np.log10(C1x_E[mu].max() / C1n_E[mu].max())), ratio_med=float(np.median(np.log10(C1x_E[mu] / C1n_E[mu]))),
                            C1x_over_CS=float(np.log10(C1x_E[mu].max() / CS_E.max())), C1n_over_CS=float(np.log10(C1n_E[mu].max() / CS_E.max())),
                            share_k=float(Tk[ip] / (Tw[ip] + Tk[ip])), share_k0=float(Tk0[ip] / (Tw[ip] + Tk[ip])), wp=float(wp[ip]), wp_max=float(wp.max()),
                            k2=float(np.log10(kk2[ip])), k2_z_share=float((1 / zlb[ip]) / (1 / zlb[ip] + max(1 / c[ip], 1 / KAP))),
                            dgam=float(dgam[ip]), k1=float(k1_[ip]), Ddg=float(Ddg[ip]),
                            br_sqrt=float(0.5 * np.log10(Tw[ip] + Tk[ip])), k2_sqrt=float(0.5 * np.log10(kk2[ip])))
        row.setdefault('xatt', {})['%d' % N] = {'%g' % m: v for m, v in XATT.items()}
        if os.environ.get('G0J_X', '1') == '1':
            C1n_E = C1x_E                                                     # thm:tl5-hfx: C_1^x in place of C_1^nat everywhere
        C1S = float(os.environ.get('G0I_C1S', '1'))                       # hypothetical: C_1^E scaled (C_1 against C_S)
        C1n_E = {mu: C1S * v_ for mu, v_ in C1n_E.items()}; C1g_E = C1S * C1g_E
        ex2 = [RSr(2 * np.log(1 + 6 * L2M[nu])) for nu in NUS]
        lW_C10, lF_C10, lFx_C10, _, ed4 = faceopt(6, RSr(2 * np.log(1 + 6 * L2)), 'Sa', ex2)
        C10g_E = np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lF_C10)))
        C10n_E = {nu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lFx_C10[i]))) for i, nu in enumerate(NUS)}
        lW_C1r, lF_C1r, _, _, ed5 = faceopt(6, RSr(np.log(R ** -3 * 32 * dgam ** 2 * k2 ** 2)), 'past')
        C1r_E = np.sqrt(258 * CE[3] * np.exp(lW_C1r + rep(lF_C1r + np.log(np.maximum(facearea, 1e-300)))))
        print('[%s] u* %.2f N %d: E constants %.0f s' % (TAG, ust, N, time.time() - t0n), flush=True)
        if os.environ.get('G0V_NPZ') == '1':
            np.savez_compressed('first_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **{('C1W_%g_%g_%d' % k__): v__ for k__, v__ in C1W.items() if k__[1] == XD},
                                **{('C1W2_%g_%g_%g' % (k__[0], k__[1], k__[2][1])): v__ for k__, v__ in C1W2.items() if k__[1] == XD and k__[2][0] == 'w' and k__[2][1] in (0.95, 0.8, 0.66, 0.5)}, C1r=C1r_E)
        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1')) * SD_RRF * U_KAP1     # hypothetical scaling of C_(1,rho) (the delta split)
        RFS = None
        G1X = (1 + 2 * max(SBLIST)) if CON2 else 2.0
        PF_REC['G1X_list'] = G1X
        if os.environ.get('PF_G1X'): G1X = float(os.environ['PF_G1X'])                    # PREFLIGHT (c): g1 = 1 + 2 s_b
        PF_REC['G1X'] = G1X
        if PON:
            CSx = CSx * FR[2]; C00x = C00x * FR[2]; C1rx = C1rx * FR[3]
            if U0ON:                                                      # C_S^l: u_0 := (Y/X)^(1/2), bracket 2 (XY)^(1/2)
                XS_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); XSo_ = 1 / (2 * O2 * zlb); XST_ = XSo_ if WOLD else XS_
                L0V = float(os.environ.get('G0V_L0', '0'))                    # G0v: the zeroth-order forms, weight exp(-L0 (v_b - v)) on v0^4, cost L0 in u_0^a
                YS_ = 8 * Ddg ** 2 * XST_ + 2 * kk1; U0W = np.sqrt(YS_ / XST_)
                gSl = R ** -3 * (2 * np.sqrt(XST_ * YS_) + 4 * P21LG * XST_); gSo = R ** -3 * ((1 + 8 * Ddg ** 2 + 4 * P21LG) / (2 * O2 * zlb) + 2 * kk1)
                RFB = None; RFLN = []; RFIN = {}
                ONE0 = os.environ.get('G0V_ONE', '0') == '1'; ONE0REC = {}
                L0G = [float(s__) for s__ in os.environ.get('G0W_L0G', '').split(',') if s__]        # G0w: L0 per face from this grid
                if L0G:
                    assert ONE0 and any(abs(L__ - L0V) < 1e-12 for L__ in L0G), 'G0W_L0G needs G0V_ONE=1 and G0V_L0 in the grid'
                L0X = [L__ for L__ in L0G if abs(L__ - L0V) > 1e-12]; RFLNL = {L__: [] for L__ in L0X}; G0W_EX = [[]]
                L0ORD = [L0V] + L0X                                              # the candidate blocks: 3 forms at each L0, in this order
                def fam00(TS_, L_=None):
                    L_ = L0V if L_ is None else L_
                    LM_, LWp_ = famLM(TS_, 4)
                    lF_ = LM_[:, :, 0, :].max(axis=2) - L_ * (vv[None, :] - vv[0])
                    return np.sqrt(86 * np.pi ** 2 * 6 * CE[2] * np.exp(LWp_ + lF_[:, :, None])).ravel() * FR[2]
                if RF_ZERO or RF_H:                                           # G0r: lem:tl5-hff-zero
                    t0z = time.time(); RFB = {}; RFL = []; RFI = {}
                    m6b = zfr ** 2 * kk2; D2z = Ddg ** 2
                    assert U_EXACT0 or (RF_ZERO and RF_H)
                    def rfn_u(uold_, mu_, t_, cc_):
                        # G0u: the brackets of C_S^(f,a) and C_S^(h,a) (without R^-3) at one u_0 per point: 'reb' minimises max(g_f, cc g_h)
                        # G0v: u_0^a + L0 (the cost of the zeroth-order forms), and with WOLD the weight from the old k_0, the integrands with k_0^j
                        mz_ = mu_ * zfr ** 2; d_ = Ddg
                        def mk_(XSv, kmv, Lv):
                            al_ = (lambda u_: u_ + 4 * d_ + Lv) if U_A0 else (lambda u_: u_ + 8 * D2z / u_ + Lv)
                            be_ = (lambda u_: 1 / u_) if U_A0 else (lambda u_: 2 / u_)
                            if U_B0:
                                FW_ = lambda u_: np.maximum(al_(u_) * XSv, be_(u_) * kk1)
                                W2f_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * k2p_ * al_(u_), 7 * mz_ * kmv * al_(u_))
                                W2h_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * k2p_ * al_(u_), 6 * mz_ * kmv * al_(u_) + t_ * FW_(u_))
                            else:
                                FW_ = lambda u_: al_(u_) * XSv + be_(u_) * kk1
                                W2f_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * kk2 * al_(u_), 7 * mz_ * kk2 * al_(u_))
                                W2h_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * kk2 * al_(u_), 6 * mz_ * kk2 * al_(u_) + t_ * FW_(u_))
                            if (SH_ROT or SH_JNT) and U_B0 and U_A0:                     # SCOPE-H
                                W2f_, W2h_ = sh_w2(al_, be_, XSv, kmv, mu_, t_, W2f_, W2h_)
                            return FW_, (lambda u_: np.minimum(FW_(u_), W2f_(u_))), (lambda u_: np.minimum(FW_(u_), W2h_(u_)))
                        FW_, gf_, gh_ = mk_(XS_, kmu_, L0V + 4 * P21LG)                       # the integrands (P21: the cost 4 l_gamma)
                        FWw_, gfw_, ghw_ = mk_(XSo_, kmuW_, 0.0) if WOLD else (FW_, gf_, gh_)   # the weight's objective
                        if U_W0F is not None:
                            assert not L0X
                            u_ = U_W0F * uold_
                            return u_, gf_(u_), gh_(u_), FW_(u_)
                        obj_ = lambda u_: np.maximum(gfw_(u_), cc_ * ghw_(u_))
                        XSc_ = XSo_ if WOLD else XS_; Lc_ = 0.0 if WOLD else L0V
                        c1_ = (-(2 * d_ + Lc_ / 2) + np.sqrt((2 * d_ + Lc_ / 2) ** 2 + kk1 / XSc_)) if (U_A0 and U_B0) else np.sqrt((kk1 if U_A0 else 2 * kk1 + 8 * D2z * XSc_) / XSc_)
                        c2_ = np.sqrt(kk1 / (6 * mz_ * (k2p_ if U_B0 else kk2)) * (1.0 if U_A0 else 2.0))
                        cands_ = [uold_, 0.5 * uold_, c1_, c2_]
                        if SH_ROT:                                                   # SCOPE-H: the balance of the new class E1
                            cands_ = cands_ + [np.sqrt(kk1 / (mu_ * Kmax ** 2 * SD_KPAR / 0.7)), np.sqrt(kk1 / (mu_ * Kmax ** 2 * SD_KPAR / 0.7)) * 3,
                                               np.sqrt(kk1 / (mu_ * 24 * DZ1C ** 2 * XS_ / 0.3))]
                        best = obj_(cands_[0]); bl = np.log(cands_[0])
                        for c_ in cands_[1:]:
                            o_ = obj_(c_); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, np.log(c_), bl)
                        lo = np.log(np.minimum.reduce(cands_)) - 2.5; hi = np.log(np.maximum.reduce(cands_)) + 2.5; n_ = 161
                        for i_ in range(n_):
                            lu = lo + (hi - lo) * i_ / (n_ - 1); o_ = obj_(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
                        st = (hi - lo) / (n_ - 1); bl0 = bl.copy()
                        for i_ in range(41):
                            lu = bl0 + st * (i_ - 20) / 20; o_ = obj_(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
                        u_ = np.exp(bl)
                        G0W_EX[0] = [(lambda m__: (m__[1](u_), m__[2](u_)))(mk_(XS_, kmu_, L__ + 4 * P21LG)) for L__ in L0X]   # G0w: the other L0 at this u_0
                        return u_, gf_(u_), gh_(u_), FW_(u_)
                    rh0 = {mu_: ceq.C2(RK(2), mu_ ** -2, mu_ ** -1, 80000) for mu_ in MUS}
                    for mu_ in MUS:
                        _, gfs_, _ = rf_u(XST_, D2z, kk1, mu_ * m6b, 1.0, 1.0, 'f') if RF_ZERO else (None, None, None)
                        for t_ in (TGH if RF_H else [1.0]):
                            rho_ = math.sqrt(ceq.C2(RK(2), t_ * mu_ ** -2, mu_ ** -1, 80000) / rh0[mu_]) if RF_H else 1.0
                            mode_ = 'mm' if (RF_ZERO and RF_H) else 'u1'
                            u_, gf_, gh_ = rf_u(XST_, D2z, kk1, mu_ * m6b, t_, (G1X * rho_) ** 2, mode_)
                            dg_ = {}
                            if mode_ == 'mm':
                                _, _, ghs_ = rf_u(XST_, D2z, kk1, mu_ * m6b, t_, 1.0, 'h')
                                dg_ = dict(uf_cost_max=float(0.5 * np.log10((gf_ / gfs_).max())), uf_cost_med=float(0.5 * np.median(np.log10(gf_ / gfs_))),
                                           uh_cost_max=float(0.5 * np.log10((gh_ / ghs_).max())), uh_cost_med=float(0.5 * np.median(np.log10(gh_ / ghs_))))
                            RFB[(mu_, t_)] = dict(rho=rho_, u=u_, dg=dg_, w2_frac_f=float((gf_ < W1old(u_, XS_, D2z, kk1) * (1 - 1e-12)).mean()),
                                                  w2_frac_h=float((gh_ < W1old(u_, XS_, D2z, kk1) * (1 - 1e-12)).mean()))
                            RFI[(mu_, t_, 'f')] = len(RFL); RFL.append(RSr(np.log(R ** -3 * gf_)))
                            RFI[(mu_, t_, 'h')] = len(RFL); RFL.append(RSr(np.log(R ** -3 * gh_)))
                            if not U_EXACT0:                                          # G0u: the brackets with index a, at their own u_0
                                un_, gfn_, ghn_, fwn_ = rfn_u(u_, mu_, t_, (G1X * rho_) ** 2)
                                RFIN[(mu_, t_, 'f')] = len(RFLN); RFLN.append(RSr(np.log(R ** -3 * gfn_)))
                                RFIN[(mu_, t_, 'h')] = len(RFLN); RFLN.append(RSr(np.log(R ** -3 * ghn_)))
                                for L__, (gfL__, ghL__) in zip(L0X, G0W_EX[0]):
                                    RFLNL[L__].append(RSr(np.log(R ** -3 * gfL__))); RFLNL[L__].append(RSr(np.log(R ** -3 * ghL__)))
                                RFB[(mu_, t_)].update(un=un_, uratio_med=float(np.median(un_ / u_)),
                                                      fw_fall=[float(np.quantile(0.5 * np.log10(fwn_ / W1old(u_, XS_, D2z, kk1)), p_)) for p_ in (0.0, 0.1, 0.5, 0.9, 1.0)])
                    print('[%s] u* %.2f N %d: G0r brackets %.0f s' % (TAG, ust, N, time.time() - t0z), flush=True)
                if U_EXACT0 or RFB is None:
                    RFLN, RFIN, RFOFF = RFL if RFB is not None else [], RFI if RFB is not None else {}, 0
                else:
                    RFOFF = len(RFL)
                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))] + ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []), wL=L0V); TSa0_ = FACE_LAST[0]
                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []), wL=L0V); TSn0_ = FACE_LAST[0]
                FOL = {}
                for L__ in L0X:                                                  # G0w: the candidate forms searched at each other L0
                    lWaL_, _, lFaL_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', RFLNL[L__], wL=L__); TSaL_ = FACE_LAST[0]
                    lWnL_, _, lFnxL_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', RFLNL[L__], wL=L__); TSnL_ = FACE_LAST[0]
                    FOL[L__] = (lWaL_, lFaL_, TSaL_, lWnL_, lFnxL_, TSnL_)
                CA_ = np.sqrt(6 * CE[2] * np.exp(lWa_ + rep(lFa_[0]))).reshape(sh); CB_ = np.sqrt(6 * CE[2] * np.exp(lWn_ + rep(lFn_))).reshape(sh)
                m_ = (CA_.max(axis=2) <= CB_.max(axis=2)) | (os.environ.get('G0P_CSNEW', '1') == '0')
                CSl = np.where(m_[:, :, None], CA_, CB_).ravel() * FR[2]
                if P21PT:
                    CSl = np.sqrt(6 * CE[2] * np.exp(2 * DKOPT_) * np.minimum(gSo, gSl)) * FR[2]
                row.setdefault('u0', {})['%d' % N] = dict(CS_ratio_max=float(np.log10(CSl.max() / CSx.max())), CS_ratio_med=float(np.median(np.log10(CSl / CSx))),
                                                           u0_med=float(np.median(U0W)), u0_min=float(U0W.min()), u0_max=float(U0W.max()), new_frac=float((~m_).mean()))
                CSx = CSl
            if U0ON and RFB is not None:                                     # G0r: C_S^f, C_S^h per mu, the leaf weight of h per mu the best
                t0z = time.time(); RFS = {}
                cnd = lambda lW_, lF2d: np.sqrt(6 * CE[2] * np.exp(lW_ + rep(lF2d))) * FR[2]
                for mu_ in MUS:
                    tl_ = TGH if RF_H else [1.0]
                    tr_ = min(tl_, key=lambda t_: abs(math.log(t_) - math.log(1e-4)))
                    keys_ = [(mu_, t_, k_) for t_ in tl_ for k_ in 'fh']
                    lWr_, _, lFxr_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFL[RFI[k_]] for k_ in keys_] + ([] if U_EXACT0 else [RFLN[RFIN[k_]] for k_ in keys_]), wL=L0V); TSr0_ = FACE_LAST[0]
                    FOLR = {}
                    for L__ in L0X:
                        lWrL_, _, lFxrL_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFLNL[L__][RFIN[k_]] for k_ in keys_], wL=L__); FOLR[L__] = (lWrL_, lFxrL_, FACE_LAST[0])
                    if ONE0:                                                     # G0v: C_(0,0) on S_a at each candidate form of the zeroth-order family
                        C00c_ = [fam00(T_) for T_ in (TSa0_, TSn0_, TSr0_)] + [fam00(T_, L__) for L__ in L0X for T_ in (FOL[L__][2], FOL[L__][5], FOLR[L__][2])]
                    best_ = None; bestO_ = None; RO3 = 0 if U_EXACT0 else len(keys_)
                    for t_ in tl_:
                        out_ = {}; outO_ = {}
                        cands0_ = {}
                        for k_ in 'fh':
                            i_ = RFIN[(mu_, t_, k_)] + RFOFF; j_ = keys_.index((mu_, t_, k_)) + RO3
                            cands0_[k_] = [cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])]
                            for L__ in L0X:
                                iL__ = RFIN[(mu_, t_, k_)]; jL__ = keys_.index((mu_, t_, k_))
                                cands0_[k_] = cands0_[k_] + [cnd(FOL[L__][0], FOL[L__][1][iL__]), cnd(FOL[L__][3], FOL[L__][4][iL__]), cnd(FOLR[L__][0], FOLR[L__][1][jL__])]
                            if P21PT:
                                _pv = np.sqrt(6 * CE[2] * np.exp(2 * DKOPT_ + RFLN[RFIN[(mu_, t_, k_)]].ravel())) * FR[2]; cands0_[k_] = [_pv, _pv, _pv]
                            out_[k_] = bestface(cands0_[k_])
                            if not U_EXACT0:                                          # G0u: G0t's constants in the same run (for the falls)
                                i0_ = RFI[(mu_, t_, k_)]; j0_ = keys_.index((mu_, t_, k_))
                                outO_[k_] = bestface([cnd(lWa_, lFa_[1 + i0_]), cnd(lWn_, lFnx_[i0_]), cnd(lWr_, lFxr_[j0_])])
                        if ONE0:                                                 # G0v: one family per face for the zeroth-order steps
                            rhoq_ = RFB[(mu_, t_)]['rho']
                            Mf_ = np.stack([np.asarray(c_).reshape(sh) for c_ in cands0_['f']]); Mh_ = np.stack([np.asarray(c_).reshape(sh) for c_ in cands0_['h']])
                            ks_ = np.argmin(np.maximum(G1X * rhoq_ * Mh_, Mf_).max(axis=3), axis=0)
                            pc_ = {'f': out_['f'][0], 'h': out_['h'][0]}
                            out_['f'] = (np.take_along_axis(Mf_, ks_[None, :, :, None], axis=0)[0].ravel(), np.bincount(ks_.ravel(), minlength=3) / ks_.size)
                            out_['h'] = (np.take_along_axis(Mh_, ks_[None, :, :, None], axis=0)[0].ravel(), out_['f'][1])
                            M0_ = np.stack([np.asarray(c_).reshape(sh) for c_ in C00c_]); C00o_ = np.take_along_axis(M0_, ks_[None, :, :, None], axis=0)[0].ravel()
                            ONE0REC[(mu_, t_)] = dict(C00=C00o_, f_sup=float(np.log10(out_['f'][0].max() / pc_['f'].max())), h_sup=float(np.log10(out_['h'][0].max() / pc_['h'].max())),
                                                      cp0_sup=float(np.log10(np.maximum(G1X * rhoq_ * out_['h'][0], out_['f'][0]).max() / np.maximum(G1X * rhoq_ * pc_['h'], pc_['f']).max())),
                                                      C00_sup=float(np.log10(C00o_.max() / C00x.max())), csel=[float(z_) for z_ in out_['f'][1]])
                            if L0X:
                                ONE0REC[(mu_, t_)]['L0frac'] = {'%g' % L__: float((ks_ // 3 == i__).mean()) for i__, L__ in enumerate(L0ORD)}
                        rho_ = RFB[(mu_, t_)]['rho']
                        CSf_ = out_['f'][0] if RF_ZERO else CSx.copy()
                        CSh_ = (rho_ * out_['h'][0] if RF_H else CSx.copy()) * (P21HF(t_) if (P21S or P21X) else 1.0)
                        sup_ = float(np.maximum(G1X * CSh_, CSf_).max())
                        key_ = (round(math.log10(sup_), 4), math.log10(CSh_.max()))
                        if best_ is None or key_ < best_[0]:
                            best_ = (key_, t_, CSf_, CSh_, rho_, out_['f'][1], out_['h'][1])
                        if outO_:
                            CSfO_ = outO_['f'][0]; CShO_ = rho_ * outO_['h'][0]
                            keyO_ = (round(math.log10(float(np.maximum(G1X * CShO_, CSfO_).max())), 4), math.log10(CShO_.max()))
                            if bestO_ is None or keyO_ < bestO_[0]:
                                bestO_ = (keyO_, t_, CSfO_, CShO_)
                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_
                    C00xm_ = ONE0REC[(mu_, t_)]['C00'] if ONE0 else C00x
                    RFS[mu_] = dict(CSf=CSf_, CSh=CSh_, C00h=rho_ * C00xm_, C00x=C00xm_, info=dict(
                        one0=({k__: v__ for k__, v__ in ONE0REC[(mu_, t_)].items() if k__ != 'C00'} if ONE0 else None),
                        t=t_, rho=rho_, CSf_over_CSl=float(np.log10(CSf_.max() / CSx.max())), CSh_over_CSl=float(np.log10(CSh_.max() / CSx.max())),
                        CSf_over_CSl_med=float(np.median(np.log10(CSf_ / CSx))), CSh_over_CSl_med=float(np.median(np.log10(CSh_ / CSx))),
                        CP0_over_gCSl=float(np.log10(np.maximum(G1X * CSh_, CSf_).max() / (G1X * CSx).max())),
                        hlead_frac=float((G1X * CSh_ >= CSf_).mean()), wsel_f=[float(w_) for w_ in wf_], wsel_h=[float(w_) for w_ in wh_],
                        rho_all={'%g' % t2_: RFB[(mu_, t2_)]['rho'] for t2_ in tl_}, w2_frac_f=RFB[(mu_, t_)]['w2_frac_f'], w2_frac_h=RFB[(mu_, t_)]['w2_frac_h'],
                        u0_med=float(np.median(RFB[(mu_, t_)]['u'])), u0_old_med=float(np.median(U0W)), **RFB[(mu_, t_)]['dg']))
                    try:                                                             # pointwise: the fall of the integrand of C_S (half the bracket's), and log10 X/X'
                        qq_ = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.1, 0.5, 0.9, 1.0)]
                        pf_ = 0.5 * (np.log(gSl) - RFL[RFI[(mu_, t_, 'f')]].ravel()) / math.log(10)
                        ph_ = 0.5 * (np.log(gSl) - RFL[RFI[(mu_, t_, 'h')]].ravel()) / math.log(10) - math.log10(rho_)
                        RFS[mu_]['info'].update(pt_fall_f=qq_(pf_), pt_fall_h=qq_(ph_), XoXp=qq_(np.log10(XS_ / (6 * mu_ * m6b))),
                                                YoYp=qq_(np.log10(YS_ / (48 * mu_ * m6b * D2z + 2 * kk1))))
                    except Exception as e_:
                        RFS[mu_]['info']['pt_err'] = repr(e_)
                    if bestO_ is not None:                                            # G0u: C_S^(f,a), C_S^(h,a), C_P^(0,a) against G0t's
                        try:
                            _, tO_, CSfO_, CShO_ = bestO_; cpn_ = np.maximum(G1X * CSh_, CSf_); cpo_ = np.maximum(G1X * CShO_, CSfO_)
                            qq2_ = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.1, 0.5, 0.9, 1.0)]
                            RFS[mu_]['info'].update(a_tO=tO_, a_CSf_sup=float(np.log10(CSf_.max() / CSfO_.max())), a_CSh_sup=float(np.log10(CSh_.max() / CShO_.max())),
                                                    a_CP0_sup=float(np.log10(cpn_.max() / cpo_.max())), a_CSf_pt=qq2_(np.log10(CSf_ / CSfO_)), a_CSh_pt=qq2_(np.log10(CSh_ / CShO_)),
                                                    a_CP0_pt=qq2_(np.log10(cpn_ / cpo_)), a_hlead_frac=float((G1X * CSh_ >= CSf_).mean()), a_hlead_frac_old=float((G1X * CShO_ >= CSfO_).mean()),
                                                    a_u0n_med=float(np.median(RFB[(mu_, t_)]['un'])), a_uratio_med=RFB[(mu_, t_)]['uratio_med'], a_fw_fall=RFB[(mu_, t_)]['fw_fall'],
                                                    a_CP0_at_oldsup=float(np.log10(cpn_[int(np.argmax(cpo_))] / cpo_.max())))
                        except Exception as e_:
                            RFS[mu_]['info']['a_err'] = repr(e_)
                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}
                if os.environ.get('SH_DUMP') == '1':                                  # SCOPE-H: the pointwise analysis
                    dd_ = dict(c=c, O2=O2, zlb=zlb, zl=zl, nX=nX, Kmax=Kmax, DT=ex['DT'], Ddg=Ddg, bb=bb, e2z=e2z, R=R, kg=SD_KG, k1=SD_KK1,
                               k2p=k2p_, kmu=kmu_, XS=XS_, zfr=zfr, kpar=SD_KPAR, lamM=q['lamM'], P21LG=np.asarray(P21LG) * np.ones_like(c),
                               KAP=np.array(KAP), DZ1=np.array(DZ1), L0V=np.array(L0V), G1X=np.array(G1X), sh=np.array(sh))
                    for m_, v_ in RFS.items():
                        t__ = v_['info']['t']; dd_['CSh_%g' % m_] = v_['CSh']; dd_['CSf_%g' % m_] = v_['CSf']; dd_['t_%g' % m_] = np.array(t__)
                        dd_['rho_%g' % m_] = np.array(v_['info']['rho'])
                        if 'un' in RFB[(m_, t__)]:
                            dd_['un_%g' % m_] = RFB[(m_, t__)]['un']
                    np.savez_compressed('shdump_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **dd_)
                    if os.environ.get('SH_EXIT') == '1':
                        json.dump(row.get('rf', {}), open('shrf_%s_%d_%s%s.json' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), 'w'), default=float)
                        print('[SH] dump written, exit', flush=True); sys.exit(0)
                if os.environ.get('G0V_NPZ') == '1':
                    np.savez_compressed('zero_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **{('%s_%g' % (k__, m_)): v_[k__] for m_, v_ in RFS.items() for k__ in ('CSf', 'CSh')})
                print('[%s] u* %.2f N %d: G0r C_S^f, C_S^h %.0f s: %s' % (TAG, ust, N, time.time() - t0z, ' '.join(
                    'mu %g t %g rho %.3f f %+.2f h %+.2f;' % (m_, v_['info']['t'], v_['info']['rho'], v_['info']['CSf_over_CSl'], v_['info']['CSh_over_CSl']) for m_, v_ in RFS.items())), flush=True)
            CSS_ = float(os.environ.get('G0P_CSS', '1'))
            if RFS is not None:
                for v_ in RFS.values():
                    v_['CSf'] = v_['CSf'] * CSS_ * U_KAP0; v_['CSh'] = v_['CSh'] * CSS_ * U_KAP0 * float(os.environ.get('G0V_CSHS', '1'))
            CSx = CSx * float(os.environ.get('G0P_CSS', '1'))                # hypothetical: C_S scaled (its lever, priced)
            C10n_E = {nu: v_ * FR[3] for nu, v_ in C10n_E.items()}; C10g_E = C10g_E * FR[3]
        if N == 4:
            P4 = 1 + 12 * 16 + 144 * 256
            sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
            Om_t = face(2 * O2 * np.sqrt(1 + c / KAP)); kk2t = face(kk2); mt = F4['mt']
            FQ = dict(px3=12 * CE[3] * FR[3] ** 2 * F4['x3'], px4h=6 * CE[4] * FR[4] ** 2 * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'],
                      t30=F4['t30'], t31=F4['t31'])
            z1 = 3 * DZ1; z2 = 2 * DZ2
            if PON:
                z1 = z1p / SQ(7); z2 = z2p / SQ(7)                                       # so that sqrt7 z1 = z1', sqrt7 z2 = z2'
        else:
            fN4 = lambda k1v: k1v * SQ(2 * Mm(N - 4))
            Csu = 2 * np.maximum.reduce([G1X * CSx, C1g_E, fN4(k1j[N - 4]) * np.maximum(CSx, C1g_E)])
            Csru = 2 * np.maximum(C1rx, fN4(k1j[N - 4]) * C1rx + k2)
            Cs0u = 2 * np.maximum.reduce([G1X * C00x, C10g_E, fN4(k1j[N - 4]) * np.maximum(C00x, C10g_E)])
        ONEF = PON and FAM and os.environ.get('G0V_ONE', '0') == '1'
        C1RXM, C10NM, C10GM = {}, {}, {}
        if ONEF:
            t0v = time.time()
            LGRID = [float(s_) for s_ in os.environ.get('G0V_LG', '0').split(',')]
            LSRCH = [float(s_) for s_ in os.environ.get('G0V_LS', '').split(',') if s_]
            SELW = float(os.environ.get('G0V_SELW', '1'))
            assert float(os.environ.get('P20L', '0')) == 0.0, 'G0V_ONE takes its L from G0V_LG'
            nu_, nv_, nx_ = sh
            QM_ = (np.arange(nv_)[None, :] <= np.arange(nv_)[:, None])[None, :, :, None]       # [b, q]: q <= b
            DV_ = (vv[:, None] - vv[None, :])[None, :, :, None]                               # v_b - v_q
            def famF(LM_, g0_, gX_, Lf_, kind_='past'):
                g0r_ = np.asarray(g0_).reshape(sh)
                if kind_ == 'past':
                    if gX_ is None:
                        T_ = LM_ + np.log(g0r_)[:, None, :, :]
                    else:
                        T_ = LM_ + np.log(g0r_[:, None, :, :] + Lf_[:, :, None, None] * np.asarray(gX_).reshape(sh)[:, None, :, :])
                    T_ = np.where(QM_, T_ - Lf_[:, :, None, None] * DV_, -np.inf)
                    return T_.max(axis=(2, 3))
                G_ = np.log(g0r_[:, 0, :])[:, None, :] if gX_ is None else np.log(g0r_[:, 0, :][:, None, :] + Lf_[:, :, None] * np.asarray(gX_).reshape(sh)[:, 0, :][:, None, :])
                return (LM_[:, :, 0, :] + G_).max(axis=2) - Lf_ * (vv[None, :] - vv[0])
            def gXof(mu_, kind_):                                       # the coefficient of the cost L: R^-3 times the part with |B|^2
                wp_ = wpr(mu_); m1_ = 1.0 if MU1 else math.sqrt(mu_)
                if U_B1 and not U_EXACT:
                    return R ** -3 * (m1_ * np.sqrt(k2p_) + np.sqrt(wp_ * kmu_)) ** 2
                return {'U': R ** -3 * kk2 * (m1_ + np.sqrt(wp_)) ** 2, 'D': R ** -3 * k2p_ * mu_, 'J': R ** -3 * kk2 * wp_}[kind_]
            KI_ = {'U': 0, 'D': 1, 'J': 2}
            def s23(tg_):
                s2_ = tg_[1] if tg_[0] in ('s2', 'w') else 1.0; s3_ = tg_[1] if tg_[0] in ('s3', 'w') else 1.0
                if tg_[0] == 'e2': s2_, s3_ = 0.99 * tg_[1], tg_[1]
                if tg_[0] == 'e3': s2_, s3_ = tg_[1], 0.99 * tg_[1]
                return s2_, s3_
            ONER = {}
            for mu_ in MUS:
                gs_ = gNEW(mu_, XD, 7, SELW, SELW, rf=T_FACE) if SELW < 1 else gNEW(mu_, XD, 7, rf=T_FACE)
                gs0_ = gs_[0]; gsX_ = gXof(mu_, 'U')
                TSL_ = [TSW[0]] + ([TSW[1]] if 1 in TSW else []) + ([TS2[mu_]] if mu_ in TS2 else [])
                for Ls_ in LSRCH:
                    faceopt(6, RSr(np.log(gs0_ + Ls_ * gsX_)), 'past', (), wL=Ls_); TSL_.append(FACE_LAST[0])
                LMs_ = [famLM(T_, 6) for T_ in TSL_]
                PHI_ = np.stack([np.stack([LWp_.max(axis=2) + famF(LM_, gs0_, gsX_, np.full((nu_, nv_), L_)) for L_ in LGRID]) for LM_, LWp_ in LMs_])
                PF_ = PHI_.reshape(-1, nu_, nv_); kk_ = np.argmin(PF_, axis=0); cs_, ls_ = np.unravel_index(kk_, PHI_.shape[:2])
                Lsel_ = np.array(LGRID)[ls_]
                LMsel_ = np.empty_like(LMs_[0][0]); LWsel_ = np.empty_like(LMs_[0][1])
                for c_ in range(len(TSL_)):
                    m_ = cs_ == c_
                    LMsel_[m_] = LMs_[c_][0][m_]; LWsel_[m_] = LMs_[c_][1][m_]
                LWr_ = LWsel_.ravel()
                val_ = lambda F_: np.sqrt(CSH3 * np.exp(LWr_ + rep(F_))).reshape(sh)
                rec_ = dict(L_frac={'%g' % L_: float((ls_ == i_).mean()) for i_, L_ in enumerate(LGRID)}, c_frac=[float((cs_ == i_).mean()) for i_ in range(len(TSL_))],
                            L_med=float(np.median(Lsel_)), ncand=len(TSL_))
                old1_ = {}
                for (m__, x_, n_, kind) in list(PIDX):
                    if m__ != mu_ or kind != 'U': continue
                    gg_ = gNEW(mu_, x_, n_, rf=T_FACE)
                    if gg_[1] is None:
                        W_ = (np.sqrt(CSH3 * np.exp(3 * DKOPT_ + np.log(gg_[0].ravel()))).reshape(sh) if P21PT else val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_)))
                    else:
                        U_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))
                        DJ_ = val_(famF(LMsel_, gg_[1], gXof(mu_, 'D'), Lsel_)) + val_(famF(LMsel_, gg_[2], gXof(mu_, 'J'), Lsel_))
                        W_ = np.minimum(U_, DJ_) if SPLITC else U_
                    old1_[(x_, n_)] = C1W[(mu_, x_, n_)]
                    C1W[(mu_, x_, n_)] = C1S * U_KAP1 * W_.ravel()
                old2_ = {}
                for (m__, x_, tg_, kind) in list(PIDX2):
                    if m__ != mu_ or kind != 'U': continue
                    s2_, s3_ = s23(tg_)
                    gg_ = gNEW(mu_, x_, 7, s2_, s3_, rf=T_FACE)
                    if gg_[1] is None:
                        W_ = (np.sqrt(CSH3 * np.exp(3 * DKOPT_ + np.log(gg_[0].ravel()))).reshape(sh) if P21PT else val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_)))
                    else:
                        U_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))
                        DJ_ = val_(famF(LMsel_, gg_[1], gXof(mu_, 'D'), Lsel_)) + val_(famF(LMsel_, gg_[2], gXof(mu_, 'J'), Lsel_))
                        W_ = np.minimum(U_, DJ_) if SPLITC else U_
                    old2_[(x_, tg_)] = C1W2[(mu_, x_, tg_)]
                    C1W2[(mu_, x_, tg_)] = C1S * U_KAP1 * W_.ravel()
                Fr_ = famF(LMsel_, R ** -3 * 32 * dgam ** 2 * k2 ** 2, None, Lsel_)
                C1RXM[mu_] = (np.sqrt(258 * CE[3] * np.exp(LWr_ + rep(Fr_ + np.log(np.maximum(facearea, 1e-300))))) * float(os.environ.get('G0K_C1RS', '1')) * SD_RRF * U_KAP1
                              * (FR[3] if PON else 1.0))
                C10NM[mu_] = {nu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(LWr_ + rep(famF(LMsel_, (1 + 6 * L2M[nu]) ** 2, None, Lsel_, 'Sa')))) * (FR[3] if PON else 1.0) for nu in NUS}
                C10GM[mu_] = np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(LWr_ + rep(famF(LMsel_, (1 + 6 * L2) ** 2, None, Lsel_, 'Sa')))) * (FR[3] if PON else 1.0)
                lr_ = lambda a_, b_: float(np.log10(np.max(a_) / np.max(b_)))
                rec_.update(one_over_pc={('%g|%d' % (XD, n_)): lr_(C1W[(mu_, XD, n_)], old1_[(XD, n_)]) for n_ in NW if (XD, n_) in old1_})
                rec_['one_over_pc'].update({('%g|w%g' % (XD, w_)): lr_(C1W2[(mu_, XD, ('w', w_))], old2_[(XD, ('w', w_))]) for w_ in OMG if (XD, ('w', w_)) in old2_ and w_ in (0.95, 0.8, 0.66, 0.5)})
                rec_.update(C1r_over_pc=lr_(C1RXM[mu_], C1rx), C10_over_pc=lr_(C10NM[mu_][mu_], C10n_E[mu_]), C10g_over_pc=lr_(C10GM[mu_], C10g_E))
                ONER['%g' % mu_] = rec_
                if os.environ.get('G0V_NPZ') == '1':
                    np.savez_compressed('fam_%s_%d_%s%s_%g.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', ''), mu_), Lsel=Lsel_, csel=cs_,
                                        C1_7=C1W[(mu_, XD, 7)], C1_7pc=old1_[(XD, 7)], C1_1=C1W[(mu_, XD, 1)], C1_1pc=old1_[(XD, 1)], C1r=C1RXM[mu_], C1rpc=C1rx)
            row.setdefault('onef', {})['%d' % N] = ONER
            print('[%s] u* %.2f N %d: G0v one family %.0f s: %s' % (TAG, ust, N, time.time() - t0v, ' | '.join('mu %s L %s c %s G %+.3f w.66 %+.3f r %+.3f' % (
                m_, ' '.join('%s:%.2f' % kv_ for kv_ in r_['L_frac'].items()), ' '.join('%.2f' % z_ for z_ in r_['c_frac']), r_['one_over_pc'].get('%g|7' % XD, float('nan')),
                r_['one_over_pc'].get('%g|w0.66' % XD, float('nan')), r_['C1r_over_pc']) for m_, r_ in ONER.items())), flush=True)
        out = {}; PATT = {}
        for mu in MUS:
            Bn = bulkN(N, B4, C, mu, geo, True)
            EoN = np.tile(Eo4, (1, N + 1)); EiN = np.tile(Ei4, (1, N + 1))
            t0r = time.time()
            ar0 = (1 - THETA) * LF.ray_rates(Bn, EoN, EiN, RTS).reshape((len(RTS),) + sh).max(axis=3)
            wu = np.zeros(len(uu)); wu[1:] += np.diff(uu) / 2; wu[:-1] += np.diff(uu) / 2
            wv = np.zeros(len(vv)); wv[1:] += np.diff(vv) / 2; wv[:-1] += np.diff(vv) / 2
            RATES = {}
            ah_o, ah_i, _, _ = LF.lp_rates(ar0, RTS, uu, vv)
            for (t1, t2) in PAIRS:
                if abs(t1 - t2) < 1e-12:
                    RATES[(t1, t2)] = (ah_o / (1 - t1), ah_i / (1 - t2))
                else:
                    bo, bi, _, _ = LF.lp_rates(ar0, RTS, uu, vv, wu / (1 - t1), wv / (1 - t2))
                    RATES[(t1, t2)] = (bo / (1 - t1), bi / (1 - t2))
            print('[%s] u* %.2f N %d mu %g: rays + LPs %.0f s' % (TAG, ust, N, mu, time.time() - t0r), flush=True)
            if os.environ.get('WPE_PHI'):                                       # W-L2: how far WPE's rates are from this run's own
                for (t1_, t2_) in PAIRS:
                    wo_, wi_ = wl2_rates(t1_, t2_, uu, vv); ro_, ri_ = RATES[(t1_, t2_)]
                    print('[W-L2] pair (%g, %g): max |rel diff| a_o %.3e a_i %.3e; equal %s %s; Phi_o end %.6f vs %.6f, Phi_i end %.6f vs %.6f' % (
                        t1_, t2_, float(np.max(np.abs(wo_ / ro_ - 1))), float(np.max(np.abs(wi_ / ri_ - 1))),
                        bool(np.array_equal(wo_, ro_)), bool(np.array_equal(wi_, ri_)),
                        float(np.sum(0.5 * (wo_[1:] + wo_[:-1]) * np.diff(uu))), float(np.sum(0.5 * (ro_[1:] + ro_[:-1]) * np.diff(uu))),
                        float(np.sum(0.5 * (wi_[1:] + wi_[:-1]) * np.diff(vv))), float(np.sum(0.5 * (ri_[1:] + ri_[:-1]) * np.diff(vv)))), flush=True)
                if os.environ.get('WL2_RATEEXIT') == '1':
                    sys.exit(0)
            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            PF_REC.setdefault('conv_prog', {})['%g' % mu] = math.log10(conv_s)
            if PF_GRESD is not None:                                            # PREFLIGHT (b): copied from pres2/levelS.py 1542-1549
                _mk = [m_ for m_ in PF_GRESD['mus'] if abs(m_ / mu - 1) < 1e-9][0]
                Gj_ = [rr_(a_) * ric / 2 * 7 ** (j_ / 2) for j_, a_ in enumerate(PF_GRESD['Gq'][_mk])]
                Gqq_ = np.sqrt(sum(mu ** j * sum(qq[j][jj] * mu ** (-jj / 2) * 2 * Gj_[jj] for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                conv_s = Snorm(Gqq_, one2)
                _inD = PF_GRESD['Uu'] <= ust + 1e-9; Gm1_ = float(PF_GRESD['Gm1'][_inD].max())
                PF_REC.setdefault('conv_gres', {})['%g' % mu] = math.log10(conv_s); PF_REC.setdefault('rho_t_factor', {})['%g' % mu] = math.log10(2 * Gm1_)
                print('[pflt] residual conversion: log10 C_f %.4f (program %.4f); rho_t factor 10^%.3f' % (math.log10(conv_s), PF_REC['conv_prog']['%g' % mu], math.log10(2 * Gm1_)), flush=True)
            if os.environ.get('PF_STOPCONV'):
                json.dump(PF_REC, open(os.environ['PF_STOPCONV'], 'w')); sys.exit(0)
            if ONEF:                                                            # G0v: the one family's C_(1,rho) and terms on S_a at this mu
                C1rx = C1RXM[mu]; C10n_E = C10NM[mu]; C10g_E = C10GM[mu]
            k1m = K1M[mu]; k1mu = k1m[N - 1]; C10m = C10n_E[mu]
            if RFS is not None and mu in RFS:                                   # G0r: def:tl5-hff-constants
                CSfm, CShm, C00hm = RFS[mu]['CSf'], RFS[mu]['CSh'], RFS[mu]['C00h']
            else:
                CSfm, CShm, C00hm = CSx, CSx, C00x
            C00xm = RFS[mu]['C00x'] if (RFS is not None and mu in RFS and 'C00x' in RFS[mu]) else C00x
            CP0v = T_CP0S * np.maximum(G1X * CShm, CSfm); CP00v = np.maximum(G1X * C00hm, C00xm); C00mx = np.maximum(C00hm, C00xm)
            integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
            if PF_TAU:                                                          # PREFLIGHT (item 5)
                integ = lambda Fo, Fi: math.exp(pf_sf(np.log(np.maximum(np.broadcast_to(Fo, (int(np.prod(sh)),)), 1e-300)).reshape(sh), np.log(np.maximum(np.broadcast_to(Fi, (int(np.prod(sh)),)), 1e-300)).reshape(sh)))
            # ---- the x-dependent constants (lem:tl5-hfy-abs), one set per level x of XL ----
            XC = {}
            for x in XL:
                fx = 1 / (1 - x * (R22T3[mu] if os.environ.get('P22T3', '0') == '1' else 1.0)); C1 = C1W[(mu, x, 1)] if PON else C1Y[(mu, x)]; C1rx_ = C1rx * SQ(CRC / 32) / (1 - x)    # C_(1,rho)^z (k2 = F2 q1 already)
                if PON:
                    C1k = C1W[(mu, x, 7)] / SQ(7) if FAM else C1                             # C_1^Gamma/sqrt7 (lem:tl5-hfp-rec)
                else:
                    C1k = C1Y3[(mu, x)] / SQ(7) if W301 else C1                             # hypothetical: the seven fields over the words (sqrt 301)
                d = dict(C1=C1)
                if N == 4:
                    C1 = S_C1E * C1                                                  # G0t: the one-word C_1 scaled at level 4 as well (a price)
                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CShm) + mu * RS * CShm
                    krecr = KSK * SQ(7) * (1 + z1 * math.sqrt(mu)) * C1rx_
                    krec0 = KSK * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00hm) + mu * RS * C00hm
                    if K16 and PON and FAM:                                          # def:tl5-hfk-constants (P-GRD16)
                        kG = np.sqrt(1 / nX ** 2 + 6 / q['lamM']); omg = kG / (SQ(7) * Krec)
                        C1kk = C1W[(mu, x, 7)].copy(); wpick = np.ones_like(omg)
                        for w_ in OMG:                                                 # the smallest grid omega >= omega(p)
                            m_ = omg <= w_ * (1 + 1e-12); C1kk = np.where(m_, C1W2[(mu, x, ('w', w_))], C1kk); wpick = np.where(m_, w_, wpick)
                        if S_K1W:                                                      # G0s hypothetical: kind 1 takes omega as well (all three kinds)
                            C1kk = wpick * C1W[(mu, x, 7)]
                        z1k = 3 * np.sqrt(ZT ** 2 / nX ** 2 + 6 * DZ1 ** 2 / q['lamM']); z2k = 2 * DZ2 * kG
                        krec_old16 = krec
                        krec = KS * (KRC1 * Krec * C1kk + z1k * math.sqrt(mu) * C1 + z2k * mu * CShm) + mu * RS * CShm
                        krecr = KS * (kG + z1k * math.sqrt(mu)) * C1rx_
                        krec0 = KS * ((kG + z1k * math.sqrt(mu)) * C10m + z2k * mu * C00hm) + mu * RS * C00hm
                        if T_SPLIT:                                                    # G0t: P-GRD18 at p, level 4 (eq:tl5-hfr-krec)
                            krec_k = krec; krecr_k = krecr; krec0_k = krec0            # round 16's (with the face constants in use)
                            r18 = usplit(mu, x, C1, CShm, CShm, keep=(S_DG is not None and XGD is not None and abs(x - XGD) < 1e-12))
                            krec = r18['obj']; kGs8, z1s8, z2s8 = r18['kG'], r18['z1'], r18['z2']
                            krecr = (kGs8 + z1s8 * math.sqrt(mu)) * C1rx_
                            krec0 = (kGs8 + z1s8 * math.sqrt(mu)) * C10m + z2s8 * mu * C00hm + mu * RS * C00hm
                            r18.update(krecr=bc8(krecr), krecr_k=bc8(krecr_k), krec0=bc8(krec0), krec0_k=bc8(krec0_k))
                            u18rec(mu, x, r18, krec_k, d)
                            try:
                                PATT[mu]['n18']['%g' % x].update(rho_over_k_sup=float(np.log10(bc8(krecr).max() / bc8(krecr_k).max())),
                                                                 zero_over_k_sup=float(np.log10(bc8(krec0).max() / bc8(krec0_k).max())),
                                                                 rho_over_k_max=float((bc8(krecr) / bc8(krecr_k)).max()))
                            except Exception as e_:
                                PATT[mu]['n18_err2'] = repr(e_)
                    if x == XD and PON:
                        C1z_ = C1Y[(mu, XD)]
                        krec_z = KS * Krec * SQ(7) * (C1z_ + 3 * DZ1 * math.sqrt(mu) * C1z_ + 2 * DZ2 * mu * CS_E) + mu * RS * CS_E
                        CPz = fx * np.maximum.reduce([2 * CS_E, C1z_, krec_z]); CPn = fx * np.maximum.reduce([CP0v, C1, krec])
                        lead = np.argmax(np.array(np.broadcast_arrays(CP0v, C1, krec)), axis=0)
                        PATT[mu] = dict(PATT.get(mu, {}), u1_med=(float(np.median(u1w(mu, XD))) if U1ON else None), u1_min=(float(u1w(mu, XD).min()) if U1ON else None),
                                        C1p_over_C1z=float(np.log10(C1.max() / C1z_.max())), C1G_over_s7C1z=float(np.log10(C1k.max() / C1z_.max())),
                                        C1G_over_s7C1p=float(np.log10(C1k.max() / C1.max())), krec_ratio=float(np.log10(krec.max() / krec_z.max())),
                                        CP_ratio=float(np.log10(CPn.max() / CPz.max())), CP_ratio_med=float(np.median(np.log10(CPn / CPz))),
                                        lead_frac=[float((lead == i_).mean()) for i_ in range(3)], krec_over_C1=float(np.log10(krec.max() / C1.max())),
                                        C1_over_2CS=float(np.log10(C1.max() / CP0v.max())), CP_over_2CS=float(np.log10(CPn.max() / CP0v.max())),
                                        CP_over_gCSl=float(np.log10(CPn.max() / (G1X * CSx).max())), krec_over_gCSl=float(np.log10(krec.max() / (G1X * CSx).max())),
                                        split_frac_1=SPF.get((mu, XD, 1)), split_frac_7=SPF.get((mu, XD, 7)), FR=FR, DJ_over_U_1=SPU.get((mu, XD, 1)), DJ_over_U_7=SPU.get((mu, XD, 7)),
                                        q=[(s_, QY[(mu, s_)]) for s_ in YS], k1p=float(K1M[mu][N - 1].max()), DZP=float(np.max(DZP)), DZf=float(np.max(DZf)))
                        try:
                            ip_ = int(np.argmax(krec)); bsh_ = lambda a_: np.broadcast_to(a_, krec.shape).ravel(); pick_ = lambda a_: float(bsh_(a_)[ip_])
                            tinv_ = 1 / bsh_(nX); lmh_ = 1 / np.sqrt(bsh_(q['lamM'])); KRb_ = bsh_(Krec)
                            PATT[mu].update(krec_sup=dict(Tinv=float(tinv_[ip_]), lamM_mh=float(lmh_[ip_]), Krec=float(KRb_[ip_]), KS=float(KS), KRC1=KRC1,
                                                      tC1=pick_(KSK * SQ(7) * KRC1 * C1k), tz1=pick_(KSK * SQ(7) * z1 * math.sqrt(mu) * C1), tz2=pick_(KSK * SQ(7) * z2 * mu * CShm),
                                                      tRS=pick_(mu * RS * CShm), C1k=pick_(C1k), C1=pick_(C1), gCS=pick_(CP0v), krec=float(bsh_(krec)[ip_]),
                                                      gCS_sup=float(CP0v.max()), C1_sup=float(C1.max())),
                                        Krec_T_share=float((tinv_ >= lmh_).mean()), Krec_T_over_rot_med=float(np.median(np.log10(tinv_ / lmh_))),
                                        Krec_T_over_rot_minmax=(float(np.log10(tinv_ / lmh_).min()), float(np.log10(tinv_ / lmh_).max())),
                                        Krec_med=float(np.median(KRb_)), Krec_max=float(KRb_.max()))
                            C7_ = bsh_(C1W[(mu, x, 7)]); c7 = float(C7_[ip_]); kd_ = {}
                            for k_ in ('s2', 's3'):
                                for s_ in (0.99, 0.5):
                                    if (mu, x, (k_, s_)) in C1W2:
                                        kd_['%s_%g' % (k_, s_)] = float(bsh_(C1W2[(mu, x, (k_, s_))])[ip_]) / c7
                            if 's2_0.99' in kd_ and 's3_0.99' in kd_:
                                e2_ = math.log(kd_['s2_0.99']) / math.log(0.99); e3_ = math.log(kd_['s3_0.99']) / math.log(0.99)
                                kd_.update(share2=e2_, share3=e3_, share1=1 - e2_ - e3_, half2=math.log10(kd_['s2_0.5']), half3=math.log10(kd_['s3_0.5']))
                            kGp_ = math.sqrt(tinv_[ip_] ** 2 + 6 * lmh_[ip_] ** 2)
                            kd_.update(C1G=c7, kGamma=kGp_, omega=kGp_ / (SQ(7) * float(KRb_[ip_])))
                            PATT[mu]['krec_sup']['kinds'] = kd_
                            if 'rJ' in SKA:                                              # SCOPE-K: the joint ratio at k_rec's supremum
                                try:
                                    SK_STAT.setdefault('rJ_krec_sup', {})['%g|%g|%g' % (mu, t1, t2)] = float(bsh_(SKA['rJ'])[ip_])
                                except Exception as e__:
                                    SK_STAT['rJ_err4'] = repr(e__)
                            if K16:
                                ipo_ = int(np.argmax(krec_old16))
                                PATT[mu]['k16'] = dict(krec_over_old=float(np.log10(krec.max() / krec_old16.max())), omega_at_sup=float(bsh_(omg)[ip_]),
                                                       omega_grid_at_sup=float(bsh_(wpick)[ip_]), omega_at_old_sup=float(bsh_(omg)[ipo_]),
                                                       C1k_over_KC1G_at_old_sup=float(bsh_(C1kk)[ipo_] / bsh_(C1W[(mu, x, 7)])[ipo_]),
                                                       omega_med=float(np.median(omg)), omega_min=float(omg.min()), omega_max=float(omg.max()))
                        except Exception as e_:
                            PATT[mu]['krec_sup_err'] = repr(e_)
                    if x == XD and not PON:
                        lead = np.argmax(np.array([G1X * CSx, C1, krec]), axis=0)
                        C1o = C1Yo[mu]; xo = min(0.25, 1.6 * (1 - HMAX) * XD)
                        krec_o = 1.2 * (K0 * SQ(7) * (C1o + z1 * math.sqrt(mu) * C1o + z2 * mu * CSx) + mu * r0 * CSx)
                        CPo = np.maximum.reduce([G1X * CSx, C1o, krec_o]) / (1 - xo)
                        CPn = fx * np.maximum.reduce([G1X * CSx, C1, krec])
                        ZATT[mu].update(CP_ratio_max=float(np.log10(CPn.max() / CPo.max())), CP_ratio_med=float(np.median(np.log10(CPn / CPo))),
                                        lead_frac=[float((lead == i_).mean()) for i_ in range(3)], krec_over_C1=float(np.log10(krec.max() / C1.max())),
                                        C1_over_2CS=float(np.log10(C1.max() / (G1X * CSx).max())), CP_over_2CS=float(np.log10(CPn.max() / (G1X * CSx).max())))
                    krec = SL_KRS * krec                                                 # SCOPE-L P16
                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2); d['CPr_ab'] = (fx, C1rx_, krecr)
                    d['ent'] = (CP0v, C1, krec)                                      # G0s: the entries of C_P^v (= s_*'s at N = 4)
                    d['CPp'] = np.maximum(CP0v, C1)                                  # P-GRD27: C_P' (s_P' has orders zero and one only)
                    d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, krec0]); d['CsW'] = d['CP']
                    xT2_ = x * (R22[mu] if (os.environ.get('P22T2', '0') == '1' or os.environ.get('P23REC', '0') == '1') else 1.0)
                    lamt = (face(k1mu) + 2 * xT2_) / (1 - xT2_); lamt2 = (face(k1m[2]) + 2 * xT2_) / (1 - xT2_)
                    sig_x = face(k2) * np.sqrt(facearea[:, -1]) / (1 - x)
                    sq = math.sqrt(mu)
                    w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
                    w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
                    w1t, w2t = face(w1), face(w2_)
                    d['X1'] = np.sqrt(FQ['px3'] * (1 + w1t)); d['X2'] = np.sqrt(FQ['px4h']) * (SQ(602) * lamt + np.sqrt(2 * w2t)); d['X2p'] = np.sqrt(FQ['px4h']) * SQ(602) * sig_x
                    d['Y1'] = np.sqrt(FQ['t3']) * (1 + 7 * lamt2); d['Y1p'] = 7 * np.sqrt(FQ['t3']) * sig_x
                    if UON:
                        lG, lJG = lDJ(mu, x, 7); lGam = face(lG + lJG)                    # [l(V_Gamma)]_t = the k-term of C_1^Gamma
                        l2 = face(KSK + sq * (KSK * DZP + RS) + FA * aAf(mu, 49, True) + 7 * x * R22F(mu) * (k1m[2] + 2) / (1 - (x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x)))   # [l(V_2)]_t
                        d['X1u'] = np.sqrt(FQ['px3'] / 2) * (1 + np.sqrt(w1t))                # / q_3
                        d['X2u'] = np.sqrt(FQ['px4h']) * (lGam + sq * np.sqrt(w2t))            # / q_4
                        d['X2pu'] = SQ(301) * np.sqrt(FQ['px4h']) * sig_x                       # / (q_4 T (mu/nu)^2)
                        d['Y1u'] = np.sqrt(mu * FQ['t30'] + FQ['t31'] * l2 ** 2)
                        d['Y1pu'] = 7 * np.sqrt(FQ['t31']) * sig_x                              # / (mu/nu)^(3/2)
                        if UMON:                                                                 # Y^l_1: u_M constant on each face, the best of a grid
                            UG = np.exp(np.linspace(math.log(0.1), math.log(1e5), 49))
                            vr_ = F4['v6R3'].reshape(sh[0], -1); D2_ = (Ddg ** 2).reshape(sh[0], -1); G2_ = (2 * dgam ** 2).reshape(sh[0], -1)
                            t30u = np.max(vr_[:, :, None] * (UG[None, None, :] + 18 * D2_[:, :, None] / UG[None, None, :]), axis=1)
                            t31u = np.max(vr_ * G2_, axis=1)[:, None] / UG[None, :]
                            obj_ = mu * t30u + t31u * l2[:, None] ** 2; iu_ = np.argmin(obj_, axis=1); ar_ = np.arange(sh[0])
                            d['Y1u'] = np.sqrt(obj_[ar_, iu_]); d['Y1pu'] = 7 * np.sqrt(t31u[ar_, iu_]) * sig_x
                            if x == XD:
                                PATT[mu].update(uM_med=float(np.median(UG[iu_])), uM_min=float(UG[iu_].min()), uM_max=float(UG[iu_].max()),
                                                Y1l_over_Y1u=float(np.log10((d['Y1u'] / np.sqrt(mu * FQ['t30'] + FQ['t31'] * l2 ** 2)).max())))
                        if x == XD:
                            PATT[mu].update(X1u_over_X1=float(np.log10((d['X1u'] / d['X1']).max())), X2u_over_X2=float(np.log10((d['X2u'] / d['X2']).max())),
                                            Y1u_over_Y1=float(np.log10((d['Y1u'] / d['Y1']).max())), lGam=float(lGam.max()), l2=float(l2.max()),
                                            lamt_602=float((SQ(602) * lamt).max()), lamt2_7=float((1 + 7 * lamt2).max()), t31_over_t3=float(np.log10((FQ['t31'] / FQ['t3']).max())))
                        if SH_SM:                                                        # SCOPE-H: the S_M levers, each a min with the old constant
                            nf_ = sh[0]; rsh_ = lambda a_: (np.reshape(a_, sh) if np.size(a_) == np.prod(sh) else np.broadcast_to(a_, sh)).reshape(nf_, -1); fmx_ = lambda a_: rsh_(a_).max(axis=1)
                            kkf_ = kk2t; X1o_ = d['X1u'].copy(); Y1o_ = d['Y1u'].copy(); X2o_ = d['X2u'].copy(); d['SMold'] = (X1o_, Y1o_, X2o_)
                            if SH_SMR:                                                   # first derivatives against k_2', the rest against k_mu
                                r2p_ = np.sqrt(fmx_(k2p_) / kkf_); rmu_ = np.sqrt(fmx_(kmu_) / kkf_)
                                d['X1u'] = np.minimum(d['X1u'], np.sqrt(FQ['px3'] / 2) * (r2p_ + np.sqrt(w1t) * rmu_))
                                SK_X1 = os.environ.get('SK_X1', '0')
                                if SK_X1 != '0':                                         # SCOPE-K: R'_(J,B) is a sum of monomials in Psi_C (zeroth order)
                                    X1s_ = d['X1u'].copy()
                                    if SK_X1 == '1':
                                        r0_ = np.sqrt(fmx_(k0u_) / kkf_); X1k_ = np.sqrt(FQ['px3'] / 2) * (r2p_ + np.sqrt(w1t) * r0_)
                                    else:                                                # |a + b| <= (k_2' P_1)^1/2 + (w1 k_0^j P_0)^1/2 <= (k_2' + w1 k_0^j)^1/2 (P_1 + P_0)^1/2
                                        X1k_ = np.sqrt(FQ['px3'] / 2) * np.sqrt(fmx_(k2p_ + w1 * k0u_) / kkf_)
                                    d['X1u'] = np.minimum(d['X1u'], X1k_)
                                    if x == XD:
                                        SK_STAT.setdefault('x1', {})['%g' % mu] = [float(np.quantile(np.log10(d['X1u'] / X1s_), p__)) for p__ in (0, 0.5, 1)]
                                d['X2u'] = np.minimum(d['X2u'], np.sqrt(FQ['px4h']) * (fmx_(lG * np.sqrt(k2p_) + lJG * np.sqrt(kmu_)) / np.sqrt(kkf_) + sq * np.sqrt(w2t) * rmu_))
                            vr_ = rsh_(F4['v6R3']); D_ = rsh_(Ddg); LG_ = rsh_(P21LG * np.ones_like(c)); G2_ = rsh_(dgam ** 2)
                            kpf_ = rsh_(k2p_) if SH_SMR else kkf_[:, None]
                            if SH_YCOL:                                                  # the column of D^2 Psi_B along the curves (V_2: 49 words)
                                xr2_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x
                                nl2_ = P21NL * 7 / (1 - xr2_); kp2_ = k1m[2]
                                if SH_EX1:
                                    lDg2_ = SD_G1 * KSK * nl2_ * (R22F(mu) * x + HMAX * (1 - xr2_))
                                    lJg2_ = (sq * (SD_LZ * DZP + dgam * RS * (1 - HMAX)) + SD_G1 * aAf(mu, 49, True)
                                             + SD_G1 * nl2_ * (R22F(mu) * x * (kp2_ - KSK + 2) + HMAX * (1 - xr2_) * (kp2_ - KSK)))
                                else:
                                    lDg2_ = SD_G1 * KSK * nl2_ * (R22F(mu) * x + HMAX)
                                    lJg2_ = (sq * (SD_LZ * DZP + dgam * RS) + SD_G1 * FA * aAf(mu, 49, True)
                                             + SD_G1 * nl2_ * (R22F(mu) * x * (kp2_ - KSK + 2) + HMAX * (kp2_ - KSK + 2 * xr2_)))
                                LP2_ = rsh_((np.sqrt(SD_LEAD * SD_KDIR) + lDg2_ * np.sqrt(k2p_) + lJg2_ * np.sqrt(kmu_)) ** 2)
                            bY_ = None; bU_ = None; bF_ = None
                            YCON_ = os.environ.get('SH_YCON', '0') == '1'                # P-GRD25: only options whose part with rho is at most the old one
                            Y1po_ = d['Y1pu'].copy()
                            SK_YT = os.environ.get('SK_YT', '0') == '1'
                            if SK_YT:                                                    # SCOPE-K: u_M per face from the old part, |dg|^2 = |dg~|^2 + |dg^par|^2
                                uM_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2
                                Ypt_o_ = 7 * np.sqrt((vr_ * 2 * rsh_(SD_GT ** 2 + SD_GL2)).max(axis=1) / uM_) * sig_x
                                g1v_ = (vr_ * rsh_(SD_G1 ** 2)).max(axis=1)
                            _pfo = []                                                    # PREFLIGHT (item 5): every option's Y per face
                            for u_ in SH_UGS:
                                ypn_ = 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / u_) * sig_x      # the part with rho at this weight, as below
                                for fm_ in (1, 2):
                                    cA_ = (u_ + 18 * D_ ** 2 / u_) if fm_ == 1 else (u_ + 6 * D_ + 6 * LG_); cB_ = (2.0 if fm_ == 1 else 1.0) / u_
                                    p1_ = mu * (vr_ * cA_ * kpf_).max(axis=1) / kkf_
                                    if SH_YCOL:
                                        p2_ = (vr_ * cB_ * LP2_).max(axis=1) / kkf_
                                    else:
                                        p2_ = (vr_ * cB_ * G2_).max(axis=1) * l2 ** 2
                                    o_ = p1_ + p2_
                                    if YCON_:
                                        if SK_YT:
                                            ypt_ = 7 * np.sqrt(g1v_ * (2.0 if fm_ == 1 else 1.0) / u_) * sig_x
                                            o_ = np.where((ypt_ * d['X1u'] <= Ypt_o_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypt_ <= Ypt_o_), o_, np.inf)
                                        else:
                                            o_ = np.where((ypn_ * d['X1u'] <= Y1po_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypn_ <= Y1po_), o_, np.inf)
                                    if 'opt' in PF_TAU:
                                        _pfo.append((u_, fm_, np.broadcast_to(o_, (nf_,)).copy()))
                                    if bY_ is None:
                                        bY_ = o_; bU_ = np.full(nf_, u_); bF_ = np.full(nf_, fm_)
                                    else:
                                        k_ = o_ < bY_; bY_ = np.where(k_, o_, bY_); bU_ = np.where(k_, u_, bU_); bF_ = np.where(k_, fm_, bF_)
                            Y1n_ = np.sqrt(bY_); tk_ = Y1n_ < d['Y1u']
                            if 'opt' in PF_TAU:                                          # PREFLIGHT (item 5): row 0 = the old option
                                _bc = lambda a_: np.broadcast_to(np.asarray(a_, float), (nf_,))
                                _Yo = np.array([np.sqrt(o__) for (_u, _f, o__) in _pfo])
                                if SK_YT:
                                    _Ypo = np.array([_bc(7 * np.sqrt(g1v_ * (2.0 if _f == 1 else 1.0) / _u) * sig_x) for (_u, _f, _o) in _pfo])
                                else:
                                    _Ypo = np.array([_bc(7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / _u) * sig_x) for (_u, _f, _o) in _pfo])
                                d['PF_OPT'] = dict(Y=np.vstack([_bc(d['Y1u'])[None], _Yo]), Yp=np.vstack([_bc(Y1po_)[None], _Ypo]))
                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])
                            try:                                                         # P-GRD26 P10x: P10 at every level x
                                uMx_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2
                                cx_ = np.log10(np.sqrt(mu * uMx_ * vr_.max(axis=1)) / Y1n_)
                                cxp_ = cx_ + np.log10(np.broadcast_to(X1o_ / d['X1u'], cx_.shape))
                                SK_STAT.setdefault('p10x', {})['%g|%g' % (mu, x)] = [(float(cx_[tk_].min()) if np.any(tk_) else None),
                                                                                    (float(cxp_[tk_].min()) if np.any(tk_) else None), float(np.mean(tk_))]
                            except Exception as e__:
                                SK_STAT['p10x_err'] = repr(e__)
                            if x == XD and ('%g' % mu) not in SK_STAT.get('p9', {}):          # SCOPE-K P9: diagnostic only
                                try:
                                    u2_ = bU_[:, None]; f2_ = bF_[:, None]; qq_ = lambda a_: [float(np.quantile(a_, p__)) for p__ in (0, 0.5, 1)]
                                    cA2_ = np.where(f2_ == 1, u2_ + 18 * D_ ** 2 / u2_, u2_ + 6 * D_ + 6 * LG_); cB2_ = np.where(f2_ == 1, 2.0, 1.0) / u2_
                                    p1c_ = mu * (vr_ * cA2_ * kpf_).max(axis=1) / kkf_
                                    p2c_ = ((vr_ * cB2_ * LP2_).max(axis=1) / kkf_) if SH_YCOL else ((vr_ * cB2_ * G2_).max(axis=1) * l2 ** 2)
                                    s1_ = p1c_ / (p1c_ + p2c_); XY_ = np.broadcast_to(d['X1u'] * d['Y1u'], (nf_,)); im_ = int(np.argmax(XY_))
                                    r9_ = dict(p1_share=(qq_(s1_[tk_]) if np.any(tk_) else None), p1_share_at_XYmax=float(s1_[im_]), new_at_XYmax=bool(np.broadcast_to(tk_, (nf_,))[im_]),
                                               u_at_XYmax=float(bU_[im_]), form_at_XYmax=int(bF_[im_]), new_share=float(np.mean(tk_)))
                                    if SH_SMR:
                                        xa_ = np.broadcast_to(r2p_, (nf_,)); xb_ = np.broadcast_to(np.sqrt(w1t) * rmu_, (nf_,))
                                        r9_.update(x1_rem_share=qq_(xb_ / (xa_ + xb_)), x1_rem_share_at_XYmax=float(xb_[im_] / (xa_[im_] + xb_[im_])))
                                    if SH_YCOL:
                                        la_ = rsh_(np.sqrt(SD_LEAD * SD_KDIR)) / np.sqrt(LP2_); jm_ = np.argmax(vr_ * LP2_, axis=1)
                                        lf_ = la_[np.arange(nf_), jm_]; r9_.update(lead_share=qq_(lf_), lead_share_at_XYmax=float(lf_[im_]))
                                    uM9_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2              # P10: u_M per face, from the old part with rho
                                    Ylo_ = np.sqrt(mu * uM9_ * vr_.max(axis=1))                             # a lower bound of the text's old Y^l (its u-part at u_M alone)
                                    c10_ = np.log10(Ylo_ / Y1n_); r9_.update(yhalf_cert_min=(float(c10_[tk_].min()) if np.any(tk_) else None),
                                                                            yhalf_cert_q=(qq_(c10_[tk_]) if np.any(tk_) else None), uM9=qq_(uM9_))
                                    SK_STAT.setdefault('p9', {})['%g' % mu] = r9_
                                except Exception as e__:
                                    SK_STAT['p9_err'] = repr(e__)
                            d['Y1pu'] = np.where(tk_, 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / bU_) * sig_x, d['Y1pu'])   # the part with rho at the new weight (|dg^1| <= |dg|)
                            if SK_YT:                                                    # SCOPE-K: the text's part with rho of the chosen option
                                d['Y1pu'] = np.where(tk_, 7 * np.sqrt(g1v_ * np.where(bF_ == 1, 2.0, 1.0) / bU_) * sig_x, d['Y1pu'])
                                if x == XD:
                                    SK_STAT.setdefault('yt', {})['%g' % mu] = dict(textold_over_evalold=[float(np.quantile(np.log10(Ypt_o_ / Y1po_), p__)) for p__ in (0, 0.5, 1)],
                                                                                  u=[float(np.quantile(bU_, p__)) for p__ in (0, 0.5, 1)], uM=[float(np.quantile(uM_, p__)) for p__ in (0, 0.5, 1)],
                                                                                  form2=float(np.mean(bF_ == 2)), new_share=float(tk_.mean()))
                            if x == XD:                                                  # P-GRD25: the part with rho of the chosen option against the old one
                                ypt_ = 7 * np.sqrt((vr_ * rsh_(SD_G1 ** 2)).max(axis=1) * np.where(bF_ == 1, 2.0, 1.0) / bU_) * sig_x
                                rq_ = lambda a_: float(np.log10(np.where(tk_, a_ / Y1po_, 1.0).max()))
                                PATT[mu]['shycon'] = dict(on=YCON_, Yp_eval_over_old=rq_(d['Y1pu']), Yp_text_over_old=rq_(ypt_), new_share=float(tk_.mean()))
                            if x == XD:
                                q_ = lambda a_: [float(np.quantile(a_, p__)) for p__ in (0, 0.5, 1)]
                                PATT[mu]['shsm'] = dict(X1=q_(np.log10(d['X1u'] / X1o_)), Y1=q_(np.log10(d['Y1u'] / Y1o_)), X2=q_(np.log10(d['X2u'] / X2o_)),
                                                        Y1_new_share=float(tk_.mean()), uY=q_(bU_), k2p_over_k2=q_(fmx_(k2p_) / kkf_), kmu_over_k2=q_(fmx_(kmu_) / kkf_))
                    d['CSN'] = {}
                    for th in thl:
                        nu = mu ** th; fn = K1M[nu][0] * 4; C10v = C10n_E[nu]
                        d['CSN'][th] = (fx * np.maximum(C1rx_, fn * C1rx_ + k2), fx * np.maximum.reduce([CP00v, C10v, fn * np.maximum(C00mx, C10v)]))
                        if PON:
                            d.setdefault('CSNt', {})[th] = np.array([math.log(4 * nu ** -2 * (fx * np.maximum(t_ * C1rx_, t_ * fn * C1rx_ + k2)).max()) for t_ in TLEV])
                else:
                    fct = k1m[mP] * SQ(2 * Mm(mP)); fN = k1m[N - 4] * SQ(2 * Mm(N - 4)); fNu = k1j[N - 4] * SQ(2 * Mm(N - 4))
                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, fct * np.maximum(CSx, C1)])
                    d['CPr'] = fx * np.maximum(C1rx_, fct * C1rx_ + k2); d['CPr_ab'] = (fx, C1rx_, fct * C1rx_)
                    d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, fct * np.maximum(C00mx, C10m)])
                    d['CsW'] = fx * np.maximum.reduce([CP0v, C1, fN * np.maximum(CSx, C1)])
                    d['CsrW'] = fx * np.maximum(C1rx_, fN * C1rx_ + k2)
                    if PON:
                        if FAM:                                                       # lem:tl5-hfp-low: M_p^(m) in the parts with E_g
                            MpS = lambda m_: np.sqrt(sum((RF_MPCS * (CShm if b_ == 0 else CSfm)) ** 2 for b_ in range(m_ + 2)))     # C_S part (h at b = 0)
                            MpC = lambda m_: np.sqrt(sum((RF_MPC1 * C1W[(mu, x, 7 ** b_)]) ** 2 for b_ in range(m_ + 2)))              # C_1 part
                            Mp = lambda m_: np.sqrt(MpS(m_) ** 2 + MpC(m_) ** 2)
                            C1e = S_C1E * C1
                            k1core = KSK * (1 + math.sqrt(mu) * DZP) + math.sqrt(mu) * RS          # k_1 without its coupling part
                            cpl = lambda m_: (k1m[m_] - k1core) * Mp(m_)                            # (1 - s_1^v)^-1 alpha_A^(m,mu) M_p^(m)
                            if N17:                                                                 # G0s: def:tl5-hfn-constants (P-GRD17)
                                kG6 = np.sqrt(1 / nX ** 2 + 6 / q['lamM']); omg6 = kG6 / (SQ(7) * Krec)
                                C1kl6 = C1W[(mu, x, 7)].copy(); wpk6 = np.ones_like(omg6)
                                for w_ in OMG:                                                      # the smallest grid omega >= omega(p)
                                    m_ = omg6 <= w_ * (1 + 1e-12); C1kl6 = np.where(m_, C1W2[(mu, x, ('w', w_))], C1kl6); wpk6 = np.where(m_, w_, wpk6)
                                C1kB = Krec * C1kl6                                                 # C_1^k(Gamma B), lem:tl5-hfn-fam
                                z1k6 = 3 * np.sqrt(ZT ** 2 / nX ** 2 + 6 * DZ1 ** 2 / q['lamM']); z2k6 = 2 * DZ2 * kG6
                                krn = lambda CSb_: S_KS * KS * (S_C1K * C1kB + z1k6 * math.sqrt(mu) * C1e + z2k6 * mu * CSb_) + mu * RS * CSb_
                                krn_h, krn_f = krn(CShm), krn(CSfm)                                 # B = empty (C_S^h), |B| >= 1 (C_S^f)
                                if T_SPLIT:                                                         # G0t: P-GRD18 at p, N >= 6 (eq:tl5-hfr-low)
                                    krnk_ = np.maximum(krn_h, krn_f)
                                    r18 = usplit(mu, x, C1e, CShm, CSfm, keep=(S_DG is not None and XGD is not None and abs(x - XGD) < 1e-12))
                                    krn_h, krn_f = r18['eh'], r18['ef']
                                    u18rec(mu, x, r18, krnk_, d)
                                    if 'n18' in d:
                                        d['n18'].update(cpl1=bc8(cpl(mP)), cpl2=bc8(cpl(N - 4)), Mn2k=bc8(krnk_ + cpl(N - 4)))
                                Mn = lambda m_: (np.maximum(krn_h, krn_f) if m_ >= 1 else krn_h) + cpl(m_)
                                ent1, ent2 = Mn(mP), Mn(N - 4)
                                ent1, ent2 = SL_KRS * ent1, SL_KRS * ent2                   # SCOPE-L P16
                            else:
                                ent1, ent2 = k1m[mP] * Mp(mP), k1m[N - 4] * Mp(N - 4)
                            d['CP'] = fx * np.maximum.reduce([CP0v, C1e, ent1])
                            d['CsW'] = fx * np.maximum.reduce([CP0v, C1e, ent2])
                            d['ent'] = (CP0v, C1e, ent2)                                            # the entries of s_*'s term (m = N - 4)
                            d['ent1'] = (CP0v, C1e, ent1)                                           # the entries of C_P^v (m = m_P)
                            if N17:
                                try:                                                                # G0s: the round-17 diagnostics at this x
                                    bs_ = np.broadcast(CP0v, C1e, ent1, ent2, Krec, C1kl6).shape
                                    B_ = lambda a_: np.broadcast_to(a_, bs_).ravel()
                                    for m_, nm_ in ((mP, 'm1'), (N - 4, 'm2')):
                                        new_ = B_(Mn(m_)); old_ = B_(k1m[m_] * Mp(m_))
                                        PATT.setdefault(mu, {}).setdefault('n17', {}).setdefault('%g' % x, {})[nm_] = dict(
                                            Mn_over_kMp_sup=float(np.log10(new_.max() / old_.max())), Mn_over_kMp_med=float(np.median(np.log10(new_ / old_))),
                                            Mn_over_kMp_max=float(np.max(new_ / old_)), krn_over_k1core_Mp_max=float(np.max((new_ - B_(cpl(m_))) / B_(k1core * Mp(m_)))),
                                            coup_share_at_sup=float(B_(cpl(m_))[int(np.argmax(new_))] / new_.max()))
                                    PATT[mu]['n17']['%g' % x]['C1k_over_KC1l_sup'] = float(np.log10(B_(C1kB).max() / B_(Krec * C1W[(mu, x, 7)]).max()))
                                    PATT[mu]['n17']['%g' % x]['C1k_over_KC1l_med'] = float(np.median(np.log10(B_(C1kl6) / B_(C1W[(mu, x, 7)]))))
                                    PATT[mu]['n17']['%g' % x]['h_lead_frac'] = float((B_(krn_h) >= B_(krn_f)).mean())
                                    if 'rJ' in SKA:                                      # SCOPE-K: the joint ratio at the supremum of the entry M^(N-4)
                                        try:
                                            SK_STAT.setdefault('rJ_M2_sup', {})['%g|%g|%g|%g' % (mu, t1, t2, x)] = float(B_(SKA['rJ'])[int(np.argmax(B_(Mn(N - 4))))])
                                        except Exception as e__:
                                            SK_STAT['rJ_err6'] = repr(e__)
                                except Exception as e_:
                                    PATT.setdefault(mu, {})['n17_err'] = repr(e_)
                                if S_DG is not None and abs(x - S_DG[2]) < 1e-12:
                                    d['n17'] = dict(CP0=CP0v, C1=C1e, kMp1=k1m[mP] * Mp(mP), kMp2=k1m[N - 4] * Mp(N - 4), Mn1=ent1, Mn2=ent2,
                                                    krn_h=krn_h, krn_f=krn_f, cpl1=cpl(mP), cpl2=cpl(N - 4), k1_1=k1m[mP], k1_2=k1m[N - 4], k1core=k1core,
                                                    KSKr=KS * Krec, Krec=Krec, kG=kG6, omg=omg6, wpk=wpk6, C1kB=C1kB, KC1l=Krec * C1W[(mu, x, 7)], C1l=C1W[(mu, x, 7)],
                                                    tC1k=S_KS * KS * S_C1K * C1kB, tz1=S_KS * KS * z1k6 * math.sqrt(mu) * C1e,
                                                    tz2h=S_KS * KS * z2k6 * mu * CShm, tz2f=S_KS * KS * z2k6 * mu * CSfm, tRSh=mu * RS * CShm, tRSf=mu * RS * CSfm,
                                                    Mp1=Mp(mP), Mp2=Mp(N - 4), MpC2=MpC(N - 4), MpS2=MpS(N - 4), CSh=CShm, CSf=CSfm, z1k=z1k6, z2k=z2k6)
                        d['CSNt6'] = np.array([math.log(4 * mu ** (-N / 2) * (fx * np.maximum(t_ * C1rx_, t_ * fN * C1rx_ + k2)).max()) for t_ in TLEV])
                        if x == XD:
                            _ld6 = np.argmax(np.stack(np.broadcast_arrays(CP0v, C1, d['ent1'][2] if FAM else fct * np.maximum(CSx, C1))), axis=0)
                            PATT[mu] = dict(PATT.get(mu, {}), CP=float(np.log10(d['CP'].max())), CsW=float(np.log10(d['CsW'].max())), FR=FR, q=[(s_, QY[(mu, s_)]) for s_ in YS],
                                            lead_frac=[float((_ld6 == i_).mean()) for i_ in range(3)], CP_over_2CS=float(np.log10(d['CP'].max() / CP0v.max())),
                                            C1_over_2CS=float(np.log10(C1.max() / CP0v.max())), CP_over_gCSl=float(np.log10(d['CP'].max() / (G1X * CSx).max())),
                                            Mp1_over_C1=float(np.log10((Mp(mP) / C1).max())) if FAM else None, Mp2_over_C1=float(np.log10((Mp(N - 4) / C1).max())) if FAM else None,
                                            old1=float(np.log10(SQ(2 * Mm(mP)))), old2=float(np.log10(SQ(2 * Mm(N - 4)))),
                                            split_frac_1=SPF.get((mu, XD, 1)), k1p=float(K1M[mu][N - 1].max()))
                            if FAM:
                                try:                                                     # G0r: M_p split into its C_1 and C_S parts
                                    for m_, nm_ in ((N - 4, 'Mp2'), (mP, 'Mp1')):
                                        Mt_ = np.broadcast_to(k1m[m_] * Mp(m_), CP0v.shape); ip_ = int(np.argmax(Mt_))
                                        MC_ = np.broadcast_to(MpC(m_), CP0v.shape); MS_ = np.broadcast_to(MpS(m_), CP0v.shape); MM_ = np.broadcast_to(Mp(m_), CP0v.shape)
                                        PATT[mu][nm_ + '_split'] = dict(C1share_at_sup=float(MC_[ip_] ** 2 / MM_[ip_] ** 2), CSshare_at_sup=float(MS_[ip_] ** 2 / MM_[ip_] ** 2),
                                                                        C1_over_M_sup=float(np.log10(MC_.max() / MM_.max())), CS_over_M_sup=float(np.log10(MS_.max() / MM_.max())),
                                                                        C1share_med=float(np.median(MC_ ** 2 / MM_ ** 2)), C1lead_frac=float((MC_ >= MS_).mean()),
                                                                        kM_over_CP0=float(np.log10(Mt_.max() / CP0v.max())), kM_over_C1=float(np.log10(Mt_.max() / np.max(C1))))
                                except Exception as e_:
                                    PATT[mu]['Mp_split_err'] = repr(e_)
                        if FAM and x in XDG6:
                            try:                                                         # G0r additions (2): alpha_A in k_1, C_1({ZB}) against M_p^(2)
                                a2_ = {}
                                for m_, nm_, arr_ in ((mP, 'CP', d['CP']), (N - 4, 'CsW', d['CsW'])):
                                    ip_ = int(np.argmax(np.broadcast_to(arr_, CP0v.shape)))
                                    k1_ = np.broadcast_to(k1m[m_], CP0v.shape); al_ = k1_ - np.broadcast_to(KSK * (1 + math.sqrt(mu) * DZP) + math.sqrt(mu) * RS, CP0v.shape)
                                    M2_ = np.broadcast_to(Mp(N - 4), CP0v.shape); C7_ = np.broadcast_to(C1W[(mu, x, 7)], CP0v.shape)
                                    lead_ = int(np.argmax([float(np.broadcast_to(CP0v, CP0v.shape)[ip_]), float(np.broadcast_to(C1, CP0v.shape)[ip_]), float((k1_ * np.broadcast_to(Mp(m_), CP0v.shape))[ip_])]))
                                    a2_[nm_] = dict(m=m_, alpha_share=float(al_[ip_] / k1_[ip_]), k1=float(k1_[ip_]), alpha_share_med=float(np.median(al_ / k1_)),
                                                    C1ZB_over_Mp2=float(np.log10(C7_[ip_] / M2_[ip_])), C1ZB_over_Mp2_sup=float(np.log10(C7_.max() / M2_.max())),
                                                    C1ZB_over_C1=float(np.log10(C7_[ip_] / np.broadcast_to(C1, CP0v.shape)[ip_])), lead=lead_,
                                                    Mp_m_over_Mp2=float(np.log10(np.broadcast_to(Mp(m_), CP0v.shape)[ip_] / M2_[ip_])))
                                A2D.setdefault(mu, {})['%g' % x] = a2_
                            except Exception as e_:
                                A2D.setdefault(mu, {})['err'] = repr(e_)
                    d['CsW0'] = fx * np.maximum.reduce([CP00v, C10m, fN * np.maximum(C00mx, C10m)])
                    d['Csru'] = fx * np.maximum(C1rx_, fNu * C1rx_ + k2)
                    d['Cs0u'] = fx * np.maximum.reduce([CP00v, C10g_E, fNu * np.maximum(C00mx, C10g_E)])
                _t2 = (os.environ.get('P22T2', '0') == '1' or os.environ.get('P23REC', '0') == '1'); d['kA'] = (k1mu + 2 * x * (R22[mu] if _t2 else 1.0)) / (1 - x * (R22[mu] if _t2 else 1.0))
                XC[x] = d
            if mu in PATT and RFS is not None and mu in RFS:
                PATT[mu]['rf'] = RFS[mu]['info']
            if mu in PATT and mu in A2D:
                PATT[mu]['a2'] = A2D[mu]
            if N == 4:
                Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4']); SH_Y2O = Y2
                if SH_SM and SH_SMR:                                                     # SCOPE-H: Y_2 with a weight u, |Psi_B|^2 <= k_0^j P_0, |D_dg Psi_B|^2 <= k_gamma P_1
                    nf_ = sh[0]; rsh_ = lambda a_: (np.reshape(a_, sh) if np.size(a_) == np.prod(sh) else np.broadcast_to(a_, sh)).reshape(nf_, -1)
                    v4_ = rsh_(F4['v4R3']); D_ = rsh_(Ddg); LG_ = rsh_(P21LG * np.ones_like(c)); k0f_ = rsh_(k0u_); kgf_ = rsh_(SD_KG); b2_ = None
                    for u_ in SH_UGS:
                        for fm_ in (1, 2):
                            cA_ = (u_ + 8 * D_ ** 2 / u_) if fm_ == 1 else (u_ + 4 * D_ + 4 * LG_); cB_ = (2.0 if fm_ == 1 else 1.0) / u_
                            o_ = (v4_ * np.maximum(cA_ * k0f_, cB_ * kgf_)).max(axis=1) / kk2t
                            b2_ = o_ if b2_ is None else np.minimum(b2_, o_)
                    Y2o_ = Y2.copy(); Y2 = np.minimum(Y2, np.sqrt(b2_)); SH_Y2O = Y2o_
                    SH_STAT['Y2'] = [float(np.quantile(np.log10(Y2 / Y2o_), p__)) for p__ in (0, 0.5, 1)]
                wS = Om_t * mt * kk2t; wR = Om_t * mt * np.sqrt(kk2t); wE = Om_t * mt
            # per sb: the x-dependent arrays; per (sb, theta): the scalars
            PRE = []
            for sb in SBLIST:
                g1 = 1 + 2 * sb
                RFP = {}
                kB = np.maximum(zfr, g1) * float(os.environ.get('G0V_KBS', '1'))
                Bm = C2.Nat(Lk, LR, sb, mu)
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                if RHON:
                    crho = lambda B_: [CG.S(n, 4, [B_.lm, None, B_.lm, None]) - 1 + sb * (CG.S(n, 6, [B_.bg, None, B_.lm, None, B_.lm, None]) - C2.G0C) for n in range(N + 1)]
                    crm = crho(Bm)
                    gxr = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (crm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                    THPl = {}
                    row.setdefault('crho', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = [float(np.median(c_)) for c_ in crm]
                    if RF_ROUTE and N >= 6:                                      # G0r: route (r): S_0[mu^-1.5 g k2 C_P^0], S_0[mu^-1.5 g k2 C_(P,0)^0]
                        RFP = dict(RFR=Snorm(mu ** -1.5 * gxr * k2 * CP0v, one2), RFE=Snorm(mu ** -1.5 * gxr * k2 * CP00v, one2), CP00sup=float(CP00v.max()),
                                   CP0sup=float(CP0v.max()))
                row.setdefault('csm', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = [[float(np.min(c_)), float(np.median(c_)), float(np.max(c_))] for c_ in csm]
                GJ = {'': np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))}
                if 'c9' in HYPS:
                    GJ['c9'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (9 * 2 ** jj + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if 'cfl' in HYPS:                                              # the reachable floor of c^nat: its b = 0 terms alone (Lambda = 0)
                    B0_ = C2.Nat([0 * x_ for x_ in Lk], [0 * x_ for x_ in LR], sb, mu)
                    cs0 = [C2.c2(n, B0_) + sb * C2.c3(n, B0_) for n in range(N + 1)]
                    GJ['cfl'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (cs0[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if 'nw' in HYPS:
                    GJ['nw'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if N == 4:
                    cMq1 = 480 + 96 * g1 * (SQ(5) + 0.25 + SQ(5)) * sb; cMq2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
                if DWS:
                    Bm7 = C2.Nat(Lk, LR, sb, 7 * mu)
                    cD = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
                    cD7 = [16 * sum(m_ * Bm7.lh(c_[0]) * Bm7.lh(c_[1]) * 7 ** (min(c_[2], c_[3]) / 2) * (0 if (N == 4 and c_ == (0, 0, 2, 2)) else 1)
                                    for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
                    aD = [sum(mu ** ((j - jj) / 2) * qq[j][jj] * cD7[jj] for jj in range(j + 1)) for j in range(N + 1)]
                    bDw = {'': [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] - cD[jj] + 1) for jj in range(j + 1)) for j in range(N + 1)],
                           'nw': [sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] - cD[jj] + 1) for jj in range(j + 1)) for j in range(N + 1)]}
                    row.setdefault('cD', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = dict(
                        cD=[float(np.median(c_)) for c_ in cD], cD7=[float(np.median(c_)) for c_ in cD7], csm=[float(np.median(c_)) for c_ in csm])
                    if P27_ON and N == 4:                                        # P-GRD27: the products of level four by the kinds of Phi_1, Phi_2
                        mP27 = min(1, N - 4); L27 = Bm.L
                        b1le = lambda ka, kb: (0.0 if kb == 0 else 2 * sum(math.comb(kb, j_) * L27[j_] for j_ in range(1, kb + 1) if kb - j_ <= ka + 1))
                        b1gt = lambda ka, kb: (0.0 if kb == 0 else 2 * sum(math.comb(kb, j_) * L27[j_] for j_ in range(1, kb + 1) if kb - j_ > ka + 1))
                        cB27 = [sum(m_ * Bm.lm(c_[0]) * Bm.lm(c_[2]) for c_, m_ in CG.comps(n, 4) if c_[1] >= N - 1 and c_[3] <= mP27) + 0 * L27[1] for n in range(N + 1)]
                        cF27 = [CG.S(n, 4, [Bm.lm, None, Bm.lm, Bm.b2]) - 1 for n in range(N + 1)]
                        cC27 = [sb * C2.c3(n, Bm) for n in range(N + 1)]
                        cV27 = [5 * CG.S(n, 5, [Bm.lm, None, Bm.lm, Bm.R, None])
                                + 16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (Bm.b1(c_[2]) - 1) * (Bm.b1(c_[3]) - 1) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
                        cO27 = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (b1le(c_[2], c_[3]) + b1le(c_[3], c_[2])) for c_, m_ in CG.comps(n, 4)) + 0 * L27[1] for n in range(N + 1)]
                        cZ27 = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (b1gt(c_[2], c_[3]) + b1gt(c_[3], c_[2])) for c_, m_ in CG.comps(n, 4)) + 0 * L27[1] for n in range(N + 1)]
                        cR27 = [cF27[n] - cB27[n] + cC27[n] for n in range(N + 1)]
                        err27 = max(float(np.max(np.abs(cB27[n] + cR27[n] + cV27[n] + cO27[n] + cZ27[n] - (csm[n] - cD[n])) / np.maximum(np.abs(csm[n] - cD[n]), 1e-300))) for n in range(N + 1))
                        assert err27 < 1e-9, ('P27 kinds do not add up', err27)
                        w727 = lambda cc_: [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * cc_[jj] for jj in range(j + 1)) for j in range(N + 1)]
                        if P27_S2:
                            bK27 = dict(B=w727(cB27), R=w727([cR27[n] + 1 for n in range(N + 1)]), V=w727(cV27), O=w727(cO27), Z=w727(cZ27))
                        else:
                            bK27 = dict(B=w727(cB27), R=w727([csm[n] - cD[n] - cB27[n] + 1 for n in range(N + 1)]))
                        q27 = lambda c_: [float(np.min(c_)), float(np.median(c_)), float(np.max(c_))]
                        P27STAT.setdefault('kinds', {})['%g|%g' % (mu, sb)] = dict(err=err27, cB=[q27(c_ + 0 * L27[1]) for c_ in cB27], cR=[q27(c_ + 0 * L27[1]) for c_ in cR27],
                                                                                 cV=[q27(c_ + 0 * L27[1]) for c_ in cV27], cO=[q27(c_) for c_ in cO27], cZ=[q27(c_) for c_ in cZ27],
                                                                                 cD=[q27(c_ + 0 * L27[1]) for c_ in cD], csm=[q27(c_ + 0 * L27[1]) for c_ in csm])
                THP = {}
                if SL_DG is not None:                                            # SCOPE-L P13
                    SLSB[sb] = dict(kB=kB, g1=g1, aD=(aD if DWS else None), bD=(bDw[''] if DWS else None), Bm=Bm, sbv=sb,
                                    bDt=([mu ** ((N - jj) / 2) * qq[N][jj] * 7 ** (jj / 2) * (csm[jj] - cD[jj] + 1) for jj in range(N + 1)] if DWS else None))   # P13b
                for th in thl:
                    if N == 4:
                        nu = mu ** th
                        Bn_ = C2.Nat(Lk, LR, sb, nu)
                        csn = [C2.c2(n, Bn_) + sb * C2.c3(n, Bn_) for n in range(N + 1)]
                        k3n_ = 1.6 * np.max(np.array([csn[j] + sum(nu ** ((j - jj) / 2) * bl[j][jj] * (csn[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        gRq_ = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gRq_)
                        if RHON:
                            crn = crho(Bn_)
                            THPl[th] = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (crn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                    elif th == 0.0:
                        B1 = C2.Nat(Lk, LR, sb, 1.0)
                        cs1 = [C2.c2(n, B1) + sb * C2.c3(n, B1) for n in range(N + 1)]
                        k3n_ = 1.6 * np.max(np.array([cs1[j] + sum(bl[j][jj] * (cs1[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        gR_ = np.sqrt(sum(mu ** j * sum(qq[j][jj] * 7 ** (jj / 2) * (cs1[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gR_)
                    else:
                        k3n_ = 1.6 * np.max(np.array([csm[j] + sum(mu ** ((j - jj) / 2) * bl[j][jj] * (csm[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        THP[th] = (k3n_, None)
                for gk, gx in GJ.items():
                    XA = {}
                    if DWS:
                        bD = bDw.get(gk, bDw[''])
                        KDf = lambda Cp, Kk: np.sqrt(sum((aD[j] * Cp + bD[j] * Kk) ** 2 for j in range(N + 1)))    # K^D (def:tl5-hfd-constants)
                        KDr = np.sqrt(sum((aD[j] + bD[j] * kB) ** 2 for j in range(N + 1)))                  # K^D_rho / C_(P,rho)
                    for x in XL:
                        dd = XC[x]
                        KK = np.maximum(CP0v * dd['kA'], dd['CP'] * kB); KKr = dd['CPr'] * kB; KK0 = np.maximum(CP00v * dd['kA'], dd['CP0'] * kB)
                        if DWS:
                            KD = KDf(dd['CP'], KK); KD0 = KDf(dd['CP0'], KK0)
                            if P27_ON and N == 4 and gk == '':                       # P-GRD27: s_P', P' and the kinds in K^D
                                CPp_ = dd['CPp']; KKp_ = np.maximum(CP0v * dd['kA'], CPp_ * kB)
                                KDn_ = np.sqrt(sum((aD[j] * CPp_ + bK27['B'][j] * KK + bK27['R'][j] * KKp_
                                                    + ((bK27['V'][j] * kB * CP0v + bK27['O'][j] * CP0v + bK27['Z'][j] * kB * CPp_) if P27_S2 else 0)) ** 2
                                                   for j in range(N + 1)))
                                if x == XD:
                                    P27STAT.setdefault('KD', {})['%g|%g' % (mu, sb)] = dict(
                                        new_over_old_max=float(np.log10(KDn_.max() / KD.max())), new_over_old_med=float(np.median(np.log10(KDn_ / KD))),
                                        CPp_over_CP_med=float(np.median(np.log10(CPp_ / dd['CP']))), KKp_over_KK_med=float(np.median(np.log10(KKp_ / KK))))
                                KD = KDn_
                            e = dict(ao=f0 * dd['CP'] + f2o * KD, ai=f1 * dd['CP'] + f2i * KD, aoL=f0 * dd['CP'], aiL=f1 * dd['CP'], aoP=f2o * KD, aiP=f2i * KD,
                                     KKlead=float((CP0v * dd['kA'] >= dd['CP'] * kB).mean()),
                                     Rrho=mu ** -1.5 * integ((f0 + f2o * KDr) * dd['CPr'], (f1 + f2i * KDr) * dd['CPr']),
                                     R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * KD0, f1 * dd['CP0'] + f2i * KD0))
                            if x == XD and gk == '' and mu in PATT:
                                PATT[mu].setdefault('KD_over_gK', {})['%g' % sb] = float(np.log10(KD.max() / (gx * KK).max()))
                        else:
                            e = dict(ao=f0 * dd['CP'] + f2o * gx * KK, ai=f1 * dd['CP'] + f2i * gx * KK,
                                     Rrho=mu ** -1.5 * integ(f0 * dd['CPr'] + f2o * gx * KKr, f1 * dd['CPr'] + f2i * gx * KKr),
                                     R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * gx * KK0, f1 * dd['CP0'] + f2i * gx * KK0))
                        if N == 4:
                            e['SMint'] = wS * (cMq1 * dd['X1'] * dd['Y1'] + cMq2 * dd['X2'] * Y2)
                            e['RMRi'] = wR * (cMq1 * dd['X1'] * dd['Y1p'] + cMq2 * dd['X2p'] * Y2)
                            e['RM0i'] = wR * (cMq1 * dd['X1'] * Y1pp + cMq2 * dd['X2'] * Y2pp)
                            e['EMi'] = wE * cMq2 * dd['X2p'] * Y2pp
                            if UON:
                                e['SMu'] = (wS * cMq1 * dd['X1u'] * dd['Y1u'], wS * cMq2 * dd['X2u'] * Y2)            # x q_3, x q_4
                                if 'SMold' in dd:                                                                    # SCOPE-H
                                    e['SMu_o'] = (wS * cMq1 * dd['SMold'][0] * dd['SMold'][1], wS * cMq2 * dd['SMold'][2] * SH_Y2O)
                                e['RMRu'] = (wR * cMq1 * dd['X1u'] * dd['Y1pu'], wR * cMq2 * dd['X2pu'] * Y2)        # x q_3 (mu/nu)^1.5, x q_4 T (mu/nu)^2
                                e['RM0u'] = (wR * cMq1 * dd['X1u'] * Y1pp, wR * cMq2 * dd['X2u'] * Y2pp)            # x mu^1.5 q_3, x mu^1.5 q_4
                                e['EMu'] = wE * cMq2 * dd['X2pu'] * Y2pp                                             # x q_4 T (mu/nu)^2 mu^1.5
                        if PON:
                            fx_, a_, b_ = dd['CPr_ab']
                            Ao = f0 + f2o * (KDr if DWS else gx * kB); Ai = f1 + f2i * (KDr if DWS else gx * kB)
                            rt_ = []
                            for t_ in TLEV:
                                Cr_ = fx_ * np.maximum(t_ * a_, t_ * b_ + k2)
                                rt_.append(mu ** -1.5 * integ(Ao * Cr_, Ai * Cr_))
                            e['Rrho'] = np.array(rt_)                                   # C_(P,rho)^p per level of t = q_3 T(y)
                        XA[x] = e
                    for th in thl:
                        k3n, gaux = THP[th]
                        if N == 4:
                            nu = mu ** th
                            conv_r = Snorm(0.25 * np.minimum(gaux, mu ** -0.5 * gx) * k2, one2)
                            if RHON:
                                conv_r = Snorm(0.25 * np.minimum(THPl[th], mu ** -0.5 * gxr) * k2, one2)
                            lrs = {x: math.log(4 * nu ** -2 * XC[x]['CSN'][th][0].max()) for x in XL}; les = {x: math.log(4 * nu ** -2 * XC[x]['CSN'][th][1].max()) for x in XL}
                        elif th == 0.0:
                            conv_r = Snorm(0.25 * gaux * k2, one2)
                            lrs = {x: math.log(4 * XC[x]['Csru'].max()) for x in XL}; les = {x: math.log(4 * XC[x]['Cs0u'].max()) for x in XL}
                        else:
                            conv_r = Snorm(0.25 * mu ** -0.5 * (gxr if RHON else gx) * k2, one2)
                            lrs = {x: math.log(4 * mu ** (-N / 2) * XC[x]['CsrW'].max()) for x in XL}; les = {x: math.log(4 * mu ** (-N / 2) * XC[x]['CsW0'].max()) for x in XL}
                        if PON:
                            lrs = {x: (XC[x]['CSNt'][th] if N == 4 else XC[x]['CSNt6']) for x in XL}
                        k3m_ = max(float(k3n.max()), float(os.environ.get('SCOPE_K3F', '0')))  # SCOPE-R: K3 floored at a proved lower bound
                        if PF_K3T is not None:                                                         # PREFLIGHT (a): L(theta, s_b) x factor
                            _Lk = PF_K3T['%g|%g' % (th, sb)]
                            PF_REC.setdefault('k3floor', {})['%g|%g' % (th, sb)] = dict(k3n=float(k3n.max()), L=_Lk, floor=PF_K3FAC * _Lk)
                            k3m_ = max(k3m_, PF_K3FAC * _Lk)
                        s0 = (1 / (2 * S_K3S * k3m_)) if os.environ.get('G0W_SBF', '0') == '1' else min(sb, 1 / (2 * S_K3S * k3m_))
                        PRE.append(dict(sb=sb, gk=gk, th=th, XA=XA, conv_r=conv_r, s0=s0, lrs=lrs, les=les, k3=k3m_, nu=mu ** th, **RFP))
            for (t1, t2) in PAIRS:
                a_o, a_i = RATES[(t1, t2)]
                if os.environ.get('WPE_PHI'):                                    # W-L2: the pair's rates replaced by WPE's (the npz levelM_wpe's wpe_phi reads)
                    a_o, a_i = wl2_rates(t1, t2, uu, vv)
                Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
                Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
                phi = Phio[:, None] + Phii[None, :]; PF_W['phi'] = (Phio, Phii, a_o, a_i)
                lef = (phi / 2)[:, :, None]; ephi_t = phi[:, -1] / 2
                LSUP = {x: (np.log(XC[x]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for x in XL}
                if SL_DG is not None and abs(mu - SL_DG[0]) <= 1e-6 * mu and abs(t1 - SL_DG[1]) <= 2e-3 * SL_DG[1] and abs(t2 - SL_DG[2]) <= 2e-3 * SL_DG[2]:
                    try:                                                             # SCOPE-L P13: S_F term by term
                        LN_ = math.log(10); sbt_ = min(SLSB, key=lambda s__: abs(math.log(s__) - math.log(SL_DG[3]))); xt_ = min(XL, key=lambda x__: abs(x__ - SL_DG[4]))
                        dd_ = XC[xt_]; SB_ = SLSB[sbt_]; e_ = [p_ for p_ in PRE if p_['sb'] == sbt_][0]['XA'][xt_]
                        assert SB_['aD'] is not None, 'P13 needs the K^D form'
                        shp_ = e_['ao'].shape; B_ = lambda a_: np.broadcast_to(np.asarray(a_, dtype=float), shp_)
                        en_ = [B_(a_) for a_ in dd_.get('ent1', dd_['ent'])]; CP_ = B_(dd_['CP']); fx_ = CP_ / np.maximum.reduce(en_)
                        kA_ = B_(dd_['kA']); C0_ = B_(CP0v); aD_ = [B_(a_) for a_ in SB_['aD']]; bD_ = [B_(a_) for a_ in SB_['bD']]; kB_ = B_(SB_['kB'])
                        def sfp_(ao_, ai_):
                            lo_ = -1.5 * math.log(mu) + logtrap((np.log(ao_).reshape(sh) + lef).max(axis=(1, 2)), uu)
                            li_ = -1.5 * math.log(mu) + logtrap((np.log(ai_).reshape(sh) + lef).max(axis=(0, 2)), vv)
                            return [lo_ / LN_, li_ / LN_, logadd(lo_, li_) / LN_]
                        def var_(CPv, kBv=None, aon=1.0, bon=1.0, fo2=None, fi2=None, lin=1.0, nl=1.0):
                            kBv = kB_ if kBv is None else kBv
                            KKv = np.maximum(C0_ * kA_, CPv * kBv)
                            KDv = np.sqrt(sum((aon * aD_[j_] * CPv + bon * bD_[j_] * KKv) ** 2 for j_ in range(N + 1)))
                            fo2 = f2o if fo2 is None else fo2; fi2 = f2i if fi2 is None else fi2
                            return sfp_(lin * f0 * CPv + nl * fo2 * KDv, lin * f1 * CPv + nl * fi2 * KDv), KDv
                        base_, KD_ = var_(CP_)
                        V_ = dict(rec=sfp_(e_['ao'], e_['ai']), base=base_, no_krec=var_(fx_ * np.maximum(en_[0], en_[1]))[0])
                        for i_, nm_ in enumerate(('CP0', 'C1', 'krec')):
                            V_['only_' + nm_] = var_(fx_ * en_[i_])[0]
                        V_.update(fx1=var_(CP_ / fx_)[0], aD0=var_(CP_, aon=0.0)[0], bD0=var_(CP_, bon=0.0)[0], kB_g1=var_(CP_, kBv=B_(SB_['g1']))[0],
                                  f2_chapter=var_(CP_, fo2=f2old, fi2=f2old)[0], lin0=var_(CP_, lin=0.0)[0], nl0=var_(CP_, nl=0.0)[0],
                                  KK_lead=float(np.mean(C0_ * kA_ >= CP_ * kB_)))
                        ao_, ai_ = e_['ao'], e_['ai']; lefb_ = np.broadcast_to(lef, sh).ravel()
                        Ao_ = np.log(ao_).reshape(sh) + lef; Ai_ = np.log(ai_).reshape(sh) + lef
                        go_ = Ao_.max(axis=(1, 2)); gi_ = Ai_.max(axis=(0, 2))
                        ivo_, ixo_ = np.unravel_index(Ao_.reshape(sh[0], -1).argmax(axis=1), (sh[1], sh[2]))
                        iui_, ixi_ = np.unravel_index(np.transpose(Ai_, (1, 0, 2)).reshape(sh[1], -1).argmax(axis=1), (sh[0], sh[2]))
                        def prof_(g_, x_):
                            w_ = np.exp(g_ - g_.max()); cw_ = np.concatenate([[0.0], np.cumsum(0.5 * (w_[1:] + w_[:-1]) * np.diff(x_))]); cw_ = cw_ / cw_[-1]
                            return dict(peak=float(x_[int(np.argmax(g_))]), q10=float(np.interp(0.1, cw_, x_)), q50=float(np.interp(0.5, cw_, x_)),
                                        q90=float(np.interp(0.9, cw_, x_)), lo=float(x_[0]), hi=float(x_[-1]), n=int(len(x_)), dyn=float((g_.max() - g_.min()) / LN_))
                        PAT_ = dict(o=dict(prof=prof_(go_, uu), v_last=float((ivo_ == sh[1] - 1).mean()), v_first=float((ivo_ == 0).mean()),
                                           v_at_peak=float(vv[ivo_[int(np.argmax(go_))]]), x_hist=np.bincount(ixo_, minlength=sh[2]).tolist()),
                                    i=dict(prof=prof_(gi_, vv), u_last=float((iui_ == sh[0] - 1).mean()), u_first=float((iui_ == 0).mean()),
                                           u_at_peak=float(uu[iui_[int(np.argmax(gi_))]]), x_hist=np.bincount(ixi_, minlength=sh[2]).tolist()),
                                    sh=list(sh))
                        al_ = COUPL_AL[0]
                        def pt_(f_):
                            g_ = lambda a_: float(np.log10(np.broadcast_to(np.asarray(a_, dtype=float), shp_).ravel()[f_]))
                            iu_, iv_, ix_ = np.unravel_index(f_, sh)
                            ev_ = [g_(a_) for a_ in en_]; o_ = sorted(range(3), key=lambda k_: -ev_[k_])
                            KKf_ = float(np.maximum(C0_ * kA_, CP_ * kB_).ravel()[f_]); CPf_ = float(CP_.ravel()[f_])
                            tj_ = [float(aD_[j_].ravel()[f_] * CPf_ + bD_[j_].ravel()[f_] * KKf_) / CPf_ for j_ in range(N + 1)]
                            out_ = dict(u=float(uu[iu_]), v=float(vv[iv_]), ix=int(ix_), lef=float(lefb_[f_] / LN_), CP=g_(CP_), ent=ev_, lead=o_[0], margin=ev_[o_[0]] - ev_[o_[1]],
                                        fx=g_(fx_), f0=g_(f0 * np.ones(shp_)), f1=g_(f1 * np.ones(shp_)), f2o=g_(f2o * np.ones(shp_)), f2i=g_(f2i * np.ones(shp_)),
                                        f2ch=g_(f2old * np.ones(shp_)), gD=g_(KD_ / CP_), tj=[math.log10(max(t_, 1e-300)) for t_ in tj_],
                                        aDp=math.log10(max(1e-300, math.sqrt(sum((float(aD_[j_].ravel()[f_])) ** 2 for j_ in range(N + 1))))),
                                        bDp=math.log10(max(1e-300, math.sqrt(sum((float(bD_[j_].ravel()[f_]) * KKf_ / CPf_) ** 2 for j_ in range(N + 1))))),
                                        kB=g_(kB_), KK_over_CP=math.log10(KKf_ / CPf_))
                            try:                                                         # P13b: the parts of c^nat_N at the point (eq:tl5-hfs-cn)
                                Bm_ = SB_['Bm']; n_ = N; fb2_ = lambda a_: float(np.broadcast_to(np.asarray(a_, dtype=float), shp_).ravel()[f_])
                                pA_ = C2.S(n_, 4, [Bm_.lm, None, Bm_.lm, Bm_.b2]) - 1
                                pB_ = 5 * C2.S(n_, 5, [Bm_.lm, None, Bm_.lm, Bm_.R, None])
                                pC_ = 16 * C2.S(n_, 4, [Bm_.lh, Bm_.lh, Bm_.b1, Bm_.b1])
                                pD_ = 16 * sum(m_ * Bm_.lh(c_[0]) * Bm_.lh(c_[1]) for c_, m_ in CG.comps(n_, 4))
                                pE_ = SB_['sbv'] * C2.c3(n_, Bm_)
                                out_['cparts'] = dict(A_b2=fb2_(pA_), B_R=fb2_(pB_), C_b1b1=fb2_(pC_), D_typeD=fb2_(pD_), E_cubic=fb2_(pE_),
                                                      lam=[fb2_(Bm_.lm(k_)) for k_ in range(n_ + 1)], LRk=[fb2_(Bm_.R(k_)) for k_ in range(n_ + 1)],
                                                      b1=[fb2_(Bm_.b1(k_)) for k_ in range(n_ + 1)], b2=[fb2_(Bm_.b2(k_)) for k_ in range(n_ + 1)],
                                                      bDt=[fb2_(t_) for t_ in SB_['bDt']])
                            except Exception as e__:
                                out_['cparts_err'] = repr(e__)
                            try:
                                jm_ = N - 1; fb_ = lambda a_: float(np.broadcast_to(np.asarray(a_, dtype=float), shp_).ravel()[f_])
                                rows_ = [[fb_(mu ** ((jp + 1 - jj) / 2) * al_[jp][jj]) for jj in range(jp + 1)] for jp in range(jm_ + 1)]
                                out_['al_rows'] = rows_; out_['ALM'] = fb_(ALM[mu]); out_['row_argmax'] = int(np.argmax([sum(r_) for r_ in rows_]))
                                out_['top_share'] = rows_[out_['row_argmax']][-1] / max(sum(rows_[out_['row_argmax']]), 1e-300)
                            except Exception as e__:
                                out_['al_err'] = repr(e__)
                            return out_
                        fo_ = int(np.ravel_multi_index((int(np.argmax(go_)), int(ivo_[int(np.argmax(go_))])), (sh[0], sh[1]))) * sh[2] + int(ixo_[int(np.argmax(go_))])
                        fi_ = int(np.ravel_multi_index((int(iui_[int(np.argmax(gi_))]), int(np.argmax(gi_))), (sh[0], sh[1]))) * sh[2] + int(ixi_[int(np.argmax(gi_))])
                        CsW_ = B_(dd_['CsW']); fs_ = int(np.argmax(np.log(CsW_).ravel() + lefb_)); fk_ = int(np.argmax(np.log(en_[2]).ravel() + lefb_))
                        fc_ = int(np.argmax(np.log(en_[1]).ravel() + lefb_))
                        row.setdefault('sl_dg', {})['%d|%g|%g|%g|%g|%g' % (N, mu, t1, t2, sbt_, xt_)] = dict(
                            V=V_, pat=PAT_, pts=dict(o_peak=pt_(fo_), i_peak=pt_(fi_), s_sup=pt_(fs_), krec_sup=pt_(fk_), C1_sup=pt_(fc_)),
                            lsupW=float(LSUP[xt_] / LN_), lent_sup=[float(((np.log(a_).ravel() + lefb_).max() - N / 2 * math.log(mu)) / LN_) for a_ in en_],
                            SLA={'%g|%s|%s' % k_: v_ for k_, v_ in SLA.items()})
                        print('[SL] P13 at mu %g t1 %g t2 %g sb %g x %g: S_F o/i/tot %s; rec %s' % (mu, t1, t2, sbt_, xt_, ['%.3f' % z_ for z_ in V_['base']], ['%.3f' % z_ for z_ in V_['rec']]), flush=True)
                    except Exception as e_:
                        import traceback
                        row.setdefault('sl_dg_err', []).append(traceback.format_exc()[-1500:])
                        print('[SL] P13 error %r' % (e_,), flush=True)
                if mu in PATT:
                    try:                                                             # G0s: which entry leads s_*'s supremum, by how much
                        sl_ = {}
                        for x_ in XL:
                            en_ = XC[x_].get('ent')
                            if en_ is None: continue
                            fxl_ = math.log(1 / (1 - x_)) - N / 2 * math.log(mu)
                            if '_lent' not in XC[x_]:
                                XC[x_]['_lent'] = [np.log(np.broadcast_to(a_, np.broadcast(*en_).shape)).reshape(sh) for a_ in en_]
                            ls_ = [float(((la_ + lef).max() + fxl_) / math.log(10)) for la_ in XC[x_]['_lent']]
                            o_ = sorted(range(len(ls_)), key=lambda i_: -ls_[i_])
                            sl_['%g' % x_] = [o_[0], ls_[o_[0]] - ls_[o_[1]]] + ls_
                        PATT[mu].setdefault('ssup', {})['%g|%g' % (t1, t2)] = sl_
                    except Exception as e_:
                        PATT[mu]['ssup_err'] = repr(e_)
                if S_DG is not None and T_SPLIT and abs(t1 - S_DG[0]) < 1e-12 and abs(t2 - S_DG[1]) < 1e-12 and 'n18' in XC.get(XGD, {}):
                    try:                                                                 # G0t: the P-GRD18 diagnostic at (pair, x)
                        G8 = XC[XGD]['n18']; en8 = [bc8(a_) for a_ in XC[XGD]['ent']]
                        L8 = lambda a_: np.log(bc8(a_)).reshape(sh) + lef
                        U8 = lambda a_: int(np.ravel_multi_index(np.unravel_index(int(np.nanargmax(a_)), sh), sh))
                        ipop = U8(L8(np.maximum.reduce(en8))); ipent = U8(L8(en8[2])); ipk = U8(L8(np.maximum.reduce(en8[:2] + [G8['entk']]))) if N == 4 else None
                        out8 = dict(x=XGD, pair=[t1, t2], mu=mu, UGR=UGR, pts={})
                        def at8(ip_):
                            g_ = lambda k_: float(G8[k_][ip_])
                            iw1_ = int(np.searchsorted(OMGA, OM1[ip_] / (1 + 1e-12), side='left')); w1_ = OMGA[iw1_] if iw1_ < len(OMGA) else 1.0
                            iws_ = int(np.searchsorted(OMGA, g_('om') / (1 + 1e-12), side='left')); ws_ = OMGA[iws_] if iws_ < len(OMGA) else 1.0
                            Cw_ = lambda w_: float(bc8(C1W2[(mu, XGD, ('w', w_))] if w_ < 1 else C1W[(mu, XGD, 7)])[ip_])
                            kinds_ = {}
                            for nm_, w_ in (('old', w1_), ('new', ws_)):
                                try:
                                    e2_ = math.log(float(bc8(C1W2[(mu, XGD, ('e2', w_))])[ip_]) / Cw_(w_)) / math.log(0.99)
                                    e3_ = math.log(float(bc8(C1W2[(mu, XGD, ('e3', w_))])[ip_]) / Cw_(w_)) / math.log(0.99)
                                    kinds_[nm_] = dict(w=w_, share1=1 - e2_ - e3_, share2=e2_, share3=e3_)
                                except Exception as e_:
                                    kinds_[nm_] = repr(e_)
                            sq_ = math.sqrt(mu); hl_ = bool(G8['eh'][ip_] >= G8['ef'][ip_]); CSb_ = g_('CSh') if hl_ else g_('CSf')
                            parts_ = dict(C1u=S_KS * S_C1K * g_('K') * g_('G'), z1=S_KS * g_('z1') * sq_ * g_('C1v'), z2=S_KS * g_('z2') * mu * CSb_, RS=mu * float(bc8(RS)[ip_]) * CSb_)
                            if N >= 6: parts_['cpl'] = g_('cpl2')
                            tot_ = sum(parts_.values()); prof_ = None
                            if 'ALL' in G8:
                                col_ = G8['ALL'][:, ip_]; i1_ = UGR.index(1.0) if 1.0 in UGR else None
                                prof_ = {'%.4g' % u_: (float(math.log10(col_[k_] / col_[i1_])) if (i1_ is not None and np.isfinite(col_[k_])) else None) for k_, u_ in enumerate(UGR)}
                            r_ = dict(Tinv=float(1 / nXb[ip_]), lmh=float(1 / math.sqrt(lMb[ip_])), t=float(nXb[ip_] / math.sqrt(lMb[ip_])), T_leads=bool(1 / nXb[ip_] >= 1 / math.sqrt(lMb[ip_])),
                                      KRR_over_KS=float(KRRb[ip_] / KSKb[ip_]), ups=g_('ups'), K_over_KS=float(g_('K') / KSKb[ip_]), kG_over_KSkG=float(g_('kG') / (KS * kG1b[ip_])),
                                      om=g_('om'), om1=float(OM1[ip_]), wgrid=ws_, w1grid=w1_, C1u_over_kC1k=float(g_('K') * g_('G') / (KSKb[ip_] * Cw_(w1_))),
                                      G_over_Gold=float(g_('G') / Cw_(w1_)), obj_over_k=float(g_('obj') / G8['entk'][ip_]), h_leads=hl_, kinds=kinds_,
                                      parts_share={k_: v_ / tot_ for k_, v_ in parts_.items()}, profile=prof_,
                                      entries=[float(a_[ip_]) for a_ in en8], entk=float(G8['entk'][ip_]))
                            if N >= 6: r_['Mn2_over_Mn2k'] = float(math.log10(en8[2][ip_] / G8['Mn2k'][ip_]))
                            if N == 4: r_.update(krecr_over_k=float(G8['krecr'][ip_] / G8['krecr_k'][ip_]), krec0_over_k=float(G8['krec0'][ip_] / G8['krec0_k'][ip_]))
                            try:
                                r_['face_C1u'] = fdiag(mu, XGD, ('w', ws_) if ws_ < 1 else 7, ip_)
                                r_['face_C1'] = fdiag(mu, XGD, 1, ip_)
                            except Exception as e_:
                                r_['face_err'] = repr(e_)
                            r_.update(ip=int(ip_), c1n={'%d' % n_: float(bc8(C1W[(mu, XGD, n_)])[ip_]) for n_ in NW}, cp0=float(bc8(CP0v)[ip_]),
                                      CSh_at=g_('CSh'), CSf_at=g_('CSf'), G_at=g_('G'), K_at=g_('K'), C1u_at=g_('K') * g_('G'))
                            return r_
                        out8['pts']['op'] = at8(ipop); out8['pts']['entsup'] = at8(ipent)
                        if ipk is not None: out8['pts']['op_k'] = at8(ipk)
                        out8['wsup'] = dict(new=[float(L8(a_).max() / math.log(10)) for a_ in en8], entk=float(L8(G8['entk']).max() / math.log(10)),
                                            lead=int(np.argmax([float(L8(a_).max()) for a_ in en8])))
                        fam8 = {}
                        for n_ in NW:                                                    # at the point holding the (unweighted) sup of each C_1(W)
                            try:
                                ipn_ = int(np.argmax(bc8(C1W[(mu, XGD, n_)])))
                                fam8['%d' % n_] = dict(C1_sup=float(np.log10(bc8(C1W[(mu, XGD, n_)]).max())), face=fdiag(mu, XGD, n_, ipn_),
                                                       at_op=fdiag(mu, XGD, n_, ipop))
                            except Exception as e_:
                                fam8['%d' % n_] = repr(e_)
                        out8['fam'] = fam8
                        PATT[mu]['dg18'] = out8
                        try:                                                             # G0u: the arrays at the dg pair and x
                            arr_ = dict(lef=np.broadcast_to(lef, sh).ravel(), fxl=np.array([math.log(1 / (1 - XGD)) - N / 2 * math.log(mu)]), x=np.array([XGD]), mu=np.array([mu]),
                                        pair=np.array([t1, t2]), CP0=bc8(CP0v), entk=bc8(G8['entk']), ip=np.array([ipop, ipent]))
                            for k_, a_ in enumerate(en8): arr_['ent%d' % k_] = a_
                            for n_ in NW: arr_['C1_%d' % n_] = bc8(C1W[(mu, XGD, n_)])
                            for k_ in ('G', 'K', 'ups', 'obj', 'eh', 'ef', 'CSh', 'CSf', 'C1v', 'z1', 'z2', 'om', 'kG'): arr_[k_] = bc8(G8[k_])
                            np.savez_compressed('dgU_s%d_%d_%.2f%s_%g.npz' % (SEED, N, ust, os.environ.get('G0H_TAG', ''), mu), **arr_)
                        except Exception as e_:
                            PATT[mu]['dgU_err'] = repr(e_)
                    except Exception as e_:
                        import traceback
                        PATT[mu]['dg18_err'] = traceback.format_exc()
                if S_DG is not None and abs(t1 - S_DG[0]) < 1e-12 and abs(t2 - S_DG[1]) < 1e-12:
                    xg_ = min(XL, key=lambda x_: abs(x_ - S_DG[2]))
                    G_ = XC[xg_].get('n17')
                    if G_ is not None:
                        try:                                                         # G0s: the full round-17 diagnostic at (pair, x)
                            bs_ = np.broadcast(G_['CP0'], G_['Mn2'], G_['C1kB'], G_['Krec'], G_['kMp2']).shape
                            A_ = {k_: np.broadcast_to(v_, bs_).reshape(sh) for k_, v_ in G_.items()}
                            L_ = lambda a_: np.log(a_) + lef
                            out_ = dict(x=xg_, pair=[t1, t2], mu=mu)
                            for m_, Mn_, kM_, cp_, k1_, Mp_ in (('m2', 'Mn2', 'kMp2', 'cpl2', 'k1_2', 'Mp2'), ('m1', 'Mn1', 'kMp1', 'cpl1', 'k1_1', 'Mp1')):
                                Wn_ = L_(A_[Mn_]); Wo_ = L_(A_[kM_]); ipn = np.unravel_index(np.argmax(Wn_), sh); ipo = np.unravel_index(np.argmax(Wo_), sh)
                                Tn_ = L_(np.maximum.reduce([A_['CP0'], A_['C1'], A_[Mn_]])); ipt = np.unravel_index(np.argmax(Tn_), sh)
                                at_ = lambda k_, ip_: float(A_[k_][ip_])
                                hlead_ = bool(A_['krn_h'][ipn] >= A_['krn_f'][ipn])
                                kr_ = 'h' if hlead_ else 'f'
                                parts_ = dict(C1k=at_('tC1k', ipn), z1=at_('tz1', ipn), z2=at_('tz2' + kr_, ipn), RS=at_('tRS' + kr_, ipn), cpl=at_(cp_, ipn))
                                tot_ = sum(parts_.values())
                                out_[m_] = dict(
                                    Mn_over_kMp_wsup=float((Wn_.max() - Wo_.max()) / math.log(10)),           # the theta-weighted suprema
                                    Mn_over_kMp_at_new=float(math.log10(A_[Mn_][ipn] / A_[kM_][ipn])), Mn_over_kMp_at_old=float(math.log10(A_[Mn_][ipo] / A_[kM_][ipo])),
                                    Mn_over_kMp_usup=float(math.log10(A_[Mn_].max() / A_[kM_].max())),
                                    s_at_new=float(A_[k1_][ipn] / A_['KSKr'][ipn]), s_at_old=float(A_[k1_][ipo] / A_['KSKr'][ipo]),
                                    k1core_over_KSKr_at_new=float(A_['k1core'][ipn] / A_['KSKr'][ipn]),
                                    coup_share_at_new=float(A_[cp_][ipn] / A_[Mn_][ipn]), coup_share_wsup_old=float(A_[cp_][ipo] / A_[kM_][ipo]),
                                    parts_share={k_: v_ / tot_ for k_, v_ in parts_.items()}, parts_sum_check=float(tot_ / A_[Mn_][ipn]), h_leads_at_sup=hlead_,
                                    C1k_over_KC1l_at=float(A_['C1kB'][ipn] / A_['KC1l'][ipn]), omega_at=float(A_['omg'][ipn]), wgrid_at=float(A_['wpk'][ipn]),
                                    Krec_at=float(A_['Krec'][ipn]), kG_at=float(A_['kG'][ipn]), C1l_over_Mp=float(math.log10(A_['C1l'][ipn] / A_[Mp_][ipn])),
                                    C1k_over_KC1l_wsup=float((L_(A_['C1kB']).max() - L_(A_['KC1l']).max()) / math.log(10)),
                                    lead_total=int(np.argmax([A_['CP0'][ipt], A_['C1'][ipt], A_[Mn_][ipt]])),
                                    w_entries=[float(L_(A_[k_]).max() / math.log(10)) for k_ in ('CP0', 'C1', Mn_, kM_)],
                                    z1k_at=float(A_['z1k'][ipn]), z2k_at=float(A_['z2k'][ipn]),
                                    MpC2_share_at=float(A_['MpC2'][ipn] ** 2 / A_['Mp2'][ipn] ** 2))
                            pts_ = {}                                                    # G0s (coordinator): the ratios at the named points
                            U_ = lambda a_: np.unravel_index(np.argmax(a_), sh)
                            oCP = np.maximum.reduce([A_['CP0'], A_['C1'], A_['kMp1']]); oCs = np.maximum.reduce([A_['CP0'], A_['C1'], A_['kMp2']])
                            nCP = np.maximum.reduce([A_['CP0'], A_['C1'], A_['Mn1']]); nCs = np.maximum.reduce([A_['CP0'], A_['C1'], A_['Mn2']])
                            for pn_, arr_ in (('supCP_old', oCP), ('supkMp1', A_['kMp1']), ('supCsW_old', oCs), ('supkMp2', A_['kMp2']), ('supCP_new', nCP),
                                              ('supCsW_new', nCs), ('wsupCP_old', L_(oCP)), ('wsupCsW_old', L_(oCs)), ('wsupCsW_new', L_(nCs))):
                                ip_ = U_(arr_); g_ = lambda k_: float(A_[k_][ip_])
                                pts_[pn_] = dict(r1=math.log10(g_('Mn1') / g_('kMp1')), r2=math.log10(g_('Mn2') / g_('kMp2')), s1=g_('k1_1') / g_('KSKr'), s2=g_('k1_2') / g_('KSKr'),
                                                 cpl1=g_('cpl1') / g_('Mn1'), cpl2=g_('cpl2') / g_('Mn2'), C1l_over_Mp2=math.log10(g_('C1l') / g_('Mp2')),
                                                 C1l_over_Mp1=math.log10(g_('C1l') / g_('Mp1')), Mp1_over_Mp2=math.log10(g_('Mp1') / g_('Mp2')),
                                                 C1k_over_KC1l=g_('C1kB') / g_('KC1l'), lead_old1=int(np.argmax([g_('CP0'), g_('C1'), g_('kMp1')])),
                                                 lead_old2=int(np.argmax([g_('CP0'), g_('C1'), g_('kMp2')])), lead_new1=int(np.argmax([g_('CP0'), g_('C1'), g_('Mn1')])),
                                                 lead_new2=int(np.argmax([g_('CP0'), g_('C1'), g_('Mn2')])), h=bool(g_('krn_h') >= g_('krn_f')),
                                                 C1_over_Mn2=math.log10(g_('C1') / g_('Mn2')), CP0_over_Mn2=math.log10(g_('CP0') / g_('Mn2')))
                            out_['points'] = pts_
                            PATT[mu]['dg17'] = out_
                        except Exception as e_:
                            PATT[mu]['dg17_err'] = repr(e_)
                capv = CAPF * min(t1 * c1coef, t2 * c2coef)
                CVRS = float(os.environ.get('G0V_CVRS', '1'))
                cache = {}; cacheU = {}; cacheQ = {}; cacheO = {}; cacheT = {}; PFU = {}
                P23FREE = os.environ.get('P23FREE', '0') == '1'; P23SB = os.environ.get('P23SB', '0') == '1'
                def _p23it():
                    for P_ in PRE:
                        if not P23FREE:
                            yield P_, S_S1M * min(P_['s0'] / 2, cstar * KAP / 2, capv); continue
                        smax_ = min(P_['sb'] if P23SB else P_['sb'] / 2, cstar * KAP / 2, capv)
                        if PF_HCAP: smax_ = min(smax_, HMAX)                                             # PREFLIGHT (c)
                        cs_ = set()
                        for xg_ in XL:
                            if xg_ <= 0 or xg_ >= 1: continue
                            sx_ = xg_ / (0.625 * P_['k3'] + xg_) if ZON else xg_ / P_['k3']
                            cs_.add(min(smax_, sx_))
                        for s_v in sorted(cs_):
                            yield P_, S_S1M * s_v
                for P, s1 in _p23it():
                    capd = dict(s0h=P['s0'] / 2, sbh=P['sb'] / 2, k3h=1 / (4 * S_K3S * P['k3']), cK=cstar * KAP / 2, capv=capv, k3=P['k3'])
                    XCAP_ = os.environ.get('G0W_XCAP')
                    xa = min(s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0), 0.25 if XCAP_ is None else float(XCAP_))
                    if P23FREE:
                        xa = s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0)
                        if xa >= 1 or xa > max(XL) + 1e-12:
                            continue
                    if XCAP_ is not None and xa > max(XL) + 1e-12:
                        continue
                    assert xa <= max(XL) + 1e-12
                    xl = min(x for x in XL if x >= xa - 1e-15)
                    if XFIX is not None:
                        xl = XFIX
                    keyS = (P['sb'], P['gk'], xl)
                    if keyS not in cache:
                        e = P['XA'][xl]
                        lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                        if PF_TAU:                                                       # PREFLIGHT (item 5)
                            _lSFo = lSF
                            lSF = -1.5 * math.log(mu) + pf_sf(np.log(np.maximum(e['ao'], 1e-300)).reshape(sh) + lef, np.log(np.maximum(e['ai'], 1e-300)).reshape(sh) + lef, weighted=True)
                            cacheT[keyS] = (lSF - _lSFo) / math.log(10)
                        if N == 4:
                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(e['SMint']), uu)
                            rMr = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(e['RMRi']), uu))
                            rM0 = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(e['RM0i']), uu))
                            eMc = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(e['EMi']), uu))
                            lStot = logadd(lSF, lSM)
                        else:
                            lSM = None; rMr = rM0 = eMc = 0.0; lStot = lSF
                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])
                        cacheO[keyS] = ((-1.5 * math.log(mu) + logtrap((np.log(e['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu)) / math.log(10),
                                        (-1.5 * math.log(mu) + logtrap((np.log(e['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv)) / math.log(10))
                        if 'aoL' in e:
                            lSFL = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['aoL']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['aiL']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                            lSFP = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['aoP']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['aiP']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                            cacheQ[keyS] = (lSFL, lSFP, e['KKlead'])
                        if UON:
                            cacheU[keyS] = e
                    lSF0, lSM0, rMr, rM0, eMc, lStot0, Rrho0, R00 = cache[keyS]; lSM = lSM0
                    SHAB = None                                                          # SCOPE-H: the two parts of S_M
                    PFD = {}
                    for s_ in YS:
                      if PON:
                        qm_, tb_, t0b_, ts_, t0s_ = YQ(mu, P['nu'], s_)
                        lSF = lSF0 + math.log(qm_) + math.log(U_SFS); lSMq = (lSM0 + math.log(qm_) if SMQ else lSM0) if lSM0 is not None else None
                        lSM = lSMq
                        if UON and N == 4:                                              # S_M^u, r_M^u, eps_M^u (eq:tl5-hfu-constants)
                            eU = cacheU[keyS]; q2u, q3u, q4u = QY[(mu, s_)]; nu_ = P['nu']; rmn = mu / nu_
                            Tq = math.sqrt((nu_ ** 2 * mu ** (-2 * s_) + 6 * nu_ * mu ** (-s_) + 36) / 43)
                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0] + q4u * eU['SMu'][1]), uu)
                            SHAB = ((-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0]), uu)) / math.log(10),
                                    (-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4u * eU['SMu'][1]), uu)) / math.log(10))
                            if 'SMu_o' in eU:
                                SHAB = SHAB + ((-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu_o'][0]), uu)) / math.log(10),
                                               (-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4u * eU['SMu_o'][1]), uu)) / math.log(10))
                            rMr = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(q3u * rmn ** 1.5 * eU['RMRu'][0] + q4u * Tq * rmn ** 2 * eU['RMRu'][1]), uu))
                            rM0 = math.exp(logtrap(ephi_t + np.log(q3u * eU['RM0u'][0] + q4u * eU['RM0u'][1]), uu))
                            eMc = q4u * Tq * rmn ** 2 * math.exp(logtrap(ephi_t + np.log(eU['EMu']), uu))
                            if PF_TAU:                                                   # PREFLIGHT (item 5)
                                _pk = (keyS, s_, P['th'])
                                if _pk not in PFU:
                                    PFU[_pk] = pf_uon(eU, XC[xl], q3u, q4u, rmn, Tq, ephi_t, mu)
                                _n = PFU[_pk]
                                PFD = dict(dSF=cacheT.get(keyS), dSM=(_n[0] - lSM) / math.log(10), drMr=math.log10(_n[1] / rMr), drM0=math.log10(_n[2] / rM0),
                                           deMc=math.log10(_n[3] / eMc), **_n[4])
                                lSM, rMr, rM0, eMc = _n[:4]
                        if PF_CELLF != 1.0:                                              # PREFLIGHT (item 7)
                            lSF += math.log(PF_CELLF); lSM = (lSM + math.log(PF_CELLF)) if lSM is not None else None
                            rMr *= PF_CELLF; rM0 *= PF_CELLF; eMc *= PF_CELLF
                        lStot = logadd(lSF, lSM) if lSM is not None else lSF
                        lsupW = LSUP[xl] + math.log(qm_)
                        Rrho = tidx(Rrho0, tb_); R0 = t0b_ * R00
                        if PF_CELLF != 1.0:
                            Rrho *= PF_CELLF; R0 *= PF_CELLF; lsupW += math.log(PF_CELLF)
                        lrs_ = tidxl(P['lrs'][xl], ts_); les_ = P['les'][xl] + math.log(t0s_)
                      else:
                        qm_ = tb_ = 1.0
                        lSF, lStot, Rrho, R0 = lSF0, lStot0, Rrho0, R00
                        lsupW = LSUP[xl]; lrs_ = P['lrs'][xl]; les_ = P['les'][xl]
                      if SK_NOSM:                                                        # SCOPE-K P12
                          lStot = lSF; rMr = 0.0; rM0 = 0.0; eMc = 0.0
                      for r in RBUD:
                          eta_ = 1 - max(t1, t2) - r
                          if eta_ <= 0.02:
                              continue
                          Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5); Ka_ = eta_ ** -0.5 + 1 / eta_
                          lclose = math.log(0.1 / Kc_) - lStot
                          leps_s = math.log(s1 / (4 * Ka_)) - lsupW + (math.log(1 + math.sqrt(0.9)) if CON1 else 0.0)   # Y_c in place of 2A
                          leps = leps_s if SK_NOCL else min(lclose, leps_s)   # SCOPE-K P11
                          eta0 = min(0.5 * s1, (r / 2) / (R0 + rM0), s1 / math.exp(les_))
                          LN = math.log(10)
                          rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - lrs_
                          RTR = 'RFR' in P
                          if RTR:                                                # G0r: route (r) of eq:tl5-hff-routes
                              Rf_ = P['RFR'] * qm_ / (1 - xl); rt2r = math.log((r / 2) / (Rrho + rMr + Rf_))
                              cvrr = P['RFE'] * t0b_ / (1 - xl) * eta0
                              c00r = math.log10(P['CP00sup'] * t0b_ * eta0 / (mu * 0.1 * s1))
                          for cr in CRS:
                              for sp in SPLITS:
                                  lf_ = math.log(sp) + leps - math.log(conv_s)
                                  cvr = P['conv_r'] * 4 * s1 / (1 - xl) * CVRS          # thm:tl5-hfw with 2k2 -> k2/(1 - x): 2 s1 g k2 -> s1 g k2/(1 - x)
                                  rt1 = math.log(1 - sp) + leps - math.log(cr * cvr + eMc * eta0)
                                  lr_ = min(rt1, rt2, rt3); by = int(np.argmin([rt1, rt2, rt3]))
                                  mm = min(lf_, lr_) / LN
                                  kk = (cr, P['gk'] or '-')
                                  com = (math.log10(eta0), P['th'], t1, t2, r, P['sb'], mu, sp, (lclose - leps_s) / LN, s1, eta_)
                                  tl_ = (xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None), s_, math.log10(qm_), math.log10(tb_),
                                         ((cacheQ[keyS][0] + math.log(qm_)) / LN, (cacheQ[keyS][1] + math.log(qm_)) / LN, cacheQ[keyS][2]) if keyS in cacheQ else None)
                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)
                                  if PF_TAU: rfd['pft'] = PFD
                                  if SHAB is not None:
                                      rfd['SMab'] = SHAB; rfd['lsupW'] = lsupW / math.log(10)                  # SCOPE-H
                                  if RTR:
                                      rfd.update(Rf=math.log10(Rf_), rrf=math.log10(Rf_) + lr_ / LN, c00=c00r, cvr_r=math.log10(max(cr * cvrr, 1e-300)), Rrho=math.log10(Rrho + rMr))
                                  rec = (mm, lf_ / LN, lr_ / LN, by) + com + (rt1 / LN, rt2 / LN, rt3 / LN, math.log10(cr * cvr), math.log10(max(eMc * eta0, 1e-300)),
                                         (math.log(0.5) + lclose - math.log(conv_s)) / LN) + tl_ + (rfd,)
                                  if (cr, '-s') not in RBEST or mm > RBEST[(cr, '-s')][0]:
                                      RBEST[(cr, '-s')] = rec
                                  if RTR:
                                      rt1r = math.log(1 - sp) + leps - math.log(cr * cvrr + eMc * eta0)
                                      lrr = min(rt1r, rt2r, rt3); byr = int(np.argmin([rt1r, rt2r, rt3]))
                                      mmr = min(lf_, lrr) / LN
                                      recr = (mmr, lf_ / LN, lrr / LN, byr) + com + (rt1r / LN, rt2r / LN, rt3 / LN, math.log10(max(cr * cvrr, 1e-300)), math.log10(max(eMc * eta0, 1e-300)),
                                              (math.log(0.5) + lclose - math.log(conv_s)) / LN) + tl_ + (dict(route='r', SFoi=cacheO.get(keyS), **capd, Rf=math.log10(Rf_), rrf=math.log10(Rf_) + lrr / LN, c00=c00r,
                                                                                                     cvr_s=math.log10(cr * cvr), Rrho=math.log10(Rrho + rMr)),)
                                      if (cr, '-r') not in RBEST or mmr > RBEST[(cr, '-r')][0]:
                                          RBEST[(cr, '-r')] = recr
                                      if mmr > mm:
                                          mm, rec = mmr, recr
                                  if kk not in RBEST or mm > RBEST[kk][0]:
                                      RBEST[kk] = rec
                                  kk2 = (cr, P['gk'] or '-', P['th'], s_)
                                  if kk2 not in RBEST2 or mm > RBEST2[kk2][0]:
                                      RBEST2[kk2] = rec
                                  if kk == (1.0, '-'):                     # PREFLIGHT patch 7
                                      PFRONT.append((rec[1], rec[2], rec[5], rec[7], rec[9], rec[11], rec[22], rec[13], rec[21]))
                                      if len(PFRONT) > 40000: PFRONT[:] = _pf_prune(PFRONT)
            kb = RBEST.get((1.0, '-'))
            print('[%s] u* %.2f N %d mu %g: rule best so far %.2f (f %.2f rho %.2f) th %g t2 %g sb %g mu %g split %g x %.3g' % (TAG, ust, N, mu, kb[0], kb[1], kb[2], kb[5], kb[7], kb[9], kb[10], kb[11], kb[21]), flush=True)
        if SD_DIR or os.environ.get('SD_K1', '0') == '1':
            row.setdefault('sd', {})['%d' % N] = dict(geo=SD_GEO, glob=SDG, rec={'%g' % m_: v_ for m_, v_ in SDREC.items()}, dir=SD_DIR, k1=os.environ.get('SD_K1', '0'),
                                                      lead=SD_LEAD, u1=SD_U1, rho=SD_RHO, kd=os.environ.get('SD_KD', '0'))
            print('[SD] N %d rec %s' % (N, row['sd']['%d' % N]['rec']), flush=True)
        row.setdefault('sh', {})['%d' % N] = dict(stat=SH_STAT, env={k_: os.environ.get(k_) for k_ in ('SH_ROT', 'SH_JNT', 'SH_KEEP', 'SH_THS', 'SH_DDF', 'SH_SM', 'SH_SMR', 'SH_YCOL', 'SH_EX1', 'SD_LEAD', 'SH_CSTAR', 'SH_YCON')})
        row[str(N)] = out
        row.setdefault('patt', {})['%d' % N] = {'%g' % m: v for m, v in PATT.items()}
        row.setdefault('sla', {})['%d' % N] = {'%g|%s|%s' % k_: v_ for k_, v_ in SLA.items()}      # SCOPE-L P15
    if RULE:
        row['rule'] = {'%g|%s' % k: v for k, v in RBEST.items()}
        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}
        row['pfront'] = _pf_prune(PFRONT)                         # PREFLIGHT patch 7: (lf, lr, th, t2, sb, split, x, s1, xa), log10
    row['sl'] = dict(env={k_: os.environ.get(k_) for k_ in ('SL_DG', 'SL_AAS', 'SL_AAC', 'SL_SCH', 'SL_K1L2', 'SL_KRS', 'SL_NWF')})
    if P27_ON:
        row['p27'] = dict(env={k_: os.environ.get(k_) for k_ in ('P27_S4', 'P27_S2')}, stat=P27STAT)
    row['pflt'] = dict(PF_REC, env={k_: os.environ.get(k_) for k_ in os.environ if k_.startswith('PF_')})   # PREFLIGHT
    res['%.2f' % ust] = row
    json.dump(res, open('levelV_%s_%s_%s%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_'), os.environ.get('G0H_TAG', '')), 'w'), default=lambda o_: float(o_) if np.ndim(o_) == 0 else (np.asarray(o_).tolist() if np.size(o_) <= 64 else 'ARRAY%s' % (np.shape(o_),)))
