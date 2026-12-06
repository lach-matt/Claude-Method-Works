"""PREFLIGHT: does RIG-LIE2's final-point set (tag final) raise L above the glob+fine tables at any (theta, s_b)? (no writes)"""
import sys, os, json
sys.argv = sys.argv[:1]
import reform as R
D = os.path.dirname(os.path.abspath(R.__file__))
for case in ('1A', '2A', '1S', '2S'):
    T = json.load(open(os.path.join(D, 'L_%s.json' % case)))
    Z = R.load(case, ['final'])
    up = []
    for th in R.THL:
        for sb in R.SBL:
            v, p = R.klow(Z, sb, th, T['mu']); t = T['table']['%g|%g' % (th, sb)]
            if v > t: up.append(('%g|%g' % (th, sb), round(t, 2), round(v, 2), round(v / t, 6)))
    print(case, 'mu', T['mu'], 'rows where final > table:', len(up), up[:40], flush=True)
