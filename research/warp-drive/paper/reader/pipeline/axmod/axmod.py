"""[R-WP-AX code_fix: cpfmod2 fb70b41c accepted for the cpf input; H'_m A_00 skipped in the recursion (A_00 = 0).]
WP-AX: addq function for WP-D's store (wpd.py addq RUN NAME axmod.py A): WPF's per-cell couplings at index aleph.

  A    from the coupling sidecar (cplmod: M_m, H_m) and the F sidecar (cpfmod: FD_m, FY_m) of the same chunk:
         Mp_m = sqrt7 M_m      >= M'_m   (m = 0, 1, 2)   lem:tl5-hfxi-couplings (c) and the scalar form of R^V
         Hp_m = H_m            >= H'_m   (m = 0, 1, 2)   max over words <= Euclidean family norm
         Fp_m = (FD_m^2 + FY_m^2)^1/2 >= F'_m (m = 0, 1, 2)   Cauchy-Schwarz; one word <= the family
         A_j_jp                 A^Xi_(j j') by eq:tl5-hfxi-recursion from (Mp, Fp, Hp), j <= 3, j' <= j
                                (the six j' < j that WPF reads, and the diagonal j' = j for plain alpha)
         Maleph = M_0          >= M^aleph                lem:tl5-hfaleph-level: one member <= the family
       every quantity an outward upper end at every point of the cell and every phase (the inputs are phase invariant,
       WP-CPL P1, and enclosed over the cell), rounded upward at every operation.

Every quantity Q is written twice: Q_raw from the two sidecars' intersected values, and Q = min(Q_raw, Q of the parent)
from the parent chunk's sidecar of the same NAME (bound: NAME, this module's md5, the run's background, the parent chunk's
sha256).  The inputs are already child-parent intersected and the recursion is monotone with upward rounding, so
Q = Q_raw in practice; the intersection is kept so that isotony does not rest on that.

The sidecars read are bound before use: each must be complete (sha256), name the chunk's sha256 and the run's background
in its meta, carry the chunk's ids in order, and have been written by a module whose md5 is in CPL_MD5 / CPF_MD5 (the
modules whose enclosures this one inherits); cpfmod's must carry cpf_mmax >= 2, cplmod's cpl_mmax >= 2.  A fix of either
module is carried over by adding its md5 to _accepted() (the one place this module names them).

Environment: WPAX_RUN (the store, = addq's RUN) and WPAX_NAME (= addq's NAME) are required; WPAX_CPL (default 'cpl') and
WPAX_CPF (default 'cpf') name the two sidecars.  The module refuses at import, before addq registers NAME in config.json,
unless both names are registered extras of the store with an accepted md5 and every complete chunk carries both sidecars
bound to it; so a refused run writes nothing.  memguard stops the process (exit 86) above WPAX_MEMCAP_MB (default 2400)."""
import os, sys, json, time, glob, math, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
PIN = {'axmem.py': None}                      # filled below: the only file this module reads besides the store
NEED_M = 2                                    # M'_m, F'_m for m <= 2 and H'_m for m <= 1 enter A^Xi_(ij'), i <= 3


