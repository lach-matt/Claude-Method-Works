"""WP-CPF2 selftest: every claim of containment, isotony, binding, refusal and the split's cover, each with a negative
control that must FAIL.  Kept unchanged from cpfself.py (R-WP-CPF's fixed copy, imported, not copied): weights, gram,
gram2, vertex, vertex2.  New or revised:

  sym       the reflection identity (R) of cpfq: the word inputs h, D^h, D^D^h of every word (cpfp, computed one by one)
            against the canonical words' read through sgather, on one cell per chart side, m <= 1: midpoints agree to
            1e-12 and the intervals overlap; control: the sign put on the wrong frame index (f1 for f2) disagrees
  sym4      (R-WP-CPF2) the same at m <= 3, every word of length <= 4, chart A; controls: one word of length 3, and one
            of length 4, with a wrong sign, are caught
  lanes     cpfq.dense012_lanes against cpfp.dense012 on the same words (every value and radius); control: the lanes
            grouped by q alone (k2 of the key set to 0) disagree
  route     every compact value (P, a, B, QY) of every word, fast route against cpfp.point_words: midpoints to 1e-12 and
            overlap; upper ends of cell_F within 1e-9 relative; control: one canonical word's h scaled by 1 + 1e-6 is caught
  contain   fast route upper ends (m <= 1 chart A, m = 0 chart B) >= the independent float (ffloat) at the centre and two
            corners; control (R-WP-CPF n7): the TMK's own centre values as upper ends fall below the float at a corner
  cover     cpfsplit's sub-boxes lie in the leaf and cover it (exact rationals) for several counts (sigma, t and x)
            and leaves; controls: one sub-box left out, and the breakpoints rounded inward, are caught
  counts    cpfsplit.counts: (1, 1, 1) outside the window, an x count only on a leaf with an end at x = -1 or +1, the
            product within MAXSUB, each half-width within its target when the budget allows; control: the same checks
            on counts called without the window fail
  split     the split's upper end (largest over sub-boxes) >= the float at the centre of every sub-box and at the leaf's
            corners, for a sigma-t split and for a sigma-x split of a leaf at the axis x = -1; control: the smallest over
            sub-boxes in place of the largest falls below at some point
  meet      child = min(raw, parent) is isotone (<= parent, <= raw), a non-finite raw is +inf, and a split leaf's value
            meets its parent the same way; control: max is caught
  pin       cpfmod2's PIN holds; control: a wrong md5 in PIN refuses
  refuse    cpfmod2 loaded as wpd.py loads it refuses (SystemExit) before any write: no env, NAME mismatch, RUN
            mismatch, function not F, engine md5, MMAX out of range, WPCPF_FINE set, SPLIT malformed (MS > MMAX, and aX
            out of range), the second (not the
            first) existing sidecar under other settings, a wpd.py not on record (also one not named wpd.py, R-WP-CPF2),
            a chunk whose parent chunk is not
            complete, a chunk spanning two elements; control: the consistent call loads and leaves config.json as it was
  bind      a parent sidecar is used only if bound (NAME, module md5, background, chunk sha256, each of the eight settings);
            control: the bound one passes
  interior  a cell is interior iff it is the parent of a cell of the plans; control: the plan without that child
usage: python3 cpfself2.py [quick]   (quick skips sym, lanes, route, contain and split; exit 1 on any failure)"""
import sys, os, json, time, math, subprocess, tempfile, shutil, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import memguard
import cpf, cpl, cpfq, cpfsplit, tmk as TK
from tmk import TMK
from fractions import Fraction as Fr
RES = {}


def rec(name, ok, ctrl_failed, info=''):
    RES[name] = dict(ok=bool(ok), control_failed=bool(ctrl_failed), info=info)
    print('%-8s %s  control %s  %s' % (name, 'PASS' if ok else 'FAIL', 'caught' if ctrl_failed else 'NOT CAUGHT', info), flush=True)


