"""RIG-LIE2: conditioning of the full words on tn K3's eight cells (seed 2, D*, half-width 2^-4).
Inputs: the K = 3 baseline (rig4l/timnode_s2_S_K3_e4.json, RIG-LIE's record: letters only), mvcell.py's npz (order-0
TMK enclosures of every word at the run's K, and the cell enclosures of their first derivatives), and the thin-ball
samples (ptw_*.npz from mvtruth.py: 27 points per cell on the 3^3 grid {lo, mid, hi}^3, the centre among them).
Bounds compared, per cell and letter (every one an upper bound of the letter over the cell and the S^3 fibre):
  K3      the baseline (TMK, K = 3), RIG-LIE's;
  TMK     the order-0 TMK enclosure of the mvcell run (its K);
  MV      the mean-value form: per complex word S <= S_up(centre) + sum_a G_a r_a (G_a >= sup_cell |dS/da|,
          r_a >= sup_cell |a - a(centre)| in (u, v, x)); H words: |F| <= F_up(centre) + sum_a G_a r_a, times
          X_up^(|q|/2) over the cell;
  MIN     per word the smaller of TMK and MV.
Truth: per cell the largest of the letter's triangle bound over the 27 sampled thin balls ('smax', using each word's
upper end at the point; a value the cell's bound must not be far above), and the same with lower ends ('slo', which no
valid cell bound may undercut).  Containment checked per WORD as well: every cell word bound >= the word's lower end
at each sample.  usage: mvpost.py MV.npz PTW.npz [OUT.json]"""
import sys, json, ast, itertools, numpy as np
import cells as CL, che as CH, letters as LT, k3b as KB, ball as BL
from ball import U, ETA

mvf, ptf = sys.argv[1], sys.argv[2]
outf = sys.argv[3] if len(sys.argv) > 3 else None
Z = np.load(mvf, allow_pickle=True); Pz = np.load(ptf, allow_pickle=True)
base = json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))
nc = len(base['cells'])
cells = Z['cells'][:nc]                                 # the run may carry more cells (timing); tn's eight come first
assert np.allclose(np.array(base['cells']), cells)
side = np.where(cells[:, 2, 1] <= 0, 'A', 'B')
SB, NU = KB.case_consts(2, 'S')

# ---- the cell words of the mvcell run
words = {}
for k in Z.files:
    if '|' not in k: continue
    lab, fld = k.split('|')
    words.setdefault(ast.literal_eval(lab), {})[fld] = Z[k]
for lab, d in list(words.items()):
    m = d['sel'] < nc
    if not m.any():
        del words[lab]; continue
    for f in ('up', 'absup', 'c0', 'rad', 'Xup'):
        if f in d: d[f] = d[f][m]
    d['A'] = d['A'][:, m]; d['grad'] = d['grad'][:, m]; d['sel'] = d['sel'][m]
# ---- the samples
P = Pz['P']; cid = Pz['cid']; iscen = Pz['centre'].astype(bool)
samp = {}
for k in Pz.files:
    if '|' not in k: continue
    lab, fld = k.split('|')
    samp.setdefault(ast.literal_eval(lab), {})[fld] = Pz[k]
assert np.all(np.where(P[:, 2] <= 0, 'A', 'B') == side[cid]), 'a sample lies on the other chart side than its cell'

