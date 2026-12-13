"""RIG-S1 (computed): the exact graded quantities of def:tl5-hfg-graded and the couplings' growth inputs, words in Gamma,
on the nodes of a tensor grid, with the complex single-mode letters of lie5c (no growth model, no rotation proxy).

Per point (Z over T, K13, K14, K23, K24; B over the real words in Gamma; sup over the phases of [0, pi/4]^2, NPH^2 samples):
  nP[s, z]   max_{|B|=s} |L^B pi^Z|                         s <= SP   (exact sup)
  nProt[s,z] the same over the words of mixing letters only  (the domain of the program's rotation proxy)
  XgE[s], XgErot[s]  max_B (sum_{Z mixing} |L^B pi^Z|^2)^1/2 (the program's grouping of the mixing fields)
  Qd[s]      (sum_{|B|=s} sum_Z |L^B pi^Z|^2)^1/2           (the program's Lam_s, quadrature over the words)
  nG1/nG2/nG3[s, z]  max_B |L^B Gamma'[pi^Z]|, |L^B D Gamma'[pi^Z]|, |D L^B Gamma'[pi^Z]|, exact for s <= SX
  bP/bG1/bG2/bG3[s]  upper bounds sum_terms |c| |L^w pi^Zc| over the complex expansion (valid at every phase), s <= 3
  LR[k], bLR[k]  max_{|B|=k} |L^B Rhat| (exact for k <= KX) and its bound (k <= 4)
  dZ[f], ddZ[f], zfr  |D Z|, |D^2 Z|, and max_Z (|Z|^2 + 4|D Z|^2)^1/2 (f over T, K12, K34, K13, K14, K23, K24)
  piT, piE, dpi  as G0b (pi_E, dpi_E the quadratures over the mixing fields, max over the phases (0,0), (pi/4,pi/4))
usage: lamexc.py SEED GRID CHUNK0 CHUNK1 [SP SX KX NPH]; GRID 'coarse' or an .npz with tg, sg, xg; env LAMEX_BS (s-block),
LAMEX_OUT (directory).  A chunk is one t-node x BS s-nodes x all x-nodes; written as OUT/<tag>_<grid>_c<chunk>.npz."""
import sys, os, time, itertools, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S
import lie5 as L5, lie5c as LC

SEED = int(sys.argv[1]); GRID = sys.argv[2]; C0, C1 = int(sys.argv[3]), int(sys.argv[4])
SP = int(sys.argv[5]) if len(sys.argv) > 5 else 3
SX = int(sys.argv[6]) if len(sys.argv) > 6 else 2
KX = int(sys.argv[7]) if len(sys.argv) > 7 else 3
NPH = int(sys.argv[8]) if len(sys.argv) > 8 else 4
BS = int(os.environ.get('LAMEX_BS', '4'))
OUT = os.environ.get('LAMEX_OUT', 'lamexc')
N0 = 6
TAG = 's%d' % SEED
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
GZ = np.load('../g0c/growth_%s.npz' % TAG) if GRID == 'coarse' else np.load(GRID)
tg, sg, xg = GZ['tg'], GZ['sg'], GZ['xg']
gname = 'coarse' if GRID == 'coarse' else os.path.splitext(os.path.basename(GRID))[0]
os.makedirs(OUT, exist_ok=True)
nsb = (len(sg) + BS - 1) // BS
chunks = [(it, jb) for it in range(len(tg)) for jb in range(nsb)]
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
ZR = ['T', 'K13', 'K14', 'K23', 'K24']
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
PHS = LC.phase_samples(NPH)
PHA = np.array(PHS)


def phase_eval(acc):
    """dict mode -> (comps..., P) complex -> real values at the phase samples (Nph, comps..., P)"""
    ms = list(acc.keys())
    V = np.stack([acc[m] for m in ms])                                      # (Nm, ..., P)
    th = PHA[:, :1] * np.array([m[0] for m in ms])[None] + PHA[:, 1:] * np.array([m[1] for m in ms])[None]
    sh = V.shape; Vr = V.reshape(sh[0], -1)
    if not np.iscomplexobj(Vr):
        return (np.cos(th) @ Vr).reshape((len(PHA),) + sh[1:])
    return (np.cos(th) @ np.ascontiguousarray(Vr.real) - np.sin(th) @ np.ascontiguousarray(Vr.imag)).reshape((len(PHA),) + sh[1:])


def sq_norm(vals):
    return np.sum(vals.reshape(vals.shape[0], -1, vals.shape[-1]) ** 2, axis=1)     # (Nph, P)


class HB:
    """the bound sum_terms |c| |complex word| as one product per real word"""
    def __init__(self, h):
        self.keys = {k: i for i, k in enumerate(h)}; self.H = np.stack([h[k] for k in h])
    def __call__(self, terms):
        idx = [self.keys[(zz, w)] for (c, zz, w, m) in terms if (zz, w) in self.keys]
        if not idx:
            return np.zeros(self.H.shape[1])
        cf = np.array([abs(c) for (c, zz, w, m) in terms if (zz, w) in self.keys])
        return cf @ self.H[idx]


