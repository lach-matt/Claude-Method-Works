"""WP-L4 validation of Lambda_4 and Lambda^R_4 at points, against an independent implementation.

Reference (FLOAT, independent): RIG-S1's lie5c (S/rig, copied unchanged to S/wpl4/ref/lie, md5s in the report): exact
Lie derivatives in the coordinates (u, v, x, phi1, phi2), complex single-mode words, float jets from numpy's Chebyshev
derivatives of the same coefficient table (g0/sources.approx_from_cheb), order N = 6.  It shares no code with che.py,
bjet.py or letters6.py: other chart, other jets, other tensor layout, other Christoffel and Riemann code.  RIG-LIE used it
(val_che.py) to validate che.py at N = 5.
Engine at points: letters6's Evaluator ('only4' words) in thin balls at the background's point jets (cells.cell_jets
point=True), N = 6: a value, a proved lower end and a proved upper end of every order-six complex word at each point.
Checks:
  W  every order-six word (R |w| = 4, P/G1/G2/G3 |w| = 3): engine midpoint against lie5c, and lie5c inside the ball.
  C  per test cell: the stored cell upper ends (meas6 output: L4x, LR4, lev_<kind>_3) against the letters at the points
     inside the cell -- the triangle bound over the real words from (a) the engine's upper ends at the point, (b) lie5c's
     floats (FLOAT), (c) the proved lower letter at p: the all-T word of each kind (mode 0, so its norm does not depend on
     the phase of the fibre), lower end.  Containment proper is (c) <= cell upper (proved about the table); (a), (b) are
     the widths of the cell bound against point values.
  N  negative controls: (N1) the engine with the background's order-six jet coefficients set to zero must disagree with
     lie5c on the order-six words; (N2) lie5c on the other seed's table must disagree with the engine; (N3) the order-five letters
     (Lambda_3, Lambda^R_3 of the cell) in place of the order-six ones must fail containment at the points.
usage: val6.py OUT.json CELLS.npz UPPER.npz --seed S --tg a,b --sg a,b --xg a,b,c [--neg]"""
import sys, os, json, time, argparse, itertools
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENG = os.path.join(S, 'wpd2', 'code', 'eng'); LIE = os.path.join(S, 'ref', 'lie')
import numpy as np
import threading


def _watchdog(limit_mb=2400):
    """the brief's memory rule: leave (code 3) before the resident set passes 2.4 GB"""
    def run():
        while True:
            for ln in open('/proc/self/status'):
                if ln.startswith('VmRSS:') and int(ln.split()[1]) // 1024 > limit_mb:
                    sys.stderr.write('RSS over %d MB: abandoned\n' % limit_mb); sys.stderr.flush(); os._exit(3)
            time.sleep(1.0)
    threading.Thread(target=run, daemon=True).start()


_watchdog()


def vm(tag):
    for ln in open('/proc/self/status'):
        if ln.startswith(tag):
            return int(ln.split()[1]) // 1024


def reps(kind, m, swap, CH, L6):
    """{chart-side canonical label: a raw word (z, w)} for the columns of the real-word matrix of length m"""
    zrs = ['T'] if kind == 'R' else CH.ZR
    M, labs = L6.real_matrix(m, zrs, swap, None)
    want = set(labs); out = {}
    zs = [0] if kind == 'R' else range(5)
    for z in zs:                      # lengths 0..m: K12 and K34 shorten words, so the columns include shorter labels
        for mm in range(m + 1):
            for w in itertools.product(range(5), repeat=mm):
                lab = CH.canon(z, w, swap=swap)
                if lab in want and lab not in out:
                    out[lab] = (z, w)
    assert set(out) == want, (kind, len(want), len(out))
    return out


def lie_reference(seed, tg, sg, xg, N, wanted):
    """lie5c's k-norms of the raw words in wanted[kind] = set of (z, w), at the tensor grid; {(kind, z, w): (P,)}"""
    sys.path.insert(0, LIE)
    import sources as S0, lie5c as LC
    sys.path.insert(0, ENG)
    import cells as CL
    Zc = np.load(CL.APP[seed]); Cd = {k: Zc[k] for k in Zc.files}
    F, Uf, Vf, Xf = S0.approx_from_cheb(Cd, CL.CHART, np.asarray(tg), np.asarray(sg), np.asarray(xg), N)
    B = LC.Background(F, Uf, Xf, N)
    cf = B.cfields(); GC = B.ten(B.G)
    import letters6 as L6
    out = {}

    def walk(kind, targets, root, extra=None):
        roots, kids = L6.tree(targets)

        def rec(node, T_):
            if node in targets:
                out[(kind,) + node] = B.hnorm(T_)
            if extra is not None and node[1] and node in targets:
                out[(extra,) + node] = B.hnorm(B.cov(T_))
            for ch in kids.get(node, ()):
                rec(ch, LC.lie(cf[ch[1][0]], T_))
        for r in roots:
            rec(r, root(r[0]))
    walk('R', wanted['R'], lambda z: B.riemann_c())
    walk('P', wanted['P'], lambda z: LC.lie(cf[z], GC))
    walk('G1', wanted['G1'] | wanted['G3'], lambda z: B.gprime(LC.lie(cf[z], GC)), extra='G3')
    walk('G2', wanted['G2'], lambda z: B.cov(B.gprime(LC.lie(cf[z], GC))))
    for (z, w) in wanted['G3']:       # G3 of the empty word is D G'[pi^Z] = G2 of it (as the engine and letters.py take it)
        if not w:
            out[('G3', z, w)] = out[('G2', z, w)]
    return out