def kept():
    import cpfself
    want = '94fc807d'
    got = hashlib.md5(open(os.path.join(HERE, 'cpfself.py'), 'rb').read()).hexdigest()
    for t in (cpfself.t_weights, cpfself.t_gram, cpfself.t_gram2, cpfself.t_vertex, cpfself.t_vertex2):
        t()
    for k, v in cpfself.RES.items():
        RES[k] = dict(v, info=v['info'] + ' [cpfself.py %s%s]' % (got[:8], '' if got.startswith(want) else ', NOT 94fc807d'))


def cmpT(a, b):
    sc = max(np.abs(a.c[0]).max(), 1e-300)
    dm = float(np.abs(a.c[0] - b.c[0]).max() / sc)
    ov = bool(np.all((a.upper() >= b.lower()) & (b.upper() >= a.lower())))
    return dm, ov


def _chart(side, c, k, N):
    import cells as CL, che as CH, cpfp
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
    bg = CL.Background(1)
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, side, N)
    C = CH.Chart(F, Ut, Xt, N, side=side); V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0)
    return bg, bx, C, V0, Fm, cpfp.Background0(C, V0, Fm)


def t_sym_lanes_route():
    import cpfp
    TK.set_order(3)
    for side, c in (('A', (-0.0625, -0.3125, -0.5)), ('B', (-0.0625, -0.3125, 0.5))):
        bg, bx, C, V0, Fm, B0 = _chart(side, c, 10, 5)
        mm = 1
        WS = cpfp.WordSet(mm + 1); PL = cpfq.Plan(mm + 1)
        hF = cpfp.word_inputs(C, V0, Fm, B0, WS)
        hQ = cpfq.word_inputs_q(C, V0, Fm, B0, PL)
        worst, ov = 0.0, True
        for A, Bc, r in zip(hF, hQ, (2, 3, 4)):
            d, o = cmpT(A, cpfq.fill(Bc, PL, r)); worst = max(worst, d); ov &= o
        sg = PL.sg.copy()
        try:
            PL.sg[:, 2] = PL.sg[:, 3]; PL.sg[:, 3] = 1.0
            dc, oc = cmpT(hF[1], cpfq.fill(hQ[1], PL, 3))
        finally:
            PL.sg[...] = sg
        rec('sym' + side, worst < 1e-12 and ov, dc > 1e-6 or not oc,
            '%d words from %d canonical: max rel. midpoint difference %.1e, overlap %s; wrong index: %.2e' % (WS.n, PL.ncan, worst, ov, dc))
        # lanes
        Wd = cpfq.LT.Words(C)
        Ts = [Wd.get('P', WS.words[i][-1], tuple(WS.words[i][:-1])) for i in PL.can[1:]]
        L = cpfq.dense012_lanes(C, V0, Ts, V0.nc)
        hs = [cpfp.dense012(C, V0, T) for T in Ts]
        eq = all(np.array_equal(cpl.tstack([x[j] for x in hs], 0).c, L[j].c) for j in range(3))
        dl = max(cmpT(cpl.tstack([x[j] for x in hs], 0), L[j])[0] for j in range(3))
        rr = max(float(np.max(np.abs(np.broadcast_to(cpl.tstack([x[j] for x in hs], 0).rad, L[j].shape) - L[j].rad))) for j in range(3))
        Lb = cpfq.dense012_lanes(C, V0, Ts, V0.nc, gkey=lambda q, k2: (q, 0))       # lanes grouped by q alone
        dlc = max(cmpT(cpl.tstack([x[j] for x in hs], 0), Lb[j])[0] for j in range(3))
        rec('lanes' + side, dl < 1e-12, dlc > 1e-6,
            'coefficients bitwise %s, max rel. midpoint difference %.1e, max |rad diff| %.1e; grouped by q alone: %.2e'
            % (eq, dl, rr, dlc))
        # route
        vF = cpfp.point_words(C, V0, Fm, mm)
        vQ = cpfq.point_words_q(C, V0, Fm, mm)
        worst, ov = 0.0, True
        for key in vF:
            for a_, b_ in zip(vF[key], vQ[key]):
                d, o = cmpT(a_, b_); worst = max(worst, d); ov &= o
        orig = cpfq.word_inputs_q
        def pert(*a, **k):
            h, Dh, DDh = orig(*a, **k)
            h = h.copy(); h[3] = h[3] * (1 + 1e-6)
            return h, Dh, DDh
        cpfq.word_inputs_q = pert
        try:
            vP = cpfq.point_words_q(C, V0, Fm, mm)
        finally:
            cpfq.word_inputs_q = orig
        wc = max(cmpT(a_, b_)[0] for key in vF for a_, b_ in zip(vF[key], vP[key]))
        UF = cpfp.cell_F(bg, bx, mmax=mm, batch=1); UQ = cpfq.cell_F(bg, bx, mmax=mm, batch=1)
        ur = max(abs(UQ[q][0] / UF[q][0] - 1) for q in UF)
        rec('route' + side, worst < 1e-12 and ov and ur < 1e-9, wc > 1e-8,
            'compact values: max rel. midpoint difference %.1e, overlap %s; upper ends max rel. %.1e; control %.2e' % (worst, ov, ur, wc))


