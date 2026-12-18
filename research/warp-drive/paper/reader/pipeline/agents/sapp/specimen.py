"""S-APP (computed): a specimen block of the proposed printed format, from G0's provisional seed-1 data (M = 24 run),
element u in [-3.008, -1.448] (xi equal thirds of D*), v in [1.5, 2.5], field m, rounded to the quantum 10^-p with
p = 12 (the provisional data are good to about 1e-12 there; the real tables would have p of 30-40).  Format:
  block header: element, field, p, number of rows, number of entries, S1 = sum z = 10^p F(1, 1, 1),
                S2 = sum (-1)^(i+j+k) z = 10^p F(-1, -1, -1), S0 = 10^p F(0, 0, 0) = sum over even i, j, k of
                (-1)^((i+j+k)/2) z;
  rows (i, j): z_ij0, z_ij1, ..., z_ijK in order of k, wrapped at 121 characters, a continuation line starting with
                '+'; each printed line ends with '|cc', cc = (sum_m m z_m) mod 97 over the integers z_1, z_2, ... of
                that line.  Rows with no entry are omitted; K(i, j) is the length of the row."""
import numpy as np
from tensor3d import coeffs, A_CH
from xdecay import G0
Z = np.load(G0 + 'd1_M24_264.npz'); Z = {k: Z[k] for k in Z.files}
XA, XB = np.arcsinh(-9.0 / A_CH), np.arcsinh(-0.1 / A_CH)
xe = np.linspace(XA, XB, 4)
C = coeffs(Z, xe[1], xe[2], 1.5, 2.5, 40)['m']
p = 12
z = np.rint(C * 10.0 ** p).astype(np.int64)
W = 121
def fmt(n):
    return ('−%d' % -n) if n < 0 else '%d' % n
def check(vals):
    return sum((m + 1) * v for m, v in enumerate(vals)) % 97
lines = []; nrows = 0; nent = 0
for i in range(z.shape[0]):
    for j in range(z.shape[1]):
        row = z[i, j]
        nz = np.nonzero(row)[0]
        if len(nz) == 0:
            continue
        row = [int(t) for t in row[:nz[-1] + 1]]
        nrows += 1; nent += len(row)
        label = '(%d,%d)' % (i, j)
        cur = label.ljust(8); vals = []
        for t in row:
            s = fmt(t)
            if len(cur) + 1 + len(s) + 4 > W:
                lines.append(cur + ' |%02d' % check(vals)); cur = '+'.ljust(8); vals = []
            cur += ' ' + s; vals.append(t)
        lines.append(cur + ' |%02d' % check(vals))
I, J, K = np.indices(z.shape)
S1 = int(z.sum()); S2 = int((z * (-1) ** (I + J + K)).sum())
ev = (I % 2 == 0) & (J % 2 == 0) & (K % 2 == 0)
S0 = int((z * ev * (-1) ** ((I + J + K) // 2)).sum())
head = ('element (2, 2): xi in [%.6f, %.6f], v in [3/2, 5/2]; field m; p = %d; rows %d; entries %d;'
        % (xe[1], xe[2], p, nrows, nent))
print(head)
print('S1 = %s,  S2 = %s,  S0 = %s' % (fmt(S1), fmt(S2), fmt(S0)))
for l in lines[:14]:
    print('    ' + l)
print('    ...  (%d lines in all at p = %d)' % (len(lines), p))
lens = [len(l) for l in lines]
print('# line length max %d; characters %d for %d entries (%.2f per entry incl. labels and checks)' % (max(lens), sum(lens), nent, sum(lens) / nent))
dig = sum(len(str(abs(int(t)))) for t in z.ravel() if t != 0) + sum(1 for i in range(z.shape[0]) for j in range(z.shape[1]) for t in z[i, j][:(np.nonzero(z[i, j])[0][-1] + 1) if np.nonzero(z[i, j])[0].size else 0] if t == 0)
raw = dig + 1.5 * nent
print('# digits %d; model characters (digits + 1.5 per entry) %.0f; printed characters %d; ratio printed/model %.3f; lines %d' % (dig, raw, sum(lens), sum(lens) / raw, len(lines)))
