"""SCOPE-L: deduced price of a cut of S_F by d decades at L4 D_A, by piecewise-linear interpolation of the figure in
Delta log10(S_F + S_M) between the computed points S_F x 1 (K), x 0.5 (_LF5) and x 1e-6 (_LF0). usage: prS.py"""
import json, math
def rec(s, suf):
    f = 'levelV_s%d_4_-2.0_vq_dDK%s.json' % (s, suf) if suf != '_KPK' else 'k/levelV_s%d_4_-2.0_vq_dDK_KPK.json' % s
    d = json.load(open(f)); k = list(d.keys())[0]; return d[k]['rule']['1|-']
def share(r):   # S_F share of S_F + S_M at the optimum ([23] = log10 8 sqrt2 S_F, [24] = log10 S_M)
    sf = r[23] - math.log10(8 * math.sqrt(2)); sm = r[24]; return 10 ** sf / (10 ** sf + 10 ** sm)
LEV = {'S4p krec out of S_F (P13 no_krec)': (0.1534, 0.2290), 'S2 kB -> 1+2sb (P13 kB_g1)': (0.4585, 0.5760),
       'S2 + S4p (sum of the two falls)': (0.6119, 0.8050), 'S1 if x0.1 (1.0 dec)': (1.0, 1.0), 'S1 if as type D (1.22 / 1.40)': (1.22, 1.40),
       'S3? -0.05 dec': (0.05, 0.05),
       'S4p realised (0.93 / 0.95 of the ceiling)': (0.142, 0.218), 'S2 realised (peak share x ceiling)': (0.051, 0.230),
       'S2 + S4p realised': (0.193, 0.448)}
for s in (1, 2):
    b = rec(s, '_KPK'); p = share(b); pts = [(0.0, 0.0)]
    for suf, fs in (('_LCT', (0.6412, 0.3565)[s - 1]), ('_LF5', 0.5), ('_LF0', 1e-6)):
        try:
            r = rec(s, suf); pts.append((math.log10(p * fs + (1 - p)), r[0] - b[0]))
        except FileNotFoundError:
            pass
    pts.sort(key=lambda t: -t[0]); print('s%d: S_F share %.3f; points (Delta log S_tot, gain) %s' % (s, p, [(round(a, 4), round(c, 4)) for a, c in pts]))
    for nm, dd in LEV.items():
        d_ = dd[s - 1]; D = math.log10(p * 10 ** (-d_) + (1 - p))
        g = None
        for (a0, g0), (a1, g1) in zip(pts, pts[1:]):
            if a1 <= D <= a0: g = g0 + (g1 - g0) * (D - a0) / (a1 - a0)
        print('   %-34s S_F -%.3f dec -> Delta %.4f -> gain %s' % (nm, d_, D, ('%+.3f' % g) if g is not None else 'beyond the points'))