# radii of each cell about its centre's image in (u, v, x)
tc = 0.5 * (cells[:, 0, 0] + cells[:, 0, 1]); sc = 0.5 * (cells[:, 1, 0] + cells[:, 1, 1]); xc = 0.5 * (cells[:, 2, 0] + cells[:, 2, 1])
uc = CL.u_of_t_ball(tc); ulo = CL.u_of_t_ball(cells[:, 0, 0]); uhi = CL.u_of_t_ball(cells[:, 0, 1])
r_u = np.maximum(uhi.upper() - uc.lower(), uc.upper() - ulo.lower()) * (1 + 4 * U)
vc = CL.v_of_s_ball(sc); vlo = CL.v_of_s_ball(cells[:, 1, 0]); vhi = CL.v_of_s_ball(cells[:, 1, 1])
r_v = np.maximum(vhi.upper() - vc.lower(), vc.upper() - vlo.lower()) * (1 + 4 * U)
r_x = np.maximum(cells[:, 2, 1] - xc, xc - cells[:, 2, 0]) * (1 + 4 * U)
R = np.stack([r_u, r_v, r_x])                           # (3, nc)
cen = np.full(nc, -1)
for i in np.nonzero(iscen)[0]:
    cen[cid[i]] = i
assert np.all(cen >= 0) and np.allclose(P[cen], np.column_stack([tc, sc, xc]))


def word_bounds(lab):
    """(TMK upper, MV upper, contributions) over cells for the canonical word lab = (side, kind, zc, wc)"""
    d = words.get(lab); s = samp.get(lab)
    tm = np.zeros(nc); mv = np.zeros(nc); contrib = np.zeros((3, nc))
    if d is None:
        return tm, mv, contrib
    sel = d['sel']
    kind = lab[1]
    G = d['grad']                                       # (3, nsel)
    contrib[:, sel] = G * R[:, sel]
    if kind == 'H':
        q = int(d['q']); Xup = d['Xup']
        fac = np.sqrt(Xup) ** abs(q) * (1 + (2 * abs(q) + 8) * U)
        tm[sel] = d['absup'] * fac + ETA
        Fc = s['Fup'][cen[sel]] if s is not None else np.zeros(len(sel))
        mv[sel] = (Fc + contrib[:, sel].sum(axis=0)) * (1 + 8 * U) * fac + ETA
    else:
        tm[sel] = np.sqrt(np.maximum(d['up'], 0.0)) * (1 + 4 * U) + ETA
        Sc = s['Sup'][cen[sel]] if s is not None else np.zeros(len(sel))
        mv[sel] = np.sqrt(np.maximum(Sc + contrib[:, sel].sum(axis=0), 0.0) * (1 + 8 * U)) * (1 + 4 * U) + ETA
    return tm, mv, contrib


labels = sorted(set(words) | set(samp))
WB = {lab: word_bounds(lab) for lab in labels}


def letters_cells(which):
    def valf(kind, z, w):
        out = np.zeros(nc)
        for sd in ('A', 'B'):
            zc, wc = CH.canon(z, w, swap=(sd == 'B'))
            lab = (sd, kind, zc, wc)
            if lab not in WB: continue
            tm, mv, _ = WB[lab]
            v = {'TMK': tm, 'MV': mv, 'MIN': np.minimum(tm, mv)}[which]
            m = side == sd
            out[m] = v[m]
        return out
    return LT.real_bounds(valf, nc)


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


NAMES = [('L', i, 'L%d' % (i + 1)) for i in range(3)] + [('LR', i, 'LR%d' % i) for i in range(4)] + [('H', i, 'H%d' % i) for i in range(3)]
LC = {w: letters_cells(w) for w in ('TMK', 'MV', 'MIN')}
Shi, Slo = letters_samples('hi'), letters_samples('lo')
smax = {nm: np.array([Shi[key][i][cid == c].max() for c in range(nc)]) for key, i, nm in NAMES}
slo = {nm: np.array([Slo[key][i][cid == c].max() for c in range(nc)]) for key, i, nm in NAMES}
K3b = {nm: np.array(base['letters'][nm]['cell_up']) for _, _, nm in NAMES}


def k3of(Ld):
    return KB.k3(Ld['L1'], Ld['L2'], Ld['L3'], [Ld['LR%d' % i] for i in range(4)], [Ld['H%d' % i] for i in range(3)], SB, NU)[0]


def asd(Lc):
    return {nm: Lc[key][i] for key, i, nm in NAMES}


