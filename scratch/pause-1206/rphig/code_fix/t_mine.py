"""R-PHI-G (independent test of prodbg's enclosures on tB2 against myghat.py, which shares no code with prodbg/prodfl).
 v. values: at 160 random points of the four use boxes U_ij (40 per element, half of them on the strips / corner) the
    enclosure of each field over a thin element-chart cell (half-width 2^-24) must contain myghat's value at the centre.
 d. jets: at PHI-G's 20 points of t_b plus 12 of mine (3 per element: two random strip/corner points, one near the far
    end of U_ij), every coefficient d^alpha F/alpha! (|alpha| <= 3, (u, v, x)) of every field: the Taylor model at the
    centre (constant term +- remainder) must contain myghat's central difference, tolerance 2|D_h - D_2h| + 1e-30.
usage: t_mine.py [mutant]   (mutant: PRODBG_MUTANT=noblend, the negative control; it must FAIL on strip points)"""
import sys, os, time, math, random, json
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
for (i, j), E in case.el.items():          # prodbg's element data against mine (typed from the text)
    M = C.el[(i, j)]
    assert all(E[k] == M[k] for k in ('m', 'h', 'mv', 'hv')), (i, j)
TK.set_order(3)
N = 3
idx = BJ.basis(N)[0]; fact = BJ.basis(N)[3]
assert sorted(tuple(int(q_) for q_ in a) for a in idx) == sorted(MG.alphas(N))
g24 = 2.0 ** -24
c1, d = -8.01, 11 / 200; cv, dv = 2.0, 3 / 80
xi0, xiA = -math.asinh(4500), -math.asinh(500)
rng = random.Random(20261206)
q = MG.q


def strip(xi, v):
    return abs(xi - c1) < d or abs(v - cv) < dv


def use_box(i, j):
    xl, xh = (xi0, c1 + d) if i == 1 else (c1 - d, xiA)
    vl, vh = (0.5, cv + dv) if j == 1 else (cv - dv, 3.5)
    return xl, xh, vl, vh


def cells_at(E, pts):
    m, h, mv, hv = (float(E[k]) for k in ('m', 'h', 'mv', 'hv'))
    out = []
    for (xi, v, x) in pts:
        t = round((xi - m) / h / g24) * g24; s = round((v - mv) / hv / g24) * g24; xq = round(x / g24) * g24
        out.append([[t - g24, t + g24], [s - g24, s + g24], [xq - g24, xq + g24]])
    return np.array(out)


def centre(E, c):
    with mp.workdps(MG.DPS):
        u = -1 + mp.sinh(q(E['m']) + q(E['h']) * mp.mpf(c[0].mean())) / 500
        v = q(E['mv']) + q(E['hv']) * mp.mpf(c[1].mean()); x = mp.mpf(c[2].mean())
    return u, v, x


T0 = time.process_time()
ok = True
# ------------------------------------------------------------------------------------------- v. values
nv_fail = 0; nv = 0; nstrip = 0
for (i, j), E in sorted(case.el.items()):
    xl, xh, vl, vh = use_box(i, j)
    pts = []
    while len(pts) < 40:
        xi = rng.uniform(xl, xh); v = rng.uniform(vl, vh); x = rng.uniform(-1, 1)
        if len(pts) < 20 and not strip(xi, v):
            if i == 1:
                xi = rng.uniform(c1 - d, c1 + d)
            else:
                xi = rng.uniform(c1 - d, c1 + d) if rng.random() < 0.5 else xi
            if not strip(xi, v):
                v = rng.uniform(cv - dv, cv + dv)
        pts.append((xi, v, x))
    cells = cells_at(E, pts)
    F, _ = case.bg(i, j).cell_jets(cells, 3)
    for qn, c in enumerate(cells):
        u, v, x = centre(E, c)
        with mp.workdps(MG.DPS):
            val = MG.ghat(C, u, v, x)
        st = strip(pts[qn][0], pts[qn][1]); nstrip += st
        for f in PB.FIELDS:
            B = F[f].c[0][qn].to_ball()
            lo = mp.mpf(float(B.mid)) - mp.mpf(float(B.rad)); hi = mp.mpf(float(B.mid)) + mp.mpf(float(B.rad))
            nv += 1
            if not (lo <= val[f] <= hi):
                nv_fail += 1
                if nv_fail <= 5:
                    print('  VALUE OUTSIDE: element (%d,%d) %s at xi %.6f v %.6f x %.4f%s: mine %s, enclosure [%r, %r]' % (
                        i, j, f, pts[qn][0], pts[qn][1], pts[qn][2], ' (strip)' if st else '', mp.nstr(val[f], 20), lo, hi), flush=True)
