import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpl, tmk as TK, cells as CL, che as CH
TK.set_order(3)
np.set_printoptions(precision=5, suppress=True, linewidth=150)
g = 2.0 ** -24
c = np.round(np.array([-0.03, -0.27, -0.9]) / g) * g
bx = np.array([[[ci - 2.0 ** -20, ci + 2.0 ** -20] for ci in c]])
bg = CL.Background(1)
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, 'A', 4)
C = CH.Chart(F, Ut, Xt, 4, side='A'); V0 = cpl.P0(C, rho)
Fm, cof, gg, nX2 = cpl.frame(C, V0)

M = lambda T: np.asarray(T.mid)[..., 0]
print('Fm (A, chart a):'); print(M(Fm))
print('g:'); print(M(gg))
print('cof:'); print(M(cof))
print('nX2', [float(M(x)) for x in nX2])
sc = C.sc.c[0]; eW = C.eW.c[0]
print('sc eW', sc, eW)
r2 = C.r2.c[0]; print('r2', r2, 'rho', M(rho))
import letters
Wd = letters.Words(C)
P, names = cpl.real_words_frame(Wd, cof, V0, 0)
for k, nm in enumerate(names):
    print(nm); print(M(P)[k] if M(P).ndim == 3 else np.asarray(P.mid)[k, :, :, 0])
nT = sc * eW * 2.0
print('nT', float(M(nT)), 'iT', 1 / float(M(nT)))
r2v = float(np.asarray(r2.mid).ravel()[0]); print('r2 shape', r2.shape)
sM = [1 / np.sqrt(r2v ** 2 * float(M(nX2[0]))), 1 / np.sqrt(float(M(nX2[1]))), 1 / np.sqrt(float(M(nX2[2])) / r2v ** 2)]
print('r2', r2v, 'sM', sM, 'Mjj', [1 / s ** 2 for s in sM])
iT = nT.recip()
sMt = [(r2 * r2 * nX2[0]).sqrt().recip(), nX2[1].sqrt().recip(), (nX2[2] * (r2 * r2).recip()).sqrt().recip()]
cols = cpl.family_cols(P, iT, sMt)
for nm in cpl.FAM:
    A = np.asarray(cols[nm].mid)[..., 0]
    print(nm, A.shape, 'float norm', np.linalg.norm(A, 2), 'gram_top', np.sqrt(cpl.gram_top(cols[nm])))
