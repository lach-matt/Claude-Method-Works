"""RIG-LIE2: the full ten letters (TMK of order K, jets of order 5: letters.cell_letters, the cover's own computation) on
the children of tn K3's eight cells under a split (nt, ns, nx) per axis, against
  - RIG-LIE's baseline (K = 3, half-width 2^-4, the parents themselves: rig4l/timnode_s2_S_K3_e4.json), and
  - the thin-ball samples of every word at the parents' 27 points (ptw_tn.npz from mvtruth.py): per parent the largest
    triangle bound of each letter over the samples ('smax'; the cell bound over it overstates the overestimate, since
    the samples are 27 points of the parent), and with lower ends ('slo', which no child containing the point may undercut).
Reported per parent and letter: max over children / smax (the split's overestimate) beside the baseline's cell / smax;
k3 (seed 2, D*) as the largest child bound, beside the baseline cell bound and k3 at the samples; containment of every
child against the samples it contains; seconds per cell.
usage: fullsplit.py K nt,ns,nx [PARENTS=0..7] -> fullsplit_K<K>_<nt>x<ns>x<nx>.json"""
import sys, time, json, ast, resource, numpy as np
import cells as CL, che as CH, tmk as TK, letters as LT, k3b as KB
Kk = int(sys.argv[1]); spl = tuple(int(a) for a in sys.argv[2].split(','))
PAR = [int(a) for a in sys.argv[3].split(',')] if len(sys.argv) > 3 else list(range(8))
TK.set_order(Kk)
base = json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))
tn = np.array(base['cells'])
bg = CL.Background(2)
SB, NU = KB.case_consts(2, 'S')
NAMES = [('L', i, 'L%d' % (i + 1)) for i in range(3)] + [('LR', i, 'LR%d' % i) for i in range(4)] + [('H', i, 'H%d' % i) for i in range(3)]


def split(cl, ns_):
    out = []
    for i in range(ns_[0]):
        for j in range(ns_[1]):
            for k in range(ns_[2]):
                c = []
                for a, ii in enumerate((i, j, k)):
                    lo, hi = cl[a]; n = ns_[a]; w = (hi - lo) / n
                    c.append([float(CL.snap(lo + w * ii)) if ii else lo, float(CL.snap(lo + w * (ii + 1))) if ii + 1 < n else hi])
                out.append(c)
    return out


cells, owner = [], []
for p in PAR:
    for ch in split(tn[p].tolist(), spl):
        cells.append(ch); owner.append(p)
cells = np.array(cells, float); owner = np.array(owner)
cc = 0.5 * (cells[:, :, 0] + cells[:, :, 1]); hh = 0.5 * (cells[:, :, 1] - cells[:, :, 0])
assert np.all(cc - hh == cells[:, :, 0]) and np.all(cc + hh == cells[:, :, 1]), 'children off the dyadic grid'
print('K %d split %s: %d children of parents %s' % (Kk, spl, len(cells), PAR), flush=True)
T0 = time.time()
lt, tm = LT.cell_letters(bg, cells, 5, 'tmk')
T1 = time.time() - T0
_ru = resource.getrusage(resource.RUSAGE_SELF); CPU1 = _ru.ru_utime + _ru.ru_stime
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
kc = KB.k3(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, NU)[0]
print('letters: %.0f s wall (%.1f s/cell), cpu %.0f s (%.1f s/cell), maxrss %d MB' % (T1, T1 / len(cells), CPU1, CPU1 / len(cells), rss), flush=True)
# ---- samples
Pz = np.load('ptw_tn.npz', allow_pickle=True)
P = Pz['P']; cid = Pz['cid']
samp = {}
for k in Pz.files:
    if '|' not in k: continue
    lab, fld = k.split('|')
    samp.setdefault(ast.literal_eval(lab), {})[fld] = Pz[k]


def letters_samples(fld):
    n = len(P); sside = np.where(P[:, 2] <= 0, 'A', 'B')
    def valf(kind, z, w):
        out = np.zeros(n)
        for sd in ('A', 'B'):
            zc, wc = CH.canon(z, w, swap=(sd == 'B'))
            s = samp.get((sd, kind, zc, wc))
            if s is None: continue
            m = sside == sd
            out[m] = s[fld][m]
        return out
    return LT.real_bounds(valf, n)


Shi, Slo = letters_samples('hi'), letters_samples('lo')
k3s = KB.k3(Shi['L'][0], Shi['L'][1], Shi['L'][2], Shi['LR'], Shi['H'], SB, NU)[0]
rec = dict(K=Kk, split=spl, parents=PAR, ncell=len(cells), time_s=T1, s_per_cell=T1 / len(cells), cpu_s=CPU1, maxrss_MB=rss, timing=tm,
           cells=cells.tolist(), owner=owner.tolist(), k3_child=kc.tolist(),
           letters_child={nm: lt[key][i].tolist() for key, i, nm in NAMES}, per_parent={})
viol = 0
for p in PAR:
    ch = np.nonzero(owner == p)[0]; sp = np.nonzero(cid == p)[0]
    row = {}
    for key, i, nm in NAMES:
        sm = Shi[key][i][sp].max()
        b = lt[key][i][ch].max()
        row[nm] = dict(split_over_smax=float(b / max(sm, 1e-300)), base_over_smax=float(base['letters'][nm]['cell_up'][p] / max(sm, 1e-300)),
                       smax=float(sm), split=float(b), base=float(base['letters'][nm]['cell_up'][p]),
                       node=float(base['letters'][nm]['node'][p]), split_over_node=float(b / max(base['letters'][nm]['node'][p], 1e-300)),
                       base_over_node=float(base['letters'][nm]['ratio'][p]))
        for c in ch:
            inside = sp[np.all((P[sp] >= cells[c][:, 0]) & (P[sp] <= cells[c][:, 1]), axis=1)]
            viol += int((lt[key][i][c] < Slo[key][i][inside]).sum())
    row['k3'] = dict(split=float(kc[ch].max()), base=float(base['k3_cell'][p]), samples=float(k3s[sp].max()), node=float(base['k3_node'][p]))
    rec['per_parent'][str(p)] = row
    print('parent %d  k3: split %9.1f  base %9.1f  samples %9.1f  node %9.1f' % (p, row['k3']['split'], row['k3']['base'], row['k3']['samples'], row['k3']['node']))
    print('   ' + '  '.join('%s %.3g/%.3g' % (nm, row[nm]['split_over_smax'], row[nm]['base_over_smax']) for _, _, nm in NAMES), flush=True)
rec['containment_violations'] = viol
print('containment violations: %d' % viol)
json.dump(rec, open('fullsplit_K%d_%dx%dx%d.json' % ((Kk,) + spl), 'w'), indent=1)
