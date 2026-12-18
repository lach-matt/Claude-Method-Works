"""refine-named (WP-PROV2): refine NAMED leaves of a finished wpd.py store by one level, through wpd.py's own
write_level, bisect and flags, without changing wpd.py (its md5 042da6c7 is pinned by WP-L4's install and by the
provider's ACCEPT['l4_wpd']).  A separate program: it imports the run's wpd.py by path and never writes to it.

  refine_named.py WPD_DIR RUN (--leaf LEV,IDX ... | --from-plan PLAN.npz) [--live] [--dry-run]
  refine_named.py WPD_DIR RUN --undo LEV          (only before any chunk of LEV is written)
  refine_named.py --selftest WPD_DIR SCRATCHDIR    (a mock prov store made by WPD_DIR/wpd.py; deletes only what it makes)

Rules (WP-PROV section 7.5 as R-WP-PROV corrected them):
  R1  only leaves: a named cell with children in any level is refused, and so is one named twice or out of range;
  R2  the children are wpd.bisect's; a child is kept when wpd.flags says it may meet D^kappa of some case of the run;
  R3  the new level is max(levels present) + 1; plev = the parent's level, parent = its index, pq = the parent's stored
      letters, read from its complete chunk (+inf allowed: a failed parent leaves the child's own letters);
  R4  wpd.write_level writes the plan (its chunking, its flags, atomic, with .sha256);
  R5  not done here: after wpd's own workers write the new chunks (and WP-L4's L4 records), every registered addq runs
      on them with the accepted module; the program prints the lines;
  R6  DONE.json is set aside under a new name (DONE.json.named_Lnn_<time>) and never restored, because while it is
      present `next` answers DONE and the workers stop, and wpd's REFINE of the new level writes a new DONE.json that
      restoring the old one would overwrite.
Refusals (nothing written): wpd.py not the run's recorded one (config engine, a wpl4 entry) or WP-GF's 15288c29; no
DONE.json; any claim held; a level plan or chunk missing or failing its checksum; any registered extra or L4 record
missing on a written chunk; a level file beyond the last; a plan (--from-plan) that is not what wpd writes for its
parents; the production background without --live; a cell not a leaf.  Every action appends a JSON line to
RUN/refine_named.log.
"""
import os, sys, json, time, glob, hashlib, argparse, shutil, importlib.util, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN_WPD = {'15288c29076a7b9c0b2d9ab6a8e4c9fb': 'wpd.py v1 with the WP-GF hooks (installed by switch, no config record)',
             '042da6c7cdcf7400e995ce37e05b01c0': 'wpd.py with the WP-L4 patch and the WP-GF hooks'}
PROD_BACKGROUNDS = {'prod:51bac7e8da23544268f2415448d5a0ff34828dcd1bb3bb6f467b96a3b2d235d3': 'p1A, production (1, D_A)'}


class Refused(Exception):
    pass


