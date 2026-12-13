"""WP-PROV2 item 8: how much does one level of refinement contract the stored upper ends?  Read only.

For every cell of every level L >= 1 of a run (or --level L), and every quantity: the letters Lambda_1..3 (L1..L3) and
Lambda^R_0..3 (LR0..LR3) of the chunks, and every key of the cpl and cpf2 sidecars when the run has them, it reports
  child / parent        the child's stored upper end over its parent's (stored letters are min(own, parent's), so <= 1)
  child_raw / parent    the child's own upper end (the chunk's q_raw) over its parent's: the contraction itself
  child / point         the child's stored upper end over the point value at the child's centre, from the engine's float
                        path (letters only): letters.cell_letters, the code wpd's workers run, on the zero-width cell
                        [c, c] with the Taylor-model order set to 1 (the lowest the engine's variables admit; at zero
                        width the linear terms vanish), i.e. the float value at c with its rounding radius (FLOAT).  The engine files must equal the run's config engine record, as wpd's
                        work requires; otherwise the point column is refused and said so.
  parent / point        the parent's stored upper end over the same point value
with the quantiles (min, 10 %, 50 %, 90 %, max) of each, the count of cells, and the count left out as non-finite.
Nothing is written into the run and no claim is taken; chunks are read only when their .sha256 matches.

usage: contract.py WPD_DIR RUN [--level L] [--no-points] [--max-points N] [--json OUT]
       contract.py selftest WPD_DIR RUN_WITH_LEVEL_1 [--max-points N]   (default 1 point; 0 leaves the point column out)"""
import sys, os, json, glob, hashlib, time, importlib.util
import numpy as np

LET = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3']
SIDES = ('cpl', 'cpf2')
QS = (0.0, 0.1, 0.5, 0.9, 1.0)


def _sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def _complete(fn):
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    rec = open(fn + '.sha256').read().split()
    return bool(rec) and rec[0] == _sha(fn)


def load_wpd(wdir):
    fn = os.path.join(os.path.abspath(wdir), 'wpd.py')
    spec = importlib.util.spec_from_file_location('wpd_for_contract', fn)
    W = importlib.util.module_from_spec(spec)
    argv = sys.argv; sys.argv = [fn]
    try:
        spec.loader.exec_module(W)
    finally:
        sys.argv = argv
    return W, hashlib.md5(open(fn, 'rb').read()).hexdigest()


def levels_of(run):
    return sorted(int(os.path.basename(p)[1:3]) for p in glob.glob(os.path.join(run, 'levels', 'L[0-9][0-9].npz')))


def read_level(run, lev):
    """the plan and every quantity of a level: letters (stored and raw) and the sidecars present on every chunk"""
    pf = os.path.join(run, 'levels', 'L%02d.npz' % lev)
    if not _complete(pf):
        raise RuntimeError('plan %s missing or damaged' % pf)
    P = dict(np.load(pf))
    n = len(P['box'])
    V = {}
    got = np.zeros(n, bool)
    for c in range(int(P['nchunk'])):
        fn = os.path.join(run, 'store', 'L%02d' % lev, 'c%05d.npz' % c)
        if not _complete(fn):
            raise RuntimeError('chunk %s missing or damaged' % fn)
        Z = np.load(fn); ids = Z['id']
        if not np.array_equal(Z['box'], P['box'][ids]):
            raise RuntimeError('chunk %s: boxes differ from the plan' % fn)
        got[ids] = True
        for q in LET:
            for suf in ('', '_raw'):
                V.setdefault('let:' + q + suf, np.full(n, np.nan))[ids] = Z[q + suf]
        for s in SIDES:
            sf = fn[:-4] + '.%s.npz' % s
            if _complete(sf):
                Y = np.load(sf)
                for k in Y.files:
                    if k in ('id', 'meta') or Y[k].dtype.kind not in 'fiu' or Y[k].shape != (len(Y['id']),):
                        continue
                    V.setdefault('%s:%s' % (s, k), np.full(n, np.nan))[Y['id']] = Y[k]
    if not got.all():
        raise RuntimeError('cells of L%02d missing from the store' % lev)
    return P, V


def quant(a):
    a = np.asarray(a, float); f = np.isfinite(a)
    if not f.any():
        return dict(n=0, nonfinite=int((~f).sum()))
    q = np.quantile(a[f], QS)
    return dict(n=int(f.sum()), nonfinite=int((~f).sum()), min=float(q[0]), q10=float(q[1]), q50=float(q[2]), q90=float(q[3]),
                max=float(q[4]))


