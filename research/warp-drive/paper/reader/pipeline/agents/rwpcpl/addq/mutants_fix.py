"""R-WP-CPL: mutant sidecars against cplcheck.py (copies of s1x_fresh only)"""
import sys, os, io, json, glob, shutil, hashlib, subprocess, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(A)
CC = os.path.join(R, 'fixrun', 'code', 'cplcheck.py'); MD5 = '1f0b84383e2c55508a86c54ad709982e'
def put(fn, E):
    b = io.BytesIO(); np.savez(b, **E); d = b.getvalue()
    open(fn, 'wb').write(d); open(fn + '.sha256', 'w').write(hashlib.sha256(d).hexdigest() + '  ' + os.path.basename(fn) + '\n')
def case(label, mut):
    cp = os.path.join(A, 'mutf'); shutil.rmtree(cp, ignore_errors=True); shutil.copytree(os.path.join(R, 'fixrun', 'pilot', 's1x'), cp)
    mut(cp)
    p = subprocess.run([sys.executable, CC, cp, 'cpl', MD5], capture_output=True, text=True)
    last = (p.stdout.strip().splitlines() or [''])[0]
    err = p.stderr.strip().splitlines()[-1] if p.stderr.strip() else ''
    print('%-70s rc=%d  %s %s' % (label, p.returncode, last, ('| ' + err) if err else ''))
    shutil.rmtree(cp)
L1 = lambda cp: os.path.join(cp, 'store', 'L01', 'c00000.cpl.npz')
L0s = lambda cp: sorted(glob.glob(os.path.join(cp, 'store', 'L00', 'c?????.cpl.npz')))
def drop_q(cp):
    E = dict(np.load(L1(cp))); del E['M_2']; del E['M_2_raw']; put(L1(cp), E)
def drop_raw(cp):
    E = dict(np.load(L1(cp))); del E['M_2_raw']; put(L1(cp), E)
def drop_all_bulk(cp):
    E = dict(np.load(L1(cp)))
    for k in list(E):
        if k.startswith(('B_', 'Eo_', 'Ei_')): del E[k]
    put(L1(cp), E)
def lower_child(cp):
    E = dict(np.load(L1(cp))); E['M_0'] = E['M_0'] * 0.5; E['M_0_raw'] = E['M_0_raw'] * 0.5; put(L1(cp), E)
def raise_child(cp):
    E = dict(np.load(L1(cp))); E['M_0'] = E['M_0'] * 2; E['M_0_raw'] = E['M_0_raw'] * 2; put(L1(cp), E)
def child_q_above_raw(cp):
    E = dict(np.load(L1(cp))); E['M_0'] = E['M_0_raw'] * 1.01; put(L1(cp), E)
def parent_extra_key(cp):
    for f in L0s(cp):
        E = dict(np.load(f)); E['M_9'] = E['M_0']; E['M_9_raw'] = E['M_0_raw']; put(f, E)
def child_extra_key(cp):
    E = dict(np.load(L1(cp))); E['M_9'] = E['M_0']; E['M_9_raw'] = E['M_0_raw']; put(L1(cp), E)
def sha_only(cp):
    E = dict(np.load(L1(cp))); E['M_0'] = E['M_0'] * 2
    b = io.BytesIO(); np.savez(b, **E); open(L1(cp), 'wb').write(b.getvalue())      # sha not rewritten
def level_tamper(cp):
    fn = os.path.join(cp, 'levels', 'L01.npz'); Z = dict(np.load(fn)); Z['parent'] = Z['parent'] * 0 + 1
    b = io.BytesIO(); np.savez(b, **Z); open(fn, 'wb').write(b.getvalue())          # level file changed, its sha left stale
case('control: unmodified copy', lambda cp: None)
case('M_2 and M_2_raw deleted from the L01 sidecar (sha rewritten)', drop_q)
case('M_2_raw deleted only', drop_raw)
case('every bulk quantity deleted from the L01 sidecar', drop_all_bulk)
case('child M_0 and M_0_raw halved (still within parent)', lower_child)
case('child M_0 and M_0_raw doubled', raise_child)
case('child M_0 = 1.01 M_0_raw', child_q_above_raw)
case('parents carry an extra key M_9', parent_extra_key)
case('child carries an extra key M_9 its parent lacks', child_extra_key)
case('child value changed, sha not rewritten', sha_only)
case('levels/L01.npz parent changed, its sha256 stale', level_tamper)
