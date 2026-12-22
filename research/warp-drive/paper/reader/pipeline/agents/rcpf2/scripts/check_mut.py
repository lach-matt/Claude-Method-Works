"""R-WP-CPF2, check 7: cpfcheck2's acceptance rule under mutated sidecars.  Each mutation is applied to a fresh copy of RUN
(sidecar rewritten with a renewed .sha256, so completeness is not what fails), then cpfcheck2 runs and its problems are
recorded.  usage: check_mut.py RUN NAME MD5 MMAX IMAX SPLIT"""
import sys, os, json, glob, shutil, hashlib, subprocess
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
run, name, md5, mmax, imax, split = sys.argv[1:7]
mmax, imax = int(mmax), int(imax)


def sidecars(r):
    return sorted(glob.glob(os.path.join(r, 'store', 'L??', 'c?????.%s.npz' % name)))


def find(r, interior):
    for f in sidecars(r):
        E = np.load(f)
        ix = np.nonzero(E['cpf_interior'] == (1.0 if interior else 0.0))[0]
        if len(ix):
            return f, int(ix[0])
    return None, None


def rewrite(f, edit):
    E = dict(np.load(f))
    edit(E)
    tmp = f[:-4] + '.tmp.npz'
    np.savez(tmp, **E); os.replace(tmp, f)
    open(f + '.sha256', 'w').write(hashlib.sha256(open(f, 'rb').read()).hexdigest() + '\n')


def check(r):
    p = subprocess.run([sys.executable, os.path.join(os.environ.get('CODE', os.path.join(R, 'code')), 'cpfcheck2.py'), r, name, md5, str(mmax), str(imax), split],
                       capture_output=True, text=True, timeout=600)
    d = json.loads(p.stdout.strip().splitlines()[-1])
    return p.returncode, d['nprob'], d['problems']


def leaf_inf(E, i):
    for k in ('F_%d_0' % mmax, 'F_%d_0_raw' % mmax, 'FY_%d' % mmax, 'FY_%d_raw' % mmax):
        E[k] = E[k].copy(); E[k][i] = np.inf


def int_m0_inf(E, i):
    for k in ('F_0_0', 'F_0_0_raw', 'FY_0', 'FY_0_raw'):
        E[k] = E[k].copy(); E[k][i] = np.inf


def int_above_finite(E, i):
    for k in ('F_%d_0_raw' % mmax, 'FY_%d_raw' % mmax):
        E[k] = E[k].copy(); E[k][i] = 1.0


def leaf_as_interior(E, i):
    E['cpf_interior'] = E['cpf_interior'].copy(); E['cpf_interior'][i] = 1.0
    E['cpf_mhere'] = E['cpf_mhere'].copy(); E['cpf_mhere'][i] = float(imax)
    for k in [q for q in E if q.startswith(('F_', 'FD_', 'FY_')) and q.endswith('_raw')]:
        if int(k.split('_')[1]) > imax:
            E[k] = E[k].copy(); E[k][i] = np.inf


def child_over_parent(E, i):
    E['F_0_0'] = E['F_0_0'].copy(); E['F_0_0'][i] = max(E['F_0_0_raw'][i], E['F_0_0'][i]) * 1.01   # as max(raw, parent) would


def wpd_unknown(E, i):
    E['cpf_wpd'] = np.full(len(E['cpf_wpd']), -1.0)


def gf_other(E, i):
    m = json.loads(str(E['meta'])); m['gf_md5'] = 'f' * 32; E['meta'] = np.array(json.dumps(m))


res = {}
base = os.path.join(R, 'runs', 'mutbase'); shutil.rmtree(base, ignore_errors=True); shutil.copytree(run, base)
res['baseline'] = check(base)
cases = [('leaf +inf at m = MMAX', False, leaf_inf), ('interior +inf at m = 0 <= IMAX', True, int_m0_inf),
         ('interior finite Q_raw above IMAX', True, int_above_finite), ('a leaf flagged interior', False, leaf_as_interior)]
if os.environ.get('NEWCASES'):
    cases += [('cpf_wpd -1 (wpd.py not identified)', False, wpd_unknown), ('one sidecar with another gf_md5', False, gf_other)]
for nm, inter, ed in cases:
    r = os.path.join(R, 'runs', 'mut'); shutil.rmtree(r, ignore_errors=True); shutil.copytree(run, r)
    f, i = find(r, inter)
    if f is None:
        res[nm] = 'no such cell'; continue
    rewrite(f, lambda E: ed(E, i))
    res[nm] = dict(cell=(os.path.relpath(f, r), i), check=check(r))
    shutil.rmtree(r)
# a child whose Q exceeds its parent's: the first child cell of a level >= 1
r = os.path.join(R, 'runs', 'mut'); shutil.rmtree(r, ignore_errors=True); shutil.copytree(run, r)
fs = [f for f in sidecars(r) if '/L00/' not in f]
if fs:
    rewrite(fs[0], lambda E: child_over_parent(E, 0))
    res['child Q = 1.01 x max (a meet by max)'] = dict(cell=(os.path.relpath(fs[0], r), 0), check=check(r))
shutil.rmtree(r); shutil.rmtree(base)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(R, 'res', os.environ.get('OUT', 'check_mut.json')), 'w'), indent=1)
