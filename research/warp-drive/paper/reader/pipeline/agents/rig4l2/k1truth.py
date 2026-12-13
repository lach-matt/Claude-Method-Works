"""RIG-LIE2: RIG-LIE's tn K1 run (K = 1, half-width 2^-5: the children of tn K3's cells holding the 8 nodes) against the
thin-ball samples of ptw_tn.npz that lie in each child (8 of each parent's 27: the child's corners)."""
import json, ast, numpy as np
import che as CH, letters as LT, k3b as KB
k1 = json.load(open('../rig4l/timnode_s2_S_K1_e5.json')); base = json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))
cells = np.array(k1['cells'])
Pz = np.load('ptw_tn.npz', allow_pickle=True); P = Pz['P']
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
ins = [np.nonzero(np.all((P >= c[:, 0] - 1e-15) & (P <= c[:, 1] + 1e-15), axis=1))[0] for c in cells]
print('samples per child:', [len(i) for i in ins])
out = {}; viol = 0
for key, i, nm in NAMES:
    cu = np.array(k1['letters'][nm]['cell_up'])
    sm = np.array([Shi[key][i][ix].max() for ix in ins]); sl = np.array([Slo[key][i][ix].max() for ix in ins])
    viol += int((cu < sl).sum())
    out[nm] = (cu / sm).tolist()
    print('%-4s ' % nm + ' '.join('%7.3g' % v for v in cu / sm))
k3c = np.array(k1['k3_cell']); k3m = np.array([k3s[ix].max() for ix in ins])
print('k3 cell ', ' '.join('%8.1f' % v for v in k3c)); print('k3 smpl ', ' '.join('%8.1f' % v for v in k3m))
print('violations', viol, ' time_s', k1['time_s'], 'maxrss', k1['maxrss_MB'])
json.dump(dict(cell_over_smax=out, k3_cell=k3c.tolist(), k3_samples=k3m.tolist(), violations=viol), open('k1truth.json', 'w'), indent=1)
