"""R-WP-CPF: does cpfself's containment check kill a wrong formula?  Same cells, points and quantities as
t_contain_parity_phase (sides A and B, 2^-10).  Wrong formulas tried in place of the TMK upper end U:
 (w1) the centre value itself (no width, no remainder) -- cpfself's own control is this lowered by 1e-6 and tested at the
      centre only;
 (w2) the centre value raised by half the TMK's excess over it (an upper end that is too small by half its width).
A wrong formula is killed if some quantity at some of the three points exceeds it.  usage: contctl.py CODE OUT"""
import sys, json, time
sys.path.insert(0, sys.argv[1])
import numpy as np
import cpfp, ffloat, cpl, tmk as TK, cells as CL
TK.set_order(3)
t0 = time.process_time(); out = {}
for side, c, mm in (('A', (-0.0625, -0.3125, -0.5), 1), ('B', (-0.0625, -0.3125, 0.5), 0)):
    k = 10
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
    bg = CL.Background(1)
    U_ = cpfp.cell_F(bg, bx, mmax=mm, batch=1)
    Cc = cpfp.cell_F(bg, bx, mmax=mm, batch=1, centres=True)
    h = 0.9 * 2.0 ** -k
    jb, rc, rk = cpl.rho_plan(bx, side)
    xr = 2 * rc[0] ** 2 - 1 if side == 'A' else 1 - 2 * rc[0] ** 2
    pts = [(c[0], c[1], xr), tuple(ci + h for ci in c), (c[0] - h, c[1] + h, c[2] - h)]
    fl = ffloat.point_F(1, pts, mm, phases=(0,))
    ok = all(U_[q][0] >= fl['%d_0' % i][q] for q in U_ for i in range(3))
    w1 = {q: max(fl['%d_0' % i][q] / Cc[q][0] - 1 for i in range(3)) for q in Cc}
    w2u = {q: Cc[q][0] + 0.5 * (U_[q][0] - Cc[q][0]) for q in Cc}
    w2 = {q: max(fl['%d_0' % i][q] / w2u[q] - 1 for i in range(3)) for q in Cc}
    own = any(Cc[q][0] * (1 - 1e-6) < fl['0_0'][q] for q in Cc)
    res = dict(ok=ok, own_control_caught=own, w1_killed=any(v > 0 for v in w1.values()), w1_quantities_killed=sorted(q for q, v in w1.items() if v > 0),
               w1_n=len(w1), w2_killed=any(v > 0 for v in w2.values()), w2_quantities_killed=sorted(q for q, v in w2.items() if v > 0),
               excess_U_over_centre={q: U_[q][0] / Cc[q][0] - 1 for q in Cc}, corner_over_centre=w1)
    out[side] = res
    print(side, 'ok', ok, '| own control caught', own, '| w1 (centre value) killed', res['w1_killed'], '%d of %d quantities' % (len(res['w1_quantities_killed']), len(w1)),
          '| w2 (half width) killed', res['w2_killed'], '%d of %d' % (len(res['w2_quantities_killed']), len(w2)), flush=True)
out['cpu'] = time.process_time() - t0
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print('cpu %.1f' % out['cpu'])
