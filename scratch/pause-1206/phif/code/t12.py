"""width study: nested cells with a common corner at a node, from a thin cell (2^-24) to the level-0 size, one batch
per node; mu = 1, k <= 3, method tm nb 4.  The thin cell's number is the node's value up to the phase boxes, so the
ratio cell/thin is the loss of the cell's width.  usage: t12.py seed lay i j U v x0 sx [out.json]
(sx = +1: the cells grow from x0 toward +x; the (t, sigma) corner is the node, the cells grown into the element)"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import CL
seed = int(sys.argv[1]); lay = sys.argv[2]; i, j = int(sys.argv[3]), int(sys.argv[4])
U, v, x0, sx = float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8])
outp = sys.argv[9] if len(sys.argv) > 9 else 'out/t12.json'
bg = CL.Background(seed)
g24 = 2.0 ** -24
t = PH.xi_to_t(math.asinh((U + 1.0) / CL.CHART.a)); s = PH.v_to_s(v)
t = round(t / g24) * g24; s = round(s / g24) * g24
ua, ub = PH.LAY[lay]['use'][i]; va, vb = PH.VUSE[j]
dt = -1 if t > 0.5 * (PH.xi_to_t(ua) + PH.xi_to_t(ub)) else 1           # grow into the element
ds = -1 if s > 0.5 * (PH.v_to_s(va) + PH.v_to_s(vb)) else 1
hs = {'thin': (g24, g24, g24)}
for e in (4, 5, 6, 7):
    hs['iso%d' % e] = (2.0 ** -e, 2.0 ** -e, 2.0 ** -e)
hs['x4ts7'] = (2.0 ** -7, 2.0 ** -7, 2.0 ** -4); hs['t4'] = (2.0 ** -4, 2.0 ** -7, 2.0 ** -7); hs['s4'] = (2.0 ** -7, 2.0 ** -4, 2.0 ** -7)
names = list(hs)
cells = []
for nm in names:
    ht, hs_, hx = hs[nm]
    cells.append([sorted([t, t + dt * 2 * ht]), sorted([s, s + ds * 2 * hs_]), sorted([x0, x0 + sx * 2 * hx])])
cells = np.array(cells)
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY[lay]['h'][i], PH.HV[j], 1.0, 3, 0, K=3, method='tm', nb=4)
el = time.time() - T0
side = 'sideA' if x0 + sx * 0.1 < 0 else 'sideB'
print('%d cells %.0f s' % (len(cells), el), {k: round(v_, 1) for k, v_ in tm[side].items()}, flush=True)
res = dict(seed=seed, lay=lay, el=[i, j], node=[U, v, x0], time=el, cells={})
for n, nm in enumerate(names):
    res['cells'][nm] = dict(cell=cells[n].tolist(), Gmax=[float(out[k]['Gmax'][n]) for k in range(4)], Gw=[float(out[k]['Gw'][n]) for k in range(4)])
    print('%-6s' % nm, ' '.join('k%d %9.4g (x%6.2f)' % (k, out[k]['Gmax'][n], out[k]['Gmax'][n] / out[k]['Gmax'][0]) for k in range(4)), flush=True)
json.dump(res, open(outp, 'w'), indent=1)
