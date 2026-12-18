"""WP-G1: the ||C_(.0)|| table on PORT-B's order-1 cover (c0prod.c0_boxes per box), resumable, for m1.BoxTable(c0=...).

    python3 c0table.py OUT.npz [--n N] [--batch 64] [--cpu-limit SECONDS]

Store-independent (the background only, PORT-B's seed 1): computed once, it serves every store digest and every s1.
Boxes are taken in the order of the order-1 cover (sup_s1_A_o1.npz); a run continues from OUT.npz when it exists
(the boxes must agree) and stops after --n boxes or --cpu-limit CPU-seconds, writing OUT.npz atomically after each batch.
Columns: boxes, C0_up, C0_lo, C1_up, frame_dev (NaN where not yet computed), done (bool), and the md5s of its inputs."""
import os, sys, time, argparse, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import c0prod as CP           # noqa: E402
import m1 as M1               # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--n', type=int, default=10 ** 9)
    ap.add_argument('--batch', type=int, default=64); ap.add_argument('--cpu-limit', type=float, default=1e18)
    a = ap.parse_args()
    b = np.asarray(np.load(M1.O1)['boxes'], float); N = len(b)
    cols = ('C0_up', 'C0_lo', 'C1_up', 'frame_dev')
    if os.path.exists(a.out):
        z = np.load(a.out)
        assert np.array_equal(z['boxes'], b), 'existing table on other boxes'
        T = {k: np.array(z[k]) for k in cols}; done = np.array(z['done'])
    else:
        T = {k: np.full(N, np.nan) for k in cols}; done = np.zeros(N, bool)
    src = dict(o1=M1.md5(M1.O1), c0prod=M1.md5(os.path.join(HERE, 'c0prod.py')))
    if os.path.exists(a.out) and str(z['src']) != str(src):     # R-WP-G1: never extend a table made by other inputs
        sys.exit('existing table %s was made from %s, not %s: start a new file' % (a.out, z['src'], src))
    t0 = time.process_time(); k = 0
    todo = np.nonzero(~done)[0]
    for s0 in range(0, len(todo), a.batch):
        if k >= a.n or time.process_time() - t0 > a.cpu_limit:
            break
        ii = todo[s0:s0 + a.batch]
        r = CP.c0_boxes(b[ii], batch=a.batch)
        for c in cols:
            T[c][ii] = r[c]
        done[ii] = True; k += len(ii)
        tmp = a.out + '.tmp.npz'
        np.savez_compressed(tmp, boxes=b, done=done, src=str(src), **T); os.replace(tmp, a.out)
        print('%d/%d done, cpu %.1f' % (int(done.sum()), N, time.process_time() - t0), flush=True)
    print('finished: %d of %d boxes, cpu %.1f, VmHWM %s' % (int(done.sum()), N, time.process_time() - t0,
          [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0]))


if __name__ == '__main__':
    main()
