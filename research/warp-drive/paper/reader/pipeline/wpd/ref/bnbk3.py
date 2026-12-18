"""RIG-LIE task 2: K3 = sup over D^kappa of k3 (N = 4) by branch and bound, the letters bounded per cell by the chart
engine (letters.py: TMK of order K or Ball) and k3 evaluated upward per cell (k3b.py), maxima taken cell by cell.

Cells and the D^kappa filter are bnbfull.py's (RIG-COND): level 0 a tensor grid NT x NS x NX over t in [-1, t_end],
sigma, x in [-1, 1] (endpoints on the 2^-24 grid; NX even, so no cell straddles x = 0); a cell that provably misses
D^kappa is dropped, a cell that may meet it is kept whole.  A kept cell whose upper bound of k3 exceeds L (1 + TOL) is
bisected in all three directions.  L is a proved lower bound of K3: k3 at points of D^kappa (thin balls at the
background's point jets) with each letter replaced by a proved lower bound of its fibre supremum at the point: the
T-words (mode 0, so their norms do not depend on the phase) and, for each real word, its value at the phase (0, 0)
reconstructed from the complex words' frame components -- here only the T-words are used (a valid, smaller lower bound).
Letters per cell (v2): Lambda_1, Lambda^R_0 and H'_0 (the words with |B| = 0, jets of order 3) on every cell; the others
(Lambda_2, Lambda_3, Lambda^R_1..3, H'_1, H'_2: small elasticities) inherited from a coarser cell containing it -- first
the coarse cover of coarse.py (the maximum over the coarse cells a cell meets), then any ancestor on which they were
recomputed: a hot cell whose crude letters come from a cell 2^RD times wider (half-width ratio) gets all its letters
recomputed (jets of order 5) before it is cut.  k3 is nondecreasing in every letter, so every combination of valid
upper bounds gives a valid upper bound.
usage: bnbk3.py SEED DOM MODE K NT NS NX TOL MAXLEV --coarse FILE [--rd RD] [--resume] [--batch B] [--maxtime S]"""
import sys, os, time, json, math, pickle, itertools, numpy as np
import cells as CL, cells3 as C3, tmk as TK, ball as BL, che as CH, letters as LT, k3b as KB
from ball import Ball, U, ETA

a = [x for x in sys.argv[1:] if not x.startswith('--')]
SEED, DOM, MODE, Kk, NT, NS, NX, TOL, MAXLEV = int(a[0]), a[1], a[2], int(a[3]), int(a[4]), int(a[5]), int(a[6]), float(a[7]), int(a[8])
RESUME = '--resume' in sys.argv
BATCH = int(sys.argv[sys.argv.index('--batch') + 1]) if '--batch' in sys.argv else 256
COARSE = sys.argv[sys.argv.index('--coarse') + 1]
RD = int(sys.argv[sys.argv.index('--rd') + 1]) if '--rd' in sys.argv else 3
MAXTIME = float(sys.argv[sys.argv.index('--maxtime') + 1]) if '--maxtime' in sys.argv else 5400.0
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
        if t1.upper()[0] <= US_LO and t2.upper()[0] <= VSTAR and u.upper()[0] <= US_LO and tp >= -1.0: break   # t >= -1: u >= -10 + 1e-15, inside D-bar
        tp -= CL.SNAP
    else:
        return None
    return tp, sp_, xp



CNAMES = ('L1', 'L2', 'LR1', 'LR2', 'LR3', 'H1', 'H2')        # the crude letters (Lambda_2, Lambda_3, ...)
_CZ = np.load(COARSE)
CBOX = _CZ['boxes']; CVAL = np.stack([_CZ[k] for k in CNAMES], axis=1)
assert int(_CZ['done']) == len(CBOX), 'coarse cover incomplete'
CH_ = 0.5 * (CBOX[:, :, 1] - CBOX[:, :, 0]).max(axis=1)        # coarse half-widths (largest direction)


