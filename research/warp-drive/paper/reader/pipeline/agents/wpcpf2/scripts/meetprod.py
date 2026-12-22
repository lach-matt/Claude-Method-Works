"""WP-CPF2 (C): does a parent's value bind its children through the meet, on the production background?
A chain of cells from a level-0 cell of the store down to level LMAX (each level's cell the child holding the point P),
and at every level all 8 children of the chain's cell (bisection in t, sigma, x): the fast route's upper ends at m <= MMAX
for the chain cells and the children; per child and quantity, raw / parent (> 1: the parent binds).
usage: meetprod.py RUN OUT.json MMAX LMAX t,s,x [MMAXCHILD]"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pbg
import numpy as np
import memguard, cpfq, tmk as TK
run, out, mmax, lmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
P = [float(v) for v in sys.argv[5].split(',')]
mch = int(sys.argv[6]) if len(sys.argv) > 6 else mmax
Z0 = np.load(os.path.join(run, 'levels', 'L00.npz'))
bg, cfg = pbg.store_bg(run, Z0['elem'][0])
TK.set_order(cfg['K'])
B = Z0['box']
i0 = [j for j in range(len(B)) if all(B[j, a, 0] <= P[a] <= B[j, a, 1] for a in range(3))][0]


def kids(b):
    m = 0.5 * (b[:, 0] + b[:, 1])
    out = []
    for h in itertools.product((0, 1), repeat=3):
        out.append([[b[a, 0], m[a]] if h[a] == 0 else [m[a], b[a, 1]] for a in range(3)])
    return np.array(out)


res = dict(run=run, P=P, mmax=mmax, levels=[], complete=0)
cell = B[i0].copy()
c0 = time.process_time()
U = cpfq.cell_F(bg, cell[None], mmax=mmax, batch=1)
res['levels'].append(dict(level=0, box=cell.tolist(), U={k: float(v[0]) for k, v in U.items()}, cpu=time.process_time() - c0))
for L in range(1, lmax + 1):
    K = kids(cell)
    c0 = time.process_time()
    UK = cpfq.cell_F(bg, K, mmax=min(mch, mmax), batch=1)
    cpu = time.process_time() - c0
    par = res['levels'][-1]['U']
    ratio = {k: [float(v[j] / par[k]) for j in range(8)] for k, v in UK.items()}
    binds = {k: int(sum(r > 1 for r in v)) for k, v in ratio.items()}
    j = [jj for jj in range(8) if all(K[jj, a, 0] <= P[a] <= K[jj, a, 1] for a in range(3))][0]
    cell = K[j]
    res['levels'].append(dict(level=L, box=cell.tolist(), U={k: float(v[j]) for k, v in UK.items()}, cpu=cpu,
                              ratio_raw_over_parent=ratio, parent_binds=binds,
                              max_ratio={k: max(v) for k, v in ratio.items()}))
    print('L%d cpu %.1f  binds %s  max ratio %s' % (L, cpu, {k: v for k, v in binds.items() if v},
                                                  {k: round(v, 4) for k, v in res['levels'][-1]['max_ratio'].items() if k.endswith('_0')}), flush=True)
    json.dump(res, open(out, 'w'), indent=1)
res['complete'] = 1
json.dump(res, open(out, 'w'), indent=1)
print('done')
