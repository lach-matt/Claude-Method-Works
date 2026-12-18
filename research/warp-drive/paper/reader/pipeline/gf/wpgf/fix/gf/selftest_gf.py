"""WP-GF selftest: every claim of gffix.py and gphi_gf.py, each with a negative control that must fail.
usage: selftest_gf.py RUN [--quick]        (reads RUN; writes only under a scratch directory beside this file's tree)
  A  source identity: gffix.cell_jets_gf is prodbg's cell_jets line for line apart from the lines marked '# GF'
  B  the masks: phi_const calls Phi constant exactly where phi_jet returns an exact constant jet
  C  chi_zero: a weight is called identically zero only where both Phi factors are the same exact constant
  D  the cover of a split cell: split8's 8 closed sub-boxes cover the cell exactly
  E  the largest-over-sub-cells rule (merge_max), NaN taken as +inf
  F  the robust wrapper: identity where nothing fails; halving and splitting where a stand-in refuses wide cells;
     refusal (Refused) where a cell fails at every depth
  G  refusal of an incomplete or non-finite element (writable), on gphi_element_prod's own count over the real cover
  H  no change where nothing failed: cell_jets_gf gives the same floats as the original on cells with no residue weight
     (element (1,1), element (1,2)'s v-strip); on a residue cell it differs, and the fields' radii shrink
  I  seeding: only residue-free batches of the original checkpoint are copied
  J  one writer per checkpoint (lock), a dead writer's lock taken over
"""
import sys, os, json, inspect, textwrap, tempfile, shutil, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gphi_gf as GG                 # imports the tree's wpd.py and code
import gffix as GF
import numpy as np

RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print('%-4s %-70s %s' % ('ok' if ok else 'FAIL', name, detail), flush=True)


def must_fail(name, fn):
    """a negative control: fn() must raise or return False"""
    try:
        r = fn()
        ok = (r is False)
    except (AssertionError, SystemExit, GF.Refused, ValueError):
        ok = True
    check('neg: ' + name, ok)


def same_source(a_src, b_src):
    a = textwrap.dedent(a_src).splitlines()[1:]
    b = [l for l in textwrap.dedent(b_src).splitlines()[1:] if '# GF' not in l]
    return a == b


