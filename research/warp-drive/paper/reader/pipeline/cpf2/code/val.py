"""WP-CPF validation: TMK upper ends (cpfp, the point route) on cells of half-width 2^-k around dyadic centres, and the
independent float (ffloat.py) at points inside them: the centre (inside every level) and the four corners of a half-cube
design at +-0.9 h of each level ('all') or of the coarsest only ('coarse').
usage: val.py OUT SEED MMAX_TMK MMAX_FLOAT KS CORNERS "t,s;t,s;.." "x1,x2,.."   (KS like 6,8,10; CORNERS all|coarse)
env VAL_FULL=1: the corners are the cell's own eight corners (+-1.0 h, every sign pattern; a cell is closed, so they are
in it), where the supremum of a function close to linear over the box sits.  env VAL_TMK_FROM=FILE: take the TMK upper
ends from an earlier val.py output with the same cells (they are deterministic) and compute only the float.  env VAL_FLOAT_FROM=FILE: the float values from an
earlier output at the same points (the TMK is recomputed)."""
import sys, os, time, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memguard, cpfp, ffloat, tmk as TK, cells as CL
TK.set_order(int(os.environ.get('CPF_K', '3')))
cpfp.cpf.DIAG = True                              # record both bounds per family (F_m_k_g, F_m_k_v)
out, seed, mt, mf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
ks = [int(k) for k in sys.argv[5].split(',')]; corners = sys.argv[6]
tss = [tuple(float(v) for v in p.split(',')) for p in sys.argv[7].split(';')]
xs = [float(v) for v in sys.argv[8].split(',')]
cen = [(t, s, x) for (t, s) in tss for x in xs]
cells = [(c, k) for c in cen for k in ks]
bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c] for (c, k) in cells])
res = dict(seed=seed, mt=mt, mf=mf, ks=ks, corners=corners, cells=[dict(c=c, k=k) for (c, k) in cells])
bg = CL.Background(seed)
tm = {}
if os.environ.get('VAL_TMK_FROM'):
    R0 = json.load(open(os.environ['VAL_TMK_FROM']))
    assert R0['cells'] == json.loads(json.dumps(res['cells'])) and R0['seed'] == seed and R0['mt'] == mt, 'VAL_TMK_FROM: other cells'
    for key in ('tmk', 'tmk_cpu', 'tmk_timing', 'vmhwm_tmk'):
        res[key] = R0[key]
    res['tmk_from'] = os.environ['VAL_TMK_FROM']
else:
    c0 = time.process_time()
    r = cpfp.cell_F(bg, bx, mmax=mt, batch=8, timing=tm)
    res['tmk_cpu'] = time.process_time() - c0; res['tmk_timing'] = tm
    res['tmk'] = {k: v.tolist() for k, v in r.items()}
    res['vmhwm_tmk'] = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])
json.dump(res, open(out, 'w'))
D = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
FULL = os.environ.get('VAL_FULL') == '1'
if FULL:
    D = [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]
res['full'] = FULL
XC = 2.0 ** -int(os.environ.get('VAL_XCLAMP_J', '30'))   # the float's coordinate route breaks down within 2^-26 of the axis (axprobe.py)
res['xclamp'] = XC
# points: the centre and the half-cube corners at +-0.9 h of every level (m = 0, cheap) or of the coarsest level only
# (m <= MMAX_FLOAT); a point's values are merged over the two float calls
pts = []; owner = []; mlev = []
for ic, c in enumerate(cen):
    pts.append(c); owner.append((ic, None, 'centre')); mlev.append(mf)
    for k in ks:
        h = (1.0 if FULL else 0.9) * 2.0 ** -k
        for d in D:
            q = [ci + h * di for ci, di in zip(c, d)]
            q[2] = min(max(q[2], -1 + XC), 1 - XC)     # a corner on x = +-1 is taken XC inside (env VAL_XCLAMP_J, default 30)
            pts.append(tuple(q)); owner.append((ic, k, d))
            mlev.append(mf if (corners == 'all' or k == min(ks)) else 0)
c0 = time.process_time()
vals = [dict() for _ in pts]
if os.environ.get('VAL_FLOAT_FROM'):              # the float values at the same points from an earlier run
    R1 = json.load(open(os.environ['VAL_FLOAT_FROM']))
    assert [tuple(f['p']) for f in R1['float']] == [tuple(p) for p in pts], 'VAL_FLOAT_FROM: other points'
    vals = [f['vals'] for f in R1['float']]; mlev = []
    res['float_from'] = os.environ['VAL_FLOAT_FROM']
for mm in sorted(set(mlev)):
    sel = [i for i, m in enumerate(mlev) if m == mm]
    fl = ffloat.point_F(seed, [pts[i] for i in sel], mm)
    for j, i in enumerate(sel):
        vals[i].update({k: v for k, v in fl['%d_0' % j].items() if k.startswith(('F_', 'FD_'))})
res['float_cpu'] = time.process_time() - c0
res['float'] = [dict(p=p, owner=[o[0], o[1], o[2] if isinstance(o[2], str) else list(o[2])], vals=v) for p, o, v in zip(pts, owner, vals)]
res['vmhwm'] = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])
json.dump(res, open(out, 'w'))
print('done', out, res['tmk_cpu'], res['float_cpu'])
