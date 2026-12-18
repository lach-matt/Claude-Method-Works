#!/usr/bin/env python3
"""WP-D: the jets pass.  Per-cell outward enclosures of the letters of chapter 87's k3 (Lambda_1..3, Lambda^R_0..3,
H'_0..2, jets of order N = 5, TMK coefficients of order K), stored so that K3, k3^psi and k3^psi(nu) can be formed at any
(mu, theta, s_b) by k3b.py's Ball arithmetic alone, on a cover refined where a case's k3 upper end exceeds what its
reader needs.  The production background g-hat (prodbg.py) or the provisional appC_R528 table (cells.Background) is a
parameter, and its digest is in every record.

Commands (RUN is a run directory):
  init RUN --mode prov --seed S [--nt 16 --ns 16 --nx 16 --K 3 --chunk 64 --batch 64 --tol 0.08 --maxlev 3]
  init RUN --mode prod --case-dir D --cfg F --layout 1A --dom A [--elements "1,1 2,1"] [--ht --hs --hx ...]
  next RUN WID          claim the next chunk: prints "WORK LEV CHUNK", "REFINE LEV", "WAIT" or "DONE"
  work RUN LEV CHUNK    compute one chunk and write it atomically (store/Lxx/cNNNNN.npz, then its .sha256)
  refine RUN LEV        from a complete level, the next level's plan (children of hot cells) or DONE.json
  verify RUN            every chunk's checksum, coverage of every level, parent intersection, the per-case summary
  selftest              tests of the code with negative controls (no letters are computed)
Record (version 1, one .npz per chunk): box (n,3,2) binary64 on the 2^-24 grid; id, parent, elem; for each letter q the
upper end q (intersected with the parent's) and q_raw (this cell's own); lev_<kind>_<m> (letters.py's word levels);
k3/psi/psinu per case at the run's constants (a convenience: k3b forms them from the letters); meta (JSON): version,
mode, background digest, engine md5s, N, K, words, level, chunk, CPU-s, VmHWM.
Labels: every stored number is an outward enclosure produced by the engine (proved of the background it names); the
provisional background makes them FLOAT for the text."""
import sys, os, json, time, hashlib, math, threading, glob
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, 'code'); ENG = os.path.join(CODE, 'eng')
for _p in (ENG, CODE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import numpy as np

VERSION = 1
QN = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']      # letters, upper ends
G24 = 2.0 ** -24
# RIG-LIE2 (read): proved lower bounds L of K3 on the provisional background, at k3b.CASES' constants
LREF = {'1A': 3791.25, '2A': 8614.12, '1S': 6944.90, '2S': 12753.06}
MEMLIM = float(os.environ.get('WPD_MEMLIM_MB', '2400'))
TIMING = []          # per letters call: cells, CPU-s, wall-s of the jets and of the whole call

# WP-GF: production's g-hat with the partition-of-unity weights taken exactly zero where they are identically zero on a
# cell (gf/gffix.py), and G^Phi elements completed by gf/gphi_gf.py.  Both pinned here by md5, so this file's md5 (each
# chunk's wpd_md5) names them; each record carries gf_md5.  Report: reader/reports/WP-GF.md.
GF_DIR = os.path.join(HERE, 'gf')
GF_MD5 = {'gffix.py': '1e5294a6cd539fb42718318bf71e1f88', 'gphi_gf.py': 'f8d9d1b1f73b39639048a750c8b3df4a'}
GF_STATE = {}


def gf_load(name):
    fn = os.path.join(GF_DIR, name)
    got = md5f(fn)                   # a production job never runs without the fix: a missing file is an error
    if got != GF_MD5[name]:
        raise SystemExit('gf/%s has md5 %s; wpd.py pins %s' % (name, got, GF_MD5[name]))
    if GF_DIR not in sys.path:
        sys.path.insert(0, GF_DIR)
    return __import__(name[:-3])


def gf_install(cfg):
    """the fixed cell_jets in this process (production runs; not mock); returns gffix's md5 for the record"""
    if cfg.get('mock') or cfg.get('mode') != 'prod':
        return None
    GF = gf_load('gffix.py')
    GF.install('all')
    GF_STATE['md5'] = GF_MD5['gffix.py']
    return GF_STATE['md5']


# ----------------------------------------------------------------------------------------------- small utilities
def sha256(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def atomic_write_bytes(fn, data):
    tmp = fn + '.tmp.%d' % os.getpid()
    with open(tmp, 'wb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, fn)
    d = os.open(os.path.dirname(fn) or '.', os.O_RDONLY); os.fsync(d); os.close(d)


def atomic_savez(fn, **arrs):
    """np.savez to fn.tmp, fsync, rename; then fn.sha256 the same way.  A chunk counts as written only when both exist
    and the checksum matches (complete()), so a crash at any point leaves either nothing or a whole record."""
    import io
    bio = io.BytesIO(); np.savez(bio, **arrs)
    data = bio.getvalue()
    atomic_write_bytes(fn, data)
    atomic_write_bytes(fn + '.sha256', ('%s  %s\n' % (hashlib.sha256(data).hexdigest(), os.path.basename(fn))).encode())


def complete(fn):
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    want = open(fn + '.sha256').read().split()[0]
    return sha256(fn) == want


def vmhwm():
    for ln in open('/proc/self/status'):
        if ln.startswith('VmHWM:'):
            return int(ln.split()[1]) // 1024
    return -1


def vmrss():
    for ln in open('/proc/self/status'):
        if ln.startswith('VmRSS:'):
            return int(ln.split()[1]) // 1024
    return -1


def watchdog(limit_mb, tag):
    """exit (code 3, nothing written) if the resident set passes limit_mb"""
    def run():
        while True:
            r = vmrss()
            if r > limit_mb:
                sys.stderr.write('%s: RSS %d MB > %d MB: abandoned, nothing written\n' % (tag, r, limit_mb)); sys.stderr.flush()
                os._exit(3)
            time.sleep(1.0)
    threading.Thread(target=run, daemon=True).start()


def md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def engine_md5s():
    fs = sorted(glob.glob(os.path.join(ENG, '*.py')) + glob.glob(os.path.join(CODE, '*.py')) + [os.path.abspath(__file__)])
    return {os.path.relpath(f, HERE): md5f(f) for f in fs}


def lname(lev):
    return 'L%02d' % lev


def snap_mid(lo, hi):
    """a point of the 2^-24 grid strictly inside (lo, hi) (both on the grid, hi - lo >= 2^-23): the midpoint rounded down"""
    m = math.floor(0.5 * (lo + hi) / G24) * G24
    assert lo < m < hi
    return m


def bisect(boxes):
    """the 8 children of each box (bisected in every direction at a grid point); returns (children, parent index)"""
    kids, par = [], []
    for ib, b in enumerate(boxes):
        mids = [snap_mid(b[a, 0], b[a, 1]) for a in range(3)]
        for bits in range(8):
            c = b.copy()
            for a in range(3):
                if (bits >> a) & 1: c[a, 0] = mids[a]
                else: c[a, 1] = mids[a]
            kids.append(c); par.append(ib)
    return np.array(kids), np.array(par, dtype=np.int64)


# ----------------------------------------------------------------------------------------------- domains (backgrounds)
class Prov:
    """the provisional background (cells.Background(seed): appC_R528 tables), global chart cells.CHART"""
    def __init__(self, cfg):
        import cells as CL, ball as BL
        self.CL, self.BL = CL, BL
        self.cfg = cfg; self.seed = cfg['seed']
        self.ch = CL.CHART
        self.cases = ['%dA' % self.seed, '%dS' % self.seed]
        self._bg = None

    def digest(self):
        return 'prov:' + md5f(self.CL.APP[self.seed])

    def bg(self, elem):
        if self._bg is None:
            self._bg = self.CL.Background(self.seed)
        return self._bg

    def uv(self, t, s, elem):
        BL, ch = self.BL, self.ch
        u = ((BL.asball(np.asarray(t, float)) + 1.0) * ch.h + ch.xa).sinh() * ch.a + (-1.0)
        v = (BL.asball(np.asarray(s, float)) * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
        return u, v

    def t_range(self):
        """bnbk3.py's T_START (u = -10) and t_end of D* (u = -11/10), outward on the 2^-24 grid (RIG-AUD1 M2)"""
        BL, ch, CL = self.BL, self.ch, self.CL
        def t_of_w(w):
            xi = -((w + (w * w + 1.0).sqrt()).log())
            return (xi - ch.xa) / ch.h - 1.0
        t0 = math.floor(float(t_of_w(BL.Ball(np.array(9.0), np.array(0.0)) / ch.a).lower()) / CL.SNAP) * CL.SNAP
        t1 = math.ceil(float(t_of_w(BL.Ball(np.array(0.1), np.array(1e-17)) / ch.a).upper()) / CL.SNAP) * CL.SNAP
        return t0, t1

    def level0(self):
        c = self.cfg; CL = self.CL
        def iv(lo, hi, n):
            p = CL.snap(np.linspace(lo, hi, n + 1)); p[0], p[-1] = lo, hi
            return [(float(p[i]), float(p[i + 1])) for i in range(n)]
        t0, t1 = self.t_range()
        tI, sI, xI = iv(t0, t1, c['nt']), iv(-1.0, 1.0, c['ns']), iv(-1.0, 1.0, c['nx'])
        boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(c['nt']) for j in range(c['ns']) for k in range(c['nx'])])
        return boxes, np.zeros((len(boxes), 2), np.int64)


class Prod:
    """production's g-hat (prodbg.py, R-PHI-G's fixed copy) on cells of each element in that element's chart"""
    def __init__(self, cfg):
        import prodbg as PB, ball as BL
        self.PB, self.BL = PB, BL
        self.cfg = cfg
        self.case = None
        self.cases = [cfg['case']]
        self.seed = int(cfg['case'][0])

    def load(self):
        if self.case is None:
            c = self.cfg
            self.case = self.PB.Case(os.path.join(c['case_dir'], 'case.txt'), c['cfg'], c['layout'],
                                     digests=os.path.join(c['case_dir'], 'digests.txt'),
                                     npz=os.path.join(c['run'], 'case_cache.npz'), store=os.path.join(c['run'], 'blocks'))
        return self.case

    def digest(self):
        return 'prod:' + self.load().case_sha

    def bg(self, elem):
        return self.load().bg(int(elem[0]), int(elem[1]))

    def uv(self, t, s, elem):
        PB = self.PB
        E = self.load().el[(int(elem[0]), int(elem[1]))]
        xi = PB.qball(E['m']) + PB.qball(E['h']) * self.BL.asball(np.asarray(t, float))
        u = xi.sinh() * PB.qball(PB.A_Q) + (-1.0)
        v = PB.qball(E['mv']) + PB.qball(E['hv']) * self.BL.asball(np.asarray(s, float))
        return u, v

    def level0(self):
        c = self.cfg; PB = self.PB
        case = self.load()
        if c.get('elements'):
            els = [tuple(int(q) for q in e.split(',')) for e in c['elements'].split()]
        else:
            import elements as ELS
            els = ELS.need_targets(c['layout'])
        B, E = [], []
        for (i, j) in els:
            bg = case.bg(i, j)
            grid = PB.elem_grid(bg, c['ht'], c['hs'], c['hx'], chart=c['chart'])
            cb = PB.elem_cells(bg, *grid)
            B.append(cb); E.append(np.tile([i, j], (len(cb), 1)))
        return np.concatenate(B), np.concatenate(E).astype(np.int64)


def domain(cfg):
    return Prov(cfg) if cfg['mode'] == 'prov' else Prod(cfg)


def bind_check(case_dir, cfgfile):
    """prodbg.py's CLI checks (R-PHI-G): every element file and hand-off in case_dir carries the configuration's parameter
    digest, and digests.txt names exactly those hand-offs; so case.txt is bound to the configuration"""
    import prodbg as PB
    cfg = PB.parse_cfg(cfgfile)
    fns = sorted(glob.glob(os.path.join(case_dir, 'elem_*.bin')) + glob.glob(os.path.join(case_dir, 'handoff_*.bin')))
    if not fns:
        raise SystemExit('%s holds no element file or hand-off: nothing binds case.txt to %s' % (case_dir, cfgfile))
    hod = {}
    for fn in fns:
        with open(fn, 'rb') as f_:
            f_.readline(); hd = f_.readline().split()
        if not (hd[0] == b'case' and hd[1].decode() == cfg['digest']):
            raise SystemExit('%s: header digest %s is not the configuration digest %s' % (fn, hd[1].decode(), cfg['digest']))
        if os.path.basename(fn).startswith('handoff_'):
            hod[int(hd[3])] = hd[-1].decode()
    dg = PB.parse_digests(os.path.join(case_dir, 'digests.txt'))
    if not dg['handoff'] or dg['handoff'] != hod:
        raise SystemExit('digests.txt names hand-offs %s, the directory holds %s' % (dg['handoff'], hod))
    return cfg['digest'], len(fns)


def gphi_elements(cfg):
    if cfg['mode'] != 'prod' or not cfg.get('gphi'):
        return []
    if cfg.get('elements'):
        return [tuple(int(q) for q in e.split(',')) for e in cfg['elements'].split()]
    import elements as ELS
    return [tuple(e) for e in ELS.need_targets(cfg['layout'])]


def cmd_gphi(run, i, j, pilot=0, grid_over=None, batch_over=0):
    """G^rho_ij of eq:appc-target for element (i, j): prodbg.gphi_element_prod unchanged (mu = 1, |J| <= 3, PHI-C's
    validated widths in the global chart), checkpointed per batch in RUN/gphi/, then one record written atomically.
    --pilot NB: only the first NB batches (prodbg's max_batches), printed and NOT stored (a partial max is no bound)"""
    cfg = cfg_load(run)
    if pilot:
        D = Prod(cfg); case = D.load(); PB = D.PB; bg = case.bg(i, j)
        grid = tuple(grid_over) if grid_over else (tuple(cfg['gphi_grid']) if cfg.get('gphi_grid') else
                                                   PB.elem_grid(bg, chart=cfg.get('gphi_chart', 'global')))
        bt = batch_over or cfg.get('gphi_batch', 8)
        os.makedirs(os.path.join(run, 'gphi'), exist_ok=True)
        r = PB.gphi_element_prod(case, i, j, 1.0, 3, grid=grid, batch=bt, log=sys.stdout, max_batches=pilot,
                                 ckpt=os.path.join(run, 'gphi', 'pilot_el_%d_%d_%s_b%d.json' % (i, j, '_'.join(map(str, grid)), bt)))
        print('element (%d,%d) PILOT, PARTIAL (not stored): G^rho >= %r over %d of %d cells (grid %s), %.1f CPU-s, VmHWM %d MB; '
              'per k (Gmax, Gw): %s' % (i, j, r['Grho'], r['ncells_done'], r['ncells'], grid, r['cpu'], vmhwm(),
                                        [(k, r[k]['Gmax'], r[k]['Gw']) for k in range(4)]))
        return
    out = os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % (i, j))
    if complete(out):
        print('gphi element (%d,%d) already complete' % (i, j)); return
    watchdog(MEMLIM, 'gphi (%d,%d)' % (i, j))
    if cfg.get('mode') == 'prod' and not cfg.get('mock'):         # WP-GF
        gf_install(cfg); gf_load('gphi_gf.py').run_element(run, i, j); return
    D = Prod(cfg); case = D.load(); PB = D.PB
    if D.digest() != cfg['background']:
        raise SystemExit('background digest differs from the run\'s')
    bg = case.bg(i, j)
    grid = tuple(cfg['gphi_grid']) if cfg.get('gphi_grid') else PB.elem_grid(bg, chart=cfg.get('gphi_chart', 'global'))
    os.makedirs(os.path.join(run, 'gphi'), exist_ok=True)
    c0 = time.process_time()
    r = PB.gphi_element_prod(case, i, j, 1.0, 3, grid=grid, batch=cfg.get('gphi_batch', 8), log=sys.stdout,
                             ckpt=os.path.join(run, 'gphi', 'el_%d_%d.json' % (i, j)))
    if not r['complete']:
        raise SystemExit('element (%d,%d): not complete' % (i, j))
    arr = dict(grid=np.array(grid), Grho=np.array(r['Grho']), finite=np.array(r['finite']), ncells=np.array(r['ncells']))
    for k in range(4):
        arr['GJ_%d' % k] = np.asarray(r[k]['GJ'], float); arr['Gw_%d' % k] = np.array(r[k]['Gw'])
    meta = dict(version=VERSION, kind='gphi', element=[i, j], mu=1.0, kmax=3, background=cfg['background'],
                engine=cfg['engine'], cpu_s_total=r['cpu'], cpu_s_session=time.process_time() - c0, vmhwm_mb=vmhwm(),
                grho_up6=PB.up6(r['Grho']), written=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    arr['meta'] = np.array(json.dumps(meta))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    atomic_savez(out, **arr)
    line = '%s gphi/el_%d_%d cells %d cpu %.1f s G^rho <= %s VmHWM %d MB sha %s' % (meta['written'], i, j, r['ncells'], r['cpu'],
           meta['grho_up6'], meta['vmhwm_mb'], open(out + '.sha256').read().split()[0][:16])
    with open(os.path.join(run, 'chunks.log'), 'a') as f:
        f.write(line + '\n')
    print(line)


# ----------------------------------------------------------------------------------------------- D^kappa flags
USTAR = {'A': -2.0, 'S': -1.1}


def flags(D, boxes, elems, case):
    """may: the cell may meet D^kappa of the case (its lower-left (u, v) corner has tau_1 <= u*, tau_2 <= v* = 7/2,
    tau increasing in u and v); sure: that corner is surely in D^kappa.  kappa = kappa' = 1/100 (Ball(0.01, 2e-18))."""
    BL = D.BL
    us = USTAR[case[1]]
    lo_, hi_ = (us, us) if case[1] == 'A' else (us - 4.5e-16, us + 4.5e-16)
    KAP = BL.Ball(np.array(0.01), np.array(2e-18))
    may = np.zeros(len(boxes), bool); sure = np.zeros(len(boxes), bool)
    for e in {tuple(x) for x in elems.tolist()}:
        m = np.all(elems == np.array(e), axis=1)
        u, v = D.uv(boxes[m, 0, 0], boxes[m, 1, 0], e)
        t1 = u + KAP * (v + (-0.5)); t2 = v + KAP * (u + 10.0)
        may[m] = ~((t1.lower() > hi_) | (t2.lower() > 3.5))
        sure[m] = (t1.upper() <= lo_) & (t2.upper() <= 3.5) & (u.upper() <= lo_)
    return may, sure


# ----------------------------------------------------------------------------------------------- k3 per case
def k3_case(case, L):
    """K3's per-cell upper ends at k3b.CASES' constants: (k3, k3^psi(mu), k3^psi(nu)); +inf where not finite"""
    import k3b as KB
    seed, dom = case[0], case[1]
    SB, NU = KB.case_consts(seed, dom); MU = KB.case_mu(seed, dom)
    a = (L['L1'], L['L2'], L['L3'], [L['LR%d' % i] for i in range(4)], [L['H%d' % i] for i in range(3)])
    with np.errstate(invalid='ignore', over='ignore'):
        up = KB.k3(*a, SB, NU)[0]; ps = KB.k3psi(*a, SB, MU)[0]; pn = KB.k3psi(*a, SB, NU)[0]
    out = []
    for x in (up, ps, pn):
        x = np.array(x, float); x[~np.isfinite(x)] = np.inf; out.append(x)
    return out


def threshold(case):
    """(8/cap - 8)/5 of the binary64 cap, exact, then rounded down (R-WP-D: the float formula rounds up in 1A, 2A, 2S)"""
    import k3b as KB
    from fractions import Fraction
    t = (Fraction(8) / Fraction(KB.CASES[(case[0], case[1])]['cap']) - 8) / 5
    f = float(t)
    return f if Fraction(f) <= t else float(np.nextafter(f, -np.inf))


# ----------------------------------------------------------------------------------------------- init / plan
def cfg_load(run):
    return json.load(open(os.path.join(run, 'config.json')))


def write_level(run, lev, boxes, elems, parent, pq, cfg, D, plev=None):
    """the plan of a level: cells grouped into chunks of one element and one chart side, at most cfg['chunk'] each"""
    side = np.where(boxes[:, 2, 1] <= 0, 0, 1)
    assert np.all((boxes[:, 2, 1] <= 0) | (boxes[:, 2, 0] >= 0)), 'a cell straddles x = 0'
    if plev is None:
        plev = np.where(parent >= 0, lev - 1, -1).astype(np.int64)
    keyorder = np.lexsort((side, elems[:, 1], elems[:, 0]))
    boxes, elems, parent, pq, side, plev = (boxes[keyorder], elems[keyorder], parent[keyorder], pq[keyorder], side[keyorder],
                                            plev[keyorder])
    chunk = np.zeros(len(boxes), np.int64); c = -1; prev = None; cnt = 0
    for i in range(len(boxes)):
        k = (elems[i, 0], elems[i, 1], side[i])
        if k != prev or cnt >= cfg['chunk']:
            c += 1; cnt = 0; prev = k
        chunk[i] = c; cnt += 1
    arr = dict(box=boxes, elem=elems, parent=parent, plev=plev, pq=pq, chunk=chunk, nchunk=np.array(c + 1))
    for cs in D.cases:
        arr['may_' + cs], arr['sure_' + cs] = flags(D, boxes, elems, cs)
    fn = os.path.join(run, 'levels', lname(lev) + '.npz')
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    atomic_savez(fn, **arr)
    return len(boxes), c + 1


def load_level(run, lev):
    fn = os.path.join(run, 'levels', lname(lev) + '.npz')
    if not complete(fn):
        return None
    P = dict(np.load(fn))
    if 'plev' not in P:                 # plans written before plev existed: every parent is of the level before
        P['plev'] = np.where(P['parent'] >= 0, lev - 1, -1).astype(np.int64)
    return P


def cmd_init(a):
    run = os.path.abspath(a.run)
    if os.path.exists(os.path.join(run, 'config.json')):
        sys.exit('%s already initialised' % run)
    os.makedirs(run, exist_ok=True)
    cfg = dict(version=VERSION, mode=a.mode, run=run, K=a.K, N=5, words='full', chunk=a.chunk, batch=a.batch, keep_jets=a.keep_jets,
               tol=(a.tol if a.tol == 'thr' else float(a.tol)), maxlev=a.maxlev, created=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    if getattr(a, 'mock', False):
        cfg['mock'] = True              # a launcher test: synthetic letters, never an enclosure (verify says so)
    if a.mode == 'prov':
        cfg.update(seed=a.seed, nt=a.nt, ns=a.ns, nx=a.nx)
    else:
        cfg.update(case=a.case, case_dir=os.path.abspath(a.case_dir), cfg=os.path.abspath(a.cfg), layout=a.layout,
                   elements=a.elements, ht=a.ht, hs=a.hs, hx=a.hx, chart=a.chart, gphi=not a.no_gphi, gphi_batch=a.gphi_batch,
                   gphi_grid=([int(q) for q in a.gphi_grid.split(',')] if a.gphi_grid else None))
        cfg['param_digest'], nf = bind_check(cfg['case_dir'], cfg['cfg'])
        print('case directory bound to the configuration: %d files carry parameter digest %s' % (nf, cfg['param_digest'][:16]))
    D = domain(cfg)
    cfg['background'] = D.digest()
    cfg['engine'] = engine_md5s()
    cfg['cases'] = D.cases
    cfg['lref'] = {c: (a.lref if a.lref else LREF[c]) for c in D.cases}
    cfg['threshold'] = {c: threshold(c) for c in D.cases}
    boxes, elems = D.level0()
    keep = np.zeros(len(boxes), bool)
    for cs in D.cases:
        keep |= flags(D, boxes, elems, cs)[0]
    cfg['level0'] = dict(cells=int(len(boxes)), kept=int(keep.sum()))
    boxes, elems = boxes[keep], elems[keep]
    n, nc = write_level(run, 0, boxes, elems, -np.ones(len(boxes), np.int64), np.full((len(boxes), len(QN)), np.inf), cfg, D)
    atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg, indent=1).encode())
    print('init %s: mode %s, background %s, level 0: %d cells kept of %d, %d chunks' % (run, a.mode, cfg['background'], n,
          cfg['level0']['cells'], nc))


# ----------------------------------------------------------------------------------------------- the work of one chunk
def letters_cells(bg, bx, N, words, log):
    """letters.cell_letters on a list of cells; a failing list is halved, a failing single cell gets +inf (and is
    then hot, so its children are computed)"""
    import letters as LT
    try:
        c0 = time.process_time()
        lt, tm = LT.cell_letters(bg, bx, N, 'tmk', words=words)
        TIMING.append(dict(n=len(bx), cpu=time.process_time() - c0, jets=tm.get('jets'), total=tm.get('total'), wall_parts=dict(tm)))
        return lt, 0
    except AssertionError as ex:
        if len(bx) == 1:
            log('    cell %s failed: %s' % (bx[0].tolist(), ex))
            z = np.full(1, np.inf)
            return {'L': [z] * 3, 'LR': [z] * 4, 'H': [z] * 3, 'lev': {}}, 1
        h = len(bx) // 2
        l1, f1 = letters_cells(bg, bx[:h], N, words, log); l2, f2 = letters_cells(bg, bx[h:], N, words, log)
        lev = {}
        for k in set(l1['lev']) | set(l2['lev']):
            lev[k] = np.concatenate([l1['lev'].get(k, np.full(h, np.inf)), l2['lev'].get(k, np.full(len(bx) - h, np.inf))])
        return dict({k: [np.concatenate([x, y]) for x, y in zip(l1[k], l2[k])] for k in ('L', 'LR', 'H')}, lev=lev), f1 + f2


def mock_letters(bx):
    """launcher test only: RIG-LIE2's all-word letters at the (1, D_A) point times 1 + 16 w (w the cell's largest
    half-width) on the corner where every coordinate's centre is below -1/2, times 1 elsewhere"""
    up = json.load(open(os.path.join(HERE, 'ref', 'finalpts.json')))['1A']['upp']
    w = np.max(bx[:, :, 1] - bx[:, :, 0], axis=1) / 2
    spot = np.all(bx.mean(axis=2) < -0.5, axis=1)
    f = np.where(spot, 1 + 16 * w, 1.0)
    return {'L': [up['L'][i] * f for i in range(3)], 'LR': [up['LR'][i] * f for i in range(4)],
            'H': [up['H'][i] * f for i in range(3)], 'lev': {}}


def cmd_work(a):
    run = os.path.abspath(a.run); lev, ch = int(a.lev), int(a.chunk)
    cfg = cfg_load(run)
    out = os.path.join(run, 'store', lname(lev), 'c%05d.npz' % ch)
    if complete(out):
        print('chunk %s/%05d already complete' % (lname(lev), ch)); return
    watchdog(MEMLIM, 'chunk %s/%05d' % (lname(lev), ch))
    # R-WP-D: the engine that computes the chunk must be the one config.json names (wpd.py itself may differ: its md5 is
    # recorded in the chunk's meta)
    eng_now = engine_md5s()
    if not cfg.get('mock'):
        diff = sorted(k for k in set(eng_now) | set(cfg['engine']) if k != 'wpd.py' and eng_now.get(k) != cfg['engine'].get(k))
        if diff:
            raise SystemExit('engine files differ from config.json: %s' % ', '.join(diff))
    if not cfg.get('mock'):
        import tmk as TK
        TK.set_order(cfg['K'])
    gf_install(cfg)                                     # WP-GF
    D = domain(cfg)
    P = load_level(run, lev)
    sel = np.nonzero(P['chunk'] == ch)[0]
    assert len(sel), 'empty chunk'
    bx = P['box'][sel]; el = P['elem'][sel]
    assert np.all(el == el[0]), 'a chunk spans two elements'
    if D.digest() != cfg['background']:
        sys.exit('background digest %s differs from the run\'s %s' % (D.digest(), cfg['background']))
    bg = None if cfg.get('mock') else D.bg(el[0])
    c0, w0 = time.process_time(), time.time()
    msgs = []
    B = a.batch or cfg['batch']
    res = None; nfail = 0
    jets_files = []
    for b0 in range(0, len(bx), B):
        if cfg.get('mock'):
            lt, f = mock_letters(bx[b0:b0 + B]), 0
            msgs.append('MOCK: synthetic letters, not an enclosure')
            time.sleep(float(os.environ.get('WPD_MOCK_SLEEP', '0')))      # to test stop and resume in the middle of a chunk
        elif cfg.get('keep_jets'):
            # the background's jets of the batch, kept beside the record (pickle of cells3's return value), so that a
            # further quantity can be formed from them later without recomputing them
            import pickle, cells3 as C3, letters as LT
            c1 = time.process_time()
            Fj = C3.cell_jets_tmk_shared(bg, bx[b0:b0 + B], cfg['N'])
            TIMING.append(dict(n=len(bx[b0:b0 + B]), jets_cpu=time.process_time() - c1))
            jfn = os.path.join(run, 'store', lname(lev), 'jets_c%05d_b%03d.pkl' % (ch, b0 // B))
            os.makedirs(os.path.dirname(jfn), exist_ok=True)
            data = pickle.dumps(dict(cells=bx[b0:b0 + B], ids=sel[b0:b0 + B], N=cfg['N'], K=cfg['K'], jets=Fj), protocol=5)
            atomic_write_bytes(jfn, data)
            atomic_write_bytes(jfn + '.sha256', ('%s  %s\n' % (hashlib.sha256(data).hexdigest(), os.path.basename(jfn))).encode())
            jets_files.append(dict(file=os.path.basename(jfn), bytes=len(data)))
            try:
                c0b = time.process_time()
                lt, tm = LT.cell_letters(bg, bx[b0:b0 + B], cfg['N'], 'tmk', Fpre=Fj, words=cfg['words'])
                TIMING.append(dict(n=len(bx[b0:b0 + B]), cpu=time.process_time() - c0b, jets=tm.get('jets'), total=tm.get('total'),
                                   prejets=True, wall_parts=dict(tm)))
                f = 0
            except AssertionError:
                lt, f = letters_cells(bg, bx[b0:b0 + B], cfg['N'], cfg['words'], msgs.append)
            del Fj
        else:
            lt, f = letters_cells(bg, bx[b0:b0 + B], cfg['N'], cfg['words'], msgs.append)
        nfail += f
        flat = {'L%d' % (i + 1): lt['L'][i] for i in range(3)}
        flat.update({'LR%d' % i: lt['LR'][i] for i in range(4)}); flat.update({'H%d' % i: lt['H'][i] for i in range(3)})
        for (kind, m), v in lt['lev'].items():
            flat['lev_%s_%d' % (kind, m)] = v
        if res is None:
            res = {k: [v] for k, v in flat.items()}
        else:
            for k in set(res) | set(flat):
                res.setdefault(k, [np.full(b0, np.inf)]).append(flat.get(k, np.full(len(lt['L'][0]), np.inf)))
    raw = {k: np.concatenate(v) for k, v in res.items()}
    arr = dict(box=bx, elem=el, id=sel.astype(np.int64), parent=P['parent'][sel], plev=P['plev'][sel])
    pq = P['pq'][sel]
    for iq, q in enumerate(QN):
        r = np.asarray(raw[q], float).copy(); r[~np.isfinite(r)] = np.inf
        arr[q + '_raw'] = r
        arr[q] = np.minimum(r, pq[:, iq])                # R-WPE-K m4: each child intersected with its parent
    for k, v in raw.items():
        if k.startswith('lev_'):
            arr[k] = np.asarray(v, float)
    for cs in cfg['cases']:
        arr['k3_' + cs], arr['psi_' + cs], arr['psinu_' + cs] = k3_case(cs, arr)
        arr['may_' + cs] = P['may_' + cs][sel]; arr['sure_' + cs] = P['sure_' + cs][sel]
    cpu = time.process_time() - c0
    meta = dict(version=VERSION, mode=cfg['mode'], background=cfg['background'], engine=cfg['engine'], N=cfg['N'], K=cfg['K'],
                words=cfg['words'], level=lev, chunk=ch, ncells=len(sel), batch=B, failed=nfail, cpu_s=cpu,
                wall_s=time.time() - w0, vmhwm_mb=vmhwm(), host=os.uname().nodename, pid=os.getpid(),
                written=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), msgs=msgs, timing=TIMING, jets_files=jets_files,
                wpd_md5=eng_now.get('wpd.py'), gf_md5=GF_STATE.get('md5'))
    arr['meta'] = np.array(json.dumps(meta))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    atomic_savez(out, **arr)
    line = '%s %s/c%05d cells %d cpu %.1f s (%.2f s/cell) wall %.0f s VmHWM %d MB failed %d sha %s' % (
        meta['written'], lname(lev), ch, len(sel), cpu, cpu / len(sel), meta['wall_s'], meta['vmhwm_mb'], nfail,
        open(out + '.sha256').read().split()[0][:16])
    with open(os.path.join(run, 'chunks.log'), 'a') as f:
        f.write(line + '\n')
    print(line)


# ----------------------------------------------------------------------------------------------- claims, next, refine
def claim(run, name):
    d = os.path.join(run, 'claims', name)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    try:
        os.mkdir(d)
    except FileExistsError:
        return False
    open(os.path.join(d, 'pid'), 'w').write('%d %s\n' % (os.getppid(), time.strftime('%FT%TZ', time.gmtime())))
    return True


def levels_present(run):
    return sorted(int(os.path.basename(f)[1:3]) for f in glob.glob(os.path.join(run, 'levels', 'L??.npz')))


def cmd_next(a):
    """even workers try G^rho elements first, odd workers the letters first; each falls back to the other kind"""
    run = os.path.abspath(a.run)
    cfg = cfg_load(run)
    gels = gphi_elements(cfg)
    gdone = all(complete(os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % e)) for e in gels)
    ldone = os.path.exists(os.path.join(run, 'DONE.json'))
    if ldone and gdone:
        print('DONE'); return

    def next_gphi():
        for (i, j) in gels:
            if complete(os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % (i, j))):
                continue
            if claim(run, 'gphi/el_%d_%d' % (i, j)):
                return 'GPHI %d %d' % (i, j)
        return None

    def next_letters():
        if ldone:
            return None
        lev = max(levels_present(run))
        P = load_level(run, lev)
        pending = False
        for c in range(int(P['nchunk'])):
            if complete(os.path.join(run, 'store', lname(lev), 'c%05d.npz' % c)):
                continue
            pending = True
            if claim(run, '%s/c%05d' % (lname(lev), c)):
                return 'WORK %d %d' % (lev, c)
        if not pending and claim(run, 'refine_%s' % lname(lev)):
            return 'REFINE %d' % lev
        return None
    order = (next_gphi, next_letters) if int(a.wid) % 2 == 0 else (next_letters, next_gphi)
    for f in order:
        r = f()
        if r:
            print(r); return
    print('WAIT')


