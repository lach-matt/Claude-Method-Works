"""WP-CPL (WP-Z fixed copy: PIN carries the cpl.py whose weights are functions of (u, v), and seedr.py): addq functions for WP-D's store (wpd.py addq RUN NAME cplmod.py FUNC).

  couplings   H_m, M_m (full map), M_m_p, M_m_m, M_m_par for m = 0..WPCPL_MMAX (default 3), and the scalars
  bulk        B_k_l_<case> (2 Omega^2 b_kl, the text's exact blocks), Eo_k_<case>, Ei_k_<case> (lower), and the scalars
  both        all of the above in one pass (one set of jets)
  (scalars    sqcO3 (upper), T_lo, lamM_lo (lower), Krec0 (upper): K_rec^r at h = 0)

Every quantity Q is written twice: Q_raw, the outward end on the cell (cpl.py), and Q = min(Q_raw, Q of the parent) for
upper ends, max(...) for lower ends (R-WPE-K m4: each child intersected with its parent; by induction Q is the
intersection over the cell's whole ancestry, so it stays an end at every point of the cell and is isotone).
The parent is found through the run's own level files (levels/Lxx.npz: box, parent, plev, chunk) and its value is read
from the parent chunk's sidecar of the same NAME, which addq has written already (it walks the levels in order).
A batch that raises is halved; a single cell that still raises gets +inf (upper) or 0 (lower), as WP-D does.

Environment: WPCPL_RUN (the store; must be the RUN given to addq) and WPCPL_NAME (the NAME given to addq). Both are
required: without them the module refuses rather than write unintersected values under an intersected name.
WPCPL_MMAX (default 3) and WPCPL_BATCH (default 8) are optional; cpl_mmax is written per cell so a reader can see it."""
import os, sys, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import hashlib
PIN = {'cpl.py': 'a0a5a88b3734ddcf7d2efe3b4babdece', 'elements.py': '3540b16cd52a1c73b45d519331961795', 'elemfile.py': '6150d0c5643e2d2feeed1332c9ac3c74', 'eng/ball.py': '379625b6eb9f57ac736cd8fc5f3f0c2c', 'eng/bjet.py': 'b574e018269deee28f1b87ed257d2ad0', 'eng/cells.py': '981202bf6971af4c3b59dc7d11bea68e', 'eng/cells3.py': 'efc7b11c460d82196c18c87707a5fb81', 'eng/che.py': '1ceccc224f4c57463fbf033201bf41d4', 'eng/k3b.py': 'e1793a7905cfffa8127a786621322d67', 'eng/letters.py': 'acf54306059c9ff850b4244bed010233', 'eng/tm.py': 'fce63af4967b3a82170c8e559fdd6b23', 'eng/tmk.py': '2e5430af5691b58f4daf3991910caea9', 'g0/appC2_R528_264_40_48.npz': '793bdecf317ae033a859a00e69dad856', 'g0/appC_R528_264_40_48.npz': '078cdcaba5de7993406768c5b6d74859', 'g0/jets.py': 'bd4c1e8aea3986c97ed7aa17947655d3', 'g0/sources.py': '44b8cb1b30ab00905fc0fb41abec94b1', 'phic.py': '22124672fdf976e7f4e34412b41f5f84', 'prodbg.py': '0cb8e30eaf989b55a3b7b0cb1e7dcd11', 'ref/final3_s1.json': '4207c2a640f7a7439870bf61224c3f10', 'ref/final3_s2.json': '8435ce31357ced38a38403f565de65b7', 'seedr.py': 'b97e2e716d1c553def8415204f4e8b90'}                                     # filled by pin.py: relative path -> md5 of every file the computation reads
def _pin_check():
    for rel, want in PIN.items():
        got = hashlib.md5(open(os.path.join(HERE, rel), 'rb').read()).hexdigest()
        if got != want:
            raise SystemExit('cplmod: %s has md5 %s, pinned %s; this module does not vouch for it' % (rel, got, want))
_pin_check()
import cpl
import tmk as TK

LOWER = ('T_lo', 'lamM_lo', 'Eo_', 'Ei_')
_LEV = {}


def is_lower(k):
    return any(k.startswith(p) for p in LOWER)