def _md5(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


PIN['axmem.py'] = '5c565352f0acfdf3010c01c14e66f4e5'


def _pin_check():
    for rel, want in PIN.items():
        got = _md5(os.path.join(HERE, rel))
        if got != want:
            raise SystemExit('axmod: %s has md5 %s, pinned %s; this module does not vouch for it' % (rel, got, want))


_pin_check()


def _accepted():
    """the modules whose sidecars this module reads, by md5 (their enclosures are what A inherits):
       cplmod.py 2d86d7dd (WP-Z's fix, confirmed by R-WP-Z, the long run's) and 2367c21d (R-WP-CPL's fixed copy, which the
       pilot s1x carries; same M_m and H_m code path); cpfmod.py 58dc59e4 (WP-CPF's, under R-WP-CPF's review)"""
    # [R-WP-AX] cpfmod2.py fb70b41c (WP-CPF2's, frozen as S/wpcpf2/cpfmod2_p1A; name it with WPAX_CPF=cpf2): the same keys
    # FD_m, FY_m (m <= 2 at leaves when WPCPF_MMAX >= 2) and cpf_mmax; interior cells carry +inf at m >= 1 (WPCPF_IMAX=0),
    # which makes A_2_0, A_3_0, A_3_1 +inf there (outward), and a child's Q = min(raw, +inf) = raw.  Only for use once
    # R-WP-CPF2 confirms cpfmod2.
    # [R-WP-AX, addendum] cpfmod2.py c097ac5a (R-WP-CPF2's fixed copy, frozen as S/cpfmod2gf_p1A, the module p1A runs
    # under NAME cpf2): it differs from fb70b41c only in the wpd.py it accepts (WP-GF's 15288c29 and 042da6c7) and in how
    # it finds the running wpd.py; the keys and values ax reads are the same.
    return dict(cpl={'2d86d7ddae457d524ffc2a8708bc6b09', '2367c21d0bd60956f9c38361cfc93ad9'},
                cpf={'58dc59e4080d7b688c0b69b41508a13d', 'fb70b41cc9df79489f84a386790cdbc2',
                     'c097ac5a65143d1109d0bce12a11d4bf'})


def _complete(fn):
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0]


def _names():
    return os.environ.get('WPAX_CPL', 'cpl'), os.environ.get('WPAX_CPF', 'cpf')


def _bound_input(run, cfg, chunk, kind, nm, ids=None):
    """the sidecar nm of the chunk file `chunk`, checked: complete, its meta names nm, an accepted module md5 (and the one
    config.json registers for nm), the run's background and the chunk's sha256; its ids equal the chunk's; settings"""
    fn = chunk[:-4] + '.' + nm + '.npz'
    if not _complete(chunk):
        raise SystemExit('axmod: chunk %s incomplete' % chunk)
    if not _complete(fn):
        raise SystemExit('axmod: %s sidecar %s missing or damaged (run the %s addq first)' % (kind, fn, kind))
    E = np.load(fn)
    m = json.loads(str(E['meta']))
    reg = cfg.get('extras', {}).get(nm, {}).get('md5')
    want = dict(name=nm, background=cfg['background'], chunk_sha256=open(chunk + '.sha256').read().split()[0])
    bad = [k for k in want if m.get(k) != want[k]]
    if m.get('module_md5') not in _accepted()[kind]:
        bad.append('module md5 %s not accepted' % m.get('module_md5'))
    if reg != m.get('module_md5'):
        bad.append('config.json registers %s for %s' % (reg, nm))
    Z = np.load(chunk)
    if not np.array_equal(E['id'], Z['id']) or (ids is not None and not np.array_equal(E['id'], ids)):
        bad.append('ids')
    if kind == 'cpf':
        if 'cpf_mmax' not in E.files or int(np.min(E['cpf_mmax'])) < NEED_M:
            bad.append('cpf_mmax < %d' % NEED_M)
        for k in ['FD_%d' % m_ for m_ in range(NEED_M + 1)] + ['FY_%d' % m_ for m_ in range(NEED_M + 1)]:
            if k not in E.files:
                bad.append('no ' + k)
    else:
        if 'cpl_mmax' in E.files and int(np.min(E['cpl_mmax'])) < NEED_M:
            bad.append('cpl_mmax < %d' % NEED_M)
        for k in ['M_%d' % m_ for m_ in range(NEED_M + 1)] + ['H_%d' % m_ for m_ in range(NEED_M + 1)]:
            if k not in E.files:
                bad.append('no ' + k)
    if bad:
        raise SystemExit('axmod: %s sidecar %s is not bound to this chunk and an accepted module (%s)' % (kind, fn, '; '.join(bad)))
    return E


