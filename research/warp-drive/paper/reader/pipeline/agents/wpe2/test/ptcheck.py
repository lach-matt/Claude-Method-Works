"""check of the driver on one cell: near-point values (boxes of half-width 2^-20 around points of the cell, computed by the
same cpl/cpf on the same production background) must lie inside the assembled ends of the x piece they fall in.  The
points are mapped from (u, v) to the element chart here, independently of e2's planning (floats: xi = asinh((u + 1)/A),
t = (xi - m)/h, sigma = (v - mv)/hv with prodbg's element boxes).  Also prints the stub's (WPE's evaluator, interpolated)
values at the same (u, v), max over its x nodes, for comparison (FLOAT).
  ptcheck.py RUN [LEVEL]"""
import os, sys, json, math
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
CODE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
sys.path.insert(0, CODE)
import e2

run = os.path.abspath(sys.argv[1]); lev = int(sys.argv[2]) if len(sys.argv) > 2 else 0
cfg = json.load(open(os.path.join(run, 'config.json')))
A = np.load(os.path.join(run, e2.lname(lev), 'assembled.npz'))
u0, u1, v0, v1 = (float(x) for x in A['cellbox'][0])
xs = np.asarray(np.load(os.path.join(run, e2.lname(lev), 'plan.npz'))['xs'], float)
H = 2.0 ** -20
pts = [(0.5, 0.5), (0.02, 0.02), (0.98, 0.02), (0.02, 0.98), (0.98, 0.98)]
KX = [0, 5, 10, 15]


def chart(u, v):
    xi = math.asinh((u + 1) * 500.0)
    i = 1 if xi < -8.01 else 2
    j = 1 if v < 2 else 2
    xl, xh = (float(a) for a in e2.XI_BOX[i - 1]); vl, vh = (float(a) for a in e2.V_BOX[j - 1])
    return (i, j), (xi - (xl + xh) / 2) / ((xh - xl) / 2), (v - (vl + vh) / 2) / ((vh - vl) / 2)


boxes, where, el0 = [], [], None
for a, b in pts:
    u, v = u0 + a * (u1 - u0), v0 + b * (v1 - v0)
    el, t, s = chart(u, v)
    el0 = el0 or el
    assert el == el0, 'the points of this check must lie in one element'
    for k in KX:
        x = 0.5 * (xs[k] + xs[k + 1])
        boxes.append([[t - H, t + H], [s - H, s + H], [x - H, x + H]]); where.append((u, v, k))
boxes = np.array(boxes)
case = e2.prod_case(cfg, 'cpl0'); bg = case.bg(*el0)
fine, _ = e2.run_cpl(bg, boxes, ('B',), 0, 16, cfg['vmode'])
sel = [i for i, (_, _, k) in enumerate(where) if k in (0, 10)]
mres, _ = e2.run_cpl(bg, boxes[sel], ('M',), 3, 16, cfg['vmode'])
casef = e2.prod_case(cfg, 'cpf0'); bgf = casef.bg(*el0)
fres, _ = e2.run_cpf(bgf, boxes[sel[:1]], 3, 1)
out = dict(element=el0, points=where, checks=[], worst={})
for name in e2.R2_UP + e2.R2_LO:
    kind, key = e2.r2_source(name)
    if kind == 'zero':
        continue
    src, idx = {'fine': (fine, range(len(boxes))), 'M': (mres, sel), 'F': (fres, sel[:1])}[kind]
    if key not in src:
        continue
    for jj, i in enumerate(idx):
        val = float(src[key][jj]); k = where[i][2]; end = float(A[name][0, k])
        up = name in e2.R2_UP
        ok = (val <= end) if up else (val >= end)
        out['checks'].append((name, i, k, val, end, bool(ok)))
        r = val / end if end else float('nan')
        w = out['worst'].get(name)
        if w is None or (up and r > w[0]) or (not up and r < w[0]):
            out['worst'][name] = (r, val, end, k)
nbad = sum(1 for c in out['checks'] if not c[5])
print('element', el0, 'near-point boxes', len(boxes), 'checks', len(out['checks']), 'outside the assembled ends', nbad)
for nm, (r, val, end, k) in out['worst'].items():
    print('%-7s worst point/end %.4f  (point %.6g, end %.6g, piece %d)' % (nm, r, val, end, k))
# the stub at the same (u, v): max over its x nodes (FLOAT)
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek')
import wk
Z = wk.load('1A'); P, _ = wk.provider('1A', Z=Z)
pu = np.array([w[0] for w in where[::len(KX)]]); pv = np.array([w[1] for w in where[::len(KX)]])
S = wk.interp_points(P, pu, pv)
stub = {}
for nm in ('B_0_0', 'B_1_1', 'B_0_3', 'B_2_3', 'sqcO3', 'H_1', 'H_2', 'Eo_0', 'Ei_3'):
    if nm in S:
        mine = [float(src_v) for (n2, i, k, src_v, end, ok) in out['checks'] if n2 == nm]
        stub[nm] = dict(stub_max_over_points_and_x=float(np.max(S[nm])) if nm in e2.R2_UP else float(np.min(S[nm])),
                        ours_points_max=max(mine) if nm in e2.R2_UP else min(mine))
        print('%-7s stub (interpolated, over the 5 points and its x nodes) %.6g   ours near-point %.6g' % (
            nm, stub[nm]['stub_max_over_points_and_x'], stub[nm]['ours_points_max']))
out['stub'] = stub
e2.atomic_json(os.path.join(run, e2.lname(lev), 'ptcheck.json'), out)
sys.exit(1 if nbad else 0)
