"""reader-side check of the extras cplmod.py wrote into a WP-D store, independent of wpd.py verify (which does not check
an extra's module md5: R-WP-D n6).  For NAME in RUN, and for every complete chunk of every level:
  - config.json registers NAME with module md5 MD5 (when MD5 is given, it must equal it);
  - the sidecar cNNNNN.NAME.npz exists and matches its .sha256;
  - its meta names NAME, the registered md5, the run's background and the chunk's own sha256; its ids are the chunk's;
  - no value is NaN, no upper end is -inf and no lower end +inf, and Q <= Q_raw (>= for lower ends);
  - isotony: Q <= Q of the parent (>= for lower ends), the parent read from levels/Lxx.npz (plev, or L - 1).
usage: cplcheck.py RUN NAME [MD5]   exit 0 iff every check passes"""
import sys, os, json, glob, hashlib
import numpy as np

LOWER = ('T_lo', 'lamM_lo', 'Eo_', 'Ei_')
SKIP = ('id', 'meta', 'cpl_cpu', 'cpl_mmax', 'cpl_level')


def is_lower(k):
    return any(k.startswith(p) for p in LOWER)


def sha_ok(fn):
    return (os.path.exists(fn) and os.path.exists(fn + '.sha256') and
            hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0])


WANT = {'couplings': ('M',), 'bulk': ('B',), 'both': ('M', 'B')}


def expected(func, cases, mmax):
    """the names cplmod.names writes for FUNC (R-WP-CPL: the set is checked, not only the values present)"""
    want = WANT.get(func, ())
    ks = ['sqcO3', 'T_lo', 'lamM_lo', 'Krec0']
    if 'M' in want:
        for m in range(mmax + 1):
            ks += ['H_%d' % m, 'M_%d' % m, 'M_%d_p' % m, 'M_%d_m' % m, 'M_%d_par' % m]
    if 'B' in want:
        for c in cases:
            ks += ['B_%d_%d_%s' % (k, l, c) for k in range(4) for l in range(k, 4)]
            ks += ['Eo_0_%s' % c, 'Eo_2_%s' % c, 'Eo_3_%s' % c, 'Ei_1_%s' % c, 'Ei_2_%s' % c, 'Ei_3_%s' % c]
    return set(ks)


def check(run, name, md5=None, out=print):
    run = os.path.abspath(run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    bad = []
    ex = cfg.get('extras', {}).get(name)
    if ex is None:
        return ['%s is not registered in config.json' % name]
    reg = ex['md5']
    if md5 and reg != md5:
        bad.append('config.json registers md5 %s, expected %s' % (reg, md5))
    lev = {}
    for f in sorted(glob.glob(os.path.join(run, 'levels', 'L??.npz'))):
        L = int(os.path.basename(f)[1:3]); Z = np.load(f)
        lev[L] = dict(parent=Z['parent'], chunk=Z['chunk'],
                      plev=Z['plev'] if 'plev' in Z.files else np.full(len(Z['box']), L - 1))
    vals = {}                                 # (level, global index) -> sidecar row, filled level by level
    nchunk = ncell = 0
    for L in sorted(lev):
        for f in sorted(glob.glob(os.path.join(run, 'store', 'L%02d' % L, 'c?????.npz'))):
            if not sha_ok(f):
                continue
            sc = f[:-4] + '.' + name + '.npz'
            if not sha_ok(sc):
                bad.append('%s: sidecar missing or checksum wrong' % sc); continue
            Z = np.load(f); E = np.load(sc); m = json.loads(str(E['meta']))
            want = dict(name=name, module_md5=reg, background=cfg['background'], chunk_sha256=open(f + '.sha256').read().split()[0])
            wrong = [k for k in want if m.get(k) != want[k]]
            if wrong:
                bad.append('%s: meta disagrees in %s' % (sc, ', '.join(wrong)))
            if not np.array_equal(E['id'], Z['id']):
                bad.append('%s: ids differ from the chunk' % sc); continue
            ks = [k for k in E.files if k not in SKIP and not k.endswith('_raw')]
            cases = list(cfg['cases']) if cfg['mode'] == 'prov' else [cfg['case']]
            mm = int(E['cpl_mmax'][0]) if 'cpl_mmax' in E.files and len(E['cpl_mmax']) else 3
            exp = expected(ex.get('func'), cases, mm)
            if set(ks) != exp or any(k + '_raw' not in E.files for k in ks):
                bad.append('%s: names differ from %s\'s (missing %s, extra %s, raw missing %s)' % (sc, ex.get('func'),
                           sorted(exp - set(ks))[:4], sorted(set(ks) - exp)[:4], [k for k in ks if k + '_raw' not in E.files][:4]))
                continue
            for k in ks:
                q, r = E[k], E[k + '_raw']
                if is_lower(k):
                    ok = not np.any(np.isnan(q)) and np.all(q >= r) and not np.any(q == np.inf)
                else:
                    ok = not np.any(np.isnan(q)) and np.all(q <= r) and not np.any(q == -np.inf)
                if not ok:
                    bad.append('%s: %s fails Q vs Q_raw or its range' % (sc, k))
            for row, gid in enumerate(Z['id'].tolist()):
                vals[(L, gid)] = {k: float(E[k][row]) for k in ks}
                p = int(lev[L]['parent'][gid])
                if p >= 0:
                    pv = vals.get((int(lev[L]['plev'][gid]), p))
                    if pv is None:
                        bad.append('%s: cell %d: parent (%d, %d) has no sidecar' % (sc, gid, int(lev[L]['plev'][gid]), p)); continue
                    for k in ks:
                        if k not in pv:
                            bad.append('%s: cell %d: %s absent from the parent' % (sc, gid, k)); continue
                        if (vals[(L, gid)][k] < pv[k]) if is_lower(k) else (vals[(L, gid)][k] > pv[k]):
                            bad.append('%s: cell %d: %s not within its parent' % (sc, gid, k))
                ncell += 1
            nchunk += 1
    out('cplcheck %s %s: %d chunks, %d cells, %d problems' % (os.path.basename(run), name, nchunk, ncell, len(bad)))
    return bad


if __name__ == '__main__':
    b = check(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    for x in b[:20]:
        print('  ' + x)
    sys.exit(1 if b else 0)
