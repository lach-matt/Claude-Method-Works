"""RIG-S3-A2: bnbW2.py with ENTRY 'Pi' (entry_pi2.EntryPi with FLOAT stub providers; every W it prints is FLOAT).
RIG-S3-A2: bnbW.py with tier2g.py (frak z through the Gram matrix of Z_s) in place of tier2.py in entry_p0; output
tag suffix _G so builder A's JSONs are not overwritten; otherwise unchanged.
RIG-S3: W = sup over p in D^kappa of mu^-2 e^(phi(p)/2) E(p) by branch and bound, E the entry of C_P^v at p
(def:tl5-hfpi-constants 87:10914 through the chain of RIG-S3.md §1; W is the coefficient of the term of s_* that carries
the solution's size, eq:tl5-hfq-constants 87:6272 with C_(inf,mu)^(0) = C_P^v, and eq:tl5-hfc-constants 87:7751 for the
form s_*[Y]).

Structure.  A cell C of the chart (t, sigma, x) gets
    upper(C) = mu^-2 * exp(phi_sup(C)/2) * E_up(C),   phi_sup(C) = Phi_o(min(tau1_hi, u*)) + Phi_i(min(tau2_hi, v*)) (exact),
E_up from the entry object (pointwise factors enclosed on C, face factors from face tables at the faces Sigma_1(a, b),
a in [tau1_lo, tau1_hi], b <= tau2_hi).  The lower bound is the value at a point p of D^kappa in the cell with the largest
upper bound, with phi(p) exact and E's lower bound at p, re-evaluated every level, and the cells provably inside D^kappa
contribute nothing else (E_lo over a cell is not needed).  A cell whose upper bound exceeds L (1 + TOL) is bisected in
t, sigma and x.  Cells that provably miss D^kappa are dropped (face.Domain.flags).  The result [L, U] is an enclosure of
the supremum over D^kappa of the function as formed by the entry object; it is a proved enclosure of W when the entry
and the rates are (the run says which parts are FLOAT placeholders).

Entries:
  'demo'  : E = k_Gamma(p) (sup over Sigma_1(tau1(p), tau2(p)) of v^4 R^-3)^(1/2): letter-free, every factor enclosed
            (pw.py, a face table on a fixed cover); a stand-in with C_S's shape, NOT a constant of the theorem.
  'pi'    : the round-24 entry fx max(g1 C_S^h, C_S^f, C_1, k_rec) assembled from ingredient providers (entry_pi.py);
            not runnable until the face integrands are built (RIG-S3.md §3).
Rates: 'g0c' = the program's cached node rates (g0c levelN records, N = 4, the record's mu nearest to the case's), as
functions of tau1 and tau2 (rigio's tilt-1 reading): a FLOAT placeholder, never verified admissible here.

usage: bnbW.py SEED DOM MU ENTRY NT NS NX TOL MAXLEV [--face NT,NS,NX] [--K k]
       [P0: --sflat X --rule A|B|C --Z0 z --y0h f --nref n --rtol r --maxcells m]"""
import sys, os, time, json, math, glob, numpy as np
import cells as CL, cells3 as C3, tmk as TK, ball as BL, pw, face as FC, phi as PH
import entry_p0 as _EP, tier2g as _TG
_EP.T2 = _TG                                   # RIG-S3-A2: the Gram bound of frak z

U53 = 2.0 ** -53


def g0c_rates(seed, ustar, mu, N=4):
    """the program's cached rates at its u- and v-nodes (FLOAT placeholder) -> (uu, a_o, vv, a_i, record)"""
    here = os.path.dirname(os.path.abspath(__file__))
    best = None
    for fn in glob.glob(os.path.join(here, '..', 'g0c', 'levelN_s%d_*.json' % seed)):
        if '_cs' in fn or '_m1' in fn or 'sc0' in fn: continue
        try: J = json.load(open(fn))
        except Exception: continue
        rw = J.get('%.2f' % ustar)
        if not rw: continue
        rows = rw.get('levels', {}).get(str(N), {})
        for k, d in rows.items():
            if k.startswith('x') and 'a_o' in d:
                sc = abs(math.log(float(d['mu']) / mu))
                if best is None or sc < best[0]: best = (sc, d['a_o'], d['a_i'], os.path.basename(fn), float(d['mu']))
    assert best is not None, 'no cached rates'
    sys.path.insert(0, os.path.join(here, '..', 'g0'))
    import sources as S0, evalapp as EA
    ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    u = ch.u_of_t(EA.nodes(48)); v = ch.v_of_s(EA.nodes(37))
    uu = u[u <= ustar + 1e-9]
    ao, ai = np.asarray(best[1], float), np.asarray(best[2], float)
    assert len(ao) == len(uu) and len(ai) == len(v), (len(ao), len(uu), len(ai), len(v))
    return uu, ao, v, ai, dict(file=best[3], mu=best[4])