def read_level_store(run, lev):
    P = load_level(run, lev)
    n = len(P['box'])
    vals = {q: np.full(n, np.nan) for q in QN}
    got = np.zeros(n, bool)
    for c in range(int(P['nchunk'])):
        fn = os.path.join(run, 'store', lname(lev), 'c%05d.npz' % c)
        if not complete(fn):
            raise RuntimeError('chunk %s missing or damaged' % fn)
        Z = np.load(fn)
        ids = Z['id']
        assert not got[ids].any(), 'a cell in two chunks'
        assert np.array_equal(Z['box'], P['box'][ids]), 'a chunk\'s boxes differ from the plan'
        got[ids] = True
        for q in QN:
            vals[q][ids] = Z[q]
    assert got.all(), 'cells missing from the store of %s' % lname(lev)
    return P, vals


def refined_marks(run, levs):
    """for each level, which of its cells have children in a later level (parent level plev, parent index)"""
    plans = {l: load_level(run, l) for l in levs}
    marks = {l: np.zeros(len(plans[l]['box']), bool) for l in levs}
    for l in levs:
        P = plans[l]
        if l == 0:
            continue
        for pl in np.unique(P['plev']):
            if pl >= 0:
                marks[int(pl)][np.unique(P['parent'][P['plev'] == pl])] = True
    return plans, marks


