"""S5 (WP-I) selftest, on the mini case (test/mini: the production blocks truncated to degrees (10, 10, 12), s5mini.py).

The mini run is bound to row 1DA with p = 52 and the mini's degrees (run.json "degrees": [10, 10], "M": [12]).
Positive controls (must agree):
  P1  for each of the four case rows, the printed boxes follow the rule of def:appc-layouts, and the layout and the boxes
      𝔅 equal B-SOLV's (rep.layout of the row's key, cert.use_region);
  P2  the own part of element (2,1) equals B-SOLV's cert3.certify on the same integers, N, rho (M to 1e-12 relative, every
      bound to 1e-5, and never below cert3's by more than 1e-12 relative);
  P3  Lambda on every strip of every element equals B-SOLV's overlapK.overlapK (1e-10 relative);
  P4  the whole pipeline (4 own parts, 5 regions, 4 aggregations, s5sum) runs and covers every element and strip once;
  P4b s5sum's partial reading of element (2,1) alone gives its part of the full certificate set exactly;
  P5  a run interrupted after a few t-nodes (with a chunk cut off mid-write left behind) and resumed gives the same
      bounds as an uninterrupted run;
  P6  a run taking its majorant sums from a scan of the element (rho 'best') gives the run forming them itself.
  P7  s5sum reads 2 G^rho_ij from p1A's element records (test/gphi, copied from p1A's store) into rho_ij.
  P8  a scan killed after two of the five fields resumes from its per-field cache and gives the uninterrupted scan.
  P9  every output records the run's row, p, (N_t, N_s) and M in its binding, and s5sum takes mu and the targets from
      the row when none is given.
Negative controls (each must be refused):
  N1  corrupted coefficient: one digit changed in case.txt (block 2 1 m) -> case digest refused; with a digests.txt
      whose case line is made to match, the block digest is refused; a coefficient altered in memory after reading is
      refused by the sums;
  N2  wrong case digest: the production digest expected for the mini case -> refused; an output whose binding names
      another case -> refused by s5sum; a scan file whose binding names another case -> refused by the run;
  N3  wrong element: a block read at another element's offset -> refused; the own file of (1,2) put in place of (1,1)
      -> refused; the same with its element field edited to (1,1) -> refused (its block digests are (1,2)'s); element
      (3,1) -> refused; a partial reading of element (3,1) -> refused;
  N4  coverage: a strip removed from, or repeated in, an overlap file -> refused; a resume with another N -> refused;
      a partial reading of (2,1) whose overlap file is missing -> refused; a t-node covered twice in the chunk files ->
      refused by the reduction.
  N5  2 G^rho of an element given both by --twoG and by a record -> refused; a record whose bytes differ from its
      .sha256 file -> refused.
  N6  run parameters: run.json with p = 53 for blocks at p = 52 -> refused; with other degrees -> refused; with no p ->
      refused; outputs made under row 1DA read under row 2DA (same layout, same p) -> refused; an output whose binding
      names p = 53 -> refused.
  R-WP-I additions: P4c B^rho and B^Xi recomputed from the files by their definitions; P7 reads p1A's records rebound
      to the mini case (their meta's background; Grho untouched); N5c the records as written (production) against the
      mini case, N5d a record under another element's name, N5e mu = 1/2, N5f kmax = 2 -> refused; N7 an own or overlap
      file with K = 3 -> refused.
usage: s5selftest.py [WORKDIR]   (default test/selftest; writes there only)"""
import sys, os, json, shutil, time, copy
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault('NAPP1', os.path.join(HERE, 'reused', 'napp1B'))
for p_ in (os.environ['NAPP1'], os.path.join(HERE, 'reused'), HERE):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
import s5case, s5layout, s5own, s5ovl, s5sum, s5guard

ROOT = os.path.dirname(HERE)
MINI = os.path.join(ROOT, 'test', 'mini')
RHO = (2.3, 2.0, 1.4)
NSMALL = [16, 16, 18]
results = []


def ok(name, cond, info=''):
    results.append((name, bool(cond), info))
    print('%-4s %s %s' % ('PASS' if cond else 'FAIL', name, info), flush=True)


def refused(name, fn):
    try:
        fn()
    except s5case.Refused as ex:
        ok(name, True, 'refused: %s' % str(ex)[:150])
        return
    except SystemExit as ex:
        ok(name, ex.code == 2, 'exit %s' % ex.code)
        return
    ok(name, False, 'NOT refused')


