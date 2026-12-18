"""G0c: the closing of thm:tl5-hf (proofs/P-HF.md) at level N, evaluated in floating point on G0/G0b's provisional
approximants (computed), with the couplings bounded from G0b's careful per-letter data and the growth model of
growthmodel.py (estimates, labelled in the report).  usage: levelN.py SEED NLIST USTARS MUS [scale]"""
import sys, json, time, math, numpy as np
sys.path.insert(0, '../g0')
import sources as S, lemmaF as LF, evalapp as EA, drive0 as D0, final as FN
import pointx as PX, growthmodel as GM, gconst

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
for k_, v_ in np.load('exactm_%s.npz' % TAG).items():
    cdb_all['ex_' + k_] = v_       # exact per-letter same-level norms (exactm.py)
Fs = S.seed(U, V, X, 2)
SMAX = max(NLIST) + 3
GQ, GX, _ = GM.to_fine('growth_%s.npz' % TAG, tg, sg, xg, SMAX, SCALE)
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
    # level 0, for comparison with G0b (Sym^2, 5 blocks) and the 4-block merge
    ar5 = LF.ray_rates(B5, Eo5, Ei5, RTS).reshape((len(RTS),) + sh).max(axis=3); A5 = LF.lp_rates(ar5, RTS, uu, vv)
    ar4 = LF.ray_rates(B4, Eo4, Ei4, RTS).reshape((len(RTS),) + sh).max(axis=3); A4 = LF.lp_rates(ar4, RTS, uu, vv)
    row = dict(L0_5=(A5[2] + A5[3]) / math.log(10) + math.log10(2), L0_4=(A4[2] + A4[3]) / math.log(10) + math.log10(2))
    print('[%s] u* = %.2f: level 0 (Sym^2): 5 blocks %.2f, P-HF 4 blocks %.2f  (%.0f s)' % (TAG, ust, row['L0_5'], row['L0_4'], time.time() - t0), flush=True)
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
    for N in NLIST:
        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)
        Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
        Kmax = R * np.maximum.reduce([np.exp(-(Pp + Qq)), np.exp(Pp), np.exp(Qq)])
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)
        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
        alphaA = SQ(2) * np.max(np.array(a[:N]), axis=0)
        k1 = 1.2 * ((SQ(3) + 8 / 3) * Krec * (1 + SQ(7) * (3 * DZ1 + 2 * DZ2)) + r0 + (4 / 3) * alphaA)
        q1 = np.max(np.array(b[:N]), axis=0); k2 = 1.6 * q1
        # Lambda: bound at the point on L^B pi, L^B Gamma', L^B D Gamma', D L^B Gamma', L^B Riem, |B| <= N (estimate)
        xp0 = np.maximum(q['pi_T'], q['pi_E'])
        rD = q['dpi'] / np.maximum(q['pitot'] * GQr[1], 1e-30)          # full gradient against one more letter
        rD = np.clip(rD, 0.3, 3.0)
        Lam = np.maximum.reduce([np.ones_like(c), ex['HS'], 1.5 * xp0 * GXr[N + 2] * rD ** 2, 1.5 * xp0 * GXr[N + 1] * rD])
        cn_P = [frakc(n, Lam) for n in range(N + 1)]
        Lk = [np.maximum.reduce([np.ones_like(c), ex['HS'], 1.5 * xp0 * GXr[k + 2] * rD ** 2, 1.5 * xp0 * GXr[k + 1] * rD]) for k in range(N + 1)]
        cn_G = [frakc(n, Lam, Lk) for n in range(N + 1)]
        Mw_ = sum(7 ** j for j in range(N - 2))                     # frak M = number of words of length <= N - 3
        C1rface = cummax_v((v2 ** 3 * R ** -3 * 32 * dgam ** 2 * k2 ** 2).reshape(sh))
        C1r = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * (C1rface * facearea)[:, :, None]).ravel()
        Cinfr = 2 * np.maximum(C1r, k1 * SQ(2 * Mw_) * C1r + k2)
        VAR = {}
        for vn, cn, LamC in (('P', cn_P, Lam), ('G', cn_G, Lk[min(3, N)])):
            k3 = 1.6 * np.max(np.array([cn[j] + sum(bl[j][jj] * (cn[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
            s0 = np.minimum(1 / 8, 1 / (2 * k3.max()))
            C1face = cummax_v((v2 ** 3 * R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * LamC) ** 2 + 4 * dgam ** 2 * (72 * LamC ** 2 + 8 * (k1 + 1) ** 2))).reshape(sh))
            C1 = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * C1face[:, :, None]).ravel()
            Cinf = 2 * np.maximum.reduce([2 * CS, C1, k1 * SQ(2 * Mw_) * np.maximum(CS, C1)])
            VAR[vn] = (cn, k3, s0, C1, Cinf)
        out = {}
        for cross in (True, False):
            for mu in (MUS if cross else [1.0]):
                Bn = bulkN(N, B4, C, mu, geo, cross)
                a_o, a_i, Aint, Bint = lp_level(Bn, Eo4, Ei4, N, sh, uu, vv)
                Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
                Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
                phi = (Phio[:, None] + Phii[None, :])
                L = (Aint + Bint) / math.log(10) + math.log10(2)
                dd = {}
                for vn in ('P', 'G'):
                    cn, k3, s0, C1, Cinf = VAR[vn]
                    qm = qq if cross else [[(np.ones_like(c) if jj == j else np.zeros_like(c)) for jj in range(N + 1)] for j in range(N + 1)]
                    gN = np.sqrt(sum(mu ** j * sum(qm[j][jj] * 7 ** (jj / 2) * (cn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                    sigN = np.sqrt(sum(mu ** j * sum(qm[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                    core = 2 * O * gN * (2 * k1 + 4) * mu ** (-N / 2) * np.sqrt(1 + 1 / zlb + 1 / c)
                    ao = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c) + core
                    ai = kap0 + 0.5 * nX * ex['C0'] + core
                    lfo = np.log((ao * Cinf).reshape(sh)); lfi = np.log((ai * Cinf).reshape(sh)); lef = (phi / 2)[:, :, None]
                    lSF = -N / 2 * math.log(mu) + logadd(logtrap((lfo + lef).max(axis=(1, 2)), uu), logtrap((lfi + lef).max(axis=(0, 2)), vv))
                    lSF0 = -N / 2 * math.log(mu) + logadd(logtrap(lfo.max(axis=(1, 2)), uu), logtrap(lfi.max(axis=(0, 2)), vv))
                    rw = np.trapezoid((ao * Cinfr).reshape(sh).max(axis=(1, 2)), uu) + np.trapezoid((ai * Cinfr).reshape(sh).max(axis=(0, 2)), vv)
                    # eps_w conversion (phi = 0, i.e. the uniform target as in G0b; and with the weight, for the allocation)
                    ric = 2 * SQ(15) * SQ(72) / R ** 4
                    def Snorm(sfun, wt):
                        so = (2 * O2 * sfun).reshape(sh); si = (2 * np.sqrt(c) * O2 * sfun).reshape(sh)
                        Ro = (2 * np.pi ** 2 * R ** 3).reshape(sh).max(axis=2)
                        No = np.sqrt(np.trapezoid(wt * so.max(axis=2) ** 2 * Ro, vv, axis=1)); Ni = np.sqrt(np.trapezoid(wt * si.max(axis=2) ** 2 * Ro, uu, axis=0))
                        return np.trapezoid(No, uu) + np.trapezoid(Ni, vv)
                    one = np.ones((sh[0], sh[1]))
                    conv_s = Snorm(sigN * ric, one); conv_s_w = Snorm(sigN * ric, np.exp(-np.minimum(phi, 700)))
                    conv_0 = Snorm(ric * np.ones_like(c), one)
                    conv_r = Snorm(0.25 * gN * k2, one)
                    lMw = math.log(8 * SQ(2)) + lSF
                    # targets: closing 8 S_F (sqrt2 delta + 4 eps) <= 0.1 with delta <= eps; s_* < s_1 (A_w part, half of s_1);
                    # r_w <= 1/40; the rho-parts get half of each budget
                    s_th = THETA / ((SQ(2) + 0.5) * np.max(np.maximum((c + KAP) / np.minimum(c, KAP), (1 + KAP * c) / (KAP * c))))
                    cstar = c.min()
                    s1 = min(s0 / 2, cstar * KAP / 2, s_th)
                    lAw_close = math.log(0.1 / 8) - lSF
                    lAw_sstar = math.log(0.5 * s1 / 2) - (np.log(Cinf).reshape(sh) - N / 2 * math.log(mu) + lef).max()
                    leps = min(lAw_close, lAw_sstar) - math.log(4 + SQ(2))
                    lf_t = math.log(0.5) + leps - math.log(conv_s)
                    lrho_t = min(math.log(0.5) + leps - math.log(conv_r), math.log(0.025 / rw), math.log(0.5 * s1 / Cinfr.max()))
                    lfrho_t = lrho_t - math.log(2 * SQ(15) * SQ(72) / Rmin ** 4)
                    LN10 = math.log(10)
                    lG = (math.log(2) + lSF0) / LN10
                    # G0b-type nonlinear constant with the level-N rates: M_w = 4 sqrt2 c_NL S_F^NL mu^-pw, c_NL = 9 2^N (G0 sec. 5)
                    lSFNL = logadd(logtrap((lfuG + phi / 2).max(axis=1), uu), logtrap((lfvG + phi / 2).max(axis=0), vv))
                    lSFNL0 = logadd(logtrap(lfuG.max(axis=1), uu), logtrap(lfvG.max(axis=0), vv))
                    lMwG = math.log(4 * SQ(2) * 9 * 2 ** N) + lSFNL
                    gb = dict(Mw_half=(lMwG - N / 2 * math.log(mu)) / LN10, Mw_full=(lMwG - N * math.log(mu)) / LN10,
                              Mw_g0b=(lMwG - 1.5 * math.log(mu)) / LN10, F2G_half=L + (math.log(9 * 2 ** N) + lSFNL0 - N / 2 * math.log(mu)) / LN10)
                    d = dict(mu=mu, cross=cross, L=L, logF2=L, logG=lG, logF2G=L + lG,
                             logMw=lMw / LN10, logSF=lSF / LN10, conv0=conv_0, conv_s=conv_s, conv_s_w=conv_s_w,
                             conv_r=conv_r, logf=lf_t / LN10, logrho=lrho_t / LN10, logfrho=lfrho_t / LN10,
                             bind='closing' if lAw_close <= lAw_sstar else 's_*', s0=s0, s1=s1, logAwclose=lAw_close / LN10,
                             logAwsstar=lAw_sstar / LN10, rw=rw, g0btype=gb,
                             med=dict(gN=float(np.median(gN)), gNmax=float(gN.max()), k1max=float(k1.max()), k1med=float(np.median(k1)),
                                      k2max=float(k2.max()), Lammax=float(Lam.max()), CSmax=float(CS.max()), C1max=float(C1.max()),
                                      Cinfmax=float(Cinf.max()), cNmax=float(cn[N].max()), alphaAmax=float(alphaA.max()),
                                      sigNmax=float(sigN.max()), coremax=float(core.max())))
                    dd[vn] = d
                d = dd['P']; d['graded'] = dd['G']; d['a_o'] = list(a_o); d['a_i'] = list(a_i)
                out[('x' if cross else 'floor') + '%g' % mu] = d
                print('[%s] u* %.2f N %d %s mu %g: G0b-type Mw (mu^-N/2) %.2f (mu^-N) %.2f | log F^2 %.2f | log G %.2f | log F^2G %.2f | log Mw %.2f | f %.1f rho %.1f (f_rho %.1f) [%s] | graded: Mw %.2f f %.1f rho %.1f [%s] | conv0 %.0f conv_s %.2e | maxes k1 %.1e Lam %.1e C_inf %.1e g_N %.1e c_N %.1e  (%.0f s)'
                      % (TAG, ust, N, 'cross' if cross else 'FLOOR', mu, gb['Mw_half'], gb['Mw_full'], L, d['logG'], d['logF2G'], d['logMw'], d['logf'], d['logrho'], d['logfrho'],
                         d['bind'], dd['G']['logMw'], dd['G']['logf'], dd['G']['logrho'], dd['G']['bind'], conv_0, conv_s, k1.max(), Lam.max(), Cinf.max(), gN.max(), cn[N].max(), time.time() - t0), flush=True)
        row['levels'][str(N)] = out
    res['%.2f' % ust] = row
    json.dump(res, open('levelN_%s_%s_%s%s%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_'), '' if SCALE == 1 else '_sc%g' % SCALE, '_m1' if MULT1 else ''), 'w'), indent=1, default=float)
