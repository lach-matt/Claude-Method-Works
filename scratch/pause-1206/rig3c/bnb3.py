"""RIG-COND task 3: the RIG-S2 pilot with the closed-form |R^|: sup |R^| over the (2, D_A) box of bnb_demo_s2.json
(RIG-S2: [3.91546, 3.99142], 2,048 cells of width 2^-7, order 3, 130 s, coordinate form).
Lower bound: the larger of (i) the max over cells of the cell lower bound (RIG-S2's) and (ii) a rigorous point value
(thin balls at the background's exact point jets) at the best float point of a 33^3 grid of the box (any point of the
box bounds the sup from below).  Upper bound: the max over cells of the TMK upper bound; a cell whose upper bound
exceeds L (1 + TOL) is bisected in all three directions.
usage: bnb3.py K E0 TOL LEVELS   (level-0 cells of full width 2^-E0)"""
import sys, time, json, math, numpy as np
sys.path.insert(0, '../g0')
import sources as S0
import cells as CL, cells3 as C3, rnew as RN, tmk as TK, ball as BL
Kk, E0, TOL, LEV = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
TK.set_order(Kk)
SEED = 2
box = json.load(open('../rig2/bnb_demo_s2.json'))['box']
bg = CL.Background(SEED)
T0 = time.time()
# (ii) the point lower bound
Z = np.load(CL.APP[SEED]); Cd = {k: Z[k] for k in Z.files}
tg, sg, xg = (np.linspace(b[0], b[1], 33) for b in box)
Ff, Uf, Vf, Xf = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
f = RN.rnorm_float(Ff, Xf, Uf)
i, j, k = np.unravel_index(np.argmax(f), f.shape)
pt = (float(CL.snap(tg[i])), float(CL.snap(sg[j])), float(CL.snap(xg[k])))
Fp, (Up, Vp, Xp) = CL.cell_jets(bg, [(pt[0], pt[0])], [(pt[1], pt[1])], [(pt[2], pt[2])], 2, point=True)
Sp, _ = RN.rsq(Fp, Xp, Up, RN.ArRig)
Lp = math.sqrt(max(float(Sp.lower().ravel()[0]), 0.0)) * (1 - 4 * BL.U)
tpt = time.time() - T0
print('point (t, s, x) = %s: float %.6f, proved >= %.6f (%.1fs)' % (pt, f.max(), Lp, tpt), flush=True)
H0 = 2.0 ** -E0
def grid(lo, hi, h): n = int(round((hi - lo) / h)); assert abs(lo + n * h - hi) < 1e-15; return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
tI, sI, xI = [grid(b[0], b[1], H0) for b in box]
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
up, lw = RN.rnorm_bounds(F, Xt, Ut)
boxes = np.array([[tI[a], sI[b], xI[c]] for a in range(len(tI)) for b in range(len(sI)) for c in range(len(xI))])
up = up.ravel(); lw = lw.ravel()
ncomp = len(boxes)
log = {'K': Kk, 'E0': E0, 'tol': TOL, 'box': box, 'point': pt, 'point_float': float(f.max()), 'point_lower': Lp, 'levels': []}
for lev in range(LEV + 1):
    Lc = float(lw.max()); L = max(Lc, Lp); Ub = float(up.max())
    hot = up > L * (1 + TOL)
    rec = dict(level=lev, cells=len(boxes), computed=ncomp, lower=L, lower_cells=Lc, upper=Ub, gap=Ub / L - 1, gap_cells_only=Ub / Lc - 1,
               hot=int(hot.sum()), time_s=time.time() - T0)
    log['levels'].append(rec)
    print('level %d: %d cells (%d computed), sup |R^| in [%.5f, %.5f] (gap %.3g; RIG-S2-style cells-only lower %.5f, gap %.3g), %d hot; %.1fs'
          % (lev, len(boxes), ncomp, L, Ub, Ub / L - 1, Lc, Ub / Lc - 1, hot.sum(), time.time() - T0), flush=True)
    if lev == LEV or not hot.any():
        break
    hb = boxes[hot]; m = 0.5 * (hb[:, :, 0] + hb[:, :, 1])
    kids = []
    for bits in range(8):
        ch = hb.copy()
        for ax in range(3):
            if (bits >> ax) & 1: ch[:, ax, 0] = m[:, ax]
            else: ch[:, ax, 1] = m[:, ax]
        kids.append(ch)
    kids = np.concatenate(kids)
    u2 = np.zeros(len(kids)); l2 = np.zeros(len(kids))
    for b0 in range(0, len(kids), 2048):
        Fc, (U2, V2, X2) = C3.cell_jets_tmk_shared(bg, kids[b0:b0 + 2048], 2)
        u2[b0:b0 + 2048], l2[b0:b0 + 2048] = RN.rnorm_bounds(Fc, X2, U2)
    ncomp += len(kids)
    boxes = np.concatenate([boxes[~hot], kids]); up = np.concatenate([up[~hot], u2]); lw = np.concatenate([lw[~hot], l2])
log.update(lower=L, upper=Ub, gap=Ub / L - 1, computed=ncomp, total_s=time.time() - T0, done=not hot.any())
print('RESULT K=%d E0=%d TOL=%g: sup |R^| over the box in [%.5f, %.5f], gap %.3g, %d cells computed, %.1fs total (%.1fs of it the point bound)'
      % (Kk, E0, TOL, L, Ub, Ub / L - 1, ncomp, time.time() - T0, tpt), flush=True)
json.dump(log, open('bnb3_K%d_E%d_T%g.json' % (Kk, E0, TOL), 'w'), indent=1)
