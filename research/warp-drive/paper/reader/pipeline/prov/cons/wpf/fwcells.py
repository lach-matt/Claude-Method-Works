"""WP-PROV: which of F's cells decide W.  For the entry array K (default entry_txtPi1L2), the cells whose entry with the
store exceeds the stub's W, and how many sit within d decades of the store's W.  usage: fwcells.py STUB.npz STORE.npz"""
import sys, json
import numpy as np
K = 'entry_txtPi1L2'
a = np.load(sys.argv[1]); b = np.load(sys.argv[2])
x, y = np.asarray(a[K], float), np.asarray(b[K], float)
Ws, Wp = np.log10(x.max()), np.log10(y.max())
ly = np.log10(y)
out = dict(cells=int(len(y)), W_stub=float(Ws), W_store=float(Wp), above_stub_W=int((ly > Ws).sum()),
           within={str(d): int((ly > Wp - d).sum()) for d in (0.01, 0.05, 0.1, 0.2, 0.3)},
           keys=[k for k in b.files if k.startswith(('u', 'v', 'x', 'box', 'cell'))][:10])
print(json.dumps(out))
