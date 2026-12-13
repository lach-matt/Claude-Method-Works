"""G0d: the sharpened closing of thm:tl5-hfg / thm:tl5-hf4g (proofs/P-GRD.md) at level N; derived from G0c levelN.py. Original doc: the closing of thm:tl5-hf (proofs/P-HF.md) at level N, evaluated in floating point on G0/G0b's provisional
approximants (computed), with the couplings bounded from G0b's careful per-letter data and the growth model of
growthmodel.py (estimates, labelled in the report).  usage: levelN.py SEED NLIST USTARS MUS [scale]"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c'); sys.path.insert(0, '../g0d'); sys.path.insert(0, '../g0e')
import sources as S, lemmaF as LF, evalapp as EA, drive0 as D0, final as FN
import pointx as PX, growthmodel as GM, gconst, glob, cg as CG, cg2 as C2

SEED = int(sys.argv[1]); NLIST = [int(a) for a in sys.argv[2].split(',')]
USTARS = [float(a) for a in sys.argv[3].split(',')]; MUS = [float(a) for a in sys.argv[4].split(',')]
SCALE = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
MULT1 = len(sys.argv) > 6 and sys.argv[6] == 'm1'     # G0b's same-level count (one term per word) for the attribution
TAG = 's%d' % SEED
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
NT, NS, NX = 48, 37, 15
THETA = 0.01                  # vartheta of def:tl5-hf-constants (rates enter with (1 - theta)^-1)
KAP = 0.01                    # kappa = kappa' (tilt); D^kappa loses 3 kappa' = 0.03 in u at v = 7/2
DZ1 = {1: 2.19, 2: 1.78}[SEED]  # max_Z |D Z| (G0b gradZ.py, record)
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
cdb_all = dict(np.load('../g0/cdb_%s.npz' % TAG))
for k_, v_ in np.load('../g0c/exactm_%s.npz' % TAG).items():
    cdb_all['ex_' + k_] = v_       # exact per-letter same-level norms (exactm.py)
Fs = S.seed(U, V, X, 2)
SMAX = max(NLIST) + 3
GQ, GX, _ = GM.to_fine('../g0c/growth_%s.npz' % TAG, tg, sg, xg, SMAX, SCALE)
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

def cummax_v(a3):
    """a3 (nu, nv, nx): sup over the past part of the outgoing face (v' <= v, all x) at each (u, v)"""
    return np.maximum.accumulate(a3.max(axis=2), axis=1)


# rates cache from G0c (same bulk matrix, same LP): (N, u*, mu) -> (a_o, a_i)
SBLIST = [0.125, 1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12]
VAR = [('nat', sb) for sb in SBLIST]
DIAG = os.environ.get('G0D_DIAG') == '1'
RC = {}
for fn in glob.glob('../g0c/levelN_s%d_*.json' % SEED) + glob.glob('../g0d/levelGrates_s%d_*.json' % SEED):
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
    iu = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v))
    geo = FN.restrict(geo_all, iu, jv); sh = (len(iu), len(jv), NX)
    sub = lambda d: {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) and val.size == U.size else val) for k, val in d.items()}
    q, ex = sub(cdb_all), sub(ex_all)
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
    # geometry for the Sobolev constants (lem:tl5-hf-sobolev, lem:tl5-hf-linfty)
    R = ex['R']; x = ex['x']; Pp, Qq = ex['P'], ex['Q']; e2z = ex['e2z']; bb = ex['b']; ss = ex['s']
    du2 = 2 * O2 / c + bb ** 2 * e2z; dv = np.sqrt(2 * c) * O
    dgam = dv + KAP * np.sqrt(du2); Ddg = ex['Ddv'] + KAP * ex['Ddu']
    v2 = du2 + dv ** 2 + R ** 2 * (np.exp(-2 * (Pp + Qq)) + np.exp(2 * Pp) + np.exp(2 * Qq))
    w2 = 2 * (1 + c ** 2) / nX ** 2 + c ** 2 * (1 - x ** 2) * ss ** 2 / (2 * nX ** 2) + R ** -2 * (np.exp(2 * (Pp + Qq)) + np.exp(-2 * Pp) + np.exp(-2 * Qq))
    kk1 = 3 * np.maximum.reduce([np.ones_like(c), KAP / c, KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)])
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
    CS0sq = 6 * CS3SQ * P2 * w2.reshape(sh) ** 2 * (v2 ** 2).reshape(sh)[:, 0, :].max(axis=1)[:, None, None]
    C00 = np.sqrt(86 * np.pi ** 2 * CS0sq).ravel()
    s_th = THETA / ((SQ(2) + 0.5) * np.max(np.maximum((c + KAP) / np.minimum(c, KAP), (1 + KAP * c) / (KAP * c))))
    cstar = c.min()
    ric = 2 * SQ(15) * SQ(72) / R ** 4
    def Snorm(sfun, wt):
        so = (2 * O2 * sfun).reshape(sh); si = (2 * np.sqrt(c) * O2 * sfun).reshape(sh)
        Ro = (2 * np.pi ** 2 * R ** 3).reshape(sh).max(axis=2)
        No = np.sqrt(np.trapezoid(wt * so.max(axis=2) ** 2 * Ro, vv, axis=1)); Ni = np.sqrt(np.trapezoid(wt * si.max(axis=2) ** 2 * Ro, uu, axis=0))
        return np.trapezoid(No, uu) + np.trapezoid(Ni, vv)
    one2 = np.ones((sh[0], sh[1]))
    face = lambda f: f.reshape(sh).max(axis=(1, 2))           # [f]_t over Sigma_1(t, v*)
    for N in NLIST:
        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)
        al = COUPL_AL[0]
        Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)
        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
        K0 = (SQ(3) + 8 / 3) * Krec
        Kz = K0 * SQ(7) * (3 * DZ1 + 2 * DZ2)
        # P-GRD (unweighted) recovery constants, for s_* and k3
        alph = [SQ(2) * np.max(np.array(a[:j + 1]), axis=0) for j in range(N)]
        k1j = [1.2 * (K0 + Kz + r0 + (4 / 3) * alph[j]) for j in range(N)]
        k1 = k1j[N - 1]
        q1 = np.max(np.array(b[:N]), axis=0); k2 = 1.6 * q1
        xp0 = np.maximum(q['pi_T'], q['pi_E'])
        rD = np.clip(q['dpi'] / np.maximum(q['pitot'] * GQr[1], 1e-30), 0.3, 3.0)
        X_ = lambda s: xp0 * GXr[s]
        Lk = [np.zeros_like(c)]
        for k in range(1, N + 1):
            Lk.append(np.maximum(Lk[-1], np.maximum.reduce([X_(k - 1), 1.5 * rD * X_(k), 1.5 * rD ** 2 * X_(k + 1)])))
        LR = [ex['HS']] + [3 * rD ** 2 * X_(k + 1) + 2 * ex['HS'] * X_(k - 1) for k in range(1, N + 1)]
        L2 = Lk[2]
        # P-GRD's mu-free constants for s_* (eq:tl5-hfg-cinf), as in levelG
        C1face = cummax_v((v2 ** 3 * R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2) ** 2 + 4 * dgam ** 2 * (72 * L2 ** 2 + 8 * (k1 + 1) ** 2))).reshape(sh))
        C1g = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * C1face[:, :, None]).ravel()
        C10g = np.sqrt(516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3 * ((v2 ** 3 * (1 + 6 * L2) ** 2).reshape(sh)[:, 0, :].max(axis=1))[:, None, None]).ravel()
        C1rface = cummax_v((v2 ** 3 * R ** -3 * 32 * dgam ** 2 * k2 ** 2).reshape(sh))
        C1r = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * (C1rface * facearea)[:, :, None]).ravel()
        Mm = lambda m: sum(7 ** j for j in range(m + 2))
        Cs_ = 2 * np.maximum.reduce([2 * CS, C1g, k1j[N - 4] * SQ(2 * Mm(N - 4)) * np.maximum(CS, C1g)])
        Csr = 2 * np.maximum(C1r, k1j[N - 4] * SQ(2 * Mm(N - 4)) * C1r + k2)
        Cs0 = 2 * np.maximum.reduce([2 * C00, C10g, k1j[N - 4] * SQ(2 * Mm(N - 4)) * np.maximum(C00, C10g)])
        mP = min(1, N - 4)
        f0 = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c); f1 = kap0 + 0.5 * nX * ex['C0']; f2 = 2 * O * np.sqrt(1 + 1 / zlb + 1 / c)
        kB = np.maximum(zfr, 2.0)
        # the intrinsic-Sobolev variant (estimate of item 4's worth): component factors p_r w^(2r) v^(2r) and 258 -> 6
        CSint = np.sqrt(6 * CS3SQ * cummax_v((R ** -3 * ((1 + 8 * Ddg ** 2) / (2 * O2 * zlb) + 2 * kk1)).reshape(sh))[:, :, None] * np.ones(sh)).ravel()
        C00int = np.sqrt(86 * np.pi ** 2 * 6 * CS3SQ * np.ones(sh)).ravel()
        C1gi = np.sqrt(6 * CS3SQ * cummax_v((R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2) ** 2 + 4 * dgam ** 2 * (72 * L2 ** 2 + 8 * (k1 + 1) ** 2))).reshape(sh))[:, :, None] * np.ones(sh)).ravel()
        C10gi = np.sqrt(12 * np.pi ** 2 * CS3SQ * ((1 + 6 * L2) ** 2).reshape(sh)[:, 0, :].max(axis=1)[:, None, None] * np.ones(sh)).ravel()
        C1ri = np.sqrt(6 * CS3SQ * (cummax_v((R ** -3 * 32 * dgam ** 2 * k2 ** 2).reshape(sh)) * facearea)[:, :, None] * np.ones(sh)).ravel()
        fN4 = k1j[N - 4] * SQ(2 * Mm(N - 4))
        Cs_i = 2 * np.maximum.reduce([2 * CSint, C1gi, fN4 * np.maximum(CSint, C1gi)])
        Csr_i = 2 * np.maximum(C1ri, fN4 * C1ri + k2)
        Cs0_i = 2 * np.maximum.reduce([2 * C00int, C10gi, fN4 * np.maximum(C00int, C10gi)])
        if N == 4:
            P4 = 1 + 12 * 16 + 144 * 256
            x3, x4 = face(v2 ** 3 * R ** -3), face(v2 ** 4 * R ** -3)
            mt_ = face(np.maximum(1, np.sqrt(w2)) ** 6 * R ** 1.5)
            t3 = face(v2 ** 3 * R ** -3 * np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2))
            t2 = face(v2 ** 2 * R ** -3 * np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2))
            sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
            v6t, v4t = face(v2 ** 3), face(v2 ** 2)
            Om_t = face(2 * O2 * np.sqrt(1 + c / KAP)); kk2t = face(kk2)
            # intrinsic variant: x_r -> [R^-3], p_r -> 1, m -> [R^1.5], t_r -> [R^-3 max(..)], [v^6], [v^4] -> 1
            x3i, x4i = face(R ** -3), face(R ** -3)
            mti = face(R ** 1.5)
            t3i = face(R ** -3 * np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2)); t2i = face(R ** -3 * np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2))
            Bt_ = {}
        out = {}
        for mu in MUS:
            rk = RC.get((N, '%.2f' % ust, mu))
            if rk is None:
                Bn = bulkN(N, B4, C, mu, geo, True)
                a_o, a_i, Aint, Bint = lp_level(Bn, Eo4, Ei4, N, sh, uu, vv)
                src_ = 'LP'
            else:
                a_o, a_i = np.array(rk[0]), np.array(rk[1]); src_ = 'cache'
            Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
            Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
            phi = Phio[:, None] + Phii[None, :]
            L = (Phio[-1] + Phii[-1]) / math.log(10) + math.log10(2)
            lef = (phi / 2)[:, :, None]
            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            lSFNL = logadd(logtrap((lfuG + phi / 2).max(axis=1), uu), logtrap((lfvG + phi / 2).max(axis=0), vv))
            lMwG = (math.log(4 * SQ(2) * 9 * 2 ** N) + lSFNL - 1.5 * math.log(mu)) / math.log(10)
            out['G0b|-|-|%g' % mu] = dict(mu=mu, L=L, logMw=lMwG, logf=math.log10(0.1 / (1 + SQ(2))) - lMwG - math.log10(conv_s), conv_s=conv_s, src=src_,
                                          a_o=list(a_o), a_i=list(a_i))
            sq = math.sqrt(mu)
            # weighted recovery constants k1^(j, mu)
            alphm = []
            for j in range(N):
                cand = [sum(mu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
            k1m = [1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * alphm[j]) for j in range(N)]
            k1mu = k1m[N - 1]
            L2m = np.maximum(mu * Lk[1], mu ** 1.5 * Lk[2])
            def Cset(intr):
                CSx = CSint if intr else CS
                C00x = C00int if intr else C00
                pre1 = (6 * CS3SQ * np.ones(sh)) if intr else (258 * CS3SQ * P3 * w2.reshape(sh) ** 3)
                g1f = (R ** -3) if intr else (v2 ** 3 * R ** -3)
                C1n = np.sqrt(pre1 * cummax_v((g1f * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2m) ** 2 + 4 * dgam ** 2 * (72 * L2m ** 2 + 8 * (k1mu + 1) ** 2))).reshape(sh))[:, :, None]).ravel()
                pre0 = (12 * np.pi ** 2 * CS3SQ * np.ones(sh)) if intr else (516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3)
                g0f = np.ones_like(v2) if intr else v2 ** 3
                C10n = np.sqrt(pre0 * ((g0f * (1 + 6 * L2m) ** 2).reshape(sh)[:, 0, :].max(axis=1))[:, None, None]).ravel()
                C1rx = C1r if not intr else C1ri
                fct = k1m[mP] * SQ(2 * Mm(mP))
                CP = 2 * np.maximum.reduce([2 * CSx, C1n, fct * np.maximum(CSx, C1n)])
                CPr = 2 * np.maximum(C1rx, fct * C1rx + k2)
                CP0 = 2 * np.maximum.reduce([2 * C00x, C10n, fct * np.maximum(C00x, C10n)])
                fN = k1m[N - 4] * SQ(2 * Mm(N - 4))
                CsW = 2 * np.maximum.reduce([2 * CSx, C1n, fN * np.maximum(CSx, C1n)])
                CsrW = 2 * np.maximum(C1rx, fN * C1rx + k2)
                CsW0 = 2 * np.maximum.reduce([2 * C00x, C10n, fN * np.maximum(C00x, C10n)])
                kA = 2 * k1mu + 2
                KK = np.maximum(2 * CSx * kA, CP * kB); KKr = CPr * kB; KK0 = np.maximum(2 * C00x * kA, CP0 * kB)
                return dict(CP=CP, CPr=CPr, CP0=CP0, KK=KK, KKr=KKr, KK0=KK0, C1n=C1n, CSx=CSx, kA=kA, CsW=CsW, CsrW=CsrW, CsW0=CsW0, fct=fct)
            CSET = {False: Cset(False), True: Cset(True)}
            if N == 4:
                w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
                w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
                w1t, w2t = face(w1), face(w2_)
                lamt = 2 * (face(k1mu) + 1)
                lw = phi[:, -1] / 2 + np.log(Om_t)
            for vn, sb in VAR:
                B1 = C2.Nat(Lk, LR, sb, 1.0); Bm = C2.Nat(Lk, LR, sb, mu)
                cs1 = [C2.c2(n, B1) + sb * C2.c3(n, B1) for n in range(N + 1)]
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                k3s = 1.6 * np.max(np.array([cs1[j] + sum(bl[j][jj] * (cs1[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                s0s = min(sb, 1 / (2 * k3s.max())); s1s = min(s0s / 2, cstar * KAP / 2, s_th)
                gJ = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                gR = np.sqrt(sum(mu ** j * sum(qq[j][jj] * 7 ** (jj / 2) * (cs1[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                conv_r = Snorm(0.25 * gR * k2, one2)
                if N == 4:
                    if sb not in Bt_:
                        Btf = C2.Nat([face(L_) for L_ in Lk], [face(L_) for L_ in LR], sb, 1.0)
                        Bt_[sb] = C2.c3(4, Btf)
                    cM1 = 480 + 49 * sb * Bt_[sb]; cM2 = 4 + 49 * sb * Bt_[sb]
                for intr in ((False, True) if vn == 'nat' else (False,)):
                    cs_ = CSET[intr]
                    Csx, Csrx, Cs0x = (Cs_i, Csr_i, Cs0_i) if intr else (Cs_, Csr, Cs0)
                    lsupC = (np.log(Csx).reshape(sh) - N / 2 * math.log(mu) + lef).max()
                    ao = f0 * cs_['CP'] + f2 * gJ * cs_['KK']; ai = f1 * cs_['CP'] + f2 * gJ * cs_['KK']
                    lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(ao).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(ai).reshape(sh) + lef).max(axis=(0, 2)), vv))
                    integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
                    Rrho = mu ** -1.5 * integ(f0 * cs_['CPr'] + f2 * gJ * cs_['KKr'], f1 * cs_['CPr'] + f2 * gJ * cs_['KKr'])
                    R0 = mu ** -1.5 * integ(f0 * cs_['CP0'] + f2 * gJ * cs_['KK0'], f1 * cs_['CP0'] + f2 * gJ * cs_['KK0'])
                    lSM = None; rMr = rM0 = eMc = 0.0; parts = {}
                    if N == 4:
                        if intr:
                            X1 = np.sqrt(x3i * (1 + 49 * w1t)); X2 = np.sqrt(x4i / 2) * (SQ(602) * lamt + np.sqrt(14 * w2t)); X2p = np.sqrt(x4i / 2) * SQ(602) * sig_t
                            Y1 = np.sqrt(t3i) * (1 + 7 * lamt); Y1p = 7 * np.sqrt(t3i) * sig_t; Y1pp = np.pi * SQ(98) * np.ones_like(t3i); Y2 = np.sqrt(t2i); Y2pp = np.pi * SQ(686) * np.ones_like(t3i)
                            mt = mti
                        else:
                            X1 = np.sqrt(P3 * x3 * (1 + 49 * w1t)); X2 = np.sqrt(P4 * x4 / 2) * (SQ(602) * lamt + np.sqrt(14 * w2t)); X2p = np.sqrt(P4 * x4 / 2) * SQ(602) * sig_t
                            Y1 = np.sqrt(t3) * (1 + 7 * lamt); Y1p = 7 * np.sqrt(t3) * sig_t; Y1pp = np.pi * np.sqrt(98 * v6t); Y2 = np.sqrt(t2); Y2pp = np.pi * np.sqrt(686 * v4t)
                            mt = mt_
                        lwt = lw + np.log(mt)
                        lSM = -1.5 * math.log(mu) + logtrap(lwt + np.log((cM1 * X1 * Y1 + cM2 * X2 * Y2) * kk2t), uu)
                        rMr = mu ** -1.5 * math.exp(logtrap(lwt + np.log(np.sqrt(kk2t) * (cM1 * X1 * Y1p + cM2 * X2p * Y2)), uu))
                        rM0 = mu ** -1.5 * math.exp(logtrap(lwt + np.log(np.sqrt(kk2t) * (cM1 * X1 * Y1pp + cM2 * X2 * Y2pp)), uu))
                        eMc = mu ** -1.5 * math.exp(logtrap(lwt + np.log(cM2 * X2p * Y2pp), uu))
                        it = int(np.argmax(lwt + np.log((cM1 * X1 * Y1 + cM2 * X2 * Y2) * kk2t)))
                        L10 = np.log10; at = lambda z: z[it] if np.ndim(z) else z
                        parts = dict(u=float(uu[it]), ephi=float(phi[it, -1] / 2 / np.log(10)), Om=float(L10(Om_t[it])), m=float(L10(mt[it])),
                                     t1=float(L10(at(cM1) * X1[it] * Y1[it])), t2=float(L10(at(cM2) * X2[it] * Y2[it])),
                                     X1=float(L10(X1[it])), Y1=float(L10(Y1[it])), X2=float(L10(X2[it])), Y2=float(L10(Y2[it])), cM1=float(L10(at(cM1))), cM2=float(L10(at(cM2))), lam=float(L10(lamt[it])), k2=float(L10(kk2t[it])))
                    # pointwise attribution at the point of the sup of the outgoing integrand (S_F)
                    lo3 = np.log(ao).reshape(sh) + lef
                    ip = int(np.argmax(lo3)); L10 = np.log10
                    CSGr = np.broadcast_to(CSG, ao.shape) if np.ndim(CSG) else CSG
                    Ob = (O / np.sqrt(c))
                    kAv, kBv = cs_['kA'], np.broadcast_to(kB, ao.shape)
                    top = 7 ** (N / 2) * (csm[N] + 1)
                    pt = dict(ephi=float(lo3.ravel()[ip] / np.log(10) - L10(ao[ip])), ao=float(L10(ao[ip])), f0CP=float(L10(f0[ip] * cs_['CP'][ip])), f2gK=float(L10(f2[ip] * gJ[ip] * cs_['KK'][ip])),
                              gJ=float(L10(gJ[ip])), top=float(L10(top[ip])), cN=float(L10(csm[N][ip])), KK=float(L10(cs_['KK'][ip])), A=float(L10(2 * cs_['CSx'][ip] * kAv[ip])), B=float(L10(cs_['CP'][ip] * kBv[ip])),
                              CP=float(L10(cs_['CP'][ip])), CS=float(L10(cs_['CSx'][ip])), C1=float(L10(cs_['C1n'][ip])), fmx=float(L10(cs_['fct'][ip] * max(cs_['CSx'][ip], cs_['C1n'][ip]))),
                              k1=float(L10(k1mu[ip])), kA=float(L10(kAv[ip])), kB=float(L10(kBv[ip])), f2=float(L10(f2[ip])), f0=float(L10(f0[ip])), CSG=float(L10(CSGr[ip])), Ob=float(L10(Ob[ip])),
                              u=float(Ur.ravel()[ip // NX] if False else uu[np.unravel_index(ip, sh)[0]]), v=float(vv[np.unravel_index(ip, sh)[1]]))
                    # s_* with the weighted constants C_(inf,mu)^(N-4) (variant, deduced; still mu^(-N/2))
                    lsupW = (np.log(cs_['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max()
                    lStot = lSF if lSM is None else logadd(lSF, lSM)
                    lMw = math.log(8 * SQ(2)) + lStot
                    lclose = math.log(0.1 / (8 * (2 + SQ(2)))) - lStot
                    leps = min(lclose, math.log(s1s / (4 * (2 + SQ(2)))) - lsupC)
                    lf = math.log(0.5) + leps - math.log(conv_s)
                    eta = min(0.5 * s1s, (1 / 80) / (R0 + rM0), s1s / (4 * Cs0x.max()))
                    lh = math.log(0.5) + leps
                    lrho = min(lh - math.log(conv_r + eMc * eta), math.log((1 / 80) / (Rrho + rMr)), math.log(s1s / (4 * Csrx.max())))
                    LN = math.log(10)
                    d = dict(mu=mu, src=src_, L=L, logMw=lMw / LN, logSF=lSF / LN, logSM=(lSM / LN if lSM is not None else None),
                             logf=lf / LN, logrho=lrho / LN, logeta=math.log10(eta), s1=s1s, bind='closing' if lclose <= leps + 1e-12 else 's_*',
                             conv_s=conv_s, conv_r=conv_r, parts=parts, lclose=lclose / LN, leps_s=(math.log(s1s / (4 * (2 + SQ(2)))) - lsupC) / LN, lsupC=lsupC / LN, k3=float(k3s.max()),
                             logf_close=(math.log(0.5) + lclose - math.log(conv_s)) / LN, pt=pt, lsupW=lsupW / LN,
                             logf_sw=(math.log(0.5) + min(lclose, math.log(s1s / (4 * (2 + SQ(2)))) - lsupW) - math.log(conv_s)) / LN, Rrho=Rrho, R0=R0, rMr=rMr, rM0=rM0, eMc=eMc,
                             mx=dict(gJ=float(gJ.max()), gR=float(gR.max()), KK=float(cs_['KK'].max()), CP=float(cs_['CP'].max()), C1n=float(cs_['C1n'].max()),
                                     CS=float(cs_['CSx'].max()), kA=float(cs_['kA'].max()), k1mu=float(k1mu.max()), k1mP=float(k1m[mP].max()),
                                     cNm=float(np.max(csm[N])), cN1=float(np.max(cs1[N])), f2=float(f2.max()), L2m=float(L2m.max())))
                    out['%s|%g|%s|%g' % (vn + ('int' if intr else ''), sb, 'tri' if N == 4 else 'none', mu)] = d
            sel = [(k, v) for k, v in out.items() if k.endswith('|%g' % mu) and k.split('|')[0] in ('nat', 'natint') and '|1e-06|' in k]
            print('[%s] u* %.2f N %d mu %g (%s): log F2 %.2f | ' % (TAG, ust, N, mu, src_, L) + ' | '.join(
                '%s: Mw %.1f (SF %.1f SM %s) f %.1f rho %.1f eta %.1f s1 %.0e' % (k.split('|')[0], v['logMw'], v['logSF'], ('%.1f' % v['logSM']) if v['logSM'] is not None else '-', v['logf'], v['logrho'], v['logeta'], v['s1'])
                for k, v in sel) + ' | G0b-type %.1f f %.1f' % (out['G0b|-|-|%g' % mu]['logMw'], out['G0b|-|-|%g' % mu]['logf']), flush=True)
        row[str(N)] = out
    res['%.2f' % ust] = row
    json.dump(res, open('levelS_%s_%s_%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_')), 'w'), indent=1, default=float)