def t_sym4():
    """R-WP-CPF2: the sym comparison at m <= 3 (every word of length <= 4, N = 6 as cell_F uses at MMAX 3) on chart A;
    controls: one non-canonical word of length 3, and one of length 4, with the sign of index 3 flipped"""
    import cpfp
    TK.set_order(3)
    bg, bx, C, V0, Fm, B0 = _chart('A', (-0.0625, -0.3125, -0.5), 10, 6)
    WS = cpfp.WordSet(4); PL = cpfq.Plan(4)
    hF = cpfp.word_inputs(C, V0, Fm, B0, WS)
    hQ = cpfq.word_inputs_q(C, V0, Fm, B0, PL)
    def cmp():
        w, ov = 0.0, True
        for A, Bc, r in zip(hF, hQ, (2, 3, 4)):
            d, o = cmpT(A, cpfq.fill(Bc, PL, r)); w = max(w, d); ov &= o
        return w, ov
    worst, ov = cmp()
    sg = PL.sg.copy(); ctl = {}
    try:
        for ln in (3, 4):
            i = [j for j in WS.bylen[ln] if PL.rep[j] != j and PL.sg[j, 3] < 0][0]
            PL.sg[i, 3] *= -1
            ctl[ln] = cmp()
            PL.sg[...] = sg
    finally:
        PL.sg[...] = sg
    rec('sym4A', worst < 1e-12 and ov, all(d > 1e-6 or not o for d, o in ctl.values()),
        '%d words from %d canonical: max rel. midpoint difference %.1e, overlap %s; one wrong sign at length 3: %.2e, at 4: %.2e'
        % (WS.n, PL.ncan, worst, ov, ctl[3][0], ctl[4][0]))


def t_contain():
    import ffloat
    TK.set_order(3)
    import cells as CL
    for side, c, mm in (('A', (-0.0625, -0.3125, -0.5), 1), ('B', (-0.0625, -0.3125, 0.5), 0)):
        k = 10
        bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
        bg = CL.Background(1)
        U_ = cpfq.cell_F(bg, bx, mmax=mm, batch=1)
        Cc = cpfq.cell_F(bg, bx, mmax=mm, batch=1, centres=True)
        h = 0.9 * 2.0 ** -k
        pts = [tuple(c), tuple(ci + h for ci in c), (c[0] - h, c[1] + h, c[2] - h)]
        fl = ffloat.point_F(1, pts, mm)
        qs = [q for q in U_ if q in fl['0_0']]
        ok = len(qs) >= 5 * (mm + 1) and all(U_[q][0] >= fl['%d_0' % i][q] for q in qs for i in range(3))
        nfail = sum(any(Cc[q][0] < fl['%d_0' % i][q] for i in range(3)) for q in qs)
        rec('contain' + side, ok, nfail > 0, 'm <= %d, %d quantities x 3 points; the centre values fall below the float on %d of %d'
            % (mm, len(qs), nfail, len(qs)))


