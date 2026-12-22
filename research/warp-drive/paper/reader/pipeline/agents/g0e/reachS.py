import json, glob, math
from summS import load
US = ['-9.00', '-7.00', '-5.00', '-3.00', '-2.00', '-1.50', '-1.30', '-1.20', '-1.10']
def bestf(R, us, N, pref, fld='logf'):
    xs = [d[fld] for (u, n, k), d in R.items() if u == us and n == N and k.startswith(pref)]
    return max(xs) if xs else None
def cross(vals, thr):
    """largest u* with f >= thr, linear interpolation in u* between grid points (None if none)"""
    pts = [(float(u), f) for u, f in vals if f is not None]
    if not pts or pts[0][1] < thr: return None
    last = pts[0][0]
    for (u0, f0), (u1, f1) in zip(pts, pts[1:]):
        if f1 >= thr: last = u1; continue
        return u0 + (u1 - u0) * (f0 - thr) / (f0 - f1)
    return 'all'
for N in (4, 6):
    for name, pref, fld in (('nat (proved)', 'nat|', 'logf'), ('nat, closing only', 'nat|', 'logf_close'), ('nat, weighted s_*', 'nat|', 'logf_sw'),
                            ('intrinsic Sobolev', 'natint|', 'logf'), ('G0b-type', 'G0b|', 'logf')):
        line = []
        for seed in (1, 2):
            R = load(seed)
            vals = [(u, bestf(R, u, N, pref, fld)) for u in US]
            line.append((seed, vals, cross(vals, -20), cross(vals, -35)))
        print('L%d %-20s ' % (N, name) + ' | '.join(' '.join('%s' % ('%.1f' % f if f is not None else '-') for u, f in v) + ' [dd %s qd %s]' % (dd if not isinstance(dd, float) else '%.2f' % dd, qd if not isinstance(qd, float) else '%.2f' % qd) for s, v, dd, qd in line))