def main():
    run = os.path.abspath(sys.argv[1]); quick = '--quick' in sys.argv
    scratch = tempfile.mkdtemp(prefix='selftest_gf_', dir=os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tests'))
    t0 = time.process_time()
    cfg, D, case, PB, bg11, grid, cells11, bt, batches11 = GG.setup(run, 1, 1)
    import tmk as TK
    from bjet import BJet
    TK.set_order(3)

    # A
    so, sg = inspect.getsource(PB.ProdBackground.cell_jets), inspect.getsource(GF.cell_jets_gf)
    check('A source identity of cell_jets_gf (minus # GF lines) with prodbg.cell_jets', same_source(so, sg),
          '%d lines' % len(so.splitlines()))
    mut = so.replace('nz_cells(wgt)', 'nz_cells(wgt * 2.0)')
    must_fail('A a one-token mutation of the original is detected', lambda: same_source(mut, sg))
    check('A prodbg is the pinned copy', GG.md5f(PB.__file__) == GF.PRODBG_MD5)

    # B: synthetic s hulls through the real phi_jet
    s_vals = np.array([[1.0, 1.5], [3.0, 9.0], [-4.0, -1.0], [-2.0, 0.0], [0.2, 0.4], [0.99, 1.2], [-0.1, 0.1]])
    mid = 0.5 * (s_vals[:, 0] + s_vals[:, 1]); rad = 0.5 * (s_vals[:, 1] - s_vals[:, 0])
    T = TK.var(mid, rad, 0)            # s = mid + rad * delta_0 over the cell
    K = GF.phi_const(T)
    Nn = 1
    import bjet as BJ
    sj = BJet(TK.zeros((len(BJ.basis(Nn)[0]), len(s_vals))), Nn); sj.c[0] = T
    P = PB.phi_jet(T, sj, Nn)
    exact = np.array([(np.all(P.c.c[1:, :, q] == 0) and np.all(P.c.c[0, 1:, q] == 0) and np.all(np.asarray(P.c.rad)[..., q] == 0))
                      for q in range(len(s_vals))])
    # want: the value on hulls strictly inside s >= 1 or s <= 0, nan on hulls across (0, 1); a hull that only touches 0 or 1
    # ([1, 1.5], [-2, 0]) may come out either way, since TK.var's hull is outward by an ulp (nan is the conservative side)
    want = np.array([1, 1, 0, 0, np.nan, np.nan, np.nan]); touch = np.array([True, False, False, True, False, False, False])
    okB = all((np.isnan(K[q]) and (np.isnan(want[q]) or touch[q])) or K[q] == want[q] for q in range(len(s_vals)))
    okB2 = all(exact[q] == (not np.isnan(K[q])) for q in range(len(s_vals)))
    okB3 = all(np.isnan(K[q]) or P.c.c[0, 0, q] == K[q] for q in range(len(s_vals)))
    check('B phi_const: 1 on s >= 1, 0 on s <= 0, nan across [0, 1] (touching hulls: either)', okB, str(K.tolist()))
    check('B phi_jet returns an exact constant (rad 0) exactly where phi_const is not nan, of that value', okB2 and okB3,
          str(exact.tolist()))
    must_fail('B a hull straddling 1 by 1e-12 is not called constant',
              lambda: not np.isnan(GF.phi_const(_tm(TK, [1.0 - 1e-12], [1.5]))[0]) or False)

    # C
    one, zero, nan = np.array([1.0]), np.array([0.0]), np.array([np.nan])
    check('C chi_1 = 1 - Phi_1 is zero where Phi_1 == 1, not where Phi_1 == 0 or unknown (n = 2)',
          GF.chi_zero([None, one], 1, 2, 1)[0] and not GF.chi_zero([None, zero], 1, 2, 1)[0] and not GF.chi_zero([None, nan], 1, 2, 1)[0])
    check('C chi_2 = Phi_1 is zero where Phi_1 == 0 (n = 2)', GF.chi_zero([None, zero], 2, 2, 1)[0] and not GF.chi_zero([None, one], 2, 2, 1)[0])
    check('C chi_2 = Phi_1 - Phi_2 (n = 3): zero where both are the same constant',
          GF.chi_zero([None, one, one], 2, 3, 1)[0] and GF.chi_zero([None, zero, zero], 2, 3, 1)[0] and not GF.chi_zero([None, one, zero], 2, 3, 1)[0])
    check('C no strip (n = 1): never zero', not GF.chi_zero([None], 1, 1, 1)[0])
    must_fail('C nan == nan is never taken as equal constants', lambda: bool(GF.chi_zero([None, nan, nan], 2, 3, 1)[0]))

    # D
    rng = np.random.default_rng(1)
    cell = np.array([[-0.9999668598175049, -0.7894635200500488], [0.6999492645263672, 0.8999180793762207], [-1.0, -0.875]])
    subs = GG.split8(cell)

    def covers(subs, cell, npts=20000):
        ok = all(np.all(sb[:, 0] >= cell[:, 0]) and np.all(sb[:, 1] <= cell[:, 1]) for sb in subs)
        for a in range(3):                       # per axis: the intervals, sorted, start at lo, leave no gap, end at hi
            iv = sorted(set((sb[a, 0], sb[a, 1]) for sb in subs))
            ok &= iv[0][0] == cell[a, 0] and max(e for _, e in iv) == cell[a, 1]
            ok &= all(iv[n + 1][0] <= max(e for _, e in iv[:n + 1]) for n in range(len(iv) - 1))
        pts = cell[:, 0] + rng.random((npts, 3)) * (cell[:, 1] - cell[:, 0])
        pts = np.vstack([pts, np.array(np.meshgrid(*cell)).reshape(3, -1).T])
        inside = np.zeros(len(pts), bool)
        for sb in subs:
            inside |= np.all((pts >= sb[:, 0]) & (pts <= sb[:, 1]), axis=1)
        return bool(ok and inside.all())
    check('D split8: 8 sub-boxes inside the cell, meeting at one float per axis, every sampled point covered', covers(subs, cell))
    gap = subs.copy(); gap[gap[:, 0, 0] > cell[0, 0], 0, 0] = np.nextafter(gap[gap[:, 0, 0] > cell[0, 0], 0, 0], 1)
    must_fail('D a split with a one-ulp gap is detected', lambda: covers(gap, cell))
    tiny = np.array([[0.5, np.nextafter(0.5, 1)], [0, 1], [0, 1]])
    check('D split8 of a one-ulp interval still covers it', covers(GG.split8(tiny), tiny))

    # E
    def fake_out(vals, kmax=3):
        vals = np.asarray(vals, float)
        return {k: dict(GJ=np.tile(vals * (k + 1), (7 ** k, 1)), Gmax=vals * (k + 1), Garg=np.zeros(len(vals), int), Gw=vals * (k + 1))
                for k in range(kmax + 1)}
    outs = [fake_out([1.0]), fake_out([5.0]), fake_out([2.0])]
    m = GG.merge_max(outs, 3)
    check('E merge_max: each word and Gw, Gmax are the largest over sub-cells', all(np.all(m[k]['GJ'] == 5.0 * (k + 1)) and
          m[k]['Gw'][0] == 5.0 * (k + 1) and m[k]['Gmax'][0] == 5.0 * (k + 1) for k in range(4)))
    m2 = GG.merge_max([fake_out([1.0]), fake_out([np.nan])], 3)
    check('E a NaN sub-cell bound makes the cell +inf', all(np.isinf(m2[k]['Gmax'][0]) for k in range(4)))

    def merge_min(outs, kmax):
        return {k: dict(GJ=np.min(np.concatenate([o[k]['GJ'] for o in outs], axis=1), axis=1)[:, None]) for k in range(kmax + 1)}
    must_fail('E a min-over-sub-cells merge is below a sub-cell bound',
              lambda: all(np.all(merge_min(outs, 3)[k]['GJ'] >= np.concatenate([o[k]['GJ'] for o in outs], axis=1).max(axis=1)[:, None])
                          for k in range(4)))

    # F: the wrapper on stand-ins (no engine)
    def standin(maxw):
        calls = []

        def g(bg, cells, *a, **kw):
            cells = np.asarray(cells, float); calls.append(len(cells))
            w = (cells[:, :, 1] - cells[:, :, 0]).max(axis=1)
            if np.any(w > maxw):
                raise AssertionError('TMK recip: range contains 0')
            v = cells[:, 1, 1] + 10 * w          # a bound that depends on the cell (larger on a larger cell)
            return fake_out(v), {}
        return g, calls
    cells8 = np.array([[[0, .125], [0, .125], [q / 8, (q + 1) / 8]] for q in range(8)], float)
    g, calls = standin(1.0)
    R = GG.Robust(g, 2)
    out_r, _ = R(None, cells8, 0, 0, 1.0, 3, 0)
    out_d, _ = g(None, cells8, 0, 0, 1.0, 3, 0)
    check('F identity where nothing fails (bit for bit)', all(np.array_equal(out_r[k][f], out_d[k][f]) for k in range(4)
                                                         for f in ('GJ', 'Gmax', 'Gw')))
    g2, calls2 = standin(0.07)                 # whole cells (width 0.125) refused, half cells (0.0625) accepted
    R2 = GG.Robust(g2, 2)
    out2, _ = R2(None, cells8, 0, 0, 1.0, 3, 0)
    want2 = []
    for c in cells8:
        sub = GG.split8(c); w = (sub[:, :, 1] - sub[:, :, 0]).max(axis=1); want2.append((sub[:, 1, 1] + 10 * w).max())
    check('F a refused cell is split once and bounded by the largest over its 8 sub-cells',
          np.allclose(out2[0]['Gmax'], want2, rtol=0, atol=0) and out2[0]['GJ'].shape == (1, 8), str(calls2[:6]))
    check('F the split bound is at least each sub-cell bound (never below)', all(out2[k]['Gmax'][q] >= want2[q] * (k + 1)
                                                                                 for k in range(4) for q in range(8)))
    g3, _ = standin(0.0)
    R3 = GG.Robust(g3, 2)
    must_fail('F a cell refused at every depth raises Refused (no bound returned)', lambda: R3(None, cells8[:1], 0, 0, 1.0, 3, 0))
    R4 = GG.Robust(g2, 0)
    must_fail('F depth 0: a refused cell is refused, not split', lambda: R4(None, cells8[:1], 0, 0, 1.0, 3, 0))

    def gnan(bg, cells, *a, **kw):
        o, t = standin(1.0)[0](bg, cells, *a, **kw); o[2]['Gmax'][0] = np.nan; return o, t
    must_fail('F a NaN bound is not taken as finite (the stand-in always NaNs: refused)', lambda: GG.Robust(gnan, 1)(None, cells8[:1], 0, 0, 1.0, 3, 0))

    # G: gphi_element_prod over the real cover of (1,1) with a stand-in gphi_cells
    orig_gc = PB.PH.gphi_cells
    try:
        PB.PH.gphi_cells = lambda bg, cells, *a, **kw: (fake_out(np.ones(len(cells))), {})
        ck = os.path.join(scratch, 'G.json')
        r = PB.gphi_element_prod(case, 1, 1, 1.0, 3, grid=grid, batch=bt, ckpt=ck, max_batches=5)
        must_fail('G an element with 5 of 162 batches is refused', lambda: GG.writable(r, 1, 1))
        r = PB.gphi_element_prod(case, 1, 1, 1.0, 3, grid=grid, batch=bt, ckpt=ck)
        check('G the same element completed is writable', GG.writable(r, 1, 1) and r['ncells_done'] == len(cells11))
        st = json.load(open(ck)); del st['done']['17']; json.dump(st, open(ck, 'w'))
        PB.PH.gphi_cells = lambda bg, cells, *a, **kw: (_ for _ in ()).throw(AssertionError('stand-in refuses'))
        must_fail('G a missing batch the engine refuses: gphi_element_prod raises, nothing to write',
                  lambda: PB.gphi_element_prod(case, 1, 1, 1.0, 3, grid=grid, batch=bt, ckpt=ck))
        r = dict(r); r['finite'] = False; r['Grho'] = float('inf')
        must_fail('G a non-finite element is refused', lambda: GG.writable(r, 1, 1))
    finally:
        PB.PH.gphi_cells = orig_gc

    # I: seeding from the real original checkpoint of (1,2) (read only), into the scratch directory
    cfg2, D2, case2, PB2, bg12, grid2, cells12, bt2, batches12 = GG.setup(run, 1, 2)
    res_b, rcell = GG.residue_batches(bg12, cells12, batches12)
    oc = os.path.join(run, 'gphi', 'el_1_2.json')
    if os.path.exists(oc):
        ck = os.path.join(scratch, 'I.json')
        seeded = GG.seed(oc, ck, res_b, batches12)
        st0 = json.load(open(oc)); st1 = json.load(open(ck))
        check('I seeded = the original batches with no residue cell, copied unchanged',
              seeded == sorted(int(b) for b in st0['done'] if not res_b[int(b)]) and
              all(st1['done'][str(b)] == st0['done'][str(b)] for b in seeded) and set(st1['done']) == set(str(b) for b in seeded),
              'seeded %s, superseded %s' % (seeded, st1['gf']['superseded_orig_Gmax']))
        must_fail('I a residue batch is never seeded', lambda: any(res_b[b] for b in seeded) or False)
        ck2 = os.path.join(scratch, 'I2.json')
        seeded2 = GG.seed(oc, ck2, res_b, batches12, 'keep', [7])
        st2 = json.load(open(ck2))
        check("I mode 'keep': every finished original batch except the redo list, copied unchanged",
              seeded2 == sorted(int(b) for b in st0['done'] if int(b) != 7) and '7' not in st2['done'] and
              all(st2['done'][str(b)] == st0['done'][str(b)] for b in seeded2), 'seeded %s' % seeded2)
    else:
        check('I seeding (no original checkpoint of (1,2) here: skipped)', True)

    # J: one writer per checkpoint
    lk = os.path.join(scratch, 'J.json.lock')
    GG.lock(lk)
    must_fail('J a second writer while the first lives is refused', lambda: GG.lock(lk))
    os.remove(lk); open(lk, 'w').write('999999999 2026-01-01T00:00:00Z\n')
    GG.lock(lk)
    check('J a lock left by a dead process is taken over', open(lk).read().split()[0] == str(os.getpid()))
    os.remove(lk)

    # H: the real engine, N = 1, single cells (cost: a few CPU-s per cell)
    def jets(bg, c, fixed):
        GF.install('all' if fixed else 'off')
        try:
            F, _ = bg.cell_jets(np.asarray(c, float)[None], 1)
        finally:
            GF.install('off')
        return F
    picks = [(bg11, cells11[batches11[0][0]], '(1,1) batch 0'), (bg11, cells11[batches11[80][0]], '(1,1) batch 80')]
    picks += [(bg12, cells12[batches12[0][3]], '(1,2) batch 0 (v-strip)')]
    if quick:
        picks = picks[:1]
    for bg, c, name in picks:
        a, b = jets(bg, c, False), jets(bg, c, True)
        same = all(np.array_equal(a[k].c.c, b[k].c.c) and np.array_equal(np.asarray(a[k].c.rad), np.asarray(b[k].c.rad)) for k in a)
        check('H no residue weight, %s: fixed jets == original jets, bit for bit' % name, same and GF.residue_cells(bg, c[None])[0][0] == 0)
    c = cells12[128]
    a, b = jets(bg12, c, False), jets(bg12, c, True)
    ra = max(float(np.max(np.asarray(a[k].c.rad))) for k in a); rb = max(float(np.max(np.asarray(b[k].c.rad))) for k in b)
    # the residue weight's coefficients are exact zeros, so the original adds exact zeros to every centre coefficient and
    # only radius: the centres agree bit for bit and every radius of the fixed jets is no larger (nested enclosures)
    check('H on a residue cell ((1,2) cell 128) the centre coefficients agree bit for bit',
          all(np.array_equal(a[k].c.c, b[k].c.c) for k in a))
    check('H on that cell every radius of the fixed jets is <= the original\'s',
          all(np.all(np.asarray(b[k].c.rad) <= np.asarray(a[k].c.rad)) for k in a))
    must_fail('H on that cell the fixed jets differ from the original (radii)',
              lambda: all(np.array_equal(np.asarray(a[k].c.rad), np.asarray(b[k].c.rad)) for k in a))
    check('H on that cell the largest field radius shrinks', rb < ra, 'original %.3g, fixed %.3g' % (ra, rb))

    shutil.rmtree(scratch, ignore_errors=True)
    nf = sum(1 for r in RESULTS if not r[1])
    print('selftest_gf: %d checks, %d failed, %.1f CPU-s' % (len(RESULTS), nf, time.process_time() - t0))
    sys.exit(1 if nf else 0)


def _tm(TK, lo, hi):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    return TK.var(0.5 * (lo + hi), 0.5 * (hi - lo), 0)


if __name__ == '__main__':
    main()
