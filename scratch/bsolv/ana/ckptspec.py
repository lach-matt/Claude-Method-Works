# deep x-spectrum of a quad-double run from its checkpoint (element accumulators): Chebyshev coefficients in x at a few
# filled (t, sigma) nodes, computed with mpmath from the exact four-part values
import sys, struct, numpy as np, mpmath as mp
mp.mp.dps = 80
fn, ne_want = sys.argv[1], [int(a) for a in sys.argv[2].split(',')]
NT, NS, NX, NW = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), 4
f = open(fn, 'rb')
assert f.read(6) == b'BSOLQ1'
qi, col = struct.unpack('<ii', f.read(8)); f.read(24)
nl = struct.unpack('<i', f.read(4))[0]
def skipvec(sz):
    n = struct.unpack('<q', f.read(8))[0]; f.seek(n * sz, 1); return n
for _ in range(nl): skipvec(8 * NW); skipvec(8 * NW)
ne = struct.unpack('<i', f.read(4))[0]
print('quadrant', qi, 'col', col, 'left edges', nl, 'elements', ne)
k = np.arange(NX); M = NX - 1
C = [[mp.cos(mp.pi * i * j / M) for j in range(NX)] for i in range(NX)]
for e in range(ne):
    n = struct.unpack('<q', f.read(8))[0]
    if e + 1 not in ne_want:
        f.seek(n * 8 * NW, 1); m = struct.unpack('<q', f.read(8))[0]; f.seek(m, 1); continue
    A = np.frombuffer(f.read(n * 8 * NW), dtype='<f8').reshape(5, NT + 1, NS + 1, NX, NW)
    m = struct.unpack('<q', f.read(8))[0]; done = np.frombuffer(f.read(m), dtype=np.int8).reshape(NT + 1, NS + 1)
    idx = np.argwhere(done > 0)
    print('element', e + 1, 'filled', len(idx), 't-index range', idx[:, 0].min() if len(idx) else None, idx[:, 0].max() if len(idx) else None)
    if not len(idx): continue
    picks = [idx[len(idx) * q // 6] for q in range(6)] + [idx[-1]]
    for fld in [1, 2, 4]:     # m, n, s
        spmax = np.zeros(NX)
        for (a, b) in picks:
            vals = [mp.mpf(float(A[fld, a, b, j, 0])) + mp.mpf(float(A[fld, a, b, j, 1])) + mp.mpf(float(A[fld, a, b, j, 2])) + mp.mpf(float(A[fld, a, b, j, 3])) for j in range(NX)]
            w = [mp.mpf(1) / 2 if j in (0, M) else mp.mpf(1) for j in range(NX)]
            for i in range(NX):
                s = mp.fsum(vals[j] * w[j] * C[i][j] for j in range(NX)) * 2 / M
                if i in (0, M): s /= 2
                spmax[i] = max(spmax[i], abs(float(s)))
        line = ' '.join('%d:%.0e' % (i, spmax[i]) for i in range(0, NX, 8))
        print('  field', 'RmnWs'[fld], line)
