"""R-WP-I: P2 on a piece of my choosing -- s5own's own part = B-SOLV's cert3.certify on the same integers, N, rho, for
elements (1,2) and (2,2) of the mini case at rho = (2.2, 1.8, 1.5), N = (14, 18, 16) (the selftest's P2 is (2,1) at
(2.3, 2.0, 1.4), (16, 16, 18))."""
import sys, os, json, shutil
CODE = sys.argv[1]; WORK = sys.argv[2]
os.environ.setdefault('NAPP1', os.path.join(CODE, 'reused', 'napp1B'))
for p_ in (os.environ['NAPP1'], os.path.join(CODE, 'reused'), CODE):
    sys.path.insert(0, p_)
import s5case, s5layout, s5own, s5guard, cert3
s5guard.start()
MINI = os.path.join(os.path.dirname(CODE), 'test', 'mini')
RHO = (2.2, 1.8, 1.5); N = [14, 18, 16]
if os.path.exists(WORK):
    shutil.rmtree(WORK)
os.makedirs(WORK)
json.dump(dict(case=os.path.join(MINI, 'case.txt'), digests=os.path.join(MINI, 'digests.txt'),
               expect_case=s5case.sha256_file(os.path.join(MINI, 'case.txt')), expect_digests=s5case.sha256_file(os.path.join(MINI, 'digests.txt')),
               row='1DA', p=52, degrees=[10, 10], M=[12]), open(os.path.join(WORK, 'run.json'), 'w'))
for (i, j) in ((0, 1), (1, 1)):
    r3 = cert3.certify('s1AB', os.path.join(MINI, 'tables_z.pkl'), i, j, tuple(N), RHO, prec=192, K=4, verbose=False)
    r5 = s5own.cmd_run(WORK, i, j, RHO, N=N, prec=192, K=4, chunk=3)
    worst = below = 0.0; worst_at = None
    for ab in r3['bounds']:
        for al, v in r3['bounds'][ab].items():
            for kk in ('main', 'tail'):
                w = r5['bounds'][ab][al][kk]
                if abs(w / v[kk] - 1) > worst:
                    worst, worst_at = abs(w / v[kk] - 1), (ab, al, kk, v[kk], w)
                below = max(below, (v[kk] - w) / v[kk])
    print('element (%d,%d): M s5 %.12e cert3 %.12e (rel %.1e); bounds: worst rel %.2e at %s; s5 below cert3 by at most %.1e; '
          'orders %s, components %d' % (i + 1, j + 1, r5['M'], r3['M'], abs(r5['M'] / r3['M'] - 1), worst, worst_at, max(below, 0.0),
                                       sorted({sum(map(int, al)) for al in r3['bounds']['ll']}), len(r3['bounds'])), flush=True)
print('resources', s5guard.usage())
