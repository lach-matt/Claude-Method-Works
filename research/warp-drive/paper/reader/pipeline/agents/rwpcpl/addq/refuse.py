"""R-WP-CPL: cplmod's refusals happen before addq registers the NAME in config.json (copies of s1x_clean: s1x_fresh with every sidecar and the extras record removed)"""
import os, sys, json, shutil, subprocess, hashlib
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'addq')
WPD = os.path.join(A, 'wpdlike', 'wpd.py')
NEW = os.path.join(R, 'fixrun', 'code', 'cplmod.py'); OLD = os.path.join(R, 'orig', 'code', 'cplmod.py')
def md5(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()
def case(label, mod, name, envrun, envname, alter=None):
    cp = os.path.join(A, 'ref_' + label); shutil.rmtree(cp, ignore_errors=True); shutil.copytree(os.path.join(A, 's1x_clean'), cp)
    cf = os.path.join(cp, 'config.json')
    if alter:
        c = json.load(open(cf)); alter(c); open(cf, 'w').write(json.dumps(c, indent=1))
    before = md5(cf)
    env = dict(os.environ)
    env.pop('WPCPL_RUN', None); env.pop('WPCPL_NAME', None)
    if envrun: env['WPCPL_RUN'] = envrun(cp)
    if envname: env['WPCPL_NAME'] = envname
    p = subprocess.run([sys.executable, WPD, 'addq', cp, name, mod, 'couplings'], env=env, capture_output=True, text=True, timeout=900)
    after = md5(cf); ex = json.load(open(cf)).get('extras', {})
    side = sum(1 for d, _, fs in os.walk(os.path.join(cp, 'store')) for f in fs if '.%s.npz' % name in f)
    print('%-38s %s rc=%d  config.json %s  extras=%s  sidecars=%d  | %s' % (label, md5(mod)[:8], p.returncode,
          'unchanged' if before == after else 'CHANGED', sorted(ex), side, (p.stderr.strip().splitlines() or [''])[-1][:150]))
    shutil.rmtree(cp)
def badeng(c): c['engine']['code/prodbg.py'] = '0' * 32
case('fixed: engine record differs', NEW, 'cpl', lambda cp: cp, 'cpl', badeng)
case('fixed: WPCPL_NAME differs from NAME', NEW, 'cpl', lambda cp: cp, 'cplx')
case('fixed: WPCPL_RUN differs from RUN', NEW, 'cpl', lambda cp: os.path.join(A, 's1x_clean'), 'cpl')
case('fixed: no environment', NEW, 'cpl', None, None)
case('original: WPCPL_RUN differs from RUN', OLD, 'cpl', lambda cp: os.path.join(A, 's1x_clean'), 'cpl')
case('original: no environment', OLD, 'cpl', None, None)
