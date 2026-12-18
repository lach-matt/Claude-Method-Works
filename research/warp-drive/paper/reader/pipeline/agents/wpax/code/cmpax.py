"""WP-AX: the true couplings (axfloat, FLOAT) against WPF's stub (the evaluator's al arrays, FLOAT) at the evaluator's own
nodes: near the cell where W is attained (WP-Z's re-run of WPF), near v = 1/2, and at random nodes, across x.
usage: cmpax.py SEED DOM NW NV NR RNG MMAX NGRID OUT.jsonl     (one JSON line per node, appended)
       cmpax.py SEED DOM nodes 'TAG:i,j,k;...' MMAX NGRID OUT.jsonl   (explicit nodes: u index i, v index j, x index k)"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__))
SCR = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
WPFX = SCR + '/wpax/wpfx'
sys.path.insert(0, HERE)
import numpy as np
import axfloat as AX
sys.path.insert(0, WPFX); sys.path.insert(0, WPFX + '/pb')
from wprov import NodeStub, dump_paths
import progx as PXF
sys.path.append(WPFX + '/g0')
import sources as S0

seed, dom = int(sys.argv[1]), sys.argv[2]
EXPLICIT = sys.argv[3] == 'nodes'
if EXPLICIT:     # cmpax.py SEED DOM nodes 'TAG:i,j,k;TAG:i,j,k' MMAX NGRID OUT.jsonl   (explicit evaluator nodes)
    nodes_arg, mmax, ngrid, outf = sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
    nw = nv = nr = 0; rs = 0
else:
    nw, nv, nr, rs, mmax, ngrid, outf = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
st = NodeStub(dump_paths(seed, dom)[0])
uu = np.asarray(st.sg['g_uu'], float); vv = np.asarray(st.sg['g_vv'], float); xg = PXF.egrid()[2]
nu, nvv, nx = len(uu), len(vv), len(xg)
ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
tt = (np.arcsinh((uu + 1) / ch.a) - ch.xa) / ch.h - 1
ss = (2 * vv - (ch.va + ch.vb)) / (ch.vb - ch.va)
W = json.load(open(SCR + '/wpz/wpf/out/wpfrun_s%d_%s.json' % (seed, dom)))
bx = np.array(W['at_W_box'])
rng = np.random.default_rng(rs)
sel = []
# nodes nearest the W cell's centre in (t, sigma), at x nodes nearest the cell and spread over x
tc, sc, xc = bx.mean(1)
it = np.argsort(np.abs(tt - tc))[:2]; js = np.argsort(np.abs(ss - sc))[:2]
kx = [int(np.argmin(np.abs(xg - xc)))] + list(rng.choice(nx, size=max(nw - 1, 0), replace=False))
for k in kx[:nw]:
    sel.append(('W', int(it[0]), int(js[0]), int(k)))
# near v = 1/2: the smallest sigma node, t at the W cell and at a random node, x spread
j0 = int(np.argmin(ss))
for q in range(nv):
    sel.append(('v12', int(it[0]) if q % 2 == 0 else int(rng.integers(0, nu)), j0, int(rng.integers(0, nx))))
for q in range(nr):
    sel.append(('rand', int(rng.integers(0, nu)), int(rng.integers(0, nvv)), int(rng.integers(0, nx))))
if EXPLICIT:
    sel = []
    for item in nodes_arg.split(';'):
        tg, ijk = item.split(':'); i_, j_, k_ = (int(v) for v in ijk.split(','))
        sel.append((tg, i_, j_, k_))
A = st.A()
for tag, i, j, k in sel:
    n = (i * nvv + j) * nx + k
    pt = (float(tt[i]), float(ss[j]), float(xg[k]))
    c0 = time.process_time()
    r = AX.point_ax(seed, pt, mmax, ngrid)
    stub = {'%d%d' % (a, b): float(A[a][b][n]) for a in range(1, st.N) for b in range(a + 1)}
    row = dict(case=[seed, dom], tag=tag, node=[i, j, k], u=float(uu[i]), v=float(vv[j]), pt=pt, stub=stub,
               stubM=float(st.M()[n]), **{k_: r[k_] for k_ in r if k_ not in ('point', 'cpu')})
    row['cpu'] = time.process_time() - c0
    open(outf, 'a').write(json.dumps(row, default=float) + '\n')
    print(tag, pt, 'cpu %.1f' % row['cpu'], flush=True)
