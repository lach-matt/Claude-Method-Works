# compare s5own (lean) with B-SOLV's cert3.certify on the mini case, element and N given
import sys, os, json, time
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CODE = S + '/wpi/code'
os.environ['NAPP1'] = CODE + '/reused/napp1B'
sys.path.insert(0, CODE + '/reused'); sys.path.insert(0, CODE)
import cert3, s5own
i, j = int(sys.argv[1]) - 1, int(sys.argv[2]) - 1
N = tuple(int(q) for q in sys.argv[3].split(',')); rho = tuple(float(q) for q in sys.argv[4].split(','))
t = time.time()
r3 = cert3.certify('s1AB', S + '/wpi/test/mini/tables_z.pkl', i, j, N, rho, prec=192, K=4, verbose=False)
t3 = time.time() - t
run = S + '/wpi/test/minirun'
t = time.time()
r5 = s5own.cmd_run(run, i, j, rho, N=list(N), prec=192, K=4, chunk=2)
t5 = time.time() - t
print('cert3 %.1f s, s5own %.1f s' % (t3, t5))
print('M: cert3 %.12e  s5own %.12e  rel %.2e' % (r3['M'], r5['M'], r5['M'] / r3['M'] - 1))
worst = 0
for ab in r3['bounds']:
    for al, v in r3['bounds'][ab].items():
        w = r5['bounds'][ab][al]
        for key in ('main', 'tail'):
            rel = abs(w[key] / v[key] - 1)
            worst = max(worst, rel)
print('largest relative difference over (ab, alpha, main/tail): %.2e' % worst)
for k in range(5):
    print(k, 'cert3 main %.6e' % max(v['main'] for ab in r3['bounds'] for al, v in r3['bounds'][ab].items() if sum(map(int, al)) == k),
          's5own main %.6e radius part %.2e' % (r5['by_order'][k]['main'], r5['by_order'][k]['radius_part']))
