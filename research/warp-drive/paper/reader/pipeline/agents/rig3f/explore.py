import sys, os, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, HERE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK, ball as BL
import sources as S0, geom as GE, jets as J0
TK.set_order(3)
seed = 2
bg = CL.Background(seed); Z = np.load(CL.APP[seed]); Cd = {k: Z[k] for k in Z.files}
cap = {}
orig = TK.TMK.absup
def absup(self):
    if self.c.ndim == 6: cap['Rf'] = self
    return orig(self)
TK.TMK.absup = absup
rng = np.random.default_rng(5)
for trial, (tc, sc, xc, h) in enumerate([(-0.05, -0.04, 0.87, 2**-7), (-0.5, 0.3, -0.4, 2**-8), (-0.9, -0.8, 0.6, 2**-9), (-0.2, 0.9, 0.1, 2**-7)]):
    lo3 = [CL.snap(v - h / 2) for v in (tc, sc, xc)]
    I = [(float(l), float(l) + h) for l in lo3]
    F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, [I[0]], [I[1]], [I[2]], 2)
    up, lw = RH.rnorm(F, Xt, Ut, chunk=128)
    Rf = cap['Rf']
    m = 10
    g = [np.sort(np.concatenate([[a, b], rng.uniform(a, b, m - 2)])) for a, b in I]
    c0 = time.process_time()
    Ff, Uu, Vv, X3 = S0.approx_from_cheb(Cd, CL.CHART, g[0], g[1], g[2], 2)
    gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X3, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
    Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); cc = 0.5 * (1 - 1 / Uu.ravel() ** 2)
    E, nX = GE.frame(D[0], cc, b.val.ravel(), E2W.val.ravel()); Rff = GE.to_frame4(Rdn, E)
    nf = np.sqrt((Rff ** 2).reshape(len(cc), -1).sum(axis=1))
    cpu = time.process_time() - c0
    T3, S3, X3g = np.meshgrid(*g, indexing='ij')
    dl = np.stack([((T3 - 0.5 * (I[0][0] + I[0][1])) / (h / 2)).ravel(), ((S3 - 0.5 * (I[1][0] + I[1][1])) / (h / 2)).ravel(), ((X3g - 0.5 * (I[2][0] + I[2][1])) / (h / 2)).ravel()])
    assert np.abs(dl).max() <= 1
    pv = TK.evalp(Rf, dl[:, :, None, None, None, None])     # (1000, 5,5,5,5)? Rf shape (1,5,5,5,5)
    pv = pv.reshape(len(cc), 5, 5, 5, 5); rr = np.broadcast_to(Rf.rad.reshape(5, 5, 5, 5), pv.shape)
    dif = np.abs(pv - Rff)
    nzr = rr > 0
    print('cell %d h 2^%d: |R^| in [%.5f, %.5f], float nf in [%.5f, %.5f]; float pipeline %.3f s/1000 pts' % (trial, round(math.log2(h)), lw.ravel()[0], up.ravel()[0], nf.min(), nf.max(), cpu))
    print('   Rf rad: max %.3e median(nonzero) %.3e;  |p - float| max %.3e; max ratio dif/rad %.3e; zero-rad entries with dif>0: %d (max dif %.2e); max|Rf| %.3f'
          % (rr.max(), np.median(rr[nzr]), dif.max(), (dif[nzr] / rr[nzr]).max(), int(((~nzr) & (dif > 0)).sum()), dif[~nzr].max() if (~nzr).any() else 0, np.abs(Rff).max()))
    # jets of the fields
    for k in ('R', 'W', 's'):
        Fk = F[k].c                                         # TMK (KC, 10, 1,1,1)
        pj = TK.evalp(Fk, dl[:, :, None, None, None, None]).reshape(len(cc), 10)   # broadcasting (1000,10,1,1,1)?
        fj = Ff[k].c.reshape(10, -1).T
        rj = Fk.rad.reshape(10)
        dj = np.abs(pj - fj)
        print('   jet %s: rad max %.3e, |p - float| max %.3e, max dif/rad %.3e, max|float| %.3e' % (k, rj.max(), dj.max(), (dj / np.where(rj > 0, rj, np.inf)).max(), np.abs(fj).max()))
