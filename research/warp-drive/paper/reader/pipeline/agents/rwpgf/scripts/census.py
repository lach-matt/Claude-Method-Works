"""R-WP-GF checks 1, 6, 10: an independent residue census.  A neighbour is a residue neighbour on a cell when the
ORIGINAL weight (prodbg's phi_jet and chi, as cell_jets forms them) has every centre coefficient exactly 0 and a nonzero
radius on that cell (the TMK structure itself, not gffix's hull test).  Compared with gffix.residue_cells (WP-GF's
census).  Over the L00 plan (all 2880 cells) and the four G^Phi covers.  Writes out/census.npz.  Reads only."""
import sys, time
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf/scripts')
from common import *
import tmk as TK, prodbg as PB, cells3 as C3, gffix as GF
from bjet import BJet
TK.set_order(3)
qb = PB.qball

def mine(bg, cells):
    """per cell: residue neighbours (centres all 0, radius > 0), genuine neighbours (some centre nonzero), and for each
    residue neighbour whether gffix's chi_zero holds; plus the per-cell list of residue neighbours"""
    cells = np.asarray(cells, float); nc = len(cells); N = 1
    L = PB.LAYOUTS[bg.case.lay]; E = bg.E
    t, s, x = C3.cell_vars(cells)
    XI = t * qb(E['h']) + qb(E['m'])
    Ut = XI.sinh() * qb(PB.A_Q) + (-1.0)
    Vt = s * qb(E['hv']) + qb(E['mv'])
    uj = BJet.var(0, Ut, N); vj = BJet.var(1, Vt, N)
    w = (uj + 1.0) * (-500.0)
    xij = -((w + (w * w + 1.0).sqrt()).log())
    Phx = [None]; Phv = [None]; Kx = [None]; Kv = [None]
    for l in range(1, len(L['c']) + 1):
        cl, d = L['c'][l - 1], L['d']
        sT = (XI + qb(-(cl - d))) * qb(1 / (2 * d)); sJ = (xij + qb(-(cl - d))) * qb(1 / (2 * d))
        Phx.append(PB.phi_jet(sT, sJ, N)); Kx.append(GF.phi_const(sT))
    for l in range(1, len(PB.VLAY['c']) + 1):
        cl, d = PB.VLAY['c'][l - 1], PB.VLAY['d']
        sT = (Vt + qb(-(cl - d))) * qb(1 / (2 * d)); sJ = (vj + qb(-(cl - d))) * qb(1 / (2 * d))
        Phv.append(PB.phi_jet(sT, sJ, N)); Kv.append(GF.phi_const(sT))
    nxi, nv = len(L['c']) + 1, len(PB.VLAY['c']) + 1
    def chi(Ph, l, n):
        a = None if l - 1 == 0 else Ph[l - 1]; b = None if l == n else Ph[l]
        if a is None and b is None: return 'one'
        if a is None: return b * (-1.0) + 1.0
        if b is None: return a
        return a - b
    resid = np.zeros(nc, int); gen = np.zeros(nc, int); agree = np.ones(nc, bool); zw_gen = np.zeros(nc, int)
    names = [[] for _ in range(nc)]
    for i2 in range(1, nxi + 1):
        for j2 in range(1, nv + 1):
            if (i2, j2) == (bg.i, bg.j): continue
            cx, cv = chi(Phx, i2, nxi), chi(Phv, j2, nv)
            wgt = cv if isinstance(cx, str) else (cx if isinstance(cv, str) else cx * cv)
            cc = wgt.c.c; rr = np.asarray(wgt.c.rad)
            cz = ~cc.any(axis=(0, 1)); rz = (rr != 0).any(axis=0)
            nz = np.zeros(nc, bool); nz[PB.nz_cells(wgt)] = True
            res = nz & cz & rz
            g = nz & ~cz
            zw = GF.chi_zero(Kx, i2, nxi, nc) | GF.chi_zero(Kv, j2, nv, nc)
            resid += res; gen += g
            agree &= (res == (nz & zw))           # gffix drops exactly the residue neighbours?
            zw_gen += (g & zw)                    # a genuine weight that gffix would drop: must be 0
            for q in np.nonzero(res)[0]: names[q].append((i2, j2))
    return resid, gen, agree, zw_gen, names

t0 = time.process_time()
case()
out = {}
# L00 plan
Z = np.load(SRUN + '/levels/L00.npz')
box, elem = Z['box'], Z['elem']
rl = np.zeros(len(box), int); gl = np.zeros(len(box), int); al = np.ones(len(box), bool); zl = np.zeros(len(box), int); gfl = np.zeros(len(box), int)
nml = [None] * len(box)
for e in sorted(set(map(tuple, elem.tolist()))):
    sel = np.nonzero((elem[:, 0] == e[0]) & (elem[:, 1] == e[1]))[0]
    bg = case().bg(*e)
    for p in range(0, len(sel), 240):
        q = sel[p:p + 240]
        r, g, a, z, nm = mine(bg, box[q])
        rl[q] = r; gl[q] = g; al[q] = a; zl[q] = z
        for k, qq in enumerate(q): nml[qq] = nm[k]
        gfl[q] = GF.residue_cells(bg, box[q])[0]
    print('L00 element %s: %d cells, residue cells %d (gffix %d), agree %s, genuine-dropped %d' % (e, len(sel), int((rl[sel] > 0).sum()), int((gfl[sel] > 0).sum()), bool(al[sel].all()), int(zl[sel].sum())), flush=True)
out.update(l_res=rl, l_gen=gl, l_agree=al, l_zgen=zl, l_gf=gfl)
import json
json.dump([[list(map(list, n)) for n in [nml[q]]][0] for q in range(len(box))], open(R + '/out/census_l00_names.json', 'w'))
# G^Phi covers
for (i, j) in [(1, 1), (1, 2), (2, 1), (2, 2)]:
    bg, grid, cells, batches = gcover(i, j)
    r = np.zeros(len(cells), int); g = np.zeros(len(cells), int); a = np.ones(len(cells), bool); z = np.zeros(len(cells), int)
    for p in range(0, len(cells), 216):
        rr, gg, aa, zz, _ = mine(bg, cells[p:p + 216]); r[p:p + 216] = rr; g[p:p + 216] = gg; a[p:p + 216] = aa; z[p:p + 216] = zz
    rb = [bool((r[np.asarray(b)] > 0).any()) for b in batches]
    free = [n for n, x in enumerate(rb) if not x]
    print('G cover (%d,%d) grid %s: %d cells, residue cells %d, batches with residue %d of %d, residue-free batches %s; agree %s genuine-dropped %d'
          % (i, j, grid, len(cells), int((r > 0).sum()), sum(rb), len(batches), free if len(free) < 40 else ('%d of them' % len(free)), bool(a.all()), int(z.sum())), flush=True)
    out['g%d%d_res' % (i, j)] = r; out['g%d%d_gen' % (i, j)] = g
np.savez(R + '/out/census.npz', **out)
print('census: %.1f CPU-s' % (time.process_time() - t0))
