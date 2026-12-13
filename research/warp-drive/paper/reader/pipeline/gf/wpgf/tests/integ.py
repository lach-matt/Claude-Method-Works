"""WP-GF integration test of the patched wpd.py (patch/wpd_v1_gf.py) in a scratch tree and a scratch run, never p1A:
  1. ptree = fix/code + patch/wpd_v1_gf.py as wpd.py + gf/{gffix.py, gphi_gf.py};  srun = p1A's config (run path
     changed), case_cache.npz and blocks linked (read only), and a level 0 of the cells given, one chunk.
  2. gf_install refuses a gffix.py whose md5 is not the pinned one (negative control), accepts the pinned one.
  3. (stage 'work') `wpd.py work srun 0 0` end to end: the chunk record carries gf_md5; failed count; k3.
  3b. (stage 'addq') `wpd.py addq srun gfprobe tests/addq_probe.py probe`: gffix is active in the addq process; radii.
  4b. (stage 'cmdgphi') the worker's route `wpd.py gphi srun 2 2`, seeded from p1A's (2,2) checkpoint, stand-in engine.
  4. (stage 'gphi') gphi_gf.run_element on srun's element (1,2) with a stand-in for phic.gphi_cells (synthetic bounds,
     no engine): the record is written in cmd_gphi's format, and `wpd.py verify srun` reads it.
usage: integ.py STAGE [CELL_IDS]"""
import sys, os, json, shutil, subprocess, hashlib
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
G = S + '/wpgf'; RUN = S + '/wpdp/runs/p1A'
PT = G + '/ptree'; SR = G + '/srun'
import numpy as np


def md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def build(ids, sr=None, tree=True):
    D_ = sr or SR
    if tree and os.path.exists(PT):
        shutil.rmtree(PT)
    if tree:
        shutil.copytree(G + '/fix/code', PT + '/code')
        shutil.copytree(G + '/orig/ref', PT + '/ref')
        shutil.copy(G + '/patch/wpd_v1_gf.py', PT + '/wpd.py')
        os.makedirs(PT + '/gf'); shutil.copy(G + '/fix/gf/gffix.py', PT + '/gf/'); shutil.copy(G + '/fix/gf/gphi_gf.py', PT + '/gf/')
    if os.path.exists(D_):
        shutil.rmtree(D_)
    os.makedirs(D_ + '/levels'); os.makedirs(D_ + '/store/L00')
    cfg = json.load(open(RUN + '/config.json')); cfg['run'] = D_
    json.dump(cfg, open(D_ + '/config.json', 'w'), indent=1)
    os.symlink(RUN + '/case_cache.npz', D_ + '/case_cache.npz'); os.symlink(RUN + '/blocks', D_ + '/blocks')
    Z = np.load(RUN + '/levels/L00.npz')
    sel = np.array(ids, int)
    lev = {k: Z[k][sel] for k in Z.files if k != 'nchunk'}
    lev['chunk'] = np.zeros(len(sel), np.int64); lev['nchunk'] = np.array(1)
    np.savez(D_ + '/levels/L00.npz', **lev)
    # wpd.complete() wants the checksum beside the plan (atomic_savez's format), or load_level returns None
    open(D_ + '/levels/L00.npz.sha256', 'w').write('%s  L00.npz\n' % hashlib.sha256(open(D_ + '/levels/L00.npz', 'rb').read()).hexdigest())
    print('built %s and %s (level 0: cells %s of p1A)' % (PT, D_, ids[:4] + ['...'] if len(ids) > 4 else ids))


