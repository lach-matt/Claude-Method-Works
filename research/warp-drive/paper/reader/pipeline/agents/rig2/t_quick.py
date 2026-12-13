import sys, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S0, jets as J0
import cells as CL, ball as BL
bg = CL.Background(1)
Z = np.load(CL.APP[1]); Cd = {k: Z[k] for k in Z.files}
tg = np.array([-0.9, -0.3, -0.0234]); sg = np.array([-1.0, 0.2, 1.0]); xg = np.array([-0.999999, 0.1, 0.99999])
t0 = time.time()
Fp, _ = CL.cell_jets(bg, [(t, t) for t in tg], [(s, s) for s in sg], [(x, x) for x in xg], 3, point=True)
print('point jets %.1fs' % (time.time() - t0))
Ff, U, V, X = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 3)
for k in CL.FIELDS:
    b = Fp[k].c; f = Ff[k].c
    ok = b.contains(f); rel = b.rad / np.maximum(np.abs(b.mid), 1e-300)
    print(k, 'contain', ok.all(), 'maxdiff %.2e maxrad %.2e maxrel %.2e' % (np.abs(f - b.mid).max(), b.rad.max(), rel.max()))
# a cell test: small cells around the points
h = 1e-3
t0 = time.time()
Fc, _ = CL.cell_jets(bg, [(t - h, min(t + h, -0.0234)) for t in tg], [(max(s - h, -1), min(s + h, 1)) for s in sg], [(max(x - h, -1), min(x + h, 1)) for x in xg], 3)
print('cell jets %.1fs' % (time.time() - t0))
for k in CL.FIELDS:
    b = Fc[k].c; f = Ff[k].c
    print(k, 'contain', b.contains(f).all(), 'max rad %.2e  med rel %.2e' % (b.rad.max(), np.median(b.rad / np.maximum(np.abs(b.mid), 1e-12))))
