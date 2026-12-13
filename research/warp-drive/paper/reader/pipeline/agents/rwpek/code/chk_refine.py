"""R-WPE-K: Lemma 3 of WPE-K.md (a pass is kept under refinement) checked on a passing cover, and the 1/s scaling remark.
FLOAT (the stub).  For a sample of leaves of a stored cover, every child (slabg.Cells.children) is run through R2 and its
lambda compared with its parent's; with SCALE, the parent's R2 lambda at rates x SCALE is compared with lambda / SCALE.
usage: chk_refine.py CASE COVER.npz NSAMPLE [SCALE]"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import ratetest
from ratetest import RateTest
from r2check import rates_of, own


def main(case, spec, nsample, scale):
    t0 = time.process_time()
    Z = load(case); N = Z['C'].shape[0] - 1; t1, t2 = float(Z['t1']), float(Z['t2'])
    (ko, ao, ki, ai), d = rates_of(case, spec)
    ratetest.set_kappa(Fr(float(d['kap'])).limit_denominator(10 ** 6), Fr(float(d['kapp'])).limit_denominator(10 ** 6))
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, ids = own(T, d)
    lam_par = np.asarray(d['lam'], float)
    # the tightest leaves first, then an even sample of the rest
    order = np.argsort(-lam_par)
    pick = list(order[:nsample // 2]) + list(order[nsample // 2::max(1, len(order) // (nsample - nsample // 2))][:nsample - nsample // 2])
    pick = [int(k) for k in dict.fromkeys(pick)]
    par = [ids[k] for k in pick if C.splittable(ids[k])]
    lp = T.test(C, par)['lam']
    kids, owner = [], []
    for j, i in enumerate(par):
        ch = C.children(i)
        kids.extend(ch); owner.extend([j] * len(ch))
    lk = T.test(C, kids)['lam']; owner = np.array(owner)
    worse = lk - lp[owner]
    print('%s: %d parents (of %d leaves; %d not splittable skipped), %d children | parent R2 max %.10f | child R2 max %.10f | '
          'children above their parent: %d, by at most %.3e | children above 1: %d' % (
              case, len(par), len(ids), len(pick) - len(par), len(kids), lp.max(), lk.max(), int(np.sum(worse > 0)), max(0.0, float(worse.max())),
              int(np.sum(lk > 1))), flush=True)
    if scale != 1.0:
        ls = T.test(C, par, scale=scale)['lam']
        dev = ls - lp / scale
        print('%s: rates x %g on the same %d parents: R2 max %.10f; lambda(s) - lambda/s in [%.3e, %.3e]' % (
            case, scale, len(par), ls.max(), dev.min(), dev.max()), flush=True)
    ratetest.set_kappa()
    print('cpu %.1f VmHWM %d' % (time.process_time() - t0, hwm()), flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0], a[1], int(a[2]), float(a[3]) if len(a) > 3 else 1.0)
