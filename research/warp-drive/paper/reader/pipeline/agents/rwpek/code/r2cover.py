"""WPE-K candidate family B: rates fixed in advance (a pointwise program times 1 + m), certified by R2 on an adaptive cover:
ratetest.RateTest.cover starts from the uniform depth-d0 cover of the evaluator's grid rectangles and splits every cell whose R2
lam exceeds the target, up to depth dmax.  FLOAT inputs (the stub).
usage: r2cover.py CASE RATES.npz SCALE [--d0 1] [--dmax 8] [--target 1.0] [--maxcells 400000] [--tag T]
Writes r/cov_<case>_<tag>.npz (ko, ao, ki, ai = the rates x SCALE, the leaves' boxes, depths and lam) and out/cov_<case>_<tag>.json;
r2check.py CASE r/cov_<case>_<tag>.npz own re-runs R2 on the stored leaves (rebuilt from their boxes)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import argparse
import ratetest
from ratetest import RateTest
from slabg import grid_cells


def kids(C, i):
    """the children of cell i: slabg.Cells.children when both midpoints fall strictly inside in binary64; otherwise (the grid's
    first u-node is -9.999999999999998, so grid_cells adds a column [-10, uu[0]] of width 2e-15 that slabg cannot split) the two
    halves along the side that can be split, made with Cells.add.  Every child lies in its parent and the children cover it."""
    if C.splittable(i):
        return C.children(i)
    if C.kids[i] is None:
        u0, u1, v0, v1 = C.u0[i], C.u1[i], C.v0[i], C.v1[i]
        um = 0.5 * (u0 + u1); vm = 0.5 * (v0 + v1)
        if v0 < vm < v1:
            ks = [C.add(u0, u1, v0, vm, C.depth[i] + 1), C.add(u0, u1, vm, v1, C.depth[i] + 1)]
        elif u0 < um < u1:
            ks = [C.add(u0, um, v0, v1, C.depth[i] + 1), C.add(um, u1, v0, v1, C.depth[i] + 1)]
        else:
            ks = []
        C.kids[i] = [k for k in ks if k is not None]
    return C.kids[i]


def cover(T, C, ids, target=1.0, dmax=8, maxcells=400000):
    """ratetest.RateTest.cover with kids() in place of Cells.children"""
    leaves, lams = [], []
    todo = list(ids); stats = []
    while todo:
        r = T.test(C, todo)
        nxt = []
        for k, i in enumerate(todo):
            ch = kids(C, i) if (r['lam'][k] > target and C.depth[i] < dmax and len(C) < maxcells) else []
            if ch:
                nxt.extend(ch)
            else:
                leaves.append(i); lams.append(r['lam'][k])
        stats.append((len(todo), int(np.sum(r['lam'] > target))))
        todo = nxt
    return dict(leaves=leaves, lam=np.array(lams), depth_stats=stats)


def run(case, fn, scale, d0=1, dmax=8, target=1.0, maxcells=400000, tag=None, write=True):
    t0 = time.process_time()
    Z = load(case); N = Z['C'].shape[0] - 1; uu, vv = Z['uu'], Z['vv']; t1, t2 = float(Z['t1']), float(Z['t2'])
    d = np.load(fn)
    ko, ki = np.asarray(d['ko'], float), np.asarray(d['ki'], float)
    ao, ai = scale * np.asarray(d['ao'], float), scale * np.asarray(d['ai'], float)
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, _ = grid_cells(T.dom, uu, vv); ids = list(range(len(C)))
    for _ in range(d0):
        nxt = []
        for i in ids:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        ids = nxt                      # as WPE's uniform covers: the slivers stay whole at d0 and are split by cover() if they fail
    r = cover(T, C, ids, target=target, dmax=dmax, maxcells=maxcells)
    leaves, lam = r['leaves'], r['lam']
    dep = np.array([C.depth[i] for i in leaves])
    pe = phi_ends(Z, ko, ao, ki, ai)
    rec = dict(case=case, rates=fn, scale=scale, d0=d0, dmax=dmax, target=target, leaves=len(leaves), cells_made=len(C), max=float(lam.max()),
               fail=int(np.sum(lam > target)), depth_hist=np.bincount(dep).tolist(), depth_stats=r['depth_stats'], Phi=pe, Phi_sum=pe[0] + pe[1],
               cpu=time.process_time() - t0, VmHWM=hwm())
    tag = tag or '%s_x%g' % (fn.split('/')[-1].replace('.npz', ''), scale)
    print('%s %s x%g target %.6f: leaves %d (cells made %d), max lam %.6f, %d above target | depths %s | Phi %.4f + %.4f = %.4f | cpu %.1f VmHWM %d' % (
        case, fn.split('/')[-1], scale, target, len(leaves), len(C), rec['max'], rec['fail'], rec['depth_hist'], pe[0], pe[1], pe[0] + pe[1], rec['cpu'], hwm()), flush=True)
    if write:
        B = np.stack(C.boxes(leaves), 1)
        np.savez('%s/r/cov_%s_%s.npz' % (W, case, tag), ko=ko, ao=ao, ki=ki, ai=ai, boxes=B, depth=dep, lam=lam, kap=0.01, kapp=0.01)
        json.dump(rec, open('%s/out/cov_%s_%s.json' % (W, case, tag), 'w'), indent=1)
    return rec


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('case'); ap.add_argument('rates'); ap.add_argument('scale', type=float)
    ap.add_argument('--d0', type=int, default=1); ap.add_argument('--dmax', type=int, default=8)
    ap.add_argument('--target', type=float, default=1.0); ap.add_argument('--maxcells', type=int, default=400000)
    ap.add_argument('--tag', default=None)
    a = ap.parse_args()
    run(a.case, a.rates, a.scale, a.d0, a.dmax, a.target, a.maxcells, a.tag)
