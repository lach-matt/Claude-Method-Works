#!/usr/bin/env python3
"""WP-DN1: production driver for dev_n1.py on the x-nodes x_i = cos((2i+1) pi / (2n)), i = 0..n-1 (Chebyshev points of
the first kind, which avoid the axes x = +-1), one job at a time through job.sh; resumable (skips existing outputs).
Usage: run_dev.py --seed S --n N [--N 40 --h 0.05 --nout 5]"""
import argparse, os, subprocess, sys
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))


def nodes(n):
    ctx.prec = 256
    return [(arb.pi() * (2 * i + 1) / (2 * n)).cos().mid().str(60, radius=False) for i in range(n)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--n', type=int, required=True)
    ap.add_argument('--N', type=int, default=40)
    ap.add_argument('--h', default='0.05')
    ap.add_argument('--nout', type=int, default=5)
    a = ap.parse_args()
    od = os.path.join(HERE, '..', 'out', 'dev_s%d_n%d' % (a.seed, a.n))
    os.makedirs(od, exist_ok=True)
    for i, x in enumerate(nodes(a.n)):
        fn = os.path.join(od, 'x%02d.pkl' % i)
        if os.path.exists(fn):
            continue
        log = os.path.join(od, 'x%02d.log' % i)
        cmd = [os.path.join(HERE, 'job.sh'), '95', log, 'python3', os.path.join(HERE, 'dev_n1.py'), '--seed',
               str(a.seed), '--x', x, '--N', str(a.N), '--h', a.h, '--nout', str(a.nout), '--out', fn + '.tmp']
        r = subprocess.call(cmd)
        # [R-WP-DN1 fix] keep the output only if the job exited 0 (a job killed while writing leaves a partial .tmp)
        if r == 0 and os.path.exists(fn + '.tmp'):
            os.rename(fn + '.tmp', fn)
        else:
            print('failed', i, x, open(log).read()[-500:], flush=True)
            if 'not started' in open(log).read():
                sys.exit(3)
        print('done', i, x, flush=True)


if __name__ == '__main__':
    main()