def crude_from_cover(bx):
    """for each cell, the maximum of the coarse cover's crude letters over the coarse cells it meets (positive-measure
    overlap; the coarse cells tile the chart rectangle, so these cover the closed cell); +inf if none (cannot happen inside
    the cover's rectangle) -- and the largest half-width of those coarse cells"""
    out = np.full((len(bx), len(CNAMES)), np.inf); hw = np.zeros(len(bx))
    for i, b in enumerate(bx):
        m = np.all((CBOX[:, :, 0] < b[None, :, 1]) & (CBOX[:, :, 1] > b[None, :, 0]), axis=1)
        if m.any():
            out[i] = CVAL[m].max(axis=0); hw[i] = CH_[m].max()
    # a coarse cell that may meet D^kappa(D*) is in the cover; a cell of this run that meets no kept coarse cell
    # provably misses D^kappa(D*) superset of D^kappa(DOM); keep +inf (it is dropped by the filter anyway)
    return out, hw


def halfw(bx):
    return 0.5 * (bx[:, :, 1] - bx[:, :, 0]).max(axis=1)


def letters_cells(bx, words):
    """letters on a list of cells, halving the list on a failure; a failing single cell gets +inf"""
    N = 5 if words == 'full' else 3
    try:
        lt, tm = LT.cell_letters(bg, bx, N, MODE, words=words)
        return lt
    except AssertionError as ex:
        if len(bx) == 1:
            NFAIL[0] += 1
            z = np.full(1, np.inf)
            return {'L': [z] * 3, 'LR': [z] * 4, 'H': [z] * 3}
        h = len(bx) // 2
        l1 = letters_cells(bx[:h], words); l2 = letters_cells(bx[h:], words)
        return {k: [np.concatenate([a_, b_]) for a_, b_ in zip(l1[k], l2[k])] for k in ('L', 'LR', 'H')}


def batched(bx, words):
    res = None
    for b0 in range(0, len(bx), BATCH):
        lt = letters_cells(bx[b0:b0 + BATCH], words)
        res = lt if res is None else {k: [np.concatenate([a_, b_]) for a_, b_ in zip(res[k], lt[k])] for k in res}
        print('    %s letters %d/%d  %.0fs' % (words, min(b0 + BATCH, len(bx)), len(bx), time.time() - T0), flush=True)
    return res


def combine(fine, crude):
    """letters dict for k3 from the |B| = 0 letters (fine) and the crude array (n, 7) of CNAMES"""
    L1 = fine['L'][0]
    L2 = np.maximum(L1, crude[:, 0]); L3 = np.maximum(L2, crude[:, 1])
    return {'L': [L1, L2, L3], 'LR': [fine['LR'][0], crude[:, 2], crude[:, 3], crude[:, 4]],
            'H': [fine['H'][0], crude[:, 5], crude[:, 6]]}


def full_to_crude(lt):
    return np.stack([lt['L'][1], lt['L'][2], lt['LR'][1], lt['LR'][2], lt['LR'][3], lt['H'][1], lt['H'][2]], axis=1)


MU = KB.case_mu(SEED, DOM)


