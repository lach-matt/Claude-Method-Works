"""WP-CPF2 (B): the split measured on the production background near v = 1/2 (sigma = -1).
Leaves of the store's level-5 shape in tB2b's element (2, 1) (level-0 cell bisected five times along every axis, as the
refinement does), at the t leaf holding T and the sigma leaf at -1, for each x target; per leaf and split (ns, nt) the
upper ends of the m <= MMAX quantities (cpfq.cell_F on the sub-boxes, largest over them: cpfsplit.split_max) and the
CPU; FLOAT: the engine's centre values (cell_F centres=True: no enclosure) at a 3 x 3 x 3 grid of the leaf's points
(corners, edge and face midpoints, centre), on boxes of half-width 2^-30 inside the leaf, x kept 2^-16 inside the axis x = +-1 (as WP-CPF placed its float points).  The excess U / max FLOAT - 1
over-estimates the true inflation (the true sup is >= the largest sample).
env SPLITMEAS_L0=L00.npz SPLITMEAS_ELEM=a,b take the level-0 plan of another store (read only) and one element.
usage: splitmeas.py RUN OUT.json MMAX "x1,x2,.." "ns,nt;ns,nt;.." [T=0.7442] [TLEV=5] [NPT=27|9|1] [SIGMA=-1]"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pbg
import numpy as np
import memguard, cpfq, cpfsplit, tmk as TK
run, out, mmax = sys.argv[1], sys.argv[2], int(sys.argv[3])
XT = [float(v) for v in sys.argv[4].split(',')]
VAR = [tuple(int(a) for a in p.split(',')) for p in sys.argv[5].split(';')]
T = float(sys.argv[6]) if len(sys.argv) > 6 else 0.7442
TLEV = int(sys.argv[7]) if len(sys.argv) > 7 else 5
NPT = int(sys.argv[8]) if len(sys.argv) > 8 else 27
SIG = float(sys.argv[9]) if len(sys.argv) > 9 else -1.0
Z0 = np.load(os.environ.get('SPLITMEAS_L0') or os.path.join(run, 'levels', 'L00.npz'))   # another store's level-0 plan, read only
B0, E0 = Z0['box'], Z0['elem']
if os.environ.get('SPLITMEAS_ELEM'):                                     # one element of it, e.g. "2,2"
    _w = [int(a) for a in os.environ['SPLITMEAS_ELEM'].split(',')]
    _k = (E0[:, 0] == _w[0]) & (E0[:, 1] == _w[1])
    B0, E0 = B0[_k], E0[_k]
elem = E0[0]
bg, cfg = pbg.store_bg(run, elem)
TK.set_order(cfg['K'])


def bisect(lo, hi, v, k):
    for _ in range(k):
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if v < m else (m, hi)
    return lo, hi


def leaf(t, s, x, tlev=5, lev=5):
    B = B0
    i = [j for j in range(len(B)) if B[j, 0, 0] <= t <= B[j, 0, 1] and B[j, 1, 0] <= s <= B[j, 1, 1] and B[j, 2, 0] <= x <= B[j, 2, 1]][0]
    b = B[i]
    return np.array([bisect(b[0, 0], b[0, 1], t, tlev), bisect(b[1, 0], b[1, 1], s, lev), bisect(b[2, 0], b[2, 1], x, lev)])


def float_pts(b, npt):
    if npt == 27:
        g = [(lo, 0.5 * (lo + hi), hi) for lo, hi in b]
        P = list(itertools.product(*g))
    elif npt == 1:
        P = [tuple(0.5 * (lo + hi) for lo, hi in b)]
    else:                                                    # corners and centre
        P = list(itertools.product(*[(lo, hi) for lo, hi in b])) + [tuple(0.5 * (lo + hi) for lo, hi in b)]
    e = 2.0 ** -30
    bx = []
    for p in P:
        q = []
        for a, (lo, hi) in enumerate(b):
            c = min(max(p[a], lo + e), hi - e)
            if a == 2:                                       # 2^-16 inside the axis, as WP-CPF's float points
                c = min(max(c, -1 + 2.0 ** -16), 1 - 2.0 ** -16)
            q.append([c - e, c + e])
        bx.append(q)
    return P, np.array(bx)


res = dict(run=run, elem=elem.tolist(), T=T, tlev=TLEV, mmax=mmax, sigma=SIG, leaves=[])
if os.path.exists(out):
    res = json.load(open(out))
res['complete'] = 0
done = {round(l['x'], 9) for l in res['leaves']}
for x in XT:
    if round(x, 9) in done:
        continue
    b = leaf(T, SIG, x, TLEV)
    r = dict(x=x, box=b.tolist(), halfwidth_log2=[float(np.log2(0.5 * (hi - lo))) for lo, hi in b], var={},
             v_lo=float(cpfsplit.vlow(b[None], [elem], cfg['mode'])[0]), npt=NPT)
    P, fb = float_pts(b, NPT)
    c0 = time.process_time()
    fv = cpfq.cell_F(bg, fb, mmax=mmax, batch=8, centres=True)
    r['cpu_float'] = time.process_time() - c0
    r['float_max'] = {k: float(np.max(v)) for k, v in fv.items()}
    r['float_argmax'] = {k: [float(a) for a in P[int(np.argmax(v))]] for k, v in fv.items()}
    for ns, nt in VAR:
        c0 = time.process_time()
        u, nsub = cpfsplit.split_max(lambda sb: cpfq.cell_F(bg, sb, mmax=mmax, batch=8), b[None], np.array([ns]), np.array([nt]))
        cpu = time.process_time() - c0
        r['var']['%d,%d' % (ns, nt)] = dict(nsub=nsub, cpu=cpu, U={k: float(v[0]) for k, v in u.items()},
                                           excess_pct={k: 100.0 * (float(v[0]) / r['float_max'][k] - 1) for k, v in u.items()})
        print('x %.4f (%d,%d) cpu %.1f  ' % (x, ns, nt, cpu) + '  '.join('%s %.3f%%' % (k, e) for k, e in r['var']['%d,%d' % (ns, nt)]['excess_pct'].items() if k.startswith('F') and k.endswith(('_0', '_p', '_m', 'par')) or k.startswith('FD')), flush=True)
    hw = [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0]
    r['vmhwm_kB'] = int(hw)
    res['leaves'].append(r)
    json.dump(res, open(out, 'w'), indent=1)
res['complete'] = 1
json.dump(res, open(out, 'w'), indent=1)
print('done')
