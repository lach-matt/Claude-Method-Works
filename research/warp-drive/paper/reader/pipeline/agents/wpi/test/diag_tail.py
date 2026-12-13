"""WP-I test: the raw Chebyshev coefficients of a production block (2,1,F) on the element's own [-1,1]^3 (no
re-expansion): the largest |c| = |z| 10^-p per degree in each direction, and the weighted sum sum |c| rho^(a,b,k) at
given rho, split by which degree band carries it.   usage: diag_tail.py RUNDIR i j F rho ...  (FLOAT diagnostics)"""
import sys, os, json
import numpy as np
CODE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
os.environ.setdefault('NAPP1', os.path.join(CODE, 'reused', 'napp1B'))
for p_ in (os.environ['NAPP1'], os.path.join(CODE, 'reused'), CODE):
    sys.path.insert(0, p_)
import s5own, s5guard
rundir, i, j, F = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cfg, case = s5own.open_run(rundir)
b = case.read_block(i, j, F)
n1, n2, n3 = b['shape']; p = b['p']
C = np.abs(np.array([float(z) for z in b['Z']])).reshape(n1, n2, n3) * 10.0 ** (-p)
del b
def lg(x): return np.log10(np.maximum(x, 1e-300))
for d, nm in ((0, 't'), (1, 'sigma'), (2, 'x')):
    ax = tuple(e for e in range(3) if e != d)
    m = C.max(axis=ax)
    print('max|c| by %s-degree (every 8th):' % nm, ' '.join('%d:%.1f' % (n, lg(m[n])) for n in range(0, len(m), 8)), ' last %d:%.1f' % (len(m) - 1, lg(m[-1])))
for r in sys.argv[5:]:
    rho = [float(q) for q in r.split(',')]
    W = np.multiply.outer(np.multiply.outer(rho[0] ** np.arange(n1), rho[1] ** np.arange(n2)), rho[2] ** np.arange(n3))
    T = C * W
    tot = T.sum()
    out = ['rho %s: weighted sum %.3e' % (rho, tot)]
    for d, nm in ((0, 't'), (1, 's'), (2, 'x')):
        ax = tuple(e for e in range(3) if e != d)
        s = T.sum(axis=ax)
        cut = [0, len(s) // 2, 3 * len(s) // 4, len(s) - 8, len(s)]
        out.append('%s-bands %s' % (nm, ' '.join('[%d,%d):%.1e' % (cut[q], cut[q + 1], s[cut[q]:cut[q + 1]].sum()) for q in range(4))))
    print('; '.join(out))
print('resources', s5guard.usage())
