"""R-PHI-G: prodbg's enclosures on the production's OWN cells (the element covers at PHI-C's widths, which are wider than
the transition strips: a cell's partition argument runs across 0 and 1), against myghat.py (independent of prodbg).
On tB2 (the production's layout 1A and boxes), for each element: the cover cells that meet the corner, cells that meet
only the xi-strip or only the v-strip, and two interior cells; in each cell 3 random points (and the cell's centre).
  v. at every point, the value of each field lies in the enclosure of that field over the cell;
  d. at every point, every jet coefficient d^alpha F / alpha! (|alpha| <= 3) lies in the enclosure of that coefficient
     over the cell (the Taylor model's range), against myghat's central differences (tolerance 2|D_h - D_2h| + 1e-30).
usage: t_wide.py [mutant]"""
import sys, os, time, random
if len(sys.argv) > 1 and sys.argv[1] == 'mutant':
    os.environ['PRODBG_MUTANT'] = 'noblend'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import mpmath as mp
import prodbg as PB
from prodbg import TK, BJ
import myghat as MG

HERE = PB.HERE
case = PB.Case(HERE + '/tB2/case.txt', HERE + '/tB2.cfg', '1A', digests=HERE + '/tB2/digests.txt')
C = MG.MyCase(HERE + '/tB2/case.txt', '1A')
print('mutant:', PB.MUTANT or 'none', flush=True)
TK.set_order(3)
N = 3
idx = BJ.basis(N)[0]; fact = BJ.basis(N)[3]
c1, d = -8.01, 11 / 200; cv, dv = 2.0, 3 / 80
rng = random.Random(7)
T0 = time.process_time()
nv = nvf = nd = ndf = 0; worst = 0.0; npts = 0; ncells = 0
for (i, j), E in sorted(case.el.items()):
    bg = case.bg(i, j)
    grid = PB.elem_grid(bg, chart='global')
    cells = PB.elem_cells(bg, *grid)
    m, h, mv, hv = (float(E[k]) for k in ('m', 'h', 'mv', 'hv'))
    xl = m + h * cells[:, 0, 0]; xh = m + h * cells[:, 0, 1]; vl = mv + hv * cells[:, 1, 0]; vh = mv + hv * cells[:, 1, 1]
    ons = (xh > c1 - d) & (xl < c1 + d); onv = (vh > cv - dv) & (vl < cv + dv)
    kinds = dict(corner=np.nonzero(ons & onv)[0], xi_strip=np.nonzero(ons & ~onv)[0], v_strip=np.nonzero(~ons & onv)[0],
                 interior=np.nonzero(~ons & ~onv)[0])
    pick = []
    for kd, n_ in (('corner', 3), ('xi_strip', 2), ('v_strip', 2), ('interior', 2)):
        ids = list(kinds[kd]); rng.shuffle(ids)
        pick += [(kd, c) for c in ids[:n_]]
    sel = np.array([c for _, c in pick])
    F, _ = bg.cell_jets(cells[sel], N)
    print('element (%d,%d): grid %s, %d cells; picked %s; strip evaluations %d' % (
        i, j, grid, len(cells), [(kd, int(c)) for kd, c in pick], bg.diag['strip_cells']), flush=True)
    for q, (kd, c) in enumerate(pick):
        cl = cells[c]; ncells += 1
        rngs = {}
        for ia in range(len(idx)):
            for f in PB.FIELDS:
                B = F[f].c[ia][q].to_ball()
                rngs[(ia, f)] = (mp.mpf(float(B.mid)) - mp.mpf(float(B.rad)), mp.mpf(float(B.mid)) + mp.mpf(float(B.rad)))
        pts = [(0.5, 0.5, 0.5)] + [(rng.random(), rng.random(), rng.random()) for _ in range(3)]
        cbad = 0; vbad = 0
        for (ft, fs, fx) in pts:
            npts += 1
            with mp.workdps(MG.DPS):
                t = mp.mpf(cl[0][0]) + (mp.mpf(cl[0][1]) - mp.mpf(cl[0][0])) * ft
                s = mp.mpf(cl[1][0]) + (mp.mpf(cl[1][1]) - mp.mpf(cl[1][0])) * fs
                x = mp.mpf(cl[2][0]) + (mp.mpf(cl[2][1]) - mp.mpf(cl[2][0])) * fx
                u = -1 + mp.sinh(MG.q(E['m']) + MG.q(E['h']) * t) / 500
                v = MG.q(E['mv']) + MG.q(E['hv']) * s
                val = MG.ghat(C, u, v, x)
                fd = MG.fd_jet(C, u, v, x)
            for f in PB.FIELDS:
                lo, hi = rngs[(0, f)]; nv += 1
                if not (lo <= val[f] <= hi):
                    nvf += 1; vbad += 1
            nb = 0
            for ia, a in enumerate(idx):
                for f in PB.FIELDS:
                    lo, hi = rngs[(ia, f)]
                    Dh, D2h = fd[tuple(a)][f]
                    w = Dh / fact[ia]; tol = (2 * abs(Dh - D2h) + mp.mpf(10) ** -30) / fact[ia]
                    nd += 1
                    if w < lo - tol or w > hi + tol:
                        nb += 1
                    half = (hi - lo) / 2
                    if half > 0:
                        worst = max(worst, float(abs(w - (lo + hi) / 2) / (half + tol)))
            ndf += nb; cbad += nb
        print('  %s cell %d (t [%.4f, %.4f], s [%.4f, %.4f], x [%.4f, %.4f]; xi [%.4f, %.4f], v [%.4f, %.4f]): %s' % (
            kd, c, cl[0][0], cl[0][1], cl[1][0], cl[1][1], cl[2][0], cl[2][1], xl[c], xh[c], vl[c], vh[c],
            'ok' if cbad == vbad == 0 else '%d values, %d jet coefficients outside (4 points)' % (vbad, cbad)), flush=True)
print('(v) values: %d comparisons at %d points in %d cover cells, %d outside' % (nv, npts, ncells, nvf))
print('(d) jets: %d comparisons, %d outside; worst |mine - centre| / (half-width + tol) %.3g' % (nd, ndf, worst))
print('TEST (wide):', 'PASS' if nvf == 0 and ndf == 0 else 'FAIL', '(%.0f CPU-s)' % (time.process_time() - T0))