class EntryDemo:
    status = 'PROVED (letter-free stand-in; not a constant of the theorem)'

    def __init__(self, bg, dom, face_grid, log=print):
        self.bg, self.dom = bg, dom
        t0, t1 = dom.t_range()
        bx = FC.grid_boxes(t0, t1, *face_grid)
        may, _ = dom.flags(bx); bx = bx[may]
        T = time.time()
        B = self.cellbounds(bx)
        f_up = BL.Ball(np.asarray(B['v2'][0]), np.zeros(len(bx)))
        fup = np.asarray(B['v2'][0]) ** 2 * np.asarray(B['iR3'][0]) * (1 + 4 * U53)      # v^4 R^-3 (v2 = v^2), rounded up
        slabs = np.concatenate([[-10.0 - 1e-9], np.linspace(-10.0, dom.US_HI, 4 * face_grid[0] + 1)[1:-1], [dom.US_HI + 1e-9]])
        bgrid = np.concatenate([np.linspace(0.5, dom.VSTAR, 4 * face_grid[1] + 1)[1:-1], [dom.VSTAR + 1e-9]])
        self.FT = FC.FaceTable(bx, fup, slabs, bgrid)
        log('face table: %d cells, %d slabs x %d thresholds, %.0fs; max %.6g' % (len(bx), len(slabs) - 1, len(bgrid), time.time() - T, self.FT.FT.max()))

    NFAIL = 0

    def _eval(self, bx):
        """pw.bounds on a list of cells; a list on which a model fails (a range reaching 0 under a reciprocal) is halved,
        and a single failing cell gets upper = inf, lower = 0 for every ingredient (it is then refined)"""
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(self.bg, bx, 0)
            B = pw.bounds(F, Xt, Ut)
            return {k: (np.ravel(np.broadcast_to(v[0], (len(bx),))), np.ravel(np.broadcast_to(v[1], (len(bx),)))) for k, v in B.items()}
        except AssertionError:
            if len(bx) == 1:
                EntryDemo.NFAIL += 1
                return {k: (np.array([np.inf]), np.array([0.0])) for k in pw.NAMES}
            h = len(bx) // 2
            A, B = self._eval(bx[:h]), self._eval(bx[h:])
            return {k: (np.concatenate([A[k][0], B[k][0]]), np.concatenate([A[k][1], B[k][1]])) for k in A}

    def cellbounds(self, bx, batch=4096):
        outs = [self._eval(bx[b0:b0 + batch]) for b0 in range(0, len(bx), batch)]
        return {k: (np.concatenate([o[k][0] for o in outs]), np.concatenate([o[k][1] for o in outs])) for k in outs[0]}

    def upper(self, bx, tr):
        t1lo, t1hi, t2lo, t2hi = tr[:4]
        B = self.cellbounds(bx)
        fs = self.FT.upper(t1lo, np.minimum(t1hi, self.dom.US_HI), np.minimum(t2hi, self.dom.VSTAR))
        return B['kG'][0] * np.sqrt(fs) * (1 + 4 * U53)

    def lower_point(self, pt, tl, th):
        """a proved lower bound of E(p): k_Gamma's lower bound at p times the root of the lower bound of v^4 R^-3 on
        probe cells that meet p's past face (face.face_probe_cells), and at p itself (p lies on its own past face)"""
        tp, sp, xp = pt
        B = pw.point_values(self.bg, [tp], [sp], [xp])
        f_lo = float(np.ravel(B['v2'][1])[0]) ** 2 * float(np.ravel(B['iR3'][1])[0]) * (1 - 4 * U53)
        Q = FC.face_probe_cells(tl[0], th[0], tl[1])
        if len(Q):
            Bq = self.cellbounds(Q)
            f_lo = max(f_lo, float((Bq['v2'][1] ** 2 * Bq['iR3'][1]).max()) * (1 - 4 * U53))
        return float(np.ravel(B['kG'][1])[0]) * math.sqrt(max(f_lo, 0.0)) * (1 - 4 * U53)


