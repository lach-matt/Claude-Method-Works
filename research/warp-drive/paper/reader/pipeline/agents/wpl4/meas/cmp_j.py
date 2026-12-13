"""compare two meas6 npz outputs key by key: bitwise equality and the largest relative difference (usage: cmp_j.py A.npz B.npz)"""
import sys, numpy as np
A, B = np.load(sys.argv[1]), np.load(sys.argv[2])
for k in sorted(set(A.files) & set(B.files)):
    if k == 'box':
        print('box equal', np.array_equal(A[k], B[k])); continue
    a, b = A[k], B[k]
    rel = np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-300))
    print('%-10s bitwise %-5s max rel %.3g  A %s' % (k, np.array_equal(a, b), rel, np.array2string(a, precision=6)))
