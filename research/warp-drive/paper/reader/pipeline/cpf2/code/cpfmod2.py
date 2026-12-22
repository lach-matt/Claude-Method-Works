"""WP-CPF2: addq function for WP-D's store (wpd.py addq RUN NAME cpfmod2.py F), the revision of cpfmod.py 58dc59e4.

  F    F_m_p, F_m_m, F_m_par, F_m_0 (F_(m,kappa) of def:tl5-hfxi-terms), FD_m (F^D_m of lem:tl5-hfxi-couplings (c)) and
       FY_m (= F_m_0) for m = 0..WPCPF_MMAX, by the fast point route (cpfq.py: the same enclosures as cpfp.py, computed
       on one word per orbit of the two reflections, see the WP-CPF2 report sec. 2)

Every quantity Q is written twice: Q_raw, the outward upper end on the cell, and Q = min(Q_raw, Q of the parent), the
parent's value read from the parent chunk's sidecar of the same NAME (WPE-K Lemma 3).  Settings (environment):
  WPCPF_RUN, WPCPF_NAME   required: the store and the NAME given to addq
  WPCPF_MMAX              0..3 (default 3): the largest m computed on a leaf
  WPCPF_IMAX              -1..WPCPF_MMAX (default WPCPF_MMAX): the largest m computed on an interior cell, one that is
                          the parent of a cell of the store's level plans when its chunk is processed; for m above it
                          Q_raw = +inf, so Q = the parent's Q (or +inf).  A reader that takes the store's leaves never
                          reads an interior cell (refinement only adds cells, so an interior cell stays interior), and
                          the meet with a parent of +inf is the child's own Q_raw.  Before the next level's plan exists
                          every cell is a leaf and is computed in full.
  WPCPF_SPLIT             'none' (default) or 'aS,aT,MS,MAXSUB[,VMAX[,aX]]': on a leaf whose lower sigma end lies at
                          v < VMAX (default: every leaf), for m <= MS, also the largest of the upper ends over sub-boxes
                          of half-width <= 2^-aS in sigma and <= 2^-aT in t, and <= 2^-aX in x on a leaf with an end at
                          the axis x = -1 or +1 when aX is given (cpfsplit.py; at most MAXSUB sub-boxes, a power of 2
                          per axis); Q_raw is the smaller of that and the leaf's own
  WPCPF_BATCH             default 8, capped by CAP (cells per batch by the largest m; memory measured)
  WPCPF_MEMCAP_MB         default 2400: memguard stops the process (exit 86; wpd.py writes each sidecar atomically)
WPCPF_FINE (cpfmod's setting) is refused.  The module refuses at import, before addq registers NAME in config.json:
missing or inconsistent environment, a function other than F, the engine (and the wpd.py that runs it) against the
store's record, every sidecar of NAME already written against these settings, and the store's structure (level plans,
chunks, parents) as F would meet it, including the parent sidecars that already exist.  Left to run time: memory
(memguard), and a store that changes while addq runs (the same checks are repeated there)."""
import os, sys, json, time, glob, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import hashlib
PIN = {'cpfq.py': 'fa8bf462b6c6d4310d7a1d4876071366', 'cpfsplit.py': 'f6bb0f21fe10b9895be3e0060f365310', 'cpf.py': '5e7a0f5502ff7c974ad170e4b03e255a', 'cpfp.py': '9de73e4352568cd1b2dd7616399e7a0f', 'cpl.py': '39db23ad7f7c34be9c487ed82f1c7a49', 'memguard.py': 'fa2c8e7de65b39ace38b8f8538b74902', 'elements.py': '3540b16cd52a1c73b45d519331961795', 'elemfile.py': '6150d0c5643e2d2feeed1332c9ac3c74', 'phic.py': '22124672fdf976e7f4e34412b41f5f84', 'prodbg.py': '0cb8e30eaf989b55a3b7b0cb1e7dcd11', 'g0/jets.py': 'bd4c1e8aea3986c97ed7aa17947655d3', 'g0/sources.py': '44b8cb1b30ab00905fc0fb41abec94b1', 'g0/appC2_R528_264_40_48.npz': '793bdecf317ae033a859a00e69dad856', 'g0/appC_R528_264_40_48.npz': '078cdcaba5de7993406768c5b6d74859', 'ref/final3_s1.json': '4207c2a640f7a7439870bf61224c3f10', 'ref/final3_s2.json': '8435ce31357ced38a38403f565de65b7', 'eng/ball.py': '379625b6eb9f57ac736cd8fc5f3f0c2c', 'eng/bjet.py': 'b574e018269deee28f1b87ed257d2ad0', 'eng/cells.py': '981202bf6971af4c3b59dc7d11bea68e', 'eng/cells3.py': 'efc7b11c460d82196c18c87707a5fb81', 'eng/che.py': '1ceccc224f4c57463fbf033201bf41d4', 'eng/k3b.py': 'e1793a7905cfffa8127a786621322d67', 'eng/letters.py': 'acf54306059c9ff850b4244bed010233', 'eng/tm.py': 'fce63af4967b3a82170c8e559fdd6b23', 'eng/tmk.py': '2e5430af5691b58f4daf3991910caea9'}                                     # filled by pinf2.py: relative path -> md5 of every file the computation reads
WPD_OK = {'1477e3e67e2d9cec31da0fd2adf4995b': 'wpd.py v1 (WP-D)', 'c0bb1c5ac64fe0086fdba0b50f4e2675': 'wpd.py with the WP-L4 patch', '15288c29076a7b9c0b2d9ab6a8e4c9fb': 'wpd.py v1 with the WP-GF hooks', '042da6c7cdcf7400e995ce37e05b01c0': 'wpd.py with the WP-L4 patch and the WP-GF hooks'}
WPD_GF = {'15288c29076a7b9c0b2d9ab6a8e4c9fb', '042da6c7cdcf7400e995ce37e05b01c0'}   # the two of WPD_OK with WP-GF's hooks
GF_JETS = '1e5294a6cd539fb42718318bf71e1f88'      # gf/gffix.py, which those install as cell_jets (sidecar meta gf_md5)


