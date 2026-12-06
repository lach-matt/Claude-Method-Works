"""PHI-G test (b) on tB2: every jet coefficient prodbg encloses (fields R, m, n, W, s; every |alpha| <= 3 in (u, v, x))
at the exact centre of a thin cell (the Taylor model at delta = 0: its constant term +- its remainder) against
 b1. central finite differences (steps h and 2h) of the mpmath evaluation of g-hat (prodfl.value_mp, 50 digits, a
     float), tolerance 2 |D_h - D_2h| + 1e-30 (the O(h^2) error estimate);
 b2. the float jets of prodfl.jets_float (g0's jet arithmetic, the definition's sum over all elements), tolerance
     1e-10 (1 + |value|) (float rounding).
Points: per element, the centres of 5 thin cells on the 2^-24 grid: two inside U_ij off the strips, one on the
xi-strip, one on the v-strip, one at the corner where both transitions overlap."""
import sys, os, time, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
import prodfl as PF
from prodbg import TK, BJ
import mpmath as mp

D = PB.HERE + '/tB2'
case = PB.Case(D + '/case.txt', PB.HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt', keep_ints=True)
TK.set_order(3)
N = 3
idx = BJ.basis(N)[0]
fact = BJ.basis(N)[3]
g24 = 2.0 ** -24
L = PB.LAYOUTS['1A']
c1, d = float(L['c'][0]), float(L['d']); cv, dv = 2.0, 3 / 80
q = lambda F_: mp.mpf(F_.numerator) / F_.denominator
ok = True
stats = dict(b1=[0, 0], b2=[0, 0], worst_b1=0.0, worst_b2=0.0)
T0 = time.process_time()
for (i, j), E in sorted(case.el.items()):
    bg = case.bg(i, j)
    m, h, mv, hv = (float(E[k]) for k in ('m', 'h', 'mv', 'hv'))
    xi_in = (m - 0.45 * h) if i == 1 else (m + 0.45 * h)
    v_in = (mv - 0.4 * hv) if j == 1 else (mv + 0.4 * hv)
    pts = [(xi_in, v_in, -0.6), (xi_in + 0.1 * h, v_in + 0.05, 0.3), (c1 + 0.3 * d, v_in, 0.8), (xi_in, cv - 0.4 * dv, -0.2),
           (c1 - 0.5 * d, cv + 0.6 * dv, 0.55)]
    cells = []
    for (xi, v, x) in pts:
        t = round((xi - m) / h / g24) * g24; s = round((v - mv) / hv / g24) * g24; xq = round(x / g24) * g24
        cells.append([[t - g24, t + g24], [s - g24, s + g24], [xq - g24, xq + g24]])
    cells = np.array(cells)
    F, (Ut, Vt, X) = bg.cell_jets(cells, N)
    # float jets at the same centres
    U_ = np.array([float(-1 + mp.sinh(q(E['m']) + q(E['h']) * c[0].mean()) / 500) for c in cells])
    V_ = np.array([float(q(E['mv']) + q(E['hv']) * c[1].mean()) for c in cells]); X_ = cells[:, 2].mean(axis=1)
    Ff = PF.jets_float(case, U_, V_, X_, N)
    for qn, c in enumerate(cells):
        with mp.workdps(50):
            u = -1 + mp.sinh(q(E['m']) + q(E['h']) * mp.mpf(c[0].mean())) / 500
            v = q(E['mv']) + q(E['hv']) * mp.mpf(c[1].mean()); x = mp.mpf(c[2].mean())
            fd = PF.fd_derivs(case, u, v, x, N, h=1e-10)
        worst1 = 0.0; worst2 = 0.0; nb1 = 0; nb2 = 0
        for ia, a in enumerate(idx):
            for f in PB.FIELDS:
                T = F[f].c[ia]
                c0, r0 = float(T.c[0][qn]), float(T.rad[qn])
                Dh, D2h = fd[a][f]
                val = Dh / fact[ia]; tol = (2 * abs(Dh - D2h) + mp.mpf(10) ** -30) / fact[ia]
                exc = float(abs(val - c0) - r0 - tol)
                if exc > 0:
                    nb1 += 1
                worst1 = max(worst1, float(abs(val - c0)) / (r0 + float(tol)) if r0 + float(tol) > 0 else 0.0)
                vf = Ff[f].c[ia][qn]
                tol2 = 1e-10 * (1 + abs(vf))
                if abs(vf - c0) > r0 + tol2:
                    nb2 += 1
                worst2 = max(worst2, abs(vf - c0) / (r0 + tol2))
                stats['b1'][0] += 1; stats['b2'][0] += 1
        stats['b1'][1] += nb1; stats['b2'][1] += nb2
        stats['worst_b1'] = max(stats['worst_b1'], worst1); stats['worst_b2'] = max(stats['worst_b2'], worst2)
        ok &= nb1 == 0 and nb2 == 0
        rads = {f: float(np.max(F[f].c.rad[:, qn])) for f in PB.FIELDS}
        print('element (%d,%d) point %d (t %.6f s %.6f x %.4f): b1 outside %d (worst |diff|/(rad+tol) %.3f), b2 outside %d (worst %.3f); '
              'largest Taylor-model remainder over the 20 coefficients: %s' % (i, j, qn, c[0].mean(), c[1].mean(), c[2].mean(), nb1, worst1,
                                                                               nb2, worst2, {f: '%.1e' % r for f, r in rads.items()}), flush=True)
print('b1: %d comparisons, %d outside; b2: %d comparisons, %d outside; worst ratios %.3f, %.3f' % (
    stats['b1'][0], stats['b1'][1], stats['b2'][0], stats['b2'][1], stats['worst_b1'], stats['worst_b2']))
print('TEST (b):', 'PASS' if ok else 'FAIL', '(%.1f CPU-s)' % (time.process_time() - T0))
json.dump(stats, open(PB.HERE + '/t_b.json', 'w'))
