"""WP-GF: complete a G^Phi element of a jets-pass run (wpd.py v1, production background) with the exact-zero-weight
blend of gffix.py, from the element's own checkpoint, and write store/gphi/el_I_J.npz in cmd_gphi's format.

What it runs is prodbg.gphi_element_prod UNCHANGED (same cover, batch size, mu = 1, |J| <= 3, K, nb, method), over the
engine tree beside this directory (../code, a verbatim copy of the run's engine: its md5s are checked against the run's
config.json before anything is computed), with two things changed in this process only:
  1. ProdBackground.cell_jets is gffix.cell_jets_gf: a neighbour whose blending weight is identically zero on a cell
     is left out of that cell's blend (see gffix.py for the proof that the enclosed function is unchanged);
  2. phic.gphi_cells is wrapped: a batch that the engine refuses (AssertionError) or bounds by a non-finite number is
     halved, down to single cells; a single cell that still fails is split into 8 sub-cells (bisection in t, sigma, x
     at the float midpoint; the 8 closed sub-boxes cover the cell exactly), recursively to --depth, and the cell's
     bound is the largest over its sub-cells.  A cell that fails at every depth is a refusal: nothing is written.
The checkpoint is a separate file (default RUN/gphi/el_I_J.gf.json); the original checkpoint RUN/gphi/el_I_J.json is
only read.  Batches of the original checkpoint none of whose cells carries a residue weight (gffix.residue_cells) are
copied into the new checkpoint unchanged ('seeded'): on such cells the fixed blend executes exactly the original's
operations, so a recomputation would reproduce them bit for bit (proved by the code path; tested by selftest_gf.py).
Every other batch is computed with the fix.

  gphi_gf.py status   RUN I J [--ckpt P]
  gphi_gf.py complete RUN I J [--ckpt P] [--seed residue-free|keep|none] [--redo B,B] [--depth D]
  gphi_gf.py batches  RUN I J B [B ..] --ckpt P      (tests: those batch numbers only; nothing is written under RUN)
  gphi_gf.py seed     RUN I J --seed keep|residue-free [--redo B,B]   (only writes the WP-GF checkpoint from the original's
                     batches, once, never over one; the computing is then done by `complete` or by a worker's `wpd.py gphi`)
"""
import sys, os, json, time, hashlib, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.dirname(HERE)
for _p in (TREE, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
_m = sys.modules.get('__main__')
if _m is not None and hasattr(_m, 'engine_md5s') and hasattr(_m, 'Prod') and hasattr(_m, 'atomic_savez'):
    W = _m                           # imported by a wpd.py job (cmd_gphi, cmd_cf): that wpd.py and its tree
else:
    import wpd as W                  # run as a program: the wpd.py of the tree above (puts TREE/code, TREE/code/eng on sys.path)
import numpy as np
import gffix as GF

VERSION_GF = 1


def md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def check_engine(cfg):
    """the engine this process imports must be the one config.json names (wpd.py excepted, as cmd_work does)"""
    now = W.engine_md5s()
    diff = sorted(k for k in set(now) | set(cfg['engine']) if k != 'wpd.py' and now.get(k) != cfg['engine'].get(k))
    if diff:
        raise SystemExit('engine files differ from config.json: %s' % ', '.join(diff))
    import prodbg, phic, tmk
    for m in (prodbg, phic, tmk):
        if not os.path.abspath(m.__file__).startswith(W.CODE + os.sep):
            raise SystemExit('%s imported from %s, not from %s' % (m.__name__, m.__file__, W.CODE))
    return now


# ----------------------------------------------------------------------------------------------- the robust wrapper
def _up(x):
    x = np.asarray(x, float)
    return np.where(np.isnan(x), np.inf, x)


def _finite(out, kmax):
    return all(np.isfinite(_up(out[k]['GJ'])).all() and np.isfinite(_up(out[k]['Gw'])).all()
               and np.isfinite(_up(out[k]['Gmax'])).all() for k in range(kmax + 1))


def split8(cell):
    """the 8 sub-boxes of a cell (3, 2), bisected in every direction at the float midpoint m (lo <= m <= hi, so the
    closed sub-boxes [lo, m] and [m, hi] cover [lo, hi] exactly, whatever the rounding of m)"""
    cell = np.asarray(cell, float)
    halves = []
    for a in range(3):
        lo, hi = float(cell[a, 0]), float(cell[a, 1])
        m = 0.5 * (lo + hi)
        assert lo <= m <= hi, (lo, m, hi)
        halves.append([(lo, m), (m, hi)])
    return np.array([[halves[0][p], halves[1][q], halves[2][r]] for p in range(2) for q in range(2) for r in range(2)], float)


def merge_max(outs, kmax):
    """one cell's bounds from its sub-cells' (each a gphi_cells output over one or more cells): the largest, per word"""
    res = {}
    for k in range(kmax + 1):
        GJ = np.max(np.concatenate([_up(o[k]['GJ']) for o in outs], axis=1), axis=1)[:, None]
        Gw = np.array([max(float(_up(o[k]['Gw']).max()) for o in outs)])
        Gmax = np.array([max(float(_up(o[k]['Gmax']).max()) for o in outs)])
        res[k] = dict(GJ=GJ, Gmax=Gmax, Garg=np.array([int(GJ[:, 0].argmax())]), Gw=Gw)
    return res


def concat(outs, kmax):
    res = {}
    for k in range(kmax + 1):
        res[k] = {f: np.concatenate([np.asarray(o[k][f]) for o in outs], axis=-1) for f in ('GJ', 'Gmax', 'Garg', 'Gw')}
    return res


class Robust:
    """phic.gphi_cells with halving and sub-cell splitting; records how each cell's bound was obtained"""
    def __init__(self, orig, depth, prov_path=None, index=None):
        self.orig, self.depth, self.prov_path, self.index = orig, depth, prov_path, index or {}
        self.prov = json.load(open(prov_path)) if prov_path and os.path.exists(prov_path) else {}
        self.refused = []

    def _key(self, cell):
        return self.index.get(np.ascontiguousarray(cell, float).tobytes())

    def _note(self, cell, how):
        k = self._key(cell)
        self.prov[str(k) if k is not None else repr(np.asarray(cell).tolist())] = how

    def _one(self, bg, cells, a, kw):
        try:
            out, tm = self.orig(bg, cells, *a, **kw)
            if _finite(out, a[3]):
                return out, None
            return None, 'non-finite bound'
        except AssertionError as ex:
            return None, str(ex)

    def run(self, bg, cells, a, kw, depth, top=True):
        kmax = a[3]
        out, why = self._one(bg, cells, a, kw)
        if out is not None:
            if depth == self.depth:                       # not inside a split: the cells themselves are bounded
                for c in cells:
                    self._note(c, 'whole' if top else 'halved')
            return out
        if len(cells) > 1:
            h = len(cells) // 2
            return concat([self.run(bg, cells[:h], a, kw, depth, False), self.run(bg, cells[h:], a, kw, depth, False)], kmax)
        if depth <= 0:
            self.refused.append((np.asarray(cells[0]).tolist(), why))
            raise GF.Refused('cell %s: %s at the deepest split' % (np.asarray(cells[0]).tolist(), why))
        subs = split8(cells[0])
        outs = [self.run(bg, subs[q:q + 1], a, kw, depth - 1, False) for q in range(8)]
        if depth == self.depth:
            self._note(cells[0], 'split, %d levels allowed' % self.depth)
        return merge_max(outs, kmax)

    def __call__(self, bg, cells, *a, **kw):
        out = self.run(bg, np.asarray(cells, float), a, kw, self.depth, True)
        if self.prov_path:
            tmp = self.prov_path + '.tmp'
            json.dump(self.prov, open(tmp, 'w')); os.replace(tmp, self.prov_path)
        return out, {}


# ----------------------------------------------------------------------------------------------- the element
def setup(run, i, j):
    cfg = W.cfg_load(run)
    if cfg.get('mode') != 'prod':
        raise SystemExit('not a production run')
    eng = check_engine(cfg)
    D = W.Prod(cfg); case = D.load(); PB = D.PB
    if D.digest() != cfg['background']:
        raise SystemExit("background digest differs from the run's")
    if md5f(PB.__file__) != GF.PRODBG_MD5:
        raise SystemExit('prodbg.py is not the one gffix.py was written against')
    bg = case.bg(i, j)
    grid = tuple(cfg['gphi_grid']) if cfg.get('gphi_grid') else PB.elem_grid(bg, chart=cfg.get('gphi_chart', 'global'))
    cells = PB.elem_cells(bg, *grid)
    bt = cfg.get('gphi_batch', 8)
    sides = PB.PH.side_of(cells)
    batches = [ids[b0:b0 + bt] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), bt)]
    return cfg, D, case, PB, bg, grid, cells, bt, batches