def _md5(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def _pin_check():
    if not PIN:
        raise SystemExit('cpfmod2: PIN is empty (run pinf2.py on the final code)')
    for rel, want in PIN.items():
        got = _md5(os.path.join(HERE, rel))
        if got != want:
            raise SystemExit('cpfmod2: %s has md5 %s, pinned %s; this module does not vouch for it' % (rel, got, want))
_pin_check()

KAPPA = ('p', 'm', 'par', '0')
CAP = {0: 8, 1: 1, 2: 1, 3: 1}                # cells per batch by the largest m computed (CPU and memory, measured: report sec. 6)


def _settings():
    if 'WPCPF_FINE' in os.environ:
        raise SystemExit('cpfmod2: WPCPF_FINE is cpfmod\'s setting; this module takes WPCPF_IMAX (unset WPCPF_FINE)')
    try:
        mmax = int(os.environ.get('WPCPF_MMAX', '3'))
        imax = int(os.environ.get('WPCPF_IMAX', str(mmax)))
        batch = int(os.environ.get('WPCPF_BATCH', '8'))
        sp = os.environ.get('WPCPF_SPLIT', 'none').strip()
        split = None if sp in ('', 'none') else tuple(float(v) for v in sp.split(','))
        if split is not None and len(split) == 4:
            split = split + (math.inf,)
        if split is not None and len(split) == 5:
            split = split + (-1.0,)                          # aX = -1: no x cut
    except ValueError:
        raise SystemExit('cpfmod2: WPCPF_MMAX, WPCPF_IMAX, WPCPF_BATCH must be integers, WPCPF_SPLIT none or '
                         'aS,aT,MS,MAXSUB[,VMAX[,aX]]')
    if not (0 <= mmax <= 3) or not (-1 <= imax <= mmax) or batch < 1:
        raise SystemExit('cpfmod2: WPCPF_MMAX must be 0..3, WPCPF_IMAX -1..WPCPF_MMAX, WPCPF_BATCH >= 1')
    if split is not None:
        if len(split) != 6 or not (0 <= split[0] <= 30 and 0 <= split[1] <= 30) or split[2] != int(split[2]) \
                or not (0 <= split[2] <= mmax) or split[3] != int(split[3]) or not (1 <= split[3] <= 4096) \
                or math.isnan(split[4]) or not (split[5] == -1 or 0 <= split[5] <= 30):
            raise SystemExit('cpfmod2: WPCPF_SPLIT must be aS,aT,MS,MAXSUB[,VMAX[,aX]] with 0 <= aS, aT, aX <= 30, '
                             '0 <= MS <= WPCPF_MMAX, 1 <= MAXSUB <= 4096')
    return dict(mmax=mmax, imax=imax, batch=batch, split=split)


def _svec(st):
    """the settings a sidecar records (and a resume must match): mmax, imax, aS, aT, MS, MAXSUB, VMAX, aX (none: 0, 0, -1,
    1, 0, -1; aX = -1: no x cut)"""
    s = st['split'] or (0.0, 0.0, -1.0, 1.0, 0.0, -1.0)
    return dict(cpf_mmax=float(st['mmax']), cpf_imax=float(st['imax']), cpf_split_aS=float(s[0]), cpf_split_aT=float(s[1]),
                cpf_split_m=float(s[2]), cpf_split_max=float(s[3]), cpf_split_vmax=float(s[4]), cpf_split_aX=float(s[5]))


def _wpd_running():
    """loaded by addq (as wpd_extra_NAME): the script that runs this process, whatever its file is called (sys.argv[0]
    under wpd.py or vm.py; R-WP-CPF2: a copy of wpd.py under another name was not checked); otherwise None"""
    if not __name__.startswith('wpd_extra_'):
        return None
    for f in (sys.argv[0] if sys.argv else None, getattr(sys.modules.get('__main__'), '__file__', None)):
        if f and os.path.isfile(f):
            return os.path.abspath(f)
    return None


def _engine_check(cfg):
    """the engine modules loaded from HERE or already loaded by wpd.py must be the store's record; the wpd.py that runs
    this process must be the store's recorded wpd.py or one of WPD_OK (R-WP-CPF n9)"""
    eng = cfg.get('engine', {})
    if isinstance(eng, list):
        raise SystemExit('cpfmod2: the store records its engine without md5s; cannot check it')
    for rel, want in eng.items():
        if rel.startswith('code/'):
            fn = os.path.join(HERE, rel[5:])
            got = _md5(fn) if os.path.exists(fn) else None
            if got != want:
                raise SystemExit('cpfmod2: %s here has md5 %s, the store records %s' % (rel[5:], got, want))
    recs = {rel[5:]: want for rel, want in eng.items() if rel.startswith('code/')}
    for mname, m in list(sys.modules.items()):
        f = getattr(m, '__file__', None)
        if not f:
            continue
        f = os.path.abspath(f)
        for rel, want in recs.items():
            if f.endswith(os.sep + 'code' + os.sep + rel) or f == os.path.join(HERE, rel):
                got = _md5(f)
                if got != want:
                    raise SystemExit('cpfmod2: loaded module %s (%s) has md5 %s, the store records %s' % (mname, f, got, want))
    w = _wpd_running()
    if w is None and __name__.startswith('wpd_extra_'):
        raise SystemExit('cpfmod2: cannot identify the wpd.py running this addq (sys.argv[0] is %r)' % (sys.argv[:1],))
    if w is not None:
        got = _md5(w)
        if got != eng.get('wpd.py') and got not in WPD_OK:
            raise SystemExit('cpfmod2: the wpd.py running (%s, md5 %s) is neither the store\'s record (%s) nor one of %s'
                             % (w, got, eng.get('wpd.py'), sorted(WPD_OK)))
    return w


def _complete(fn):
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0]


