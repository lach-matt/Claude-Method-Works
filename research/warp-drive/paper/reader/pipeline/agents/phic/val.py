"""validation driver: gres5 floats (fl/) at nodes inside cells vs phic enclosures"""
import sys, os, json, glob, subprocess, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def run_gres(seed, cells, lay, tag, nper=(3, 3, 3), timeout=5400):
    """gres5 on the nodes of each cell (nper nodes per axis, endpoints included); returns per cell dict of maxima"""
    out = []
    for ic, c in enumerate(cells):
        tg = np.linspace(c[0][0], c[0][1], nper[0]); sg = np.linspace(c[1][0], c[1][1], nper[1]); xg = np.linspace(c[2][0], c[2][1], nper[2])
        d = os.path.join(HERE, 'fl', 'run_%s_%d' % (tag, ic))
        os.makedirs(d, exist_ok=True)
        gp = os.path.join(d, 'grid.npz')
        np.savez(gp, tg=tg, sg=sg, xg=xg)
        nchunk = len(tg) * ((len(sg) + 1) // 2)
        env = dict(os.environ, GRES_BS='2', GRES_NPH='4', GRES_K5='3', GRES_NOG='1', GRES_LAYOUTS=lay)
        if not glob.glob(os.path.join(d, 'out', '*.npz')) or len(glob.glob(os.path.join(d, 'out', '*.npz'))) < nchunk:
            t0 = time.time()
            subprocess.run([sys.executable, 'gres5.py', str(seed), gp, '0', str(nchunk), os.path.join(d, 'out')], cwd=os.path.join(HERE, 'fl'),
                           env=env, check=True, timeout=timeout, stdout=subprocess.DEVNULL)
            print('gres5 cell %d: %.0f s' % (ic, time.time() - t0), flush=True)
        recs = []
        for f in sorted(glob.glob(os.path.join(d, 'out', '*.npz'))):
            Z = np.load(f, allow_pickle=True)
            for r in Z['res']:
                recs.append(r)
        out.append(recs)
    return out


def node_max(recs, el, mu, key):
    """max over the nodes of record field key (array (5, nv)) for the element el and mu"""
    acc = None
    for r in recs:
        if tuple(r['el']) != tuple(el) or abs(r['mu'] / mu - 1) > 1e-9:
            continue
        a = np.where(np.asarray(r['mask'], bool)[None], r[key], -np.inf)
        m = np.nanmax(np.where(np.isnan(a), -np.inf, a), axis=1)
        acc = m if acc is None else np.maximum(acc, m)
    return acc
