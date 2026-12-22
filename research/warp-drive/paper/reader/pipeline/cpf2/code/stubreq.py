"""from cmpstub/cmpstub2 logs: r = true F_(0,kappa) / the stub's input (FLOAT) and the excess an enclosure may carry
and still be within 0.199 % of the stub, eps = 1.00199 / r - 1, per node.  usage: stubreq.py LOG [LOG ...]"""
import sys, json
import numpy as np
Q = [('rp', 'F_0_p'), ('rm', 'F_0_m'), ('rpar', 'F_0_par'), ('r0', 'F_0_0')]
for fn in sys.argv[1:]:
    L = [l for l in open(fn).read().splitlines() if l.startswith('{')]
    if not L:
        print(fn, 'no result'); continue
    d = json.loads(L[0]); rows = d['rows']
    print('%s: %d nodes, %.1f CPU-s' % (fn.split('/')[-1], len(rows), d['cpu']))
    for key, nm in Q:
        r = np.array([row[key] for row in rows]); eps = 1.00199 / r - 1
        i = int(np.argmax(r))
        print('  %-8s r: min %.4f median %.4f max %.5f | eps_req: min %.3f%% (u %.3f v %.3f x %.3f) | nodes eps<0.5%%: %d, <1%%: %d, <5%%: %d' % (
            nm, r.min(), np.median(r), r.max(), 100 * eps.min(), rows[i]['u'], rows[i]['v'], rows[i]['x'],
            int((eps < 0.005).sum()), int((eps < 0.01).sum()), int((eps < 0.05).sum())))