def k3s(lt):
    a = (lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'])
    with np.errstate(invalid='ignore'):
        up = KB.k3(*a, SB, NU)[0]
        ps = KB.k3psi(*a, SB, MU)[0]
        pn = KB.k3psi(*a, SB, NU)[0]
    bad = ~np.isfinite(up)
    up[bad] = np.inf; ps[bad] = np.inf; pn[bad] = np.inf
    return up, ps, pn


def evaluate(bx, crude, chw):
    """cheap letters on bx, combined with the crude letters; cells with an infinite crude letter get all letters"""
    fine = batched(bx, 'cheap')
    need = ~np.all(np.isfinite(crude), axis=1)
    if need.any():
        fl = batched(bx[need], 'full')
        crude = crude.copy(); chw = chw.copy()
        crude[need] = full_to_crude(fl); chw[need] = halfw(bx[need])
        for k in ('L', 'LR', 'H'):
            fine[k][0][need] = np.minimum(fine[k][0][need], fl[k][0])
    lt = combine(fine, crude)
    return lt, crude, chw, fine


def point_lower(boxes):
    """proved lower bounds of k3, k3^psi, k3^psi(nu) at points of D^kappa in the given cells (one point per cell):
    the T-words only (mode 0: their k-norms are the fibre values at every phase), thin balls, jets of order 5; the
    points of one chart side are evaluated together"""
    pts = [point_in_set(b) for b in boxes]
    res = [(0.0, 0.0, 0.0, None, None)] * len(pts)
    for side in ('A', 'B'):
        idx = [i for i, p in enumerate(pts) if p is not None and ((p[2] <= 0) == (side == 'A'))]
        if not idx:
            continue
        Fs, Us, Xs = [], [], []
        for i in idx:
            tp, sp_, xp = pts[i]
            Fp, (Up, Vp, Xp) = CL.cell_jets(bg, [(tp, tp)], [(sp_, sp_)], [(xp, xp)], 5, point=True)
            Fs.append({k: v.c.reshape((v.c.shape[0], -1)) for k, v in Fp.items()}); Us.append(Up.reshape(-1)); Xs.append(Xp.reshape(-1))
        Fl = {k: CH.BJet(BL.concatenate([f[k] for f in Fs], axis=1), 5) for k in Fs[0]}
        C = CH.Chart(Fl, BL.concatenate(Us, axis=0), BL.concatenate(Xs, axis=0), 5, side=side)
        W = LT.Words(C)

        def lo_norm(kind, w):
            T_ = W.get(kind, 0, w)
            if kind == 'H':
                Fv, q = C.contract_vec(T_, C.E1)
                return Fv.c[0].abslo()
            S = C.norm2(T_)
            return np.sqrt(np.maximum(S.c[0].lower(), 0.0)) * (1 - 4 * U)
        L = []; best = np.zeros(len(idx))
        for m in range(3):
            w = (0,) * m
            best = np.maximum.reduce([best, lo_norm('P', w), lo_norm('G1', w), lo_norm('G3', w)] + ([lo_norm('G2', w)] if m else []))
            L.append(best)
        LR = [lo_norm('R', (0,) * m) for m in range(4)]
        H = [lo_norm('H', (0,) * m) for m in range(3)]
        args = (L[0], L[1], L[2], LR, H)
        KB.k3(*args, SB, NU); lo3 = KB.k3.lower
        lops = KB.k3psi(*args, SB, MU)[1]; lopn = KB.k3psi(*args, SB, NU)[1]
        for j, i in enumerate(idx):
            res[i] = (float(lo3[j]), float(lops[j]), float(lopn[j]), pts[i],
                      {'L': [float(v[j]) for v in L], 'LR': [float(v[j]) for v in LR], 'H': [float(v[j]) for v in H]})
    return res


NFAIL = [0]
T0 = time.time()
if RESUME and os.path.exists(tag + '.pkl'):
    st = pickle.load(open(tag + '.pkl', 'rb'))
    NFAIL[0] = st.get('nfail', 0)
    print('resumed at level %d (%d cells)' % (st['lev'], len(st['boxes'])), flush=True)
else:
    tI, sI, xI = ivals(T_START, t_end, NT), ivals(-1.0, 1.0, NS), ivals(-1.0, 1.0, NX)
    boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(NT) for j in range(NS) for k in range(NX)])
    may, sure = flags(boxes)
    boxes = boxes[may]; sure = sure[may]
    crude, chw = crude_from_cover(boxes)
    print('level 0: %d cells kept of %d; crude letters from %s (max %s)' % (len(boxes), len(may), COARSE,
          np.round(np.nanmax(np.where(np.isfinite(crude), crude, np.nan), axis=0), 3).tolist()), flush=True)
    lt, crude, chw, fine = evaluate(boxes, crude, chw)
    up, ps, pn = k3s(lt)
    st = dict(lev=0, boxes=boxes, up=up, ps=ps, pn=pn, lt=lt, crude=crude, chw=chw, sure=sure, computed=len(boxes),
              fullcomputed=int((chw == halfw(boxes)).sum()), dropped=int((~may).sum()), Lpt=0.0, Lps=0.0, Lpn=0.0, pt=None,
              ptlet=None, log=[], t_end=t_end, t_start=T_START, time=time.time() - T0, nfail=NFAIL[0], pts_done=[])
    pickle.dump(st, open(tag + '.pkl', 'wb'))