def is_hot(cfg, cs, k3):
    """the refinement rule for K3 (stated per case): 'thr' -- k3 above the case's threshold (8/cap - 8)/5, which the
    proof needs; a number tol -- k3 above (1 + tol) L, L the run's reference lower bound (RIG-LIE2's proved L)"""
    if cfg['tol'] == 'thr':
        return k3 >= cfg['threshold'][cs]               # R-WP-D: the text's condition is strict (87:10351)
    return k3 > (1 + float(cfg['tol'])) * cfg['lref'][cs]


def cmd_refine(a):
    """children of every hot LEAF (a cell of any level not yet refined): so a later, tighter rule (retol) refines the
    whole cover, not only its last level"""
    run = os.path.abspath(a.run); lev = int(a.lev)
    cfg = cfg_load(run); D = domain(cfg)
    levs = [l for l in levels_present(run) if l <= lev]
    plans, marks = refined_marks(run, levs)
    rep = {cs: dict(k3_upper=-np.inf, hot=0, cells=0) for cs in cfg['cases']}
    HB, HE, HP, HL, HQ = [], [], [], [], []; nleaf = 0
    for l in levs:
        P, vals = read_level_store(run, l)
        leaf = ~marks[l]; nleaf += int(leaf.sum())
        hot = np.zeros(len(leaf), bool)
        for cs in cfg['cases']:
            k3 = k3_case(cs, vals)[0]
            m = leaf & P['may_' + cs]
            h = m & is_hot(cfg, cs, k3)
            hot |= h
            r = rep[cs]; r['hot'] += int(h.sum()); r['cells'] += int(m.sum())
            if m.any(): r['k3_upper'] = max(r['k3_upper'], float(k3[m].max()))
        ib = np.nonzero(hot)[0]
        if len(ib):
            HB.append(P['box'][ib]); HE.append(P['elem'][ib]); HP.append(ib); HL.append(np.full(len(ib), l, np.int64))
            HQ.append(np.stack([vals[q][ib] for q in QN], axis=1))
    nhot = sum(len(x) for x in HP)
    rec = dict(level=lev, leaves=nleaf, hot=nhot, tol=cfg['tol'], cases=rep, time=time.strftime('%FT%TZ', time.gmtime()))
    with open(os.path.join(run, 'refine.log'), 'a') as f:
        f.write(json.dumps(rec) + '\n')
    print(json.dumps(rec))
    if nhot == 0 or lev >= cfg['maxlev']:
        rec['complete'] = nhot == 0
        atomic_write_bytes(os.path.join(run, 'DONE.json'), json.dumps(rec, indent=1).encode())
        print('DONE' + ('' if rec['complete'] else ' (maxlev reached with %d hot leaves)' % nhot)); return
    hb, he, hp, hl, hq = (np.concatenate(x) for x in (HB, HE, HP, HL, HQ))
    kids, par = bisect(hb)
    keep = np.zeros(len(kids), bool)
    for cs in cfg['cases']:
        keep |= flags(D, kids, he[par], cs)[0]
    n, nc = write_level(run, lev + 1, kids[keep], he[par][keep], hp[par][keep], hq[par][keep], cfg, D, plev=hl[par][keep])
    print('level %d: %d children of %d hot leaves (%d dropped outside every D^kappa), %d chunks' % (lev + 1, n, nhot,
          int((~keep).sum()), nc))