SELF_MD5 = _md5(os.path.abspath(__file__))


def _bound_problems(run, name, cfg, E, pl, pch, st):
    """why the sidecar E of chunk (pl, pch) is not this module's work on that chunk as it now stands under settings st"""
    m = json.loads(str(E['meta']))
    chunk = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.npz' % pch)
    want = dict(name=name, module_md5=SELF_MD5, background=cfg['background'],
                chunk_sha256=open(chunk + '.sha256').read().split()[0] if _complete(chunk) else None)
    bad = [k for k in want if m.get(k) != want[k] or want[k] is None]
    for k, v in _svec(st).items():
        if k not in E.files or float(E[k][0]) != v or not np.all(E[k] == v):
            bad.append('settings (%s)' % k)
            break
    return bad


def _settings_check(run, name, cfg, st):
    """every sidecar of NAME already in the store (R-WP-CPF n9: not only the first) is bound and carries these settings"""
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.%s.npz' % name))):
        if not _complete(f):
            continue
        E = np.load(f)
        pl = int(os.path.basename(os.path.dirname(f))[1:]); pch = int(os.path.basename(f)[1:6])
        bad = _bound_problems(run, name, cfg, E, pl, pch, st)
        if bad:
            raise SystemExit('cpfmod2: %s is not this module\'s work under these settings (%s); a resume must use the '
                             'settings it was written with' % (f, ', '.join(bad)))


