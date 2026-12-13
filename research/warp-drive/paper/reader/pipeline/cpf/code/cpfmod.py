"""WP-CPF: addq function for WP-D's store (wpd.py addq RUN NAME cpfmod.py F).

  F    F_m_p, F_m_m, F_m_par, F_m_0 (F_(m,kappa) of def:tl5-hfxi-terms), FD_m (F^D_m of lem:tl5-hfxi-couplings (c)) and
       FY_m (= F_m_0, which (c) states equal to F^Y_m) for m = 0..WPCPF_MMAX (default 2; 3 is allowed and costs more)

Every quantity Q is written twice: Q_raw, the outward upper end on the cell (cpfp.py, the point route), and
Q = min(Q_raw, Q of the parent), the parent's value read from the parent chunk's sidecar of the same NAME (WPE-K
Lemma 3: each child intersected with its parent; by induction Q is the minimum over the cell's ancestry, an upper end at
every point of the cell, and nonincreasing under refinement).  WPCPF_FINE (default WPCPF_MMAX) is the largest m computed
on cells below level 0: for m above it a child writes Q_raw = +inf and so Q = its parent's Q (valid, the child lying in
the parent).  WPE's rates do not feel m >= 1 (WPE sec. 5.3), so WPCPF_FINE=0 refines only m = 0 at a fraction of the cost.
A batch that raises is halved; a single cell that still raises gets +inf, as WP-D does.

Environment: WPCPF_RUN (the store; must be the RUN given to addq) and WPCPF_NAME (the NAME given to addq) are required;
WPCPF_MMAX, WPCPF_FINE, WPCPF_BATCH (default 8) are optional.  The batch is capped by the largest m computed (CAP: 8
cells for m <= 2, 2 for m = 3, about 1.3 and 1.6 GB), and memguard stops the process (exit 86, nothing half-written: wpd.py
writes each sidecar atomically) if its resident set passes WPCPF_MEMCAP_MB (default 2400).  The module refuses at import, before addq registers NAME
in config.json, when the two required ones are missing or do not match addq's arguments, when the engine differs from
the store's record, or when sidecars of NAME already in the store were written with another WPCPF_MMAX or WPCPF_FINE."""
import os, sys, json, time, glob, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import hashlib
PIN = {'cpf.py': '5e7a0f5502ff7c974ad170e4b03e255a', 'cpfp.py': '9de73e4352568cd1b2dd7616399e7a0f', 'cpl.py': '39db23ad7f7c34be9c487ed82f1c7a49', 'memguard.py': 'fa2c8e7de65b39ace38b8f8538b74902', 'elements.py': '3540b16cd52a1c73b45d519331961795', 'elemfile.py': '6150d0c5643e2d2feeed1332c9ac3c74', 'phic.py': '22124672fdf976e7f4e34412b41f5f84', 'prodbg.py': '0cb8e30eaf989b55a3b7b0cb1e7dcd11', 'g0/jets.py': 'bd4c1e8aea3986c97ed7aa17947655d3', 'g0/sources.py': '44b8cb1b30ab00905fc0fb41abec94b1', 'g0/appC2_R528_264_40_48.npz': '793bdecf317ae033a859a00e69dad856', 'g0/appC_R528_264_40_48.npz': '078cdcaba5de7993406768c5b6d74859', 'ref/final3_s1.json': '4207c2a640f7a7439870bf61224c3f10', 'ref/final3_s2.json': '8435ce31357ced38a38403f565de65b7', 'eng/ball.py': '379625b6eb9f57ac736cd8fc5f3f0c2c', 'eng/bjet.py': 'b574e018269deee28f1b87ed257d2ad0', 'eng/cells.py': '981202bf6971af4c3b59dc7d11bea68e', 'eng/cells3.py': 'efc7b11c460d82196c18c87707a5fb81', 'eng/che.py': '1ceccc224f4c57463fbf033201bf41d4', 'eng/k3b.py': 'e1793a7905cfffa8127a786621322d67', 'eng/letters.py': 'acf54306059c9ff850b4244bed010233', 'eng/tm.py': 'fce63af4967b3a82170c8e559fdd6b23', 'eng/tmk.py': '2e5430af5691b58f4daf3991910caea9'}                                     # filled by pinf.py: relative path -> md5 of every file the computation reads
def _pin_check():
    if not PIN:
        raise SystemExit('cpfmod: PIN is empty (run pinf.py on the final code)')
    for rel, want in PIN.items():
        got = hashlib.md5(open(os.path.join(HERE, rel), 'rb').read()).hexdigest()
        if got != want:
            raise SystemExit('cpfmod: %s has md5 %s, pinned %s; this module does not vouch for it' % (rel, got, want))
_pin_check()

KAPPA = ('p', 'm', 'par', '0')


def _settings():
    mmax = int(os.environ.get('WPCPF_MMAX', '2'))
    fine = int(os.environ.get('WPCPF_FINE', str(mmax)))
    batch = int(os.environ.get('WPCPF_BATCH', '8'))
    if not (0 <= mmax <= 3) or not (0 <= fine <= mmax) or batch < 1:
        raise SystemExit('cpfmod: WPCPF_MMAX must be 0..3, WPCPF_FINE 0..WPCPF_MMAX, WPCPF_BATCH >= 1')
    return mmax, fine, batch