def _ctx():
    run = os.environ.get('WPCPL_RUN'); name = os.environ.get('WPCPL_NAME')
    if not run or not name:
        raise SystemExit('cplmod: set WPCPL_RUN to the store and WPCPL_NAME to the addq NAME (child-parent intersection)')
    run = os.path.abspath(run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    if name not in cfg.get('extras', {}):
        raise SystemExit('cplmod: WPCPL_NAME=%s is not the extra being added to %s' % (name, run))
    cases = list(cfg['cases']) if cfg['mode'] == 'prov' else [cfg['case']]
    _engine_check(cfg)
    return run, name, cfg, cases


def _engine_check(cfg):
    """R-WP-CPL: under the store's own wpd.py, cpl.py's sys.path entries put this directory first, so every engine module
    (and prodbg, which wpd.py's own Prod domain imports after this module) is loaded from HERE: hold HERE's copies to the
    store's engine record, not only to PIN"""
    for rel, want in cfg.get('engine', {}).items():
        if rel.startswith('code/'):
            fn = os.path.join(HERE, rel[5:])
            got = hashlib.md5(open(fn, 'rb').read()).hexdigest() if os.path.exists(fn) else None
            if got != want:
                raise SystemExit('cplmod: %s here has md5 %s, the store records %s' % (rel[5:], got, want))


if __name__.startswith('wpd_extra_'):
    # R-WP-CPL: loaded by wpd.py addq, which registers NAME in config.json right after this import and before any chunk,
    # and refuses a second md5 under that NAME for good. Refuse here, before that write, what _ctx would refuse after it.
    _run, _name = os.environ.get('WPCPL_RUN'), os.environ.get('WPCPL_NAME')
    if not _run or not _name:
        raise SystemExit('cplmod: set WPCPL_RUN to the store and WPCPL_NAME to the addq NAME (child-parent intersection)')
    if __name__ != 'wpd_extra_' + _name:
        raise SystemExit('cplmod: WPCPL_NAME=%s but addq is adding %s' % (_name, __name__[len('wpd_extra_'):]))
    if len(sys.argv) > 2 and sys.argv[1] == 'addq' and os.path.abspath(sys.argv[2]) != os.path.abspath(_run):
        raise SystemExit('cplmod: WPCPL_RUN=%s but addq is adding to %s' % (_run, sys.argv[2]))
    _engine_check(json.load(open(os.path.join(os.path.abspath(_run), 'config.json'))))


def _levels(run):
    if run not in _LEV:
        _LEV[run] = {}
    d = _LEV[run]
    lv = sorted(int(f[1:3]) for f in os.listdir(os.path.join(run, 'levels')) if f.endswith('.npz'))
    for L in lv:
        if L not in d:
            Z = np.load(os.path.join(run, 'levels', 'L%02d.npz' % L))
            key = {Z['box'][i].tobytes() + Z['elem'][i].tobytes(): i for i in range(len(Z['box']))}
            plev = Z['plev'] if 'plev' in Z.files else np.full(len(Z['box']), L - 1)       # early stores: no plev, parent at L - 1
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
                    assert np.all(P['box'][p][:, 0] <= Z['box'][i][:, 0]) and np.all(Z['box'][i][:, 1] <= P['box'][p][:, 1]), 'parent does not contain child'
                    out.append((p, pl, int(P['chunk'][p])))
            return L, ids, out
    raise SystemExit('cplmod: the chunk\'s boxes are not cells of any level of %s' % run)


def _complete(fn):
    """WP-D's completeness rule: the file and its .sha256 exist and the checksum matches"""
    import hashlib
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0]


SELF_MD5 = hashlib.md5(open(os.path.abspath(__file__), 'rb').read()).hexdigest()


def _parent_bound(run, name, fn, E, pl, pch):
    """the parent's sidecar must be this module's work on the parent chunk as it now stands: its meta names this NAME,
    this module's md5, the run's background and the parent chunk's sha256.  (wpd.py addq already refuses a second md5
    under one NAME, and verify does not check an extra's module md5 (R-WP-D n6); this check depends on neither.)"""
    cfg = json.load(open(os.path.join(run, 'config.json')))
    m = json.loads(str(E['meta']))
    chunk = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.npz' % pch)
    want = dict(name=name, module_md5=SELF_MD5, background=cfg['background'],
                chunk_sha256=open(chunk + '.sha256').read().split()[0] if _complete(chunk) else None)
    bad = [k for k in want if m.get(k) != want[k] or want[k] is None]
    if bad:
        raise SystemExit('cplmod: parent sidecar %s is not bound to this module and chunk (%s)' % (fn, ', '.join(bad)))


