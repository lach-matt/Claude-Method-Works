"""WP-I test (FLOAT diagnostics): raw weighted coefficient sums of the five production blocks of an element on its own
[-1,1]^3 (no re-expansion to the box, no (v - 1/2)^4), and first-derivative proxies 2n/(rho - 1) in each direction,
over a grid of rho; the largest log10(|c| rho^idx) over the nonzero entries.   usage: diag_rho.py RUNDIR i j"""
import sys, os, itertools
import numpy as np
CODE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
os.environ.setdefault('NAPP1', os.path.join(CODE, 'reused', 'napp1B'))
for p_ in (os.environ['NAPP1'], os.path.join(CODE, 'reused'), CODE):
    sys.path.insert(0, p_)
import s5own, s5guard
rundir, i, j = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
cfg, case = s5own.open_run(rundir)
C = {}
for F in ('R', 'm', 'n', 'W', 's'):
    b = case.read_block(i, j, F)
    n1, n2, n3 = b['shape']
    C[F] = np.abs(np.array([float(z) for z in b['Z']])).reshape(n1, n2, n3) * 10.0 ** (-b['p'])
    del b
    nz = np.argwhere(C[F] > 0)
    print('%s: support t <= %d, sigma <= %d, x <= %d; nonzero %d' % (F, nz[:, 0].max(), nz[:, 1].max(), nz[:, 2].max(), len(nz)))
grid = [(r1, r2, r3) for r1 in (2.0, 2.3, 2.6) for r2 in (1.5, 1.6, 1.7, 1.8, 1.9) for r3 in (1.2, 1.25, 1.3, 1.35, 1.4)]
print('rho            ' + '  '.join('%-27s' % F for F in C) + '  (each: sum | max deriv proxy | max log10 term)')
for rho in grid:
    w = [rho[d] ** np.arange(C['R'].shape[d]) for d in range(3)]
    row = []
    for F, A in C.items():
        T = A * w[0][:, None, None] * w[1][None, :, None] * w[2][None, None, :]
        s = T.sum()
        der = max(float((T * (2 * np.arange(A.shape[d]) / (rho[d] - 1)).reshape([-1 if e == d else 1 for e in range(3)])).sum()) for d in range(3))
        mx = np.log10(T.max())
        row.append('%8.2e %8.2e %5.1f' % (s, der, mx))
    print('%-14s ' % (rho,) + '  '.join(row), flush=True)
print('resources', s5guard.usage())