def t_cover():
    rng = np.random.default_rng(5)
    ok = True; n = 0; c1 = c2 = True
    for _ in range(40):
        g = 2.0 ** -24
        lo = [float(rng.integers(-2 ** 23, 2 ** 23 - 2 ** 12)) * g for _ in range(3)]
        w = [float(rng.integers(1, 2 ** 12)) * g for _ in range(3)]
        box = np.array([[l, l + ww] for l, ww in zip(lo, w)])
        for ns, nt, nx in ((1, 1, 1), (2, 1, 1), (4, 2, 1), (8, 4, 1), (3, 5, 1), (2, 1, 4), (1, 1, 8), (2, 2, 2)):
            subs, own = cpfsplit.sub_boxes(box[None], np.array([ns]), np.array([nt]), np.array([nx]))
            ok &= cpfsplit.cover(box, subs) and len(subs) == ns * nt * nx; n += 1
            if ns * nt * nx > 1:
                c1 &= not cpfsplit.cover(box, subs[1:])                     # one sub-box left out
                s2 = subs.copy()
                j = 2 if nx > 1 else (0 if nt > 1 else 1)
                s2[:, j, 0] = np.where(s2[:, j, 0] > box[j, 0], np.nextafter(s2[:, j, 0], np.inf), s2[:, j, 0])
                s2[:, j, 1] = np.where(s2[:, j, 1] < box[j, 1], np.nextafter(s2[:, j, 1], -np.inf), s2[:, j, 1])
                c2 &= not cpfsplit.cover(box, s2)                           # inward rounding leaves gaps
    rec('cover', ok, c1 and c2, '%d leaves x counts covered exactly; one left out caught %s; inward rounding caught %s' % (n, c1, c2))


def t_counts():
    rng = np.random.default_rng(7)
    B = []
    for _ in range(300):
        g = 2.0 ** -20
        w = [2.0 ** int(rng.integers(-9, -2)) for _ in range(3)]
        lo = [float(rng.integers(-2 ** 19, 2 ** 19 - 2 ** 18)) * g for _ in range(2)]
        side = rng.integers(0, 4)                        # 0: x at -1, 1: x at +1, 2: interior x < 0, 3: interior x > 0
        if side == 0:
            xl = -1.0
        elif side == 1:
            xl = 1.0 - w[2]
        elif side == 2:
            xl = -1.0 + w[2] * float(rng.integers(1, 2 ** 3))
        else:
            xl = w[2] * float(rng.integers(0, 2 ** 3 - 1))
        B.append([[lo[0], lo[0] + w[0]], [lo[1], lo[1] + w[1]], [xl, xl + w[2]]])
    B = np.array(B)
    win = rng.random(len(B)) < 0.8
    aS, aT, aX, mx = 10.0, 7.0, 11.0, 64
    def check(ns, nt, nx):
        ax = cpfsplit.at_axis(B)
        good = True
        for i in range(len(B)):
            hs, ht, hx = [0.5 * (B[i, a, 1] - B[i, a, 0]) for a in (1, 0, 2)]
            if not win[i]:
                good &= (ns[i], nt[i], nx[i]) == (1, 1, 1); continue
            good &= ns[i] * nt[i] * nx[i] <= mx
            good &= ax[i] or nx[i] == 1
            need = (max(0, math.ceil(math.log2(hs) + aS - 1e-12)) + max(0, math.ceil(math.log2(ht) + aT - 1e-12))
                    + (max(0, math.ceil(math.log2(hx) + aX - 1e-12)) if ax[i] else 0))
            if 2 ** need <= mx:
                good &= hs / ns[i] <= 2.0 ** -aS and ht / nt[i] <= 2.0 ** -aT and (not ax[i] or hx / nx[i] <= 2.0 ** -aX)
        return bool(good)
    ok = check(*cpfsplit.counts(B, aS, aT, mx, win=win, aX=aX))
    two = cpfsplit.counts(B, aS, aT, mx, win=win)
    ok &= len(two) == 2 and np.array_equal(two[0], cpfsplit.counts(B, aS, aT, mx, win=win, aX=None)[0])
    nax = int(cpfsplit.at_axis(B).sum())
    caught = not check(*cpfsplit.counts(B, aS, aT, mx, win=None, aX=aX))
    rec('counts', ok, caught, '%d leaves (%d at the axis, %d outside the window); without the window caught %s'
        % (len(B), nax, int((~win).sum()), caught))


