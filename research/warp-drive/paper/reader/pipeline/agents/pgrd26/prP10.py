"""P-GRD26: P10 at the optimum level x of each record (computed): python3 prP10.py SUF ...; the least margin over the faces
where the new option is taken, log10 of the text's lower bound of the old Y^l over the new Y (without products), and with the
products (times X_1 old / X_1 new), and the share of faces taken; also at x = 0.05 for comparison."""
import json, sys, glob, os
def load(fn):
    J = json.load(open(fn)); return J[list(J)[0]]
for suf in sys.argv[1:]:
    for fn in sorted(glob.glob('levelV_s*_4_*_vq_dDK%s.json' % suf)):
        J = load(fn); v = J['rule']['1|-']; sk = J.get('sh', {}).get('4', {}).get('stat', {}).get('sk', {})
        p = sk.get('p10x', {}); mu = v[10]; x = v[22]
        key = '%g|%g' % (mu, x); k5 = '%g|%g' % (mu, 0.05)
        allm = [(k, p[k]) for k in p if k.startswith('%g|' % mu)]
        mn = min((a[1][0] for a in allm if a[1][0] is not None), default=None)
        mnp = min((a[1][1] for a in allm if a[1][1] is not None), default=None)
        print(os.path.basename(fn), 'mu', mu, 'x*', x, 'p10x[x*]', p.get(key), 'p10x[0.05]', p.get(k5), 'min over x: %s / %s' % (mn, mnp), 'err', sk.get('p10x_err'))
