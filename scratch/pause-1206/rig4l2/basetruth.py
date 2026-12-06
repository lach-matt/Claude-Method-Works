"""RIG-LIE2: RIG-LIE's K = 3, 2^-4 letters on tn K3's eight cells against the thin-ball samples (ptw_tn.npz): per cell and
letter the cell bound over the largest sampled triangle bound (smax), and over RIG-LIE's node value; k3 likewise;
containment against the samples' lower ends."""
import json, ast, numpy as np
import che as CH, letters as LT, k3b as KB
base = json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))
Pz = np.load('ptw_tn.npz', allow_pickle=True); P = Pz['P']; cid = Pz['cid']
samp = {}
for k in Pz.files:
    if '|' not in k: continue
    lab, fld = k.split('|'); samp.setdefault(ast.literal_eval(lab), {})[fld] = Pz[k]
def ls(fld):
    n = len(P); sside = np.where(P[:, 2] <= 0, 'A', 'B')
    def valf(kind, z, w):
        out = np.zeros(n)
        for sd in ('A', 'B'):
            zc, wc = CH.canon(z, w, swap=(sd == 'B'))
            s = samp.get((sd, kind, zc, wc))
            if s is None: continue
            m = sside == sd; out[m] = s[fld][m]
        return out
    return LT.real_bounds(valf, n)
Shi, Slo = ls('hi'), ls('lo')
SB, NU = KB.case_consts(2, 'S')
k3s = KB.k3(Shi['L'][0], Shi['L'][1], Shi['L'][2], Shi['LR'], Shi['H'], SB, NU)[0]
NAMES = [('L', i, 'L%d' % (i + 1)) for i in range(3)] + [('LR', i, 'LR%d' % i) for i in range(4)] + [('H', i, 'H%d' % i) for i in range(3)]
out = {}; viol = 0
print('%-4s ' % '' + ' '.join('%17s' % ('cell %d' % c) for c in range(8)))
for key, i, nm in NAMES:
    cu = np.array(base['letters'][nm]['cell_up']); nd = np.array(base['letters'][nm]['node'])
    sm = np.array([Shi[key][i][cid == c].max() for c in range(8)]); sl = np.array([Slo[key][i][cid == c].max() for c in range(8)])
    viol += int((cu < sl).sum())
    out[nm] = dict(cell_over_smax=(cu / sm).tolist(), node_over_smax=(nd / sm).tolist(), smax=sm.tolist(),
                   max_cell_over_max_smax=float(cu.max() / sm.max()), max_cell_over_max_node=float(cu.max() / nd.max()))
    print('%-4s ' % nm + ' '.join('%7.3g (n%6.3g)' % (cu[c] / sm[c], nd[c] / sm[c]) for c in range(8)) + '   maxcell/maxsmax %.3g  maxcell/maxnode %.3g' % (cu.max() / sm.max(), cu.max() / nd.max()))
k3c = np.array(base['k3_cell']); k3n = np.array(base['k3_node']); k3m = np.array([k3s[cid == c].max() for c in range(8)])
print('k3   cell ' + ' '.join('%9.1f' % v for v in k3c)); print('k3   smpl ' + ' '.join('%9.1f' % v for v in k3m)); print('k3   node ' + ' '.join('%9.1f' % v for v in k3n))
print('containment violations (cell < sample lower end):', viol)
json.dump(dict(letters=out, k3_cell=k3c.tolist(), k3_samples=k3m.tolist(), k3_node=k3n.tolist(), violations=viol), open('basetruth.json', 'w'), indent=1)