def point_in_set(box, dom):
    """a grid point of D^kappa in the cell (its centre, with t lowered if need be), and its exact tau1, tau2 balls"""
    tp, sp_, xp = (float(CL.snap(0.5 * (box[i, 0] + box[i, 1]))) for i in range(3))
    for _ in range(64):
        t1, t2, u, v = FC.taus(np.array([tp]), np.array([sp_]))
        if t1.upper()[0] <= dom.US_LO and t2.upper()[0] <= dom.VSTAR and u.upper()[0] <= dom.US_LO and tp >= box[0, 0]:
            return (tp, sp_, xp), (float(t1.lower()[0]), float(t2.lower()[0])), (float(t1.upper()[0]), float(t2.upper()[0]))
        tp = float(CL.snap(tp - (box[0, 1] - box[0, 0]) / 64)) if tp - (box[0, 1] - box[0, 0]) / 64 >= box[0, 0] else box[0, 0] - 1
        if tp < box[0, 0]: return None, None, None
    return None, None, None


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    SEED, DOM, MU, ENTRY = int(a[0]), a[1], float(a[2]), a[3]
    NT, NS, NX, TOL, MAXLEV = int(a[4]), int(a[5]), int(a[6]), float(a[7]), int(a[8])
    opt = dict(zip(sys.argv[1::1], sys.argv[2::1]))
    FG = tuple(int(z) for z in opt.get('--face', '64,32,8').split(','))
    Kk = int(opt.get('--K', '3'))
    MAXBB = int(opt.get('--maxbb', '400000')); STALL = float(opt.get('--stall', '0.003'))
    TK.set_order(Kk)
    bg = CL.Background(SEED); dom = FC.Domain(DOM)
    tag = 'W_s%d_%s_mu%g_%s' % (SEED, DOM, MU, ENTRY) + (('_' + opt.get('--rule', 'A') + ('Z%s' % opt['--Z0'] if '--Z0' in opt else '') + '_y%s' % opt.get('--y0h', '1') + ('_r%s' % opt['--nref'] if '--nref' in opt else '')) if ENTRY in ('P0', 'Pi') else '') + '_G' + (('_a%s_w%s' % (opt.get('--alpha', '1.0'), opt.get('--varpi', '1e-6'))) if ENTRY == 'Pi' else '')
    T0 = time.time()
    uu, ao, vv, ai, rrec = g0c_rates(SEED, dom.ustar, MU)
    wt = PH.Weight(PH.PLRate(uu, ao, -10.0), PH.PLRate(vv, ai, 0.5), dom.ustar if DOM == 'A' else -1.1, 3.5)
    if DOM == 'S':                               # u* = -11/10 exactly: Phi_o is evaluated at binary64 arguments <= US_HI
        wt.us = PH._fr(dom.US_HI)
    phimax = wt.phimax()
    print('rates (FLOAT placeholder): %s, mu %g; phi_max/2 = %.4f (exact Phi of these rates, rounded up)' % (rrec['file'], rrec['mu'], phimax / 2), flush=True)
    if ENTRY == 'demo':
        entry = EntryDemo(bg, dom, FG)
    elif ENTRY == 'P0':
        import entry_p0 as EP
        entry = EP.EntryP0(bg, dom, FG, SEED, a[2], float(opt.get('--sflat')), rule=opt.get('--rule', 'A'),
                           Z0=float(opt['--Z0']) if '--Z0' in opt else None, y0h_frac=float(opt.get('--y0h', '1')),
                           phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=int(opt.get('--nref', '0')),
                           rtol=float(opt.get('--rtol', '0.02')), max_cells=int(opt.get('--maxcells', '150000')))
    elif ENTRY == 'Pi':
        import entry_pi2 as EP2
        prov = EP2.stub_providers(SEED, DOM, alpha=float(opt.get('--alpha', '1.0')), varpi=float(opt.get('--varpi', '1e-6')),
                                  xpsi=float(opt['--xpsi']) if '--xpsi' in opt else None)
        entry = EP2.EntryPi(bg, dom, FG, SEED, a[2], float(opt.get('--sflat')), prov, opt['--tab'], h=opt.get('--h', '2e-4'),
                            rule=opt.get('--rule', 'A'), Z0=float(opt['--Z0']) if '--Z0' in opt else None,
                            y0h_frac=float(opt.get('--y0h', '1')), phi_sup=lambda a_, b_: wt.sup_arr(a_, b_),
                            nref=int(opt.get('--nref', '0')), rtol=float(opt.get('--rtol', '0.02')),
                            max_cells=int(opt.get('--maxcells', '150000')))
    else:
        entry = None
    assert entry is not None, 'entry %s not built' % ENTRY
    pref = 1.0 / (MU * MU) * (1 + 6 * U53)                   # >= mu^-2 for the decimal mu (rounding of MU, the product, the quotient)
    t0, t1 = dom.t_range()
    boxes = FC.grid_boxes(t0, t1, NT, NS, NX)
    may, sure = dom.flags(boxes); boxes, sure = boxes[may], sure[may]
    def cell_upper(bx):
        tr = FC.tau_ranges(bx)
        ph = wt.sup_arr(tr[1], tr[3])
        e = entry.upper(bx, tr)
        return pref * np.exp(0.5 * ph) * (1 + 4 * U53) * e * (1 + 4 * U53)
    up = cell_upper(boxes)
    Lpt, ptbest, log, computed, lev = 0.0, None, [], len(boxes), 0
    while True:
        ib = int(np.argmax(up))
        pt, tl, th = point_in_set(boxes[ib], dom)
        if pt is not None:
            ph_lo = wt.inf(tl[0], tl[1])
            Lp = pref * PH.exp_half_down(ph_lo) * entry.lower_point(pt, tl, th) * (1 - 4 * U53)
            if Lp > Lpt: Lpt, ptbest = Lp, pt
        L = Lpt; Ub = float(up.max())
        hot = up > L * (1 + TOL)
        rec = dict(level=lev, cells=len(boxes), computed=computed, lower=L, upper=Ub, gap=Ub / L - 1 if L > 0 else None,
                   hot=int(hot.sum()), argmax_box=boxes[ib].tolist(), point=ptbest, time_s=time.time() - T0)
        log.append(rec)
        print('level %d: %d cells (%d computed), W in [%.6e, %.6e] (gap %.3g), %d hot; %.0fs' % (lev, len(boxes), computed, L, Ub,
              Ub / L - 1 if L > 0 else np.inf, hot.sum(), time.time() - T0), flush=True)
        if not hot.any() or lev >= MAXLEV: break
        if 8 * int(hot.sum()) > MAXBB:
            print('stop: %d cells to compute exceed --maxbb %d (the upper bound stands as proved)' % (8 * int(hot.sum()), MAXBB), flush=True); break
        if lev >= 3 and log[-2]['upper'] - Ub < STALL * Ub:
            print('stop: the upper bound moved by less than %g in the last level (the gap is not cell size)' % STALL, flush=True); break
        hb = boxes[hot]; m = 0.5 * (hb[:, :, 0] + hb[:, :, 1]); m = CL.snap(m)
        kids = []
        for bits in range(8):
            c_ = hb.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c_[:, ax, 0] = m[:, ax]
                else: c_[:, ax, 1] = m[:, ax]
            kids.append(c_)
        kids = np.concatenate(kids)
        mk, sk = dom.flags(kids); kids = kids[mk]
        u2 = cell_upper(kids)
        boxes = np.concatenate([boxes[~hot], kids]); up = np.concatenate([up[~hot], u2]); computed += len(kids); lev += 1
    res = dict(zfr_bound='Gram (tier2g.py)', seed=SEED, dom=DOM, mu=MU, entry=ENTRY, entry_status=entry.status, rates='FLOAT placeholder: ' + json.dumps(rrec),
               phimax_half=phimax / 2, n0=[NT, NS, NX], face_grid=FG, K=Kk, tol=TOL, levels=log, lower=L, upper=Ub,
               gap=Ub / L - 1 if L > 0 else None, done=not hot.any(), total_s=time.time() - T0)
    if ENTRY == 'Pi':                            # which term sets the entry at the top cells (diagnostic)
        top = np.argsort(-up)[:16]
        o = entry.terms_upper(boxes[top], FC.tau_ranges(boxes[top]))
        res['top_terms'] = {k: [float(v) for v in o[k]] for k in ('CSf', 'CSh_g1', 'C1', 'C1G', 'krec', 'entry', 'Krecr_p', 'z1u_p', 'z2u_p', 'rsharp_p')}
        res['status_providers'] = {n: dict(status=p_.status, source=p_.source, up=float(p_.up()) if p_.scalar is not None else None) for n, p_ in entry.prov.items()}
        res['W_status'] = entry.pstatus + ' (rates FLOAT placeholder)'
        print('top-cell terms: ' + ' '.join('%s %.4g' % (k, max(v)) for k, v in res['top_terms'].items()), flush=True)
    json.dump(res, open(tag + '.json', 'w'), indent=1, default=float)
    print('RESULT %s%s: sup over D^kappa in [%.6e, %.6e] (gap %.3g), %s; entry: %s; rates: FLOAT placeholder' % (
        tag, ' [W FLOAT: formed from FLOAT providers]' if (ENTRY == 'Pi' and entry.pstatus != 'PROVED') else '', L, Ub, Ub / L - 1 if L > 0 else np.inf, 'complete' if not hot.any() else 'NOT complete', entry.status), flush=True)


if __name__ == '__main__':
    main()