def cmd_retol(a):
    """set a new refinement rule on a run (e.g. after the threshold rule finished, tol 0.08) and let the workers go on"""
    run = os.path.abspath(a.run); cfg = cfg_load(run)
    old = cfg['tol']; cfg['tol'] = a.tol if a.tol == 'thr' else float(a.tol)
    cfg['maxlev'] = max(cfg['maxlev'], int(a.maxlev)) if a.maxlev else cfg['maxlev']
    cfg.setdefault('tol_history', []).append(dict(old=old, new=cfg['tol'], time=time.strftime('%FT%TZ', time.gmtime())))
    atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg, indent=1).encode())
    lev = max(levels_present(run))
    for f in (os.path.join(run, 'DONE.json'),):
        if os.path.exists(f):
            os.replace(f, f + '.tol_%s' % str(old))
    rc = os.path.join(run, 'claims', 'refine_%s' % lname(lev))
    if os.path.isdir(rc):
        import shutil; shutil.rmtree(rc)
    print('rule %r -> %r; maxlev %d; the next refine (of level %d) applies it to every leaf' % (old, cfg['tol'], cfg['maxlev'], lev))


def cmd_progress(a):
    """per level: chunks done of planned, cells, measured CPU-s per cell, and per case the cells that may meet D^kappa,
    how many of them are hot under the run's rule, and the largest k3 upper end so far; then the CPU still owed at
    this level at the measured rate (FLOAT: an extrapolation, not a bound).  Reads only completed chunks."""
    run = os.path.abspath(a.run); cfg = cfg_load(run)
    for lev in levels_present(run):
        P = load_level(run, lev); nch = int(P['nchunk']); n = len(P['box'])
        done = 0; cells = 0; cpu = 0.0
        rep = {cs: [0, 0, -np.inf] for cs in cfg['cases']}
        for c in range(nch):
            fn = os.path.join(run, 'store', lname(lev), 'c%05d.npz' % c)
            if not complete(fn):
                continue
            Z = np.load(fn); m = json.loads(str(Z['meta']))
            done += 1; cells += len(Z['id']); cpu += m['cpu_s']
            for cs in cfg['cases']:
                may = Z['may_' + cs]; k = Z['k3_' + cs][may]
                rep[cs][0] += int(may.sum()); rep[cs][1] += int(sum(is_hot(cfg, cs, x) for x in k))
                if len(k):
                    rep[cs][2] = max(rep[cs][2], float(k.max()))
        rate = cpu / cells if cells else float('nan')
        print('%s: %d of %d chunks, %d of %d cells, %.1f CPU-s/cell; still owed at this level %.1f core-hours' % (
            lname(lev), done, nch, cells, n, rate, (n - cells) * rate / 3600 if cells else float('nan')))
        for cs, (nm, nh, kx) in rep.items():
            print('   %s: %d cells may meet D^kappa, %d hot under rule %r (%.1f %%), largest k3 upper %.2f' % (
                cs, nm, nh, cfg['tol'], 100.0 * nh / nm if nm else 0.0, kx))
    if os.path.exists(os.path.join(run, 'DONE.json')):
        dj = json.load(open(os.path.join(run, 'DONE.json')))
        print('DONE.json present (rule %r): %s' % (cfg['tol'], 'no hot leaf is left' if dj.get('complete', True) else
              'stopped at maxlev %d with %d hot leaves: refine further (retol, or a larger --maxlev) before reading K3 '
              'against the rule' % (cfg['maxlev'], dj.get('hot', -1))))


