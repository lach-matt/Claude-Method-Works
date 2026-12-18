"""WP-L4: the cost figures from the measurement JSONs (computed), and the two-point fits (estimated)."""
import json, os, sys
M = os.path.dirname(os.path.abspath(__file__))
def j(n):
    f = os.path.join(M, n + '.json')
    return json.load(open(f)) if os.path.exists(f) else None
rows = [('J1 full6 c00234', 'j1_full6_4'), ('J2b only4 c00234', 'j2b_only4_4'), ('full5 c00234', 'f5_4'),
        ('old6 c00234', 'o6_4'), ('J4 only4 c00187 seed 2', 'j4_only4_12')]
R = {}
for name, n in rows:
    d = j(n)
    if d:
        R[n] = d
        print('%-24s cells %2d  CPU %8.1f s  (%6.1f per cell)  wall %7.1f  VmHWM %4d MB' % (name, d['ncells'], d['cpu_letters'],
              d['cpu_letters'] / d['ncells'], d['wall'], d['vmhwm_mb']))
def fit(a, b):
    (n1, c1, m1), (n2, c2, m2) = a, b
    s = (c2 - c1) / (n2 - n1); ms = (m2 - m1) / (n2 - n1)
    return c1 - s * n1, s, m1 - ms * n1, ms
if 'j2b_only4_4' in R and 'j4_only4_12' in R:
    a = R['j2b_only4_4']; b = R['j4_only4_12']
    A, B, MA, MB = fit((a['ncells'], a['cpu_letters'], a['vmhwm_mb']), (b['ncells'], b['cpu_letters'], b['vmhwm_mb']))
    print('only4 fit: %.1f CPU-s per batch + %.2f per cell; memory %.0f MB + %.1f MB per cell' % (A, B, MA, MB))
    for bt in (16, 30, 32):
        print('  batch %d: %.1f CPU-s per cell, %.0f MB' % (bt, A / bt + B, MA + MB * bt))
    for bt in (16, 32):
        print('  2,880 level-0 cells at batch %d: %.1f CPU-h' % (bt, 2880 * (A / bt + B) / 3600))
