from sumT import load
US = ['-9.00', '-7.00', '-5.00', '-3.00', '-2.00', '-1.50', '-1.30', '-1.20', '-1.10']
def bestf(R, us, N, pref, fld='logf'):
    xs = [d[fld] for (u, n, k), d in R.items() if u == us and n == N and k.startswith(pref)]
    return max(xs) if xs else None
def cross(vals, thr):
    pts = [(float(u), f) for u, f in vals if f is not None]
    if not pts or pts[0][1] < thr: return 'none'
    for (u0, f0), (u1, f1) in zip(pts, pts[1:]):
        if f1 < thr: return '%.2f' % (u0 + (u1 - u0) * (f0 - thr) / (f0 - f1))
    return 'all'
if __name__ == '__main__':
    for N in (4, 6):
        for name, pref, fld in (('M (a)', 'M|a|-|', 'logf'), ('M (b)', 'M|b|-|', 'logf'), ('E (a)', 'E|a|-|', 'logf'), ('E (b)', 'E|b|-|', 'logf'),
                                ('E (b) closing alone', 'E|b|-|', 'logf_close'), ('G0b-type', 'G0b|', 'logf')):
            line = []
            for seed in (1, 2):
                R, K = load(seed)
                vals = [(u, bestf(R, u, N, pref, fld)) for u in US]
                line.append(' '.join('%6.1f' % f if f is not None else '     -' for u, f in vals) + ' [dd %s qd %s]' % (cross(vals, -20), cross(vals, -35)))
            print('L%d %-20s ' % (N, name) + ' | '.join(line))
    for seed in (1, 2):
        R, K = load(seed)
        for u in US:
            if u in K:
                k = K[u]; print('kappa s%d u* %s: point seed max %.2f, face seed max %.2f, face opt (C_S) max %.2f med %.2f, face4 max %.2f med %.2f; w4v4 merged %.1f E %.2f; CS ratio %.2f' % (
                    seed, u, k['point_seed_max'], k['face_seed_max'], k['face_opt_CS_max'], k['face_opt_CS_med'], k['face4_max'], k['face4_med'], k['merged_w4v4_max'], k['E_w4v4_max'], k['CS_ratio']))
