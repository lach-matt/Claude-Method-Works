"""R-WP-AX: simulate an axmod bug at one interior cell of a COPY of a store: lower KEY (raw and Q) at the first cell that has
children, by FACTOR, and carry it into the children's Q as the module would (Q = min(raw, parent Q)); rewrite the sidecars
and their .sha256 so that binding and meet stay consistent.  usage: tamper.py RUN NAME KEY FACTOR"""
import sys, os, glob, json, hashlib, io
import numpy as np
run, name, key, fac = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
lev = {}
for f in sorted(glob.glob(os.path.join(run, 'levels', 'L??.npz'))):
    Z = np.load(f); lev[int(os.path.basename(f)[1:3])] = Z
side = {}                                         # (L, id) -> (sidecar file, index)
for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.%s.npz' % name))):
    L = int(f.split(os.sep)[-2][1:]); E = np.load(f)
    for c, i in enumerate(E['id'].tolist()):
        side[(L, i)] = (f, c)
par = None
for L in sorted(lev):
    if L == 0: continue
    for i, p in enumerate(lev[L]['parent'].tolist()):
        pl = int(lev[L]['plev'][i]) if 'plev' in lev[L].files else L - 1
        if p >= 0 and (pl, p) in side and (L, i) in side:
            par = (pl, p); break
    if par: break
kids = [(L, i) for L in lev if L > 0 for i, p in enumerate(lev[L]['parent'].tolist())
        if p == par[1] and (int(lev[L]['plev'][i]) if 'plev' in lev[L].files else L - 1) == par[0] and (L, i) in side]
def rewrite(f, upd):
    E = dict(np.load(f)); 
    for k, (c, v) in upd.items():
        a = E[k].copy(); a[c] = v; E[k] = a
    b = io.BytesIO(); np.savez(b, **E); data = b.getvalue()
    open(f, 'wb').write(data); open(f + '.sha256', 'w').write(hashlib.sha256(data).hexdigest() + '\n')
f, c = side[par]; E = np.load(f); old = float(E[key + '_raw'][c]); new = old * fac
upd = {key + '_raw': (c, new)}
if key in E.files: upd[key] = (c, min(float(E[key][c]), new))
rewrite(f, upd); P = min(float(E[key][c]), new)
print('tampered %s cell %s: %s %.6g -> %.6g; inputs at this cell finite? see axcheck' % (os.path.basename(f), par, key, old, new))
for k in kids:
    fk, ck = side[k]; Ek = np.load(fk); q = min(float(Ek[key + '_raw'][ck]), P)
    if q != float(Ek[key][ck]):
        rewrite(fk, {key: (ck, q)}); print('  child %s Q %s -> %.6g' % (k, key, q))
print('children', kids)
