"""Compare a rebuilt candidate .npz with a stored one, key by key: exact equality and max abs difference."""
import sys
import numpy as np

a = np.load(sys.argv[1], allow_pickle=False)
b = np.load(sys.argv[2], allow_pickle=False)
print('keys', sorted(a.files) == sorted(b.files), sorted(a.files))
for k in sorted(a.files):
    x, y = a[k], b[k]
    if x.shape != y.shape:
        print(k, 'shape', x.shape, y.shape)
        continue
    eq = bool(np.array_equal(x, y))
    d = float(np.max(np.abs(x - y))) if x.size else 0.0
    print(f'{k:5s} shape {x.shape} identical {eq} max|diff| {d:.3e}')