def _engine_check(cfg):
    """under the store's own wpd.py, cpl.py's sys.path entries put this directory first, so every engine module is
    loaded from HERE: hold HERE's copies to the store's engine record, not only to PIN (R-WP-CPL)"""
    eng = cfg.get('engine', {})
    if isinstance(eng, list):
        raise SystemExit('cpfmod: the store records its engine without md5s; cannot check it')
    for rel, want in eng.items():
        if rel.startswith('code/'):
            fn = os.path.join(HERE, rel[5:])
            got = hashlib.md5(open(fn, 'rb').read()).hexdigest() if os.path.exists(fn) else None
            if got != want:
                raise SystemExit('cpfmod: %s here has md5 %s, the store records %s' % (rel[5:], got, want))
    # engine modules wpd.py imported before this module (from its own code/): Python reuses them, so they too must be
    # the store's record
    recs = {rel[5:]: want for rel, want in eng.items() if rel.startswith('code/')}
    for mname, m in list(sys.modules.items()):
        f = getattr(m, '__file__', None)
        if not f:
            continue
        f = os.path.abspath(f)
        for rel, want in recs.items():
            if f.endswith(os.sep + 'code' + os.sep + rel) or f == os.path.join(HERE, rel):
                got = hashlib.md5(open(f, 'rb').read()).hexdigest()
                if got != want:
                    raise SystemExit('cpfmod: loaded module %s (%s) has md5 %s, the store records %s' % (mname, f, got, want))


def _settings_check(run, name):
    """sidecars of NAME already in the store must carry this run's WPCPF_MMAX and WPCPF_FINE (a resume under other
    settings would intersect children with parents of another name set)"""
    mmax, fine, _ = _settings()
    for f in glob.glob(os.path.join(run, 'store', 'L??', 'c?????.%s.npz' % name)):
        E = np.load(f)
        if 'cpf_mmax' not in E.files or 'cpf_fine' not in E.files:
            raise SystemExit('cpfmod: %s carries no cpf_mmax / cpf_fine; NAME %s is not this module\'s' % (f, name))
        if int(E['cpf_mmax'][0]) != mmax or int(E['cpf_fine'][0]) != fine:
            raise SystemExit('cpfmod: %s was written with WPCPF_MMAX=%d WPCPF_FINE=%d; this run has %d, %d' % (
                f, int(E['cpf_mmax'][0]), int(E['cpf_fine'][0]), mmax, fine))
        break


def _ctx():
    run = os.environ.get('WPCPF_RUN'); name = os.environ.get('WPCPF_NAME')
    if not run or not name:
        raise SystemExit('cpfmod: set WPCPF_RUN to the store and WPCPF_NAME to the addq NAME (child-parent intersection)')
    run = os.path.abspath(run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    if name not in cfg.get('extras', {}):
        raise SystemExit('cpfmod: WPCPF_NAME=%s is not the extra being added to %s' % (name, run))
    _engine_check(cfg)
    return run, name, cfg


if __name__.startswith('wpd_extra_'):
    # loaded by wpd.py addq, which registers NAME in config.json right after this import and before any chunk, and
    # refuses a second md5 under that NAME for good: refuse here, before that write, everything _ctx would refuse after
    _run, _name = os.environ.get('WPCPF_RUN'), os.environ.get('WPCPF_NAME')
    if not _run or not _name:
        raise SystemExit('cpfmod: set WPCPF_RUN to the store and WPCPF_NAME to the addq NAME (child-parent intersection)')
    if __name__ != 'wpd_extra_' + _name:
        raise SystemExit('cpfmod: WPCPF_NAME=%s but addq is adding %s' % (_name, __name__[len('wpd_extra_'):]))
    if len(sys.argv) > 2 and sys.argv[1] == 'addq' and os.path.abspath(sys.argv[2]) != os.path.abspath(_run):
        raise SystemExit('cpfmod: WPCPF_RUN=%s but addq is adding to %s' % (_run, sys.argv[2]))
    if len(sys.argv) > 5 and sys.argv[1] == 'addq' and sys.argv[5] != 'F':
        raise SystemExit('cpfmod: the function is F, not %s' % sys.argv[5])
    _settings()
    _engine_check(json.load(open(os.path.join(os.path.abspath(_run), 'config.json'))))
    _settings_check(os.path.abspath(_run), _name)

import memguard, cpl, cpfp
import tmk as TK

_LEV = {}


def _levels(run):
    if run not in _LEV:
        _LEV[run] = {}
    d = _LEV[run]
    lv = sorted(int(f[1:3]) for f in os.listdir(os.path.join(run, 'levels')) if f.endswith('.npz'))
    for L in lv:
        if L not in d:
            Z = np.load(os.path.join(run, 'levels', 'L%02d.npz' % L))
            key = {Z['box'][i].tobytes() + Z['elem'][i].tobytes(): i for i in range(len(Z['box']))}
            plev = Z['plev'] if 'plev' in Z.files else np.full(len(Z['box']), L - 1)
            d[L] = dict(box=Z['box'], elem=Z['elem'], parent=Z['parent'], plev=plev, chunk=Z['chunk'], key=key)
    return d


def locate(run, boxes, elems):
    """the level of the chunk and, per cell, (parent index, parent level, parent chunk) or None"""
    d = _levels(run)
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
                        raise SystemExit('cpfmod: parent does not contain child')
                    out.append((p, pl, int(P['chunk'][p])))
            return L, ids, out
    raise SystemExit('cpfmod: the chunk\'s boxes are not cells of any level of %s' % run)


def _complete(fn):
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0]


