"""RIG-COND: sup |R^| (Lam^R_0) over a case's domain by branch and bound with the closed form (rnew) on order-K Taylor
models, proved (outward-rounded ball / TMK arithmetic) as an enclosure [L, U] of the supremum over the stated set.
Sets: 'rect' = the chart rectangle t in [-1, t(u*)^], sigma, x in [-1, 1] (it contains D^kappa); 'dk' = D^kappa itself,
D^kappa = {tau1 <= u*, tau2 <= v*} in [-10, u*] x [1/2, v*] x [-1, 1]_x, tau1 = u + kap'(v - 1/2), tau2 = v + kap(u + 10),
kap = kap' = 0.01, v* = 3.5 (rigio.tilt): a cell that provably misses D^kappa (ball bounds at its lower corner, where
tau1 and tau2 are smallest) is dropped; a cell that may meet it is kept whole (a valid cover).
Level 0: a tensor-product grid NT x NS x NX (endpoints on the 2^-24 grid).  A kept cell whose upper bound exceeds
L (1 + TOL) is bisected in all three directions.  L is the best proved lower bound of the supremum over the set: the max
of the lower bounds of cells that provably meet the set, and rigorous point values (thin balls at the background's exact
point jets) at a point of the set in the cell with the largest upper bound, re-evaluated at every level.  A list on
which a model fails (a range reaching 0) is halved; a single failing cell gets [0, inf] and is refined.
State is saved after every level (resumable: --resume).
usage: bnbfull.py SEED DOM K NT NS NX TOL MAXLEV rect|dk [--resume]"""
import sys, os, time, json, math, pickle, numpy as np
sys.path.insert(0, '../g0')
import cells as CL, cells3 as C3, rnew as RN, tmk as TK, ball as BL
a = [x for x in sys.argv[1:] if not x.startswith('--')]
SEED, DOM, Kk, NT, NS, NX, TOL, MAXLEV, SET = int(a[0]), a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), float(a[6]), int(a[7]), a[8]
assert SET in ('rect', 'dk')
RESUME = '--resume' in sys.argv
TK.set_order(Kk)
bg = CL.Background(SEED)
tag = 'aud1p_s%d_%s_K%d_%s' % (SEED, DOM, Kk, SET) + ('' if TOL == 0.01 else '_T%g' % TOL)
ch = CL.CHART
USTAR = -2.0 if DOM == 'A' else -1.1
US_LO, US_HI = (-2.0, -2.0) if DOM == 'A' else (-1.1 - 4.5e-16, -1.1 + 4.5e-16)     # the real u* lies in [US_LO, US_HI]
VSTAR = 3.5
KAP = BL.Ball(np.array(0.01), np.array(2e-18))
def t_of_u_upper(us):
    w = BL.asball(-(us + 1.0)) / ch.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return math.ceil(float(((xi - ch.xa) / ch.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
t_end = t_of_u_upper(-2.0) if DOM == 'A' else 1.0
# RIG-AUD1: the chart's t = -1 is u = -10 + 1.05e-15 and t = 1 is u = -11/10 - 7.4e-17; extend both ends to the 2^-24 grid
def _t_of_w(wball):
    xi = -((wball + (wball * wball + 1.0).sqrt()).log())
    return (xi - ch.xa) / ch.h - 1.0
T_START = math.floor(float(_t_of_w(BL.Ball(np.array(9.0), np.array(0.0)) / ch.a).lower()) / CL.SNAP) * CL.SNAP   # u = -10 exactly
if DOM == 'S':
    t_end = math.ceil(float(_t_of_w(BL.Ball(np.array(0.1), np.array(1e-17)) / ch.a).upper()) / CL.SNAP) * CL.SNAP   # u = -11/10 exactly
def taus(t, s):
    """balls of tau1, tau2 at chart points (t, s) (arrays)"""
    u = ((BL.asball(np.asarray(t, float)) + 1.0) * ch.h + ch.xa).sinh() * ch.a + (-1.0)
    v = (BL.asball(np.asarray(s, float)) * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
    return u + KAP * (v + (-0.5)), v + KAP * (u + 10.0), u
def flags(bx):
    """(may meet the set, provably meets the set) per cell"""
    if SET == 'rect':
        return np.ones(len(bx), bool), np.ones(len(bx), bool)
    t1, t2, u = taus(bx[:, 0, 0], bx[:, 1, 0])
    may = ~((t1.lower() > US_HI) | (t2.lower() > VSTAR))
    sure = (t1.upper() <= US_LO) & (t2.upper() <= VSTAR) & (u.upper() <= US_LO)
    return may, sure
def ivals(lo, hi, n):
    p = CL.snap(np.linspace(lo, hi, n + 1)); p[0], p[-1] = lo, hi
    return [(float(p[i]), float(p[i + 1])) for i in range(n)]
def point_in_set(box):
    """a grid point of the set in the cell (the centre, with t lowered onto the set's boundary if need be), or None"""
    tp, sp_, xp = (float(CL.snap(0.5 * (box[i, 0] + box[i, 1]))) for i in range(3))
    if DOM == 'A': tp = min(tp, t_end - CL.SNAP)
    if SET == 'dk':
        v = ch.v_of_s(sp_) if hasattr(ch, 'v_of_s') else (sp_ * (ch.vb - ch.va) + ch.va + ch.vb) / 2
        ub = USTAR - 0.01 * (v - 0.5)
        tb = (np.arcsinh((ub + 1) / ch.a) - ch.xa) / ch.h - 1
        tp = min(tp, math.floor(tb / CL.SNAP) * CL.SNAP)
        for _ in range(6):
            t1, t2, u = taus(np.array([tp]), np.array([sp_]))
            if t1.upper()[0] <= US_LO and t2.upper()[0] <= VSTAR and u.upper()[0] <= US_LO and tp >= -1.0: break
            tp -= CL.SNAP
        else:
            return None
    return tp, sp_, xp
def point_lower(box):
    pt = point_in_set(box)
    if pt is None: return 0.0, None
    tp, sp_, xp = pt
    Fp, (Up, Vp, Xp) = CL.cell_jets(bg, [(tp, tp)], [(sp_, sp_)], [(xp, xp)], 2, point=True)
    Sp, _ = RN.rsq(Fp, Xp, Up, RN.ArRig)
    return math.sqrt(max(float(Sp.lower().ravel()[0]), 0.0)) * (1 - 4 * BL.U), pt
NFAIL = [0]
def _eval(bx):
    try:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, bx, 2)
        return RN.rnorm_bounds(F, Xt, Ut)
    except AssertionError:
        if len(bx) == 1:
            NFAIL[0] += 1
            return np.array([np.inf]), np.array([0.0])
        h = len(bx) // 2
        u1, l1 = _eval(bx[:h]); u2, l2 = _eval(bx[h:])
        return np.concatenate([u1, u2]), np.concatenate([l1, l2])
def evaluate(boxes, batch=2048):
    up = np.zeros(len(boxes)); lo = np.zeros(len(boxes))
    for b0 in range(0, len(boxes), batch):
        up[b0:b0 + batch], lo[b0:b0 + batch] = _eval(boxes[b0:b0 + batch])
    return up, lo
T0 = time.time()
if RESUME and os.path.exists(tag + '.pkl'):
    st = pickle.load(open(tag + '.pkl', 'rb'))
    print('resumed at level %d' % st['lev'], flush=True)
else:
    tI, sI, xI = ivals(T_START, t_end, NT), ivals(-1.0, 1.0, NS), ivals(-1.0, 1.0, NX)
    boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(NT) for j in range(NS) for k in range(NX)])
    try:
        F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
        up, lo = RN.rnorm_bounds(F, Xt, Ut); up, lo = up.ravel(), lo.ravel()
    except AssertionError:
        up, lo = evaluate(boxes)
    may, sure = flags(boxes)
    st = dict(lev=0, boxes=boxes[may], up=up[may], lo=lo[may], sure=sure[may], computed=len(boxes), dropped=int((~may).sum()),
              Lpt=0.0, pt=None, log=[], t_end=t_end, time=time.time() - T0)
    pickle.dump(st, open(tag + '.pkl', 'wb'))
tstart = time.time() - st['time']
while True:
    boxes, up, lo, sure = st['boxes'], st['up'], st['lo'], st['sure']
    ib = int(np.argmax(up))
    Lp, pt = point_lower(boxes[ib])
    if Lp > st['Lpt']: st['Lpt'], st['pt'] = Lp, pt
    Lc = float(lo[sure].max()) if sure.any() else 0.0
    L = max(Lc, st['Lpt']); Ub = float(up.max())
    hot = up > L * (1 + TOL)
    vol = float(np.prod(boxes[:, :, 1] - boxes[:, :, 0], axis=1).sum())
    rec = dict(level=st['lev'], cells=len(boxes), computed=st['computed'], dropped=st['dropped'], failed=NFAIL[0], lower=L, lower_cells=Lc,
               lower_point=st['Lpt'], point=st['pt'], upper=Ub, gap=Ub / L - 1 if L > 0 else None, hot=int(hot.sum()),
               argmax_upper_box=boxes[ib].tolist(), cover_volume=vol, time_s=time.time() - tstart)
    st['log'].append(rec)
    print('level %d: %d cells (%d computed, %d dropped as outside), sup |R^| in [%.6f, %.6f] (gap %.3g; cells %.6f, point %.6f), %d hot, %d failed; %.0fs'
          % (st['lev'], len(boxes), st['computed'], st['dropped'], L, Ub, Ub / L - 1 if L > 0 else np.inf, Lc, st['Lpt'], hot.sum(), NFAIL[0], time.time() - tstart), flush=True)
    if not hot.any() or st['lev'] >= MAXLEV:
        break
    hb = boxes[hot]
    m = 0.5 * (hb[:, :, 0] + hb[:, :, 1])
    kids = []
    for bits in range(8):
        chb = hb.copy()
        for ax in range(3):
            if (bits >> ax) & 1: chb[:, ax, 0] = m[:, ax]
            else: chb[:, ax, 1] = m[:, ax]
        kids.append(chb)
    kids = np.concatenate(kids)
    may, sk = flags(kids)
    st['dropped'] += int((~may).sum()); kids = kids[may]; sk = sk[may]
    u2, l2 = evaluate(kids)
    st['boxes'] = np.concatenate([boxes[~hot], kids]); st['up'] = np.concatenate([up[~hot], u2]); st['lo'] = np.concatenate([lo[~hot], l2])
    st['sure'] = np.concatenate([sure[~hot], sk])
    st['computed'] += len(kids); st['lev'] += 1; st['time'] = time.time() - tstart
    pickle.dump(st, open(tag + '.pkl', 'wb'))
res = dict(seed=SEED, dom=DOM, K=Kk, set=SET, n0=[NT, NS, NX], tol=TOL, t_end=t_end, levels=st['log'], lower=L, upper=Ub,
           gap=Ub / L - 1 if L > 0 else None, computed=st['computed'], total_s=time.time() - tstart, done=not hot.any())
json.dump(res, open(tag + '.json', 'w'), indent=1)
print('RESULT %s: sup |R^| over %s in [%.6f, %.6f] (gap %.3g), %d cells computed, %.0fs, %s'
      % (tag, 'the rectangle' if SET == 'rect' else 'D^kappa', L, Ub, Ub / L - 1, st['computed'], time.time() - tstart,
         'complete' if not hot.any() else 'NOT complete'), flush=True)