def _prescan(run, cfg):
    """before any write: both inputs registered with accepted md5s, and every complete chunk carries both, bound"""
    cn, fn_ = _names()
    ex = cfg.get('extras', {})
    for kind, nm in (('cpl', cn), ('cpf', fn_)):
        if nm not in ex or ex[nm].get('md5') not in _accepted()[kind]:
            raise SystemExit('axmod: the store has no %s extra %s of an accepted md5 (%s)' % (kind, nm, ex.get(nm, {}).get('md5')))
    n = 0
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.npz'))):
        if not _complete(f):
            continue
        _bound_input(run, cfg, f, 'cpl', cn); _bound_input(run, cfg, f, 'cpf', fn_); n += 1
    return n


def _ctx():
    run = os.environ.get('WPAX_RUN'); name = os.environ.get('WPAX_NAME')
    if not run or not name:
        raise SystemExit('axmod: set WPAX_RUN to the store and WPAX_NAME to the addq NAME')
    run = os.path.abspath(run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    if name not in cfg.get('extras', {}):
        raise SystemExit('axmod: WPAX_NAME=%s is not the extra being added to %s' % (name, run))
    if name in _names():
        raise SystemExit('axmod: WPAX_NAME must differ from the input names')
    return run, name, cfg


if __name__.startswith('wpd_extra_'):
    # loaded by wpd.py addq, which registers NAME in config.json right after this import: refuse here, before that write
    _run, _name = os.environ.get('WPAX_RUN'), os.environ.get('WPAX_NAME')
    if not _run or not _name:
        raise SystemExit('axmod: set WPAX_RUN to the store and WPAX_NAME to the addq NAME')
    if __name__ != 'wpd_extra_' + _name:
        raise SystemExit('axmod: WPAX_NAME=%s but addq is adding %s' % (_name, __name__[len('wpd_extra_'):]))
    if len(sys.argv) > 2 and sys.argv[1] == 'addq' and os.path.abspath(sys.argv[2]) != os.path.abspath(_run):
        raise SystemExit('axmod: WPAX_RUN=%s but addq is adding to %s' % (_run, sys.argv[2]))
    if len(sys.argv) > 5 and sys.argv[1] == 'addq' and sys.argv[5] != 'A':
        raise SystemExit('axmod: the function is A, not %s' % sys.argv[5])
    if _name in _names():
        raise SystemExit('axmod: WPAX_NAME must differ from the input names')
    _prescan(os.path.abspath(_run), json.load(open(os.path.join(os.path.abspath(_run), 'config.json'))))

sys.path.insert(0, HERE)
import axmem                                                    # the memory guard (WPAX_MEMCAP_MB)
sys.path.pop(0)

_INF = math.inf


def rup(x):
    """one step up (x already the nearest double of an exact value: the step covers the rounding); +inf stays"""
    x = np.asarray(x, float)
    return np.where(np.isfinite(x), np.nextafter(x, _INF), _INF)


def radd(*xs):
    s = xs[0]
    for y in xs[1:]:
        s = rup(s + y)
    return s


def rmul(a, b):
    return rup(np.asarray(a, float) * np.asarray(b, float))


SQ7 = float(np.nextafter(math.sqrt(7.0), _INF))                 # >= 7^(1/2) (sqrt correctly rounded, one step up)


def primes(M, H, FD, FY):
    """(Mp, Hp, Fp) upper ends from the family norms, each (n,) per m; NaN counts as +inf"""
    clean = lambda a: np.where(np.isnan(np.asarray(a, float)), _INF, np.asarray(a, float))
    Mp = [rmul(SQ7, clean(M[m])) for m in range(NEED_M + 1)]
    Hp = [clean(H[m]) for m in range(NEED_M + 1)]
    Fp = []
    for m in range(NEED_M + 1):
        d, y = clean(FD[m]), clean(FY[m])
        s = radd(rmul(d, d), rmul(y, y))
        Fp.append(np.where(np.isfinite(s), rup(rup(np.sqrt(s))), _INF))
    return Mp, Hp, Fp


def recursion(Mp, Fp, Hp, N=4):
    """A^Xi_(jj') = sum_(m=0)^(j-1) C(j, m+1) (d_(j', j-m) M'_m + d_(j', j-1-m) F'_m + H'_m A^Xi_(j-1-m, j')), A_00 = 0,
    for j < N, upward at every operation (all terms nonnegative, so each rounded step is monotone)"""
    z = np.zeros_like(np.asarray(Mp[0], float))
    A = {(0, 0): z}
    for j in range(1, N):
        for jp in range(0, j + 1):
            s = z
            for m in range(j):
                C = float(math.comb(j, m + 1))
                t = z
                if jp == j - m:
                    t = radd(t, Mp[m])
                if jp == j - 1 - m:
                    t = radd(t, Fp[m])
                if jp <= j - 1 - m and (j - 1 - m, jp) != (0, 0):
                    # [R-WP-AX] A_00 = 0 exactly: skip H'_m A_00, so that H'_m = +inf does not give inf * 0 = NaN -> +inf
                    t = radd(t, rmul(Hp[m], A[(j - 1 - m, jp)]))
                s = radd(s, rmul(C, t))
            A[(j, jp)] = s
    return A


def outputs(M, H, FD, FY):
    """the dict of (n,) upper ends A writes as Q_raw"""
    Mp, Hp, Fp = primes(M, H, FD, FY)
    A = recursion(Mp, Fp, Hp, NEED_M + 2)
    out = {}
    for m in range(NEED_M + 1):
        out['Mp_%d' % m] = Mp[m]; out['Hp_%d' % m] = Hp[m]; out['Fp_%d' % m] = Fp[m]
    for (j, jp), v in A.items():
        if j >= 1:
            out['A_%d_%d' % (j, jp)] = v
    out['Maleph'] = np.where(np.isnan(np.asarray(M[0], float)), _INF, np.asarray(M[0], float))
    return out


NAMES = (['Mp_%d' % m for m in range(NEED_M + 1)] + ['Hp_%d' % m for m in range(NEED_M + 1)] +
         ['Fp_%d' % m for m in range(NEED_M + 1)] + ['A_%d_%d' % (j, jp) for j in range(1, NEED_M + 2) for jp in range(j + 1)] +
         ['Maleph'])

_LEV = {}


def _levels(run):
    d = _LEV.setdefault(run, {})
    for f in sorted(os.listdir(os.path.join(run, 'levels'))):
        if f.endswith('.npz'):
            L = int(f[1:3])
            if L not in d:
                Z = np.load(os.path.join(run, 'levels', f))
                key = {Z['box'][i].tobytes() + Z['elem'][i].tobytes(): i for i in range(len(Z['box']))}
                plev = Z['plev'] if 'plev' in Z.files else np.full(len(Z['box']), L - 1)
                d[L] = dict(box=Z['box'], elem=Z['elem'], parent=Z['parent'], plev=plev, chunk=Z['chunk'], key=key)
    return d


def locate(run, boxes, elems):
    """the chunk's level and number, the cells' ids, and per cell (parent index, parent level, parent chunk) or None"""
    d = _levels(run)
    for L, Z in d.items():
        ids = [Z['key'].get(np.asarray(b, float).tobytes() + np.asarray(e).tobytes()) for b, e in zip(boxes, elems)]
        if all(i is not None for i in ids):
            chs = {int(Z['chunk'][i]) for i in ids}
            if len(chs) != 1:
                raise SystemExit('axmod: the cells are not one chunk')
            out = []
            for i in ids:
                p = int(Z['parent'][i])
                if p < 0:
                    out.append(None)
                else:
                    pl = int(Z['plev'][i]); P = d[pl]
                    if not (np.all(P['box'][p][:, 0] <= Z['box'][i][:, 0]) and np.all(Z['box'][i][:, 1] <= P['box'][p][:, 1])):
                        raise SystemExit('axmod: parent does not contain child')
                    out.append((p, pl, int(P['chunk'][p])))
            return L, chs.pop(), np.array(ids), out
    raise SystemExit('axmod: the chunk\'s boxes are not cells of any level of %s' % run)


SELF_MD5 = _md5(os.path.abspath(__file__))


def _parent_bound(run, name, fn, E, pl, pch):
    cfg = json.load(open(os.path.join(run, 'config.json')))
    m = json.loads(str(E['meta']))
    chunk = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.npz' % pch)
    want = dict(name=name, module_md5=SELF_MD5, background=cfg['background'],
                chunk_sha256=open(chunk + '.sha256').read().split()[0] if _complete(chunk) else None)
    bad = [k for k in want if m.get(k) != want[k] or want[k] is None]
    if bad:
        raise SystemExit('axmod: parent sidecar %s is not bound to this module and chunk (%s)' % (fn, ', '.join(bad)))


def meet(q_raw, q_parent):
    q = float(q_raw)
    if not math.isfinite(q):
        q = _INF
    return min(q, float(q_parent))


def intersect(run, name, raw, par):
    out = {}; cache = {}
    for k, v in raw.items():
        q = np.array(v, float)
        q[~np.isfinite(q)] = _INF
        out[k + '_raw'] = q.copy()
        for c, pp in enumerate(par):
            if pp is None:
                continue
            p, pl, pch = pp
            fn = os.path.join(run, 'store', 'L%02d' % pl, 'c%05d.%s.npz' % (pch, name))
            if fn not in cache:
                if not _complete(fn):
                    raise SystemExit('axmod: parent sidecar %s missing (addq walks levels in order; was it interrupted?)' % fn)
                E = np.load(fn)
                _parent_bound(run, name, fn, E, pl, pch)
                cache[fn] = (dict(zip(E['id'].tolist(), range(len(E['id'])))), E)
            ix, E = cache[fn]
            q[c] = meet(q[c], E[k][ix[p]])
        out[k] = q
    return out


def A(bg, boxes, elems, jets):
    """Mp_m, Hp_m, Fp_m (m <= 2), A_j_jp (1 <= j <= 3, jp <= j) and Maleph per cell, from the chunk's cpl and cpf sidecars;
    bg and jets are not used"""
    run, name, cfg = _ctx()
    c0 = time.process_time()
    boxes = np.asarray(boxes, float)
    L, ch, ids, par = locate(run, boxes, elems)
    if L == 0 and any(p is not None for p in par):
        raise SystemExit('axmod: a level-0 cell has a parent')
    chunk = os.path.join(run, 'store', 'L%02d' % L, 'c%05d.npz' % ch)
    Z = np.load(chunk)
    if not (np.array_equal(Z['box'], boxes) and np.array_equal(Z['id'], ids)):
        raise SystemExit('axmod: the boxes are not the chunk %s in order' % chunk)
    cn, fn_ = _names()
    C = _bound_input(run, cfg, chunk, 'cpl', cn, ids)
    F = _bound_input(run, cfg, chunk, 'cpf', fn_, ids)
    M = [C['M_%d' % m] for m in range(NEED_M + 1)]; H = [C['H_%d' % m] for m in range(NEED_M + 1)]
    FD = [F['FD_%d' % m] for m in range(NEED_M + 1)]; FY = [F['FY_%d' % m] for m in range(NEED_M + 1)]
    raw = outputs(M, H, FD, FY)
    if set(raw) != set(NAMES):
        raise SystemExit('axmod: names differ')
    out = intersect(run, name, raw, par)
    n = len(boxes)
    out['ax_cpu'] = np.full(n, (time.process_time() - c0) / n)
    out['ax_level'] = np.full(n, float(L))
    return out
