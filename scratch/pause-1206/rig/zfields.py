"""RIG-S1 (computed): |Z|, |D Z|, |D^2 Z| for the seven fields of Gamma and frak z = max_Z (|Z|^2 + 4|D Z|^2)^1/2 at the
nodes of a tensor grid, from the background's jets (sup over the phases of [0, pi/4]^2, NPH^2 samples; exact for T, K12,
K34, whose norms do not depend on the phases).  In place of levelG's DZ1, ZT (grid maxima of G0b, constants) and the
Killing estimate of DZ2.  usage: zfields.py SEED GRID OUT [NPH]   GRID 'g0w' (48 x 37 x 15) or a grid.npz"""
import sys, time, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S, evalapp as EA
import lie5 as L5, lie5c as LC

SEED = int(sys.argv[1]); GRID = sys.argv[2]; OUT = sys.argv[3]; NPH = int(sys.argv[4]) if len(sys.argv) > 4 else 7
APP = {1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED]
if GRID == 'g0w':
    tg, sg, xg = EA.nodes(48), EA.nodes(37), EA.gauss(15)
else:
    G = np.load(GRID); tg, sg, xg = G['tg'], G['sg'], G['xg']
Zc = np.load(APP); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
PHA = np.array(LC.phase_samples(NPH))
RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
N0 = 2
nt, ns, nx = len(tg), len(sg), len(xg)
dZ = np.zeros((7, nt, ns, nx)); ddZ = np.zeros((7, nt, ns, nx)); zfr = np.zeros((nt, ns, nx)); nZ = np.zeros((7, nt, ns, nx))
t0 = time.time()


def sqn(v):
    return np.sum(v.reshape(v.shape[0], -1, v.shape[-1]) ** 2, axis=1)


for it in range(nt):
    F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, tg[[it]], sg, xg, N0)
    B = LC.Background(F, U, X, N0); P = B.P
    cf = B.cfields()
    zcv = {}
    for k, Y in enumerate(cf):
        a = np.zeros((L5.KN(N0), 5, 1, P), complex)
        for r, (Ya, jl) in Y.comp.items():
            a[:, r] = Ya
        Zt = LC.Ten(a, N0, 'u', Y.m); D1 = B.cov(Zt); D2 = B.cov(D1)
        zcv[k] = (B.frame_vals(Zt), B.frame_vals(D1), B.frame_vals(D2))
    zf = np.zeros(P)
    for fi, nm in enumerate(RL):
        if nm in ('K12', 'K34'):
            a = np.zeros((L5.KN(N0), 5, 1, P)); a[0, 3 if nm == 'K12' else 4] = 1.0
            Zt = LC.Ten(a, N0, 'u', (0, 0)); D1 = B.cov(Zt); D2 = B.cov(D1)
            vals = [np.real(B.frame_vals(T_))[None] for T_ in (Zt, D1, D2)]
        else:
            vals = []
            for j in range(3):
                acc = {}
                for (c, zz, w, m) in LC.RealWords.expand((), nm):
                    acc[m] = acc[m] + c * zcv[zz][j] if m in acc else c * zcv[zz][j]
                ms = list(acc.keys()); Vv = np.stack([acc[m] for m in ms])
                th = PHA[:, :1] * np.array([m[0] for m in ms])[None] + PHA[:, 1:] * np.array([m[1] for m in ms])[None]
                sh = Vv.shape; Vr = Vv.reshape(sh[0], -1)
                vals.append((np.cos(th) @ Vr.real - np.sin(th) @ Vr.imag).reshape((len(PHA),) + sh[1:]))
        n0, n1, n2 = [sqn(v) for v in vals]
        nZ[fi, it] = np.sqrt(n0.max(axis=0)).reshape(ns, nx); dZ[fi, it] = np.sqrt(n1.max(axis=0)).reshape(ns, nx)
        ddZ[fi, it] = np.sqrt(n2.max(axis=0)).reshape(ns, nx)
        zf = np.maximum(zf, np.sqrt((n0 + 4 * n1).max(axis=0)))
    zfr[it] = zf.reshape(ns, nx)
    if it % 8 == 0:
        print('[s%d] t-node %d/%d %.0f s' % (SEED, it, nt, time.time() - t0), flush=True)
np.savez_compressed(OUT, dZ=dZ.reshape(7, -1), ddZ=ddZ.reshape(7, -1), zfr=zfr.ravel(), nZ=nZ.reshape(7, -1), tg=tg, sg=sg, xg=xg, NPH=NPH)
print('[s%d] zfields: max |D Z| per field %s; max |D^2 Z| %s; max frak z %.4f; %.0f s' % (SEED, np.round(dZ.reshape(7, -1).max(1), 4),
      np.round(ddZ.reshape(7, -1).max(1), 4), zfr.max(), time.time() - t0), flush=True)
