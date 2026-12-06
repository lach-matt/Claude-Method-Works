"""RIG-LIE: the crude letters on a coarse cover, once per seed (proved, TMK of order K).

Lambda_2, Lambda_3, Lambda^R_1..3 and H'_1, H'_2 enter k3 with small elasticities (RIG-S2: a factor 2 on all of them costs
at most 2.4 % of K3), so they are bounded on a coarse tensor grid over the union of the two domains' charts,
t in [T_START, t_end(D*)] (both ends RIG-AUD1's M2 extensions), sigma, x in [-1, 1], keeping the cells that may meet
D^kappa of D* (which contains D^kappa of D_A: tau_1 <= -2 implies tau_1 <= -1.1).  The letters do not depend on the
case constants, so one cover serves (seed, D_A) and (seed, D*).  A bound on a coarse cell is a bound on every cell inside
it; bnbk3.py takes, for each of its cells, the maximum over the coarse cells it meets.
usage: coarse.py SEED NT NS NX K [--batch B]   -> coarse_s<SEED>_<NT>x<NS>x<NX>_K<K>.npz (written after each batch;
re-running resumes)"""
import sys, os, time, json, resource, numpy as np
seed, NT, NS, NX, Kk = (int(x) for x in sys.argv[1:6])
BATCH = int(sys.argv[sys.argv.index('--batch') + 1]) if '--batch' in sys.argv else 128
sys.argv = ['bnbk3.py', str(seed), 'S', 'tmk', str(Kk), str(NT), str(NS), str(NX), '0.01', '0', '--coarse', 'none']
src = open('bnbk3.py').read()
exec(compile(src[:src.index('CNAMES = ')], 'bnbk3_head', 'exec'))
import letters as LT
out = 'coarse_s%d_%dx%dx%d_K%d.npz' % (seed, NT, NS, NX, Kk)
tI, sI, xI = ivals(T_START, t_end, NT), ivals(-1.0, 1.0, NS), ivals(-1.0, 1.0, NX)
boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(NT) for j in range(NS) for k in range(NX)])
may, sure = flags(boxes)
keep = boxes[may]
n = len(keep)
names = ['L0', 'L1', 'L2', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
if os.path.exists(out):
    Z = np.load(out); done = int(Z['done']); vals = {k: Z[k] for k in names}
    assert np.array_equal(Z['boxes'], keep)
else:
    done = 0; vals = {k: np.full(n, np.nan) for k in names}
print('coarse cover seed %d: %d x %d x %d grid, %d cells kept (D* filter), %d done; t in [%r, %r]'
      % (seed, NT, NS, NX, n, done, T_START, t_end), flush=True)
T0 = time.time()
NFAIL = [0]


def ev(bx):
    """letters on a list of cells; a list whose evaluation fails (a model range reaching 0) is halved, and a single
    failing cell gets +inf (bnbk3.py then computes its letters on its own subcells)"""
    try:
        return LT.cell_letters(bg, bx, 5, 'tmk')
    except AssertionError as ex:
        if len(bx) == 1:
            NFAIL[0] += 1
            print('    cell %s failed: %s' % (bx[0].tolist(), ex), flush=True)
            z = np.full(1, np.inf)
            return {'L': [z] * 3, 'LR': [z] * 4, 'H': [z] * 3}, {}
        h = len(bx) // 2
        l1, t1 = ev(bx[:h]); l2, t2 = ev(bx[h:])
        return {k: [np.concatenate([a_, b_]) for a_, b_ in zip(l1[k], l2[k])] for k in ('L', 'LR', 'H')}, t1


for b0 in range(done, n, BATCH):
    bx = keep[b0:b0 + BATCH]
    lt, tm = ev(bx)
    for i in range(3): vals['L%d' % i][b0:b0 + BATCH] = lt['L'][i]
    for i in range(4): vals['LR%d' % i][b0:b0 + BATCH] = lt['LR'][i]
    for i in range(3): vals['H%d' % i][b0:b0 + BATCH] = lt['H'][i]
    done = b0 + len(bx)
    np.savez(out, boxes=keep, done=done, **vals)
    print('  %d/%d cells  %.0fs  maxrss %d MB  timing %s' % (done, n, time.time() - T0,
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, json.dumps(tm.get('sideA', tm))), flush=True)
print('DONE coarse seed %d: %d cells, %d failed, %.0fs; letter maxima %s' % (seed, n, NFAIL[0], time.time() - T0,
      {k: float(np.nanmax(v)) for k, v in vals.items()}), flush=True)