# ------------------------------------------------------------------ the store's structure
_LEV = {}


def _levels(run, reload=False):
    if reload or run not in _LEV:
        _LEV[run] = {}
    d = _LEV[run]
    lv = sorted(int(os.path.basename(f)[1:3]) for f in glob.glob(os.path.join(run, 'levels', 'L??.npz')))
    for L in lv:
        if L not in d:
            Z = np.load(os.path.join(run, 'levels', 'L%02d.npz' % L))
            key = {Z['box'][i].tobytes() + Z['elem'][i].tobytes(): i for i in range(len(Z['box']))}
            plev = Z['plev'] if 'plev' in Z.files else np.full(len(Z['box']), L - 1)
            d[L] = dict(box=Z['box'], elem=Z['elem'], parent=Z['parent'], plev=plev, chunk=Z['chunk'], key=key)
    return d


def _parents_of(d):
    """{(level, index)} of every cell that is some cell's parent in the level plans"""
    s = set()
    for L, Z in d.items():
        for p, pl in zip(Z['parent'].tolist(), Z['plev'].tolist()):
            if p >= 0:
                s.add((int(pl), int(p)))
    return s


def _plan_problems(d):
    """level 0 has no parent; every other cell's parent exists, has the same element and contains it"""
    probs = []
    for L, Z in d.items():
        par, pl = Z['parent'], Z['plev']
        if L == 0 and np.any(par >= 0):
            probs.append('a level-0 cell has a parent')
        for i in np.nonzero(par >= 0)[0]:
            P = d.get(int(pl[i]))
            if P is None or int(par[i]) >= len(P['box']):
                probs.append('L%d cell %d: parent (%d, %d) not in the plans' % (L, i, pl[i], par[i])); continue
            pb, cb = P['box'][int(par[i])], Z['box'][i]
            if not (np.all(pb[:, 0] <= cb[:, 0]) and np.all(cb[:, 1] <= pb[:, 1])):
                probs.append('L%d cell %d: parent does not contain child' % (L, i))
            if not np.array_equal(P['elem'][int(par[i])], Z['elem'][i]):
                probs.append('L%d cell %d: parent in another element' % (L, i))
        if len(probs) > 5:
            break
    return probs


def locate(run, boxes, elems):
    """the level of the chunk and, per cell, its index in the level plan and (parent index, parent level, parent chunk)"""
    for attempt in (0, 1):
        d = _levels(run, reload=attempt == 1)
        for L, Z in d.items():
            ids = [Z['key'].get(np.asarray(b, float).tobytes() + np.asarray(e).tobytes()) for b, e in zip(boxes, elems)]
            if all(i is not None for i in ids):
                out = []
                for i in ids:
                    p = int(Z['parent'][i])
                    if p < 0:
                        out.append(None)
                    else:
                        pl = int(Z['plev'][i]); P = d[pl]
                        if not (np.all(P['box'][p][:, 0] <= Z['box'][i][:, 0]) and np.all(Z['box'][i][:, 1] <= P['box'][p][:, 1])):
                            raise SystemExit('cpfmod2: parent does not contain child')
                        out.append((p, pl, int(P['chunk'][p])))
                return L, ids, out
    raise SystemExit('cpfmod2: the chunk\'s boxes are not cells of any level of %s' % run)


def _precheck(run, name, cfg, st):
    """at import (before addq registers NAME): everything F would refuse at run time on the store as it now stands"""
    d = _levels(run, reload=True)
    probs = _plan_problems(d)
    pending = []
    for L in sorted(d):
        for f in sorted(glob.glob(os.path.join(run, 'store', 'L%02d' % L, 'c?????.npz'))):
            if not _complete(f):
                continue
            Z = np.load(f)
            el = np.asarray(Z['elem'])
            if len(el) and not np.all(el == el[0]):
                probs.append('%s spans two elements' % f)
            ids = [d[L]['key'].get(np.asarray(b, float).tobytes() + np.asarray(e).tobytes()) for b, e in zip(Z['box'], el)]
            if any(i is None for i in ids):
                probs.append('%s: boxes that are not cells of level %d' % (f, L)); continue
            if not _complete(f[:-4] + '.' + name + '.npz'):
                pending.append((L, f, ids))
    for L, f, ids in pending:
        for i in ids:
            p = int(d[L]['parent'][i])
            if p < 0:
                continue
            pl = int(d[L]['plev'][i]); pch = int(d[pl]['chunk'][p])
            pf = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.npz' % pch)
            if not _complete(pf):
                probs.append('%s: parent chunk %s is not complete (its sidecar cannot be written first)' % (f, pf)); break
    if probs:
        raise SystemExit('cpfmod2: the store is not as F needs it: ' + '; '.join(probs[:5]))