def cmd_addq(a):
    """a further per-cell quantity added to a finished or running store WITHOUT redoing the letters: for every complete
    chunk, FUNC(bg, boxes, elems, jets) from the python file MODULE is called (jets: the kept jets of the chunk's batches
    if the run keeps them, else None and FUNC computes its own), and its dict of (n,) arrays (outward ends, names chosen
    by FUNC) is written beside the chunk as cNNNNN.NAME.npz with its .sha256, atomically.  The name is registered in
    config.json ('extras'), so verify checks every chunk carries it.  Re-running skips chunks already done (resume)."""
    import importlib.util, pickle
    run = os.path.abspath(a.run); cfg = cfg_load(run)
    spec = importlib.util.spec_from_file_location('wpd_extra_' + a.name, os.path.abspath(a.module))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    fn_ = getattr(mod, a.func)
    md5 = hashlib.md5(open(os.path.abspath(a.module), 'rb').read()).hexdigest()
    ex = cfg.setdefault('extras', {})
    if a.name in ex and ex[a.name]['md5'] != md5:
        raise SystemExit('extra %s was written by a module of md5 %s; this one is %s' % (a.name, ex[a.name]['md5'], md5))
    ex[a.name] = dict(module=os.path.abspath(a.module), func=a.func, md5=md5)
    atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg, indent=1).encode())
    D = domain(cfg); n = 0; c0 = time.process_time()
    gf_install(cfg)                                     # WP-GF
    for lev in levels_present(run):
        for f in sorted(glob.glob(os.path.join(run, 'store', lname(lev), 'c?????.npz'))):
            if not complete(f):
                continue
            out = f[:-4] + '.' + a.name + '.npz'
            if complete(out):
                continue
            Z = np.load(f); ch = int(os.path.basename(f)[1:6])
            jets = None
            if cfg.get('keep_jets'):
                jets = []
                for jf in sorted(glob.glob(os.path.join(run, 'store', lname(lev), 'jets_c%05d_b???.pkl' % ch))):
                    if not complete(jf):
                        raise SystemExit('%s: kept jets damaged' % jf)
                    jets.append(pickle.load(open(jf, 'rb')))
            r = fn_(D.bg(Z['elem'][0]), Z['box'], Z['elem'], jets)
            arr = {k: np.asarray(v, float) for k, v in r.items()}
            assert all(v.shape == (len(Z['id']),) for v in arr.values()), 'FUNC must return (n,) arrays'
            arr['id'] = Z['id']
            arr['meta'] = np.array(json.dumps(dict(version=VERSION, name=a.name, module_md5=md5, gf_md5=GF_STATE.get('md5'), background=cfg['background'],
                                                   chunk_sha256=open(f + '.sha256').read().split()[0])))
            atomic_savez(out, **arr); n += 1
    print('extra %s: %d chunks written, %.1f CPU-s' % (a.name, n, time.process_time() - c0))


def check_extras(run, cfg, f, Z):
    """every registered extra of a complete chunk: present, checksummed, same cells, bound to this chunk's bytes"""
    probs = []
    for name in cfg.get('extras', {}):
        out = f[:-4] + '.' + name + '.npz'
        if not complete(out):
            probs.append('%s missing or damaged' % name); continue
        E = np.load(out); m = json.loads(str(E['meta']))
        if not np.array_equal(E['id'], Z['id']) or m['chunk_sha256'] != open(f + '.sha256').read().split()[0]:
            probs.append('%s not bound to this chunk' % name)
    return probs


def cmd_validate(a):
    """the stored letters and K3 against RIG-LIE2's points (finalpts.json, read): at each case's point p of L, the proved
    lower letters 'low' (T-words, thin balls) and the all-word upper ends 'upp' at p.  For every stored cell containing p:
    containment (each stored upper end >= low at p, and k3 upper >= L) is proved-checkable; the ratios to 'upp' and to
    k3 at p are widths (FLOAT).  Negative control: the cell's letters replaced by low x 0.999 must fail containment."""
    run = os.path.abspath(a.run); cfg = cfg_load(run)
    if cfg['mode'] != 'prov':
        raise SystemExit('validate reads RIG-LIE2\'s points, which are on the provisional background')
    pts = json.load(open(a.points))
    bad = 0; nchk = 0
    for lev in levels_present(run):
        for fn in sorted(glob.glob(os.path.join(run, 'store', lname(lev), 'c?????.npz'))):
            if not complete(fn):
                continue
            Z = np.load(fn)
            for cs in cfg['cases']:
                if cs not in pts:
                    continue
                p = pts[cs]['p']; low = pts[cs]['low']; upp = pts[cs]['upp']
                inside = np.all((Z['box'][:, :, 0] <= np.array(p)) & (np.array(p) <= Z['box'][:, :, 1]), axis=1)
                for i in np.nonzero(inside)[0]:
                    nchk += 1
                    lo = dict(zip(QN, low['L'] + low['LR'] + low['H'])); up = dict(zip(QN, upp['L'] + upp['LR'] + upp['H']))
                    cont = all(Z[q][i] >= lo[q] for q in QN)
                    k3c = float(k3_case(cs, {q: Z[q][i:i + 1] for q in QN})[0][0])     # formed from the stored letters
                    if ('k3_' + cs) in Z.files and float(Z['k3_' + cs][i]) != k3c:
                        print('  stored k3_%s differs from k3b over the stored letters' % cs); bad += 1
                    ok = cont and k3c >= pts[cs]['k3_lower_T']
                    neg = {q: np.array([lo[q] * 0.999]) for q in QN}
                    kneg = float(k3_case(cs, neg)[0][0])
                    negok = kneg < pts[cs]['k3_lower_T']
                    bad += (not ok) + (not negok)
                    print('%s cell %s level %d: containment %s (k3 upper %.2f >= L %.2f: %s); widths: k3 upper / k3 at p (upp) = %.4f; '
                          'letters upper / upp: %s; negative control (low x 0.999): k3 %.2f < L: %s' % (
                              cs, Z['box'][i].tolist(), lev, 'PASS' if cont else 'FAIL', k3c, pts[cs]['k3_lower_T'],
                              k3c >= pts[cs]['k3_lower_T'], k3c / pts[cs]['k3_upper'],
                              {q: round(float(Z[q][i]) / up[q], 3) for q in QN}, kneg, negok))
    print('validate: %d cells checked, %d problems' % (nchk, bad))
    return bad


