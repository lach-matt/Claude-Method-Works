"""test fixture (not a WP-D store): a copy of a pilot store with a fabricated level 1 holding the 8 grid bisections of
one level-0 cell (box, elem, id, parent, plev only; no letters), so that addq's walk reaches a child whose parent has a
sidecar.  usage: mkfix.py SRC DST CHUNK [K]  (K: which cell of the chunk)"""
import sys, os, io, json, shutil, hashlib, math, numpy as np
src, dst, ch = sys.argv[1], sys.argv[2], int(sys.argv[3]); kc = int(sys.argv[4]) if len(sys.argv) > 4 else 0
G24 = 2.0 ** -24
if os.path.exists(dst):
    shutil.rmtree(dst)
shutil.copytree(src, dst)
def save(fn, **a):
    b = io.BytesIO(); np.savez(b, **a); d = b.getvalue()
    open(fn, 'wb').write(d); open(fn + '.sha256', 'w').write('%s  %s\n' % (hashlib.sha256(d).hexdigest(), os.path.basename(fn)))
Z = np.load(os.path.join(dst, 'store', 'L00', 'c%05d.npz' % ch))
p = int(Z['id'][kc]); box = Z['box'][kc]; el = Z['elem'][kc]
mid = [math.floor(0.5 * (lo + hi) / G24) * G24 for lo, hi in box]
kids = []
for bits in range(8):
    b = np.array([[box[d][0], mid[d]] if not (bits >> d) & 1 else [mid[d], box[d][1]] for d in range(3)])
    kids.append(b)
kids = np.array(kids); n = len(kids)
els = np.array([el] * n)
os.makedirs(os.path.join(dst, 'store', 'L01'), exist_ok=True)
save(os.path.join(dst, 'levels', 'L01.npz'), box=kids, elem=els, parent=np.full(n, p), plev=np.zeros(n, int), chunk=np.zeros(n, int))
save(os.path.join(dst, 'store', 'L01', 'c00000.npz'), box=kids, elem=els, id=np.arange(n), parent=np.full(n, p), plev=np.zeros(n, int))
print('fixture', dst, 'parent id', p, 'box', box.tolist())
