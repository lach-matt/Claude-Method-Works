"""S-APP's size model (variants V2 worst-case and V3 expected rule) with the level of the commutation weights a
parameter N (residual derivatives up to N, weights mu^(l/2)), at each case's present target f (computed, model)."""
import sys, json, math
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/napp1/levels')
import model as M
from cases import CASES
SAPP = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/sapp/'
LAY = {'s1D': '3_2', 's2D': '2_2', 's1A': '2_2', 's2A': '2_2'}
OV = 1 / 0.9 ** 2
out = {}
for case in sys.argv[1:]:
    f0, mu, umax, L3, run, pre = CASES[case]
    rj = SAPP + '%s%s_%s.json' % (pre, LAY[case], '-1.1' if umax == -1.1 else '-2')
    for N in (3, 4, 5, 6, 7, 8):
        M.LEVEL['N'] = N
        row = []
        for rule, tag in (('cons', 'worst'), ('rms', 'expected')):
            M.WMODE['mode'] = 'interior'; M.AMP.clear(); M.AMP.update({'R': 0.03, 'W': 0.2})
            r = M.run(rj, mu, umax, 'meas', rule, True, targets=(f0 / 10 * 10,), L3=L3, runfile=run)
            d = r[f0]
            n, dg = d['entries'] * OV, d['digits'] * OV
            pg = (dg + 1.5 * n) / (79 * 121 * 0.86)
            row.append((tag, n, dg, pg, d['maxdeg']))
        out['%s N=%d' % (case, N)] = row
        print('%s N = %d: worst %.2f M entries, %.1f digits/entry, %5.0f pages, degrees %s | expected %.2f M entries, %5.0f pages'
              % (case, N, row[0][1] / 1e6, row[0][2] / row[0][1], row[0][3], row[0][4], row[1][1] / 1e6, row[1][3]), flush=True)
json.dump(out, open('levels_scale_%s.json' % '_'.join(sys.argv[1:]), 'w'), indent=1)