def intersect(run, name, raw, par):
    """Q = min(Q_raw, Q_parent) (upper) / max (lower), Q_parent read from the parent chunk's sidecar"""
    out = {}
    cache = {}
    n = len(par)
    for k, v in raw.items():
        q = np.array(v, float)
        bad = ~np.isfinite(q)
        q[bad] = 0.0 if is_lower(k) else np.inf
        out[k + '_raw'] = q.copy()
        for c, pp in enumerate(par):
            if pp is None:
                continue
            p, pl, pch = pp
            fn = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.%s.npz' % (pch, name))
            if fn not in cache:
                if not _complete(fn):
                    raise SystemExit('cplmod: parent sidecar %s missing (addq walks levels in order; was it interrupted?)' % fn)
                E = np.load(fn)
                _parent_bound(run, name, fn, E, pl, pch)
                cache[fn] = (dict(zip(E['id'].tolist(), range(len(E['id'])))), E)
            ix, E = cache[fn]
            pv = float(E[k][ix[p]])
            q[c] = max(q[c], pv) if is_lower(k) else min(q[c], pv)
        out[k] = q
    return out


def names(want, cases, mmax):
    """every quantity a function writes (so a chunk whose cells all fail still carries every name, as +inf / 0)"""
    ks = ['sqcO3', 'T_lo', 'lamM_lo', 'Krec0']
    if 'M' in want:
        for m in range(mmax + 1):
            ks += ['H_%d' % m, 'M_%d' % m, 'M_%d_p' % m, 'M_%d_m' % m, 'M_%d_par' % m]
    if 'B' in want:
        for c in cases:
            ks += ['B_%d_%d_%s' % (k, l, c) for k in range(4) for l in range(k, 4)]
            ks += ['Eo_0_%s' % c, 'Eo_2_%s' % c, 'Eo_3_%s' % c, 'Ei_1_%s' % c, 'Ei_2_%s' % c, 'Ei_3_%s' % c]
    return ks


def _compute(bg, boxes, cases, want, mmax, batch):
    n = len(boxes)
    res = {k: np.full(n, np.nan) for k in names(want, cases, mmax)}
    def put(ids, o):
        assert set(o) == set(res), 'cplmod: names differ from cpl.py\'s'
        for k, v in o.items():
            res[k][ids] = v
    def go(ids):
        try:
            put(ids, cpl.cell_quantities(bg, boxes[ids], cases, N=4, mmax=mmax, want=want, batch=len(ids)))
        except (AssertionError, FloatingPointError, ValueError, ZeroDivisionError, OverflowError) as e:
            if len(ids) == 1:
                sys.stderr.write('cplmod: cell failed (%s); written as +inf / 0\n' % e)
                return
            h = len(ids) // 2
            go(ids[:h]); go(ids[h:])
    for b0 in range(0, n, batch):
        go(np.arange(b0, min(n, b0 + batch)))
    return res


def _func(bg, boxes, elems, jets, want):
    run, name, cfg, cases = _ctx()
    TK.set_order(cfg['K'])
    mmax = int(os.environ.get('WPCPL_MMAX', '3')); batch = int(os.environ.get('WPCPL_BATCH', '8'))
    boxes = np.asarray(boxes, float)
    el = np.asarray(elems)
    if len(el) and not np.all(el == el[0]):
        raise SystemExit('cplmod: a chunk spans two elements; addq passes the first element\'s background only')
    L, ids, par = locate(run, boxes, elems)
    c0 = time.process_time()
    raw = _compute(bg, boxes, cases, want, mmax, batch)
    out = intersect(run, name, raw, par)
    n = len(boxes)
    out['cpl_cpu'] = np.full(n, (time.process_time() - c0) / n)
    out['cpl_mmax'] = np.full(n, float(mmax if 'M' in want else -1))
    out['cpl_level'] = np.full(n, float(L))
    return out


def couplings(bg, boxes, elems, jets):
    """H_m, M_m, M_m_p, M_m_m, M_m_par (m <= WPCPL_MMAX) and the scalars; jets are not used (cpl.py takes its own,
    re-parametrised by rho, on boxes padded by 2^-30 in x)"""
    return _func(bg, boxes, elems, jets, ('M',))


def bulk(bg, boxes, elems, jets):
    """B_k_l_<case>, Eo_k_<case>, Ei_k_<case> per case of the run, and the scalars"""
    return _func(bg, boxes, elems, jets, ('B',))


def both(bg, boxes, elems, jets):
    """everything couplings and bulk write, from one set of jets per batch (in production the jets of g-hat cost about
    8 CPU-s per cell, so one pass under one NAME saves that much per cell against running couplings and bulk apart)"""
    return _func(bg, boxes, elems, jets, ('M', 'B'))