def t_split():
    import ffloat, cells as CL
    TK.set_order(3)
    c = (-0.0625, -0.3125, -0.5); k = (8, 8, 10)
    leaf = np.array([[ci - 2.0 ** -kk, ci + 2.0 ** -kk] for ci, kk in zip(c, k)])
    bg = CL.Background(1)
    ns, nt = np.array([4]), np.array([2])
    fn = lambda sb: cpfq.cell_F(bg, sb, mmax=0, batch=8)
    up, nsub = cpfsplit.split_max(fn, leaf[None], ns, nt)
    subs, own = cpfsplit.sub_boxes(leaf[None], ns, nt)
    rs = fn(subs)
    pts = [tuple(0.5 * (s[:, 0] + s[:, 1])) for s in subs]
    pts += [(leaf[0, a], leaf[1, b], leaf[2, 1]) for a in (0, 1) for b in (0, 1)]
    fl = ffloat.point_F(1, pts, 0)
    ok = all(up[q][0] >= fl['%d_0' % i][q] for q in up for i in range(len(pts)))
    lo = {q: float(np.min(rs[q])) for q in rs}
    caught = any(lo[q] < fl['%d_0' % i][q] for q in rs for i in range(len(pts)))
    # a leaf at the axis x = -1 (chart A), cut in sigma and x
    cA = (-0.0625, -0.3125); leafA = np.array([[cA[0] - 2.0 ** -8, cA[0] + 2.0 ** -8], [cA[1] - 2.0 ** -8, cA[1] + 2.0 ** -8],
                                               [-1.0, -1.0 + 2.0 ** -8]])
    upA, nsubA = cpfsplit.split_max(fn, leafA[None], np.array([2]), np.array([1]), np.array([4]))
    subsA, _ = cpfsplit.sub_boxes(leafA[None], np.array([2]), np.array([1]), np.array([4]))
    rsA = fn(subsA)
    ptsA = [tuple(0.5 * (s[:, 0] + s[:, 1])) for s in subsA]
    ptsA += [(leafA[0, a], leafA[1, b], -1.0 + 2.0 ** -16) for a in (0, 1) for b in (0, 1)]
    flA = ffloat.point_F(1, ptsA, 0)
    okA = all(upA[q][0] >= flA['%d_0' % i][q] for q in upA for i in range(len(ptsA)))
    loA = {q: float(np.min(rsA[q])) for q in rsA}
    caughtA = any(loA[q] < flA['%d_0' % i][q] for q in rsA for i in range(len(ptsA)))
    rec('split', ok and nsub == 8 and okA and nsubA == 8, caught and caughtA,
        'sigma-t: %d sub-boxes, %d quantities x %d points; sigma-x at the axis: %d sub-boxes, %d points; smallest over '
        'sub-boxes falls below: %s, %s' % (nsub, len(up), len(pts), nsubA, len(ptsA), caught, caughtA))