def md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def sha256f(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def complete(fn):
    s = fn + '.sha256'
    if not (os.path.exists(fn) and os.path.exists(s)):
        return False
    w = open(s).read().split()
    return bool(w) and w[0] == sha256f(fn)


def load_wpd(wdir, cfg):
    fn = os.path.join(os.path.abspath(wdir), 'wpd.py')
    m = md5f(fn)
    ok = {cfg.get('engine', {}).get('wpd.py'): 'the run\'s config engine record'}
    for e in cfg.get('wpl4', []):
        ok[e.get('wpd_md5')] = 'the run\'s wpl4 record of %s' % e.get('time')
    ok.update({k: v for k, v in KNOWN_WPD.items() if k not in ok})
    if m not in ok:
        raise Refused('wpd.py %s has md5 %s: neither the run\'s recorded wpd.py nor one of %s' % (fn, m, sorted(KNOWN_WPD)))
    argv = sys.argv
    spec = importlib.util.spec_from_file_location('wpd_for_refine_named', fn)
    W = importlib.util.module_from_spec(spec)
    sys.argv = [fn]
    try:
        spec.loader.exec_module(W)
    finally:
        sys.argv = argv
    if md5f(fn) != m:
        raise Refused('wpd.py changed while it was imported')
    return W, m, ok[m]


def held_claims(run):
    """a claim is a directory wpd's claim() made under RUN/claims and wrote 'pid' into (a worker adds 'worker'); the
    grouping directories (claims/L00, claims/gphi, ...) hold only directories"""
    top = os.path.join(run, 'claims')
    return sorted(os.path.relpath(d, run) for d, sub, files in os.walk(top) if files)


def check_store(W, run, cfg):
    """every level plan and every chunk complete; every registered extra and (if enabled) L4 record present on every
    written chunk; returns (levels, plans, marks, stored values per level)"""
    levs = W.levels_present(run)
    if not levs:
        raise Refused('no level plan')
    if levs != list(range(len(levs))):
        raise Refused('levels %s are not 0..n' % levs)
    extra = sorted(glob.glob(os.path.join(run, 'levels', 'L??.npz')))
    for l in levs:
        if not complete(os.path.join(run, 'levels', W.lname(l) + '.npz')):
            raise Refused('level plan %s fails its checksum' % W.lname(l))
    plans, marks = W.refined_marks(run, levs)
    vals = {}
    names = sorted(cfg.get('extras', {}))
    for l in levs:
        try:
            P, v = W.read_level_store(run, l)
        except (RuntimeError, AssertionError) as ex:
            raise Refused('level %d: %s' % (l, ex))
        vals[l] = v
        for c in range(int(P['nchunk'])):
            base = os.path.join(run, 'store', W.lname(l), 'c%05d' % c)
            for nm in names:
                if not complete(base + '.%s.npz' % nm):
                    raise Refused('extra %s missing on %s/c%05d: run the post-passes of the earlier pass first (R5)' % (
                        nm, W.lname(l), c))
            if cfg.get('l4') and not complete(base + '.l4.npz'):
                raise Refused('L4 record missing on %s/c%05d: run WP-L4\'s jobs first' % (W.lname(l), c))
    return levs, plans, marks, vals


def select(W, run, cfg, D, levs, plans, marks, vals, named):
    seen = set()
    for (l, i) in named:
        if (l, i) in seen:
            raise Refused('cell (%d, %d) named twice' % (l, i))
        seen.add((l, i))
        if l not in plans or not (0 <= i < len(plans[l]['box'])):
            raise Refused('cell (%d, %d) is not a cell of the plans' % (l, i))
        if marks[l][i]:
            raise Refused('cell (%d, %d) is not a leaf (R1)' % (l, i))
    named = sorted(named)
    hb = np.array([plans[l]['box'][i] for l, i in named])
    he = np.array([plans[l]['elem'][i] for l, i in named], np.int64)
    hp = np.array([i for l, i in named], np.int64)
    hl = np.array([l for l, i in named], np.int64)
    hq = np.array([[vals[l][q][i] for q in W.QN] for l, i in named], float)
    if np.isnan(hq).any():
        raise Refused('a named parent has an unread letter')
    kids, par = W.bisect(hb)                                                  # R2
    keep = np.zeros(len(kids), bool)
    for cs in cfg['cases']:
        keep |= W.flags(D, kids, he[par], cs)[0]
    return named, kids, par, keep, he, hp, hl, hq


def plan_arrays(W, cfg, D, lev, kids, par, keep, he, hp, hl, hq):
    """what write_level would write, computed into a scratch directory and read back (for --dry-run and --from-plan)"""
    import tempfile
    tmp = tempfile.mkdtemp(prefix='rn_', dir=os.environ.get('RN_TMP'))
    try:
        W.write_level(tmp, lev, kids[keep], he[par][keep], hp[par][keep], hq[par][keep], cfg, D, plev=hl[par][keep])
        fn = os.path.join(tmp, 'levels', W.lname(lev) + '.npz')
        return dict(np.load(fn))
    finally:
        shutil.rmtree(tmp)


def same_plan(A, B):
    if set(A) != set(B):
        return 'keys differ: %s vs %s' % (sorted(A), sorted(B))
    for k in sorted(A):
        a, b = np.asarray(A[k]), np.asarray(B[k])
        if a.shape != b.shape:
            return '%s: shape %s vs %s' % (k, a.shape, b.shape)
        if k.startswith('may_') or k.startswith('sure_'):
            continue                                       # the planner's dry run cannot compute wpd's Ball flags
        if a.dtype.kind == 'f':
            if not np.array_equal(a, b, equal_nan=True):
                return '%s differs' % k
        elif not np.array_equal(a, b):
            return '%s differs' % k
    return None


def log_rec(run, rec):
    with open(os.path.join(run, 'refine_named.log'), 'a') as f:
        f.write(json.dumps(rec) + '\n')


def r5_lines(run, cfg, lev):
    out = ['# R5, after wpd\'s own workers have written every chunk of L%02d and its REFINE has written a new DONE.json '
           '(and WP-L4\'s L4 jobs, if enabled, have run):' % lev]
    # in the order the extras were registered (config.json keeps it), not sorted: ax reads cpl and cpf2, so it comes last
    for nm, e in cfg.get('extras', {}).items():
        out.append('#   addq %s with its registered module (md5 %s), repeated to "extra %s: 0 chunks written", then its check'
                   % (nm, e.get('md5', e.get('module_md5', '?')), nm))
        if nm == 'ax':                  # R-WP-PROV2 n4: ax refuses at import without these
            out.append('#     (ax with WPAX_RUN=%s WPAX_NAME=ax WPAX_CPF=cpf2 in its environment)' % run)
    out.append('#   then the provider\'s tiling check and census (prov/storeprov.py check RUN [--expect NAME]), then precheck.py RUN and a new run digest (rundigest.py)')
    return out


def run_main(a):
    run = os.path.abspath(a.run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    bg = cfg.get('background')
    if (bg in PROD_BACKGROUNDS or '/wpdp/' in run + '/') and not a.live:
        raise Refused('%s is a production store (%s): refine-named runs there only with --live, by the run\'s owner'
                      % (run, PROD_BACKGROUNDS.get(bg, 'under wpdp')))
    W, wmd5, wwhy = load_wpd(a.wpd_dir, cfg)
    me = md5f(os.path.abspath(__file__))
    if a.undo is not None:
        return undo(W, run, int(a.undo), wmd5, me)
    if not os.path.exists(os.path.join(run, 'DONE.json')):
        raise Refused('no DONE.json: the pass is not finished (wpd\'s own REFINE has not stopped)')
    cl = held_claims(run)
    if cl:
        raise Refused('claims held (a worker may be running): %s' % cl[:5])
    levs, plans, marks, vals = check_store(W, run, cfg)
    new = max(levs) + 1                                                       # R3
    if glob.glob(os.path.join(run, 'levels', W.lname(new) + '.npz*')) or os.path.exists(os.path.join(run, 'store', W.lname(new))):
        raise Refused('level %s already has files' % W.lname(new))
    D = W.domain(cfg)
    if a.from_plan:
        pfn = os.path.abspath(a.from_plan)
        if not complete(pfn):
            raise Refused('plan %s fails its checksum' % pfn)
        PZ = dict(np.load(pfn))
        named = sorted({(int(l), int(i)) for l, i in zip(PZ['plev'], PZ['parent'])})
        if int(os.path.basename(pfn)[1:3]) != new:
            raise Refused('plan %s is for level %s, the run\'s next level is %d' % (pfn, os.path.basename(pfn)[1:3], new))
    else:
        named = [tuple(int(z) for z in s.split(',')) for s in a.leaf]
        if not named:
            raise Refused('no leaf named')
    named, kids, par, keep, he, hp, hl, hq = select(W, run, cfg, D, levs, plans, marks, vals, named)
    if not keep.any():
        raise Refused('every child of the named leaves is outside D^kappa of every case: nothing to write')
    arr = plan_arrays(W, cfg, D, new, kids, par, keep, he, hp, hl, hq)
    if a.from_plan:
        why = same_plan(arr, PZ)
        if why:
            raise Refused('the plan %s is not what wpd writes for its parents: %s' % (pfn, why))
    rep = dict(level=new, named=[list(x) for x in named], children=int(keep.sum()), dropped_outside=int((~keep).sum()),
               chunks=int(arr['nchunk']), parents_with_inf_letter=int(np.isinf(hq).any(axis=1).sum()),
               wpd=wmd5, wpd_why=wwhy, program=me)
    if a.dry_run:
        rep['dry_run'] = True
        print(json.dumps(rep, indent=1)); return 0
    # write: claim our own lock, log 'begin' (R-WP-PROV2), write the plan through wpd, then set DONE.json aside (R6),
    # then log.  A failure before DONE.json is set aside removes the plan this call wrote (DONE.json still stands, so
    # nothing else can have used it); a kill there leaves the 'begin' record, which --undo resolves.
    lock = os.path.join(run, 'claims', 'refine_named')
    os.makedirs(os.path.dirname(lock), exist_ok=True)
    os.mkdir(lock)
    fn = os.path.join(run, 'levels', W.lname(new) + '.npz')
    aside = None
    try:
        log_rec(run, dict(action='begin', level=new, time=time.strftime('%FT%TZ', time.gmtime()), wpd=wmd5, program=me))
        n, nc = W.write_level(run, new, kids[keep], he[par][keep], hp[par][keep], hq[par][keep], cfg, D, plev=hl[par][keep])
        tf = os.environ.get('RN_TEST_FAIL') if os.environ.get('RN_TMP') and run.startswith(os.environ['RN_TMP'] + '/') else None
        if tf == 'kill':                                                     # selftest P11 only: a kill here
            os._exit(9)
        if tf == 'raise':                                                    # selftest P11 only: a failure here
            raise Refused('test: a failure between write_level and setting DONE.json aside')
        if not complete(fn) or same_plan(dict(np.load(fn)), arr):
            raise Refused('the plan wpd wrote differs from the one computed: %s' % fn)
        stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
        old = json.load(open(os.path.join(run, 'DONE.json')))
        aside = os.path.join(run, 'DONE.json.named_%s_%s' % (W.lname(new), stamp))
        os.replace(os.path.join(run, 'DONE.json'), aside)                    # R6: never restored
        rep.update(action='refine-named', time=time.strftime('%FT%TZ', time.gmtime()), plan_sha256=sha256f(fn),
                   done_aside=os.path.basename(aside), done_was=dict(level=old.get('level'), complete=old.get('complete'),
                                                                     hot=old.get('hot'), time=old.get('time')))
        log_rec(run, rep)
    except BaseException as ex:
        if aside is None and os.path.exists(os.path.join(run, 'DONE.json')):
            for f in (fn + '.sha256', fn):
                if os.path.exists(f):
                    os.remove(f)
            log_rec(run, dict(action='aborted', level=new, time=time.strftime('%FT%TZ', time.gmtime()), why=str(ex)[:300]))
        raise
    finally:
        os.rmdir(lock)
    print(json.dumps(rep, indent=1))
    print('\n'.join(r5_lines(run, cfg, new)))
    return 0


def undo(W, run, lev, wmd5, me):
    """before any chunk of LEV exists: remove the plan and put DONE.json back (the only undo there is)"""
    levs = W.levels_present(run)
    if not levs or lev not in (max(levs), max(levs) + 1):                  # max + 1: a plan a kill left incomplete
        raise Refused('undo: L%02d is not the last level' % lev)
    if held_claims(run):
        raise Refused('undo: claims held (a worker has taken a chunk)')
    if glob.glob(os.path.join(run, 'store', W.lname(lev), '*')):
        raise Refused('undo: L%02d already has chunks; there is no removal of a computed level' % lev)
    recs = [json.loads(x) for x in open(os.path.join(run, 'refine_named.log'))] if os.path.exists(
        os.path.join(run, 'refine_named.log')) else []
    last = [r for r in recs if r.get('action') in ('refine-named', 'undo', 'begin', 'aborted')]
    if last and last[-1].get('action') == 'begin' and last[-1].get('level') == lev:
        # R-WP-PROV2: a refine-named killed between its 'begin' and setting DONE.json aside.  DONE.json still stands, so
        # wpd's next hands out no letters job and no L4 job of LEV (no chunk of LEV exists; workers print WAIT); the
        # plan, if written, is removed, and the empty lock directory the killed call left with it.
        if not os.path.exists(os.path.join(run, 'DONE.json')):
            raise Refused('undo: a begin record for L%02d but no DONE.json: not the state a killed refine-named leaves' % lev)
        fn = os.path.join(run, 'levels', W.lname(lev) + '.npz')
        for f in (fn + '.sha256', fn):
            if os.path.exists(f):
                os.remove(f)
        lock = os.path.join(run, 'claims', 'refine_named')
        if os.path.isdir(lock) and not os.listdir(lock):
            os.rmdir(lock)
        log_rec(run, dict(action='undo', level=lev, time=time.strftime('%FT%TZ', time.gmtime()), wpd=wmd5, program=me,
                          restored='nothing to restore: DONE.json was never set aside (a killed refine-named)'))
        print('undo: L%02d removed (a killed refine-named); DONE.json stood throughout' % lev)
        return 0
    if lev != max(levs):
        raise Refused('undo: L%02d is not the last level' % lev)
    last = [r for r in last if r.get('action') in ('refine-named', 'undo')]
    if not last or last[-1].get('action') != 'refine-named' or last[-1].get('level') != lev:
        raise Refused('undo: the last refine-named record is not for L%02d' % lev)
    if os.path.exists(os.path.join(run, 'DONE.json')):
        raise Refused('undo: a DONE.json exists (wpd has written one since): nothing is restored over it')
    fn = os.path.join(run, 'levels', W.lname(lev) + '.npz')
    if sha256f(fn) != last[-1]['plan_sha256']:
        raise Refused('undo: the plan of L%02d is not the one refine-named wrote' % lev)
    aside = os.path.join(run, last[-1]['done_aside'])
    os.remove(fn + '.sha256'); os.remove(fn)
    os.replace(aside, os.path.join(run, 'DONE.json'))
    log_rec(run, dict(action='undo', level=lev, time=time.strftime('%FT%TZ', time.gmtime()), wpd=wmd5, program=me,
                      restored=os.path.basename(aside)))
    print('undo: L%02d removed, DONE.json restored from %s' % (lev, os.path.basename(aside)))
    return 0


# ------------------------------------------------------------------------------------------------- selftest
def selftest(wdir, scratch):
    """a mock prov store (wpd.py init --mode prov --mock: synthetic letters, no engine) driven by wpd's own commands"""
    wpd = os.path.join(os.path.abspath(wdir), 'wpd.py')
    me = os.path.abspath(__file__)
    base = os.path.join(os.path.abspath(scratch), 'rn_selftest_%d' % os.getpid())
    os.makedirs(base)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', RN_TMP=base)
    res = []

    def sh(*args, ok=True):
        p = subprocess.run([sys.executable] + list(args), capture_output=True, text=True, env=env)
        if ok and p.returncode != 0:
            raise AssertionError('%s failed: %s %s' % (args[:3], p.stdout[-400:], p.stderr[-400:]))
        return p

    def rn(run, *extra):
        return sh(me, wdir, run, *extra, ok=False)

    def drive(run):
        """wpd's worker loop, without the shell: next, work/refine, release the claim, until DONE"""
        for _ in range(200):
            nx = sh(wpd, 'next', run, '1').stdout.split()
            if nx[0] == 'DONE':
                return
            if nx[0] == 'WORK':
                sh(wpd, 'work', run, nx[1], nx[2]); shutil.rmtree(os.path.join(run, 'claims', 'L%02d' % int(nx[1]), 'c%05d' % int(nx[2])))
            elif nx[0] == 'REFINE':
                sh(wpd, 'refine', run, nx[1]); shutil.rmtree(os.path.join(run, 'claims', 'refine_L%02d' % int(nx[1])))
            else:
                raise AssertionError('next said %s' % nx)
        raise AssertionError('no DONE')

    def check(name, cond, detail=''):
        res.append(dict(test=name, ok=bool(cond), detail=detail))

    def refused(p, word):
        return p.returncode == 2 and 'REFUSED' in p.stdout and word in p.stdout

    try:
        run = os.path.join(base, 'm')
        sh(wpd, 'init', run, '--mode', 'prov', '--mock', '--nt', '2', '--ns', '2', '--nx', '2', '--chunk', '4', '--batch', '4',
           '--maxlev', '0')
        p = rn(run, '--leaf', '0,3')
        check('N1 no DONE.json: refused', refused(p, 'no DONE.json'), p.stdout[-200:])
        drive(run)
        cfg = json.load(open(os.path.join(run, 'config.json')))
        os.makedirs(os.path.join(run, 'claims', 'L00', 'c00001')); open(os.path.join(run, 'claims', 'L00', 'c00001', 'pid'), 'w').write('1\n')
        p = rn(run, '--leaf', '0,3')
        check('N2 a claim held: refused', refused(p, 'claims held'), p.stdout[-200:])
        shutil.rmtree(os.path.join(run, 'claims', 'L00', 'c00001'))
        p = rn(run, '--leaf', '0,8')
        check('N3 a cell outside the plans: refused', refused(p, 'not a cell'), p.stdout[-200:])
        p = rn(run, '--leaf', '0,3', '--leaf', '0,3')
        check('N4 a cell named twice: refused', refused(p, 'named twice'), p.stdout[-200:])
        # N5: a wpd.py that is not the run's (one comment byte added): refused before import
        wbad = os.path.join(base, 'wbad'); os.makedirs(wbad)
        open(os.path.join(wbad, 'wpd.py'), 'w').write(open(wpd).read() + '\n# changed\n')
        p = sh(me, wbad, run, '--leaf', '0,3', ok=False)
        check('N5 a wpd.py other than the run\'s: refused', refused(p, 'neither the run'), p.stdout[-200:])
        # N6: the production background without --live (a copy whose config names p1A's background)
        runp = os.path.join(base, 'mprod'); shutil.copytree(run, runp)
        cp = json.load(open(os.path.join(runp, 'config.json'))); cp['background'] = sorted(PROD_BACKGROUNDS)[0]
        open(os.path.join(runp, 'config.json'), 'w').write(json.dumps(cp))
        p = rn(runp, '--leaf', '0,3')
        check('N6 production background without --live: refused', refused(p, 'production store'), p.stdout[-200:])
        # N7: a damaged chunk (one byte): refused
        rund = os.path.join(base, 'mdam'); shutil.copytree(run, rund)
        fn = os.path.join(rund, 'store', 'L00', 'c00001.npz'); b = bytearray(open(fn, 'rb').read()); b[100] ^= 1
        open(fn, 'wb').write(bytes(b))
        p = rn(rund, '--leaf', '0,3')
        check('N7 a damaged chunk: refused', refused(p, 'missing or damaged'), p.stdout[-200:])
        # dry run, then the planner's plan for the same leaves compared with wpd's (--from-plan)
        p = rn(run, '--leaf', '0,1', '--leaf', '0,4', '--dry-run')
        dry = json.loads(p.stdout) if p.returncode == 0 else {}
        check('P1 dry run: 16 children of 2 leaves, nothing written', dry.get('children') == 16 and not os.path.exists(
            os.path.join(run, 'levels', 'L01.npz')), p.stdout[-300:])
        sys.path.insert(0, HERE)
        import storeprov as SP, planner as PL
        exp = dict(background=cfg['background'], param_digest=cfg.get('param_digest'), label='selftest mock')
        St = SP.Store(run, '1A', expect=exp)
        lev, arr, prep = PL.plan(St, [(0, 1), (0, 4)])
        pdir = os.path.join(base, 'plan'); os.makedirs(pdir)
        PL.write_npz(os.path.join(pdir, 'L01.npz'), **arr)
        # N8: a doctored plan (one child's box moved by one grid step): refused
        arr2 = dict(arr); bx = arr2['box'].copy(); bx[0, 0, 1] -= 2.0 ** -24; arr2['box'] = bx
        pbad = os.path.join(base, 'planbad'); os.makedirs(pbad); PL.write_npz(os.path.join(pbad, 'L01.npz'), **arr2)
        p = rn(run, '--from-plan', os.path.join(pbad, 'L01.npz'))
        check('N8 a plan that is not wpd\'s for its parents: refused', refused(p, 'not what wpd writes'), p.stdout[-200:])
        # P2: the planner's plan is accepted, and written through wpd
        p = rn(run, '--from-plan', os.path.join(pdir, 'L01.npz'))
        rec = json.loads(p.stdout[:p.stdout.rfind('}') + 1]) if p.returncode == 0 else {}
        L1 = dict(np.load(os.path.join(run, 'levels', 'L01.npz'))) if os.path.exists(os.path.join(run, 'levels', 'L01.npz')) else {}
        check('P2 the planner\'s plan written through wpd.write_level (same boxes, parents, pq, chunks)',
              p.returncode == 0 and L1 and same_plan(L1, arr) is None and complete(os.path.join(run, 'levels', 'L01.npz')),
              p.stdout[-300:] + p.stderr[-300:])
        check('P3 DONE.json set aside, not removed', not os.path.exists(os.path.join(run, 'DONE.json')) and
              os.path.exists(os.path.join(run, rec.get('done_aside', '-'))), rec.get('done_aside'))
        nx = sh(wpd, 'next', run, '1').stdout.split()
        check('P4 wpd next hands out the new level', nx[:3] == ['WORK', '1', '0'], ' '.join(nx))
        shutil.rmtree(os.path.join(run, 'claims', 'L01', 'c00000'))
        # undo before any chunk: allowed, and restores exactly
        snap = {f: sha256f(os.path.join(run, f)) for f in ('config.json',)}
        snap['DONE.json'] = sha256f(os.path.join(run, rec.get('done_aside', '-'))) if rec.get('done_aside') else None
        p = rn(run, '--undo', '1')
        check('P5 undo before any chunk: plan removed, DONE.json back byte for byte, config.json unchanged',
              p.returncode == 0 and not os.path.exists(os.path.join(run, 'levels', 'L01.npz')) and
              os.path.exists(os.path.join(run, 'DONE.json')) and snap['DONE.json'] is not None and
              all(sha256f(os.path.join(run, f)) == h for f, h in snap.items()), p.stdout[-200:])
        p = rn(run, '--from-plan', os.path.join(pdir, 'L01.npz'))
        check('P6 again after the undo', p.returncode == 0, p.stdout[-200:])
        p = rn(run, '--leaf', '0,3')
        check('N9 while the named level is unfinished (no DONE.json): refused', refused(p, 'no DONE.json'), p.stdout[-200:])
        drive(run)                                                 # wpd's workers compute L01, its REFINE writes DONE
        done = json.load(open(os.path.join(run, 'DONE.json')))
        check('P7 wpd\'s REFINE of the named level writes its own DONE.json (level 1), the old one kept aside',
              done.get('level') == 1 and len(glob.glob(os.path.join(run, 'DONE.json.named_L01_*'))) == 1, str(done)[:200])
        p = rn(run, '--undo', '1')
        check('N10 undo after chunks are written: refused', refused(p, 'undo'), p.stdout[-200:])
        p = rn(run, '--leaf', '0,4')
        check('N11 a refined cell named again: refused (R1)', refused(p, 'not a leaf'), p.stdout[-200:])
        St2 = SP.Store(run, '1A', expect=exp)
        check('P8 the provider\'s tiling check accepts the refined store', St2.n_leaves == 8 - 2 + 16, 'leaves %d' % St2.n_leaves)
        # P11 (R-WP-PROV2): a failure, and a kill, between wpd.write_level and setting DONE.json aside, on a copy
        runk = os.path.join(base, 'mkill'); shutil.copytree(run, runk)
        cidk = int(np.load(os.path.join(runk, 'store', 'L01', 'c00000.npz'))['id'][0])
        dsha = sha256f(os.path.join(runk, 'DONE.json'))
        envk = dict(env, RN_TEST_FAIL='raise')
        p = subprocess.run([sys.executable, me, wdir, runk, '--leaf', '1,%d' % cidk], capture_output=True, text=True, env=envk)
        lg = [json.loads(x) for x in open(os.path.join(runk, 'refine_named.log'))]
        check('P11a a failure after write_level: refused, the plan removed, DONE.json untouched, an aborted record',
              refused(p, 'test: a failure') and not glob.glob(os.path.join(runk, 'levels', 'L02.npz*')) and
              sha256f(os.path.join(runk, 'DONE.json')) == dsha and lg[-1].get('action') == 'aborted', p.stdout[-200:])
        envk = dict(env, RN_TEST_FAIL='kill')
        p = subprocess.run([sys.executable, me, wdir, runk, '--leaf', '1,%d' % cidk], capture_output=True, text=True, env=envk)
        nx = sh(wpd, 'next', runk, '1').stdout.split()
        check('P11b a kill after write_level: the plan stands beside DONE.json, wpd next hands out nothing (WAIT or DONE)',
              p.returncode == 9 and complete(os.path.join(runk, 'levels', 'L02.npz')) and nx[:1] in (['WAIT'], ['DONE']),
              'rc %d next %s' % (p.returncode, ' '.join(nx)))
        p = rn(runk, '--leaf', '1,%d' % cidk)
        check('P11c after the kill a new refine-named is refused', p.returncode != 0, p.stdout[-200:])
        p = rn(runk, '--undo', '2')
        check('P11d --undo after the kill: plan and lock removed, DONE.json untouched; then refine-named runs again',
              p.returncode == 0 and not glob.glob(os.path.join(runk, 'levels', 'L02.npz*')) and
              not os.path.exists(os.path.join(runk, 'claims', 'refine_named')) and
              sha256f(os.path.join(runk, 'DONE.json')) == dsha and rn(runk, '--leaf', '1,%d' % cidk).returncode == 0,
              p.stdout[-200:])
        # P9: a parent whose stored letter is +inf (n3): accepted; the child's pq carries +inf
        L1z = os.path.join(run, 'store', 'L01', 'c00000.npz')
        Z = dict(np.load(L1z)); Z['L2'] = Z['L2'].copy(); Z['L2'][0] = np.inf
        PL.write_npz(L1z, **Z)                                    # a test fixture: the chunk rewritten with its .sha256
        cid = int(Z['id'][0])
        p = rn(run, '--leaf', '1,%d' % cid)
        L2 = dict(np.load(os.path.join(run, 'levels', 'L02.npz'))) if os.path.exists(os.path.join(run, 'levels', 'L02.npz')) else {}
        check('P9 a parent with a +inf stored letter: accepted, children carry pq L2 = +inf',
              p.returncode == 0 and L2 and bool(np.all(np.isinf(L2['pq'][:, 1]))), p.stdout[-300:])
        # P10: R5's lines keep the order the extras were registered in (ax reads cpl and cpf2); sorted order is refused
        cfg10 = dict(extras={'cpl': {'md5': 'a'}, 'cpf2': {'md5': 'b'}, 'ax': {'md5': 'c'}})
        ln = [l.split()[2] for l in r5_lines(run, cfg10, 1) if l.startswith('#   addq')]
        check('P10 R5 lists the addq passes in registration order (cpl, cpf2, ax), not sorted (ax, cpf2, cpl)',
              ln == ['cpl', 'cpf2', 'ax'] and ln != sorted(ln), ' '.join(ln))
    finally:
        shutil.rmtree(base)
    allok = all(r['ok'] for r in res)
    print(json.dumps(dict(tests=res, n=len(res), failed=sum(not r['ok'] for r in res), all_pass=allok), indent=1))
    return 0 if allok else 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        sys.exit(selftest(sys.argv[2], sys.argv[3]))
    ap = argparse.ArgumentParser()
    ap.add_argument('wpd_dir'); ap.add_argument('run')
    ap.add_argument('--leaf', action='append', default=[]); ap.add_argument('--from-plan', default='')
    ap.add_argument('--live', action='store_true'); ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--undo', default=None)
    a = ap.parse_args()
    try:
        sys.exit(run_main(a))
    except Refused as ex:
        print('REFUSED: %s' % ex)
        sys.exit(2)


if __name__ == '__main__':
    main()
