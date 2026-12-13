"""RIG-S1 (computed): the exact graded quantities of def:tl5-hfg-graded at the nodes of a tensor grid, words in Gamma, sup
over the phases (the S^3 fibre), no growth model and no rotation proxy.  Per point, for Z in (T, K13, K14, K23, K24):
  nP[s, z]  = max_{|B| = s} |L^B pi^Z|                 s = 0..SP
  nG1[s, z] = max_{|B| = s} |L^B Gamma'[pi^Z]|          s = 0..3
  nG2[s, z] = max_{|B| = s} |L^B D Gamma'[pi^Z]|        s = 0..3
  nG3[s, z] = max_{|B| = s} |D L^B Gamma'[pi^Z]|        s = 0..3
  Qd[s]     = (sum_{|B| = s} sum_Z |L^B pi^Z|^2)^(1/2)  (phase-invariant; the model's Lam_s)
  XgE[s]    = max_{|B| = s} (sum_{Z mixing} |L^B pi^Z|^2)^(1/2)   (the model's grouping of the four mixing fields)
  nProt[s, z], XgErot[s]: the same over the words of mixing letters only (the program's rotation proxy's domain)
  LR[k]     = max_{|B| = k} |L^B R|  (R the (1,3) curvature tensor), k = 0..KR
  dZ[f], ddZ[f] = |D Z|, |D^2 Z| for the seven fields (sup over phases); dpi, dpiE (as G0b's dpi at phases (0,0), (pi/4,pi/4))
usage: lamex.py SEED GRID CHUNK0 CHUNK1 [SP KR REF]   GRID: 'coarse' (the growth file's 24 x 19 x 9 nodes) or a .npz with
tg, sg, xg; a chunk is one t-node and a block of BS s-nodes; output lamex/<tag>_<grid>_c<chunk>.npz (skipped if present)"""
import sys, os, time, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S
from jets import Jet
import lie5 as L

SEED = int(sys.argv[1]); GRID = sys.argv[2]; C0, C1 = int(sys.argv[3]), int(sys.argv[4])
SP = int(sys.argv[5]) if len(sys.argv) > 5 else 4
KR = int(sys.argv[6]) if len(sys.argv) > 6 else 4
REF = int(sys.argv[7]) if len(sys.argv) > 7 else 2
BS = int(os.environ.get('LAMEX_BS', '4'))
N0 = 6
TAG = 's%d' % SEED
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
if GRID == 'coarse':
    GZ = np.load('../g0c/growth_%s.npz' % TAG); tg, sg, xg = GZ['tg'], GZ['sg'], GZ['xg']
else:
    GZ = np.load(GRID); tg, sg, xg = GZ['tg'], GZ['sg'], GZ['xg']
gname = 'coarse' if GRID == 'coarse' else os.path.splitext(os.path.basename(GRID))[0]
OUT = os.environ.get('LAMEX_OUT', 'lamex'); os.makedirs(OUT, exist_ok=True)
nsb = (len(sg) + BS - 1) // BS
chunks = [(it, jb) for it in range(len(tg)) for jb in range(nsb)]
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
ZN = ['T', 'K13', 'K14', 'K23', 'K24']

