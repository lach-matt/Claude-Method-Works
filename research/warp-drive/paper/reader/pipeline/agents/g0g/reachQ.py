from sumQ import load
US = ['-9.00', '-7.00', '-5.00', '-3.00', '-2.00', '-1.50', '-1.30', '-1.20', '-1.10']
def bestf(R, us, pref, fld='logf', ths=None):
    xs = [d[fld] for (u, k), d in R.items() if u == us and k.startswith(pref) and (ths is None or d.get('th') in ths)]
    return max(xs) if xs else None
def cross(vals, thr):
    pts = [(float(u), f) for u, f in vals if f is not None]
    if not pts or pts[0][1] < thr: return 'none'
    for (u0, f0), (u1, f1) in zip(pts, pts[1:]):
        if f1 < thr: return '%.2f' % (u0 + (u1 - u0) * (f0 - thr) / (f0 - f1))
    return 'all'
TH5 = (0.0, 0.25, 0.5, 0.75, 1.0)
for name, pref, fld, ths in (('best over theta', 'q|-|', 'logf', TH5), ('theta = 0', 'q|-|0|', 'logf', None), ('theta = 1', 'q|-|1|', 'logf', None),
                             ('closing alone', 'q|-|', 'logf_close', TH5), ('G0b-type', 'G0b|', 'logf', None)):
    line = []
    for seed in (1, 2):
        R, X = load(seed)
        vals = [(u, bestf(R, u, pref, fld, ths)) for u in US]
        line.append(' '.join('%6.1f' % f if f is not None else '     -' for u, f in vals) + ' [dd %s qd %s]' % (cross(vals, -20), cross(vals, -35)))
    print('L4 %-16s ' % name + ' | '.join(line))