def residue_batches(bg, cells, batches):
    r = np.zeros(len(cells), int)
    for p in range(0, len(cells), 216):
        r[p:p + 216] = GF.residue_cells(bg, cells[p:p + 216])[0]
    return [bool((r[np.asarray(b)] > 0).any()) for b in batches], r


def seed(orig_ckpt, ckpt, res_b, batches, mode='residue-free', redo=()):
    """copy batches of the original checkpoint into a new checkpoint (once; never over one).  mode 'residue-free': the
    batches with no residue cell (the fixed engine would reproduce them bit for bit); mode 'keep': every finished batch
    except those in redo (valid enclosures of the original engine, residue radius included)"""
    if os.path.exists(ckpt):
        return json.load(open(ckpt)).get('gf', {}).get('seeded', [])
    st = json.load(open(orig_ckpt))
    new = {k: v for k, v in st.items() if k != 'done'}
    new['done'] = {}
    seeded, superseded = [], {}
    for b, rec in st['done'].items():
        nb = int(b)
        assert rec['cells'] == [int(c) for c in batches[nb]], 'batch %s names other cells' % b
        if (mode == 'residue-free' and not res_b[nb]) or (mode == 'keep' and nb not in redo):
            new['done'][b] = rec; seeded.append(nb)
        else:
            superseded[b] = max(max(float(np.max(_up(rec[str(k)]['GJ']))) for k in range(4)), 0.0)
    new['gf'] = dict(version=VERSION_GF, seed_mode=mode, redo=sorted(int(b) for b in redo), seeded=sorted(seeded),
                     seeded_with_residue=sorted(b for b in seeded if res_b[b]), superseded_orig_Gmax=superseded,
                     orig_ckpt=os.path.abspath(orig_ckpt), orig_ckpt_md5=md5f(orig_ckpt))
    json.dump(new, open(ckpt + '.tmp', 'w')); os.replace(ckpt + '.tmp', ckpt)
    return sorted(seeded)


