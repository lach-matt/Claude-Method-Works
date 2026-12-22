"""WPE-K candidate family VK: the exact pointwise program (cand.py '<points>!k', Kelley's cutting planes) scaled to the stub's
pointwise supremum times (1 + SLACK), then certified by R2 on an adaptive cover (r2cover.run).  FLOAT inputs (the stub).
The scale is found, not chosen: s0 = max lambda of the rates on the stub's SUB x SUB lattice (r2check.stub_points); the rates
x s0 (1 + SLACK) then have lambda <= 1/(1 + SLACK) on that lattice.  No cover can pass rates whose pointwise lambda exceeds 1
anywhere (cells imply points), so s0 is necessary up to the lattice's resolution; the cover decides the rest.
usage: vk.py CASE RATES.npz SLACK [SUB] [DMAX]"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
from r2check import stub_points
import r2cover


def main(case, fn, slack, SUB=8, dmax=12):
    t0 = time.process_time()
    Z = load(case); d = np.load(fn)
    ko, ao, ki, ai = [np.asarray(d[k], float) for k in ('ko', 'ao', 'ki', 'ai')]
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    pu, pv, lam = stub_points(case, Z, P, ko, ao, ki, ai, SUB)
    s0 = float(lam.max()); i = int(np.argmax(lam))
    print('%s %s: stub pointwise SUB %d: %d points, max lam %.6f at (%.4f, %.4f), %d above 1 | cpu %.1f' % (
        case, fn.split('/')[-1], SUB, len(lam), s0, pu[i], pv[i], int(np.sum(lam > 1)), time.process_time() - t0), flush=True)
    sc = s0 * (1 + slack)
    tag = 'vk_%s_s%g' % (fn.split('/')[-1].replace('.npz', '').replace('cand_%s_' % case, ''), slack)
    rec = r2cover.run(case, fn, sc, d0=1, dmax=dmax, target=1.0, maxcells=150000, tag=tag)
    rec.update(stub_sup=s0, stub_argmax=[float(pu[i]), float(pv[i])], slack=slack)
    json.dump(rec, open('%s/out/cov_%s_%s.json' % (W, case, tag), 'w'), indent=1)
    print('%s VK slack %g: scale %.6f, Phi %.4f, cover leaves %d, %d fail, total cpu %.1f' % (case, slack, sc, rec['Phi_sum'], rec['leaves'], rec['fail'],
                                                                                          time.process_time() - t0), flush=True)


if __name__ == '__main__':
    a = sys.argv
    main(a[1], a[2], float(a[3]), int(a[4]) if len(a) > 4 else 8, int(a[5]) if len(a) > 5 else 12)
