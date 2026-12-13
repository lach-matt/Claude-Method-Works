"""WP-PROV: F's cell arrays with the store against the stub's: which arrays moved, and by how many decades (log10 of
the ratio of the upper ends, over cells where both are positive and finite).  usage: fcmp.py STUB_cells.npz STORE_cells.npz"""
import sys, json
import numpy as np
a = np.load(sys.argv[1]); b = np.load(sys.argv[2])
out = {}
for k in a.files:
    x, y = np.asarray(a[k]), np.asarray(b[k]) if k in b.files else None
    if y is None or x.shape != y.shape or x.dtype.kind != 'f':
        continue
    if np.array_equal(x, y):
        continue
    m = np.isfinite(x) & np.isfinite(y) & (x > 0) & (y > 0)
    r = np.log10(y[m] / x[m]) if m.any() else np.array([np.nan])
    out[k] = dict(n=int(m.sum()), changed=int((x != y).sum()), med=float(np.median(r)), q90=float(np.quantile(r, 0.9)),
                  max=float(r.max()), min=float(r.min()))
print(json.dumps(dict(arrays=len(a.files), identical=len(a.files) - len(out), moved=out), indent=1))
