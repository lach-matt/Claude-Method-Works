"""RIG-LIE: the full letters (jets of order 5, all ten letters) on cells that contain validation nodes, against the letters
at those nodes (the engine's thin-ball words of val_che.py, through the same triangle bound).  Measures, for the cost
model of task 2, how far a cell's proved upper bound of each letter sits above the letter's value at a point of the cell
(a lower bound of the overestimate is not given: the node is one point of the cell), whether the cell bound contains the
node's lower end (containment), the cost per cell, and k3 on the cell against k3 at the node.
Cells: half-width 2^-E on the grid aligned at (T_START, -1, -1), the one containing the node, kept on the node's chart
side (x <= 0 or x >= 0; a node at x = 0 goes to side A).  Nodes: the NHOT nodes with |x| <= 0.99 of largest k3 at the
node letters, then NRAND more drawn at random from the rest.
usage: tim_node.py SEED DOM K E NHOT NRAND    (nodes from valche_s<SEED>_<dA2|dS15>_N5.npz)  -> timnode_s.._K.._e...json"""
import sys, time, json, ast, resource, numpy as np
seed, dom, Kk, E, NHOT, NRAND = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
sys.argv = ['bnbk3.py', str(seed), dom, 'tmk', str(Kk), '8', '16', '16', '0.01', '0', '--coarse', 'none']
src = open('bnbk3.py').read()
exec(compile(src[:src.index('CNAMES = ')], 'bnbk3_head', 'exec'))
import letters as LT, k3b as KB

nd = 'dA2' if seed == 1 else 'dS15'
Z = np.load('valche_s%d_%s_N5.npz' % (seed, nd))
keys = [ast.literal_eval(k) for k in Z['keys']]
cls = {}
for i, k in enumerate(keys):
    zc, wc = CH.canon(k[1], k[2]); cls.setdefault((k[0], zc, wc), i)


def node_letters(arr):
    def valf(kind, z, w):
        zc, wc = CH.canon(z, w)
        if kind == 'G3' and not w: kind = 'G2'
        i = cls.get((kind, zc, wc))
        if i is None and kind == 'G2':
            i = cls.get(('G3', zc, wc))
        return arr[i]
    return LT.real_bounds(valf, arr.shape[1])


NLhi, NLlo = node_letters(Z['hi']), node_letters(Z['lo'])
tg, sg, xg = Z['tg'], Z['sg'], Z['xg']
P = np.array([[t, s, x] for t in tg for s in sg for x in xg])
assert np.allclose(P[:, 2], Z['xs'])
k3n = KB.k3(NLhi['L'][0], NLhi['L'][1], NLhi['L'][2], NLhi['LR'], NLhi['H'], SB, NU)[0]
ok = np.abs(P[:, 2]) <= 0.99
if dom == 'A':
    ok &= P[:, 0] <= t_end
idx = np.nonzero(ok)[0]
hot = idx[np.argsort(-k3n[idx])][:NHOT]
rest = np.setdiff1d(idx, hot)
rng = np.random.default_rng(17)
pick = np.concatenate([hot, rng.choice(rest, size=min(NRAND, len(rest)), replace=False)]).astype(int)
h = 2.0 ** -E
lo0 = np.array([T_START, -1.0, -1.0]); hi0 = np.array([t_end, 1.0, 1.0])
cells = []
for i in pick:
    c = []
    for a in range(3):
        p = P[i, a]
        j = np.floor((p - lo0[a]) / (2 * h))
        l = lo0[a] + 2 * h * j
        if a == 2 and p == 0.0:
            l = -2 * h
        l = min(max(l, lo0[a]), hi0[a] - 2 * h)
        l, r = float(CL.snap(l)), float(CL.snap(l + 2 * h))
        if a == 0 and r > hi0[0]: r = float(hi0[0])
        assert l <= p <= r, (a, l, p, r)
        c.append([l, r])
    cells.append(c)
cells = np.array(cells)
print('seed %d dom %s K %d h 2^-%d: %d cells (%d hot); node k3 max %.2f' % (seed, dom, Kk, E, len(cells), len(hot), k3n[idx].max()), flush=True)
T0 = time.time()
lt, tm = LT.cell_letters(bg, cells, 5, 'tmk')
T1 = time.time() - T0
kc = KB.k3(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, NU)[0]
rec = dict(seed=seed, dom=dom, K=Kk, e=E, ncell=len(cells), time_s=T1, s_per_cell=T1 / len(cells),
           maxrss_MB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, timing=tm, cells=cells.tolist(),
           nodes=P[pick].tolist(), k3_cell=kc.tolist(), k3_node=k3n[pick].tolist(), letters={})
names = [('L', i, 'L%d' % (i + 1)) for i in range(3)] + [('LR', i, 'LR%d' % i) for i in range(4)] + [('H', i, 'H%d' % i) for i in range(3)]
viol = 0
for key, i, nm in names:
    cu = lt[key][i]; nh = NLhi[key][i][pick]; nl = NLlo[key][i][pick]
    v = int((cu < nl).sum()); viol += v
    r = cu / np.maximum(nh, 1e-300)
    rec['letters'][nm] = dict(cell_up=cu.tolist(), node=nh.tolist(), ratio=r.tolist(), ratio_median=float(np.median(r)),
                              ratio_max=float(np.max(r)), containment_violations=v)
rec['containment_violations'] = viol
print('time %.1fs (%.2f s/cell), maxrss %d MB; containment violations %d' % (T1, T1 / len(cells), rec['maxrss_MB'], viol), flush=True)
for key, i, nm in names:
    r = rec['letters'][nm]
    print('  %-4s cell/node ratio median %.3g max %.3g   (node max %.4g, cell max %.4g)' % (nm, r['ratio_median'], r['ratio_max'],
          max(r['node']), max(r['cell_up'])), flush=True)
print('  k3 cell/node ratio: %s' % ', '.join('%.4g' % (a / b) for a, b in zip(kc, k3n[pick])), flush=True)
print('  k3 cell max %.2f, node max over the picked %.2f' % (kc.max(), k3n[pick].max()), flush=True)
json.dump(rec, open('timnode_s%d_%s_K%d_e%d.json' % (seed, dom, Kk, E), 'w'), indent=1)
