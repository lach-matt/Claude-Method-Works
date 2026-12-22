import sys, numpy as np
a = np.load(sys.argv[1]); b = np.load(sys.argv[2])
ka, kb = sorted(a.files), sorted(b.files)
print('keys equal:', ka == kb, len(ka))
neq = 0; worst = 0.0
for k in ka:
    x, y = a[k], b[k]
    if x.shape != y.shape or not np.array_equal(x, y, equal_nan=True):
        neq += 1
        d = np.max(np.abs(x - y) / np.maximum(np.abs(x), 1e-300)) if x.shape == y.shape else np.inf
        worst = max(worst, d); print('DIFF', k, x.shape, y.shape, d)
print('arrays differing:', neq, 'of', len(ka), 'worst rel', worst)
print('elements compared:', sum(a[k].size for k in ka))