def t_meet():
    import cpfmod2
    rng = np.random.default_rng(3)
    ok = True
    for _ in range(2000):
        r, p = rng.choice([rng.uniform(0, 10), math.inf, math.nan]), rng.uniform(0, 10)
        q = cpfmod2.meet(r, p)
        ok &= q <= p and (not math.isfinite(r) or q <= r) and (q == min(r, p) if math.isfinite(r) else q == p)
    # a split leaf: its raw is min(own, largest over sub-boxes); the meet keeps it under the parent
    for _ in range(500):
        own, sub, p = rng.uniform(0, 10), rng.uniform(0, 10, 4).max(), rng.uniform(0, 10)
        q = cpfmod2.meet(min(own, sub), p)
        ok &= q <= p and q <= own and q <= sub
    bad = lambda r, p: max(r, p)
    caught = any(not (bad(r, p) <= p) for r, p in [(2.0, 1.0), (1.0, 2.0)])
    rec('meet', ok, caught, '2000 random pairs and 500 split leaves; max(raw, parent) exceeds the parent')


def t_pin():
    import cpfmod2
    ok = True
    try:
        cpfmod2._pin_check()
    except SystemExit:
        ok = False
    save = dict(cpfmod2.PIN)
    try:
        k = sorted(save)[0]
        cpfmod2.PIN[k] = '0' * 32
        try:
            cpfmod2._pin_check(); caught = False
        except SystemExit:
            caught = True
    finally:
        cpfmod2.PIN.clear(); cpfmod2.PIN.update(save)
    rec('pin', ok and len(save) > 10 and 'cpfq.py' in save and 'cpfsplit.py' in save, caught, '%d files pinned' % len(save))


def _store(tmp, cfg, two_elem=False, orphan=False):
    """a small store: level 0 with two cells (chunk 0), level 1 with one child of cell 0 (chunk 0)"""
    run = os.path.join(tmp, 'run')
    shutil.rmtree(run, ignore_errors=True)
    os.makedirs(os.path.join(run, 'levels')); os.makedirs(os.path.join(run, 'store', 'L00')); os.makedirs(os.path.join(run, 'store', 'L01'))
    json.dump(cfg, open(os.path.join(run, 'config.json'), 'w'))
    b0 = np.array([[[0.0, 0.5], [0.0, 0.5], [-1.0, -0.5]], [[0.5, 1.0], [0.0, 0.5], [-1.0, -0.5]]])
    e0 = np.array([[1, 1], [1, 2] if two_elem else [1, 1]])
    b1 = np.array([[[0.0, 0.25], [0.0, 0.25], [-1.0, -0.75]]]); e1 = np.array([[1, 1]])
    def sv(fn, **a):
        np.savez(fn, **a); open(fn + '.sha256', 'w').write(hashlib.sha256(open(fn, 'rb').read()).hexdigest() + '\n')
    sv(os.path.join(run, 'levels', 'L00.npz'), box=b0, elem=e0, parent=np.array([-1, -1]), plev=np.array([-1, -1]), chunk=np.array([0, 0]), nchunk=np.array(1))
    sv(os.path.join(run, 'levels', 'L01.npz'), box=b1, elem=e1, parent=np.array([0]), plev=np.array([0]), chunk=np.array([0]), nchunk=np.array(1))
    if not orphan:
        sv(os.path.join(run, 'store', 'L00', 'c00000.npz'), box=b0, elem=e0, id=np.array([0, 1]), parent=np.array([-1, -1]), plev=np.array([-1, -1]))
    sv(os.path.join(run, 'store', 'L01', 'c00000.npz'), box=b1, elem=e1, id=np.array([0]), parent=np.array([0]), plev=np.array([0]))
    return run


def _sidecar(run, L, ch, name, svec, md5, bgd='b'):
    import cpfmod2
    f = os.path.join(run, 'store', 'L%02d' % L, 'c%05d.npz' % ch)
    Z = np.load(f); n = len(Z['id'])
    meta = dict(name=name, module_md5=md5, background=bgd, chunk_sha256=open(f + '.sha256').read().split()[0])
    arr = {k: np.full(n, v) for k, v in svec.items()}
    fn = f[:-4] + '.' + name + '.npz'
    np.savez(fn, id=Z['id'], meta=np.array(json.dumps(meta)), **arr)
    open(fn + '.sha256', 'w').write(hashlib.sha256(open(fn, 'rb').read()).hexdigest() + '\n')