def writable(r, i, j):
    """the element is written only if every cell of the cover has a finite bound (gphi_element_prod's own count)"""
    if not r['complete']:
        raise SystemExit('element (%d,%d): not complete (%d of %d cells): nothing written' % (i, j, r['ncells_done'], r['ncells']))
    if not (r['finite'] and np.isfinite(r['Grho'])):
        raise SystemExit('element (%d,%d): a non-finite bound: nothing written' % (i, j))
    return True


def lock(path):
    """one writer per checkpoint: O_EXCL lock file holding the pid; a lock whose process is gone is taken over"""
    for _ in range(2):
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, ('%d %s\n' % (os.getpid(), time.strftime('%FT%TZ', time.gmtime()))).encode()); os.close(fd)
            return
        except FileExistsError:
            try:
                pid = int(open(path).read().split()[0])
                try:
                    os.kill(pid, 0)
                except PermissionError:
                    pass                                   # it exists
                raise SystemExit('%s is held by the live process %d: not run' % (path, pid))
            except (ValueError, IndexError, ProcessLookupError, FileNotFoundError):
                try:
                    os.remove(path)
                except FileNotFoundError:
                    pass
    raise SystemExit('could not take %s' % path)


def run_element(run, i, j, ckpt=None, seed_mode='residue-free', depth=2, only=None, write=True, log=sys.stdout, redo=()):
    ckpt = ckpt or os.path.join(run, 'gphi', 'el_%d_%d.gf.json' % (i, j))
    os.makedirs(os.path.dirname(os.path.abspath(ckpt)), exist_ok=True)
    lock(ckpt + '.lock')
    try:
        return _run_element(run, i, j, ckpt, seed_mode, depth, only, write, log, redo)
    finally:
        os.remove(ckpt + '.lock')


