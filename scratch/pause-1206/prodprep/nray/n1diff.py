#!/usr/bin/env python3
"""Compare two N1 hand-off canonical strings (rule n1handoff, handoff_n1.txt): lines 'edge j b F k0 ... kM' with the
integers 2^320 G.  Prints, per field, the number of differing integers, the largest |difference| in units of 2^-320
and as a real number, where it is (row j, node b), and the per-row count of differing entries."""
import sys
from collections import defaultdict

def read(fn):
    d = {}
    with open(fn) as f:
        for line in f:
            t = line.split()
            d[(int(t[1]), int(t[2]), t[3])] = [int(x) for x in t[4:]]
    return d

a, b = read(sys.argv[1]), read(sys.argv[2])
assert a.keys() == b.keys()
per_field = defaultdict(lambda: [0, 0, None, 0])     # count, max |diff| units, where, max |value|
per_row = defaultdict(int)
for key in sorted(a):
    j, bb, F = key
    for k, (x, y) in enumerate(zip(a[key], b[key])):
        pf = per_field[F]
        pf[3] = max(pf[3], abs(x))
        if x != y:
            pf[0] += 1; per_row[j] += 1
            if abs(x - y) > pf[1]: pf[1] = abs(x - y); pf[2] = (j, bb, k)
for F in 'RmnW':
    c, m, w, mx = per_field[F]
    print('field %s: %d differing integers; max |diff| = %d units of 2^-320 = %.3e (at row, b, k = %s); max |G| = %.3e'
          % (F, c, m, m * 2.0 ** -320, w, mx * 2.0 ** -320))
print('rows with differences: %s' % ', '.join('%d:%d' % (j, per_row[j]) for j in sorted(per_row)))
