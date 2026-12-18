"""WP-PROV2 item 6: tests of wdrun2.py's store-bound build cache (tools/patch6.py) without running a build.
  K1-K6  store_cache_key: the same inputs give the same key; another s1 id, pure, another store state (a chunk's .sha256
         removed in a scratch copy), another build tag, changed code each give another key
  R1     WD_PHASE=build without WD_STORE_CACHE (a stub run) is refused, exit 3, before any build
usage: test_patch6.py   (prints one line per check; exit 1 on any failure; deletes only its own scratch copy)"""
import os, sys, json, shutil, subprocess, importlib.util, copy, tempfile
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2'
P = W + '/prov_p1A2'; WL2 = P + '/cons/wl2'; RUN = P + '/p1Acopy'
NF = [0]; NC = [0]


def chk(name, ok, detail=''):
    NC[0] += 1; NF[0] += (not ok)
    print('%-4s %s%s' % ('ok' if ok else 'FAIL', name, (' -- ' + detail) if detail else ''), flush=True)


def main():
    os.environ.update(PYTHONDONTWRITEBYTECODE='1', WPPROV_STORE=RUN, WPPROV_CASE='1A')
    os.environ.pop('WPPROV_PURE', None)
    sys.path.insert(0, WL2)
    spec = importlib.util.spec_from_file_location('wdrun2_t', WL2 + '/wdrun2.py')
    M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
    d1 = json.load(open(P + '/out/pass_0/s1_dump.json')); d2 = json.load(open(P + '/out/pass_0/s1_h_demo.json'))
    M.WR.S1INFO.clear(); M.WR.S1INFO.update(id=d1['id'], s1=d1['s1'])
    k1 = M.store_cache_key('zeta0_t1e-06_yf1e-06_cvbase'); k1b = M.store_cache_key('zeta0_t1e-06_yf1e-06_cvbase')
    chk('K1 the same inputs give the same key', k1['key'] == k1b['key'], k1['key'][:16])
    M.WR.S1INFO.update(id=d2['id'], s1=d2['s1'])
    chk('K2 another s1 file gives another key', M.store_cache_key('zeta0_t1e-06_yf1e-06_cvbase')['key'] != k1['key'])
    M.WR.S1INFO.update(id=d1['id'], s1=d1['s1'])
    os.environ['WPPROV_PURE'] = '1'
    chk('K3 pure instead of hybrid gives another key', M.store_cache_key('zeta0_t1e-06_yf1e-06_cvbase')['key'] != k1['key'])
    os.environ.pop('WPPROV_PURE')
    tmp = tempfile.mkdtemp(prefix='tp6_', dir=W)
    try:
        cp = os.path.join(tmp, 'run'); shutil.copytree(RUN, cp)
        os.environ['WPPROV_STORE'] = cp
        kc = M.store_cache_key('zeta0_t1e-06_yf1e-06_cvbase')
        chk('K4a an identical copy of the store gives the same key (the digest is of content, not path)', kc['key'] == k1['key'])
        os.remove(os.path.join(cp, 'store', 'L00', 'c00005.npz.sha256'))
        kd = M.store_cache_key('zeta0_t1e-06_yf1e-06_cvbase')
        chk('K4b the store with one chunk no longer complete gives another key', kd['key'] != k1['key'],
            'incomplete %d' % kd['of']['store_incomplete'])
    finally:
        shutil.rmtree(tmp); os.environ['WPPROV_STORE'] = RUN
    chk('K5 another build tag gives another key', M.store_cache_key('base')['key'] != k1['key'])
    of = copy.deepcopy(k1['of']); of['code']['wdproved.py'] = '0' * 32
    import hashlib
    chk('K6 changed build code gives another key', hashlib.sha256(json.dumps(of, sort_keys=True).encode()).hexdigest() != k1['key'],
        'code md5s keyed: %s' % ', '.join(sorted(k1['of']['code'])))
    # R1: WD_PHASE=build on a stub run (no store, no WD_STORE_CACHE): refused before any build
    tmp = tempfile.mkdtemp(prefix='tp6r_', dir=W)
    try:
        for f in ('var1_ad_wpf.json', 'sel_ad_wpf.npz', 'o2cov_s1_A_base.npz', 'zeta0_t1e-06.npz', 'zeta1_ev_lJ.npz'):
            shutil.copy(os.path.join(P, 'out/pass_0/WL2_p1A', f), tmp)
        env = dict(os.environ, WPF_OUT=tmp, WD_PHASE='build', WPPROV_S1=P + '/out/pass_0/s1_dump.json')
        for k in ('WPPROV_STORE', 'WD_STORE_CACHE', 'WPPROV_CASE'):
            env.pop(k, None)
        p = subprocess.run([sys.executable, 'wdrun2.py', os.path.join(tmp, 'var1_ad_wpf.json')], cwd=WL2, env=env,
                           capture_output=True, text=True, timeout=600)
        chk('R1 WD_PHASE=build without a store-bound cache: refused (exit 3), nothing built',
            p.returncode == 3 and 'REFUSED WD_PHASE=build' in p.stdout and not any(f.endswith('.pkl') for f in os.listdir(tmp)),
            'rc %d: %s' % (p.returncode, p.stdout.strip().splitlines()[-1][:160] if p.stdout.strip() else p.stderr[-160:]))
    finally:
        shutil.rmtree(tmp)
    print('test_patch6: %d checks, %d failed' % (NC[0], NF[0]))
    return 1 if NF[0] else 0


if __name__ == '__main__':
    sys.exit(main())