def cmd_k3at(a):
    """K3 = sup over the cover's leaf cells that may meet D^kappa of the case of k3b's upper end of k3 at (mu, theta, s_b),
    and of k3^psi at mu and at nu = mu^theta: the reader's interface (WP-H's k3^Xi, 87:9822; x^psi, x^psi_q, 9508-9523).
    mu and s_b are decimal strings (k3b.dec: Ball with 2U relative radius), theta a fraction p/q (exact dyadic or not)."""
    import k3b as KB
    from fractions import Fraction
    run = os.path.abspath(a.run); cfg = cfg_load(run)
    sb = KB.dec(a.sb); mu = KB.dec(a.mu); th = float(Fraction(a.theta))
    if float(Fraction(a.theta)) != Fraction(a.theta):
        raise SystemExit('theta must be dyadic (exact in binary64), as k3b.case_consts takes it')
    nu = mu.pow(th)
    levs = levels_present(run); _, marks = refined_marks(run, levs)
    best = dict(k3=-np.inf, psi=-np.inf, psinu=-np.inf, cells=0)
    for lev in levs:
        P, vals = read_level_store(run, lev)
        m = ~marks[lev] & P['may_' + a.case]
        if not m.any():
            continue
        L = {q: vals[q][m] for q in QN}
        args = (L['L1'], L['L2'], L['L3'], [L['LR%d' % i] for i in range(4)], [L['H%d' % i] for i in range(3)])
        with np.errstate(invalid='ignore', over='ignore'):
            up = np.asarray(KB.k3(*args, sb, nu)[0], float); ps = np.asarray(KB.k3psi(*args, sb, mu)[0], float)
            pn = np.asarray(KB.k3psi(*args, sb, nu)[0], float)
        for k, x in (('k3', up), ('psi', ps), ('psinu', pn)):
            x = np.where(np.isfinite(x), x, np.inf); best[k] = max(best[k], float(x.max()))
        best['cells'] += int(m.sum())
    dfn = os.path.join(run, 'DONE.json')
    dj = json.load(open(dfn)) if os.path.exists(dfn) else {}
    print(json.dumps(dict(case=a.case, sb=a.sb, mu=a.mu, theta=a.theta, background=cfg['background'],
                          refinement_finished=bool(dj), complete=bool(dj.get('complete', False)), hot_left=dj.get('hot'), **best)))


def cmd_verify(a):
    run = os.path.abspath(a.run); cfg = cfg_load(run)
    if cfg.get('mock'):
        print('MOCK RUN: synthetic letters for a launcher test; nothing here is an enclosure')
    bad = 0; missing = 0; summ = {cs: dict(k3=-np.inf, psi=-np.inf, psinu=-np.inf, cells=0) for cs in cfg['cases']}
    leaves = []                       # the cover: cells not refined further
    _, MARKS = refined_marks(run, levels_present(run))
    for lev in levels_present(run):
        P = load_level(run, lev)
        if P is None:
            print('level %d plan damaged' % lev); bad += 1; continue
        refined = MARKS[lev]
        nch = int(P['nchunk']); okc = 0
        for c in range(nch):
            fn = os.path.join(run, 'store', lname(lev), 'c%05d.npz' % c)
            if not os.path.exists(fn):
                missing += 1; continue
            if not complete(fn):
                print('  %s/c%05d: CHECKSUM MISMATCH' % (lname(lev), c)); bad += 1; continue
            Z = np.load(fn); ids = Z['id']; meta = json.loads(str(Z['meta']))
            ok = (meta['background'] == cfg['background'] and meta['version'] == VERSION and np.array_equal(Z['box'], P['box'][ids])
                  and all(np.all(Z[q] <= Z[q + '_raw']) and np.all(Z[q] <= P['pq'][ids, i]) for i, q in enumerate(QN)))
            if not ok:
                print('  %s/c%05d: record inconsistent with the plan or the parent' % (lname(lev), c)); bad += 1; continue
            pe = check_extras(run, cfg, fn, Z)
            if pe:
                print('  %s/c%05d: extras: %s' % (lname(lev), c, '; '.join(pe))); bad += 1; continue
            okc += 1
            lf = ~refined[ids]
            for cs in cfg['cases']:
                m = lf & Z['may_' + cs]
                if m.any():
                    k3, ps, pn = k3_case(cs, {q: Z[q] for q in QN})
                    s = summ[cs]; s['k3'] = max(s['k3'], float(k3[m].max())); s['psi'] = max(s['psi'], float(ps[m].max()))
                    s['psinu'] = max(s['psinu'], float(pn[m].max())); s['cells'] += int(m.sum())
            leaves.append(int(lf.sum()))
        print('level %d: %d cells, %d chunks, %d complete and consistent' % (lev, len(P['box']), nch, okc))
    for (i, j) in gphi_elements(cfg):
        fn = os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % (i, j))
        if not os.path.exists(fn):
            print('gphi element (%d,%d): not written' % (i, j)); missing += 1; continue
        if not complete(fn):
            print('gphi element (%d,%d): CHECKSUM MISMATCH' % (i, j)); bad += 1; continue
        Z = np.load(fn); meta = json.loads(str(Z['meta']))
        if meta['background'] != cfg['background']:
            print('gphi element (%d,%d): background differs' % (i, j)); bad += 1; continue
        print('gphi element (%d,%d): G^rho <= %s over %d cells (mu 1, |J| <= 3), %.0f CPU-s' % (i, j, meta['grho_up6'],
              int(Z['ncells']), meta['cpu_s_total']))
    done = os.path.exists(os.path.join(run, 'DONE.json'))
    if missing:
        print('%d chunk files or gphi elements not written: the summary below is over what is written' % missing)
        if done:
            print('  DONE.json is present, so they are problems'); bad += missing
    done = done and not missing
    for cs in cfg['cases']:
        s = summ[cs]
        print('case %s: over %d leaf cells meeting D^kappa: K3 <= %.6g (L %.2f, threshold %.2f), k3^psi <= %.6g, '
              'k3^psi(nu) <= %.6g%s' % (cs, s['cells'], s['k3'], cfg['lref'][cs], cfg['threshold'][cs], s['psi'], s['psinu'],
                                        '' if done else '  [run not finished: partial]'))
    print('verify: %d problems' % bad)
    return bad