def main():
    stage = sys.argv[1]
    if stage == 'build':
        build([int(x) for x in sys.argv[2:]] or [784, 776]); return
    if stage == 'install':
        r = subprocess.run([sys.executable, '-c', 'import sys; sys.path.insert(0, %r); import wpd; cfg = wpd.cfg_load(%r); '
                            'print("gf_install ->", wpd.gf_install(cfg)); import prodbg; '
                            'print("ProdBackground.cell_jets is", prodbg.ProdBackground.cell_jets.__module__, prodbg.ProdBackground.cell_jets.__name__)' % (PT, SR)],
                           capture_output=True, text=True)
        print(r.stdout.strip(), r.stderr.strip()[-300:], 'rc', r.returncode)
        bad = PT + '/gf/gffix.py'; keep = open(bad).read()
        open(bad, 'a').write('\n# one byte more\n')
        r2 = subprocess.run([sys.executable, '-c', 'import sys; sys.path.insert(0, %r); import wpd; wpd.gf_install(wpd.cfg_load(%r))' % (PT, SR)],
                            capture_output=True, text=True)
        open(bad, 'w').write(keep)
        print('neg: a gffix.py with another md5 ->', 'refused (rc %d): %s' % (r2.returncode, r2.stderr.strip()[-160:]) if r2.returncode else 'ACCEPTED (FAIL)')
        return
    if stage == 'work':
        r = subprocess.run([sys.executable, PT + '/wpd.py', 'work', SR, '0', '0'], capture_output=True, text=True)
        print(r.stdout[-1500:], r.stderr[-800:], 'rc', r.returncode)
        Z = np.load(SR + '/store/L00/c00000.npz'); m = json.loads(str(Z['meta']))
        print('record: gf_md5', m.get('gf_md5'), 'wpd_md5', m.get('wpd_md5'), 'failed', m['failed'], 'k3_1A', Z['k3_1A'].tolist(),
              'L1', Z['L1'].tolist(), 'msgs', m['msgs'][:2])
        return
    if stage == 'addq':
        # the patched addq installs the fixed blend in its own process (cplmod reaches bg.cell_jets the same way)
        r = subprocess.run([sys.executable, PT + '/wpd.py', 'addq', SR, 'gfprobe', G + '/tests/addq_probe.py', 'probe'],
                           capture_output=True, text=True)
        print(r.stdout[-600:], r.stderr[-600:], 'rc', r.returncode)
        E = np.load(SR + '/store/L00/c00000.gfprobe.npz'); m = json.loads(str(E['meta']))
        print('addq record: gf_md5', m.get('gf_md5'), 'gf_active', E['gf_active'].tolist(), 'rad_now', E['rad_now'].tolist(),
              'rad_off', E['rad_off'].tolist())
        return
    if stage == 'cmdgphi':
        # the worker's route end to end: `wpd.py gphi srun 2 2` (the patched cmd_gphi -> gphi_gf.run_element), seeding from
        # a copy of p1A's original (2,2) checkpoint, with a stand-in for phic.gphi_cells (no engine); then verify
        os.makedirs(SR + '/gphi', exist_ok=True)
        shutil.copy(RUN + '/gphi/el_2_2.json', SR + '/gphi/el_2_2.json')
        # policy A through the CLI: seed every finished original batch except 3 (the junk one), then let the worker route compute
        for k in (1, 2):
            rs = subprocess.run([sys.executable, PT + '/gf/gphi_gf.py', 'seed', SR, '2', '2', '--seed', 'keep', '--redo', '3'],
                                capture_output=True, text=True)
            print('seed (%s):' % ('first' if k == 1 else 'again, must refuse'), rs.stdout.strip()[-260:], rs.stderr.strip()[-160:], 'rc', rs.returncode)
        code = ('''
import sys, runpy, numpy as np
PT, SR = %r, %r
sys.path[:0] = [PT + '/code/eng', PT + '/code', PT]
import phic
def standin(bg, cells, *a, **kw):
    n = len(cells); v = 1.0 + cells[:, 1, 1]
    return {q: dict(GJ=np.tile(v, (7 ** q, 1)), Gmax=v.copy(), Garg=np.zeros(n, int), Gw=v.copy()) for q in range(4)}, {}
phic.gphi_cells = standin
sys.argv = [PT + '/wpd.py', 'gphi', SR, '2', '2']
runpy.run_path(PT + '/wpd.py', run_name='__main__')
''' % (PT, SR))
        r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True)
        print(r.stdout[-700:], r.stderr[-700:], 'rc', r.returncode)
        Z = np.load(SR + '/store/gphi/el_2_2.npz'); m = json.loads(str(Z['meta']))
        orig = json.load(open(RUN + '/gphi/el_2_2.json'))['done']['0']
        print('record Grho', float(Z['Grho']), 'gf', {q: m['gf'][q] for q in ('seed_mode', 'seeded_batches', 'provenance', 'residue_cells')},
              'seeded batches 0-2 unchanged:', all(json.load(open(SR + '/gphi/el_2_2.gf.json'))['done'][b] ==
                                                   json.load(open(RUN + '/gphi/el_2_2.json'))['done'][b] for b in ('0', '1', '2')))
        v = subprocess.run([sys.executable, PT + '/wpd.py', 'verify', SR], capture_output=True, text=True)
        print('verify:', '\n'.join(l for l in v.stdout.splitlines() if 'gphi' in l or 'verify' in l or 'level' in l), 'rc', v.returncode)
        r2 = subprocess.run([sys.executable, PT + '/wpd.py', 'gphi', SR, '2', '2'], capture_output=True, text=True)
        print('again:', r2.stdout.strip()[-200:], 'rc', r2.returncode)
        return
    if stage == 'regress':
        # a finished chunk of p1A recomputed whole (its cells, in its order, one batch of 32, its level's parent fields) by the
        # patched `wpd.py work` in a scratch run: every stored array must come out bit for bit (a chunk with no residue cell)
        ch = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        Zs = np.load(RUN + '/store/L00/c%05d.npz' % ch); ids = [int(x) for x in Zs['id']]
        SR3 = G + '/srun3'
        build(ids, sr=SR3, tree=False)
        r = subprocess.run([sys.executable, PT + '/wpd.py', 'work', SR3, '0', '0'], capture_output=True, text=True)
        print(r.stdout[-300:], r.stderr[-300:], 'rc', r.returncode)
        Z = np.load(SR3 + '/store/L00/c00000.npz'); m = json.loads(str(Z['meta'])); ms = json.loads(str(Zs['meta']))
        keys = [k for k in Zs.files if k not in ('meta', 'id')]
        diff = [k for k in keys if not np.array_equal(Zs[k], Z[k], equal_nan=Zs[k].dtype.kind == 'f')]
        print('regress c%05d (%d cells, stored wpd_md5 %s) -> patched (wpd_md5 %s, gf_md5 %s): %d of %d arrays bit for bit; differ: %s; '
              'ids map: %s; cpu %.1f s (stored %.1f s)' % (ch, len(ids), ms.get('wpd_md5'), m.get('wpd_md5'), m.get('gf_md5'),
              len(keys) - len(diff), len(keys), diff, bool(np.array_equal(np.array(ids)[Z['id']], Zs['id'])), m['cpu_s'], ms['cpu_s']))
        shutil.rmtree(SR3, ignore_errors=True)
        return
    if stage == 'selftests':
        # the wpd.py selftests of both patched versions, each in a scratch tree (they write and remove a wpdst_ directory)
        L4T = G + '/ptree_l4'
        if os.path.exists(L4T):
            shutil.rmtree(L4T)
        shutil.copytree(S + '/rwpl4/code_fix/wpdp', L4T, ignore=shutil.ignore_patterns('run', '__pycache__', 'wpdst_*'))
        shutil.copy(G + '/patch/wpd_l4_gf.py', L4T + '/wpd.py')
        os.makedirs(L4T + '/gf', exist_ok=True); shutil.copy(G + '/fix/gf/gffix.py', L4T + '/gf/'); shutil.copy(G + '/fix/gf/gphi_gf.py', L4T + '/gf/')
        for t in (PT, L4T):
            r = subprocess.run([sys.executable, t + '/wpd.py', 'selftest'], capture_output=True, text=True)
            print(t, 'wpd.py md5', md5f(t + '/wpd.py'), '->', (r.stdout.strip().splitlines() or [''])[-1], r.stderr.strip()[-300:], 'rc', r.returncode)
            fails = [l for l in r.stdout.splitlines() if 'FAIL' in l]
            print('   failing lines:', fails[:5])
        return
    if stage == 'gphi':
        sys.path[:0] = [PT, PT + '/gf']
        import wpd as W
        import gphi_gf as GG
        cfg, D, case, PB, bg, grid, cells, bt, batches = GG.setup(SR, 1, 2)
        k = {}

        def standin(bg, cells, *a, **kw):
            n = len(cells); v = 1.0 + cells[:, 1, 1]        # synthetic: depends on the cell
            return {q: dict(GJ=np.tile(v, (7 ** q, 1)), Gmax=v.copy(), Garg=np.zeros(n, int), Gw=v.copy()) for q in range(4)}, {}
        PB.PH.gphi_cells = standin
        r, R = GG.run_element(SR, 1, 2)
        Z = np.load(SR + '/store/gphi/el_1_2.npz'); m = json.loads(str(Z['meta']))
        print('record keys', sorted(Z.files), 'Grho', float(Z['Grho']), 'want', 1.0 + cells[:, 1, 1].max(), 'gf', {q: m['gf'][q] for q in ('gffix_md5', 'provenance', 'seeded_batches')})
        v = subprocess.run([sys.executable, PT + '/wpd.py', 'verify', SR], capture_output=True, text=True)
        print('verify:', '\n'.join(l for l in v.stdout.splitlines() if 'gphi' in l or 'verify' in l))
        print('chunks.log:', open(SR + '/chunks.log').read().strip().splitlines()[-1])
        return


if __name__ == '__main__':
    main()
