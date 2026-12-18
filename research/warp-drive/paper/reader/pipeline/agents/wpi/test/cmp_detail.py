import sys, os, json
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CODE = S + '/wpi/code'; os.environ['NAPP1'] = CODE + '/reused/napp1B'
sys.path.insert(0, CODE + '/reused'); sys.path.insert(0, CODE)
import cert3
r3 = cert3.certify('s1AB', S + '/wpi/test/mini/tables_z.pkl', 1, 0, (16, 16, 18), (2.3, 2.0, 1.4), prec=192, K=4, verbose=False)
r5 = json.load(open(S + '/wpi/test/minirun/own_21.json'))
rows = []
for ab in r3['bounds']:
    for al, v in r3['bounds'][ab].items():
        w = r5['bounds'][ab][al]
        rows.append((abs(w['main'] / v['main'] - 1), ab, al, v['main'], w['main'], w['radius_part'], w['main'] - v['main']))
rows.sort(reverse=True)
for r in rows[:6]: print('rel %.2e %s %s cert3 %.6e s5 %.6e radius %.2e diff %.2e' % r)
print('min (s5 - cert3)/cert3 over all: %.2e' % min((r[4] - r[3]) / r[3] for r in rows))