# ----------------------------------------------------------------------------------------------- selftest
def cmd_selftest(a):
    import tempfile, shutil
    ok = []; T0 = time.process_time()
    def chk(name, cond):
        ok.append(bool(cond)); print('  %s %s' % ('PASS' if cond else 'FAIL', name))
    tmp = tempfile.mkdtemp(prefix='wpdst_', dir=os.environ.get('WPD_TMP', HERE))
    try:
        # 1. records: roundtrip, checksum, half-written
        fn = os.path.join(tmp, 'c.npz')
        atomic_savez(fn, x=np.arange(5.0), meta=np.array('{}'))
        chk('record roundtrip and checksum', complete(fn) and np.array_equal(np.load(fn)['x'], np.arange(5.0)))
        b = bytearray(open(fn, 'rb').read()); b[-20] ^= 1; open(fn, 'wb').write(bytes(b))
        chk('negative control: a flipped byte fails the checksum', not complete(fn))
        fn2 = os.path.join(tmp, 'd.npz'); open(fn2, 'wb').write(b'partial')
        chk('negative control: a file without its .sha256 is not complete', not complete(fn2))
        # 2. bisection on the grid, tiling
        box = np.array([[[0.0, 0.125], [-1.0, -0.875], [-1.0, -0.875]]])
        kids, par = bisect(box)
        vol = lambda B: np.prod(B[:, :, 1] - B[:, :, 0], axis=1)
        on = np.all(np.mod(kids / G24, 1) == 0)
        chk('children tile the parent on the 2^-24 grid', abs(vol(kids).sum() - vol(box)[0]) == 0 and on and len(kids) == 8)
        # R-WP-D: a tiling test that a duplicated or overlapping cell fails (the volume sum alone does not see one)
        def product_tiling(B, lo, hi):
            axes = []
            for d in range(3):
                iv_ = sorted({(float(b0), float(b1)) for b0, b1 in B[:, d, :]})
                if iv_[0][0] != lo[d] or iv_[-1][1] != hi[d] or any(iv_[k][1] != iv_[k + 1][0] for k in range(len(iv_) - 1)):
                    return False
                axes.append(iv_)
            cells = {tuple(float(z) for z in b.ravel()) for b in B}
            return len(cells) == len(B) == len(axes[0]) * len(axes[1]) * len(axes[2]) and all(
                (p[0], p[1], q[0], q[1], r[0], r[1]) in cells for p in axes[0] for q in axes[1] for r in axes[2])
        chk('R-WP-D: children are the product of contiguous halves of the parent', product_tiling(kids, box[0, :, 0], box[0, :, 1]))
        km = kids.copy(); km[1] = km[0]; km[0, 0, 1] = km[0, 0, 0] + (km[0, 0, 1] - km[0, 0, 0]) / 2
        km2 = kids.copy(); km2[1, 0] = km2[0, 0]
        chk('R-WP-D: negative control: a duplicated cell (volume kept equal or not) fails the product test',
            not product_tiling(km, box[0, :, 0], box[0, :, 1]) and not product_tiling(km2, box[0, :, 0], box[0, :, 1]))
        odd = np.array([[[0.0, 3 * G24], [0.0, 2 * G24], [0.0, 2 * G24]]])
        k2, _ = bisect(odd)
        chk('an odd grid width still bisects on the grid', np.all(np.mod(k2 / G24, 1) == 0) and abs(vol(k2).sum() - vol(odd)[0]) < 1e-30)
        try:
            bisect(np.array([[[0.0, G24], [0.0, 2 * G24], [0.0, 2 * G24]]])); r = False
        except AssertionError:
            r = True
        chk('negative control: a one-grid-step cell refuses to bisect', r)
        # 3. level 0 and flags on the provisional chart (no letters)
        for seed in (1, 2):
            cfg = dict(mode='prov', seed=seed, nt=16, ns=16, nx=16)
            D = Prov(cfg)
            B, E = D.level0()
            t0, t1 = D.t_range()
            tiles = abs(vol(B).sum() - (t1 - t0) * 4.0) < 1e-12 and np.all(np.mod(B / G24, 1) == 0)
            chk('seed %d: level 0 tiles [%.6f, %.6f] x [-1, 1]^2 on the grid, no cell straddles x = 0' % (seed, t0, t1),
                tiles and np.all((B[:, 2, 1] <= 0) | (B[:, 2, 0] >= 0)))
            chk('R-WP-D: seed %d: level 0 is the product of contiguous chains over [t0, t1] x [-1, 1]^2' % seed,
                product_tiling(B, (t0, -1.0, -1.0), (t1, 1.0, 1.0)))
            # R-WP-D: may against points.  Points of the chart in D^kappa (float, 1e-9 away from every face) must lie in a
            # cell flagged may; the same test on the upper-right corner (a mutant) must miss some.
            rng_ = np.random.default_rng(7 + seed)
            tp = rng_.uniform(t0, t1, 4000); sp = rng_.uniform(-1.0, 1.0, 4000)
            uu, vv = D.uv(tp, sp, (0, 0)); uu = np.asarray(uu.mid, float); vv = np.asarray(vv.mid, float)
            ur = B.copy(); ur[:, 0, 0] = B[:, 0, 1]; ur[:, 1, 0] = B[:, 1, 1]
            ic = np.array([np.nonzero((B[:, 0, 0] <= t_) & (t_ < B[:, 0, 1]) & (B[:, 1, 0] <= s_) & (s_ < B[:, 1, 1]) & (B[:, 2, 0] == -1.0))[0][0]
                           for t_, s_ in zip(tp, sp)])
            for cs in ('%dA' % seed, '%dS' % seed):
                us_ = USTAR[cs[1]]
                g1 = uu + 0.01 * (vv - 0.5) - us_; g2 = vv + 0.01 * (uu + 10.0) - 3.5
                inside = (g1 < -1e-9) & (g2 < -1e-9) & (uu > -10.0 + 1e-9) & (vv > 0.5 + 1e-9)
                mf = flags(D, B, E, cs)[0]; mu_ = flags(D, ur, E, cs)[0]
                chk('R-WP-D: %s: every one of %d points in D^kappa lies in a may cell; the upper-right-corner mutant misses %d'
                    % (cs, int(inside.sum()), int((inside & ~mu_[ic]).sum())), np.all(mf[ic][inside]) and np.any(inside & ~mu_[ic]))
            mA = flags(D, B, E, '%dA' % seed)[0]; mS = flags(D, B, E, '%dS' % seed)[0]
            chk('seed %d: D^kappa(D_A) cells are D^kappa(D*) cells (%d of %d; %d)' % (seed, mA.sum(), len(B), mS.sum()),
                np.all(mS[mA]) and mS.sum() > mA.sum() > 0)
        cfg = dict(mode='prov', seed=1, nt=16, ns=16, nx=16); D = Prov(cfg)
        pts = {'1A': (-0.02794, -0.315), '1S': (0.93841, -0.009)}       # RIG-LIE2's points of L (read)
        for cs, (t, s) in pts.items():
            g = lambda z: math.floor(z / G24) * G24
            pb = np.array([[[g(t), g(t) + G24], [g(s), g(s) + G24], [-1.0, -1.0 + G24]]])
            may, sure = flags(D, pb, np.zeros((1, 2), np.int64), cs)
            chk('the cell at RIG-LIE2\'s point of L for %s surely meets D^kappa' % cs, may[0] and sure[0])
        far = np.array([[[0.99, 0.99 + G24], [0.9, 0.9 + G24], [-1.0, -1.0 + G24]]])
        chk('negative control: a cell at t = 0.99 misses D^kappa(D_A)', not flags(D, far, np.zeros((1, 2), np.int64), '1A')[0][0])
        # 4. k3 from stored letters: k3b itself, monotone
        rng = np.random.default_rng(1)
        Lt = {q: rng.uniform(1, 3, 6) for q in QN}
        Lt['L2'] = np.maximum(Lt['L2'], Lt['L1']); Lt['L3'] = np.maximum(Lt['L3'], Lt['L2'])
        import k3b as KB
        SB, NU = KB.case_consts('1', 'A')
        direct = KB.k3(Lt['L1'], Lt['L2'], Lt['L3'], [Lt['LR%d' % i] for i in range(4)], [Lt['H%d' % i] for i in range(3)], SB, NU)[0]
        chk('k3 from the record equals k3b.k3 bitwise', np.array_equal(k3_case('1A', Lt)[0], np.asarray(direct, float)))
        up = dict(Lt); up['LR1'] = Lt['LR1'] * 1.5
        chk('spot check (R-WP-D label): raising Lambda^R_1 by half lowers k3 at none of six points; monotonicity is k3b\'s construction', np.all(k3_case('1A', up)[0] >= k3_case('1A', Lt)[0]))
        dn = dict(Lt); dn['H0'] = Lt['H0'] * 0.5
        chk('sensitivity (R-WP-D label, not a control of monotonicity): halving H\'_0 lowers k3 somewhere', np.any(k3_case('1A', dn)[0] < k3_case('1A', Lt)[0]))
        # 5. parent intersection and the verify check (a synthetic run)
        run = os.path.join(tmp, 'run'); os.makedirs(os.path.join(run, 'levels')); os.makedirs(os.path.join(run, 'store', 'L00'))
        cfg = dict(version=VERSION, mode='prov', seed=1, nt=16, ns=16, nx=16, K=3, N=5, words='full', chunk=4, batch=4, tol=0.08,
                   maxlev=1, background=D.digest(), engine={}, cases=['1A', '1S'], lref={'1A': LREF['1A'], '1S': LREF['1S']},
                   threshold={'1A': threshold('1A'), '1S': threshold('1S')})
        atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg).encode())
        B0 = np.array([[[g(-0.03) - 2 ** -4, g(-0.03) + 2 ** -4], [-0.375, -0.25], [-1.0, -0.875]]])
        write_level(run, 0, B0, np.zeros((1, 2), np.int64), -np.ones(1, np.int64), np.full((1, len(QN)), np.inf), cfg, D)
        parent = {q: np.array([2.0]) for q in QN}
        rec = dict(box=B0, elem=np.zeros((1, 2), np.int64), id=np.array([0]), parent=np.array([-1]), meta=np.array(json.dumps(
            dict(version=VERSION, background=cfg['background']))))
        for q in QN:
            rec[q] = parent[q]; rec[q + '_raw'] = parent[q]
        for cs in cfg['cases']:
            rec['may_' + cs], rec['sure_' + cs] = flags(D, B0, np.zeros((1, 2), np.int64), cs)
        atomic_savez(os.path.join(run, 'store', 'L00', 'c00000.npz'), **rec)
        Pk, pidx = bisect(B0)
        pq = np.full((8, len(QN)), 2.0)
        write_level(run, 1, Pk, np.zeros((8, 2), np.int64), pidx, pq, cfg, D)
        P1 = load_level(run, 1)
        rawv = rng.uniform(1.5, 2.5, 8)
        good = dict(box=P1['box'], elem=P1['elem'], id=np.arange(8), parent=P1['parent'],
                    meta=np.array(json.dumps(dict(version=VERSION, background=cfg['background']))))
        for i, q in enumerate(QN):
            good[q + '_raw'] = rawv; good[q] = np.minimum(rawv, P1['pq'][:, i])
        for cs in cfg['cases']:
            good['may_' + cs] = P1['may_' + cs]; good['sure_' + cs] = P1['sure_' + cs]
        chunks = sorted(set(P1['chunk'].tolist()))
        def put(recd):
            for c in chunks:
                m = P1['chunk'] == c
                atomic_savez(os.path.join(run, 'store', 'L01', 'c%05d.npz' % c),
                             **{k: (v[m] if (isinstance(v, np.ndarray) and v.ndim and len(v) == 8) else v) for k, v in recd.items()})
        os.makedirs(os.path.join(run, 'store', 'L01'), exist_ok=True)
        put(good)
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            nb = cmd_verify(type('A', (), {'run': run}))
        chk('children intersected with the parent pass verify (%d raw values above the parent clipped)' % (rawv > 2).sum(),
            nb == 0 and (rawv > 2).any())
        badr = dict(good)
        for q in QN:
            badr[q] = rawv                                  # mutant: no intersection
        put(badr)
        with contextlib.redirect_stdout(io.StringIO()):
            nb = cmd_verify(type('A', (), {'run': run}))
        chk('negative control: children NOT intersected with the parent fail verify (%d chunks)' % nb, nb > 0)
        put(good)
        fnc = os.path.join(run, 'store', 'L01', 'c%05d.npz' % chunks[0])
        bb = bytearray(open(fnc, 'rb').read()); bb[100] ^= 4; open(fnc, 'wb').write(bytes(bb))
        with contextlib.redirect_stdout(io.StringIO()):
            nb = cmd_verify(type('A', (), {'run': run}))
        chk('negative control: a damaged chunk fails verify', nb > 0)
        put(good)
        # k3at at k3b.CASES' constants of (1, D_A) equals the max of k3_case over the leaves that may meet D^kappa
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cmd_k3at(type('A', (), {'run': run, 'case': '1A', 'sb': '1e-4', 'mu': '1e-5', 'theta': '11/16'}))
        got = json.loads(buf.getvalue())
        P1v = {q: good[q] for q in QN}
        want = float(np.max(k3_case('1A', P1v)[0][P1['may_1A']]))
        chk('k3at at the case constants reproduces k3b on the leaves (%.6g)' % got['k3'], got['k3'] == want and got['cells'] == int(P1['may_1A'].sum()))
        # a further quantity added without redoing the letters (addq), checked by verify; negative control: rewritten chunk
        modf = os.path.join(tmp, 'xq.py')
        open(modf, 'w').write('def f(bg, box, elem, jets):\n    return {"w_up": box[:, 0, 1] - box[:, 0, 0]}\n')
        with contextlib.redirect_stdout(io.StringIO()):
            cmd_addq(type('A', (), {'run': run, 'name': 'xq', 'module': modf, 'func': 'f'}))
            nb = cmd_verify(type('A', (), {'run': run}))
        E0 = np.load(os.path.join(run, 'store', 'L01', 'c%05d.xq.npz' % chunks[0]))
        chk('addq: a further per-cell quantity written beside every chunk passes verify', nb == 0 and len(E0['w_up']) == len(E0['id']))
        put(dict(good, meta=np.array(json.dumps(dict(version=VERSION, background=cfg['background'], rewritten=1)))))
        with contextlib.redirect_stdout(io.StringIO()):
            nb = cmd_verify(type('A', (), {'run': run}))
        chk('negative control: an extra no longer bound to its (rewritten) chunk fails verify', nb > 0)
        atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg).encode())
        for f_ in glob.glob(os.path.join(run, 'store', 'L01', '*.xq.npz*')):
            os.remove(f_)
        put(good)
        # validate against a synthetic point: containment, and the negative control inside it
        ip = int(np.nonzero(P1['may_1A'])[0][0]); bx_ = P1['box'][ip]
        pfile = os.path.join(tmp, 'pts.json')
        lowv = [float(good[q][ip]) * 0.5 for q in QN]
        json.dump({'1A': dict(p=[float(0.5 * (bx_[k, 0] + bx_[k, 1])) for k in range(3)], low=dict(L=lowv[:3], LR=lowv[3:7], H=lowv[7:]),
                              upp=dict(L=lowv[:3], LR=lowv[3:7], H=lowv[7:]), k3_lower_T=float(k3_case('1A', {q: np.array([v]) for q, v in zip(QN, lowv)})[0][0]),
                              k3_upper=1.0)}, open(pfile, 'w'))
        with contextlib.redirect_stdout(io.StringIO()):
            nb = cmd_validate(type('A', (), {'run': run, 'points': pfile}))
        chk('validate: stored letters contain a point\'s lower letters', nb == 0)
        lowv2 = [float(good[q][ip]) * 1.5 for q in QN]
        json.dump({'1A': dict(p=[float(0.5 * (bx_[k, 0] + bx_[k, 1])) for k in range(3)], low=dict(L=lowv2[:3], LR=lowv2[3:7], H=lowv2[7:]),
                              upp=dict(L=lowv2[:3], LR=lowv2[3:7], H=lowv2[7:]), k3_lower_T=1e300, k3_upper=1.0)}, open(pfile, 'w'))
        with contextlib.redirect_stdout(io.StringIO()):
            nb = cmd_validate(type('A', (), {'run': run, 'points': pfile}))
        chk('negative control: lower letters above the stored upper ends fail validate', nb > 0)
        cfg2 = dict(cfg); cfg2['lref'] = {'1A': 0.01, '1S': 0.01}; cfg2['maxlev'] = 5          # every leaf hot
        atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg2).encode())
        with contextlib.redirect_stdout(io.StringIO()):
            cmd_refine(type('A', (), {'run': run, 'lev': '1'}))
        P2 = load_level(run, 2)
        chk('refine takes the hot leaves of level 1, the only level with leaves here (R-WP-D label): %d children, all of level-1 parents' % len(P2['box']),
            P2 is not None and np.all(P2['plev'] == 1) and len(P2['box']) <= 64 and len(P2['box']) > 0
            and np.all(P2['pq'] <= 2.0))
        cfg2['tol'] = 'thr'
        atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(cfg2).encode())
        os.remove(os.path.join(run, 'levels', 'L02.npz')); os.remove(os.path.join(run, 'levels', 'L02.npz.sha256'))
        with contextlib.redirect_stdout(io.StringIO()):
            cmd_refine(type('A', (), {'run': run, 'lev': '1'}))
        chk('negative control: under the threshold rule the same leaves are not hot (DONE, no level 2)',
            os.path.exists(os.path.join(run, 'DONE.json')) and not os.path.exists(os.path.join(run, 'levels', 'L02.npz')))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print('selftest: %d of %d passed, %.1f CPU-s' % (sum(ok), len(ok), time.process_time() - T0))
    return 0 if all(ok) else 1