def point_letters(W, cfg, centres, elems, log=print):
    """the engine's float path at points: wpd's own letters code on zero-width cells, Taylor-model order 1 (FLOAT)"""
    now = W.engine_md5s()
    diff = sorted(k for k in set(now) | set(cfg.get('engine', {})) if k != 'wpd.py' and now.get(k) != cfg['engine'].get(k))
    if diff:
        raise RuntimeError('engine files differ from the run\'s config engine record: %s' % ', '.join(diff))
    import tmk as TK, letters as LT
    if hasattr(W, 'gf_install'):
        W.gf_install(cfg)
    D = W.domain(cfg)
    TK.set_order(1)                                   # order 1: the lowest TK.var accepts; zero width makes it a point
    boxes = np.stack([centres, centres], axis=2)
    out = {q: np.full(len(centres), np.nan) for q in LET}
    cpu = {}
    for e in sorted(set(map(tuple, np.asarray(elems).tolist()))):
        sel = np.nonzero(np.all(np.asarray(elems) == np.array(e), axis=1))[0]
        bg = None if cfg.get('mock') else D.bg(np.array(e))
        c0 = time.process_time()
        lt, _ = LT.cell_letters(bg, boxes[sel], cfg['N'], 'tmk', words=cfg.get('words', 'full'))
        cpu[str(e)] = time.process_time() - c0
        for i, q in enumerate(LET[:3]):
            out[q][sel] = lt['L'][i]
        for i, q in enumerate(LET[3:]):
            out[q][sel] = lt['LR'][i]
        log('  point path, element %s: %d points, %.1f CPU-s' % (e, len(sel), cpu[str(e)]))
    TK.set_order(cfg['K'])
    return out, cpu


def contraction(wdir, run, level=None, points=True, max_points=64, log=print):
    run = os.path.abspath(run)
    W, wmd5 = load_wpd(wdir)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    levs = levels_of(run)
    todo = [l for l in levs if l >= 1] if level is None else [int(level)]
    if not todo:
        raise RuntimeError('%s has no level 1' % run)
    plans = {}
    vals = {}
    for l in levs:
        plans[l], vals[l] = read_level(run, l)
    rep = dict(run=run, wpd_md5=wmd5, background=cfg.get('background'), mode=cfg.get('mode'), levels=levs, by_level={})
    for L in todo:
        P, V = plans[L], vals[L]
        n = len(P['box']); pl = P['plev'].astype(int); pi = P['parent'].astype(int)
        par = {}
        for k in V:
            if k.endswith('_raw'):
                continue
            pv = np.full(n, np.nan)
            for l0 in np.unique(pl):
                m = pl == l0
                if k in vals[int(l0)]:
                    pv[m] = vals[int(l0)][k][pi[m]]
            par[k] = pv
        R = {}
        for k in sorted(par):
            r = dict(child_over_parent=quant(V[k] / par[k]))
            if k + '_raw' in V:
                r['child_raw_over_parent'] = quant(V[k + '_raw'] / par[k])
            R[k] = r
        pt = None
        if points:
            ctr = P['box'].mean(axis=2)
            m = min(n, max_points)
            try:
                pt, cpu = point_letters(W, cfg, ctr[:m], P['elem'][:m], log)
                for q in LET:
                    k = 'let:' + q
                    R[k]['child_over_point'] = quant(V[k][:m] / pt[q])
                    R[k]['parent_over_point'] = quant(par[k][:m] / pt[q])
                    if q in ('L1', 'L2', 'L3'):
                        R[k]['child_raw_over_point'] = quant(V[k + '_raw'][:m] / pt[q])
                rep.setdefault('point_path', {})[str(L)] = dict(cells=m, cpu_s=cpu, label='FLOAT (engine at the centre, zero width, order 1)')
            except Exception as e:                       # the column is refused, never guessed
                rep.setdefault('point_path', {})[str(L)] = dict(refused='%s: %s' % (type(e).__name__, e))
        rep['by_level'][str(L)] = dict(cells=n, parents=int(len(set(zip(pl.tolist(), pi.tolist())))), quantities=R,
                                       points=None if pt is None else {q: pt[q].tolist() for q in LET})
    return rep


def show(rep):
    for L, b in rep['by_level'].items():
        print('level %s: %d children of %d parents  (%s)' % (L, b['cells'], b['parents'], json.dumps(rep.get('point_path', {}).get(L))))
        for k, r in b['quantities'].items():
            for col in ('child_over_parent', 'child_raw_over_parent', 'child_over_point', 'child_raw_over_point', 'parent_over_point'):
                if col in r and r[col]['n']:
                    x = r[col]
                    print('  %-16s %-22s n %3d  min %.4g  q10 %.4g  q50 %.4g  q90 %.4g  max %.4g%s' % (
                        k, col, x['n'], x['min'], x['q10'], x['q50'], x['q90'], x['max'], '  (%d non-finite)' % x['nonfinite'] if x['nonfinite'] else ''))
                elif col in r:
                    print('  %-16s %-22s none finite (%d)' % (k, col, r[col]['nonfinite']))


