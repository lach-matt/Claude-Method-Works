"""R-WPE-K: does a uniform relative widening of the input upper ends by d_in (WPE-K.md §8 item 1: 0.199 %) keep V0x's pieces
passing?  FLOAT, no outward rounding (a budget, as wpd.py).

The diagonal entries 4j, 4j+1 (j >= 1) of Mbar are B's diagonal (which can be negative) plus the coupling terms (>= 0), so
|Mbar| can be smaller than |B| + couplings there, and Lemma 8's budget in |Mbar| does not by itself cover a widening of the
inputs.  Per piece, with Bf = blockdiag(B4), O = Mbar - Bf (the couplings, >= 0), W = blockdiag(|B4|) + O:
  lam, rho = lambda_max(G), lambda_max(|G|) as wpd.py;  rhoW = lambda_max(D^-1/2 W D^-1/2);  dW = (1 - lam) / rhoW
  direct: lamP = lambda_max of D^-1/2 (Mbar + d_in blockdiag|B4| + ((1 + d_in)^5 - 1) O) D^-1/2
usage: wabs.py CASE COVER.npz SCALE D_IN"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import ratetest
from ratetest import RateTest, mbar, diag_lo
from r2check import rates_of, own


def lmax(D, M):
    s = 1 / np.sqrt(D)
    return np.linalg.eigvalsh(s[..., :, None] * M * s[..., None, :])[..., -1]


def main(case, spec, scale, din, blk=200):
    t0 = time.process_time()
    Z = load(case); N = Z['C'].shape[0] - 1; t1, t2 = float(Z['t1']), float(Z['t2'])
    (ko, ao, ki, ai), d = rates_of(case, spec)
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, ids = own(T, d)
    L = len(ids); out = dict(dmin=np.inf, dWmin=np.inf, lamP=-np.inf, gap=0.0, npiece_gap=0, npieces=0, Oneg=np.inf, Bneg=np.inf)
    g = (1 + din) ** 5 - 1; I = np.eye(N + 1)
    for s0 in range(0, L, blk):
        sub = ids[s0:s0 + blk]
        hi = lambda nm: P.cell(nm, C, sub).hi
        Mb = mbar(hi, N, T.names, T.mu)
        B4 = mbar(hi, 0, T.names, T.mu)                      # the 4 x 4 B block alone
        Bf = np.einsum('ij,...kl->...ikjl', I, B4).reshape(B4.shape[:-2] + (4 * (N + 1), 4 * (N + 1)))
        Af = np.einsum('ij,...kl->...ikjl', I, np.abs(B4)).reshape(Bf.shape)
        O = Mb - Bf
        out['Oneg'] = min(out['Oneg'], float(O.min())); out['Bneg'] = min(out['Bneg'], float(np.diagonal(B4, axis1=-2, axis2=-1).min()))
        al, be = T.rates_on(C, sub)
        D = diag_lo(lambda nm: P.cell(nm, C, sub).lo, N, al * scale, be * scale)
        lam = lmax(D, Mb); rho = lmax(D, np.abs(Mb)); rW = lmax(D, Af + O)
        lP = lmax(D, Mb + din * Af + g * O)
        out['dmin'] = min(out['dmin'], float(((1 - lam) / rho).min())); out['dWmin'] = min(out['dWmin'], float(((1 - lam) / rW).min()))
        out['lamP'] = max(out['lamP'], float(lP.max())); out['gap'] = max(out['gap'], float((rW - rho).max()))
        out['npiece_gap'] += int(np.sum(rW > rho * (1 + 1e-12))); out['npieces'] += rho.size
        del Mb, Bf, Af, O, D
    out.update(cells=L, case=case, scale=scale, din=din, cpu=time.process_time() - t0, VmHWM=hwm())
    print('%s x%g: %d cells, %d pieces | min B diag %.4g, min coupling part %.3g | delta (Lemma 8, |Mbar|) min %.6f | '
          'delta with W = |B| + couplings: min %.6f; pieces with rhoW > rho: %d, max rhoW - rho %.3e | uniform input widening %.4f %%: '
          'max lambda %.8f | needed (1+d)^5-1 <= %.6f, i.e. d <= %.4f %% | cpu %.1f VmHWM %d' % (
              case, scale, L, out['npieces'], out['Bneg'], out['Oneg'], out['dmin'], out['dWmin'], out['npiece_gap'], out['gap'],
              100 * din, out['lamP'], out['dWmin'], 100 * ((1 + out['dWmin']) ** 0.2 - 1), out['cpu'], hwm()), flush=True)
    json.dump(out, open('%s/out/wabs_%s_x%g.json' % (W, case, scale), 'w'), indent=1)


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0], a[1], float(a[2]), float(a[3]))
