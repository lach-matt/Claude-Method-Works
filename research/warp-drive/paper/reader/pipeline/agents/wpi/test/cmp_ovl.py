# compare s5ovl (regions + agg) with B-SOLV's overlapK.overlapK on the mini case
import sys, os, json, time
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CODE = S + '/wpi/code'; os.environ['NAPP1'] = CODE + '/reused/napp1B'
sys.path.insert(0, CODE + '/reused'); sys.path.insert(0, CODE)
import overlapK, s5ovl
run = S + '/wpi/test/minirun'
t = time.time()
for k in range(5): s5ovl.cmd_region(run, k, K=4, prec=256, verbose=False)
tr = time.time() - t
worst = 0
for (i, j) in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    t = time.time(); rB = overlapK.overlapK('s1AB', S + '/wpi/test/mini/tables_z.pkl', i, j, 4, prec=256); tB = time.time() - t
    t = time.time(); r5 = s5ovl.cmd_agg(run, i, j, K=4, verbose=False); t5 = time.time() - t
    assert len(rB) == len(r5['strips'])
    for a, b in zip(rB, r5['strips']):
        assert a['strip'] == b['strip'] and a['kind'] == b['kind']
        for k, v in a['Lambda_by_order'].items():
            w = b['Lambda_by_order'][k]
            worst = max(worst, abs(w / v - 1))
        print((i + 1, j + 1), a['kind'], 'overlapK', ' '.join('%.6e' % v for v in a['Lambda_by_order'].values()),
              '| s5ovl', ' '.join('%.6e' % v for v in b['Lambda_by_order'].values()))
    print('  times: overlapK %.1f s, s5ovl agg %.1f s' % (tB, t5))
print('regions %.1f s; largest relative difference of Lambda by order: %.2e' % (tr, worst))
