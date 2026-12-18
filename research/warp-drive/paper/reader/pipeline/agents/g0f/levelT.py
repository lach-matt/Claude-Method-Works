"""G0f: P-GRD3 (third sharpening) on top of G0e/G0d heads. G0d: the sharpened closing of thm:tl5-hfg / thm:tl5-hf4g (proofs/P-GRD.md) at level N; derived from G0c levelN.py. Original doc: the closing of thm:tl5-hf (proofs/P-HF.md) at level N, evaluated in floating point on G0/G0b's provisional
approximants (computed), with the couplings bounded from G0b's careful per-letter data and the growth model of
growthmodel.py (estimates, labelled in the report).  usage: levelN.py SEED NLIST USTARS MUS [scale]"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c'); sys.path.insert(0, '../g0d'); sys.path.insert(0, '../g0e'); sys.path.insert(0, '../g0f')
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

    # ---------------- G0f: the intrinsic Sobolev choice E of P-GRD3 (lem:tl5-hft-leaf, lem:tl5-hft-face) ----------------
    CE = {2: 0.8942, 3: 3.6375, 4: 15.710}       # C_(E,r)^2, series with tail (ce.py); the file prints the 2j1<3000 sums
    RS_ = lambda f: np.asarray(f).reshape(sh)
    DU2 = RS_(du2); DV2 = RS_(2 * c * O2); RXX = RS_(R ** 2 * np.exp(-2 * (Pp + Qq))); BR2 = RS_(bb ** 2 * e2z * R ** 2 * np.exp(-2 * (Pp + Qq)))
    M11 = RS_(R ** 2 * np.exp(2 * Pp)); M22 = RS_(R ** 2 * np.exp(2 * Qq))
    SEED1 = RS_(np.log(2 * O2 / (c * R ** 2))); SEED2 = RS_(np.log(2 * c * O2 / R ** 2))
    def mvals(t1, t2, a, vsl=slice(None)):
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
    def faceopt(k, LG, ftype, extra=()):
        """per face Sigma_1(a, b): (alpha, beta, rho = 1) minimising max_x w0(p)^k * sup_face v0^k g; returns per-point
        log w0^k, per-face log sup v0^k g (and for each extra weight), the log face condition number and edge flags"""
        nu, nv, nx = sh
        lW = np.zeros(sh); lF = np.zeros((nu, nv)); lFx = [np.zeros((nu, nv)) for _ in extra]; lkf = np.zeros((nu, nv)); edge = 0
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            lmx, lmn = mvals(c1 + GT1, c2 + GT2, a)
            lw = -(k / 2) * lmn.min(axis=2)
            if ftype == 'past':
                lf = np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1)
            else:
                lf = np.broadcast_to(((k / 2) * lmx[:, 0, :] + LG[a][0][None]).max(axis=1)[:, None], lw.shape)
            ib = np.argmin(lw + lf, axis=0)
            for b in range(nv):
                t1 = c1 + GT1[ib[b]] + GF1; t2 = c2 + GT2[ib[b]] + GF2
                vs = slice(0, b + 1) if ftype == 'past' else slice(None)
                lmx2, lmn2 = mvals(t1, t2, a)
                lwb = -(k / 2) * lmn2[:, b, :].min(axis=1)
                if ftype == 'past':
                    lfb = ((k / 2) * lmx2[:, :b + 1, :] + LG[a][None, :b + 1]).max(axis=(1, 2))
                else:
                    lfb = ((k / 2) * lmx2[:, 0, :] + LG[a][0][None]).max(axis=1)
                j = int(np.argmin(lwb + lfb))
                if abs(GT1[ib[b]]) >= 5.99 or abs(GT2[ib[b]]) >= 5.99:
                    edge += 1
                lW[a, b] = -(k / 2) * lmn2[j, b, :]
                lF[a, b] = lfb[j]
                for e_, LGx in enumerate(extra):
                    lFx[e_][a, b] = (((k / 2) * lmx2[j, :b + 1, :] + LGx[a][:b + 1]).max() if ftype == 'past'
                                     else ((k / 2) * lmx2[j, 0, :] + LGx[a][0]).max())
                fs = slice(0, b + 1)
                lkf[a, b] = 0.5 * (lmx2[j, fs, :].max() - lmn2[j, fs, :].min())
        return lW.ravel(), lF, lFx, lkf, edge
    def face4opt():
        """level 4, face Sigma_1(t, v*): minimise [w0^6 R^1.5]_t [v0^6 R^-3]_t^(1/2) [v0^6 R^-3 max(..)]_t^(1/2), scaled so w0 >= 1"""
        nu, nv, nx = sh
        R3 = RS_(R ** -3); R15 = RS_(R ** 1.5); mx3 = RS_(np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2)); mx2 = RS_(np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2))
        out = {k_: np.zeros(nu) for k_ in ('x3', 'x4', 'mt', 't3', 't2', 'v6', 'v4', 'kf')}
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            def obj(t1, t2):
                lmx, lmn = mvals(t1, t2, a)
                o = ((-3 * lmn + np.log(R15[a])[None]).max(axis=(1, 2)) + 0.5 * (3 * lmx + np.log(R3[a])[None]).max(axis=(1, 2))
                     + 0.5 * (3 * lmx + np.log(R3[a] * mx3[a])[None]).max(axis=(1, 2)))
                return o, lmx, lmn
            o, _, _ = obj(c1 + GT1, c2 + GT2); i = int(np.argmin(o))
            o2, lmx, lmn = obj(c1 + GT1[i] + GF1, c2 + GT2[i] + GF2); j = int(np.argmin(o2))
            lmx, lmn = lmx[j], lmn[j]
            sc = lmn.max(); lmx = lmx - sc; lmn = lmn - sc                       # w0 >= 1 on the face
            out['x3'][a] = np.exp((3 * lmx + np.log(R3[a])).max()); out['x4'][a] = np.exp((4 * lmx + np.log(R3[a])).max())
            out['mt'][a] = np.exp((-3 * lmn + np.log(R15[a])).max())
            out['t3'][a] = np.exp((3 * lmx + np.log(R3[a] * mx3[a])).max()); out['t2'][a] = np.exp((2 * lmx + np.log(R3[a] * mx2[a])).max())
            out['v6'][a] = np.exp(3 * lmx.max()); out['v4'][a] = np.exp(2 * lmx.max()); out['kf'][a] = np.exp(0.5 * (lmx.max() - lmn.min()))
        return out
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
            lmx_, lmn_ = mvals(SEED1[a, b], SEED2[a, b], a)
            lkseed[a, b] = 0.5 * (lmx_[0, b] - lmn_[0, b])
    lkfseed = np.zeros(sh[:2])
    for a in range(sh[0]):
        for b in range(sh[1]):
            lmx_, lmn_ = mvals(np.array([np.median(SEED1[a, b])]), np.array([np.median(SEED2[a, b])]), a)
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

    for N in NLIST:
        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)
        al = COUPL_AL[0]
        Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)
        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
        K0 = (SQ(3) + 8 / 3) * Krec
        Kz = K0 * SQ(7) * (3 * DZ1 + 2 * DZ2)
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
        Mm = lambda m: sum(7 ** j for j in range(m + 2))
        mP = min(1, N - 4)
        f0 = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c); f1 = kap0 + 0.5 * nX * ex['C0']; f2 = 2 * O * np.sqrt(1 + 1 / zlb + 1 / c)
        kB = np.maximum(zfr, 2.0)
        # weighted recovery constants for every mu (needed before the face optimisation of C1)
        K1M, L2M = {}, {}
        for mu in MUS:
            sq = math.sqrt(mu); alphm = []
            for j in range(N):
                cand = [sum(mu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
            K1M[mu] = [1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * alphm[j]) for j in range(N)]
            L2M[mu] = np.maximum(mu * Lk[1], mu ** 1.5 * Lk[2])
        g1f = lambda L2_, k1_: R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2_) ** 2 + 4 * dgam ** 2 * (72 * L2_ ** 2 + 8 * (k1_ + 1) ** 2))
        # ---- merged Sobolev constants (as G0e) ----
        SOB = {}
        C1face = cummax_v(g1f(L2, k1).reshape(sh) * (v2 ** 3).reshape(sh))
        C1g = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * C1face[:, :, None]).ravel()
        C10g = np.sqrt(516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3 * ((v2 ** 3 * (1 + 6 * L2) ** 2).reshape(sh)[:, 0, :].max(axis=1))[:, None, None]).ravel()
        C1r = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * (cummax_v((v2 ** 3 * R ** -3 * 32 * dgam ** 2 * k2 ** 2).reshape(sh)) * facearea)[:, :, None]).ravel()
        C1n_M = {mu: np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * cummax_v((v2 ** 3 * g1f(L2M[mu], K1M[mu][N - 1])).reshape(sh))[:, :, None]).ravel() for mu in MUS}
        C10n_M = {mu: np.sqrt(516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3 * ((v2 ** 3 * (1 + 6 * L2M[mu]) ** 2).reshape(sh)[:, 0, :].max(axis=1))[:, None, None]).ravel() for mu in MUS}
        SOB['M'] = dict(CS=CS, C00=C00, C1g=C1g, C10g=C10g, C1r=C1r, C1n=C1n_M, C10n=C10n_M)
        # ---- intrinsic choice E (lem:tl5-hft-face), face constants optimised per face ----
        t0n = time.time()
        RSr = lambda f: np.asarray(f).reshape(sh)
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS]
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        rep = lambda F2d: np.repeat(F2d[:, :, None], sh[2], axis=2).ravel()
        C1g_E = np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lF_C1)))
        C1n_E = {mu: np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i]))) for i, mu in enumerate(MUS)}
        ex2 = [RSr(2 * np.log(1 + 6 * L2M[mu])) for mu in MUS]
        lW_C10, lF_C10, lFx_C10, _, ed4 = faceopt(6, RSr(2 * np.log(1 + 6 * L2)), 'Sa', ex2)
        C10g_E = np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lF_C10)))
        C10n_E = {mu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lFx_C10[i]))) for i, mu in enumerate(MUS)}
        lW_C1r, lF_C1r, _, _, ed5 = faceopt(6, RSr(np.log(R ** -3 * 32 * dgam ** 2 * k2 ** 2)), 'past')
        C1r_E = np.sqrt(258 * CE[3] * np.exp(lW_C1r + rep(lF_C1r + np.log(np.maximum(facearea, 1e-300)))))
        SOB['E'] = dict(CS=CS_E, C00=C00_E, C1g=C1g_E, C10g=C10g_E, C1r=C1r_E, C1n=C1n_E, C10n=C10n_E)
        print('[%s] u* %.2f N %d: E constants %.0f s (edges %d); log10 max C1g M %.2f E %.2f, CS M %.2f E %.2f, kappa_face(C1) max %.2f med %.2f' % (
            TAG, ust, N, time.time() - t0n, ed3 + ed4 + ed5, np.log10(C1g.max()), np.log10(C1g_E.max()), np.log10(CS.max()), np.log10(CS_E.max()),
            np.exp(lkf_C1.max()), np.exp(np.median(lkf_C1))), flush=True)
        # P-GRD's mu-free C_inf^(N-4) (unweighted), per Sobolev choice
        def cinf_u(Sb, m):
            fct = k1j[m] * SQ(2 * Mm(m))
            return (2 * np.maximum.reduce([2 * Sb['CS'], Sb['C1g'], fct * np.maximum(Sb['CS'], Sb['C1g'])]),
                    2 * np.maximum(Sb['C1r'], fct * Sb['C1r'] + k2),
                    2 * np.maximum.reduce([2 * Sb['C00'], Sb['C10g'], fct * np.maximum(Sb['C00'], Sb['C10g'])]))
        CINFU = {s_: cinf_u(SOB[s_], N - 4) for s_ in SOB}
        # level-4 face quantities, per Sobolev choice
        if N == 4:
            P4 = 1 + 12 * 16 + 144 * 256
            sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
            Om_t = face(2 * O2 * np.sqrt(1 + c / KAP)); kk2t = face(kk2)
            FQ = {'M': dict(px3=P3 * face(v2 ** 3 * R ** -3), px4h=P4 * face(v2 ** 4 * R ** -3) / 2, mt=face(np.maximum(1, np.sqrt(w2)) ** 6 * R ** 1.5),
                            t3=face(v2 ** 3 * R ** -3 * np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2)), t2=face(v2 ** 2 * R ** -3 * np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2)),
                            v6=face(v2 ** 3), v4=face(v2 ** 2)),
                  'E': dict(px3=12 * CE[3] * F4['x3'], px4h=6 * CE[4] * F4['x4'], mt=F4['mt'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])}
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
            k1m = K1M[mu]; k1mu = k1m[N - 1]
            def Cset(Sb):
                C1n = Sb['C1n'][mu]; C10n = Sb['C10n'][mu]; CSx, C00x, C1rx = Sb['CS'], Sb['C00'], Sb['C1r']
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
                return dict(CP=CP, CPr=CPr, CP0=CP0, KK=KK, KKr=KKr, KK0=KK0, C1n=C1n, CSx=CSx, CsW=CsW, CsrW=CsrW, CsW0=CsW0)
            CSET = {s_: Cset(SOB[s_]) for s_ in SOB}
            LSUPW = {s_: (np.log(CSET[s_]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for s_ in SOB}
            if N == 4:
                sq = math.sqrt(mu)
                w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
                w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
                w1t, w2t = face(w1), face(w2_)
                lamt = 2 * (face(k1mu) + 1)
                lw = phi[:, -1] / 2 + np.log(Om_t)
                XY = {}
                for s_, F_ in FQ.items():
                    X1 = np.sqrt(F_['px3'] * (1 + 49 * w1t)); X2 = np.sqrt(F_['px4h']) * (SQ(602) * lamt + np.sqrt(14 * w2t)); X2p = np.sqrt(F_['px4h']) * SQ(602) * sig_t
                    Y1 = np.sqrt(F_['t3']) * (1 + 7 * lamt); Y1p = 7 * np.sqrt(F_['t3']) * sig_t; Y1pp = np.pi * np.sqrt(98 * F_['v6']); Y2 = np.sqrt(F_['t2']); Y2pp = np.pi * np.sqrt(686 * F_['v4'])
                    XY[s_] = dict(X1=X1, X2=X2, X2p=X2p, Y1=Y1, Y1p=Y1p, Y1pp=Y1pp, Y2=Y2, Y2pp=Y2pp, lwt=lw + np.log(F_['mt']))
            for sb in SBLIST:
                B1 = C2.Nat(Lk, LR, sb, 1.0); Bm = C2.Nat(Lk, LR, sb, mu)
                cs1 = [C2.c2(n, B1) + sb * C2.c3(n, B1) for n in range(N + 1)]
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                # option (a): k3 at mu = 1 (s1^nat); option (b): k3^nat(mu) with mu^((|C|-|J|)/2) on Q_CJ
                k3s = 1.6 * np.max(np.array([cs1[j] + sum(bl[j][jj] * (cs1[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                k3m = 1.6 * np.max(np.array([csm[j] + sum(mu ** ((j - jj) / 2) * bl[j][jj] * (csm[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                s1a = min(min(sb, 1 / (2 * k3s.max())) / 2, cstar * KAP / 2, s_th)
                s1b = min(min(sb, 1 / (2 * k3m.max())) / 2, cstar * KAP / 2, s_th)
                gJ = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                cspt = [c2pt(n, Bm) + sb * c3pt(n, Bm) for n in range(N + 1)]
                gJpt = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (cspt[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                gJnw = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                gR = np.sqrt(sum(mu ** j * sum(qq[j][jj] * 7 ** (jj / 2) * (cs1[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                conv_ra = Snorm(0.25 * gR * k2, one2)
                if N == 4:
                    if sb not in Bt_:
                        Btf = C2.Nat([face(L_) for L_ in Lk], [face(L_) for L_ in LR], sb, 1.0)
                        Bt_[sb] = C2.c3(4, Btf)
                    c3t = Bt_[sb]
                    if (sb, mu) not in Bt_:
                        Bt_[(sb, mu)] = C2.c3(4, C2.Nat([face(L_) for L_ in Lk], [face(L_) for L_ in LR], sb, mu))
                    c3tw = Bt_[(sb, mu)]
                VARS = [('M', 'a', ''), ('M', 'b', ''), ('E', 'a', ''), ('E', 'b', ''), ('E', 'a', 'nw'), ('E', 'b', 'nw'), ('E', 'a', 'pt'), ('E', 'b', 'pt')]
                if N == 4:
                    VARS += [('E', 'a', 'c96'), ('E', 'b', 'c96'), ('E', 'a', 'pt+c96'), ('E', 'b', 'pt+c96')]
                if N == 4:
                    VARS += [('E', 'a', 'c3w'), ('E', 'b', 'c3w')]
                if os.environ.get('G0F_VARS') == 'l4hyp':
                    VARS = [v_ for v_ in VARS if v_[0] == 'E' and v_[2] in ('', 'c3w')]
                if os.environ.get('G0F_VARS') == 'proved':
                    VARS = [v_ for v_ in VARS if v_[2] == '' or v_[2] == 'pt']
                for s_, opt, hyp in VARS:
                    cs_ = CSET[s_]
                    gJx = gJnw if 'nw' in hyp else (gJpt if 'pt' in hyp else gJ)
                    ao = f0 * cs_['CP'] + f2 * gJx * cs_['KK']; ai = f1 * cs_['CP'] + f2 * gJx * cs_['KK']
                    lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(ao).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(ai).reshape(sh) + lef).max(axis=(0, 2)), vv))
                    integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
                    Rrho = mu ** -1.5 * integ(f0 * cs_['CPr'] + f2 * gJx * cs_['KKr'], f1 * cs_['CPr'] + f2 * gJx * cs_['KKr'])
                    R0 = mu ** -1.5 * integ(f0 * cs_['CP0'] + f2 * gJx * cs_['KK0'], f1 * cs_['CP0'] + f2 * gJx * cs_['KK0'])
                    lSM = None; rMr = rM0 = eMc = 0.0
                    if N == 4:
                        c3x = c3tw if 'c3w' in hyp else c3t
                        cM1 = (96 if 'c96' in hyp else 480) + 49 * sb * c3x; cM2 = 4 + 49 * sb * c3x
                        Z = XY[s_]
                        lSM = -1.5 * math.log(mu) + logtrap(Z['lwt'] + np.log((cM1 * Z['X1'] * Z['Y1'] + cM2 * Z['X2'] * Z['Y2']) * kk2t), uu)
                        rMr = mu ** -1.5 * math.exp(logtrap(Z['lwt'] + np.log(np.sqrt(kk2t) * (cM1 * Z['X1'] * Z['Y1p'] + cM2 * Z['X2p'] * Z['Y2'])), uu))
                        rM0 = mu ** -1.5 * math.exp(logtrap(Z['lwt'] + np.log(np.sqrt(kk2t) * (cM1 * Z['X1'] * Z['Y1pp'] + cM2 * Z['X2'] * Z['Y2pp'])), uu))
                        eMc = mu ** -1.5 * math.exp(logtrap(Z['lwt'] + np.log(cM2 * Z['X2p'] * Z['Y2pp']), uu))
                    ptd = {}
                    if s_ == 'E' and hyp in ('', 'nw'):
                        lo3 = np.log(ao).reshape(sh) + lef; ip = int(np.argmax(lo3)); L10 = np.log10
                        CSGr = np.broadcast_to(CSG, ao.shape)
                        top = (csm[N] + 1) * (1 if 'nw' in hyp else 7 ** (N / 2))
                        ptd = dict(ephi=float(lo3.ravel()[ip] / np.log(10) - L10(ao[ip])), ao=float(L10(ao[ip])), f0CP=float(L10(f0[ip] * cs_['CP'][ip])),
                                   f2gK=float(L10(f2[ip] * gJx[ip] * cs_['KK'][ip])), gJ=float(L10(gJx[ip])), top=float(L10(top[ip])), cN=float(L10(csm[N][ip])),
                                   KK=float(L10(cs_['KK'][ip])), A=float(L10(2 * cs_['CSx'][ip] * (2 * k1mu[ip] + 2))), B=float(L10(cs_['CP'][ip] * np.broadcast_to(kB, ao.shape)[ip])),
                                   CP=float(L10(cs_['CP'][ip])), CS=float(L10(cs_['CSx'][ip])), C1=float(L10(cs_['C1n'][ip])), k1=float(L10(k1mu[ip])),
                                   k1P=float(L10(k1m[mP][ip])), kB=float(L10(np.broadcast_to(kB, ao.shape)[ip])), f2=float(L10(f2[ip])), CSG=float(L10(CSGr[ip])),
                                   Ob=float(L10((O / np.sqrt(c))[ip])), u=float(uu[np.unravel_index(ip, sh)[0]]), v=float(vv[np.unravel_index(ip, sh)[1]]))
                        if N == 4:
                            Z = XY[s_]; it = int(np.argmax(Z['lwt'] + np.log((cM1 * Z['X1'] * Z['Y1'] + cM2 * Z['X2'] * Z['Y2']) * kk2t)))
                            at = lambda z: z[it] if np.ndim(z) else z
                            ptd['SM'] = dict(u=float(uu[it]), ephi=float(phi[it, -1] / 2 / np.log(10)), Om=float(L10(Om_t[it])), m=float(L10(FQ[s_]['mt'][it])),
                                             cM1=float(L10(at(cM1))), X1=float(L10(Z['X1'][it])), Y1=float(L10(Z['Y1'][it])), X2=float(L10(Z['X2'][it])), Y2=float(L10(Z['Y2'][it])),
                                             lam=float(L10(lamt[it])), k2=float(L10(kk2t[it])), px3=float(L10(FQ[s_]['px3'][it])), t3=float(L10(FQ[s_]['t3'][it])))
                    lStot = lSF if lSM is None else logadd(lSF, lSM)
                    lMw = math.log(8 * SQ(2)) + lStot
                    lclose = math.log(0.1 / (8 * (2 + SQ(2)))) - lStot
                    Csu, Csru, Cs0u = CINFU[s_]
                    if opt == 'a':
                        s1 = s1a; conv_r = conv_ra
                        eta = min(0.5 * s1, (1 / 80) / (R0 + rM0), s1 / (4 * Cs0u.max()))
                        lrho_s = math.log(s1 / (4 * Csru.max()))
                    else:
                        s1 = s1b; conv_r = Snorm(0.25 * mu ** -0.5 * gJx * k2, one2)
                        eta = min(0.5 * s1, (1 / 80) / (R0 + rM0), s1 / (4 * mu ** (-N / 2) * cs_['CsW0'].max()))
                        lrho_s = math.log(s1 / (4 * mu ** (-N / 2) * cs_['CsrW'].max()))
                    leps_s = math.log(s1 / (4 * (2 + SQ(2)))) - LSUPW[s_]
                    leps = min(lclose, leps_s)
                    lf = math.log(0.5) + leps - math.log(conv_s)
                    lh = math.log(0.5) + leps
                    lrho = min(lh - math.log(conv_r + eMc * eta), math.log((1 / 80) / (Rrho + rMr)), lrho_s)
                    LN = math.log(10)
                    out['%s|%s|%s|%g|%g' % (s_, opt, hyp or '-', sb, mu)] = dict(
                        mu=mu, sb=sb, src=src_, L=L, pt=ptd, logMw=lMw / LN, logSF=lSF / LN, logSM=(lSM / LN if lSM is not None else None),
                        logf=lf / LN, logrho=lrho / LN, logeta=math.log10(eta), s1=s1, k3=float((k3s if opt == 'a' else k3m).max()),
                        lclose=lclose / LN, leps_s=leps_s / LN, bind='closing' if lclose <= leps_s else 's_*', gap=(lclose - leps_s) / LN,
                        logf_close=(math.log(0.5) + lclose - math.log(conv_s)) / LN, lsupW=LSUPW[s_] / LN, conv_s=conv_s, conv_r=conv_r,
                        mx=dict(CS=float(cs_['CSx'].max()), C1n=float(cs_['C1n'].max()), CP=float(cs_['CP'].max()), KK=float(cs_['KK'].max()),
                                gJ=float(gJx.max()), CsW=float(cs_['CsW'].max())))
            sel = [(k, v) for k, v in out.items() if k.endswith('|1e-06|%g' % mu) and not k.startswith('G0b') and k.split('|')[2] == '-']
            print('[%s] u* %.2f N %d mu %g (%s): log F2 %.2f | ' % (TAG, ust, N, mu, src_, L) + ' | '.join(
                '%s%s: Mw %.1f f %.1f rho %.1f eta %.1f s1 %.0e [%s %+.1f]' % (k.split('|')[0], k.split('|')[1], v['logMw'], v['logf'], v['logrho'], v['logeta'], v['s1'], v['bind'], v['gap'])
                for k, v in sel) + ' | G0b-type %.1f f %.1f' % (out['G0b|-|-|%g' % mu]['logMw'], out['G0b|-|-|%g' % mu]['logf']), flush=True)
        row[str(N)] = out
    res['%.2f' % ust] = row
    json.dump(res, open('levelT_%s_%s_%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_')), 'w'), indent=1, default=float)