def run_chunk(ci):
    it, jb = chunks[ci]
    out_fn = '%s/%s_%s_c%04d.npz' % (OUT, TAG, gname, ci)
    if os.path.exists(out_fn):
        return
    t0 = time.time()
    js = np.arange(jb * BS, min(len(sg), (jb + 1) * BS))
    F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, tg[[it]], sg[js], xg, N0)
    B = LC.Background(F, U, X, N0)
    P = B.P
    cf = B.cfields()
    GC = B.ten(B.G)
    pis = [LC.lie(Y, GC) for Y in cf]                                        # pi^{Zc}, z = 0..4
    G1 = [B.gprime(p) for p in pis]; G2 = [B.cov(g) for g in G1]
    cvP, cvG1, cvG2, cvG3 = {}, {}, {}, {}
    hP, hG1, hG2, hG3 = {}, {}, {}, {}
    def hn(v):
        return np.sqrt(np.sum(np.abs(v.reshape(-1, v.shape[-1])) ** 2, axis=0))
    def walk(z, w, A, a1, a2, d):
        v = B.frame_vals(A); cvP[(z, w)] = v; hP[(z, w)] = hn(v)
        if d <= 3:
            for cv_, h_, T_ in ((cvG1, hG1, a1), (cvG2, hG2, a2), (cvG3, hG3, B.cov(a1))):
                v = B.frame_vals(T_); cv_[(z, w)] = v; h_[(z, w)] = hn(v)
        if d == SP:
            return
        for k, Y in enumerate(cf):
            nA = LC.lie(Y, A)
            if d + 1 <= 3:
                walk(z, (k,) + w, nA, LC.lie(Y, a1), LC.lie(Y, a2), d + 1)
            else:
                walk(z, (k,) + w, nA, None, None, d + 1)
    for z in range(5):
        walk(z, (), pis[z], G1[z], G2[z], 0)
    t1 = time.time()
    RWP = LC.RealWords(cvP, PHS); hbP = HB(hP)
    res = {}
    nP = np.zeros((SP + 1, 5, P)); nProt = np.zeros((SP + 1, 5, P)); XgE = np.zeros((SP + 1, P)); XgErot = np.zeros((SP + 1, P))
    Qd2 = np.zeros((SP + 1, NPH * NPH, P)); bP = np.zeros((SP + 1, P))
    for s in range(SP + 1):
        for word in itertools.product(RL, repeat=s):
            rot = all(L_ in ('K13', 'K14', 'K23', 'K24') for L_ in word)
            e2 = np.zeros((len(PHS), P))
            for zi, z in enumerate(ZR):
                terms = LC.RealWords.expand(word, z)
                bnd = hbP(terms) if terms else 0 * bP[0]
                bP[s] = np.maximum(bP[s], bnd)
                acc = RWP.value_modes(word, z)
                if not acc:
                    continue
                n2 = sq_norm(phase_eval(acc))
                mx = np.sqrt(n2.max(axis=0))
                nP[s, zi] = np.maximum(nP[s, zi], mx)
                if rot:
                    nProt[s, zi] = np.maximum(nProt[s, zi], mx)
                Qd2[s] += n2
                if zi > 0:
                    e2 += n2
            ge = np.sqrt(e2.max(axis=0))
            XgE[s] = np.maximum(XgE[s], ge)
            if rot:
                XgErot[s] = np.maximum(XgErot[s], ge)
    Qd = np.sqrt(Qd2)
    t2 = time.time()
    nG = np.zeros((3, 4, 5, P)); bG = np.zeros((3, 4, P))
    for fi, (cv_, h_) in enumerate(((cvG1, hG1), (cvG2, hG2), (cvG3, hG3))):
        RW = LC.RealWords(cv_, PHS); hb_ = HB(h_)
        for s in range(4):
            for word in itertools.product(RL, repeat=s):
                for zi, z in enumerate(ZR):
                    terms = LC.RealWords.expand(word, z)
                    if terms:
                        bG[fi, s] = np.maximum(bG[fi, s], hb_(terms))
                    if s <= SX:
                        acc = RW.value_modes(word, z)
                        if acc:
                            nG[fi, s, zi] = np.maximum(nG[fi, s, zi], np.sqrt(sq_norm(phase_eval(acc)).max(axis=0)))
    t3 = time.time()
    # curvature words (Rhat of mode 0, stored as z = 0)
    cvR, hR = {}, {}
    def walkR(w, A, d):
        v = B.frame_vals(A); cvR[(0, w)] = v; hR[(0, w)] = hn(v)
        if d == 4:
            return
        for k, Y in enumerate(cf):
            walkR((k,) + w, LC.lie(Y, A), d + 1)
    walkR((), B.riemann_c(), 0)
    RWR = LC.RealWords(cvR, PHS); hbR = HB(hR)
    LR = np.zeros((5, P)); bLR = np.zeros((5, P))
    for k in range(5):
        for word in itertools.product(RL, repeat=k):
            terms = LC.RealWords.expand(word, 'T')
            if not terms:
                continue
            bLR[k] = np.maximum(bLR[k], hbR(terms))
            if k <= KX:
                acc = RWR.value_modes(word, 'T')
                if acc:
                    LR[k] = np.maximum(LR[k], np.sqrt(sq_norm(phase_eval(acc)).max(axis=0)))
    t4 = time.time()
    # the fields: |Z|, |D Z|, |D^2 Z|
    dZ = np.zeros((7, P)); ddZ = np.zeros((7, P)); zfr = np.zeros(P)
    def ften(Y):
        a = np.zeros((L5.KN(N0), 5, 1, P), complex)
        for r, (Ya, jl) in Y.comp.items():
            a[:, r] = Ya
        return LC.Ten(a, N0, 'u', Y.m)
    zcv = {}
    for k, Y in enumerate(cf):
        Zt = ften(Y); D1 = B.cov(Zt); D2 = B.cov(D1)
        zcv[k] = (B.frame_vals(Zt), B.frame_vals(D1), B.frame_vals(D2))
    for fi, nm in enumerate(RL):
        if nm in ('K12', 'K34'):
            a = np.zeros((L5.KN(N0), 5, 1, P)); a[0, 3 if nm == 'K12' else 4] = 1.0
            Zt = LC.Ten(a, N0, 'u', (0, 0)); D1 = B.cov(Zt); D2 = B.cov(D1)
            vals = [B.frame_vals(T_)[None] for T_ in (Zt, D1, D2)]
            vals = [np.real(v) for v in vals]
        else:
            parts = []
            for j in range(3):
                acc = {}
                for (c, zz, w, m) in LC.RealWords.expand((), nm):
                    acc[m] = acc[m] + c * zcv[zz][j] if m in acc else c * zcv[zz][j]
                parts.append(phase_eval(acc))
            vals = parts
        n0, n1, n2 = [sq_norm(v) for v in vals]
        dZ[fi] = np.sqrt(n1.max(axis=0)); ddZ[fi] = np.sqrt(n2.max(axis=0))
        zfr = np.maximum(zfr, np.sqrt((n0 + 4 * n1).max(axis=0)))
    # G0b's pi_T, pi_E, dpi at the phases (0,0), (pi/4,pi/4)
    Dp = [B.cov(p) for p in pis]
    PH2 = np.array([(0.0, 0.0), (np.pi / 4, np.pi / 4)])
    def ev2(cvd, zr):
        acc = {}
        for (c, zz, w, m) in LC.RealWords.expand((), zr):
            acc[m] = acc[m] + c * cvd[zz] if m in acc else c * cvd[zz]
        ms = list(acc.keys()); Vv = np.stack([acc[m] for m in ms])
        E = np.exp(1j * (PH2[:, :1] * np.array([m[0] for m in ms])[None] + PH2[:, 1:] * np.array([m[1] for m in ms])[None]))
        return sq_norm(np.tensordot(E, Vv, axes=(1, 0)).real)
    cp = {z: B.frame_vals(pis[z]) for z in range(5)}; cd = {z: B.frame_vals(Dp[z]) for z in range(5)}
    piT = np.sqrt(sq_norm(np.real(cp[0])[None])[0]); dpiT = np.sqrt(sq_norm(np.real(cd[0])[None])[0])
    piE = np.sqrt(sum(ev2(cp, z) for z in ZR[1:]).max(axis=0)); dpiE = np.sqrt(sum(ev2(cd, z) for z in ZR[1:]).max(axis=0))
    np.savez_compressed(out_fn, it=it, js=js, U=U.ravel(), V=V.ravel(), X=X.ravel(), nX=B.nX, nP=nP, nProt=nProt, XgE=XgE,
                        XgErot=XgErot, Qd=Qd, bP=bP, nG=nG, bG=bG, LR=LR, bLR=bLR, dZ=dZ, ddZ=ddZ, zfr=zfr, piT=piT, piE=piE,
                        dpiT=dpiT, dpiE=dpiE, SP=SP, SX=SX, KX=KX, NPH=NPH,
                        t=np.array([t1 - t0, t2 - t1, t3 - t2, t4 - t3, time.time() - t4]))
    print('[%s] chunk %d (t %d, s %d..%d): P %d; complex words %.0f s, real pi words %.0f s, Gamma words %.0f s, R words %.0f s, '
          'fields %.0f s' % (TAG, ci, it, js[0], js[-1], P, t1 - t0, t2 - t1, t3 - t2, t4 - t3, time.time() - t4), flush=True)


for ci in range(C0, min(C1, len(chunks))):
    run_chunk(ci)