rec = dict(K=int(Z['K']), N=int(Z['N']), timing=json.loads(str(Z['timing'])), radii=R.tolist(), letters={}, k3={})
viol = {}
for meth, Ld in (('K3', K3b), ('TMK', asd(LC['TMK'])), ('MV', asd(LC['MV'])), ('MIN', asd(LC['MIN']))):
    rec['letters'][meth] = {}
    for nm in Ld:
        r = Ld[nm] / np.maximum(smax[nm], 1e-300)
        v = int((Ld[nm] < slo[nm]).sum())
        viol[meth] = viol.get(meth, 0) + v
        rec['letters'][meth][nm] = dict(up=Ld[nm].tolist(), over_smax=r.tolist(), max_cell_over_max_smax=float(Ld[nm].max() / smax[nm].max()),
                                        median_over=float(np.median(r)), max_over=float(r.max()), viol=v)
    rec['k3'][meth] = k3of(Ld).tolist()
rec['k3']['samples_hi'] = k3of(smax).tolist()
rec['letters']['smax'] = {nm: smax[nm].tolist() for nm in smax}
rec['letter_containment_violations'] = viol
# per-word containment: every cell bound >= the word's lower end at each sample of its cell
wv = {'TMK': 0, 'MV': 0}; nchk = 0
for lab, (tm, mv, _) in WB.items():
    s = samp.get(lab)
    if s is None: continue
    sd = lab[0]
    for j in np.nonzero(np.where(P[:, 2] <= 0, 'A', 'B') == sd)[0]:
        c = cid[j]; nchk += 1
        if lab in words and side[c] == sd:
            wv['TMK'] += int(tm[c] < s['lo'][j]); wv['MV'] += int(mv[c] < s['lo'][j])
rec['word_containment'] = dict(checks=nchk, violations=wv)
# direction of the MV contributions, summed over words weighted by their share of the bound
dirs = np.zeros(3)
for lab, (tm, mv, contrib) in WB.items():
    if lab not in words: continue
    dirs += contrib.sum(axis=1)
rec['mv_direction_share'] = (dirs / dirs.sum()).tolist()
# TMK split of the order-0 enclosures: remainder share and polynomial share of the upper bound
rs, ps = [], []
for lab, d in words.items():
    tot = d['c0'] + d['A'].sum(axis=0) + d['rad']
    ok = tot > 0
    rs.append((d['rad'][ok] / tot[ok])); ps.append((d['A'].sum(axis=0)[ok] / tot[ok]))
rs = np.concatenate(rs); ps = np.concatenate(ps)
rec['tmk_split'] = dict(rad_share_median=float(np.median(rs)), rad_share_p90=float(np.quantile(rs, 0.9)),
                        poly_share_median=float(np.median(ps)), poly_share_p90=float(np.quantile(ps, 0.9)))
print('K %d N %d   letter containment violations %s; word containment %s' % (rec['K'], rec['N'], viol, rec['word_containment']))
print('%-4s %s' % ('', '  '.join('%17s' % m for m in ('K3(2^-4)', 'TMK', 'MV', 'MIN'))) + '     smax')
for nm in smax:
    print('%-4s %s   %9.4g' % (nm, '  '.join('%7.3g (x%6.2f)' % (max(rec['letters'][m][nm]['up']), rec['letters'][m][nm]['max_cell_over_max_smax']) for m in ('K3', 'TMK', 'MV', 'MIN')), smax[nm].max()))
for m in ('K3', 'TMK', 'MV', 'MIN', 'samples_hi'):
    print('k3 %-10s' % m, ' '.join('%9.1f' % v for v in rec['k3'][m]))
print('MV direction share (u, v, x):', ['%.3f' % v for v in rec['mv_direction_share']])
print('TMK split:', rec['tmk_split'])
if outf:
    json.dump(rec, open(outf, 'w'), indent=1)