SELF_MD5 = hashlib.md5(open(os.path.abspath(__file__), 'rb').read()).hexdigest()


def _parent_bound(run, name, fn, E, pl, pch):
    """the parent's sidecar must be this module's work on the parent chunk as it now stands: its meta names this NAME,
    this module's md5, the run's background and the parent chunk's sha256, and it carries this run's settings"""
    cfg = json.load(open(os.path.join(run, 'config.json')))
    m = json.loads(str(E['meta']))
    chunk = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.npz' % pch)
    want = dict(name=name, module_md5=SELF_MD5, background=cfg['background'],
                chunk_sha256=open(chunk + '.sha256').read().split()[0] if _complete(chunk) else None)
    bad = [k for k in want if m.get(k) != want[k] or want[k] is None]
    mmax, fine, _ = _settings()
    if int(E['cpf_mmax'][0]) != mmax or int(E['cpf_fine'][0]) != fine:
        bad.append('settings')
    if bad:
        raise SystemExit('cpfmod: parent sidecar %s is not bound to this module and chunk (%s)' % (fn, ', '.join(bad)))


def meet(q_raw, q_parent):
    """the child's value: min(Q_raw, Q_parent), a non-finite or NaN Q_raw counting as +inf (no information)"""
    q = float(q_raw)
    if not math.isfinite(q):
        q = math.inf
    return min(q, float(q_parent))


def intersect(run, name, raw, par):
    """Q = meet(Q_raw, Q_parent), Q_parent read from the parent chunk's sidecar; a non-finite or NaN Q_raw is +inf"""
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
                    raise SystemExit('cpfmod: parent sidecar %s missing (addq walks levels in order; was it interrupted?)' % fn)
                E = np.load(fn)
                _parent_bound(run, name, fn, E, pl, pch)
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


CAP = {0: 8, 1: 8, 2: 8, 3: 2}                # cells per batch by the largest m (memory, measured)


def _compute(bg, boxes, mmax, batch):
    n = len(boxes)
    res = {k: np.full(n, np.inf) for k in names(mmax)}
    def put(ids, o):
        for m in range(mmax + 1):
            o['FY_%d' % m] = o['F_%d_0' % m]
        if set(o) != set(res):
            raise SystemExit('cpfmod: names differ from cpfp.py\'s')
        for k, v in o.items():
            res[k][ids] = v
    def go(ids):
        try:
            put(ids, cpfp.cell_F(bg, boxes[ids], mmax=mmax, batch=len(ids), want_FD=True))
        except (AssertionError, FloatingPointError, ValueError, ZeroDivisionError, OverflowError) as e:
            if len(ids) == 1:
                sys.stderr.write('cpfmod: cell failed (%s); written as +inf\n' % e)
                return
            h = len(ids) // 2
            go(ids[:h]); go(ids[h:])
    batch = min(batch, CAP[mmax])
    for b0 in range(0, n, batch):
        go(np.arange(b0, min(n, b0 + batch)))
    return res


def F(bg, boxes, elems, jets):
    """F_m_k, FD_m, FY_m for m <= WPCPF_MMAX (m <= WPCPF_FINE below level 0); jets are not used (cpl.jets_rho takes its
    own, re-parametrised by rho, on boxes padded by 2^-30 in x)"""
    run, name, cfg = _ctx()
    mmax, fine, batch = _settings()
    TK.set_order(cfg['K'])
    boxes = np.asarray(boxes, float)
    el = np.asarray(elems)
    if len(el) and not np.all(el == el[0]):
        raise SystemExit('cpfmod: a chunk spans two elements; addq passes the first element\'s background only')
    L, ids, par = locate(run, boxes, elems)
    if L == 0 and any(p is not None for p in par):
        raise SystemExit('cpfmod: a level-0 cell has a parent')
    m_here = mmax if L == 0 else fine
    c0 = time.process_time()
    raw = _compute(bg, boxes, m_here, batch)
    for k in names(mmax):
        if k not in raw:
            raw[k] = np.full(len(boxes), np.inf)                 # m > WPCPF_FINE below level 0: the parent's value
    out = intersect(run, name, raw, par)
    n = len(boxes)
    out['cpf_cpu'] = np.full(n, (time.process_time() - c0) / n)
    out['cpf_mmax'] = np.full(n, float(mmax))
    out['cpf_fine'] = np.full(n, float(fine))
    out['cpf_mhere'] = np.full(n, float(m_here))
    out['cpf_level'] = np.full(n, float(L))
    return out