def _run_element(run, i, j, ckpt, seed_mode, depth, only, write, log, redo=()):
    cfg, D, case, PB, bg, grid, cells, bt, batches = setup(run, i, j)
    prov_path = ckpt[:-5] + '.prov.json' if ckpt.endswith('.json') else ckpt + '.prov.json'
    orig_ckpt = os.path.join(run, 'gphi', 'el_%d_%d.json' % (i, j))
    res_b, rcell = residue_batches(bg, cells, batches)
    seeded = []
    if seed_mode in ('residue-free', 'keep') and os.path.exists(orig_ckpt):
        seeded = seed(orig_ckpt, ckpt, res_b, batches, seed_mode, redo)
    print('element (%d,%d): %d cells, %d batches, %d with a residue weight; seeded from %s: %s' % (
        i, j, len(cells), len(batches), sum(res_b), orig_ckpt, seeded), file=log, flush=True)
    index = {np.ascontiguousarray(c, float).tobytes(): n for n, c in enumerate(cells)}
    GF.install('all')
    R = Robust(PB.PH.gphi_cells, depth, prov_path, index)
    PB.PH.gphi_cells = R
    c0 = time.process_time()
    try:
        if only is not None:                            # tests: those batches only, into a scratch checkpoint
            return gphi_some(PB, case, i, j, cells, bt, ckpt, only, log), R
        r = PB.gphi_element_prod(case, i, j, 1.0, 3, grid=grid, batch=bt, log=log, ckpt=ckpt)
    finally:
        GF.install('off')
    writable(r, i, j)
    st = json.load(open(ckpt))
    prov = json.load(open(prov_path)) if os.path.exists(prov_path) else {}
    howc = {}
    for v in prov.values():
        howc[v] = howc.get(v, 0) + 1
    out = os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % (i, j))
    if not write:
        return r, R
    if W.complete(out):
        print('gphi element (%d,%d) already complete: nothing written' % (i, j), file=log); return r, R
    arr = dict(grid=np.array(grid), Grho=np.array(r['Grho']), finite=np.array(r['finite']), ncells=np.array(r['ncells']))
    for k in range(4):
        arr['GJ_%d' % k] = np.asarray(r[k]['GJ'], float); arr['Gw_%d' % k] = np.array(r[k]['Gw'])
    meta = dict(version=W.VERSION, kind='gphi', element=[i, j], mu=1.0, kmax=3, background=cfg['background'],
                engine=cfg['engine'], cpu_s_total=r['cpu'], cpu_s_session=time.process_time() - c0, vmhwm_mb=W.vmhwm(),
                grho_up6=PB.up6(r['Grho']), written=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                gf=dict(version=VERSION_GF, fix='exact-zero partition weights (gffix.cell_jets_gf) + halving/splitting',
                        gffix_md5=md5f(GF.__file__), driver_md5=md5f(os.path.abspath(__file__)), prodbg_md5=GF.PRODBG_MD5,
                        depth=depth, ckpt=os.path.abspath(ckpt), ckpt_md5=md5f(ckpt), seed_mode=st.get('gf', {}).get('seed_mode'),
                        seeded_batches=st.get('gf', {}).get('seeded', []),
                        seeded_with_residue=st.get('gf', {}).get('seeded_with_residue', []),
                        superseded_orig_Gmax=st.get('gf', {}).get('superseded_orig_Gmax', {}), residue_cells=int((rcell > 0).sum()),
                        provenance=howc))
    arr['meta'] = np.array(json.dumps(meta))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W.atomic_savez(out, **arr)
    line = '%s gphi/el_%d_%d cells %d cpu %.1f s G^rho <= %s VmHWM %d MB sha %s [WP-GF fix, gffix %s]' % (
        meta['written'], i, j, r['ncells'], r['cpu'], meta['grho_up6'], meta['vmhwm_mb'],
        open(out + '.sha256').read().split()[0][:16], meta['gf']['gffix_md5'][:8])
    with open(os.path.join(run, 'chunks.log'), 'a') as f:
        f.write(line + '\n')
    print(line, file=log)
    return r, R


