import sys, numpy as np
sys.dont_write_bytecode = True
Z = np.load(sys.argv[1]); b = Z['box']; e = Z['E']
EL = {(1, 1): (1/2, 21231/10000), (1, 2): (18769/10000, 7171/2000), (2, 1): (1/2, 21231/10000), (2, 2): (18769/10000, 7171/2000)}
SL, SH = 1.9625, 2.0375
for el in EL:
    m = (e[:, 0] == el[0]) & (e[:, 1] == el[1])
    if not m.any(): continue
    s = np.unique(np.round(b[m, 1, :], 9), axis=0)
    vl, vh = EL[el]; mv, hv = (vl + vh) / 2, (vh - vl) / 2
    print(el, 'sigma rows', len(s))
    for lo, hi in s:
        a, c = mv + hv * lo, mv + hv * hi
        if c > SL - 0.2 and a < SH + 0.2:
            mid = (a + c) / 2
            ov = lambda x, y: max(0.0, min(y, SH) - max(x, SL))
            print('  sigma [%.6f, %.6f] v [%.5f, %.5f] width %.5f; overlap with strip %.5f; halves overlap %.5f / %.5f; quarters %s' % (
                lo, hi, a, c, c - a, ov(a, c), ov(a, mid), ov(mid, c),
                ' '.join('%.5f' % ov(a + (c - a) * q / 4, a + (c - a) * (q + 1) / 4) for q in range(4))))