# ----------------------------------------------------------------------------------------------- main
if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description='WP-D jets pass')
    sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('init'); p.add_argument('run'); p.add_argument('--mode', choices=['prov', 'prod'], required=True)
    p.add_argument('--seed', type=int, default=1); p.add_argument('--nt', type=int, default=16); p.add_argument('--ns', type=int, default=16)
    p.add_argument('--nx', type=int, default=16); p.add_argument('--K', type=int, default=3); p.add_argument('--chunk', type=int, default=64)
    p.add_argument('--batch', type=int, default=64); p.add_argument('--tol', default='thr')
    p.add_argument('--maxlev', type=int, default=5); p.add_argument('--lref', type=float, default=None)
    p.add_argument('--keep-jets', action='store_true', help='also keep each batch\'s background jets (48 kB per cell, measured on tB2)')
    p.add_argument('--mock', action='store_true', help='launcher test: synthetic letters (no engine), marked MOCK everywhere')
    p.add_argument('--case', default='1A'); p.add_argument('--case-dir'); p.add_argument('--cfg'); p.add_argument('--layout', default='1A')
    p.add_argument('--elements', default=''); p.add_argument('--ht', type=float, default=2.0 ** -4)
    p.add_argument('--hs', type=float, default=2.0 ** -4); p.add_argument('--hx', type=float, default=2.0 ** -4)
    p.add_argument('--chart', default='global', choices=['global', 'element'])
    p.add_argument('--no-gphi', action='store_true'); p.add_argument('--gphi-batch', type=int, default=8)
    p.add_argument('--gphi-grid', default='', help='tests only: nt,ns,nxh of the G^rho cells (default: PHI-C\'s widths)')
    p = sp.add_parser('next'); p.add_argument('run'); p.add_argument('wid', nargs='?', default='0')
    p = sp.add_parser('work'); p.add_argument('run'); p.add_argument('lev'); p.add_argument('chunk'); p.add_argument('--batch', type=int, default=0)
    p = sp.add_parser('refine'); p.add_argument('run'); p.add_argument('lev')
    p = sp.add_parser('retol'); p.add_argument('run'); p.add_argument('tol'); p.add_argument('--maxlev', type=int, default=0)
    p = sp.add_parser('gphi'); p.add_argument('run'); p.add_argument('i', type=int); p.add_argument('j', type=int)
    p.add_argument('--pilot', type=int, default=0); p.add_argument('--grid', default=''); p.add_argument('--batch', type=int, default=0)
    p = sp.add_parser('verify'); p.add_argument('run')
    p = sp.add_parser('k3at'); p.add_argument('run'); p.add_argument('case'); p.add_argument('--sb', required=True)
    p.add_argument('--mu', required=True); p.add_argument('--theta', required=True)
    p = sp.add_parser('validate'); p.add_argument('run'); p.add_argument('--points', default=os.path.join(HERE, 'ref', 'finalpts.json'))
    p = sp.add_parser('progress'); p.add_argument('run')
    p = sp.add_parser('addq'); p.add_argument('run'); p.add_argument('name'); p.add_argument('module'); p.add_argument('func')
    p = sp.add_parser('selftest')
    a = ap.parse_args()
    if a.cmd == 'init': cmd_init(a)
    elif a.cmd == 'next': cmd_next(a)
    elif a.cmd == 'work': cmd_work(a)
    elif a.cmd == 'refine': cmd_refine(a)
    elif a.cmd == 'retol': cmd_retol(a)
    elif a.cmd == 'gphi': cmd_gphi(os.path.abspath(a.run), a.i, a.j, a.pilot, [int(q) for q in a.grid.split(',')] if a.grid else None, a.batch)
    elif a.cmd == 'verify': sys.exit(1 if cmd_verify(a) else 0)
    elif a.cmd == 'k3at': cmd_k3at(a)
    elif a.cmd == 'validate': sys.exit(1 if cmd_validate(a) else 0)
    elif a.cmd == 'progress': cmd_progress(a)
    elif a.cmd == 'addq': cmd_addq(a)
    elif a.cmd == 'selftest': sys.exit(cmd_selftest(a))