def gphi_some(PB, case, i, j, cells, bt, ckpt, only, log):
    """the batches `only` of the element, each through the same call gphi_element_prod makes, results kept in ckpt
    (a scratch file: tests).  Returns {batch: rec} in gphi_element_prod's record format."""
    bg = case.bg(i, j)
    sides = PB.PH.side_of(cells)
    batches = [ids[b0:b0 + bt] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), bt)]
    st = json.load(open(ckpt)) if os.path.exists(ckpt) else dict(done={})
    for nbat in only:
        sel = batches[nbat]
        tb = time.process_time()
        out, tm = PB.PH.gphi_cells(bg, cells[sel], bg.h_down, bg.hv_down, 1.0, 3, 0, K=3, method='tm', nb=4)
        rec = {str(k): dict(GJ=out[k]['GJ'].max(axis=1).tolist(), Gw=float(out[k]['Gw'].max()),
                            Gmax_cells=out[k]['Gmax'].tolist()) for k in out}
        rec['cells'] = [int(c) for c in sel]; rec['cpu'] = time.process_time() - tb
        st['done'][str(nbat)] = rec
        json.dump(st, open(ckpt + '.tmp', 'w')); os.replace(ckpt + '.tmp', ckpt)
        print('  element (%d,%d): batch %d (%d cells) %.1f CPU-s, max G %.6g' % (i, j, nbat, len(sel), rec['cpu'],
              max(max(rec[str(k)]['Gmax_cells']) for k in range(4))), file=log, flush=True)
    return st['done']


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('cmd', choices=['status', 'complete', 'batches', 'seed'])
    p.add_argument('run'); p.add_argument('i', type=int); p.add_argument('j', type=int)
    p.add_argument('b', type=int, nargs='*')
    p.add_argument('--ckpt'); p.add_argument('--seed', default='residue-free', choices=['residue-free', 'keep', 'none'])
    p.add_argument('--redo', default='', help="with --seed keep: original batches recomputed with the fix (e.g. 7 or 53,62)")
    p.add_argument('--depth', type=int, default=2)
    p.add_argument('--fix', default='all', choices=['all', 'off'], help='batches only: off runs the original blend (controls)')
    a = p.parse_args()
    run = os.path.abspath(a.run)
    if a.cmd == 'status':
        cfg, D, case, PB, bg, grid, cells, bt, batches = setup(run, a.i, a.j)
        res_b, rcell = residue_batches(bg, cells, batches)
        ck = a.ckpt or os.path.join(run, 'gphi', 'el_%d_%d.gf.json' % (a.i, a.j))
        oc = os.path.join(run, 'gphi', 'el_%d_%d.json' % (a.i, a.j))
        for name, f in (('original', oc), ('WP-GF', ck)):
            if os.path.exists(f):
                st = json.load(open(f))
                cov = set(c for r in st['done'].values() for c in r['cells'])
                mx = max([max(max(r[str(k)]['Gmax_cells']) for k in range(4)) for r in st['done'].values() if '0' in r] or [float('nan')])
                print('%s checkpoint %s: %d batches, %d of %d cells, max G %.6g, CPU-s %.0f' % (
                    name, f, len(st['done']), len(cov), len(cells), mx, sum(r['cpu'] for r in st['done'].values())))
            else:
                print('%s checkpoint %s: none' % (name, f))
        print('batches with a residue weight: %d of %d; engine md5s match config.json; store record complete: %s' % (
            sum(res_b), len(batches), W.complete(os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % (a.i, a.j)))))
        return
    if a.cmd == 'seed':
        redo = [int(q) for q in a.redo.split(',') if q.strip()]
        if a.seed == 'keep' and not redo:
            raise SystemExit('--seed keep needs --redo: the batches whose original bounds are not to be kept')
        if a.seed == 'none':
            raise SystemExit('seed needs --seed keep or residue-free')
        cfg, D, case, PB, bg, grid, cells, bt, batches = setup(run, a.i, a.j)
        ck = a.ckpt or os.path.join(run, 'gphi', 'el_%d_%d.gf.json' % (a.i, a.j))
        oc = os.path.join(run, 'gphi', 'el_%d_%d.json' % (a.i, a.j))
        if os.path.exists(ck):
            raise SystemExit('%s exists: seeding happens once' % ck)
        if not os.path.exists(oc):
            raise SystemExit('no original checkpoint %s' % oc)
        lock(ck + '.lock')
        try:
            res_b, rcell = residue_batches(bg, cells, batches)
            seeded = seed(oc, ck, res_b, batches, a.seed, redo)
        finally:
            os.remove(ck + '.lock')
        st = json.load(open(ck))['gf']
        print('element (%d,%d): %s written, mode %s; seeded %s (with a residue weight: %s); left for the fix: %s' % (
            a.i, a.j, ck, a.seed, seeded, st['seeded_with_residue'], sorted(int(b) for b in st['superseded_orig_Gmax'])))
        return
    W.watchdog(W.MEMLIM, 'gphi_gf (%d,%d)' % (a.i, a.j))
    if a.cmd == 'complete':
        redo = [int(q) for q in a.redo.split(',') if q.strip()]
        if a.seed == 'keep' and not redo:
            raise SystemExit('--seed keep needs --redo: the batches whose original bounds are not to be kept')
        run_element(run, a.i, a.j, ckpt=a.ckpt, seed_mode=a.seed, depth=a.depth, redo=redo)
        return
    if not a.ckpt:
        raise SystemExit('batches needs --ckpt (a scratch file)')
    if os.path.abspath(a.ckpt).startswith(run + os.sep):
        raise SystemExit('batches writes nothing under the run')
    cfg, D, case, PB, bg, grid, cells, bt, batches = setup(run, a.i, a.j)
    index = {np.ascontiguousarray(c, float).tobytes(): n for n, c in enumerate(cells)}
    if a.fix == 'all':
        GF.install('all')
        R = Robust(PB.PH.gphi_cells, a.depth, a.ckpt + '.prov', index)
        PB.PH.gphi_cells = R
    gphi_some(PB, case, a.i, a.j, cells, bt, a.ckpt, a.b, sys.stdout)
    print('VmHWM %d MB' % W.vmhwm())


if __name__ == '__main__':
    main()
