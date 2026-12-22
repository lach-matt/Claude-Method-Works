"""WP-E2 diagnostic (not part of the run): R2's lambda on an assembly with groups of inputs replaced, to see what each
group costs.  The variants are NOT enclosures (a group set to 0 or to the stub is not a bound of anything), so every number
printed here is a diagnostic; only the variant 'as assembled' is the run's own R2.
  e2diag.py RUN [--level K] [--s 1,1.05,1.1]
Variants: as assembled; couplings m >= 1 set to 0; all couplings set to 0 (B, sqcO3 and E only); the stub's (WPE-K's
GridFloatProvider on the evaluator's nodes, the V0x reading) lambda on the same cells, for comparison."""
import os, sys, json, argparse
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e2, e2prov


def lam_of(A, cfg, s, names_zero=()):
    slabg, ratetest, _ = e2.r2_modules()
    ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
    B = {k: (np.zeros_like(A[k]) if k in names_zero else A[k]) for k in e2.R2_UP + e2.R2_LO}
    B['cellbox'] = A['cellbox']
    prov = e2prov.E2Provider(B, cfg['cover'], e2.R2_UP, e2.R2_LO)
    T = ratetest.RateTest(prov, e2prov.NORD, e2prov.MU, e2prov.TH1, Fr(3, 100), e2prov.USTAR)
    C = slabg.Cells(T.dom)
    ids = [C.add(float(a), float(b), float(c), float(d), int(dp)) for (a, b, c, d), dp in zip(A['cellbox'], A['depth'])]
    return T.test(C, ids, scale=float(cfg['scale']) * s)['lam']


def stub_lam(A, cfg, s):
    """the V0x reading: WPE-K's stub provider (wk.provider, the evaluator's nodes) on the same cells"""
    sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek')
    slabg, ratetest, _ = e2.r2_modules()
    import wk
    Z = wk.load('1A'); d = np.load(cfg['cover'])
    P, _ = wk.provider('1A', rates=(np.asarray(d['ko'], float), np.asarray(d['ao'], float), np.asarray(d['ki'], float),
                                     np.asarray(d['ai'], float)), Z=Z)
    ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
    T = ratetest.RateTest(P, Z['C'].shape[0] - 1, wk.MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), wk.USTAR['1A'])
    C = slabg.Cells(T.dom)
    ids = [C.add(float(a), float(b), float(c), float(dd), int(dp)) for (a, b, c, dd), dp in zip(A['cellbox'], A['depth'])]
    return T.test(C, ids, scale=float(cfg['scale']) * s)['lam']


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('run'); ap.add_argument('--level', type=int, default=0)
    ap.add_argument('--s', default='1,1.05,1.1')
    a = ap.parse_args()
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    A = np.load(os.path.join(run, e2.lname(a.level), 'assembled.npz'))
    m1 = [n for n in e2.R2_UP if n[0] in 'MFH' and n[2] != '0']
    allc = [n for n in e2.R2_UP if n[0] in 'MFH']
    out = {}
    for s in [float(x) for x in a.s.split(',')]:
        r = dict(assembled=lam_of(A, cfg, s), no_m1=lam_of(A, cfg, s, m1), no_couplings=lam_of(A, cfg, s, allc),
                 stub=stub_lam(A, cfg, s))
        out[s] = {k: [float(x) for x in v] for k, v in r.items()}
        print('s = %g: ' % s + '  '.join('%s %s' % (k, np.array2string(np.asarray(v), precision=6)) for k, v in r.items()), flush=True)
    e2.atomic_json(os.path.join(run, e2.lname(a.level), 'diag.json'), dict(cells=[int(c) for c in A['cells']], lam=out,
                   note='diagnostic: only "assembled" is an R2 of enclosures'))


if __name__ == '__main__':
    main()
