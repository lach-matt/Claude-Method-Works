"""G0k: P-GRD8 (absorption with x = s_1^v sup k_3) on the G0j head. G0j: P-GRD7 (C_1^x) on the G0i head. G0i: P-GRD6 (rho coefficient times 8 s_1^v) on the G0h head. G0h: P-GRD5 (fifth sharpening, levels 4 and 6) on the G0g head. G0g: P-GRD4 (fourth sharpening, level 4) on the G0f head. G0f: P-GRD3 (third sharpening) on top of G0e/G0d heads. G0d: the sharpened closing of thm:tl5-hfg / thm:tl5-hf4g (proofs/P-GRD.md) at level N; derived from G0c levelN.py. Original doc: the closing of thm:tl5-hf (proofs/P-HF.md) at level N, evaluated in floating point on G0/G0b's provisional
approximants (computed), with the couplings bounded from G0b's careful per-letter data and the growth model of
growthmodel.py (estimates, labelled in the report).  usage: levelN.py SEED NLIST USTARS MUS [scale]"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c'); sys.path.insert(0, '../g0d'); sys.path.insert(0, '../g0e'); sys.path.insert(0, '../g0f'); sys.path.insert(0, '../g0g'); sys.path.insert(0, '../g0h'); sys.path.insert(0, '../g0i'); sys.path.insert(0, '../g0j'); sys.path.insert(0, '../g0k')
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
KAP = float(os.environ.get('G0H_KAP', '0.01'))   # kappa = kappa' (tilt); fixed by def:tl5-wg-domains; priced only as a formula-level estimate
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
    FACE_LAST = [None]                                                       # G0t: the (t1, t2) chosen per face by the last faceopt
    def faceopt(k, LG, ftype, extra=()):
        """per face Sigma_1(a, b): (alpha, beta, rho = 1) minimising max_x w0(p)^k * sup_face v0^k g; returns per-point
        log w0^k, per-face log sup v0^k g (and for each extra weight), the log face condition number and edge flags"""
        nu, nv, nx = sh
        lW = np.zeros(sh); lF = np.zeros((nu, nv)); lFx = [np.zeros((nu, nv)) for _ in extra]; lkf = np.zeros((nu, nv)); edge = 0; TSEL = np.zeros((nu, nv, 2))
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
                j = int(np.argmin(lwb + lfb)); TSEL[a, b, 0] = t1[j]; TSEL[a, b, 1] = t2[j]
                if abs(GT1[ib[b]]) >= 5.99 or abs(GT2[ib[b]]) >= 5.99:
                    edge += 1
                lW[a, b] = -(k / 2) * lmn2[j, b, :]
                lF[a, b] = lfb[j]
                for e_, LGx in enumerate(extra):
                    lFx[e_][a, b] = (((k / 2) * lmx2[j, :b + 1, :] + LGx[a][:b + 1]).max() if ftype == 'past'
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
        out['m_nodes'] = np.zeros(sh); out['v6R3'] = np.zeros(sh)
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
            out['mt'][a] = np.exp((-3 * lmn + np.log(R15[a])).max()); out['m_nodes'][a] = np.exp(-3 * lmn + np.log(R15[a])); out['v6R3'][a] = np.exp(3 * lmx + np.log(R3[a]))
            out['t3'][a] = np.exp((3 * lmx + np.log(R3[a] * mx3[a])).max()); out['t2'][a] = np.exp((2 * lmx + np.log(R3[a] * mx2[a])).max())
            out['v6'][a] = np.exp(3 * lmx.max()); out['v4'][a] = np.exp(2 * lmx.max()); out['kf'][a] = np.exp(0.5 * (lmx.max() - lmn.min()))
            out['t30'][a] = np.exp((3 * lmx + np.log(R3[a] * A30[a])).max()); out['t31'][a] = np.exp((3 * lmx + np.log(R3[a] * A31[a])).max())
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
    # ===== P-GRD20 spot check (writer): tip-leaf vs face, and the conversion factors (computed) =====
    import json as _j
    OUT = {}
    L10 = 1 / np.log(10)
    def faceopt_tip(k, LG):
        nu, nv, nx = sh
        lW = np.zeros(sh); lF = np.zeros((nu, nv))
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            lmx, lmn = mvals(c1 + GT1, c2 + GT2, a)
            for b in range(nv):
                lwb = -(k / 2) * lmn[:, b, :].min(axis=1)
                lfb = ((k / 2) * lmx[:, b, :] + LG[a][b][None]).max(axis=1)
                i = int(np.argmin(lwb + lfb))
                t1 = c1 + GT1[i] + GF1; t2 = c2 + GT2[i] + GF2
                lmx2, lmn2 = mvals(t1, t2, a)
                lwb2 = -(k / 2) * lmn2[:, b, :].min(axis=1)
                lfb2 = ((k / 2) * lmx2[:, b, :] + LG[a][b][None]).max(axis=1)
                j = int(np.argmin(lwb2 + lfb2))
                lW[a, b] = -(k / 2) * lmn2[j, b, :]; lF[a, b] = lfb2[j]
        return lW, lF
    def cmp(name, k, LG):
        lWp, lFp, _, _, _ = faceopt(k, LG, 'past')
        lWt, lFt = faceopt_tip(k, LG)
        Cp = 0.5 * (lWp.reshape(sh) + lFp[:, :, None]); Ct = 0.5 * (lWt + lFt[:, :, None])
        d = (Cp - Ct) * L10                                  # log10 fall of the constant (not squared), >= 0 up to grid
        # the fall of the supremum over the points of the constant
        dsup = (Cp.max() - Ct.max()) * L10
        OUT[name] = dict(q=[float(np.quantile(d, q_)) for q_ in (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)], dsup=float(dsup))
        print('[p20] %s fall tip vs face (log10 of the constant): q0/5/25/50/75/95/100 %s; sup %.4f' % (name, ['%.4f' % x_ for x_ in OUT[name]['q']], dsup), flush=True)
    cmp('pure6', 6, np.zeros(sh)); cmp('pure4', 4, np.zeros(sh))
    cmp('CS', 4, gS)
    # the conversion into the bulk densities (lem:tl5-hfv-conv) and its parts
    A_ = 1 / zlb + 1 / c; f2 = 2 * O * np.sqrt(1 + A_)
    case = c / zlb ** 2 + 1 / zlb <= 2
    fo_old = np.where(case, np.sqrt(2) * O * np.sqrt(A_ * (1 + c * A_)), f2); fi_old = np.where(case, np.sqrt(2) * O * np.sqrt(1 / A_ + c), f2)
    def pair(th):
        Ao = np.maximum(1 / c, th / zlb); Ai = np.maximum(1.0, (1 - th) / zl); s_ = np.sqrt(1 / Ao + c / Ai)
        return np.sqrt(2) * O * Ao * s_, np.sqrt(2) * O * Ai * s_
    qs = (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)
    Q = lambda a_: [float(np.quantile(a_, q_)) for q_ in qs]
    OUT['z'] = Q(zl); OUT['zb'] = Q(zlb); OUT['c'] = Q(c); OUT['case_frac'] = float(case.mean())
    for th in (1.0, 0.5, 0.0):
        fo, fi = pair(th)
        OUT['th%.1f' % th] = dict(fo=Q(L10 * np.log(fo / fo_old)), fi=Q(L10 * np.log(fi / fi_old)))
    # best theta per point on a grid, for f^o with f^i <= fi_old, and the product
    ths = np.linspace(0, 1, 41); best_o = np.full(zl.shape, np.inf); best_oi = np.full(zl.shape, np.inf)
    for th in ths:
        fo, fi = pair(th)
        ok = fi <= fi_old * (1 + 1e-12)
        best_o = np.minimum(best_o, np.where(ok, fo / fo_old, np.inf))
        best_oi = np.minimum(best_oi, np.maximum(fo / fo_old, fi / fi_old))
    best_o = np.minimum(best_o, 1.0); best_oi = np.minimum(best_oi, 1.0)
    OUT['best_o_fi_le_old'] = Q(L10 * np.log(best_o)); OUT['best_max_both'] = Q(L10 * np.log(best_oi))
    print('[p20] conv', _j.dumps(OUT), flush=True)
    _j.dump(OUT, open('p20_s%d_%s.json' % (SEED, '%.2f' % ust), 'w'))
    break
