"""RIG-FAST: rig3c/bnbfull.py's branch and bound, unchanged in its logic, run with the modules of CODEDIR (rig3c = the old
TMK, rig3f = the new), with CPU time (process_time) split per level into jets and formula.  Writes bench/<code>_<tag>.json
(no pickle, no resume).  usage: bnbbench.py CODEDIR SEED DOM K NT NS NX TOL MAXLEV rect|dk"""
import sys, os, time, json, math, numpy as np
CODEDIR = os.path.abspath(sys.argv[1]); del sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') not in (HERE, os.getcwd())]
sys.path.insert(0, CODEDIR)
import cells as CL, cells3 as C3, rnew as RN, tmk as TK, ball as BL, bjet as BJ, rfrm
for m in (CL, C3, RN, TK, BL, BJ, rfrm):
    assert os.path.dirname(os.path.abspath(m.__file__)) == CODEDIR, m.__file__
CODE = os.path.basename(CODEDIR)
TJ = [0.0]; TF = [0.0]
a = [x for x in sys.argv[1:] if not x.startswith('--')]
SEED, DOM, Kk, NT, NS, NX, TOL, MAXLEV, SET = int(a[0]), a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), float(a[6]), int(a[7]), a[8]
assert SET in ('rect', 'dk')
RESUME = False
TK.set_order(Kk)
bg = CL.Background(SEED)
tag = 'bnbfull_s%d_%s_K%d_%s' % (SEED, DOM, Kk, SET) + ('' if TOL == 0.01 else '_T%g' % TOL)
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
        c0 = time.process_time()
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, bx, 2)
        c1 = time.process_time(); TJ[0] += c1 - c0
        r = RN.rnorm_bounds(F, Xt, Ut)
        TF[0] += time.process_time() - c1
        return r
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
T0 = time.time(); C0 = time.process_time(); PERLEV = []
if RESUME and os.path.exists(tag + '.pkl'):
    raise SystemExit
    print('resumed at level %d' % st['lev'], flush=True)
else:
    tI, sI, xI = ivals(-1.0, t_end, NT), ivals(-1.0, 1.0, NS), ivals(-1.0, 1.0, NX)
    boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(NT) for j in range(NS) for k in range(NX)])
    try:
        c0 = time.process_time()
        F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
        c1 = time.process_time(); TJ[0] += c1 - c0
        up, lo = RN.rnorm_bounds(F, Xt, Ut); up, lo = up.ravel(), lo.ravel()
        TF[0] += time.process_time() - c1
    except AssertionError:
        up, lo = evaluate(boxes)
    PERLEV.append(dict(level=0, n=len(boxes), jets_s=TJ[0], formula_s=TF[0], cpu_s=time.process_time() - C0)); TJ[0] = TF[0] = 0.0
    may, sure = flags(boxes)
    st = dict(lev=0, boxes=boxes[may], up=up[may], lo=lo[may], sure=sure[may], computed=len(boxes), dropped=int((~may).sum()),
              Lpt=0.0, pt=None, log=[], t_end=t_end, time=time.time() - T0)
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
    c0 = time.process_time(); u2, l2 = evaluate(kids)
    PERLEV.append(dict(level=st['lev'] + 1, n=len(kids), jets_s=TJ[0], formula_s=TF[0], cpu_s=time.process_time() - c0)); TJ[0] = TF[0] = 0.0
    st['boxes'] = np.concatenate([boxes[~hot], kids]); st['up'] = np.concatenate([up[~hot], u2]); st['lo'] = np.concatenate([lo[~hot], l2])
    st['sure'] = np.concatenate([sure[~hot], sk])
    st['computed'] += len(kids); st['lev'] += 1; st['time'] = time.time() - tstart
res = dict(code=CODE, perlevel=PERLEV, cpu_total_s=time.process_time() - C0, final_boxes=st['boxes'].tolist(), final_up=st['up'].tolist(), final_lo=st['lo'].tolist(), seed=SEED, dom=DOM, K=Kk, set=SET, n0=[NT, NS, NX], tol=TOL, t_end=t_end, levels=st['log'], lower=L, upper=Ub,
           gap=Ub / L - 1 if L > 0 else None, computed=st['computed'], total_s=time.time() - tstart, done=not hot.any())
json.dump(res, open(os.path.join(HERE, 'bench', CODE + '_' + tag + '.json'), 'w'))
print('RESULT %s: sup |R^| over %s in [%.6f, %.6f] (gap %.3g), %d cells computed, %.0fs, %s'
      % (tag, 'the rectangle' if SET == 'rect' else 'D^kappa', L, Ub, Ub / L - 1, st['computed'], time.time() - tstart,
         'complete' if not hot.any() else 'NOT complete'), flush=True)
