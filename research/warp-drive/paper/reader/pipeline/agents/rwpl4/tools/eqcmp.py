"""compare two runs' stores and levels array by array (meta and timing excluded)"""
import sys, os, glob, json
import numpy as np
a, b = sys.argv[1], sys.argv[2]
fa = sorted(os.path.relpath(f, a) for f in glob.glob(a + '/**/*.npz', recursive=True))
fb = sorted(os.path.relpath(f, b) for f in glob.glob(b + '/**/*.npz', recursive=True))
print('files', len(fa), len(fb), 'same names' if fa == fb else 'DIFFERENT NAMES: %s' % (set(fa) ^ set(fb)))
nd = 0; narr = 0
for f in fa:
    if f not in fb: continue
    A, B = np.load(os.path.join(a, f)), np.load(os.path.join(b, f))
    if sorted(A.files) != sorted(B.files):
        print('keys differ', f, set(A.files) ^ set(B.files)); nd += 1; continue
    for k in A.files:
        if k == 'meta': continue
        narr += 1
        x, y = A[k], B[k]
        if x.dtype != y.dtype or x.shape != y.shape or x.tobytes() != y.tobytes():
            print('DIFF', f, k); nd += 1
for f in ('DONE.json',):
    pa, pb = os.path.join(a, f), os.path.join(b, f)
    if os.path.exists(pa) or os.path.exists(pb):
        ja, jb = json.load(open(pa)), json.load(open(pb))
        for d in (ja, jb):
            for t in ('time', 'written', 'created'):
                d.pop(t, None)
        print('DONE.json', 'equal (times dropped)' if ja == jb else 'DIFFER: %s %s' % (ja, jb))
print('arrays compared %d, differences %d' % (narr, nd))