tstart = time.time() - st['time']
tsess = time.time()
while True:
    boxes, up = st['boxes'], st['up']
    order = np.argsort(-up)
    cand = [ib for ib in order[:4] if tuple(boxes[ib].ravel()) not in st['pts_done']]
    for ib, (lo3, lops, lopn, pt, plet) in zip(cand, point_lower(boxes[cand])):
        st['pts_done'].append(tuple(boxes[ib].ravel()))
        if lo3 > st['Lpt']: st['Lpt'], st['pt'], st['ptlet'] = lo3, pt, plet
        st['Lps'] = max(st['Lps'], lops); st['Lpn'] = max(st['Lpn'], lopn)
    L = st['Lpt']; Ub = float(up.max())
    hot = up > L * (1 + TOL)
    # recompute all letters on hot cells whose crude letters come from a cell 2^RD times wider
    hw = halfw(boxes)
    re = hot & (st['chw'] >= hw * 2 ** RD * (1 - 1e-9))
    if re.any() and st['lev'] < MAXLEV:
        print('  level %d: all letters on %d hot cells (crude source %d x wider)' % (st['lev'], int(re.sum()), 2 ** RD), flush=True)
        fl = batched(boxes[re], 'full')
        st['crude'][re] = np.minimum(st['crude'][re], full_to_crude(fl)); st['chw'][re] = hw[re]
        fine = {k: [st['lt'][k][0][re]] for k in ('L', 'LR', 'H')}
        for k in ('L', 'LR', 'H'):
            fine[k][0] = np.minimum(fine[k][0], fl[k][0])
        ltr = combine(fine, st['crude'][re])
        u2, p2, n2 = k3s(ltr)
        up[re] = np.minimum(up[re], u2); st['ps'][re] = np.minimum(st['ps'][re], p2); st['pn'][re] = np.minimum(st['pn'][re], n2)
        for k in ('L', 'LR', 'H'):
            for i in range(len(st['lt'][k])):
                st['lt'][k][i][re] = np.minimum(st['lt'][k][i][re], ltr[k][i])
        st['fullcomputed'] += int(re.sum())
        Ub = float(up.max()); hot = up > L * (1 + TOL)
    ib = int(np.argmax(up))
    rec = dict(level=st['lev'], cells=len(boxes), computed=st['computed'], fullcomputed=st['fullcomputed'], dropped=st['dropped'],
               failed=NFAIL[0], lower=L, point=st['pt'], point_letters=st['ptlet'], upper=Ub, gap=Ub / L - 1 if L > 0 else None,
               hot=int(hot.sum()), argmax_upper_box=boxes[ib].tolist(),
               argmax_letters={k: [float(v[ib]) for v in st['lt'][k]] for k in ('L', 'LR', 'H')},
               psi_upper=float(st['ps'].max()), psinu_upper=float(st['pn'].max()), psi_lower=st['Lps'], psinu_lower=st['Lpn'],
               time_s=time.time() - tstart, maxrss_MB=__import__('resource').getrusage(__import__('resource').RUSAGE_SELF).ru_maxrss // 1024)
    st['log'].append(rec)
    print('level %d: %d cells (%d computed, %d full, %d dropped), K3 in [%.4f, %.4f] (gap %.3g), %d hot, %d failed; '
          'psi <= %.4g, psi(nu) <= %.4g; letters at argmax %s; %.0fs'
          % (st['lev'], len(boxes), st['computed'], st['fullcomputed'], st['dropped'], L, Ub, Ub / L - 1 if L > 0 else np.inf,
             hot.sum(), NFAIL[0], rec['psi_upper'], rec['psinu_upper'], rec['argmax_letters'], time.time() - tstart), flush=True)
    if not hot.any() or st['lev'] >= MAXLEV:
        break
    if time.time() - tsess > MAXTIME:
        st['time'] = time.time() - tstart; st['nfail'] = NFAIL[0]
        pickle.dump(st, open(tag + '.pkl', 'wb'))
        print('PAUSE: session time limit; resume with --resume', flush=True)
        sys.exit(0)
    hb = boxes[hot]
    m = 0.5 * (hb[:, :, 0] + hb[:, :, 1])
    kids, kc, kh = [], [], []
    for bits in range(8):
        chb = hb.copy()
        for ax in range(3):
            if (bits >> ax) & 1: chb[:, ax, 0] = m[:, ax]
            else: chb[:, ax, 1] = m[:, ax]
        kids.append(chb); kc.append(st['crude'][hot]); kh.append(st['chw'][hot])
    kids = np.concatenate(kids); kc = np.concatenate(kc); kh = np.concatenate(kh)
    may, sk = flags(kids)
    st['dropped'] += int((~may).sum()); kids = kids[may]; sk = sk[may]; kc = kc[may]; kh = kh[may]
    lt2, kc, kh, _ = evaluate(kids, kc, kh)
    u2, p2, n2 = k3s(lt2)
    keep = ~hot
    st['boxes'] = np.concatenate([boxes[keep], kids]); st['up'] = np.concatenate([up[keep], u2])
    st['ps'] = np.concatenate([st['ps'][keep], p2]); st['pn'] = np.concatenate([st['pn'][keep], n2])
    st['lt'] = {k: [np.concatenate([a_[keep], b_]) for a_, b_ in zip(st['lt'][k], lt2[k])] for k in st['lt']}
    st['crude'] = np.concatenate([st['crude'][keep], kc]); st['chw'] = np.concatenate([st['chw'][keep], kh])
    st['sure'] = np.concatenate([st['sure'][keep], sk])
    st['computed'] += len(kids); st['lev'] += 1; st['time'] = time.time() - tstart; st['nfail'] = NFAIL[0]
    pickle.dump(st, open(tag + '.pkl', 'wb'))
res = dict(seed=SEED, dom=DOM, mode=MODE, K=Kk, n0=[NT, NS, NX], tol=TOL, rd=RD, coarse=COARSE, t_start=T_START, t_end=t_end,
           levels=st['log'], lower=L, upper=Ub, gap=Ub / L - 1 if L > 0 else None, computed=st['computed'],
           fullcomputed=st['fullcomputed'], psi_upper=float(st['ps'].max()), psinu_upper=float(st['pn'].max()),
           psi_lower=st['Lps'], psinu_lower=st['Lpn'], total_s=time.time() - tstart, done=not hot.any(), failed=NFAIL[0])
json.dump(res, open(tag + '.json', 'w'), indent=1, default=float)
print('RESULT %s: K3 over D^kappa in [%.4f, %.4f] (gap %.3g); sup k3^psi in [%.5g, %.5g], sup k3^psi(nu) in [%.5g, %.5g]; '
      '%d cells computed (%d with all letters), %.0fs, %s'
      % (tag, L, Ub, Ub / L - 1 if L > 0 else np.inf, st['Lps'], res['psi_upper'], st['Lpn'], res['psinu_upper'],
         st['computed'], st['fullcomputed'], time.time() - tstart, 'complete' if not hot.any() else 'NOT complete'), flush=True)
