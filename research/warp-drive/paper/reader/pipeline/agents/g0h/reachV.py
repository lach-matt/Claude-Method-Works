from sumV import load, sel, best
US = ['-9.00', '-7.00', '-5.00', '-3.00', '-2.00', '-1.50', '-1.30', '-1.20', '-1.10']
def cross(vals, thr):
    pts = [(float(u), f) for u, f in vals if f is not None]
    if not pts or pts[0][1] < thr: return 'none'
    for (u0, f0), (u1, f1) in zip(pts, pts[1:]):
        if f1 < thr: return '%.2f' % (u0 + (u1 - u0) * (f0 - thr) / (f0 - f1))
    return 'all'
for N in (4, 6):
    for fld in ('f', 'fclose'):
        line = []
        for seed in (1, 2):
            R, X = load(seed)
            vals = []
            for u in US:
                xs = sel(R, u, N, gk='-')
                vals.append((u, best(xs, fld)[fld] if xs else None))
            line.append(' '.join('%6.1f' % f if f is not None else '     -' for u, f in vals) + ' [dd %s qd %s]' % (cross(vals, -20), cross(vals, -35)))
        print('L%d %-7s ' % (N, fld) + ' | '.join(line))