def engine_points(seed, tg, sg, xg, N, zero_top=False):
    """thin-ball engine at the grid points (one chart side): {(kind, zc, wc): (3, P) [lower, mid, upper]}"""
    sys.path.insert(0, ENG)
    import cells as CL, che as CH, letters6 as L6, ball as BL
    from ball import Ball, U, ETA
    bg = CL.Background(seed)
    Fj, (Ug, Vg, Xg) = CL.cell_jets(bg, [(t, t) for t in tg], [(s, s) for s in sg], [(x, x) for x in xg], N, point=True)
    Fl = {}
    for k, v in Fj.items():
        c = v.c.reshape((v.c.shape[0], -1))
        if zero_top:
            import bjet as BJ
            ix = BJ.basis(N)[0]
            top = np.array([sum(a) == N for a in ix])
            mid = c.mid.copy(); rad = c.rad.copy(); mid[top] = 0.0; rad[top] = 0.0
            c = Ball(mid, rad)
        Fl[k] = CH.BJet(c, N)
    Uv = Ug.reshape(-1); Xv = Xg.reshape(-1)
    xs = np.broadcast_to(np.asarray(xg)[None, None, :], Ug.shape).reshape(-1)
    assert np.all(xs <= 0) or np.all(xs >= 0), 'one chart side per call'
    side = 'A' if np.all(xs <= 0) else 'B'
    C = CH.Chart(Fl, Uv, Xv, N, side=side)

    class EvalB(L6.Evaluator):
        def nval(self, kind, T_):
            S_ = self.C.norm2(T_)
            n = self.C.Xval.mid.shape
            if S_ is None:
                z0 = np.zeros(n); return np.stack([z0, z0, z0])
            s = S_.c[0]
            lo = np.sqrt(np.maximum(s.lower(), 0.0)) * (1 - 4 * U)
            hi = np.sqrt(np.maximum(s.upper(), 0.0)) * (1 + 4 * U) + ETA
            md = np.sqrt(np.maximum(s.mid, 0.0))
            return np.stack([lo, md, hi])
    ev = EvalB(C)
    tm = {}
    vals = ev.side_values('only4', tm)
    return vals, side == 'B', tm, xs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('cells'); ap.add_argument('upper')
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--tg'); ap.add_argument('--sg'); ap.add_argument('--xg')
    ap.add_argument('--neg', action='store_true'); ap.add_argument('--K', type=int, default=3)
    a = ap.parse_args()
    fl = lambda s: [float(q) for q in s.split(',')]
    tg, sg, xg = fl(a.tg), fl(a.sg), fl(a.xg)
    N = 6
    sys.path.insert(0, ENG)
    import tmk as TK
    TK.set_order(a.K)
    import che as CH, letters6 as L6
    rec = dict(seed=a.seed, tg=tg, sg=sg, xg=xg, N=N, cells=a.cells, upper=a.upper)
    c0 = time.process_time()
    vals, swap, tm, xs = engine_points(a.seed, tg, sg, xg, N)
    rec['cpu_engine'] = time.process_time() - c0; rec['engine_timing'] = tm
    P = len(xs)
    # raw representatives of every label the real words need
    rp = {'R': reps('R', 4, swap, CH, L6)}
    for k in L6.KINDS:
        rp[k] = reps(k, 3, swap, CH, L6)
    wanted = {k: set(v.values()) for k, v in rp.items()}
    c1 = time.process_time()
    ref_raw = lie_reference(a.seed, tg, sg, xg, N, wanted)
    rec['cpu_lie5c'] = time.process_time() - c1
    ref = {}
    for k, mp in rp.items():
        for lab, raw in mp.items():
            ref[(k,) + lab] = ref_raw[(k,) + raw]
    # W: word by word
    W = {}
    for k in rp:
        rel_max, n_out, n_words, worst = 0.0, 0, 0, None
        for lab in rp[k]:
            e = vals[(k,) + lab]; r = ref[(k,) + lab]
            den = np.maximum(np.abs(r), 1e-300)
            rel = np.abs(e[1] - r) / den
            outside = (r < e[0] * (1 - 1e-13)) | (r > e[2] * (1 + 1e-13))
            n_out += int(outside.sum()); n_words += 1
            if rel.max() > rel_max:
                rel_max, worst = float(rel.max()), str((k,) + lab)
        bw = max(float(np.max((vals[(k,) + lab][2] - vals[(k,) + lab][0]) / np.maximum(vals[(k,) + lab][1], 1e-300))) for lab in rp[k])
        W[k] = dict(words=n_words, points=P, max_rel_engine_vs_lie5c=rel_max, worst=worst, lie5c_outside_engine_ball=n_out,
                    max_ball_relwidth=bw)
    rec['W'] = W
    # letters at the points
    hi = {key: v[2] for key, v in vals.items()}; lo = {key: v[0] for key, v in vals.items()}
    nc = P
    lev_hi = {k: L6.real_level(k, 3, CH.ZR, hi, swap, nc) for k in L6.KINDS}
    lev_ref = {k: L6.real_level(k, 3, CH.ZR, ref, swap, nc) for k in L6.KINDS}
    LR4_hi = L6.real_level('R', 4, ['T'], hi, swap, nc); LR4_ref = L6.real_level('R', 4, ['T'], ref, swap, nc)
    tlab = {k: CH.canon(0, (0, 0, 0), swap=swap) for k in L6.KINDS}
    low = {k: lo[(k,) + tlab[k]] for k in L6.KINDS}
    lowR = lo[('R',) + CH.canon(0, (0, 0, 0, 0), swap=swap)]
    pts = np.array(list(itertools.product(tg, sg, xg)))
    U_ = np.load(a.upper); bx = np.load(a.cells)['box']
    Cres = []
    for ci, b in enumerate(bx):
        ins = np.all((pts >= b[:, 0] - 0) & (pts <= b[:, 1]), axis=1)
        if not ins.any():
            continue
        r = dict(cell=ci, box=b.tolist(), npts=int(ins.sum()))
        for name, cell_up, pt_hi, pt_ref, pt_lo in [('LR4', U_['LR4'][ci], LR4_hi, LR4_ref, lowR)] + \
                [('lev_%s_3' % k, U_['lev_%s_3' % k][ci], lev_hi[k], lev_ref[k], low[k]) for k in L6.KINDS]:
            r[name] = dict(cell_upper=float(cell_up), pt_upper_max=float(pt_hi[ins].max()), pt_lie5c_max=float(pt_ref[ins].max()),
                           pt_proved_lower_max=float(pt_lo[ins].max()),
                           contains_proved_lower=bool(cell_up >= pt_lo[ins].max()),
                           contains_engine_upper=bool(cell_up >= pt_hi[ins].max()),
                           contains_lie5c=bool(cell_up >= pt_ref[ins].max()),
                           ratio_cell_over_pt=float(cell_up / pt_hi[ins].max()),
                           ratio_cell_over_Tword=float(cell_up / max(pt_lo[ins].max(), 1e-300)))
        # N3: the order-five letter in place of the order-six one must fail containment at these points
        r['N3'] = dict(L3_cell=float(U_['L3'][ci]), L4x_proved_lower_max=float(max(low[k][ins].max() for k in L6.KINDS)),
                       L3_fails=bool(U_['L3'][ci] < max(low[k][ins].max() for k in L6.KINDS)),
                       LR3_cell=float(U_['LR3'][ci]), LR4_proved_lower_max=float(lowR[ins].max()),
                       LR3_fails=bool(U_['LR3'][ci] < lowR[ins].max()))
        L4x = max(U_['lev_%s_3' % k][ci] for k in L6.KINDS)
        r['L4x'] = dict(cell_upper=float(U_['L4x'][ci]), max_of_levs=float(L4x), equal=bool(U_['L4x'][ci] == L4x))
        Cres.append(r)
    rec['C'] = Cres
    if a.neg:
        c2 = time.process_time()
        v0, _, _, _ = engine_points(a.seed, tg, sg, xg, N, zero_top=True)
        n1 = {}
        for k in rp:
            rels = [float(np.max(np.abs(v0[(k,) + lab][1] - ref[(k,) + lab]) / np.maximum(ref[(k,) + lab], 1e-300))) for lab in rp[k]]
            n1[k] = dict(max_rel=max(rels), median_rel=float(np.median(rels)),
                         words_off_by_1e_6=int(sum(x > 1e-6 for x in rels)), words=len(rels))
        rec['N1_zero_order6_jets'] = n1
        other = 2 if a.seed == 1 else 1
        ref2_raw = lie_reference(other, tg, sg, xg, N, wanted)
        n2 = {}
        for k, mp in rp.items():
            rels = [float(np.max(np.abs(vals[(k,) + lab][1] - ref2_raw[(k,) + raw]) / np.maximum(ref2_raw[(k,) + raw], 1e-300)))
                    for lab, raw in mp.items()]
            n2[k] = dict(max_rel=max(rels), median_rel=float(np.median(rels)), words_off_by_1e_6=int(sum(x > 1e-6 for x in rels)),
                         words=len(rels))
        rec['N2_other_seed_lie5c'] = n2
        rec['cpu_neg'] = time.process_time() - c2
    rec['cpu_total'] = time.process_time() - c0
    rec['vmhwm_mb'] = vm('VmHWM:')
    json.dump(rec, open(a.out, 'w'), indent=1)
    print(json.dumps({k: rec[k] for k in ('cpu_engine', 'cpu_lie5c', 'cpu_total', 'vmhwm_mb')}))
    print(json.dumps(W, indent=0))


if __name__ == '__main__':
    main()
