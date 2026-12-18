"""R-WP-CPL: what the parent binding does on a copy of s1x_fresh: (a) a parent sidecar whose meta names another module md5
-> the child's addq stops; (b) a parent whose values were lowered (meta intact, sha rewritten) -> the child inherits them
and cplcheck passes"""
import sys, os, io, json, glob, shutil, hashlib, subprocess, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(A)
MOD = os.path.join(R, 'orig', 'code', 'cplmod.py'); CC = os.path.join(R, 'orig', 'code', 'cplcheck.py'); MD5 = '9b03fb522b6060ca9cc8af74ecc2e913'
WPD = os.path.join(A, 'wpdlike', 'wpd.py')
def put(fn, E):
    b = io.BytesIO(); np.savez(b, **E); d = b.getvalue()
    open(fn, 'wb').write(d); open(fn + '.sha256', 'w').write(hashlib.sha256(d).hexdigest() + '  ' + os.path.basename(fn) + '\n')
def run(cp, *args):
    env = dict(os.environ, WPCPL_RUN=cp, WPCPL_NAME='cpl')
    p = subprocess.run([sys.executable] + list(args), capture_output=True, text=True, env=env)
    return p.returncode, (p.stdout.strip().splitlines() or [''])[-1], (p.stderr.strip().splitlines() or [''])[-1]
for label in ('md5', 'lowered'):
    cp = os.path.join(A, 'bind_' + label); shutil.rmtree(cp, ignore_errors=True); shutil.copytree(os.path.join(A, 's1x_fresh'), cp)
    for f in glob.glob(os.path.join(cp, 'store', 'L01', 'c00000.cpl.npz*')):
        os.remove(f)
    old = dict(np.load(os.path.join(A, 's1x_fresh', 'store', 'L01', 'c00000.cpl.npz')))
    for f in sorted(glob.glob(os.path.join(cp, 'store', 'L00', 'c?????.cpl.npz'))):
        E = dict(np.load(f))
        if label == 'md5':
            m = json.loads(str(E['meta'])); m['module_md5'] = '0' * 32; E['meta'] = np.array(json.dumps(m))
        else:
            E['M_0'] = E['M_0'] * 0.5; E['M_0_raw'] = E['M_0_raw'] * 0.5
        put(f, E)
    rc, out, err = run(cp, WPD, 'addq', cp, 'cpl', MOD, 'both')
    print('%-8s addq rc=%d  out: %s  err: %s' % (label, rc, out, err[:160]))
    rc2, out2, err2 = run(cp, CC, cp, 'cpl', MD5)
    print('%-8s cplcheck rc=%d  %s %s' % (label, rc2, out2, err2[:120]))
    newf = os.path.join(cp, 'store', 'L01', 'c00000.cpl.npz')
    if os.path.exists(newf):
        N = np.load(newf)
        print('%-8s child M_0 before %s\n         child M_0 after  %s (raw %s)' % (label, old['M_0'], N['M_0'], N['M_0_raw']))
    shutil.rmtree(cp)
