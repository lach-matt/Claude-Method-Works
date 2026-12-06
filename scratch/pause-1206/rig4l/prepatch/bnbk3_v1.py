"""RIG-LIE task 2: K3 = sup over D^kappa of k3 (N = 4) by branch and bound, the letters bounded per cell by the chart
engine (letters.py: TMK of order K or Ball) and k3 evaluated upward per cell (k3b.py), maxima taken cell by cell.

Cells and the D^kappa filter are bnbfull.py's (RIG-COND): level 0 a tensor grid NT x NS x NX over t in [-1, t_end],
sigma, x in [-1, 1] (endpoints on the 2^-24 grid; NX even, so no cell straddles x = 0); a cell that provably misses
D^kappa is dropped, a cell that may meet it is kept whole.  A kept cell whose upper bound of k3 exceeds L (1 + TOL) is
bisected in all three directions.  L is a proved lower bound of K3: k3 at points of D^kappa (thin balls at the
background's point jets) with each letter replaced by a proved lower bound of its fibre supremum at the point: the
T-words (mode 0, so their norms do not depend on the phase) and, for each real word, its value at the phase (0, 0)
reconstructed from the complex words' frame components -- here only the T-words are used (a valid, smaller lower bound).
usage: bnbk3.py SEED DOM MODE K NT NS NX TOL MAXLEV [--resume] [--batch B]"""
import sys, os, time, json, math, pickle, itertools, numpy as np
import cells as CL, cells3 as C3, tmk as TK, ball as BL, che as CH, letters as LT, k3b as KB
from ball import Ball, U, ETA

a = [x for x in sys.argv[1:] if not x.startswith('--')]
SEED, DOM, MODE, Kk, NT, NS, NX, TOL, MAXLEV = int(a[0]), a[1], a[2], int(a[3]), int(a[4]), int(a[5]), int(a[6]), float(a[7]), int(a[8])
RESUME = '--resume' in sys.argv
BATCH = int(sys.argv[sys.argv.index('--batch') + 1]) if '--batch' in sys.argv else 256
TK.set_order(Kk)
bg = CL.Background(SEED)
SB, NU = KB.case_consts(SEED, DOM)
tag = 'bnbk3_s%d_%s_%s_K%d' % (SEED, DOM, MODE, Kk)
ch = CL.CHART
USTAR = -2.0 if DOM == 'A' else -1.1
US_LO, US_HI = (-2.0, -2.0) if DOM == 'A' else (-1.1 - 4.5e-16, -1.1 + 4.5e-16)
VSTAR = 3.5
KAP = BL.Ball(np.array(0.01), np.array(2e-18))


def t_of_u_upper(us):
    w = BL.asball(-(us + 1.0)) / ch.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return math.ceil(float(((xi - ch.xa) / ch.h - 1.0).upper()) / CL.SNAP) * CL.SNAP


t_end = t_of_u_upper(-2.0) if DOM == 'A' else 1.0
# RIG-AUD1 (M2): the chart's t = -1 is u = -10 + 1.05e-15 and t = 1 is u = -11/10 - 7.4e-17; both ends are extended to
# the 2^-24 grid in ball arithmetic (bnbfull_aud1.py's filter), so that the level-0 cells cover D^kappa
def _t_of_w(wball):
    xi = -((wball + (wball * wball + 1.0).sqrt()).log())
    return (xi - ch.xa) / ch.h - 1.0
T_START = math.floor(float(_t_of_w(BL.Ball(np.array(9.0), np.array(0.0)) / ch.a).lower()) / CL.SNAP) * CL.SNAP   # u = -10
if DOM == 'S':
    t_end = math.ceil(float(_t_of_w(BL.Ball(np.array(0.1), np.array(1e-17)) / ch.a).upper()) / CL.SNAP) * CL.SNAP   # u = -11/10


