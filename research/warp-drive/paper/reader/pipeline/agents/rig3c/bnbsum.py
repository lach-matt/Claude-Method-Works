"""RIG-COND: summary of bnbfull_*.json (final enclosure, cells, time, the lower-bound point in (u, v, x))."""
import sys, json, numpy as np
sys.path.insert(0, '../g0')
import cells as CL
ch = CL.CHART
for fn in sys.argv[1:]:
    r = json.load(open(fn)); L = r['levels'][-1]
    p = L['point']
    up = ch.u_of_t(p[0]); vp = ch.v_of_s(p[1])
    b = np.array(L['argmax_upper_box'])
    print('%-28s [%.6f, %.6f] gap %.4f | %d cells computed (%d final, %d dropped) | %.0f s | levels %d | point u %.5f v %.4f x %+.5f | max-upper cell u [%.4f, %.4f] v [%.3f, %.3f] x [%+.4f, %+.4f]'
          % (fn.replace('bnbfull_', '').replace('.json', ''), r['lower'], r['upper'], r['gap'], r['computed'], L['cells'], L['dropped'], r['total_s'],
             len(r['levels']) - 1, up, vp, p[2], ch.u_of_t(b[0, 0]), ch.u_of_t(b[0, 1]), ch.v_of_s(b[1, 0]), ch.v_of_s(b[1, 1]), b[2, 0], b[2, 1]))
