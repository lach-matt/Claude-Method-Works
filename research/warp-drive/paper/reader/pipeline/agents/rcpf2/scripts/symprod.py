"""R-WP-CPF2, check 1: Claim R on the production background, every word of length <= M+1 computed directly by the frozen
route (cpfp.word_inputs) against the canonical words read through cpfq.fill; then the compact values (P, a, B, QY) and
the upper ends of cpf.family_bounds by both routes.  Background: the pilot store RUN's production g-hat (prodbg, read
only).  Each cell is one box (t0 t1 s0 s1 x0 x1), computed alone (nc = 1).
usage: symprod.py RUN ELEM_I ELEM_J M OUT.json t0,t1,s0,s1,x0,x1 [...]"""
import sys, os, json, time
CODE = os.environ.get('RCODE', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code'))
for p in (os.path.join(CODE, 'eng'), CODE):
    sys.path.insert(0, p)
import numpy as np
import memguard
import cpl, cpf, cpfp, cpfq, che as CH, tmk as TK
import prodbg as PB

run, ei, ej, M, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
boxes = [[float(v) for v in a.split(',')] for a in sys.argv[6:]]
cfg = json.load(open(os.path.join(run, 'config.json')))
case = PB.Case(os.path.join(cfg['case_dir'], 'case.txt'), cfg['cfg'], cfg['layout'],
               digests=os.path.join(cfg['case_dir'], 'digests.txt'), npz=os.path.join(run, 'case_cache.npz'),
               store=os.path.join(run, 'blocks'))
bg = case.bg(ei, ej)
TK.set_order(cfg['K'])
N = max(5, M + 3)


def per_word(A, B, rk):
    """A, B: TMK (kc, n, 5^rk, nc); per word: max |dc|/max|c|, sign disagreements over coefficients above 1e-10 max,
    radius ratio range B/A (entries with A.rad > 0)"""
    n = A.c.shape[1]
    ca = A.c.reshape(A.c.shape[0], n, -1); cb = B.c.reshape(B.c.shape[0], n, -1)
    ra = np.broadcast_to(A.rad, A.shape).reshape(n, -1); rb = np.broadcast_to(B.rad, B.shape).reshape(n, -1)
    sc = np.maximum(np.abs(ca).max(axis=(0, 2)), 1e-300)
    dm = np.abs(ca - cb).max(axis=(0, 2)) / sc
    sig = np.abs(ca) > 1e-10 * sc[None, :, None]                 # every coefficient above 1e-10 of the word's largest
    sdis = (np.sign(ca) != np.sign(cb)) & sig
    sig = sig.sum(axis=0); sdis = sdis.sum(axis=0)
    nsig = sig.sum(axis=1); nsd = sdis.sum(axis=1)
    ok = ra > 0
    rr = np.where(ok, rb / np.where(ok, ra, 1.0), 1.0)
    ov = ((ca[0] + ra >= cb[0] - rb) & (cb[0] + rb >= ca[0] - ra)).all(axis=1)
    zero_both = (np.abs(ca).max(axis=(0, 2)) == 0) & (np.abs(cb).max(axis=(0, 2)) == 0)
    return dm, nsig, nsd, rr.min(axis=1), rr.max(axis=1), ov, zero_both


res = dict(run=run, elem=[ei, ej], M=M, cells=[])
for bx in boxes:
    box = np.array([[[bx[0], bx[1]], [bx[2], bx[3]], [bx[4], bx[5]]]])
    side = 'A' if box[0, 2, 1] <= 0 else 'B'
    t0 = time.process_time()
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, box, side, N)
    C = CH.Chart(F, Ut, Xt, N, side=side)
    V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0)
    R90 = cpf.recovery(C, V0, Fm, cof, nX2, rho)
    B0 = cpfp.Background0(C, V0, Fm)
    WS = cpfp.WordSet(M + 1); PL = cpfq.Plan(M + 1)
    t1 = time.process_time()
    hF = cpfp.word_inputs(C, V0, Fm, B0, WS)
    t2 = time.process_time()
    hQ = cpfq.word_inputs_q(C, V0, Fm, B0, PL)
    t3 = time.process_time()
    noncan = np.ones(WS.n, bool); noncan[PL.can] = False; noncan[0] = False
    flipped = (PL.sg[:, 3] < 0) | (PL.sg[:, 4] < 0)
    cell = dict(box=bx, side=side, nwords=WS.n - 1, ncan=PL.ncan - 1, cpu=dict(setup=t1 - t0, frozen_inputs=t2 - t1, q_inputs=t3 - t2))
    for name, A, X, r in zip(('h', 'Dh', 'DDh'), hF, hQ, (2, 3, 4)):
        Bf = cpfq.fill(X, PL, r)
        dm, nsig, nsd, rlo, rhi, ov, zb = per_word(A, Bf, r)
        nc_ = noncan
        cell[name] = dict(
            noncanonical=dict(n=int(nc_.sum()), max_rel_mid=float(dm[nc_].max()), worst_word=list(WS.words[int(np.nonzero(nc_)[0][np.argmax(dm[nc_])])]),
                              sign_checked=int(nsig[nc_].sum()), sign_disagree=int(nsd[nc_].sum()),
                              rad_ratio=[float(rlo[nc_].min()), float(rhi[nc_].max())], all_overlap=bool(ov[nc_].all()),
                              zero_words=int(zb[nc_].sum())),
            canonical=dict(n=int(PL.ncan - 1), max_rel_mid=float(dm[PL.can[1:]].max()),
                           rad_ratio=[float(rlo[PL.can[1:]].min()), float(rhi[PL.can[1:]].max())]),
            by_len={int(k): float(dm[WS.bylen[k]].max()) for k in range(1, M + 2)},
            sign_disagree_by_len={int(k): int(nsd[WS.bylen[k]].sum()) for k in range(1, M + 2)},
            sign_checked_by_len={int(k): int(nsig[WS.bylen[k]].sum()) for k in range(1, M + 2)})
        # what a wrong d would look like: the canonical value with no sign, at the words whose d has a -1
        if name == 'Dh':
            Bn = TK.TMK(X.c[:, PL.cpos], np.broadcast_to(X.rad, X.shape)[PL.cpos])
            dmn = per_word(A, Bn, r)[0]
            sel = noncan & flipped & (np.abs(A.c).reshape(A.c.shape[0], WS.n, -1).max(axis=(0, 2)) > 0)
            cell['Dh']['unsigned_at_flipped'] = dict(n=int(sel.sum()), n_sign_matters=int((dmn[sel] > 1e-8).sum()),
                                                    median_rel_mid=float(np.median(dmn[sel])) if sel.any() else None)
    t4 = time.process_time()
    opsF = cpfp.algebra(WS, *hF, B0, V0.nc); valsF = cpfp.point_vals(WS, opsF)
    del opsF
    t5 = time.process_time()
    opsQ = cpfq.algebra_q(PL, *hQ, B0, V0.nc); valsQ = cpfq.point_vals_q(PL, opsQ)
    del opsQ, hF, hQ
    t6 = time.process_time()
    worst, ovall, rmin, rmax = 0.0, True, 1.0, 1.0
    for key in valsF:
        for a_, b_ in zip(valsF[key], valsQ[key]):
            sc = max(np.abs(a_.c).max(), 1e-300)
            worst = max(worst, float(np.abs(a_.c - b_.c).max() / sc))
            ra = np.broadcast_to(a_.rad, a_.shape); rb = np.broadcast_to(b_.rad, b_.shape)
            ovall &= bool(np.all((a_.upper() >= b_.lower()) & (b_.upper() >= a_.lower())))
            okr = ra > 0
            if okr.any():
                q = rb[okr] / ra[okr]; rmin = min(rmin, float(q.min())); rmax = max(rmax, float(q.max()))
    cell['vals'] = dict(n=sum(len(v) for v in valsF.values()), max_rel_coef=worst, all_overlap=ovall, rad_ratio=[rmin, rmax])
    UF, UQ = {}, {}
    for m in range(M + 1):
        for k, v in cpf.family_bounds(valsF, R90, m, V0.nc, want_FD=True).items():
            UF[('F_%d_%s' % (m, k)) if k != 'D' else 'FD_%d' % m] = float(np.asarray(v)[0])
        for k, v in cpf.family_bounds(valsQ, R90, m, V0.nc, want_FD=True).items():
            UQ[('F_%d_%s' % (m, k)) if k != 'D' else 'FD_%d' % m] = float(np.asarray(v)[0])
    t7 = time.process_time()
    rel = {k: UQ[k] / UF[k] - 1 for k in UF}
    cell['upper'] = dict(frozen=UF, q=UQ, rel=rel, rel_range=[min(rel.values()), max(rel.values())])
    cell['cpu'].update(frozen_vals=t5 - t4, q_vals=t6 - t5, bounds=t7 - t6)
    cell['vmhwm_kB'] = int([l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0])
    res['cells'].append(cell)
    print(json.dumps({k: v for k, v in cell.items() if k != 'upper'}), flush=True)
    print('upper rel range', cell['upper']['rel_range'], flush=True)
    json.dump(res, open(out, 'w'), indent=1)