def _ctx():
    run = os.environ.get('WPCPF_RUN'); name = os.environ.get('WPCPF_NAME')
    if not run or not name:
        raise SystemExit('cpfmod2: set WPCPF_RUN to the store and WPCPF_NAME to the addq NAME (child-parent intersection)')
    run = os.path.abspath(run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    if name not in cfg.get('extras', {}):
        raise SystemExit('cpfmod2: WPCPF_NAME=%s is not the extra being added to %s' % (name, run))
    w = _engine_check(cfg)
    return run, name, cfg, w


if __name__.startswith('wpd_extra_'):
    # loaded by wpd.py addq, which registers NAME in config.json right after this import and before any chunk, and
    # refuses a second md5 under that NAME for good: refuse here, before that write, everything F would refuse after
    _run, _name = os.environ.get('WPCPF_RUN'), os.environ.get('WPCPF_NAME')
    if not _run or not _name:
        raise SystemExit('cpfmod2: set WPCPF_RUN to the store and WPCPF_NAME to the addq NAME (child-parent intersection)')
    if __name__ != 'wpd_extra_' + _name:
        raise SystemExit('cpfmod2: WPCPF_NAME=%s but addq is adding %s' % (_name, __name__[len('wpd_extra_'):]))
    if len(sys.argv) > 2 and sys.argv[1] == 'addq' and os.path.abspath(sys.argv[2]) != os.path.abspath(_run):
        raise SystemExit('cpfmod2: WPCPF_RUN=%s but addq is adding to %s' % (_run, sys.argv[2]))
    if len(sys.argv) > 5 and sys.argv[1] == 'addq' and sys.argv[5] != 'F':
        raise SystemExit('cpfmod2: the function is F, not %s' % sys.argv[5])
    _st = _settings()
    _cfg = json.load(open(os.path.join(os.path.abspath(_run), 'config.json')))
    _engine_check(_cfg)
    _settings_check(os.path.abspath(_run), _name, _cfg, _st)
    _precheck(os.path.abspath(_run), _name, _cfg, _st)

import memguard, cpl, cpfq, cpfsplit
import tmk as TK


def meet(q_raw, q_parent):
    """the child's value: min(Q_raw, Q_parent), a non-finite or NaN Q_raw counting as +inf (no information)"""
    q = float(q_raw)
    if not math.isfinite(q):
        q = math.inf
    return min(q, float(q_parent))


def intersect(run, name, cfg, raw, par, st):
    """Q = meet(Q_raw, Q_parent), Q_parent read from the parent chunk's sidecar, which must be bound"""
    out = {}
    cache = {}
    for k, v in raw.items():
        q = np.array(v, float)
        q[~np.isfinite(q)] = np.inf
        out[k + '_raw'] = q.copy()
        for c, pp in enumerate(par):
            if pp is None:
                continue
            p, pl, pch = pp
            fn = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.%s.npz' % (pch, name))
            if fn not in cache:
                if not _complete(fn):
                    raise SystemExit('cpfmod2: parent sidecar %s missing (addq walks levels in order; was it interrupted?)' % fn)
                E = np.load(fn)
                bad = _bound_problems(run, name, cfg, E, pl, pch, st)
                if bad:
                    raise SystemExit('cpfmod2: parent sidecar %s is not bound to this module and chunk (%s)' % (fn, ', '.join(bad)))
                cache[fn] = (dict(zip(E['id'].tolist(), range(len(E['id'])))), E)
            ix, E = cache[fn]
            q[c] = meet(q[c], E[k][ix[p]])
        out[k] = q
    return out


def names(mmax):
    ks = []
    for m in range(mmax + 1):
        ks += ['F_%d_%s' % (m, k) for k in KAPPA] + ['FD_%d' % m, 'FY_%d' % m]
    return ks


def _compute(bg, boxes, mmax, batch):
    """{name: (n,)} for m <= mmax by cpfq.cell_F; a batch that raises is halved, a single cell that still raises is +inf"""
    n = len(boxes)
    res = {k: np.full(n, np.inf) for k in names(mmax)}
    def put(ids, o):
        for m in range(mmax + 1):
            o['FY_%d' % m] = o['F_%d_0' % m]
        if set(o) != set(res):
            raise SystemExit('cpfmod2: names differ from cpfq.py\'s')
        for k, v in o.items():
            v = np.asarray(v, float)
            res[k][ids] = np.where(np.isfinite(v), v, np.inf)
    def go(ids):
        try:
            put(ids, cpfq.cell_F(bg, boxes[ids], mmax=mmax, batch=len(ids), want_FD=True))
        except (AssertionError, FloatingPointError, ValueError, ZeroDivisionError, OverflowError) as e:
            if len(ids) == 1:
                sys.stderr.write('cpfmod2: cell failed (%s); written as +inf\n' % e)
                return
            h = len(ids) // 2
            go(ids[:h]); go(ids[h:])
    batch = min(batch, CAP[mmax])
    for b0 in range(0, n, batch):
        go(np.arange(b0, min(n, b0 + batch)))
    return res


def F(bg, boxes, elems, jets):
    """F_m_k, FD_m, FY_m for m <= WPCPF_MMAX (m <= WPCPF_IMAX on interior cells; the split on leaves); jets are not used"""
    run, name, cfg, wpd = _ctx()
    st = _settings()
    TK.set_order(cfg['K'])
    boxes = np.asarray(boxes, float)
    el = np.asarray(elems)
    if len(el) and not np.all(el == el[0]):
        raise SystemExit('cpfmod2: a chunk spans two elements; addq passes the first element\'s background only')
    L, ids, par = locate(run, boxes, elems)
    if L == 0 and any(p is not None for p in par):
        raise SystemExit('cpfmod2: a level-0 cell has a parent')
    n = len(boxes)
    parents = _parents_of(_levels(run, reload=True))
    inter = np.array([(L, int(i)) in parents for i in ids], bool)
    mhere = np.where(inter, st['imax'], st['mmax'])
    c0 = time.process_time()
    raw = {k: np.full(n, np.inf) for k in names(st['mmax'])}
    for mh in sorted(set(mhere.tolist())):
        if mh < 0:
            continue
        sel = np.nonzero(mhere == mh)[0]
        r = _compute(bg, boxes[sel], mh, st['batch'])
        for k, v in r.items():
            raw[k][sel] = v
    ns = np.ones(n, int); nt = np.ones(n, int); nx = np.ones(n, int)
    if st['split'] is not None:
        aS, aT, ms, mx, vmax, aX = st['split']
        win = cpfsplit.vlow(boxes, el, cfg['mode']) < vmax
        if aX < 0:
            cs, ct = cpfsplit.counts(boxes, aS, aT, int(mx), win=win); cx = np.ones(n, int)
        else:
            cs, ct, cx = cpfsplit.counts(boxes, aS, aT, int(mx), win=win, aX=aX)
        leaf = ~inter
        ns[leaf], nt[leaf], nx[leaf] = cs[leaf], ct[leaf], cx[leaf]
        sel = np.nonzero(leaf & (ns * nt * nx > 1))[0]
        if len(sel):
            sm, _ = cpfsplit.split_max(lambda sb: _compute(bg, sb, int(ms), st['batch']), boxes[sel], ns[sel], nt[sel],
                                       nx[sel])
            for k, v in sm.items():
                raw[k][sel] = np.minimum(raw[k][sel], v)            # two upper ends of the same quantity: the smaller
    out = intersect(run, name, cfg, raw, par, st)
    out['cpf_cpu'] = np.full(n, (time.process_time() - c0) / n)
    for k, v in _svec(st).items():
        out[k] = np.full(n, v)
    out['cpf_mhere'] = mhere.astype(float)
    out['cpf_interior'] = inter.astype(float)
    out['cpf_level'] = np.full(n, float(L))
    out['cpf_ns'] = ns.astype(float); out['cpf_nt'] = nt.astype(float); out['cpf_nx'] = nx.astype(float)
    out['cpf_wpd'] = np.full(n, float(int(_md5(wpd)[:12], 16)) if wpd else -1.0)
    return out
