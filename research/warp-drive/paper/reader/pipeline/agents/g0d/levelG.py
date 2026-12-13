"""G0d: the sharpened closing of thm:tl5-hfg / thm:tl5-hf4g (proofs/P-GRD.md) at level N; derived from G0c levelN.py. Original doc: the closing of thm:tl5-hf (proofs/P-HF.md) at level N, evaluated in floating point on G0/G0b's provisional
approximants (computed), with the couplings bounded from G0b's careful per-letter data and the growth model of
growthmodel.py (estimates, labelled in the report).  usage: levelN.py SEED NLIST USTARS MUS [scale]"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S, lemmaF as LF, evalapp as EA, drive0 as D0, final as FN
import pointx as PX, growthmodel as GM, gconst, glob, cg as CG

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
            b[j] += m * d['X11'] * b[j0]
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
SBLIST = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12]
DIAG = os.environ.get('G0D_DIAG') == '1'
RC = {}
for fn in glob.glob('../g0c/levelN_s%d_*.json' % SEED):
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
        Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)
        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
        base = (SQ(3) + 8 / 3) * Krec * (1 + SQ(7) * (3 * DZ1 + 2 * DZ2)) + r0
        alph = [SQ(2) * np.max(np.array(a[:j + 1]), axis=0) for j in range(N)]       # alpha^(j), a[0] = 0
        k1j = [1.2 * (base + (4 / 3) * alph[j]) for j in range(N)]
        k1 = k1j[N - 1]
        q1 = np.max(np.array(b[:N]), axis=0); k2 = 1.6 * q1
        xp0 = np.maximum(q['pi_T'], q['pi_E'])
        rD = np.clip(q['dpi'] / np.maximum(q['pitot'] * GQr[1], 1e-30), 0.3, 3.0)
        X_ = lambda s: xp0 * GXr[s]
        Lk = [np.zeros_like(c)]
        for k in range(1, N + 1):
            Lk.append(np.maximum(Lk[-1], np.maximum.reduce([X_(k - 1), 1.5 * rD * X_(k), 1.5 * rD ** 2 * X_(k + 1)])))
        LR = [ex['HS']] + [3 * rD ** 2 * X_(k + 1) + 2 * ex['HS'] * X_(k - 1) for k in range(1, N + 1)]
        Bp = CG.Bounds(Lk, LR)
        cg_ = [CG.c_g(n, Bp) for n in range(N + 1)]; cQ_ = [CG.c_Q(n, Bp) for n in range(N + 1)]; c3_ = [CG.c_3(n, Bp) for n in range(N + 1)]
        Bp2 = CG.Bounds2(Lk, LR)
        cQ2_ = [CG.c_Q(n, Bp2) for n in range(N + 1)]; c32_ = [CG.c_3(n, Bp2) for n in range(N + 1)]
        # Sobolev and point constants (lem:tl5-hfg-linfty): Lambda_2 in C1 and C_(1,0)
        L2 = Lk[2] if N >= 2 else Lk[-1]
        C1face = cummax_v((v2 ** 3 * R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2) ** 2 + 4 * dgam ** 2 * (72 * L2 ** 2 + 8 * (k1 + 1) ** 2))).reshape(sh))
        C1g = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * C1face[:, :, None]).ravel()
        C10face = (v2 ** 3 * (1 + 6 * L2) ** 2).reshape(sh)[:, 0, :].max(axis=1)
        C10g = np.sqrt(516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3 * C10face[:, None, None]).ravel()
        C1rface = cummax_v((v2 ** 3 * R ** -3 * 32 * dgam ** 2 * k2 ** 2).reshape(sh))
        C1r = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * (C1rface * facearea)[:, :, None]).ravel()
        Mm = lambda m: sum(7 ** j for j in range(m + 2))
        def Cinf(m):
            return 2 * np.maximum.reduce([2 * CS, C1g, k1j[m] * SQ(2 * Mm(m)) * np.maximum(CS, C1g)])
        def Cinfr(m):
            return 2 * np.maximum(C1r, k1j[m] * SQ(2 * Mm(m)) * C1r + k2)
        def Cinf0(m):
            return 2 * np.maximum.reduce([2 * C00, C10g, k1j[m] * SQ(2 * Mm(m)) * np.maximum(C00, C10g)])
        mP = min(1, N - 4)
        CP, CPr, CP0 = Cinf(mP), Cinfr(mP), Cinf0(mP)
        Cs_, Csr, Cs0 = Cinf(N - 4), Cinfr(N - 4), Cinf0(N - 4)
        kg = np.maximum(zfr, 2 * k1 + 2)
        # level-4 face quantities (lem:tl5-hf4-face, lem:tl5-hfg-mixed)
        if N == 4:
            P4 = 1 + 12 * 16 + 144 * 256
            x3, x4 = face(v2 ** 3 * R ** -3), face(v2 ** 4 * R ** -3)
            mt_ = face(np.maximum(1, np.sqrt(w2)) ** 6 * R ** 1.5)
            t3 = face(v2 ** 3 * R ** -3 * np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2))
            t2 = face(v2 ** 2 * R ** -3 * np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2))
            lam_t = 2 * (face(k1) + 1); sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
            L2t = face(L2); L2bt = face(np.maximum(L2, L2 ** 2))
            Xg = np.maximum.reduce([np.sqrt(P3 * x3 * (1 + 64680 * L2t ** 2)), np.sqrt(P4 * x4 / 2) * (SQ(602) * lam_t + 789 * L2bt), np.sqrt(P4 * x4 / 2) * SQ(602) * sig_t])
            Yt = np.maximum.reduce([np.sqrt(t3) * (1 + 7 * lam_t), 7 * np.sqrt(t3) * sig_t, np.sqrt(t2), np.pi * np.sqrt(98 * face(v2 ** 3)), np.pi * np.sqrt(686 * face(v2 ** 2))])
            Om_t = face(2 * O2 * np.sqrt(1 + c / KAP)); kk2t = face(kk2)
            Bt = CG.Bounds([face(L) for L in Lk], [face(L) for L in LR])
            c4t = {'g': CG.c_g(4, Bt), 'Q': CG.c_Q(4, Bt), '3': CG.c_3(4, Bt)}
            # merged level 4 (thm:tl5-hf4, as written): [c_4]_t with the face sup of P-HF's uniform Lambda, X_t with [Lambda]_t
            LamP = np.maximum.reduce([np.ones_like(c), ex['HS'], 1.5 * xp0 * GXr[N + 2] * rD ** 2, 1.5 * xp0 * GXr[N + 1] * rD])
            LPt = face(LamP)
            XgP = np.maximum.reduce([np.sqrt(P3 * x3 * (1 + 64680 * LPt ** 2)), np.sqrt(P4 * x4 / 2) * (SQ(602) * lam_t + 789 * LPt ** 2), np.sqrt(P4 * x4 / 2) * SQ(602) * sig_t])
            c4P = frakc(4, LPt)
            lmP = np.log(98) + np.log(Om_t * c4P * mt_ * XgP * Yt)
            Bt2 = CG.Bounds2([face(L) for L in Lk], [face(L) for L in LR])
            c4t.update({'Q2': CG.c_Q(4, Bt2), '32': CG.c_3(4, Bt2)})
        VAR = [('g', 0.125)] + [('Q', sb) for sb in SBLIST] + [('Q2', sb) for sb in (1e-4, 1e-6, 1e-8)]
        out = {}
        for mu in MUS:
            rk = RC.get((N, '%.2f' % ust, mu))
            if rk is None:
                Bn = bulkN(N, B4, C, mu, geo, True)
                a_o, a_i, Aint, Bint = lp_level(Bn, Eo4, Ei4, N, sh, uu, vv)
                src_ = 'LP'
            else:
                a_o, a_i = np.array(rk[0]), np.array(rk[1]); src_ = 'G0c'
            Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
            Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
            phi = Phio[:, None] + Phii[None, :]
            L = (Phio[-1] + Phii[-1]) / math.log(10) + math.log10(2)
            lef = (phi / 2)[:, :, None]
            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            lSFNL = logadd(logtrap((lfuG + phi / 2).max(axis=1), uu), logtrap((lfvG + phi / 2).max(axis=0), vv))
            lMwG = (math.log(4 * SQ(2) * 9 * 2 ** N) + lSFNL - 1.5 * math.log(mu)) / math.log(10)
            if N == 4:
                out['merged4|-|-|%g' % mu] = dict(mu=mu, logSM=(-2 * math.log(mu) + logtrap(lmP + phi[:, -1] / 2 + np.log(kk2t), uu)) / math.log(10))
            out['G0b|-|-|%g' % mu] = dict(mu=mu, L=L, logMw=lMwG, logf=math.log10(0.1 / (1 + SQ(2))) - lMwG - math.log10(conv_s), conv_s=conv_s, src=src_)
            for vn, sb in VAR:
                cs = cg_ if vn == 'g' else ([cQ_[n] + sb * c3_[n] for n in range(N + 1)] if vn == 'Q' else [cQ2_[n] + sb * c32_[n] for n in range(N + 1)])
                k3s = 1.6 * np.max(np.array([cs[j] + sum(bl[j][jj] * (cs[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                s0s = min(sb, 1 / (2 * k3s.max())); s1s = min(s0s / 2, cstar * KAP / 2, s_th)
                gNg = np.sqrt(sum(sum(qq[j][jj] * 7 ** (jj / 2) * (cs[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                core = 2 * O * gNg * kg * np.sqrt(1 + 1 / zlb + 1 / c)
                aog = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c) + core
                aig = kap0 + 0.5 * nX * ex['C0'] + core
                lfo = np.log((aog * CP).reshape(sh)); lfi = np.log((aig * CP).reshape(sh))
                lSF = -1.5 * math.log(mu) + logadd(logtrap((lfo + lef).max(axis=(1, 2)), uu), logtrap((lfi + lef).max(axis=(0, 2)), vv))
                lSF0 = -1.5 * math.log(mu) + logadd(logtrap(lfo.max(axis=(1, 2)), uu), logtrap(lfi.max(axis=(0, 2)), vv))
                integ = lambda F: np.trapezoid(face(aog * F), uu) + np.trapezoid((aig * F).reshape(sh).max(axis=(0, 2)), vv)
                Rrho = mu ** -1.5 * integ(CPr); R0 = mu ** -1.5 * integ(CP0)
                conv_r = Snorm(0.25 * gNg * k2, one2)
                lsupC = (np.log(Cs_).reshape(sh) - N / 2 * math.log(mu) + lef).max()
                triples = [('none', None)] if N != 4 else [('graded', 1.5), ('ungraded', 2.0)]
                for tn, pw in triples:
                    if tn == 'none':
                        lSM = None; rMc = 0.0; eMc = 0.0
                    else:
                        c4v = c4t['g'] if vn == 'g' else (c4t['Q'] + sb * c4t['3'] if vn == 'Q' else c4t['Q2'] + sb * c4t['32'])
                        lm = np.log(98) + phi[:, -1] / 2 + np.log(Om_t * c4v * mt_ * Xg * Yt)
                        if DIAG and vn == 'Q' and sb == 1e-12 and tn == 'graded':
                            it = int(np.argmax(lm + np.log(kk2t))); L10 = np.log10
                            X1 = np.sqrt(P3 * x3 * (1 + 64680 * L2t ** 2)); X2 = np.sqrt(P4 * x4 / 2) * (SQ(602) * lam_t + 789 * L2bt); X3 = np.sqrt(P4 * x4 / 2) * SQ(602) * sig_t
                            Y1 = np.sqrt(t3) * (1 + 7 * lam_t); Y2 = 7 * np.sqrt(t3) * sig_t
                            print('   DIAG N4 mu %g face u=%.3f: log10 98 %.2f e^phi/2 %.2f [2O^2(1+c/k)^1/2] %.2f [c*4] %.2f m(t) %.2f X %.2f (X1 %.2f X2 %.2f X3 %.2f; sqrt(p4 x4/2) %.2f, lam_t %.2f, [L2] %.2f) Y %.2f (Y1 %.2f Y2 %.2f; t3 %.2f) [k2] %.2f | logSF %.2f' % (
                                mu, uu[it], L10(98), phi[it, -1] / 2 / np.log(10), L10(Om_t[it]), L10(c4v[it]), L10(mt_[it]), L10(Xg[it]), L10(X1[it]), L10(X2[it]), L10(X3[it]), L10(np.sqrt(P4 * x4[it] / 2)), L10(lam_t[it]), L10(L2t[it]), L10(Yt[it]), L10(Y1[it]), L10(Y2[it]), L10(t3[it]), L10(kk2t[it]), lSF / np.log(10)), flush=True)
                        if tn == 'graded':
                            lSM = -1.5 * math.log(mu) + logtrap(lm + np.log(kk2t), uu)
                            rMc = mu ** -1.5 * math.exp(logtrap(lm + 0.5 * np.log(kk2t), uu))
                            eMc = mu ** -1.5 * math.exp(logtrap(lm, uu))
                        else:
                            lSM = -2 * math.log(mu) + logtrap(lm + np.log(kk2t), uu)
                            rMc = math.exp(logtrap(lm + 0.5 * np.log(kk2t), uu))
                            eMc = mu ** 2 * math.exp(logtrap(lm, uu))
                    lStot = lSF if lSM is None else logadd(lSF, lSM)
                    lMw = math.log(8 * SQ(2)) + lStot
                    # targets (margin 10; delta_w <= eps; budget halves as in G0c)
                    leps = min(math.log(0.1 / (8 * (2 + SQ(2)))) - lStot, math.log(s1s / (4 * (2 + SQ(2)))) - lsupC)
                    eps = math.exp(leps)
                    lf = math.log(0.5) + leps - math.log(conv_s)
                    eta = min(0.5 * s1s, (1 / 80) / (R0 + rMc), s1s / (4 * Cs0.max()))
                    # rho: conv_r rho + eMc rho (rho + eta) <= eps/2 ; (Rrho + 2 rMc) rho <= 1/80 ; Csr rho <= s1/4
                    # log-space (within a factor 2 of the quadratic root): rho <= min(eps/2 / B, sqrt(eps/2 / A))
                    lh = math.log(0.5) + leps
                    lrho1 = lh - math.log(conv_r + eMc * eta)
                    if eMc > 0:
                        lrho1 = min(lrho1, 0.5 * (lh - math.log(eMc)))
                    lrho = min(lrho1, math.log((1 / 80) / (Rrho + 2 * rMc)), math.log(s1s / (4 * Csr.max())))
                    LN = math.log(10)
                    d = dict(mu=mu, src=src_, L=L, logMw=lMw / LN, logSF=lSF / LN, logSM=(lSM / LN if lSM is not None else None),
                             logG=(math.log(2) + lSF0) / LN, logf=lf / LN, logrho=lrho / LN, logeta=math.log10(eta),
                             s1=s1s, s0=s0s, bind='closing' if math.log(0.1 / (8 * (2 + SQ(2)))) - lStot <= math.log(s1s / (4 * (2 + SQ(2)))) - lsupC else 's_*',
                             conv_s=conv_s, conv_r=conv_r, Rrho=Rrho, R0=R0,
                             mx=dict(gNg=float(gNg.max()), kg=float(kg.max()), k1=float(k1.max()), k1P=float(k1j[mP].max()), CP=float(CP.max()),
                                     C1g=float(C1g.max()), CS=float(CS.max()), cN=float(np.max(cs[N])), L2=float(L2.max()), LN=float(Lk[N].max()),
                                     k3=float(k3s.max())))
                    key = '%s|%s|%s|%g' % (vn, '%g' % sb, tn, mu)
                    out[key] = d
            best = {}
            print('[%s] u* %.2f N %d mu %g (%s): log F2 %.2f | ' % (TAG, ust, N, mu, src_, L) + ' | '.join(
                '%s: Mw %.1f (SF %.1f SM %s) f %.1f rho %.1f eta %.1f s1 %.0e [%s]' % (k.split('|' + '%g' % mu)[0], v['logMw'], v['logSF'], ('%.1f' % v['logSM']) if v['logSM'] is not None else '-', v['logf'], v['logrho'], v['logeta'], v['s1'], v['bind'])
                for k, v in out.items() if k.endswith('|%g' % mu) and (k.startswith('g|') or k.startswith('Q|1e-06|') or k.startswith('Q2|1e-06|'))) + ' | G0b-type mu^-3/2: Mw %.1f f %.1f' % (out['G0b|-|-|%g' % mu]['logMw'], out['G0b|-|-|%g' % mu]['logf']), flush=True)
        row[str(N)] = out
    res['%.2f' % ust] = row
    json.dump(res, open('levelG_%s_%s_%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_')), 'w'), indent=1, default=float)