MINI_RUN = dict(row='1DA', p=52, degrees=[10, 10], M=[12])


def make_run(d, case_path=None, digests_path=None, expect_case=None, expect_digests=None, **params):
    os.makedirs(d, exist_ok=True)
    cs = expect_case or s5case.sha256_file(os.path.join(MINI, 'case.txt'))
    ds = expect_digests or s5case.sha256_file(os.path.join(MINI, 'digests.txt'))
    cfg = dict(case=case_path or os.path.join(MINI, 'case.txt'), digests=digests_path or os.path.join(MINI, 'digests.txt'),
               expect_case=cs, expect_digests=ds)
    cfg.update(MINI_RUN); cfg.update(params)
    cfg = {k: v for k, v in cfg.items() if v is not None}
    json.dump(cfg, open(os.path.join(d, 'run.json'), 'w'))
    return d


def main(work):
    t0 = time.time()
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(work)
    if not os.path.exists(os.path.join(MINI, 'case.txt')):
        import s5mini
        s5mini.build(MINI)
    # P1
    try:
        rows_ok = []
        for row in ('1DA', '2DA', '2Ds', '1Ds'):
            s5layout.use_row(row)
            rows_ok.append(s5layout.check_against_bsolv() and len(s5layout.elements()) == (6 if row == '1Ds' else 4))
        s5layout.use_row('1DA')
        ok('P1 layouts of the four rows: rule of def:appc-layouts, = B-SOLV', all(rows_ok), '%d rows' % len(rows_ok))
    except Exception as ex:
        s5layout.use_row('1DA')
        ok('P1 layouts of the four rows: rule of def:appc-layouts, = B-SOLV', False, str(ex))
    # P2
    import cert3
    run = make_run(os.path.join(work, 'run'))
    r3 = cert3.certify('s1AB', os.path.join(MINI, 'tables_z.pkl'), 1, 0, tuple(NSMALL), RHO, prec=192, K=4, verbose=False)
    r5 = s5own.cmd_run(run, 1, 0, RHO, N=NSMALL, prec=192, K=4, chunk=2)
    worst, below = 0.0, 0.0
    for ab in r3['bounds']:
        for al, v in r3['bounds'][ab].items():
            for kk in ('main', 'tail'):
                w = r5['bounds'][ab][al][kk]
                worst = max(worst, abs(w / v[kk] - 1)); below = max(below, (v[kk] - w) / v[kk])
    okM = abs(r5['M'] / r3['M'] - 1) < 1e-12
    ok('P2 own part = cert3.certify', okM and worst < 1e-5 and below < 1e-12,
       'M rel %.1e, bounds rel <= %.1e, never below by more than %.1e' % (abs(r5['M'] / r3['M'] - 1), worst, max(below, 0)))
    # P4 (pipeline) and P3 (overlaps against overlapK)
    for (i, j) in s5layout.elements():
        if (i, j) != (1, 0):
            s5own.cmd_run(run, i, j, RHO, N=NSMALL, prec=192, K=4, chunk=2)
    for k in range(5):
        s5ovl.cmd_region(run, k, K=4, prec=256, verbose=False)
    import overlapK
    worstL = 0.0
    for (i, j) in s5layout.elements():
        a5 = s5ovl.cmd_agg(run, i, j, K=4, verbose=False)
        aB = overlapK.overlapK('s1AB', os.path.join(MINI, 'tables_z.pkl'), i, j, 4, prec=256)
        for x, y in zip(aB, a5['strips']):
            for k, v in x['Lambda_by_order'].items():
                worstL = max(worstL, abs(y['Lambda_by_order'][k] / v - 1))
    ok('P3 overlaps = overlapK.overlapK', worstL < 1e-10, 'Lambda rel <= %.1e' % worstL)
    try:
        res = s5sum.main([run])
        ok('P4 pipeline and coverage', len(res['elements']) == 4)
        want = dict(row='1DA', p=52, NtNs=[10, 10], M=[12])
        bound = [json.load(open(os.path.join(run, f)))['binding'].get('run') for f in sorted(os.listdir(run))
                 if f.endswith('.json') and f != 'run.json']
        ok('P9 outputs bound to row and p; mu and targets from the row', res['binding'].get('run') == want and len(bound) >= 13
           and all(b == want for b in bound) and res['mu'] == 1e-5 and res['rho_t_log10'] == -20.47 and res['f_log10'] == -20.62
           and res['sources']['mu'].startswith('row'), '%d output files' % len(bound))
        # R-WP-I: P4c B^rho_ij and B^Xi_ij recomputed from the own and overlap files by sec:appc-outcomes (C:1253-1255)
        okc = True
        for (i4, j4) in s5layout.elements():
            e4 = '%d%d' % (i4 + 1, j4 + 1)
            O4 = json.load(open(os.path.join(run, 'own_%s.json' % e4))); V4 = json.load(open(os.path.join(run, 'ovl_%s.json' % e4)))
            Bv = {}
            for ab4, bd in O4['bounds'].items():
                for al4, v4 in bd.items():
                    lam4 = max(st['Lambda'][ab4][st['beta'].index(al4)] for st in V4['strips'])
                    Bv[(ab4, al4)] = v4['main'] + v4['tail'] + lam4
            n4 = lambda al: sum(int(c) for c in al)
            want_rho = max(v for (ab4, al4), v in Bv.items() if n4(al4) <= 3)
            want_xi = max(1e-5 ** (n4(al4) / 2) * v for (ab4, al4), v in Bv.items() if n4(al4) <= 4)
            orders = sorted({n4(al4) for (ab4, al4) in Bv})
            got_rho, got_xi = float(res['elements'][e4]['B_rho']), float(res['elements'][e4]['B_Xi'])
            okc = okc and orders == [0, 1, 2, 3, 4] and want_rho <= got_rho <= want_rho * 1.0101 and want_xi <= got_xi <= want_xi * 1.0101
        ok('P4c B^rho (|alpha| <= 3) and B^Xi (mu^(|alpha|/2), |alpha| <= 4) = their definitions over the files', okc)
    except s5case.Refused as ex:
        ok('P4 pipeline and coverage', False, str(ex))
    try:
        rp = s5sum.main([run, '--elements', '21'])
        okp = (rp.get('partial') is True and list(rp['elements']) == ['21']
               and rp['elements']['21']['B'] == res['elements']['21']['B'])
        ok('P4b partial reading of (2,1) = its part of the full set', okp)
    except s5case.Refused as ex:
        ok('P4b partial reading of (2,1) = its part of the full set', False, str(ex))
    refused('N3e partial reading of element (3,1)', lambda: s5sum.main([run, '--elements', '31']))
    # P7 2 G^rho from p1A's element records (copies in test/gphi, as p1A wrote them)
    gsrc = os.path.join(ROOT, 'test', 'gphi')
    if os.path.isdir(gsrc):
        import numpy as np, hashlib
        def rewrite(dd, name, newname=None, **meta_edit):
            # rewrite a record's meta (Grho and the G^Phi_J untouched) and its .sha256, as p1A's writer would
            zz = np.load(os.path.join(dd, name), allow_pickle=False); arr = {k: zz[k] for k in zz.files}
            mm = json.loads(str(arr['meta'])); mm.update(meta_edit); arr['meta'] = np.array(json.dumps(mm))
            out_ = os.path.join(dd, newname or name)
            with open(out_, 'wb') as fh:
                np.savez(fh, **arr)
            open(out_ + '.sha256', 'w').write('%s  %s\n' % (hashlib.sha256(open(out_, 'rb').read()).hexdigest(), os.path.basename(out_)))
        mini_bg = 'prod:' + s5case.sha256_file(os.path.join(MINI, 'case.txt'))
        g0 = os.path.join(work, 'gphi_as_written'); shutil.copytree(gsrc, g0)
        refused('N5c p1A records of the production read against the mini case', lambda: s5sum.main([run, '--rho-t', '-20.47', '--gphi', g0]))
        gd = os.path.join(work, 'gphi'); shutil.copytree(gsrc, gd)
        for f_ in sorted(os.listdir(gd)):
            if f_.endswith('.npz'):
                rewrite(gd, f_, background=mini_bg)
        for tag, kw in (('N5d record of (2,1) under the name of (1,2)', dict(newname='el_1_2.npz')),
                        ('N5e record at mu = 1/2', dict(mu=0.5)), ('N5f record over |J| <= 2 only', dict(kmax=2))):
            gb = os.path.join(work, 'gphi_n5'); shutil.rmtree(gb, ignore_errors=True); shutil.copytree(gd, gb)
            rewrite(gb, 'el_2_1.npz', **kw)
            refused(tag, lambda: s5sum.main([run, '--rho-t', '-20.47', '--gphi', gb]))
        r7 = s5sum.main([run, '--rho-t', '-20.47', '--gphi', gd])
        import numpy as np, math
        ok7 = True
        for e in r7['elements']:
            f = os.path.join(gd, 'el_%s_%s.npz' % (e[0], e[1]))
            if os.path.exists(f):
                ok7 = ok7 and abs(r7['elements'][e]['rho_ij_log10'] - (-20.47 - math.log10(2 * float(np.load(f)['Grho'])))) < 1e-12
        ok('P7 2G^rho read from p1A\'s records', ok7 and any('twoG_rho' in v for v in r7['elements'].values()))
        refused('N5a 2G^rho of (2,1) given twice', lambda: s5sum.main([run, '--rho-t', '-20.47', '--gphi', gd, '--twoG', '21=2.0']))
        bad7 = os.path.join(work, 'gphi_bad'); shutil.copytree(gsrc, bad7)
        raw7 = bytearray(open(os.path.join(bad7, 'el_2_1.npz'), 'rb').read()); raw7[-30] ^= 1
        open(os.path.join(bad7, 'el_2_1.npz'), 'wb').write(bytes(raw7))
        refused('N5b p1A record altered', lambda: s5sum.main([run, '--rho-t', '-20.47', '--gphi', bad7]))
    # P5 resume
    run2 = make_run(os.path.join(work, 'run_resume'))
    s5own.cmd_run(run2, 1, 0, RHO, N=NSMALL, prec=192, K=4, chunk=2, lmax=6)
    cdir = os.path.join(run2, 'own_21', 'chunks')
    part = len(os.listdir(cdir))
    open(os.path.join(cdir, 'part_0006_0008.npz'), 'wb').write(b'a chunk cut off by a kill')   # as a job killed mid-write
    r5b = s5own.cmd_run(run2, 1, 0, RHO, N=NSMALL, prec=192, K=4, chunk=2)
    same = all(r5b['bounds'][ab][al] == r5['bounds'][ab][al] for ab in r5['bounds'] for al in r5['bounds'][ab])
    ok('P5 interrupted (and killed mid-write) then resumed run = uninterrupted', same and part == 3 and
       not os.path.exists(os.path.join(cdir, 'part_0006_0008.npz')), '%d chunk files before the resume' % part)
    shutil.copy(os.path.join(cdir, 'c_0002_0004.npz'), os.path.join(cdir, 'c_0003_0005.npz'))
    refused('N4e a t-node covered twice in the chunk files', lambda: s5own.finish(run2, 1, 0))
    os.remove(os.path.join(cdir, 'c_0003_0005.npz'))
    refused('N4b resume with another N', lambda: s5own.cmd_run(run2, 1, 0, RHO, N=[18, 16, 18], prec=192, K=4, chunk=2))
    refused('N4d partial reading of (2,1) with its overlap file missing', lambda: s5sum.main([run2, '--elements', '21']))
    # P6 a run reusing a scan's sums ('best' rho) = a run forming them itself
    run3 = make_run(os.path.join(work, 'run_scan'))
    s5own.cmd_scan(run3, 1, 0, [(2.0, 2.0, 1.4), RHO], 1e-28)
    sc = json.load(open(os.path.join(run3, 'scan_21.json')))
    best = tuple(min([r for r in sc['results'] if 'failed' not in r], key=lambda r: r['nodes'])['rho'])
    r6 = s5own.cmd_run(run3, 1, 0, 'best', N=NSMALL, tol3=1e-28, prec=192, K=4, chunk=2)
    mj = json.load(open(os.path.join(run3, 'own_21', 'majorant.json')))
    if best == RHO:
        same6 = all(r6['bounds'][ab][al] == r5['bounds'][ab][al] for ab in r5['bounds'] for al in r5['bounds'][ab])
    else:
        same6 = r6['M'] == [r for r in sc['results'] if tuple(r['rho']) == best][0]['M']
    ok('P6 run on a scan\'s sums (rho best) = run forming them', same6 and mj.get('from_scan') and tuple(r6['rho']) == best,
       'best rho %s' % (best,))
    # P8 a scan killed after two fields resumes from its cache and gives the uninterrupted scan
    run4 = make_run(os.path.join(work, 'run_cache'))
    cfg4, case4, L4, box4 = s5own.element_setup(run4, 1, 0)
    bl4 = s5own.load_element(case4, 1, 0)
    cpath = os.path.join(run4, 'scan_21.partial.json')
    s5own.majorant_sums(bl4, L4, 1, 0, box4, [(2.0, 2.0, 1.4), RHO], cache=cpath, fields=('R', 'm'), verbose=False)
    had = sorted(json.load(open(cpath))['fields'])
    s4 = s5own.cmd_scan(run4, 1, 0, [(2.0, 2.0, 1.4), RHO], 1e-28)
    ok('P8 scan resumed from its per-field cache = uninterrupted scan',
       had == ['R', 'm'] and not os.path.exists(cpath) and [r.get('BQ') for r in s4['results']] == [r.get('BQ') for r in sc['results']],
       'cached fields %s' % had)
    sc['binding']['case_sha256'] = '0' * 64
    shutil.rmtree(os.path.join(run3, 'own_21')); os.remove(os.path.join(run3, 'own_21.json'))
    json.dump(sc, open(os.path.join(run3, 'scan_21.json'), 'w'))
    refused('N2c scan file bound to another case', lambda: s5own.cmd_run(run3, 1, 0, 'best', N=NSMALL, tol3=1e-28, prec=192, K=4, chunk=2))
    # N1 corrupted coefficient
    bad = os.path.join(work, 'bad'); os.makedirs(bad)
    raw = open(os.path.join(MINI, 'case.txt'), 'rb').read()
    c = s5case.Case(os.path.join(MINI, 'case.txt'), os.path.join(MINI, 'digests.txt'), expect_case=None, expect_digests=None)
    a, b = c.ends((2, 1, 'm'))
    blk = raw[a:b]
    pos = a + blk.index(b'\n') + 1                      # first data line of the block
    line_end = raw.index(b'\n', pos)
    line = raw[pos:line_end]
    toks = line.split(b' ')
    t = toks[2]
    d = t[-1:]
    toks[2] = t[:-1] + (b'1' if d != b'1' else b'2')
    raw2 = raw[:pos] + b' '.join(toks) + raw[line_end:]
    open(os.path.join(bad, 'case.txt'), 'wb').write(raw2)
    shutil.copy(os.path.join(MINI, 'digests.txt'), os.path.join(bad, 'digests.txt'))
    refused('N1a corrupted coefficient: case digest', lambda: s5case.Case(os.path.join(bad, 'case.txt'), os.path.join(bad, 'digests.txt'),
                                                                        expect_case=None, expect_digests=None))
    dg = open(os.path.join(MINI, 'digests.txt')).read().split('\n')
    dg[0] = 'case sha256 %s' % s5case.sha256_file(os.path.join(bad, 'case.txt'))
    open(os.path.join(bad, 'digests2.txt'), 'w').write('\n'.join(dg))
    def n1b():
        cb = s5case.Case(os.path.join(bad, 'case.txt'), os.path.join(bad, 'digests2.txt'), expect_case=None, expect_digests=None)
        cb.read_block(2, 1, 'm')
    refused('N1b corrupted coefficient: block digest', n1b)
    def n1c():
        blk = c.read_block(2, 1, 'm')
        idx = next(k for k, z in enumerate(blk['Z']) if z != 0 and k > 0)
        blk['Z'][idx] += 1
        c.check_values(blk)
    refused('N1c coefficient altered in memory: sums', n1c)
    def n1d():
        from flint import fmpz_mat
        blk = c.read_block(2, 1, 'm')
        n1, n2, n3 = blk['shape']
        Z = list(blk['Z']); idx = next(k for k, z in enumerate(Z) if z != 0 and k > 0); Z[idx] -= 7
        s5own.check_matrix(c, (2, 1, 'm'), dict(Z=fmpz_mat(n1, n2 * n3, Z)))
    refused('N1d coefficient altered in the matrix used: sums', n1d)
    # N2 wrong case digest
    refused('N2a wrong expected case digest', lambda: s5case.Case(os.path.join(MINI, 'case.txt'), os.path.join(MINI, 'digests.txt'),
                                                                 expect_case=s5case.PROD_CASE_SHA, expect_digests=None))
    def with_files(edit):
        d = os.path.join(work, 'tamper');
        if os.path.exists(d):
            shutil.rmtree(d)
        shutil.copytree(run, d, ignore=shutil.ignore_patterns('own_??', 'chunks'))
        edit(d)
        return lambda: s5sum.main([d])
    def e_case(d):
        f = os.path.join(d, 'own_22.json'); R = json.load(open(f)); R['binding']['case_sha256'] = s5case.PROD_CASE_SHA; json.dump(R, open(f, 'w'))
    refused('N2b output bound to another case', with_files(e_case))
    # N3 wrong element
    def n3a():
        cc = s5case.Case(os.path.join(MINI, 'case.txt'), os.path.join(MINI, 'digests.txt'), expect_case=None, expect_digests=None)
        cc.offsets[(1, 1, 'R')], cc.offsets[(1, 2, 'R')] = cc.offsets[(1, 2, 'R')], cc.offsets[(1, 1, 'R')]
        cc.read_block(1, 1, 'R')
    refused('N3a block read at another element\'s place', n3a)
    def e_swap(d):
        shutil.copy(os.path.join(d, 'own_12.json'), os.path.join(d, 'own_11.json'))
    refused('N3b own file of (1,2) in place of (1,1)', with_files(e_swap))
    def e_swap2(d):
        R = json.load(open(os.path.join(d, 'own_12.json'))); R['element'] = [1, 1]; json.dump(R, open(os.path.join(d, 'own_11.json'), 'w'))
    refused('N3c same, element field edited', with_files(e_swap2))
    refused('N3d element (3,1)', lambda: s5own.cmd_run(run, 2, 0, RHO, N=NSMALL))
    # N4 coverage
    def e_drop(d):
        f = os.path.join(d, 'ovl_21.json'); R = json.load(open(f)); R['strips'] = R['strips'][:-1]; json.dump(R, open(f, 'w'))
    refused('N4a strip missing', with_files(e_drop))
    def e_dup(d):
        f = os.path.join(d, 'ovl_21.json'); R = json.load(open(f)); R['strips'] = R['strips'] + R['strips'][:1]; json.dump(R, open(f, 'w'))
    refused('N4c strip repeated', with_files(e_dup))
    # N7 (R-WP-I) an own or overlap file without the order-4 bounds (K = 3)
    def e_k3own(d):
        f = os.path.join(d, 'own_21.json'); R = json.load(open(f)); R['K'] = 3
        R['bounds'] = {ab: {al: v for al, v in bd.items() if sum(map(int, al)) <= 3} for ab, bd in R['bounds'].items()}
        json.dump(R, open(f, 'w'))
    refused('N7a own file with K = 3', with_files(e_k3own))
    def e_k3ovl(d):
        f = os.path.join(d, 'ovl_21.json'); R = json.load(open(f)); R['K'] = 3
        for st in R['strips']:
            keep = [k for k, al in enumerate(st['beta']) if sum(map(int, al)) <= 3]
            st['beta'] = [st['beta'][k] for k in keep]; st['Lambda'] = {ab: [v[k] for k in keep] for ab, v in st['Lambda'].items()}
        json.dump(R, open(f, 'w'))
    refused('N7b overlap file with K = 3', with_files(e_k3ovl))
    # N6 run parameters
    refused('N6a run.json p = 53 for blocks at p = 52', lambda: s5own.open_run(make_run(os.path.join(work, 'run_p53'), p=53)))
    refused('N6b run.json with other degrees', lambda: s5own.open_run(make_run(os.path.join(work, 'run_deg'), degrees=[10, 11])))
    refused('N6c run.json with no p', lambda: s5own.open_run(make_run(os.path.join(work, 'run_nop'), p=None)))
    def e_row(d):
        f = os.path.join(d, 'run.json'); R = json.load(open(f)); R['row'] = '2DA'; json.dump(R, open(f, 'w'))
    refused('N6d outputs of row 1DA read under row 2DA', with_files(e_row))
    def e_p(d):
        f = os.path.join(d, 'own_12.json'); R = json.load(open(f)); R['binding']['run']['p'] = 53; json.dump(R, open(f, 'w'))
    refused('N6e output bound to p = 53', with_files(e_p))
    s5layout.use_row('1DA')
    npass = sum(1 for r in results if r[1])
    print('selftest: %d of %d passed in %.0f s; %s' % (npass, len(results), time.time() - t0, s5guard.usage()), flush=True)
    return npass == len(results)


if __name__ == '__main__':
    s5guard.start()
    work = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'test', 'selftest')
    sys.exit(0 if main(work) else 1)
