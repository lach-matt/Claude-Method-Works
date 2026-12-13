"""negative control for code_fix cpfcheck2's gf_md5 rule on a production store: copy a GF pilot run, drop gf_md5 from
one cpf2 sidecar's meta (sha256 renewed), run cpfcheck2; then set gf_md5 on all sidecars to another value."""
import sys, os, shutil, json, glob, hashlib, subprocess, numpy as np
src, dst, code, split = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
def mutate(fn, f):
    Z = dict(np.load(fn)); m = json.loads(str(Z['meta'])); f(m); Z['meta'] = np.array(json.dumps(m))
    tmp = fn + '.tmp.npz'; np.savez(tmp, **Z); os.replace(tmp, fn)
    open(fn + '.sha256', 'w').write(hashlib.sha256(open(fn, 'rb').read()).hexdigest() + '  ' + os.path.basename(fn) + '\n')
def check(tag):
    r = subprocess.run([sys.executable, os.path.join(code, 'cpfcheck2.py'), dst, 'cpf2', 'c097ac5a65143d1109d0bce12a11d4bf', '3', '0', split], capture_output=True, text=True)
    j = json.loads(r.stdout); print(tag, 'rc', r.returncode, 'nprob', j.get('nprob', len(j.get('problems', []))), j.get('problems', [])[:2], j.get('wpd'), j.get('gf_md5'))
for case in ('baseline', 'drop', 'all_other'):
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst, symlinks=True)
    fs = sorted(glob.glob(os.path.join(dst, 'store', 'L??', 'c?????.cpf2.npz')))
    if case == 'drop': mutate(fs[0], lambda m: m.pop('gf_md5', None))
    if case == 'all_other':
        for f in fs: mutate(f, lambda m: m.__setitem__('gf_md5', 'e' * 32))
    check(case)
shutil.rmtree(dst)