print('(v) values: %d comparisons at 160 points (%d on strips/corner), %d outside the enclosure (%.0f CPU-s)' % (
    nv, nstrip, nv_fail, time.process_time() - T0), flush=True)
ok &= nv_fail == 0
# ------------------------------------------------------------------------------------------- d. jets
nd = 0; nd_fail = 0; worst = 0.0; worst_strip_fail = 0
for (i, j), E in sorted(case.el.items()):
    m, h, mv, hv = (float(E[k]) for k in ('m', 'h', 'mv', 'hv'))
    xi_in = (m - 0.45 * h) if i == 1 else (m + 0.45 * h)
    v_in = (mv - 0.4 * hv) if j == 1 else (mv + 0.4 * hv)
    pts = [(xi_in, v_in, -0.6), (xi_in + 0.1 * h, v_in + 0.05, 0.3), (c1 + 0.3 * d, v_in, 0.8), (xi_in, cv - 0.4 * dv, -0.2),
           (c1 - 0.5 * d, cv + 0.6 * dv, 0.55)]                                         # PHI-G's t_b points
    pts += [(rng.uniform(c1 - d, c1 + d), rng.uniform(cv - dv, cv + dv), rng.uniform(-1, 1)),      # corner (four elements)
            (rng.uniform(c1 - d, c1 + d), v_in, rng.uniform(-1, 1)),                               # xi-strip
            ((c1 + 0.97 * d) if i == 1 else (c1 - 0.97 * d), (cv + 0.97 * dv) if j == 1 else (cv - 0.97 * dv), 0.95)]  # far end of U_ij
    cells = cells_at(E, pts)
    F, _ = case.bg(i, j).cell_jets(cells, N)
    for qn, c in enumerate(cells):
        u, v, x = centre(E, c)
        t1 = time.process_time()
        fd = MG.fd_jet(C, u, v, x)
        nb = 0; wq = 0.0
        for ia, a in enumerate(idx):
            for f in PB.FIELDS:
                T = F[f].c[ia]
                c0, r0 = mp.mpf(float(T.c[0][qn])), mp.mpf(float(T.rad[qn]))
                Dh, D2h = fd[tuple(a)][f]
                val = Dh / fact[ia]; tol = (2 * abs(Dh - D2h) + mp.mpf(10) ** -30) / fact[ia]
                nd += 1
                if abs(val - c0) > r0 + tol:
                    nb += 1
                wq = max(wq, float(abs(val - c0) / (r0 + tol)))
        st = strip(pts[qn][0], pts[qn][1])
        nd_fail += nb; worst = max(worst, wq); worst_strip_fail += nb if st else 0
        print('  element (%d,%d) point %d (xi %.5f v %.5f x %.3f)%s: 100 coefficients, %d outside, worst |mine - c0|/(rad + tol) %.3g; '
              'largest FD step-difference %.1e (%.0f CPU-s)' % (i, j, qn, pts[qn][0], pts[qn][1], pts[qn][2], ' strip' if st else '',
              nb, wq, max(float(abs(fd[tuple(a)][f][0] - fd[tuple(a)][f][1])) for a in idx for f in PB.FIELDS), time.process_time() - t1),
              flush=True)
print('(d) jets: %d comparisons at 32 points, %d outside (%d of them on strip/corner points); worst ratio %.3g' % (nd, nd_fail, worst_strip_fail, worst))
ok &= nd_fail == 0
print('TEST (mine):', 'PASS' if ok else 'FAIL', '(%.0f CPU-s)' % (time.process_time() - T0))