def selftest(wdir, run, npts=1):
    """on a real store with a level 1: the stored ratios are <= 1 (min rule), raw/parent is what the chunks hold, the
    point values sit below the child's upper ends; then negative controls on a copy: a damaged chunk is refused, an
    engine file that differs refuses the point column, a run without level 1 is refused"""
    import tempfile, shutil
    n = [0, 0]

    def ok(name, cond):
        n[0] += 1; n[1] += (not cond)
        print('%-4s %s' % ('ok' if cond else 'FAIL', name))
    rep = contraction(wdir, run, points=npts > 0, max_points=npts, log=print)
    L = sorted(rep['by_level'])[-1]; Q = rep['by_level'][L]['quantities']
    ok('level %s of %s: %d children; every letter\'s child/parent <= 1 (stored = min(own, parent))' % (L, run, rep['by_level'][L]['cells']),
       all(Q['let:' + q]['child_over_parent']['max'] <= 1.0 for q in LET if Q['let:' + q]['child_over_parent']['n']))
    P, V = read_level(run, int(L))
    q2 = 'let:L2'
    ok('child/parent recomputed by hand for L2 (median %.6g)' % Q[q2]['child_over_parent']['q50'],
       abs(np.median(V[q2] / read_level(run, int(P['plev'][0]))[1][q2][P['parent'].astype(int)]) - Q[q2]['child_over_parent']['q50']) < 1e-15)
    pp = rep.get('point_path', {}).get(L, {'refused': 'not asked (--max-points 0)'})
    if npts == 0:
        print('     point column not asked (--max-points 0)')
    elif 'refused' in pp:
        ok('point path ran (%s)' % pp['refused'], False)
    else:
        ok('the point values at the children\'s centres lie at or below the children\'s stored upper ends (child/point >= 1)',
           all(Q['let:' + q]['child_over_point']['min'] >= 1.0 for q in LET if Q['let:' + q]['child_over_point']['n']))
    d = tempfile.mkdtemp(prefix='contract_', dir=os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/test')
    try:
        r2 = os.path.join(d, 'run'); shutil.copytree(run, r2, ignore=shutil.ignore_patterns('claims', 'workers', 'pack'))
        fn = sorted(glob.glob(os.path.join(r2, 'store', 'L%02d' % int(L), 'c*.npz')))[0]
        fn = [f for f in sorted(glob.glob(os.path.join(r2, 'store', 'L%02d' % int(L), 'c?????.npz')))][0]
        b = bytearray(open(fn, 'rb').read()); b[-10] ^= 1; open(fn, 'wb').write(bytes(b))
        try:
            contraction(wdir, r2, points=False, log=lambda s: None); ok('a damaged chunk is refused', False)
        except RuntimeError as e:
            ok('a damaged chunk is refused [%s]' % str(e)[-40:], True)
        shutil.rmtree(r2); shutil.copytree(run, r2, ignore=shutil.ignore_patterns('claims', 'workers', 'pack'))
        c = json.load(open(os.path.join(r2, 'config.json'))); k = sorted(x for x in c['engine'] if x != 'wpd.py')[0]
        c['engine'][k] = '0' * 32; open(os.path.join(r2, 'config.json'), 'w').write(json.dumps(c))
        rr = contraction(wdir, r2, points=True, max_points=2, log=lambda s: None)
        ok('an engine record that differs refuses the point column, the stored ratios still reported',
           'refused' in rr['point_path'][L] and 'child_over_point' not in rr['by_level'][L]['quantities']['let:L1'])
        for f in glob.glob(os.path.join(r2, 'levels', 'L0[1-9].npz*')):
            os.remove(f)
        try:
            contraction(wdir, r2, points=False, log=lambda s: None); ok('a run without level 1 is refused', False)
        except RuntimeError as e:
            ok('a run without level 1 is refused [%s]' % str(e)[-30:], True)
    finally:
        shutil.rmtree(d)
    show(rep)
    print('%d checks, %d failed' % (n[0], n[1]))
    return 1 if n[1] else 0


def main(argv):
    if len(argv) >= 4 and argv[1] == 'selftest':
        return selftest(argv[2], argv[3], int(argv[argv.index('--max-points') + 1]) if '--max-points' in argv else 1)
    if len(argv) < 3:
        print(__doc__); return 2
    lev = int(argv[argv.index('--level') + 1]) if '--level' in argv else None
    mp = int(argv[argv.index('--max-points') + 1]) if '--max-points' in argv else 64
    rep = contraction(argv[1], argv[2], lev, '--no-points' not in argv, mp)
    show(rep)
    if '--json' in argv:
        json.dump(rep, open(argv[argv.index('--json') + 1], 'w'), indent=1, default=float)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