def _load_as(run, name, env, argv, main='wpd.py'):
    """cpfmod2 loaded as wpd.py's addq loads it, from a runner file named main (its md5 is what _engine_check sees)"""
    runner = os.path.join(os.path.dirname(run), 'w', main)
    os.makedirs(os.path.dirname(runner), exist_ok=True)
    open(runner, 'w').write('import sys, importlib.util\nsys.argv = %r\nspec = importlib.util.spec_from_file_location(%r, %r)\n'
                            'm = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); print("LOADED")\n'
                            % ([runner] + [a.replace('RUN', run) for a in argv[1:]], 'wpd_extra_' + name, os.path.join(HERE, 'cpfmod2.py')))
    e = dict(os.environ); [e.pop(k, None) for k in list(e) if k.startswith('WPCPF_')]
    e.update({k: v.replace('RUN', run) for k, v in env.items()})
    e['PYTHONPATH'] = HERE
    p = subprocess.run([sys.executable, runner], env=e, capture_output=True, text=True, timeout=600)
    t = (p.stdout + p.stderr).strip().splitlines()
    return p.returncode, (t[-1] if t else ''), runner


def t_refuse():
    import cpfmod2
    tmp = tempfile.mkdtemp(dir=os.path.join(HERE, '..'))
    try:
        eng = {'code/' + f: hashlib.md5(open(os.path.join(HERE, f), 'rb').read()).hexdigest() for f in ('cpl.py', 'elements.py')}
        argv = ['wpd.py', 'addq', 'RUN', 'cpfx', 'cpfmod2.py', 'F']
        good = dict(WPCPF_RUN='RUN', WPCPF_NAME='cpfx')
        # the runner's md5 is the store's recorded wpd.py (written once to learn it)
        run = _store(tmp, dict(extras={'cpfx': dict(md5='x')}, engine=eng, background='b', K=3))
        _, _, runner = _load_as(run, 'cpfx', good, argv)
        eng['wpd.py'] = hashlib.md5(open(runner, 'rb').read()).hexdigest()
        cfg = dict(extras={'cpfx': dict(md5='x')}, engine=eng, background='b', K=3)
        sv = cpfmod2._svec(dict(mmax=3, imax=3, split=None))
        cases = {}
        def case(nm, env=good, av=argv, cf=cfg, prep=None, main='wpd.py', **kw):
            run = _store(tmp, cf, **kw)
            if prep:
                prep(run)
            before = open(os.path.join(run, 'config.json')).read()
            rc, tail, _ = _load_as(run, 'cpfx', env, av, main=main)
            cases[nm] = (rc, tail[:100], open(os.path.join(run, 'config.json')).read() == before)
        case('no env', env={})
        case('NAME mismatch', env=dict(WPCPF_RUN='RUN', WPCPF_NAME='other'))
        case('RUN mismatch', env=dict(WPCPF_RUN='/nonexistent', WPCPF_NAME='cpfx'))
        case('function not F', av=argv[:5] + ['G'])
        case('engine md5', cf=dict(cfg, engine=dict(eng, **{'code/cpl.py': '0' * 32})))
        case('MMAX out of range', env=dict(good, WPCPF_MMAX='4'))
        case('FINE set', env=dict(good, WPCPF_FINE='0'))
        case('SPLIT malformed', env=dict(good, WPCPF_SPLIT='10,7,5,16'))
        case('SPLIT aX out of range', env=dict(good, WPCPF_SPLIT='10,7,0,16,0.8,40'))
        def two(run):
            _sidecar(run, 0, 0, 'cpfx', sv, cpfmod2.SELF_MD5)
            _sidecar(run, 1, 0, 'cpfx', dict(sv, cpf_imax=0.0), cpfmod2.SELF_MD5)   # the second sidecar differs
        case('2nd sidecar settings', prep=two)
        case('wpd.py not on record', cf=dict(cfg, engine=dict(eng, **{'wpd.py': '1' * 32})))
        case('runner not named wpd.py, not on record', main='wpd_copy.py')       # R-WP-CPF2: was not checked
        case('parent chunk missing', orphan=True)
        case('chunk spans 2 elements', two_elem=True)
        def one(run):
            _sidecar(run, 0, 0, 'cpfx', sv, cpfmod2.SELF_MD5)
        case('consistent', prep=one)
        ok = all(v[0] != 0 and v[2] for k, v in cases.items() if k != 'consistent')
        g = cases['consistent']
        rec('refuse', ok, g[0] == 0 and g[1] == 'LOADED' and g[2],
            '; '.join('%s: rc %d' % (k, v[0]) for k, v in cases.items() if k != 'consistent') + '; consistent call: rc %d %s' % (g[0], g[1][:40]))
        RES['refuse']['tails'] = {k: v[1] for k, v in cases.items()}
    finally:
        shutil.rmtree(tmp)


