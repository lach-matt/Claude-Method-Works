"""WPE-K step 5: what WP-D's enclosures must satisfy, per cell, for given rates on a given cover to pass R2 on the proved inputs.
FLOAT (the stub's cell enclosures; no outward rounding here: this sizes a budget, it certifies nothing).

Per cell l and leaf piece, with the stub's upper-end matrix Mbar and diagonal D (R2's: lower ends of E, the rates' exact
minimum over the cell's tau-ranges times SCALE), G = D^-1/2 Mbar D^-1/2:
  lam    = lambda_max(G)                               (R2's quantity; <= 1/SCALE when the rates pass with that margin)
  rho    = lambda_max(|G|)                             (|G| the entrywise absolute value)
  delta  = (1 - lam) / rho
Lemma (WPE-K.md, sec. 7): if WP-D's enclosures satisfy Mbar_P <= Mbar + delta' |Mbar| entrywise and E_P >= (1 - eps) E, with
delta' rho + lam <= 1 - eps, then D_P - Mbar_P is PSD on that piece (Weyl).  So delta is the largest relative widening of every
entry of Mbar the piece absorbs with eps = 0, and 1 - lam the largest relative shortfall of E with delta' = 0.  Reported: the
minimum over pieces and cells, quantiles, and where the minimum sits.
usage: wpd.py CASE RATES.npz [SCALE]        (RATES.npz with boxes/depth: the cover is its own leaves, as r2check 'own')"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import ratetest
from ratetest import RateTest, mbar, diag_lo
from r2check import rates_of, own


def main(case, spec, scale=1.0, blk=250):
    t0 = time.process_time()
    Z = load(case); N = Z['C'].shape[0] - 1; t1, t2 = float(Z['t1']), float(Z['t2'])
    (ko, ao, ki, ai), d = rates_of(case, spec)
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, ids = own(T, d)
    L = len(ids); lam = np.zeros(L); rho = np.zeros(L); dl = np.zeros(L)
    for s0 in range(0, L, blk):
        sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub))
        Mb = mbar(lambda nm: P.cell(nm, C, sub).hi, N, T.names, T.mu)
        al, be = T.rates_on(C, sub)
        al = al * scale; be = be * scale
        D = diag_lo(lambda nm: P.cell(nm, C, sub).lo, N, al, be)
        s = 1 / np.sqrt(D)
        G = s[..., :, None] * Mb * s[..., None, :]
        lm = np.linalg.eigvalsh(G)[..., -1]; rh = np.linalg.eigvalsh(np.abs(G))[..., -1]
        de = (1 - lm) / rh                                   # per piece
        k = np.argmin(de, axis=1); r = np.arange(len(sub))
        dl[sl] = de[r, k]; lam[sl] = lm.max(axis=1); rho[sl] = rh[r, k]
        del Mb, D, G
    B = np.array([C.boxes([i]) for i in ids]).reshape(L, 4)
    i = int(np.argmin(dl))
    q = np.quantile(dl, [0.001, 0.01, 0.1, 0.5])
    rec = dict(case=case, rates=spec, scale=scale, cells=L, lam_max=float(lam.max()), delta_min=float(dl.min()),
               delta_q=[float(x) for x in q], eps_min=float(1 - lam.max()), rho_at_min=float(rho[i]),
               argmin_box=[float(x) for x in B[i]], n_delta_below=[int(np.sum(dl < x)) for x in (0.005, 0.01, 0.02)],
               cpu=time.process_time() - t0, VmHWM=hwm())
    print('%s %s x%g: %d cells | lam max %.6f | widening budget delta: min %.5f (rho %.4f) at box %s; q0.1/1/10/50 %% %s; '
          'cells below 0.5/1/2 %%: %s | E shortfall budget min %.5f | cpu %.1f VmHWM %d' % (
              case, spec.split('/')[-1], scale, L, rec['lam_max'], rec['delta_min'], rec['rho_at_min'],
              ['%.4f' % x for x in B[i]], ['%.5f' % x for x in q], rec['n_delta_below'], rec['eps_min'], rec['cpu'], hwm()), flush=True)
    tag = spec.split('/')[-1].replace('.npz', '')
    json.dump(rec, open('%s/out/wpd_%s_%s_x%g.json' % (W, case, tag, scale), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0)
