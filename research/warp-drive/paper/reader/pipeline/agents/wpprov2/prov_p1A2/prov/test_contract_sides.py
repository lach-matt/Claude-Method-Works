"""WP-PROV2 item 8: contract.py's cpl and cpf2 columns, which rwpd_s1 (the real level 1 used by contract's selftest)
cannot exercise because it has no sidecars.  On a scratch copy of rwpd_s1, each chunk of levels 0 and 1 gets a .cpl and
a .cpf2 sidecar in the layout the frozen modules write (id, meta, 1-d float columns, a .sha256 beside it); the values are
synthetic and chosen so the answer is known exactly.  Then contraction(points=False) must report:
  S1  cpl:X child/parent = 0.5 exactly at every child, cpf2:Y = 0.25, and the stored letters unchanged;
  S2  a column of a different length (not 1-d per cell) is left out;
  S3  a sidecar off its .sha256 is not read: that chunk's children count as non-finite, never as values;
  S4  a run with no sidecars reports letters only (no cpl: or cpf2: key).
usage: prov/test_contract_sides.py RWPD_S1 ENGINE_DIR   (scratch under ../test, removed after)"""
import os, sys, shutil, tempfile, hashlib, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import contract as CT


def write_side(fn, ids, cols):
    np.savez(fn, id=np.asarray(ids), meta=np.array(json.dumps({'synthetic': True})), **cols)
    open(fn + '.sha256', 'w').write('%s  %s\n' % (hashlib.sha256(open(fn, 'rb').read()).hexdigest(), os.path.basename(fn)))


def main(src, eng):
    fails = 0
    def ok(name, cond, extra=''):
        nonlocal fails
        print('%s %s %s' % ('ok  ' if cond else 'FAIL', name, extra)); fails += 0 if cond else 1
    tmp = tempfile.mkdtemp(prefix='ctsides_', dir=os.path.join(HERE, '..', 'test'))
    try:
        run = os.path.join(tmp, 'run'); shutil.copytree(src, run, ignore=shutil.ignore_patterns('pack'))
        base = CT.contraction(eng, run, points=False, log=lambda s: None)['by_level']['1']['quantities']
        ok('S4 no sidecars: letters only', not any(k.startswith(('cpl:', 'cpf2:')) for k in base), '(%d keys)' % len(base))
        P0 = dict(np.load(os.path.join(run, 'levels', 'L00.npz'))); P1 = dict(np.load(os.path.join(run, 'levels', 'L01.npz')))
        par = P1['parent'].astype(int)
        for lev, P in ((0, P0), (1, P1)):
            for c in range(int(P['nchunk'])):
                fn = os.path.join(run, 'store', 'L%02d' % lev, 'c%05d.npz' % c)
                ids = np.load(fn)['id']
                if lev == 0:
                    x = 10.0 + ids; y = 3.0 + 2 * ids
                else:
                    x = 0.5 * (10.0 + par[ids]); y = 0.25 * (3.0 + 2 * par[ids])
                write_side(fn[:-4] + '.cpl.npz', ids, {'X': x.astype(float), 'X_raw': x.astype(float), 'odd': np.zeros(len(ids) + 1)})
                write_side(fn[:-4] + '.cpf2.npz', ids, {'Y': y.astype(float)})
        Q = CT.contraction(eng, run, points=False, log=lambda s: None)['by_level']['1']['quantities']
        qx, qy = Q.get('cpl:X', {}).get('child_over_parent', {}), Q.get('cpf2:Y', {}).get('child_over_parent', {})
        ok('S1 cpl:X child/parent = 0.5 at every child', qx.get('n') == len(par) and qx.get('min') == 0.5 == qx.get('max'), json.dumps(qx))
        ok('S1 cpf2:Y child/parent = 0.25 at every child', qy.get('n') == len(par) and qy.get('min') == 0.25 == qy.get('max'), json.dumps(qy))
        ok('S1 the letters\' ratios are unchanged by the sidecars', all(Q[k] == base[k] for k in base))
        ok('S2 a column that is not one value per cell is left out', 'cpl:odd' not in Q)
        fn = os.path.join(run, 'store', 'L01', 'c00000.cpl.npz')
        n0 = len(np.load(fn)['id'])
        with open(fn, 'ab') as f:
            f.write(b'\0')
        Q2 = CT.contraction(eng, run, points=False, log=lambda s: None)['by_level']['1']['quantities']
        q2 = Q2['cpl:X']['child_over_parent']
        ok('S3 a sidecar off its .sha256 is not read: its children are non-finite', q2.get('nonfinite') == n0 and q2.get('n') == len(par) - n0,
           json.dumps(q2))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print('%d checks, %d failed' % (6, fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
