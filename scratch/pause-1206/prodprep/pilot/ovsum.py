#!/usr/bin/env python3
"""Summary of a pilot's overlap certificates (PROD-PREP): from cert/ovPK4_IJ.log (overlapK.py's lines), per quantum p,
element and strip: max|dF|, Lambda_0..Lambda_4 (orders in (t, sigma, x)), Lambda_3 / q and max|dF| / q.  Where max|dF|
stops falling with q, the mismatch is the pilot's own floor, not the quantum.
usage: ovsum.py CERTDIR"""
import sys, re, glob, os
rows = []
for fn in sorted(glob.glob(os.path.join(sys.argv[1], 'ov*K4_*.log'))):
    p = int(re.search(r'ov(\d+)K4_', fn).group(1))
    for line in open(fn):
        m = re.search(r'element \((\d),(\d)\) strip (\S+) .*?max\|dF\| (\S+); Lambda by order \(t, sigma, x\): 0: (\S+) 1: (\S+) 2: (\S+) 3: (\S+) 4: (\S+)', line)
        if m:
            i, j, kind = m.group(1), m.group(2), m.group(3); v = [float(m.group(k)) for k in range(4, 10)]
            rows.append((p, '(%s,%s)' % (i, j), kind, v))
print('%-3s %-6s %-7s %-9s %-9s %-9s %-9s %-9s %-9s %-9s %-9s' % ('p', 'elem', 'strip', 'max|dF|', 'L0', 'L1', 'L2', 'L3', 'L4', 'L3/q', 'dF/q'))
for p, e, k, v in sorted(rows):
    q = 10.0 ** -p
    print('%-3d %-6s %-7s %s %.2e %.2e' % (p, e, k, ' '.join('%.2e' % x for x in v), v[4] / q, v[0] / q))