def taus(t, s):
    u = ((BL.asball(np.asarray(t, float)) + 1.0) * ch.h + ch.xa).sinh() * ch.a + (-1.0)
    v = (BL.asball(np.asarray(s, float)) * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
    return u + KAP * (v + (-0.5)), v + KAP * (u + 10.0), u


def flags(bx):
    t1, t2, u = taus(bx[:, 0, 0], bx[:, 1, 0])
    may = ~((t1.lower() > US_HI) | (t2.lower() > VSTAR))
    sure = (t1.upper() <= US_LO) & (t2.upper() <= VSTAR) & (u.upper() <= US_LO)
    return may, sure


def ivals(lo, hi, n):
    p = CL.snap(np.linspace(lo, hi, n + 1)); p[0], p[-1] = lo, hi
    return [(float(p[i]), float(p[i + 1])) for i in range(n)]


def point_in_set(box):
    tp, sp_, xp = (float(CL.snap(0.5 * (box[i, 0] + box[i, 1]))) for i in range(3))
    if DOM == 'A': tp = min(tp, t_end - CL.SNAP)
    v = (sp_ * (ch.vb - ch.va) + ch.va + ch.vb) / 2
    ub = USTAR - 0.01 * (v - 0.5)
    tb = (np.arcsinh((ub + 1) / ch.a) - ch.xa) / ch.h - 1
    tp = min(tp, math.floor(tb / CL.SNAP) * CL.SNAP)
    for _ in range(6):
        t1, t2, u = taus(np.array([tp]), np.array([sp_]))
        if t1.upper()[0] <= US_LO and t2.upper()[0] <= VSTAR and u.upper()[0] <= US_LO and tp >= T_START: break
        tp -= CL.SNAP
    else:
        return None
    return tp, sp_, xp


def k3_of(lt):
    up, terms, cs = KB.k3(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, NU)
    return up


def point_lower(box):
    """a proved lower bound of k3 at a point of D^kappa in the cell: T-words only, thin balls"""
    pt = point_in_set(box)
    if pt is None: return 0.0, None, None
    tp, sp_, xp = pt
    Fp, (Up, Vp, Xp) = CL.cell_jets(bg, [(tp, tp)], [(sp_, sp_)], [(xp, xp)], 5, point=True)
    Fl = {k: CH.BJet(v.c.reshape((v.c.shape[0], -1)), 5) for k, v in Fp.items()}
    side = 'A' if xp <= 0 else 'B'
    C = CH.Chart(Fl, Up.reshape(-1), Xp.reshape(-1), 5, side=side)
    W = LT.Words(C)
    def lo_norm(kind, w):
        T_ = W.get(kind, 0, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            return float(Fv.c[0].abslo()[0])
        S = C.norm2(T_)
        return math.sqrt(max(float(S.c[0].lower()[0]), 0.0)) * (1 - 4 * U)
    L = []
    best = 0.0
    for m in range(3):
        w = (0,) * m
        best = max(best, lo_norm('P', w), lo_norm('G1', w), lo_norm('G2', w), lo_norm('G3', w))
        L.append(best)
    LR = [lo_norm('R', (0,) * m) for m in range(4)]
    H = [lo_norm('H', (0,) * m) for m in range(3)]
    lt = {'L': [np.array([v]) for v in L], 'LR': [np.array([v]) for v in LR], 'H': [np.array([v]) for v in H]}
    # a lower bound of k3: k3 nondecreasing, evaluated at lower bounds; the Ball result's lower end
    up, terms, cs = KB.k3(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, NU)
    return float(KB.k3.lower[0]), pt, {'L': L, 'LR': LR, 'H': H}


NFAIL = [0]


def _eval(bx):
    try:
        lt, tm = LT.cell_letters(bg, bx, 5, MODE)
        return k3_of(lt), lt
    except AssertionError as ex:
        if len(bx) == 1:
            NFAIL[0] += 1
            z = np.zeros(1)
            return np.array([np.inf]), {'L': [z] * 3, 'LR': [z] * 4, 'H': [z] * 3}
        h = len(bx) // 2
        u1, l1 = _eval(bx[:h]); u2, l2 = _eval(bx[h:])
        cat = lambda A, B: [np.concatenate([x, y]) for x, y in zip(A, B)]
        return np.concatenate([u1, u2]), {k: cat(l1[k], l2[k]) for k in ('L', 'LR', 'H')}


def evaluate(boxes):
    up = np.zeros(len(boxes)); LTt = {'L': [np.zeros(len(boxes)) for _ in range(3)], 'LR': [np.zeros(len(boxes)) for _ in range(4)],
                                     'H': [np.zeros(len(boxes)) for _ in range(3)]}
    for b0 in range(0, len(boxes), BATCH):
        u, lt = _eval(boxes[b0:b0 + BATCH])
        up[b0:b0 + BATCH] = u
        for k in LTt:
            for i in range(len(LTt[k])):
                LTt[k][i][b0:b0 + BATCH] = lt[k][i]
        print('  batch %d/%d  %.0fs' % (b0 // BATCH + 1, (len(boxes) + BATCH - 1) // BATCH, time.time() - T0), flush=True)
    return up, LTt


T0 = time.time()
if RESUME and os.path.exists(tag + '.pkl'):
    st = pickle.load(open(tag + '.pkl', 'rb'))
    print('resumed at level %d' % st['lev'], flush=True)
else:
    tI, sI, xI = ivals(T_START, t_end, NT), ivals(-1.0, 1.0, NS), ivals(-1.0, 1.0, NX)
    boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(NT) for j in range(NS) for k in range(NX)])
    may, sure = flags(boxes)
    boxes = boxes[may]; sure = sure[may]
    up, lt = evaluate(boxes)
    st = dict(lev=0, boxes=boxes, up=up, lt=lt, sure=sure, computed=len(boxes), dropped=int((~may).sum()), Lpt=0.0, pt=None,
              ptlet=None, log=[], t_end=t_end, time=time.time() - T0)
    pickle.dump(st, open(tag + '.pkl', 'wb'))
tstart = time.time() - st['time']
while True:
    boxes, up, sure = st['boxes'], st['up'], st['sure']
    order = np.argsort(-up)
    for ib in order[:3]:
        Lp, pt, plet = point_lower(boxes[ib])
        if Lp > st['Lpt']: st['Lpt'], st['pt'], st['ptlet'] = Lp, pt, plet
    L = st['Lpt']; Ub = float(up.max())
    hot = up > L * (1 + TOL)
    ib = int(np.argmax(up))
    rec = dict(level=st['lev'], cells=len(boxes), computed=st['computed'], dropped=st['dropped'], failed=NFAIL[0], lower=L,
               point=st['pt'], point_letters=st['ptlet'], upper=Ub, gap=Ub / L - 1 if L > 0 else None, hot=int(hot.sum()),
               argmax_upper_box=boxes[ib].tolist(),
               argmax_letters={k: [float(v[ib]) for v in st['lt'][k]] for k in ('L', 'LR', 'H')},
               max_letters={k: [float(v.max()) for v in st['lt'][k]] for k in ('L', 'LR', 'H')}, time_s=time.time() - tstart)
    st['log'].append(rec)
    print('level %d: %d cells (%d computed, %d dropped), K3 in [%.4f, %.4f] (gap %.3g), %d hot, %d failed; letters at argmax %s; %.0fs'
          % (st['lev'], len(boxes), st['computed'], st['dropped'], L, Ub, Ub / L - 1 if L > 0 else np.inf, hot.sum(), NFAIL[0],
             rec['argmax_letters'], time.time() - tstart), flush=True)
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
    keep = ~hot
    st['boxes'] = np.concatenate([boxes[keep], kids]); st['up'] = np.concatenate([up[keep], u2])
    st['lt'] = {k: [np.concatenate([a_[keep], b_]) for a_, b_ in zip(st['lt'][k], l2[k])] for k in st['lt']}
    st['sure'] = np.concatenate([sure[keep], sk])
    st['computed'] += len(kids); st['lev'] += 1; st['time'] = time.time() - tstart
    pickle.dump(st, open(tag + '.pkl', 'wb'))
res = dict(seed=SEED, dom=DOM, mode=MODE, K=Kk, n0=[NT, NS, NX], tol=TOL, t_end=t_end, levels=st['log'], lower=L, upper=Ub,
           gap=Ub / L - 1 if L > 0 else None, computed=st['computed'], total_s=time.time() - tstart, done=not hot.any())
json.dump(res, open(tag + '.json', 'w'), indent=1, default=float)
print('RESULT %s: K3 over D^kappa in [%.4f, %.4f] (gap %.3g), %d cells computed, %.0fs, %s'
      % (tag, L, Ub, Ub / L - 1 if L > 0 else np.inf, st['computed'], time.time() - tstart, 'complete' if not hot.any() else 'NOT complete'), flush=True)
