"""RIG-LIE diagnostic: lie5c's background jets (approx_from_cheb, float) against the engine's thin-ball jets (cells.cell_jets)
at the same points: where does a 1e-8 difference enter?"""
import sys, os, numpy as np
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(S, '..', 'rig')); sys.path.insert(0, os.path.join(S, '..', 'g0'))
os.chdir(os.path.join(S, '..', 'rig'))
import sources as S0
sys.path.insert(0, S)
import cells as CL, che as CH, ball as BL
seed, nd = int(sys.argv[1]), sys.argv[2]
N = 5
G = np.load('%s/grid.npz' % nd); tg, sg, xg = G['tg'], G['sg'], G['xg']
it = int(sys.argv[3]) if len(sys.argv) > 3 else len(tg) // 2
tg = tg[[it]]; sg = sg[[len(sg) // 2]]
Zc = np.load(CL.APP[seed]); Cd = {k: Zc[k] for k in Zc.files}
F, Uf, Vf, Xf = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, N)
print('t', tg, 's', sg)
print('ref F keys', list(F.keys()) if isinstance(F, dict) else type(F))
Fj, (Ug, Vg, Xg) = CL.cell_jets(CL.Background(seed), [(t, t) for t in tg], [(s, s) for s in sg], [(x, x) for x in xg], N, point=True)
print('eng F keys', list(Fj.keys()))
for k in Fj:
    if k not in F: print('missing in ref', k); continue
    a = np.asarray(F[k].c if hasattr(F[k], 'c') else F[k]).reshape(Fj[k].c.shape[0], -1)
    b = Fj[k].c.mid.reshape(Fj[k].c.shape[0], -1); w = (Fj[k].c.upper() - Fj[k].c.lower()).reshape(b.shape)
    sc = np.maximum(np.abs(a).max(axis=1, keepdims=True), 1e-300)
    d = np.abs(a - b) / sc
    print('%-6s maxdiff/scale by jet index (first 12): %s' % (k, ' '.join('%.1e' % v for v in d.max(axis=1)[:12])))
    print('       ballwidth/scale                  : %s' % ' '.join('%.1e' % v for v in (w / sc).max(axis=1)[:12]))
print('U diff', np.abs(np.asarray(Uf).ravel() - Ug.mid.ravel()).max(), 'X diff', np.abs(np.asarray(Xf).ravel() - Xg.mid.ravel()).max())