def t_bind():
    import cpfmod2
    tmp = tempfile.mkdtemp(dir=os.path.join(HERE, '..'))
    try:
        run = _store(tmp, dict(background='bgX'))
        cfg = dict(background='bgX')
        st = dict(mmax=3, imax=3, split=(10.27, 7.43, 0.0, 16.0, 0.8, 11.0))
        sv = cpfmod2._svec(st)
        f = os.path.join(run, 'store', 'L00', 'c00000.npz'); sha = open(f + '.sha256').read().split()[0]
        def E(**kw):
            meta = dict(name='nm', module_md5=cpfmod2.SELF_MD5, background='bgX', chunk_sha256=sha)
            meta.update({k: v for k, v in kw.items() if not k.startswith('cpf_')})
            d = {k: np.full(2, v) for k, v in sv.items()}
            d.update({k: np.full(2, v) for k, v in kw.items() if k.startswith('cpf_')})
            d['meta'] = np.array(json.dumps(meta))
            return type('E', (), dict(files=list(d), __getitem__=lambda s, k: d[k]))()
        bad = dict(name=E(name='other'), md5=E(module_md5='0' * 32), background=E(background='bgY'), chunk=E(chunk_sha256='0' * 64))
        for k in sv:
            bad[k] = E(**{k: sv[k] + 1.0})
        refused = {k: bool(cpfmod2._bound_problems(run, 'nm', cfg, v, 0, 0, st)) for k, v in bad.items()}
        good = not cpfmod2._bound_problems(run, 'nm', cfg, E(), 0, 0, st)
        rec('bind', all(refused.values()), good, 'refused: %s; bound sidecar accepted' % ', '.join(k for k, v in refused.items() if v))
    finally:
        shutil.rmtree(tmp)


def t_interior():
    import cpfmod2
    tmp = tempfile.mkdtemp(dir=os.path.join(HERE, '..'))
    try:
        run = _store(tmp, dict(background='b'))
        P = cpfmod2._parents_of(cpfmod2._levels(run, reload=True))
        ok = (0, 0) in P and (0, 1) not in P and (1, 0) not in P
        os.remove(os.path.join(run, 'levels', 'L01.npz'))
        Pc = cpfmod2._parents_of(cpfmod2._levels(run, reload=True))
        rec('interior', ok, (0, 0) not in Pc, 'parents %s; without level 1: %s' % (sorted(P), sorted(Pc)))
    finally:
        shutil.rmtree(tmp)


if __name__ == '__main__':
    quick = len(sys.argv) > 1 and sys.argv[1] == 'quick'
    t0 = time.process_time()
    kept(); t_cover(); t_counts(); t_meet(); t_pin(); t_refuse(); t_bind(); t_interior()
    if not quick:
        t_sym_lanes_route(); t_sym4(); t_contain(); t_split()
    allok = all(v['ok'] and v['control_failed'] for v in RES.values())
    print(json.dumps(dict(all_pass=allok, cpu=time.process_time() - t0, results=RES)))
    sys.exit(0 if allok else 1)
