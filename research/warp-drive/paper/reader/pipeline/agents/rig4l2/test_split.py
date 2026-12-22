"""RIG-LIE2: conditioning of a few words under TMK (order K) on tn cells and their children: no split, t split in 2, 4,
8, and the isotropic split in 8 (half-width 2^-5); optionally the mean-value form (N = 6, order-1 norms) on the parents.
For each parent: the largest child's order-0 upper bound of S = |word|^2 (|F| for H) against the largest thin-ball value
at the 27 points of the parent; reported as the NORM ratio sqrt(bound / sampled max) (|F| ratio for H); containment:
every child bound >= the thin-ball lower end at the points the child contains.
usage: test_split.py K PARENTS(comma list of tn indices) [SPLITS, e.g. none,iso2]   -> testsplit_K<K>.json"""
import sys, time, json, resource, numpy as np
import cells as CL, cells3 as C3, che as CH, tmk as TK, letters as LT, bjet as BJ
from nodeval import jets_at
Kk = int(sys.argv[1]); PAR = [int(a) for a in sys.argv[2].split(',')]
TK.set_order(Kk)
tn = np.array(json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))['cells'])
bg = CL.Background(2)
KEYS = [('R', 0, ()), ('P', 1, ()), ('G2', 1, ()), ('H', 0, ()), ('G2', 1, (0,)), ('G2', 1, (2,)), ('R', 0, (1,)), ('P', 1, (3,)),
        ('G2', 0, (2, 1)), ('R', 0, (1, 1))]


def split(cl, nt, ns, nx):
    out = []
    for i in range(nt):
        for j in range(ns):
            for k in range(nx):
                c = []
                for a, (n, ii) in enumerate(((nt, i), (ns, j), (nx, k))):
                    lo, hi = cl[a]
                    w = (hi - lo) / n
                    c.append([CL.snap(lo + w * ii) if ii else lo, CL.snap(lo + w * (ii + 1)) if ii + 1 < n else hi])
                out.append(c)
    return out


SPL = {'none': (1, 1, 1), 't2': (2, 1, 1), 't4': (4, 1, 1), 't8': (8, 1, 1), 'iso2': (2, 2, 2), 'iso4': (4, 4, 4)}
if len(sys.argv) > 3:
    SPL = {k: SPL[k] for k in sys.argv[3].split(',')}
cells, owner = [], []
for p in PAR:
    for name, (a, b, c) in SPL.items():
        for ch in split(tn[p].tolist(), a, b, c):
            cells.append(ch); owner.append((p, name))
cells = np.array(cells, float)
cc = 0.5 * (cells[:, :, 0] + cells[:, :, 1]); hh = 0.5 * (cells[:, :, 1] - cells[:, :, 0])
assert np.all(cc - hh == cells[:, :, 0]) and np.all(cc + hh == cells[:, :, 1])


def words(C):
    W = LT.Words(C); out = {}
    for kind, z, w in KEYS:
        T_ = W.get(kind, z, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1); out[(kind, z, w)] = ('F', Fv)
        else:
            out[(kind, z, w)] = ('S', C.norm2(T_))
    return out


T0 = time.time()
F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, 5)
tj = time.time() - T0
side = np.where(cells[:, 2, 1] <= 0, 'A', 'B')
bound = {k: np.zeros(len(cells)) for k in KEYS}
for sd in ('A', 'B'):
    sel = np.nonzero(side == sd)[0]
    if len(sel) == 0: continue
    C = CH.Chart({k: CH.BJet(v.c[:, sel], 5) for k, v in F.items()}, Ut[sel], Xt[sel], 5, side=sd)
    for k, (typ, X) in words(C).items():
        bound[k][sel] = X.c[0].upper() if typ == 'S' else CH.tr(X, 0).c[0].absup()
tw = time.time() - T0 - tj
_ru = resource.getrusage(resource.RUSAGE_SELF); CPUW = _ru.ru_utime + _ru.ru_stime
# truth: 27 points per parent
P, pid = [], []
for p in PAR:
    cl = tn[p]
    ax = [np.array([cl[a][0], 0.5 * (cl[a][0] + cl[a][1]), cl[a][1]]) for a in range(3)]
    for a in ax[0]:
        for b in ax[1]:
            for c in ax[2]:
                P.append([a, b, c]); pid.append(p)
P = np.array(P); pid = np.array(pid)
psd = np.where(P[:, 2] <= 0, 'A', 'B')
tv = {k: (np.zeros(len(P)), np.zeros(len(P))) for k in KEYS}
Fp, Up, Xp = jets_at(bg, P, 5)
for sd in ('A', 'B'):
    sel = np.nonzero(psd == sd)[0]
    if len(sel) == 0: continue
    C = CH.Chart({k: CH.BJet(v.c[:, sel], 5) for k, v in Fp.items()}, Up[sel], Xp[sel], 5, side=sd)
    for k, (typ, X) in words(C).items():
        if typ == 'S':
            tv[k][0][sel] = X.c[0].lower(); tv[k][1][sel] = X.c[0].upper()
        else:
            Y = CH.tr(X, 0).c[0]; tv[k][0][sel] = Y.abslo(); tv[k][1][sel] = Y.absup()
tt = time.time() - T0 - tj - tw
rec = dict(K=Kk, parents=PAR, cpu_cells=CPUW, maxrss_MB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, time_jets=tj, time_words=tw, time_truth=tt, ncells=len(cells), table={})
viol = 0
print('K %d: %d cells (jets %.0f s, words %.0f s wall; cpu %.0f s), truth %d points %.0f s' % (Kk, len(cells), tj, tw, CPUW, len(P), tt))
for p in PAR:
    for k in KEYS:
        typ = 'F' if k[0] == 'H' else 'S'
        smax = tv[k][1][pid == p].max()
        row = {}
        for name in SPL:
            idx = [i for i, o in enumerate(owner) if o == (p, name)]
            b = bound[k][idx].max()
            r = np.sqrt(b / smax) if typ == 'S' else b / smax
            row[name] = float(r)
            for i in idx:                       # containment: points inside child i
                inside = np.all((P >= cells[i][:, 0]) & (P <= cells[i][:, 1]), axis=1) & (pid == p)
                viol += int((bound[k][i] < tv[k][0][inside]).sum())
        rec['table']['%d %s' % (p, k)] = row
        print('parent %d %-18s smax %10.4g  ratio %s' % (p, k, smax, '  '.join('%s %8.3g' % (n, row[n]) for n in SPL)), flush=True)
rec['containment_violations'] = viol
print('containment violations: %d' % viol)
json.dump(rec, open('testsplit_K%d_%s.json' % (Kk, '-'.join(SPL)), 'w'), indent=1)