def run_chunk(ci):
    it, jb = chunks[ci]
    out_fn = '%s/%s_%s_c%04d.npz' % (OUT, TAG, gname, ci)
    if os.path.exists(out_fn):
        return
    t0 = time.time()
    js = np.arange(jb * BS, min(len(sg), (jb + 1) * BS))
    F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, tg[[it]], sg[js], xg, N0)
    B = L.Background(F, U, X, N0)
    P = B.P
    fl = B.fields(); FT = fl[0]; FM = fl[3:]
    pis = [L.lie(FT, B.G)] + [L.lie(Fm, B.G) for Fm in FM]
    G1 = [B.gprime(p) for p in pis]
    G2 = [B.cov(g) for g in G1]
    nP = np.zeros((SP + 1, 5, P)); nG1 = np.zeros((4, 5, P)); nG2 = np.zeros((4, 5, P)); nG3 = np.zeros((4, 5, P))
    Qd2 = np.zeros((SP + 1, P)); XgE = np.zeros((SP + 1, P)); nProt = np.zeros((SP + 1, 5, P)); XgErot = np.zeros((SP + 1, P))
    cnt = [0]
    def nrm(T_):
        return np.zeros((1, P)) if T_ is None else B.norm(T_, REF)
    def walk(s, rot, tp, tg1, tg2):
        cnt[0] += 1
        n2 = [nrm(t) ** 2 for t in tp]
        for z in range(5):
            m = np.sqrt(n2[z].max(axis=0))
            nP[s, z] = np.maximum(nP[s, z], m)
            if rot:
                nProt[s, z] = np.maximum(nProt[s, z], m)
        q2 = sum(n2[z] for z in range(5))
        Qd2[s] += q2.mean(axis=0)
        e2 = np.sqrt((n2[1] + n2[2] + n2[3] + n2[4]).max(axis=0))
        XgE[s] = np.maximum(XgE[s], e2)
        if rot:
            XgErot[s] = np.maximum(XgErot[s], e2)
        if s <= 3:
            for z in range(5):
                if tg1[z] is None:
                    continue
                nG1[s, z] = np.maximum(nG1[s, z], nrm(tg1[z]).max(axis=0))
                nG2[s, z] = np.maximum(nG2[s, z], nrm(tg2[z]).max(axis=0))
                nG3[s, z] = np.maximum(nG3[s, z], nrm(B.cov(tg1[z])).max(axis=0))
        if s == SP:
            return
        for Y in fl:
            np_ = [L.lie(Y, t) for t in tp]
            if all(t is None for t in np_):
                continue
            if s + 1 <= 3:
                ng1 = [L.lie(Y, t) for t in tg1]; ng2 = [L.lie(Y, t) for t in tg2]
            else:
                ng1 = ng2 = [None] * 5
            walk(s + 1, rot and Y.kind == 'M', np_, ng1, ng2)
    walk(0, True, pis, G1, G2)
    t1 = time.time()
    # curvature words
    LR = np.zeros((KR + 1, P)); cntR = [0]
    def walkR(k, T_):
        cntR[0] += 1
        LR[k] = np.maximum(LR[k], nrm(T_).max(axis=0))
        if k == KR:
            return
        for Y in fl:
            T2 = L.lie(Y, T_)
            if T2 is not None:
                walkR(k + 1, T2)
    walkR(0, B.riemann())
    t2 = time.time()
    # |D Z|, |D^2 Z| of the seven fields; |D pi| as G0b's dpi
    dZ = np.zeros((7, P)); ddZ = np.zeros((7, P))
    for f_, Y in enumerate(fl):
        if Y.kind in ('C1', 'C2'):
            a = np.zeros((L.KN(N0), 5, 1, P)); a[0, 3 if Y.kind == 'C1' else 4] = 1.0; par = None
        else:
            Q = L.NQ if Y.par is not None else 1
            a = np.zeros((L.KN(N0), 5, Q, P))
            for r, (Ya, jl) in Y.comp.items():
                a[:, r] = Ya
            par = Y.par
        Zt = L.Ten(a, N0, 'u', par)
        D1 = B.cov(Zt); D2 = B.cov(D1)
        dZ[f_] = B.norm(D1, REF).max(axis=0); ddZ[f_] = B.norm(D2, REF).max(axis=0)
    Dp = [B.cov(p) for p in pis]
    qsel = [0, 6 * 1 + 1]                                                    # phases (0, 0) and (pi/6, pi/6) on the grid
    dpiT = B.norm(Dp[0])[0]
    nE = sum(B.norm(d) ** 2 for d in Dp[1:])
    dpiE_g = np.sqrt(nE.max(axis=0))
    piT = B.norm(pis[0])[0]; piE_g = np.sqrt(sum(B.norm(p) ** 2 for p in pis[1:]).max(axis=0))
    np.savez_compressed(out_fn, it=it, js=js, U=U.ravel(), V=V.ravel(), X=X.ravel(), nP=nP, nG1=nG1, nG2=nG2, nG3=nG3, Qd=np.sqrt(Qd2),
                        XgE=XgE, nProt=nProt, XgErot=XgErot, LR=LR, dZ=dZ, ddZ=ddZ, dpiT=dpiT, dpiE=dpiE_g, piT=piT, piE=piE_g,
                        nX=B.nX, words=cnt[0], wordsR=cntR[0], t_words=t1 - t0, t_R=t2 - t1, t_tot=time.time() - t0)
    print('[%s] chunk %d (t %d, s %s): P %d, %d word nodes %.0f s, %d curvature nodes %.0f s, total %.0f s' %
          (TAG, ci, it, list(js), P, cnt[0], t1 - t0, cntR[0], t2 - t1, time.time() - t0), flush=True)

for ci in range(C0, min(C1, len(chunks))):
    run_chunk(ci)
