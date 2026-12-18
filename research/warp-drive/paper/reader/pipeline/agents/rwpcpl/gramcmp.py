"""R-WP-CPL: the couplings with cpl.gram_top and with the corrected one, on the test boxes of prec2 (seed 1, centre
(-0.03,-0.27,-0.9), k = 4,8,12,16) and of one precv point; prints both and the shortfall of the old radius."""
import sys, os, json, time, numpy as np
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(R, 'orig', 'code')); sys.path.insert(0, os.path.join(R, 'orig', 'code', 'eng'))
import cpl, tmk as TK, cells as CL
sys.path.insert(0, R)
import gramfix
TK.set_order(3)
g = 2.0 ** -24
pts = [(1, (-0.03, -0.27, -0.9), [4, 8, 12, 16], ['1A']), (2, (-0.819645, -0.248, -0.5), [8, 10, 12], ['2A'])]
res = []
for seed, cen, ks, cases in pts:
    c = np.round(np.array(cen) / g) * g
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c] for k in ks])
    bg = CL.Background(seed)
    old = cpl.gram_top
    t0 = time.process_time()
    r0 = cpl.cell_quantities(bg, bx, cases, N=4, mmax=3, want=('M',), batch=8)
    t1 = time.process_time()
    gramfix.LOG.clear()
    cpl.gram_top = gramfix.gram_top_fixed
    r1 = cpl.cell_quantities(bg, bx, cases, N=4, mmax=3, want=('M',), batch=8)
    cpl.gram_top = old
    t2 = time.process_time()
    keys = [k for k in r0 if k.startswith('M_')]
    for k in keys:
        a, b = np.asarray(r0[k]), np.asarray(r1[k])
        print('seed %d %-8s old %s  fixed %s  rel %s' % (seed, k, np.array2string(a, precision=9), np.array2string(b, precision=9),
              np.array2string((b - a) / a, precision=3)), flush=True)
    ms = max(d['max_short_rel'] for d in gramfix.LOG); ns = sum(d['n_short'] for d in gramfix.LOG)
    print('seed %d: gram calls %d, entries where old radius < valid: %d, max shortfall rel to |G| bound %.3e; cpu old %.1f fixed %.1f'
          % (seed, len(gramfix.LOG), ns, ms, t1 - t0, t2 - t1), flush=True)
    res.append(dict(seed=seed, ks=ks, old={k: np.asarray(r0[k]).tolist() for k in keys}, fixed={k: np.asarray(r1[k]).tolist() for k in keys},
                    log=gramfix.LOG[:]))
json.dump(res, open(os.path.join(R, 'logs', 'gramcmp.json'), 'w'))
