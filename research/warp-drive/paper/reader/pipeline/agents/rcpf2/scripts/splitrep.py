"""R-WP-CPF2, check 4: the split's budget figures on tB2's production g-hat (prodbg, read only), at leaves of the store's
level-5 shape built as wpd.py refines (each level-0 axis bisected five times at the 2^-24-grid midpoint, wpd.snap_mid).
Per leaf: FLOAT = the engine's centre values (cpfq.cell_F centres=True, no enclosure) on 2^-30 boxes at the 8 corners and
the centre, x kept 2^-16 inside the axis; U for the unsplit leaf, for (4,1,1), and for cpfsplit.counts' own counts at
the recommended setting (aS 10.2, aT 7.35, MAXSUB 16, aX 11), each the largest over sub-boxes (cpfsplit.split_max) and
the module's value min(U_leaf, U_split).  Output: U / max FLOAT - 1 in %.
usage: splitrep.py RUN OUT.json  spec...   spec = I,J,T,SIGMA,X  (a point of the leaf; element (I, J))"""
import sys, os, json, time, itertools, math
CODE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
for p in (os.path.join(CODE, 'eng'), CODE):
    sys.path.insert(0, p)
import numpy as np
import memguard, cpfq, cpfsplit, tmk as TK
import prodbg as PB

run, out = sys.argv[1], sys.argv[2]
specs = [a.split(',') for a in sys.argv[3:]]
cfg = json.load(open(os.path.join(run, 'config.json')))
case = PB.Case(os.path.join(cfg['case_dir'], 'case.txt'), cfg['cfg'], cfg['layout'],
               digests=os.path.join(cfg['case_dir'], 'digests.txt'), npz=os.path.join(run, 'case_cache.npz'),
               store=os.path.join(run, 'blocks'))
TK.set_order(cfg['K'])
L0 = np.load(os.environ.get('L0', os.path.join(run, 'levels', 'L00.npz')))   # a level-0 plan of layout 1A (read only)
G24 = 2.0 ** -24


def snap_mid(lo, hi):
    m = math.floor(0.5 * (lo + hi) / G24) * G24
    assert lo < m < hi
    return m


def leaf(i, j, t, s, x, lev=5):
    B, E = L0['box'], L0['elem']
    k = [q for q in range(len(B)) if E[q, 0] == i and E[q, 1] == j and B[q, 0, 0] <= t <= B[q, 0, 1]
         and B[q, 1, 0] <= s <= B[q, 1, 1] and B[q, 2, 0] <= x <= B[q, 2, 1]][0]
    b = B[k].copy()
    for a, v in enumerate((t, s, x)):
        lo, hi = b[a]
        for _ in range(lev):
            m = snap_mid(lo, hi)
            lo, hi = (lo, m) if v < m else (m, hi)
        b[a] = (lo, hi)
    return b


def float_pts(b):
    P = list(itertools.product(*[(lo, hi) for lo, hi in b])) + [tuple(0.5 * (lo + hi) for lo, hi in b)]
    e = 2.0 ** -30
    bx = []
    for p in P:
        q = []
        for a, (lo, hi) in enumerate(b):
            c = min(max(p[a], lo + e), hi - e)
            if a == 2:
                c = min(max(c, -1 + 2.0 ** -16), 1 - 2.0 ** -16)
            q.append([c - e, c + e])
        bx.append(q)
    return P, np.array(bx)


KEYS = ('F_0_0', 'F_0_m', 'F_0_par', 'FD_0', 'F_0_p')
res = dict(run=run, leaves=[])
for sp in specs:
    i, j = int(sp[0]), int(sp[1]); t, s, x = float(sp[2]), float(sp[3]), float(sp[4])
    bg = case.bg(i, j)
    b = leaf(i, j, t, s, x)
    r = dict(elem=[i, j], point=[t, s, x], box=b.tolist(), hw_log2=[float(np.log2(0.5 * (hi - lo))) for lo, hi in b],
             v_lo=float(cpfsplit.vlow(b[None], np.array([[i, j]]), cfg['mode'])[0]), axis=bool(cpfsplit.at_axis(b[None])[0]))
    P, fb = float_pts(b)
    c0 = time.process_time()
    fv = cpfq.cell_F(bg, fb, mmax=0, batch=9, centres=True)
    r['cpu_float'] = time.process_time() - c0
    fmax = {k: float(np.max(fv[k])) for k in KEYS}
    r['float_max'] = fmax
    r['float_argmax_F00'] = [float(a) for a in P[int(np.argmax(fv['F_0_0']))]]
    cs, ct, cx = cpfsplit.counts(b[None], 10.2, 7.35, 16, win=np.array([True]), aX=11.0)
    variants = [(1, 1, 1), (4, 1, 1), (int(cs[0]), int(ct[0]), int(cx[0]))]
    r['module_counts'] = list(variants[-1])
    r['var'] = {}
    U1 = None
    for v in dict.fromkeys(variants):
        c0 = time.process_time()
        if v == (1, 1, 1):
            u = {k: float(w[0]) for k, w in cpfq.cell_F(bg, b[None], mmax=0, batch=1).items()}
            nsub = 1
        else:
            uu, nsub = cpfsplit.split_max(lambda sb: cpfq.cell_F(bg, sb, mmax=0, batch=8), b[None], np.array([v[0]]),
                                          np.array([v[1]]), np.array([v[2]]))
            u = {k: float(w[0]) for k, w in uu.items()}
        cpu = time.process_time() - c0
        if v == (1, 1, 1):
            U1 = u
        mod = {k: min(U1[k], u[k]) for k in KEYS}
        r['var']['%d,%d,%d' % v] = dict(nsub=nsub, cpu=cpu, excess_pct={k: 100 * (u[k] / fmax[k] - 1) for k in KEYS},
                                        module_excess_pct={k: 100 * (mod[k] / fmax[k] - 1) for k in KEYS})
        print('elem %d,%d pt (%.4f, %.4f, %.4f) v_lo %.4f axis %s %s: cpu %.1f  F_0_0 %.3f%% (module %.3f%%)  F_0_m %.3f%%  F_0_par %.3f%%  FD_0 %.3f%%  F_0_p %.1f%%'
              % (i, j, t, s, x, r['v_lo'], r['axis'], v, cpu, r['var']['%d,%d,%d' % v]['excess_pct']['F_0_0'],
                 r['var']['%d,%d,%d' % v]['module_excess_pct']['F_0_0'], r['var']['%d,%d,%d' % v]['excess_pct']['F_0_m'],
                 r['var']['%d,%d,%d' % v]['excess_pct']['F_0_par'], r['var']['%d,%d,%d' % v]['excess_pct']['FD_0'],
                 r['var']['%d,%d,%d' % v]['excess_pct']['F_0_p']), flush=True)
    print('   leaf', b.tolist(), 'hw log2', ['%.3f' % h for h in r['hw_log2']], 'float max F_0_0 %.10g at' % fmax['F_0_0'], r['float_argmax_F00'], flush=True)
    r['vmhwm_kB'] = int([l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0])
    res['leaves'].append(r)
    json.dump(res, open(out, 'w'), indent=1)
print('done')
